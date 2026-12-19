#!/usr/bin/env python3
"""rejestr_twierdzen.py — deterministyczna kontrola pisma poza LLM (F-243, MOD-REJESTR-TWIERDZEN).

Polecenia (kod wyjścia: 0 = brak blokad, 1 = blokada, 2 = błąd użycia):

  cytaty     PISMO --zrodla PLIK|KATALOG ... [--potwierdzone PLIK]
                                               cytat w „…” musi dosłownie występować w źródle (RT-1)
  regresja   STARY NOWY [--akceptuj PLIK]       kotwice utracone między wersjami (RT-5)
  rejestr    PISMO --rejestr REJESTR.json       przyznania, pochodzenie faktów, role (RT-2, RT-3, RT-4)
  inwentarz  PISMO                              lista kotwic (sygnatury, przepisy, karty, daty, kwoty, cytaty, tabele)
  lista      PISMO --wyjscie LISTA.json [--wszystkie]
                                               twierdzenia ryzykowne do weryfikacji niezależnej (RT-9)
  werdykty   PISMO --lista LISTA.json --werdykty W.json --zrodla ...
                                               kompletność, aktualność i dowody werdyktów weryfikatora (RT-9)

Wejście: .docx, .txt, .md, .pdf (pdftotext). Skan bez warstwy tekstowej = brak tekstu: dołącz OCR.
Ograniczenia jawne: nie ocenia trafności tezy ani wierności parafrazy; dopasowanie cytatu jest
tekstowe (normalizacja diakrytyków i interpunkcji, „[…]” dzieli cytat na odcinki).
"""
import argparse
import difflib
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

MIESIACE = "stycznia|lutego|marca|kwietnia|maja|czerwca|lipca|sierpnia|września|października|listopada|grudnia"
KOTWICE = {
    "sygnatura": re.compile(
        r"\b(?:[IVXL]{1,5}\s+[A-Z][A-Za-z]{0,5}(?:-[A-Za-z]{1,3})?\s+\d{1,5}/\d{2}"
        r"|[A-Z][A-Za-z]{1,4}\s+\d{1,5}/\d{2}"
        r"|[A-Z]\.[IVX]{1,4}\.\s*\d{1,5}/\d{2}"
        r"|\d{4}-\d\.Ds\.\d+\.\d{4}(?:\.\w+)?"
        r"|RD/spr\s+\d+/\d{2})\b"),
    "przepis": re.compile(
        r"\bart\.\s*\d+[a-z]?[⁰¹²³⁴⁵⁶⁷⁸⁹]*(?:\s*§\s*\d+[⁰¹²³⁴⁵⁶⁷⁸⁹]*)?(?:\s*(?:ust|pkt)\.\s*\d+[a-z]?)?"
        r"(?:\s+(?:k\.p\.c|k\.c|k\.p|k\.k|k\.p\.k|k\.p\.a|k\.r\.o|k\.s\.h|p\.p\.s\.a)\.)?"),
    "karta": re.compile(r"\bk\.\s*\d{1,5}v?(?:\s*[–-]\s*\d{1,5}v?)?"),
    "data": re.compile(rf"\b\d{{1,2}}\s+(?:{MIESIACE})\s+\d{{4}}|\b\d{{1,2}}\.\d{{1,2}}\.\d{{4}}\b"),
    "kwota": re.compile(r"\b\d{1,3}(?:[ \u00a0]\d{3})*(?:,\d{2})?\s*zł"),
}
CYTAT = re.compile(r"„([^”]{2,})”|\"([^\"]{2,})\"")
PRAWNICZY = re.compile(r"\bart\.\s*\d|§\s*\d|wyrok|uchwał|orzeczeni|postanowieni|Kodeks|Zbi[oó]r Zasad|KERP|KEA|"
                       r"\b[IVXL]{1,5}\s+[A-Z][A-Za-z]{0,5}\s+\d+/\d{2}|\b[A-Z]{2,4}\s+\d+/\d{2}")
ODCINKI = re.compile(r"\[(?:…|\.\.\.)\]|\(…\)|…|\[[^\]]{0,8}\]")
SKROTY = {"adw", "r.pr", "pr", "prof", "dr", "mgr", "sp", "ul", "nr", "tzw", "np", "m.in", "św", "zob", "por",
          "ok", "tj", "j", "s", "k", "r", "art", "ust", "pkt", "poz", "lit", "t", "z", "o.o", "sp.k", "red"}
