#!/usr/bin/env python3
"""Zbiory wzorów urzędowych (JUR:wzory-urzedowe): budowa, kontrola aktualności, aktualizacja.

Zbiory:
  DU    - wzory z rozporządzeń w Dzienniku Ustaw (ELI, RZĄD 1): rejestr/DU.json + teksty/DU/*.txt
  ZUS, KRUS, KAS, MS, BIZNES, EJUSTICE - wzory publikowane przez urzędy: rejestr/<ZRODLO>.json
      + teksty/<ZRODLO>/*.txt (crawlery: scripts/wzory/crawl_*.py, tryb --sprawdz)

Polecenia:
  sprawdz [--online] [--strict] [--zrodla DU,ZUS,...]
      offline: kopie tekstowe istnieją i mają sumę z rejestru, wpisy kompletne, wiek sprawdzenia
               (> MAX_WIEK dni = PRZETERMINOWANY: ostrzeżenie, nie blokada);
      --online: DU - odcisk każdego aktu z ELI (status, t.j., zmiany, uchylenia) i nowe akty ze
               wzorami opublikowane po dacie rejestru; urzędy - crawler --sprawdz.
      Kod wyjścia: 1 tylko przy uszkodzeniu kopii (offline) albo, z --strict, przy zmianie wzoru.
  buduj-du [--od RRRR-MM-DD] - pełna budowa zbioru DU z ELI (wyszukiwanie, metryki, PDF, teksty)
  aktualizuj-du               - przebudowa wpisów DU, których odcisk w ELI się zmienił, i dodanie nowych
  wlacz-urzedy KATALOG [--zrodla ZUS,...] - rejestr urzędu z wyniku crawlera (KATALOG/<Z>.json, teksty/):
               kopie tekstów, sumy, dziedziny DR; plik nie pobrany teraz, a pobrany wcześniej = wpis poprzedni
  aktualizuj-urzedy [--zrodla ZUS,...] - crawler w katalogu tymczasowym, potem wlacz-urzedy; tymczasowe usuwane
  indeksy                     - WZORY-URZEDOWE.md dziedzin DR i indeks-<URZĄD>.md (kategorie) w zbiorze

Bez zależności spoza biblioteki standardowej; tekst z PDF: pdftotext (poppler).
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
# Rejestry (metryka, proweniencja, odcisk zmian) w pakiecie jurysdykcji: osiągalne kluczem JUR:wzory-urzedowe.
ZBIOR = os.path.join(ROOT, "prawo-polskie-moduly-v1", "krajowe", "wzory-urzedowe")
# Kopie tekstów poza paczką skilli (limit 200 plików na skill, T41): katalog repozytorium albo LEX_WZORY_KOPIE.
# Aplikacja trzyma własne kopie: indeks prawa pobiera akty z WZORY-URZEDOWE.md dziedzin i sprawdza je codziennie.
KOPIE = os.environ.get("LEX_WZORY_KOPIE") or os.path.join(ROOT, "..", "dane", "wzory-urzedowe")
ELI = "https://api.sejm.gov.pl/eli/acts"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) lex-wzory"}
MAX_WIEK = 31          # dni od ostatniego sprawdzenia online, po których wpis jest PRZETERMINOWANY
MAX_TEKST = 600_000    # bajtów kopii tekstowej; większe akty (formularze statystyczne) tylko przez ELI
DZIS = dt.date.today().isoformat()
URZEDY = ("ZUS", "KRUS", "KAS", "MS", "BIZNES", "EJUSTICE")

# ── klasyfikacja ────────────────────────────────────────────────────────────────────────────
# Rodzaj wzoru z tytułu rozporządzenia (po „w sprawie”): dokument składany przez stronę, dokument
# wydawany przez organ, nie-dokument (odznaki, mundury, znaki, tablice, stroje) albo inny.
NIEDOK = (r"ubior|wzorcowani|wzorcow\w* (?:medycz|procedur)|stroju|strój|znaku|znak |tablic|łańcuch|stempl|"
          r"środków identyfikacji|oznakowani|etykiet|wzorcow|znak\w* graficzn|tablicy informując|napisów informując|"
          r"stawek uposażenia|odznak|mundur|umundurowani|dystynkc|oznak\w* (?:stopni|rozpoznawcz|służbow)|sztandar|"
          r"flag|pieczęci|insygni|szpad|biret|wzorów? (?:medal|krzyż|orderu)|barw|godła|kokard|proporc|gwiazd")
ORGAN = (r"tytułów wykonawczych|wyjaśnień|metryki|dokumentacji|orzeczeni|przepustk|dyplom|pozwoleni|książek|planu|"
         r"upoważnień|skierowani|nalepk|dokumentu podróży|pouczeń|arkusz|kwestionariusz|zarządzeni|zgod\w* przewozow|"
         r"wzor\w* dokument|prawo wykonywania zawodu|kart\w* (?:tożsamości|parkingow|audyt)|legitymacj|zaświadcze|"
         r"decyzji|protokoł|postanowie|kart[yi] |karty$|dowodu|paszport|świadectw|licencj|zezwole|certyfikat|pouczeni|"
         r"mandat|nakaz|wezwani|upoważnieni|identyfikator|książeczk|książki|dziennik|rejestr|ewidencj|"
         r"zawiadomienia o (?:nałożeniu|wszczęciu)|tytułu wykonawczego|odpis|wyciąg|kwit|pokwitowani")
STRONA = (r"umowy|kontraktu|wzorców|gwarancj|zamówieni|zestawieni|wniosk|deklaracj|zgłosze|zeznani|informacj|"
          r"oświadcze|zawiadomie|sprawozda|formularz|skarg|pełnomocnictw|podani|ofert|raport|wykaz|rozlicze|"
          r"zapotrzebowani|odwoła|zażale|zapytani")


def rodzaj(tytul: str) -> str:
    s = tytul.split(" w sprawie ", 1)[-1]
    if not re.search(r"wzor", re.sub(r"wzor\w* (?:użytkow|przemysłow|zdobnicz)\w*", "", s), re.I) and not re.search(r"formularz", s, re.I):
        return "nie-dokument"
    if re.search(NIEDOK, s, re.I) and not re.search(r"wniosk|deklaracj|zgłosze", s, re.I):
        return "nie-dokument"
    a, b = re.search(STRONA, s, re.I), re.search(ORGAN, s, re.I)
    if a and (not b or a.start() <= b.start()):
        return "strony"
    return "organu" if b else "inny"


# Dziedzina (DR) z ustawy upoważniającej: najpierw przypisania eksperckie dla aktów o największej
# liczbie wzorów i spraw, potem mapy aktów DR (numery Dz.U. t.j.), potem słowa tytułu ustawy,
# na końcu organ wydający.
OVR = {"DU/1997/555": ["dr-03"], "DU/1994/414": ["dr-09"], "DU/1997/602": ["dr-09", "dr-03"], "DU/2013/1650": ["dr-05", "dr-14"],
       "DU/1964/296": ["dr-02", "dr-12"], "DU/2012/161": ["dr-05"], "DU/2010/1427": ["dr-05"], "DU/2011/151": ["dr-09", "dr-03"],
       "DU/2014/1741": ["dr-05", "dr-02"], "DU/2000/1118": ["dr-05"], "DU/2014/1822": ["dr-13"], "DU/2010/523": ["dr-03", "dr-13"],
       "DU/2011/1203": ["dr-04"], "DU/2001/636": ["dr-09"], "DU/2003/1176": ["dr-05", "dr-14"], "DU/1966/151": ["dr-05", "dr-06"],
       "DU/1997/1027": ["dr-03", "dr-13"], "DU/1998/887": ["dr-04"], "DU/2003/535": ["dr-02"], "DU/2001/1148": ["dr-03"],
       "DU/1978/130": [], "DU/1992/450": ["dr-01"], "DU/2011/887": ["dr-04", "dr-02"], "DU/1991/31": ["dr-06", "dr-08"],
       "DU/1982/19": ["dr-04", "dr-10"]}
KW = [(r"podatk|akcyz|celn|skarbow|opłat\w* (?:skarbow|abonament)|identyfikacji podatników|doradztwie podatkowym|praniu pieniędzy", "dr-06"),
      (r"Policj|Straży Granicznej|Agencji Bezpieczeństwa|Agencji Wywiadu|Służb\w* Ochrony|Biurze Ochrony|Żandarmerii|wojsk|obronie Ojczyzny|"
       r"broni i amunicji|informacji niejawnych|Antykorupcyjnym|detektyw|ochronie osób i mienia|materiałach wybuchowych|ratownictwie w górach|"
       r"powiadamiania ratunkowego", "dr-13"),
      (r"Służbie Więziennej|Karnym|kryminaln|postępowania karnego|karny wykonawczy|wykroczeń", "dr-03"),
      (r"emerytal|kombatant|inwalid|weteran|deportowanych|świadczeniach rodzinnych|alimentów|dodatk\w* (?:mieszkaniow|osłonow|węglow)|"
       r"Karcie Dużej Rodziny|Za życiem|pieczy zastępczej|ubezpieczeń społecznych|ubezpieczeniu zdrowotnym|niepełnosprawn|pracy na morzu|"
       r"statkach rybackich|pracownik|zatrudnieni|osłonach socjalnych|ekonomii społecznej", "dr-04"),
      (r"rolni|rynk\w* (?:mleka|rybn|owoców|rolnych)|rybołówstw|rybactw|nasiennictw|paszach|roślin|żywnoś|zdrow|leczni|uzdrowisk|ratownik|"
       r"leków|farmac|tytoniu|komórek, tkanek|Sanitarnej|felczera|zwierząt|oświatowej|krwi|weterynar", "dr-10"),
      (r"odpad|morsk|żeglug|transport|drog|tachograf|pojazd|kolejow|lotnicz|energi|paliw|ciepła|ozon|azbest|homologacji|autostrad|statk|"
       r"prac podwodnych|wodne|lasach|przyrody|zabytk|ekozarządzania|budowlane|planowaniu i zagospodarowaniu|atomowe|dozorze technicznym|"
       r"przewozie towarów|górnicz", "dr-09"),
      (r"wybor|referend|inicjatywy ustawodawczej|partiach politycznych|mniejszościach narodowych|odznak|orderach", "dr-01"),
      (r"księgach wieczystych|zastaw|ubezpieczeniow|fundacj|stowarzysze|spółek handlowych|rachunkowości|obrocie instrumentami|kredyt|"
       r"zbiórek publicznych|pożytku publicznego|spółdzielni|probiercze|miarach", "dr-02"),
      (r"cudzoziem|repatri|ewidencji ludności|dowodach osobistych|Karcie Polaka|Schengen|Eurodac|obywatelstwie|aktach stanu cywilnego|"
       r"paszport|uznawania kwalifikacji|ochrony na terytorium", "dr-05"),
      (r"tłumacza przysięgłego|sądów|prokurat|komornik|adwokat|radc|notariat|Prokuratorii", "dr-12"),
      (r"samorządzie (?:powiatowym|województwa|gminnym)|związku metropolitalnym|wójta", "dr-08"),
      (r"zamówie|funduszy europejskich|Narodowym Planie Rozwoju|Europejskiego Funduszu", "dr-07"),
      (r"telekomunik|pocztowe|radiofonii|informatyzacji|danych osobowych", "dr-11"),
      (r"obrocie z zagranicą|strategiczn|dewizowe", "dr-14")]
ORG = [(r"Finansów|Skarbu|Rozwoju i Finansów", "dr-06"), (r"Sprawiedliwości", "dr-12"), (r"Zdrowia|Rolnictwa|Edukacji|Nauki", "dr-10"),
       (r"Infrastruktury|Transportu|Klimatu|Środowiska|Gospodarki Morskiej|Budownictwa|Energii|Rozwoju Regionalnego", "dr-09"),
       (r"Rodziny|Pracy|Polityki Społecznej", "dr-04"), (r"Obrony Narodowej|Koordynatora Służb Specjalnych", "dr-13"),
       (r"Spraw Wewnętrznych|Administracji", "dr-05"), (r"Cyfryzacji|Krajowej Rady Radiofonii", "dr-11"),
       (r"Gospodarki|Przedsiębiorczości|Rozwoju|Aktywów", "dr-02"), (r"Kultury|Sportu|Turystyki", "dr-08"), (r"Spraw Zagranicznych", "dr-14")]


# ── ELI ───────────────────────────────────────────────────────────────────────────────────────
def get(url: str, binary: bool = False, tries: int = 4):
    for i in range(tries):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
            return data if binary else json.loads(data)
        except Exception:  # noqa: BLE001 - sieć: ponów z odstępem
            if i == tries - 1:
                raise
            time.sleep(3 + 4 * i)


def posord(eli: str):
    _, y, p = eli.split("/")
    return int(y), int(p)


def odcisk(meta: dict) -> str:
    r = meta.get("references", {})
    tj = sorted((x["id"] for x in r.get("Inf. o tekście jednolitym", [])), key=posord)
    zm = sorted((x["id"] for x in r.get("Akty zmieniające", [])), key=posord)
    uch = sorted({x["id"] for k in ("Akty uchylające", "Uchylenia wynikające z") for x in r.get(k, [])})
    return hashlib.sha256(json.dumps([meta.get("status"), meta.get("inForce"), tj, zm, uch], ensure_ascii=False).encode()).hexdigest()[:16]


def szukaj_aktow(od: str | None = None) -> list[dict]:
    """Rozporządzenia ze wzorami w DU (tytuł: wzór/formularz), bez zmieniających; od = data ogłoszenia."""
    out = {}
    for fraza in ("wzor", "formularz"):
        off = 0
        while True:
            q = {"publisher": "DU", "title": fraza, "limit": 500, "offset": off}
            if od:
                q["dateFrom"] = od
            else:
                q["inForce"] = 1
            d = get(f"{ELI}/search?" + urllib.parse.urlencode(q))
            for x in d["items"]:
                out[x["ELI"]] = x
            off += len(d["items"])
            if not d["items"] or off >= d.get("totalCount", 0):
                break
    return [x for x in out.values() if x["type"] == "Rozporządzenie" and not re.search(r"zmieniające|uchylające", x["title"])
            and x.get("status") not in ("uchylony", "wygaśnięcie aktu", "akt jednorazowy")]


def mapy_dr() -> dict:
    """Numer Dz.U. (rok/poz) -> licznik DR z map aktów i modułów DR (mapa waży 3, moduł 1)."""
    refs: dict[str, Counter] = {}
    for f in glob.glob(os.path.join(ROOT, "dr-*", "MAPA-AKTOW.md")) + glob.glob(os.path.join(ROOT, "dr-*", "modules", "**", "*.md"), recursive=True):
        dr = os.path.relpath(f, ROOT)[:5]
        w = 3 if f.endswith("MAPA-AKTOW.md") else 1
        t = open(f, encoding="utf-8").read()
        for y, p in re.findall(r"Dz\.\s?U\.\s*(?:z\s*)?(\d{4})\s*(?:r\.\s*)?(?:,\s*)?(?:nr\s*\d+\s*,?\s*)?poz\.\s*(\d+)", t) + re.findall(r"DU/(\d{4})/(\d+)", t):
            refs.setdefault(f"{y}/{p}", Counter())[dr] += w
    return refs


def dr_ustawy(meta: dict, refs: dict) -> list[str]:
    if meta["ELI"] in OVR:
        return OVR[meta["ELI"]]
    c: Counter = Counter()
    for i in [meta["ELI"]] + [x["id"] for x in meta.get("references", {}).get("Inf. o tekście jednolitym", [])]:
        _, y, p = i.split("/")
        c.update(refs.get(f"{y}/{p}", {}))
    out = [d for d, _ in c.most_common(2)]
    name = re.sub(r"^Ustawa z dnia \d+ \S+ \d{4} r\.\s*(-\s*)?", "", meta["title"])
    for rx, dr in KW:
        if re.search(rx, name, re.I):
            out.append(dr)
            break
    return list(dict.fromkeys(out))[:2]


def dr_wzoru(meta: dict, ustawy: dict) -> list[str]:
    out: list[str] = []
    for b in meta.get("references", {}).get("Podstawa prawna", []):
        out += ustawy.get(b["id"], [])
    if not out:
        for rx, dr in KW:
            if re.search(rx, meta["title"], re.I):
                out.append(dr)
                break
    if not out:
        m = re.match(r"Rozporządzenie (.+?) z dnia", meta["title"])
        for rx, dr in ORG:
            if m and re.search(rx, m.group(1)):
                out.append(dr)
                break
    return list(dict.fromkeys(out))[:2]


def tekst_pdf(pdf: bytes) -> str:
    t = subprocess.run(["pdftotext", "-", "-"], input=pdf, capture_output=True).stdout.decode("utf-8", "replace")
    lines = [l.rstrip() for l in t.splitlines()]
    # znak wodny gov.pl i podpis elektroniczny w nagłówku strony
    lines = [l for l in lines if not re.fullmatch(r"\s*(?:\S{1,3}|Dokument|podpisany przez|Data: .*|\d\d:\d\d:\d\d \S+|.*\.go|v\.p\S*)\s*", l)]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() + "\n"


def kopia(eli: str, rola: str, wzor: str, cache: str) -> dict:
    """PDF aktu z ELI -> suma, rozmiar, kopia tekstowa z metryką pochodzenia (bez limitu: pole tekst=None)."""
    p = os.path.join(cache, eli.replace("/", "_") + ".pdf")
    if os.path.exists(p):
        pdf = open(p, "rb").read()
    else:
        pdf = get(f"{ELI}/{eli}/text.pdf", binary=True)
        if pdf[:4] != b"%PDF":
            raise ValueError(f"{eli}: ELI nie zwróciło PDF")
        os.makedirs(cache, exist_ok=True)
        open(p, "wb").write(pdf)
    h = hashlib.sha256(pdf).hexdigest()
    url = f"{ELI}/{eli}/text.pdf"
    wpis = {"eli": eli, "rola": rola, "pdf_url": url, "pdf_sha256": h, "pdf_rozmiar": len(pdf), "tekst": None, "tekst_sha256": None}
    body = tekst_pdf(pdf)
    if len(body.encode()) > MAX_TEKST:
        wpis["uwaga"] = f"kopia tekstowa pominięta (>{MAX_TEKST // 1000} kB) - czytaj PDF z ELI"
        return wpis
    _, y, poz = eli.split("/")
    # Nagłówek zależy tylko od aktu: jeden akt zmieniający kilka wzorów to jeden plik i jedna suma.
    head = (f"ŹRÓDŁO: Dz.U. {y} poz. {poz} (ELI {eli}) - {rola}; wzory, których dotyczy: rejestr/DU.json\n"
            f"PDF: {url}\nSHA-256 PDF: {h}\nPOBRANO: {DZIS}\n"
            f"KOPIA ROBOCZA: przed użyciem sprawdź aktualność (isap_lookup {eli}; "
            f"wzory_urzedowe.py sprawdz --online)\n\n")
    rel = f"teksty/DU/{eli.replace('/', '_')}.txt"
    data = (head + body).encode()
    os.makedirs(os.path.join(KOPIE, "teksty", "DU"), exist_ok=True)
    open(os.path.join(KOPIE, rel), "wb").write(data)
    wpis.update(tekst=rel, tekst_sha256=hashlib.sha256(data).hexdigest())
    return wpis


def wpis_du(meta: dict, ustawy: dict, cache: str) -> dict:
    r = meta.get("references", {})
    tj = sorted((x["id"] for x in r.get("Inf. o tekście jednolitym", [])), key=posord)
    zm = sorted((x["id"] for x in r.get("Akty zmieniające", [])), key=posord)
    last = tj[-1] if tj else None
    po = [z for z in zm if not last or posord(z) > posord(last)]
    m = re.match(r"Rozporządzenie (.+?) z dnia", meta["title"])
    wid = "DU:" + meta["ELI"].split("/", 1)[1]
    e = {"id": wid, "eli": meta["ELI"], "dziennik": meta["displayAddress"], "tytul": meta["title"], "organ": m.group(1) if m else None,
         "rodzaj": rodzaj(meta["title"]), "dr": dr_wzoru(meta, ustawy), "status": meta.get("status"),
         "w_mocy_od": meta.get("validFrom") or meta.get("entryIntoForce"),
         "podstawa": [f'{x["id"]} {x.get("art", "")}'.strip() for x in r.get("Podstawa prawna z art.", [])],
         "tekst_jednolity": last, "zmiany_po_tj": po, "zmiany": zm,
         "uchylenia": sorted({x["id"] for k in ("Akty uchylające", "Uchylenia wynikające z") for x in r.get(k, [])}),
         "isap_url": f'https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id={meta["address"]}',
         "eli_zmiana": meta.get("changeDate"), "odcisk": odcisk(meta), "sprawdzono": DZIS, "kopie": []}
    if e["rodzaj"] != "nie-dokument":
        e["kopie"].append(kopia(last or meta["ELI"], "tekst jednolity" if last else "tekst pierwotny", wid, cache))
        for z in po:
            e["kopie"].append(kopia(z, "zmiana po t.j." if last else "zmiana", wid, cache))
    return e


def ustawy_upowazniajace(metas: list[dict]) -> dict:
    refs = mapy_dr()
    ids = {b["id"] for m in metas for b in m.get("references", {}).get("Podstawa prawna", [])}
    with cf.ThreadPoolExecutor(4) as ex:
        basis = dict(zip(ids, ex.map(lambda i: get(f"{ELI}/{i}"), ids)))
    return {i: dr_ustawy(b, refs) for i, b in basis.items()}


# Akty, które ELI nadal podaje jako obowiązujące, choć przepis upoważniający uchylono (§ 32 ust. 1 Zasad techniki
# prawodawczej, Dz.U. 2026 poz. 300 t.j.: akt wykonawczy traci wtedy moc). Metryka ELI tego nie pokazuje, więc
# lista jest ręczna; sprawdzono 2026-12-27 w tekstach jednolitych ustaw. Trafia do pola `moc` i do indeksów DR.
_SPRAWDZ = "⚠️ uchylone upoważnienie ({}): przed użyciem ustal, czy akt zachowano w mocy (§ 32 ust. 1 ZTP)"
MOC = {
    "DU/2001/408": "⛔ NIE OBOWIĄZUJE od 13.12.2025: dział XI KP (upoważnienie w art. 241¹¹ § 6) uchylił art. 40 pkt 8 ustawy "
                   "z 5.11.2025, Dz.U. 2025 poz. 1661, bez utrzymania aktu w mocy; układ zgłasza się według art. 52 ust. 3 tej "
                   "ustawy (do czasu utworzenia KEUZP)",
    "DU/2018/287": "⛔ NIE OBOWIĄZUJE najpóźniej od lutego 2019 r.: art. 389 ust. 1 ustawy o Służbie Ochrony Państwa (Dz.U. 2018 "
                   "poz. 138) utrzymał akty z art. 128 ust. 6 ustawy o BOR najwyżej 12 miesięcy od 1.02.2018",
    **{e: _SPRAWDZ.format("art. 31 ustawy o statystyce publicznej") for e in ("DU/2015/561", "DU/2016/460", "DU/2017/837")},
    "DU/2020/1744": _SPRAWDZ.format("art. 239 Prawa upadłościowego"),
    "DU/2005/751": _SPRAWDZ.format("art. 11 ustawy o organizacji rynku mleka, brak w t.j. Dz.U. 2023 poz. 1228"),
    "DU/2012/646": _SPRAWDZ.format("art. 10 ustawy o organizacji rynku mleka, brak w t.j. Dz.U. 2023 poz. 1228"),
    "DU/2020/1821": _SPRAWDZ.format("art. 15zzzzba ustawy COVID-19, brak w t.j. Dz.U. 2025 poz. 764"),
    # Cała ustawa z upoważnieniem uchylona (metryka ELI ustawy, 2026-12-27).
    **{e: _SPRAWDZ.format(f"cała ustawa {u} od {d}") for e, u, d in (
        ("DU/1934/686", "o rybołówstwie, Dz.U. 1932 poz. 357", "1.07.1985"),
        ("DU/1993/161", "z 30.10.1992, Dz.U. 1993 poz. 14", "22.08.2001"),
        ("DU/2001/1318", "o powszechnym ubezpieczeniu zdrowotnym, Dz.U. 1997 poz. 153", "1.04.2003"),
        ("DU/2002/1061", "o rybołówstwie morskim, Dz.U. 2001 poz. 1441", "1.05.2004"),
        ("DU/2002/1168", "Ordynacja wyborcza do rad gmin, Dz.U. 1998 poz. 602", "1.08.2011"),
        ("DU/2002/1664", "o bezpośrednim wyborze wójta, Dz.U. 2002 poz. 984", "1.08.2011"),
        ("DU/2003/228", "o administrowaniu obrotem towarami z zagranicą, Dz.U. 2002 poz. 1572", "1.05.2004"),
        ("DU/2004/318", "o regulacji rynku mleka, Dz.U. 2001 poz. 1446", "1.05.2004"),
    )},
}


def zapisz_du(rej: list[dict]) -> None:
    for e in rej:
        if e["eli"] in MOC:
            e["moc"] = MOC[e["eli"]]
    rej.sort(key=lambda x: posord(x["eli"]))
    os.makedirs(os.path.join(ZBIOR, "rejestr"), exist_ok=True)
    with open(os.path.join(ZBIOR, "rejestr", "DU.json"), "w", encoding="utf-8") as f:
        json.dump({"zrodlo": "DU", "wydawca": "Rządowe Centrum Legislacji - Dziennik Ustaw (ELI, api.sejm.gov.pl)",
                   "zbudowano": DZIS, "wpisy": rej}, f, ensure_ascii=False, indent=1)
        f.write("\n")


def buduj_du(args) -> int:
    cache = args.cache
    akty = szukaj_aktow()
    with cf.ThreadPoolExecutor(4) as ex:
        metas = list(ex.map(lambda x: get(f"{ELI}/{x['ELI']}"), akty))
    metas = [m for m in metas if m.get("inForce") == "IN_FORCE"]
    ustawy = ustawy_upowazniajace(metas)
    with cf.ThreadPoolExecutor(4) as ex:
        rej = list(ex.map(lambda m: wpis_du(m, ustawy, cache), metas))
    zapisz_du(rej)
    print(f"DU: {len(rej)} wzorów, {sum(len(e['kopie']) for e in rej)} kopii; rodzaje {dict(Counter(e['rodzaj'] for e in rej))}")
    return 0


# ── kontrola ──────────────────────────────────────────────────────────────────────────────────
def wczytaj(zrodlo: str):
    p = os.path.join(ZBIOR, "rejestr", f"{zrodlo}.json")
    if not os.path.exists(p):
        return None
    d = json.load(open(p, encoding="utf-8"))
    return d["wpisy"] if isinstance(d, dict) else d


def sprawdz_offline(zrodla: list[str]) -> tuple[list[str], list[str]]:
    bledy, ostrz = [], []
    if not os.path.isdir(KOPIE):
        ostrz.append(f"kopie tekstów niedostępne ({os.path.normpath(KOPIE)}) - kontrola kopii pominięta; tekst wzoru z ELI")
    for z in zrodla:
        rej = wczytaj(z)
        if rej is None:
            ostrz.append(f"{z}: brak rejestru")
            continue
        for e in rej:
            for k in ("id", "tytul", "sprawdzono" if z == "DU" else "pobrano"):
                if not e.get(k):
                    bledy.append(f"{z} {e.get('id')}: brak pola {k}")
            data = e.get("sprawdzono") or e.get("pobrano")
            try:
                wiek = (dt.date.today() - dt.date.fromisoformat(data)).days
            except (TypeError, ValueError):
                wiek = 10 ** 6
            if wiek > MAX_WIEK:
                ostrz.append(f"{z} {e['id']}: PRZETERMINOWANY - sprawdzono {data} ({wiek} dni); uruchom sprawdz --online")
            kopie = e.get("kopie") if z == "DU" else [{"tekst": e.get("tekst"), "tekst_sha256": e.get("tekst_sha256")}]
            for k in kopie or [] if os.path.isdir(KOPIE) else []:
                if not k.get("tekst"):
                    continue
                p = os.path.join(KOPIE, k["tekst"])
                if not os.path.exists(p):
                    bledy.append(f"{z} {e['id']}: brak kopii {k['tekst']}")
                elif k.get("tekst_sha256") and hashlib.sha256(open(p, "rb").read()).hexdigest() != k["tekst_sha256"]:
                    bledy.append(f"{z} {e['id']}: kopia {k['tekst']} różni się od rejestru (suma SHA-256)")
    return bledy, ostrz


def sprawdz_du_online(rej: list[dict], od: str) -> list[tuple[str, str]]:
    def jeden(e):
        try:
            m = get(f"{ELI}/{e['eli']}")
        except Exception as x:  # noqa: BLE001
            return e["id"], f"NIEDOSTĘPNY ({x.__class__.__name__}) - sprawdź ręcznie isap_lookup"
        if m.get("inForce") != "IN_FORCE":
            return e["id"], f"UCHYLONY/NIEOBOWIĄZUJĄCY: status ELI „{m.get('status')}”"
        if odcisk(m) != e["odcisk"]:
            r = m.get("references", {})
            nowe = sorted({x["id"] for x in r.get("Akty zmieniające", [])} - set(e["zmiany"]))
            tj = [x["id"] for x in r.get("Inf. o tekście jednolitym", [])]
            nowy_tj = sorted(set(tj) - {e["tekst_jednolity"]} - set()) if tj else []
            return e["id"], "ZMIENIONY: " + "; ".join(filter(None, [
                f"nowe akty zmieniające {', '.join(nowe)}" if nowe else "",
                f"tekst jednolity {max(tj, key=posord)}" if tj and max(tj, key=posord) != e["tekst_jednolity"] else "",
                f"status {m.get('status')}" if m.get("status") != e["status"] else ""])) or "ZMIENIONY: metryka aktu w ELI"
        return e["id"], "BEZ_ZMIAN"
    with cf.ThreadPoolExecutor(4) as ex:
        wyniki = list(ex.map(jeden, rej))
    znane = {e["eli"] for e in rej}
    for x in szukaj_aktow(od):
        if x["ELI"] not in znane:
            wyniki.append(("DU:" + x["ELI"].split("/", 1)[1], f"NOWY: {x['title'][:160]}"))
    return wyniki


def sprawdz(args) -> int:
    zrodla = args.zrodla.split(",") if args.zrodla else ["DU", *URZEDY]
    bledy, ostrz = sprawdz_offline(zrodla)
    zmiany = []
    if args.online:
        for z in zrodla:
            rej = wczytaj(z)
            if rej is None:
                continue
            if z == "DU":
                d = json.load(open(os.path.join(ZBIOR, "rejestr", "DU.json"), encoding="utf-8"))
                for wid, wynik in sprawdz_du_online(rej, d.get("zbudowano", "2026-01-01")):
                    if wynik != "BEZ_ZMIAN":
                        zmiany.append(f"DU {wid}: {wynik}")
            else:
                skrypt = os.path.join(os.path.dirname(__file__), "wzory", CRAWLER.get(z, ""))
                if not CRAWLER.get(z) or not os.path.exists(skrypt):
                    ostrz.append(f"{z}: brak crawlera do kontroli online")
                    continue
                with tempfile.TemporaryDirectory(prefix=f"lex-wzory-{z}-") as tmp:
                    rejestr = os.path.join(tmp, f"{z}.json")
                    json.dump(rej, open(rejestr, "w", encoding="utf-8"), ensure_ascii=False)
                    out = subprocess.run([sys.executable, "-I", skrypt, "--out", tmp, "--sprawdz", rejestr], cwd=tmp,
                                         env={**os.environ, "TMPDIR": tmp, "TEMP": tmp, "TMP": tmp},
                                         capture_output=True, text=True, timeout=4 * 3600)
                for l in out.stdout.splitlines():
                    if re.search(r"\b(ZMIENIONY|USUNI[EĘ]TY|NOWY)\b", l):
                        zmiany.append(f"{z} {l.strip()}")
                    elif re.match(r"\s*B[ŁL][ĄA]D", l):
                        ostrz.append(f"{z} {l.strip()[:300]}")
    for l in bledy:
        print("BŁĄD", l)
    for l in ostrz[:200]:
        print("OSTRZEŻENIE", l)
    if len(ostrz) > 200:
        print(f"OSTRZEŻENIE ... i {len(ostrz) - 200} kolejnych")
    for l in zmiany:
        print("ZMIANA", l)
    n = {z: len(wczytaj(z) or []) for z in zrodla}
    print(f"WYNIK WZORY: wpisów {n}; błędów kopii {len(bledy)}, ostrzeżeń {len(ostrz)}"
          + (f", zmian wzorów {len(zmiany)}" if args.online else " (kontrola online pominięta)"))
    if args.raport:
        json.dump({"data": DZIS, "bledy": bledy, "ostrzezenia": ostrz, "zmiany": zmiany}, open(args.raport, "w"), ensure_ascii=False, indent=1)
    return 1 if bledy or (args.strict and zmiany) else 0


CRAWLER = {"ZUS": "crawl_zus_krus.py", "KRUS": "crawl_zus_krus.py", "KAS": "crawl_kas.py",
           "MS": "crawl_ms_biznes_ejustice.py", "BIZNES": "crawl_ms_biznes_ejustice.py", "EJUSTICE": "crawl_ms_biznes_ejustice.py"}


def aktualizuj_du(args) -> int:
    d = json.load(open(os.path.join(ZBIOR, "rejestr", "DU.json"), encoding="utf-8"))
    rej = {e["eli"]: e for e in d["wpisy"]}
    wyniki = sprawdz_du_online(list(rej.values()), d.get("zbudowano", "2026-01-01"))
    do = [w for w, r in wyniki if r != "BEZ_ZMIAN"]
    metas = []
    for wid in do:
        eli = "DU/" + wid.split(":", 1)[1]
        m = get(f"{ELI}/{eli}")
        if m.get("inForce") != "IN_FORCE":
            e = rej.pop(eli, None)
            for k in (e or {}).get("kopie", []):
                if k.get("tekst") and os.path.exists(os.path.join(KOPIE, k["tekst"])):
                    os.remove(os.path.join(KOPIE, k["tekst"]))
            print(f"usunięto {wid} (status {m.get('status')})")
        else:
            metas.append(m)
    ustawy = ustawy_upowazniajace(metas) if metas else {}
    for m in metas:
        rej[m["ELI"]] = wpis_du(m, ustawy, args.cache)
        print(f"odświeżono {m['ELI']}")
    for e in rej.values():
        e["sprawdzono"] = DZIS
    d["wpisy"] = list(rej.values())
    zapisz_du(d["wpisy"])
    print(f"DU: zmienionych/nowych {len(metas)}, usuniętych {len(do) - len(metas)}")
    return 0


# ── urzędy ────────────────────────────────────────────────────────────────────────────────────
# Dziedzina DR formularza urzędu: stała dla urzędu albo z kategorii strony źródłowej.
DR_URZEDU = {"ZUS": ["dr-04"], "KRUS": ["dr-04"], "KAS": ["dr-06"], "EJUSTICE": ["dr-14"]}
DR_KATEGORII = {
    "MS": [(r"Rejestr Karny|uzasadnienia|sprawców przestępstw", ["dr-03"]), (r"przemoc", ["dr-03", "dr-02"]),
           (r"ławnicy", ["dr-12"]), (r"praw wyborcz", ["dr-01"]), (r"transgraniczn|europejski nakaz", ["dr-14", "dr-02"]),
           (r"koszty sądowe", ["dr-02", "dr-12"]), (r".", ["dr-02"])],
    "BIZNES": [(r"Podatki", ["dr-06"]), (r"Proces budowlany|Transport|Środowisko", ["dr-09"]), (r"Praca i ubezp", ["dr-04"]),
               (r"Ochrona danych|Cyfrowo|Własność przem", ["dr-11"]), (r"Żywność", ["dr-10"]), (r"Towary strateg", ["dr-13"]),
               (r"transgraniczne", ["dr-14"]), (r"Rejestracja firmy|Rejestry i ewid|Odzyskiwanie", ["dr-02"]),
               (r"Uznawanie kwal|Uprawnienia zaw", ["dr-05", "dr-12"]), (r".", ["dr-05"])],
}


def dr_urzedu(z: str, e: dict) -> list[str]:
    if z in DR_URZEDU:
        return DR_URZEDU[z]
    for wz, dr in DR_KATEGORII.get(z, []):
        if re.search(wz, e.get("kategoria") or ""):
            return dr
    return []


def do_wypelnienia(e: dict) -> bool:
    """Formularz do wypełnienia: nie akt prawny, informacja, broszura, objaśnienie ani sama e-usługa."""
    if (e.get("typ") or "wzor") != "wzor":
        return False
    return not (e.get("rodzaj") or "").lower().startswith(("akt", "informac", "usług"))


def wlacz_urzad(z: str, katalog: str) -> str:
    """Rejestr urzędu z wyniku crawlera: teksty do KOPIE/teksty/<Z>/, sumy, dziedziny DR."""
    nowe = json.load(open(os.path.join(katalog, f"{z}.json"), encoding="utf-8"))
    nowe = nowe["wpisy"] if isinstance(nowe, dict) else nowe
    stare = {e["id"]: e for e in (wczytaj(z) or [])}
    cel = os.path.join(KOPIE, "teksty", z)
    os.makedirs(cel, exist_ok=True)
    uzyte, zachowane = set(), 0
    for e in nowe:
        e.pop("_pliki", None)
        if not (e.get("tytul") or "").strip():
            e["tytul"] = e.get("strona_tytul") or e.get("symbol") or e["id"]
        for f in e.get("pliki") or []:
            f.pop("sciezka", None)  # ścieżka w katalogu crawlera, nie w repozytorium
        poprzedni = stare.get(e["id"])
        # Serwer urzędu nie wydał teraz pliku, który wcześniej wydał: zostaje poprzednia kopia z ostrzeżeniem.
        if not e.get("pliki") and (e.get("bledy_pobierania") or e.get("blad")) and poprzedni and poprzedni.get("pliki"):
            for k in ("pliki", "tekst", "tekst_sha256", "odcisk"):
                if k in poprzedni:
                    e[k] = poprzedni[k]
            e["uwaga_pobrania"] = f"plik niedostępny {DZIS}; kopia z {poprzedni.get('pobrano')}"
            zachowane += 1
        elif e.get("tekst") and not str(e["tekst"]).startswith(f"teksty/{z}/"):
            zrodlo = os.path.join(katalog, e["tekst"])
            nazwa = os.path.basename(e["tekst"])
            shutil.copyfile(zrodlo, os.path.join(cel, nazwa))
            e["tekst"] = f"teksty/{z}/{nazwa}"
            e["tekst_sha256"] = hashlib.sha256(open(os.path.join(cel, nazwa), "rb").read()).hexdigest()
        if e.get("tekst"):
            uzyte.add(os.path.basename(e["tekst"]))
        e["dr"] = dr_urzedu(z, e)
    for nazwa in os.listdir(cel):
        if nazwa not in uzyte:
            os.remove(os.path.join(cel, nazwa))
    nowe.sort(key=lambda e: e["id"])
    json.dump({"zrodlo": z, "zbudowano": DZIS, "crawler": f"audyt-systemu-v4/scripts/wzory/{CRAWLER[z]}", "wpisy": nowe},
              open(os.path.join(ZBIOR, "rejestr", f"{z}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return f"{z}: {len(nowe)} wpisów, tekstów {len(uzyte)}, z poprzedniej kopii {zachowane}"


def wlacz_urzedy(args) -> int:
    for z in (args.zrodla.split(",") if args.zrodla else URZEDY):
        if os.path.exists(os.path.join(args.katalog, f"{z}.json")):
            print(wlacz_urzad(z, args.katalog))
    return 0


def aktualizuj_urzedy(args) -> int:
    """Crawler buduje zbiór w katalogu tymczasowym; rejestr przyjmowany, gdy nie ubyło > 10% wpisów."""
    kod = 0
    for z in (args.zrodla.split(",") if args.zrodla else URZEDY):
        skrypt = os.path.join(os.path.dirname(__file__), "wzory", CRAWLER[z])
        opcje = {"crawl_zus_krus.py": ["--tylko", z], "crawl_ms_biznes_ejustice.py": ["--zrodla", z]}.get(CRAWLER[z], [])
        with tempfile.TemporaryDirectory(prefix=f"lex-wzory-{z}-") as tmp:
            subprocess.run([sys.executable, "-I", skrypt, "--out", tmp, *opcje], cwd=tmp, timeout=4 * 3600,
                           env={**os.environ, "TMPDIR": tmp, "TEMP": tmp, "TMP": tmp})
            wynik = os.path.join(tmp, f"{z}.json")
            ile = len(json.load(open(wynik, encoding="utf-8"))) if os.path.exists(wynik) else 0
            stare = len(wczytaj(z) or [])
            if ile < 0.9 * stare:
                print(f"OSTRZEŻENIE {z}: crawler dał {ile} wpisów wobec {stare} - rejestr bez zmian (serwer urzędu niedostępny?)")
                kod = 1
                continue
            print(wlacz_urzad(z, tmp))
    return kod


# ── indeksy dziedzin ─────────────────────────────────────────────────────────────────────────
POCZ, KON = "<!-- wzory:start -->", "<!-- wzory:koniec -->"


def indeksy(args) -> int:
    """WZORY-URZEDOWE.md każdej dziedziny DR: wzory z rejestru DU (bez nie-dokumentów) i wzory urzędów.

    Odesłanie „Dz.U. R poz. P” w tabeli czyta indeks prawa aplikacji (core-law-index): pobiera akt,
    trzyma lokalną kopię i sprawdza zmiany codziennie. Treść między znacznikami jest generowana."""
    rej = wczytaj("DU") or []
    urz = {z: wczytaj(z) or [] for z in URZEDY}
    zmienione = 0
    for d in sorted(x for x in os.listdir(ROOT) if re.match(r"dr-\d\d-", x) and os.path.isfile(os.path.join(ROOT, x, "SKILL.md"))):
        kod = d[:5]
        wiersze = []
        for e in sorted((e for e in rej if kod in e["dr"] and e["rodzaj"] != "nie-dokument"), key=lambda e: e["tytul"]):
            y, p = e["eli"].split("/")[1:]
            tj = e.get("tekst_jednolity")
            ref = f"Dz.U. {tj.split('/')[1]} poz. {tj.split('/')[2]} t.j." if tj else f"Dz.U. {y} poz. {p}"
            zm = ", ".join(x.split("/", 1)[1] for x in e.get("zmiany_po_tj") or [])
            tyt = re.sub(r"^Rozporządzenie .+? z dnia \d{1,2} \S+ \d{4} r\. ", "", e["tytul"]).rstrip(".")
            moc = f" **{MOC[e['eli']]}**" if e["eli"] in MOC else ""
            wiersze.append(f"| {tyt[:220]}{moc} | {ref}{'; zm. po t.j.: ' + zm if zm else ''} | {e['rodzaj']} | `{e['id']}` |")
        u = []
        for z, lst in urz.items():
            grupy = Counter(grupa(z, e) for e in lst if kod in (e.get("dr") or []) and do_wypelnienia(e))
            for g, n in sorted(grupy.items()):
                u.append(f"| {z} | {g} | {n} | `indeks-{z}.md` → „## {g}” |")
        if not wiersze and not u:
            continue
        n_u = sum(int(w.split("|")[3]) for w in u)
        tresc = [POCZ, "", f"## Wzory urzędowe — {kod.upper()} ({len(wiersze)} z Dz.U., {n_u} z urzędów)", "",
                 "Generowane przez `audyt-systemu-v4/scripts/wzory_urzedowe.py indeksy` z rejestrów `JUR:wzory-urzedowe` "
                 f"(stan {DZIS}). Przed użyciem wzoru sprawdź aktualność: `isap_lookup` aktu (status, zmiany po t.j.) "
                 "albo `wzory_urzedowe.py sprawdz --online`; wzór zmieniony lub uchylony = ostrzeżenie w odpowiedzi, nie blokada.", ""]
        if wiersze:
            tresc += ["| Wzór (rozporządzenie) | Akt | Rodzaj | Rejestr |", "|---|---|---|---|", *wiersze, ""]
        if u:
            tresc += ["Formularze urzędów: pełna lista (symbol, tytuł, id w rejestrze) w `JUR:wzory-urzedowe`, plik i nagłówek z tabeli.", "",
                      "| Urząd | Kategoria | Formularzy | Gdzie |", "|---|---|---|---|", *u, ""]
        tresc.append(KON)
        plik = os.path.join(ROOT, d, "WZORY-URZEDOWE.md")
        stary = open(plik, encoding="utf-8").read() if os.path.exists(plik) else f"# {kod.upper()} — wzory urzędowe\n\n{POCZ}\n{KON}\n"
        nowy = re.sub(re.escape(POCZ) + r".*?" + re.escape(KON), lambda _: "\n".join(tresc), stary, flags=re.S)
        if nowy != stary:
            open(plik, "w", encoding="utf-8").write(nowy)
            zmienione += 1
        print(f"{d}: {len(wiersze)} wzorów Dz.U., {len(u)} formularzy urzędów")
    for z, lst in urz.items():
        if lst:
            indeks_urzedu(z, lst)
    print(f"indeksy: zmienione pliki {zmienione}")
    return 0


def grupa(z: str, e: dict) -> str:
    """Nagłówek indeksu urzędu: kategoria strony (ZUS: pierwszy człon ścieżki)."""
    k = (e.get("kategoria") or "inne").strip()
    return (k.split("/")[0] if z == "ZUS" else k).replace("|", "/")[:80]


def indeks_urzedu(z: str, lst: list[dict]) -> None:
    """indeks-<Z>.md w zbiorze: formularze do wypełnienia pogrupowane po kategoriach (nagłówki ##)."""
    grupy: dict[str, list[str]] = {}
    for e in sorted((e for e in lst if do_wypelnienia(e)), key=lambda e: (grupa(z, e), e.get("symbol") or "", e["tytul"])):
        tyt = re.sub(r"\s+", " ", e["tytul"])[:140].replace("|", "/")
        dr = ",".join(x[3:] for x in e.get("dr") or [])
        grupy.setdefault(grupa(z, e), []).append(f"| {e.get('symbol') or ''} | {tyt} | {dr} | `{e['id']}` |")
    tresc = [f"# Formularze {z} — indeks", "",
             f"Generowane przez `wzory_urzedowe.py indeksy` z `rejestr/{z}.json` (stan {DZIS}). Adres strony i pliku, suma "
             "SHA-256, podstawa prawna i data: wpis rejestru o danym id. Przed użyciem sprawdź stronę źródłową; "
             "zmiana = ostrzeżenie, nie blokada.", ""]
    for g, wiersze in grupy.items():
        tresc += [f"## {g}", "", "| Symbol | Tytuł | DR | Id |", "|---|---|---|---|", *wiersze, ""]
    open(os.path.join(ZBIOR, f"indeks-{z}.md"), "w", encoding="utf-8").write("\n".join(tresc))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sprawdz")
    s.add_argument("--online", action="store_true")
    s.add_argument("--strict", action="store_true")
    s.add_argument("--zrodla")
    s.add_argument("--raport")
    for name in ("buduj-du", "aktualizuj-du"):
        b = sub.add_parser(name)
        b.add_argument("--cache", default=os.path.expanduser("~/.cache/lex-wzory/pdf"))
    sub.add_parser("indeksy")
    w = sub.add_parser("wlacz-urzedy")
    w.add_argument("katalog")
    w.add_argument("--zrodla")
    sub.add_parser("aktualizuj-urzedy").add_argument("--zrodla")
    a = ap.parse_args()
    return {"sprawdz": sprawdz, "buduj-du": buduj_du, "aktualizuj-du": aktualizuj_du, "indeksy": indeksy,
            "wlacz-urzedy": wlacz_urzedy, "aktualizuj-urzedy": aktualizuj_urzedy}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