STOP = {"i", "w", "z", "na", "do", "o", "że", "się", "nie", "a", "to", "jest", "od", "po", "przez", "jak", "oraz",
        "lub", "ze", "co", "ten", "ta", "te", "tego", "tej", "jej", "jego", "ich", "u", "dla", "przy", "r"}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.replace("ł", "l").replace("Ł", "L"))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return " ".join(re.sub(r"[^0-9a-z]+", " ", s).split())


def czytaj(path: Path) -> str:
    suf = path.suffix.lower()
    if suf == ".docx":
        import docx  # python-docx
        from docx.table import Table
        from docx.text.paragraph import Paragraph
        d = docx.Document(str(path))
        out = []
        for el in d.element.body.iterchildren():
            tag = el.tag.rsplit("}", 1)[-1]
            if tag == "p":
                out.append(Paragraph(el, d).text)
            elif tag == "tbl":
                t = Table(el, d)
                rows = [" | ".join(c.text for c in r.cells) for r in t.rows]
                out.append("\n".join(["[TABELA] " + rows[0]] + rows[1:] if rows else []))
        return "\n".join(out)
    if suf == ".pdf":
        try:
            return subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True,
                                  text=True, timeout=120).stdout
        except (OSError, subprocess.SubprocessError):
            return ""
    return path.read_text(encoding="utf-8", errors="ignore")


def zrodla(paths):
    out = {}
    for p in paths:
        p = Path(p)
        pliki = [p] if p.is_file() else sorted(x for x in p.rglob("*") if x.is_file())
        for f in pliki:
            if f.suffix.lower() in {".docx", ".txt", ".md", ".pdf", ".html", ".htm"}:
                t = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", czytaj(f))
                out[str(f)] = " " + norm(t) + " "
    return out


def zdania(text: str):
    wynik = []
    for akapit in text.split("\n"):
        kawalki = re.split(r"(?<=[.;!?])\s+(?=[A-ZĄĆĘŁŃÓŚŹŻ„])", akapit.strip())
        bufor = ""
        for k in kawalki:
            bufor = f"{bufor} {k}".strip() if bufor else k
            ostatnie = re.findall(r"([\w.]+)\.$", bufor)
            # skrót albo inicjał imienia („M. Koroleva”): zdanie trwa dalej
            if ostatnie and (ostatnie[0].lower() in SKROTY or re.fullmatch(r"[A-ZĄĆĘŁŃÓŚŹŻ]", ostatnie[0])):
                continue
            if bufor:
                wynik.append(bufor)
            bufor = ""
        if bufor:
            wynik.append(bufor)
    return [z for z in wynik if z.strip()]


# ---------- RT-1: cytaty ----------
def sprawdz_odcinek(seg, zr):
    klucz = " " + seg + " "
    trafione = [f for f, t in zr.items() if klucz in t]
    if trafione:
        return "ZGODNY", trafione, ""
    q = seg.split()
    najlepszy, plik, fragment = 0.0, "", ""
    kotwice = sorted(set(q), key=len, reverse=True)[:3]
    for f, t in zr.items():
        tok = t.split()
        for kot in kotwice:
            j = q.index(kot)
            for i in [i for i, w in enumerate(tok) if w == kot][:300]:
                okno = " ".join(tok[max(0, i - j - 3): i - j + len(q) + 3])
                sm = difflib.SequenceMatcher(None, seg, okno, autojunk=False)
                r = sum(b.size for b in sm.get_matching_blocks()) / max(1, len(seg))
                if r > najlepszy:
                    najlepszy, plik, fragment = r, f, okno
    if najlepszy >= 0.9:
        return "ZBLIZONY", [plik], fragment
    return "BRAK", [], fragment if najlepszy >= 0.6 else ""


def cytaty(text, zr, potwierdzone=()):
    wyniki = []
    for zd in zdania(text):
        for m in CYTAT.finditer(zd):
            q = m.group(1) or m.group(2)
            odcinki = [norm(x) for x in ODCINKI.split(q)]
            odcinki = [o for o in odcinki if len(o.split()) >= 3]
            if not odcinki:
                continue
            statusy = [sprawdz_odcinek(o, zr) for o in odcinki]
            if any(norm(q).startswith(p) or p in norm(q) for p in potwierdzone if p):
                wyniki.append({"cytat": q, "status": "POTWIERDZONY", "zrodla": ["--potwierdzone"],
                               "podobny_fragment": "", "zdanie": zd[:220]})
                continue
            if all(s[0] == "ZGODNY" for s in statusy):
                wspolne = set(statusy[0][1]).intersection(*[set(s[1]) for s in statusy[1:]]) or set(statusy[0][1])
                st = "ZGODNY"
            elif any(s[0] == "BRAK" for s in statusy):
                st = "PRAWNICZY" if PRAWNICZY.search(zd) else "BRAK"
                wspolne = set()
            else:
                st, wspolne = "ZBLIZONY", {f for s in statusy for f in s[1]}
            wyniki.append({"cytat": q, "status": st, "zrodla": sorted(os.path.basename(f) for f in wspolne),
                           "podobny_fragment": next((s[2] for s in statusy if s[2]), ""), "zdanie": zd[:220]})
    return wyniki


# ---------- RT-5: regresja ----------
def inwentarz(text):
    inw = {k: sorted({re.sub(r"\s+", " ", m.group(0)).strip() for m in r.finditer(text)}) for k, r in KOTWICE.items()}
    inw["cytat"] = sorted({(m.group(1) or m.group(2)).strip() for m in CYTAT.finditer(text)
                           if len(norm(m.group(1) or m.group(2)).split()) >= 3})
    inw["tabela"] = sorted({l[len("[TABELA] "):].strip() for l in text.split("\n") if l.startswith("[TABELA] ")})
    return inw


def zaakceptowane(path, opcja="--akceptuj"):
    if not path:
        return []
    out = []
    for nr, linia in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if not linia.strip() or linia.lstrip().startswith("#"):
            continue
        if "|" not in linia or not linia.split("|", 1)[1].strip():
            raise SystemExit(f"BŁĄD: {opcja} wiersz {nr}: wymagany format 'pozycja | uzasadnienie'")
        out.append(norm(linia.split("|", 1)[0]))
    return out


def regresja(stary, nowy, akcept):
    a, b = inwentarz(stary), inwentarz(nowy)
    bn = {k: {norm(x) for x in v} for k, v in b.items()}
    nowy_n = " " + norm(nowy) + " "
    utracone = []
    for k, v in a.items():
        for x in v:
            nx = norm(x)
            if nx in bn[k] or (k != "tabela" and f" {nx} " in nowy_n):
                continue
            ok = any(z and (nx.startswith(z) or z in nx) for z in akcept)
            utracone.append({"rodzaj": k, "pozycja": x, "zaakceptowane": ok})
    nowe_zd = [set(norm(z).split()) - STOP for z in zdania(nowy)]
    watpliwe = []
    for z in zdania(stary):
        t = set(norm(z).split()) - STOP
        if len(t) < 8:
            continue
        pokrycie = max((len(t & n) / len(t) for n in nowe_zd), default=0.0)
        if pokrycie < 0.5 and not any(x and x in norm(z) for x in akcept):
            watpliwe.append({"zdanie": z[:240], "pokrycie": round(pokrycie, 2)})
    return utracone, watpliwe


# ---------- RT-2/3/4: rejestr sprawy ----------
def ma_kwalifikator(zd, kw):
    n = " " + norm(zd) + " "
    return any(f" {norm(k)} " in n for k in kw)


def rejestr(text, rej):
    trafienia = []
    zds = zdania(text)
    for s in rej.get("sprawy_rownolegle", []):
        for wz in s.get("ryzykowne", []):
            r = re.compile(wz, re.I)
            for zd in zds:
                if r.search(zd) and not ma_kwalifikator(zd, s.get("kwalifikatory", [])):
                    trafienia.append({"bramka": "RT-4 PRZYZNANIE", "sprawa": s.get("sygnatura", ""),
                                      "stanowisko": s.get("stanowisko", ""), "zdanie": zd[:240]})
    for f in rej.get("fakty", []):
        if f.get("pochodzenie", "").upper() not in {"OSWIADCZENIE_STRONY", "OŚWIADCZENIE_STRONY"}:
            continue
        r = re.compile(f["wzorzec"], re.I)
        for zd in zds:
            if r.search(zd) and not ma_kwalifikator(zd, f.get("kwalifikatory", [])):
                trafienia.append({"bramka": "RT-3 POCHODZENIE", "fakt": f.get("id", ""), "zdanie": zd[:240]})
    for o in rej.get("role", []):
        osoba = re.compile(o["osoba"], re.I)
        zakaz = re.compile("|".join(o.get("zakazane_role", [])) or r"(?!x)x", re.I)
        for zd in zds:
            for m in osoba.finditer(zd):
                okno = zd[max(0, m.start() - 40): m.end() + 40]
                if zakaz.search(okno):
                    trafienia.append({"bramka": "RT-2 ROLA", "osoba": m.group(0), "rola": o.get("rola", ""),
                                      "zdanie": zd[:240]})
                    break
    return trafienia


# ---------- RT-9: lista weryfikacji niezależnej i kontrola werdyktów ----------
# Wybór zdań: ogólne klasy ryzyka (nie słowa jednej sprawy). Źródła: Dhuliawala i in. 2024 (CoVe, weryfikacja
# rozłożona), Min i in. 2023 (FActScore, fakty atomowe), Long i Christensen 2008 (intensyfikatory), art. 126 § 1
# pkt 5 k.p.c. (dowód dla każdego faktu), art. 229–230 k.p.c. (przyznanie ≠ niezaprzeczenie).
_PODMIOT = (r"(pozwan\w*|powod\w*|powód|pełnomocni\w*|sąd\w*|prokurat\w*|rzeczni\w*|świad\w*|biegł\w*|prezes\w*"
            r"|kancelari\w*|adw\.|r\.\s?pr\.|organ\w*|stron\w*|pracodawc\w*)")
_RAPORT = (r"(oświadcz\w*|przyzna\w*|przyznał\w*|zaprzecz\w*|poda\w*|podał\w*|wskaz\w*|twierdz\w*|stwierdz\w*|uzna\w*"
           r"|uznał\w*|odnotow\w*|przytocz\w*|potwierdz\w*|zrezygnow\w*|kwestionu\w*|zarzuc\w*|zleci\w*|zlecił\w*"
           r"|odni[oe]s\w*|odniósł|ujawni\w*|wymieni\w*|powołuj\w*|powołał\w*|zapowiad\w*|żąda\w*|sporządzi\w*|działa\w*)")
# F-246: przypisanie stanowiska w formie rzeczownikowej („Zastrzeżenie, że…”, „stanowisko, iż…”) — bez czasownika
# z _RAPORT; takie zdanie z nieistniejącym twierdzeniem przeciwnika przeszło wcześniej bez flagi.
_ATRYB_NOM = (r"\b(zastrzeżeni\w*|stanowisk\w*|twierdzeni\w*|argument\w*|zarzut\w*|tez[aęy]|zapewnieni\w*"
              r"|oświadczeni\w*|deklaracj\w*|przyznani\w*|wywód|wywod\w*|obron\w*)\b,?\s+(że|iż|jakoby)\b")
FLAGI = {
    "ATRYBUCJA": (re.compile(rf"\b{_PODMIOT}\b.{{0,80}}\b{_RAPORT}\b|\b{_RAPORT}\b.{{0,40}}\b{_PODMIOT}\b|{_ATRYB_NOM}", re.I),
                  "Kto to powiedział lub zrobił, gdzie (karta, strona) i czy źródło mówi dokładnie to, ten podmiot, "
                  "tym czasownikiem (przyznał / nie zaprzeczył / twierdzi / zlecił)?"),
    "ORZECZENIE": (re.compile(r"(\b[IVXL]{1,5}\s+[A-Z][A-Za-z]{0,5}\s+\d+/\d{2}|[A-Z]\.[IVX]+\.\s*\d+/\d{2}|\bwyrok\w*"
                              r"|orzeczeni\w*|uchwał\w*|w tamtej sprawie|w sprawie tej|w sprawie, w której)", re.I),
                   "Jaki był wynik sprawy, czyj to pogląd (sąd orzekający czy referowany), jaki stan faktyczny; "
                   "czy opis i teza są wierne pełnemu tekstowi?"),
    "INTENSYFIKATOR": (re.compile(r"\b(w całości|całkowici\w*|zupełni\w*|wyłącznie|oczywist\w*|niewątpliw\w*|bezsporn\w*"
                                  r"|bezsprzeczn\w*|jednoznaczn\w*|rażąc\w*|zawsze|nigdy|żadn\w*|nikt\w*|ogranicza się"
                                  r"|wykazuje|dowodzi|przesądza|z wewnątrz|co najmniej|jedyn\w*|wszyscy|wszystk\w*)\b", re.I),
                       "Czy źródła uzasadniają słowo mocne lub absolutne? Jeśli nie, podaj słabsze brzmienie."),
    "MILCZENIE": (re.compile(r"\bnie\s+(odni[oe]sł\w*|odniósł|odnosz\w*|odnosi|zaprzecz\w*|wskaza\w*|wskazuj\w*|podal\w*"
                             r"|podał\w*|poda\w*|ujawni\w*|kwestionu\w*|twierdz\w*)|\b(pomin\w*|pomija\w*|przemilcz\w*)\b", re.I),
                  "Czy druga strona rzeczywiście się nie odniosła (przeszukaj całe jej pisma)? Milczenie nie jest "
                  "przyznaniem (art. 229–230 k.p.c.)."),
    "FORMA_PRAWNA": (re.compile(r"art\.\s*\d+\S*\s*(?:§\s*\d+\S*\s*)?k\.\w+\.|przestępstw\w*\s+\w+|\b(zezwol\w*|zarządz\w*"
                                r"|dopuszcz\w*)\b", re.I),
                     "Czy przepis i instytucja są nazwane zgodnie z brzmieniem przepisu (kto, co, w jakiej formie)?"),
    "OCENA_SKUTKU": (re.compile(r"\b(nie ma (więc |zatem )?znaczenia|bez znaczenia|nie rozstrzyga|jest nietrafn\w*"
                                r"|jest bezzasadn\w*|nie może\w* uzasadniać)\b", re.I),
                     "Czy ocena skutku prawnego wynika z przepisu lub orzeczenia, a nie tylko z tezy autora?"),
}
_ODWOLANIE = re.compile(r"\b(dowód|dowody|zał\.|załącznik\w*|pismo z|pisma z|protok\w+|wiadomoś\w+ z|wezwani\w+ z"
                        r"|s\.\s*\d|pkt\s+[IVX]+|wnios\w+ nr)", re.I)
BEZ_DOWODU = ("BEZ_DOWODU", "Twierdzenie o zdarzeniu z datą bez wskazania dowodu (art. 126 § 1 pkt 5 k.p.c.): "
              "jaki dowód je wykazuje, czy pochodzi tylko z relacji strony?")


def odcisk(zd):
    return hashlib.sha1(norm(zd).encode()).hexdigest()[:12]


def flagi_zdania(zd):
    f = [k for k, (r, _) in FLAGI.items() if r.search(zd)]
    if KOTWICE["data"].search(zd) and not (KOTWICE["karta"].search(zd) or _ODWOLANIE.search(zd)):
        f.append(BEZ_DOWODU[0])
    return f


def lista(text, wszystkie=False):
    pytania = {k: q for k, (_, q) in FLAGI.items()}
    pytania[BEZ_DOWODU[0]] = BEZ_DOWODU[1]
    out = []
    for zd in zdania(text):
        if len(zd.split()) < 5 or zd.startswith("[TABELA] ") and len(zd) < 40:
            continue
        f = flagi_zdania(zd)
        if f or wszystkie:
            out.append({"id": f"T{len(out) + 1:03d}", "odcisk": odcisk(zd), "zdanie": zd, "flagi": f,
                        "pytania": [pytania[x] for x in f] or ["Czy twierdzenie wynika ze źródeł?"]})
    return out


WERDYKTY = {"POPARTE", "CZESCIOWO", "NIEPOPARTE", "BRAK_DOSTEPU"}
# Dowód weryfikatora bywa sklejony z kilku miejsc („||”, „…”, „[…]”, „/”) i ma szum OCR: blokuje dopiero
# dowód, którego żaden odcinek (≥ 4 słowa) nie występuje w aktach; odcinki częściowo znalezione są raportowane.
_DOWOD_PODZIAL = re.compile(r"\|\||\.\.\.|…|\[[^\]]*\]|\s/\s|;\s|„|”|\(OCR[^)]*\)")


def werdykty(text, lst, wer, zr):
    """Kontrola werdyktów: aktualność (odcisk zdania), kompletność, dowód POPARTE dosłownie w źródle."""
    biezace = {odcisk(zd) for zd in zdania(text)}
    po_id = {x["id"]: x for x in lst}
    w_id = {w.get("id"): w for w in wer}
    problemy, stat, czesciowe = [], {k: 0 for k in WERDYKTY}, []
    for x in lst:
        if x["odcisk"] not in biezace:
            continue  # zdanie zmienione albo usunięte: werdykt nieaktualny, nowe zdanie trafi do nowej listy
        w = w_id.get(x["id"])
        if not w:
            problemy.append({"id": x["id"], "problem": "BRAK WERDYKTU", "zdanie": x["zdanie"][:200]})
            continue
        v = str(w.get("werdykt", "")).upper()
        if v not in WERDYKTY:
            problemy.append({"id": x["id"], "problem": f"NIEZNANY WERDYKT {v}"})
            continue
        stat[v] += 1
        if v in {"CZESCIOWO", "NIEPOPARTE"}:
            problemy.append({"id": x["id"], "problem": v, "zdanie": x["zdanie"][:200],
                             "poprawka": str(w.get("poprawka", ""))[:300]})
        elif v == "POPARTE":
            dowod, zrodlo = str(w.get("dowod", "")), str(w.get("zrodlo", ""))
            if re.search(r"https?://", zrodlo) and len(norm(dowod).split()) >= 3:
                continue  # źródło zewnętrzne (ELI, orzeczenie): adres jawny, dowodu nie da się sprawdzić offline
            odc = [o for o in (norm(s) for s in _DOWOD_PODZIAL.split(dowod)) if len(o.split()) >= 4]
            if not odc:
                problemy.append({"id": x["id"], "problem": "POPARTE BEZ DOWODU", "zdanie": x["zdanie"][:200]})
                continue
            znalezione = sum(sprawdz_odcinek(o, zr)[0] != "BRAK" for o in odc)
            if not znalezione:
                problemy.append({"id": x["id"], "problem": "DOWÓD NIE WYSTĘPUJE W ŹRÓDŁACH", "dowod": dowod[:200]})
            elif znalezione < len(odc):
                czesciowe.append(x["id"])
    nieaktualne = sum(1 for x in lst if x["odcisk"] not in biezace)
    nowe = [zd for zd in zdania(text) if flagi_zdania(zd) and len(zd.split()) >= 5
            and odcisk(zd) not in {x["odcisk"] for x in lst}]
    for zd in nowe:
        problemy.append({"id": "-", "problem": "ZDANIE SPOZA LISTY (nowe lub zmienione)", "zdanie": zd[:200]})
    ocenione = sum(stat[k] for k in ("POPARTE", "CZESCIOWO", "NIEPOPARTE"))
    wsk = round(stat["POPARTE"] / ocenione, 3) if ocenione else None
    return problemy, stat, nieaktualne, wsk, czesciowe


def drukuj(obiekt, jako_json):
    if jako_json:
        print(json.dumps(obiekt, ensure_ascii=False, indent=1))
        return
    for k, v in obiekt.items():
        if isinstance(v, list):
            print(f"## {k} ({len(v)})")
            for x in v:
                print("  - " + "; ".join(f"{a}: {b}" for a, b in x.items()) if isinstance(x, dict) else f"  - {x}")
        else:
            print(f"{k}: {v}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json", action="store_true")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("cytaty"); c.add_argument("pismo"); c.add_argument("--zrodla", nargs="+", required=True)
    c.add_argument("--scisle", action="store_true", help="ZBLIZONY i PRAWNICZY też blokują")
    c.add_argument("--potwierdzone", help="plik 'cytat | gdzie sprawdzono (dokument, strona/karta, skan)'")
    r = sub.add_parser("regresja"); r.add_argument("stary"); r.add_argument("nowy"); r.add_argument("--akceptuj")
    r.add_argument("--scisle", action="store_true", help="zdania bez odpowiednika też blokują")
    j = sub.add_parser("rejestr"); j.add_argument("pismo"); j.add_argument("--rejestr", required=True)
    i = sub.add_parser("inwentarz"); i.add_argument("pismo")
    li = sub.add_parser("lista"); li.add_argument("pismo"); li.add_argument("--wyjscie", required=True)
    li.add_argument("--wszystkie", action="store_true", help="każde zdanie (tryb FActScore), nie tylko ryzykowne")
    w = sub.add_parser("werdykty"); w.add_argument("pismo"); w.add_argument("--lista", required=True)
    w.add_argument("--werdykty", required=True); w.add_argument("--zrodla", nargs="+", required=True)
    a = ap.parse_args(argv)

    if a.cmd == "inwentarz":
        drukuj(inwentarz(czytaj(Path(a.pismo))), a.json)
        return 0
    if a.cmd == "lista":
        lst = lista(czytaj(Path(a.pismo)), a.wszystkie)
        Path(a.wyjscie).write_text(json.dumps(lst, ensure_ascii=False, indent=1), encoding="utf-8")
        from collections import Counter
        drukuj({"flagi": [f"{k}: {v}" for k, v in Counter(f for x in lst for f in x["flagi"]).most_common()],
                "WYNIK": f"twierdzeń do weryfikacji {len(lst)} -> {a.wyjscie}"}, a.json)
        return 0
    if a.cmd == "werdykty":
        zr = zrodla(a.zrodla)
        lst = json.loads(Path(a.lista).read_text(encoding="utf-8"))
        wer = json.loads(Path(a.werdykty).read_text(encoding="utf-8"))
        p, stat, stare, wsk, czesc = werdykty(czytaj(Path(a.pismo)), lst, wer, zr)
        drukuj({"problemy": p, "statystyka": [f"{k}: {v}" for k, v in stat.items()],
                "dowod_czesciowo_w_aktach": czesc,
                "WYNIK": f"{'BLOKADA' if p else 'OK'} — problemów {len(p)}, werdyktów nieaktualnych {stare}, "
                         f"wskaźnik poparcia {wsk}"}, a.json)
        return 1 if p else 0
    if a.cmd == "cytaty":
        zr = zrodla(a.zrodla)
        if not zr:
            print("BŁĄD: brak czytelnych źródeł", file=sys.stderr)
            return 2
        w = cytaty(czytaj(Path(a.pismo)), zr, zaakceptowane(a.potwierdzone, "--potwierdzone"))
        blok = [x for x in w if x["status"] == "BRAK" or (a.scisle and x["status"] in {"ZBLIZONY", "PRAWNICZY"})]
        drukuj({"cytaty": w, "WYNIK": f"{'BLOKADA' if blok else 'OK'} — cytatów {len(w)}, "
                f"BRAK {sum(x['status'] == 'BRAK' for x in w)}, ZBLIZONY {sum(x['status'] == 'ZBLIZONY' for x in w)}, "
                f"PRAWNICZY {sum(x['status'] == 'PRAWNICZY' for x in w)}"}, a.json)
        return 1 if blok else 0
    if a.cmd == "regresja":
        u, z = regresja(czytaj(Path(a.stary)), czytaj(Path(a.nowy)), zaakceptowane(a.akceptuj))
        blok = [x for x in u if not x["zaakceptowane"]] or (a.scisle and z)
        drukuj({"utracone_kotwice": u, "zdania_bez_odpowiednika": z,
                "WYNIK": f"{'BLOKADA' if blok else 'OK'} — utracone kotwice {len(u)} "
                         f"(niezaakceptowane {sum(not x['zaakceptowane'] for x in u)}), zdania do przeglądu {len(z)}"},
               a.json)
        return 1 if blok else 0
    rej = json.loads(Path(a.rejestr).read_text(encoding="utf-8"))
    t = rejestr(czytaj(Path(a.pismo)), rej)
    drukuj({"trafienia": t, "WYNIK": f"{'BLOKADA' if t else 'OK'} — trafień {len(t)}"}, a.json)
    return 1 if t else 0


if __name__ == "__main__":
    sys.exit(main())
