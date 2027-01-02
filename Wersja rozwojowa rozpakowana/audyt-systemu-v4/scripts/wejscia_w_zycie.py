#!/usr/bin/env python3
"""Wejście w życie każdego nowego aktu (METODYKA W-11): etapy z przepisu końcowego, moduły, kalendarz, kwoty na rok.

Pozostałe kontrole idą od aktów, które moduły już mają. Ta idzie od Dziennika Ustaw: każda ustawa i każde
rozporządzenie ogłoszone od ostatniego przebiegu jest czytane raz — wszystkie daty wejścia w życie (także wyjątki
dla pojedynczych jednostek) trafiają do references/WEJSCIA-W-ZYCIE.json, a z rejestru powstają:
  prawo-polskie-v2/krajowe/shared/KALENDARZ-WEJSC-W-ZYCIE.md   weszło (60 dni), wejdzie, data nieustalona
  prawo-polskie-v2/krajowe/shared/WARTOSCI-ROCZNE.md           kwoty ogłoszone na rok albo kwartał, słowami obwieszczenia
Znaleziska:
  WEJSCIE_BRAK     nowa ustawa albo zmiana aktu powołanego w skillach, o której nie mówi żaden plik skilli
  WEJSCIE_ETAP     skille znają ustawę, ale żaden plik nie podaje daty tego etapu
  WEJSCIE_ROZP     rozporządzenie zmienia albo zastępuje rozporządzenie powołane w skillach, a samo nie jest powołane
  KWOTA_BRAK       minął zwykły termin kolejnego obwieszczenia (miesiąc, kwartał, pół roku, rok)
  KWOTA_STARA      plik powołuje starsze obwieszczenie, a nie najnowsze
Obsługa znaleziska: odczyt aktu w ELI, zapis w module (W-2…W-6) albo `--poza-zakresem RRRR/poz "powód"`
(jeden etap: `RRRR/poz@RRRR-MM-DD`).
  --zapisz   pobiera nowe akty z ELI i zapisuje rejestr, kalendarz i kwoty
  --sprawdz  bez sieci: rejestr wobec modułów na dzień rejestru (T62)
Kod wyjścia: 0 brak znalezisk, 1 znaleziska, 2 błąd ELI.
"""
from __future__ import annotations

import argparse
import calendar
import datetime as dt
import json
import re
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_nowelizacje import MONTHS, amendment_text, eli_json, expand_tags  # noqa: E402

SHARED = "prawo-polskie-v2/krajowe/shared"
REJESTR = "audyt-systemu-v4/references/WEJSCIA-W-ZYCIE.json"
KALENDARZ = f"{SHARED}/KALENDARZ-WEJSC-W-ZYCIE.md"
KWOTY = f"{SHARED}/WARTOSCI-ROCZNE.md"
WSTECZ = 60  # dni po wejściu w życie, przez które etap jest pokazywany i sprawdzany
# Listy i dzienniki nie są treścią: akt zapisany tylko tam nie jest wprowadzony do skilli.
NIE_TRESC = re.compile(r"(^|/)(audyt-systemu-v4|jurysdykcje)/|KATALOG-TJ|REJESTR-ZMIAN|ZMIANY-OD-AKT|PROJEKTY-W-TOKU|CHANGELOG"
                       r"|KALENDARZ-WEJSC|WARTOSCI-ROCZNE|ISAP-METRYKI|HISTORIA")
LICZBY = {"jednego": 1, "dwóch": 2, "trzech": 3, "czterech": 4, "pięciu": 5, "sześciu": 6, "dziewięciu": 9, "dwunastu": 12}
ILE = r"(?:(\d+|" + "|".join(LICZBY) + r")\s+)?"
MIES = r"(dni|miesiąca|miesięcy|roku|lat|tygodnia|tygodni)(?:\s+i\s+(\d+)\s+miesi\w+)?"


def _ile(x: str | None) -> int:
    return 1 if not x else int(x) if x.isdigit() else LICZBY[x]


def plus_miesiace(d: dt.date, n: int) -> dt.date:
    y, m = divmod(d.month - 1 + n, 12)
    y, m = d.year + y, m + 1
    return dt.date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def daty(frag: str, ogl: dt.date, wejscie: dt.date | None = None) -> list[tuple[int, str]]:
    """Daty wejścia w życie we fragmencie przepisu końcowego, w kolejności występowania: [(pozycja, data)]."""
    out = []
    frag = re.sub(r"z\s+mocą\s+od\s+dnia\s+(?:\d{1,2}\s+\w+\s+\d{4}\s*r\.|\w+)", lambda m: " " * len(m.group(0)), frag)
    for m in re.finditer(r"(?:z\s+dniem|od\s+dnia|w\s+dniu)\s+(\d{1,2})\s+(" + "|".join(MONTHS) + r")\s+(\d{4})\s*r\.", frag):
        out.append((m.start(), dt.date(int(m[3]), MONTHS.index(m[2]) + 1, int(m[1]))))
    for m in re.finditer(r"pierwszego\s+dnia\s+miesiąca\s+następującego\s+po\s+(?:miesiącu\s+ogłoszenia|upływie\s+" + ILE
                         + r"miesi\w+\s+od\s+(?:dnia\s+|miesiąca\s+)?ogłoszenia)", frag):
        n = 0 if "miesiącu" in m.group(0) else _ile(m[1])
        out.append((m.start(), plus_miesiace(ogl.replace(day=1), n + 1)))
    for m in re.finditer(r"(?<!następującego )po\s+upływie\s+" + ILE + MIES
                         + r"\s+od\s+(?:dnia\s+)?(?:(?:jej\s+|jego\s+)?(ogłoszenia)|wejścia\s+w\s+życie\s+(?:niniejsze\w+\s+)?(?:ustawy|rozporządzenia))", frag):
        n, j, od = _ile(m[1]), m[2], ogl if m[4] else wejscie
        if not od:
            continue
        d = (od + dt.timedelta(days=n * (7 if j.startswith("tyg") else 1)) if j[0] in "dt"
             else plus_miesiace(od, n * (12 if j in ("roku", "lat") else 1) + int(m[3] or 0)))
        out.append((m.start(), d + dt.timedelta(days=1)))  # dnia zdarzenia się nie liczy (art. 111 § 2 KC)
    for m in re.finditer(r"(?:z\s+dniem\s+(?:następującym|następnym)|następnego\s+dnia)\s+po\s+dniu\s+ogłoszenia", frag):
        out.append((m.start(), ogl + dt.timedelta(days=1)))
    for m in re.finditer(r"z\s+dniem\s+ogłoszenia", frag):
        out.append((m.start(), ogl))
    return [(p, d.isoformat()) for p, d in sorted(out)]


KONCOWY = re.compile(r"(?:Art\.\s*\d+[a-z]*\.|§\s*\d+[a-z]*\.)\s*(?:1\.\s*)?(?:Ustawa|Rozporządzenie|Przepisy\s+ustawy)[^.;:]{0,60}?"
                     r"\s+wchodz[ią]\w*\s+w\s+życie")
PRZYPIS = re.compile(r"\s\d{1,3}\)\s+(?:Zmian[ya]|Niniejsz\w+|Dodan\w|W\s+brzmieniu|Ten\s+załącznik)\s(?:(?!Dziennik Ustaw).){0,2500}?(?=Dziennik Ustaw\s+[–-])", re.S)


def punkty(t: str) -> list[str]:
    """Punkty 1), 2), 3)… kolejno; liczby w treści punktu nie otwierają nowego."""
    poz, od = [], 0
    while m := re.compile(rf"(?:^|[;,–]\s*(?:oraz\s+)?|\s){len(poz) + 1}\)\s").search(t, od):
        poz.append((m.start(), m.end()))
        od = m.end()
    return [t[b:poz[i + 1][0] if i + 1 < len(poz) else len(t)] for i, (_, b) in enumerate(poz)] or [t]


def etapy(tekst: str, ogl: dt.date) -> list[list[str]]:
    """[[data albo "?", jednostki]] z ostatniego przepisu „… wchodzi w życie …”; pierwsza pozycja to całość aktu."""
    t = PRZYPIS.sub(" ", tekst.replace("\u00ad", "") + " ")
    t = re.sub(r"Dziennik Ustaw\s+[–-]\s*\d+\s*[–-]\s*Poz\.\s*\d+|©\s*Kancelaria Sejmu\s+s\.\s*\d+/\d+", " ", t)
    t = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", t)
    t = re.sub(r"\s+", " ", t)
    wsz = list(KONCOWY.finditer(t))
    if not wsz:
        return [["?", "całość"]]
    f = t[wsz[-1].start():wsz[-1].start() + 15000]
    f = re.split(r"Prezydent Rzeczypospolitej Polskiej:|Prezes Rady Ministrów:|(?:Minister|Ministra)[^.;:]{3,90}: (?:wz\. )?[A-ZŁŚŻ]\.|\s\d{1,3}\) (?:Niniejsz|Zmian[ya] |Minister )", f)[0]
    czesci = re.split(r",?\s*z\s+wyjątkiem:?\s*", f, maxsplit=1)
    d = daty(czesci[0], ogl)
    out = [[d[0][1] if d else "?", "całość"]]
    if len(czesci) == 1:
        return out
    wejscie = dt.date.fromisoformat(out[0][0]) if d else None
    czekaja: list[str] = []  # „1) …, 2) … – które wchodzą w życie z dniem …”: jedna data dla kilku punktów
    for p in punkty(czesci[1]):
        p = p.strip(" ,;:–-")
        if len(p) < 5:
            continue
        ds = daty(p, ogl, wejscie)
        if not ds and "wchodz" not in p:
            czekaja.append(p[:300])
            continue
        if not ds:
            out += [["?", x] for x in czekaja] + [["?", p[:300]]]
            czekaja = []
            continue
        out += [[ds[0][1], x] for x in czekaja]
        czekaja = []
        od = 0
        for poz, data in ds:
            j = re.sub(r",?\s*(?:który|która|które)\s+wchodz\w*(?:\s+w\s+życie)?\s*$", "", p[od:poz].rstrip()).strip(" ,;")
            j = re.sub(r"^r?\.?,?\s*(?:oraz|i)\s+", "", j)
            out.append([data, j[:300] or "jednostki: przepis końcowy"])
            koniec = re.compile(r"\d{4}\s*r\.|ogłoszenia").search(p, poz)
            od = koniec.end() if koniec else len(p)
    return out + [["?", x] for x in czekaja]


def zapis_daty(d: str) -> re.Pattern:
    y, m, k = d.split("-")
    return re.compile(rf"{d}|(?<!\d)0?{int(k)}\.0?{int(m)}\.{y}|(?<!\d)0?{int(k)}\s+{MONTHS[int(m) - 1]}\s+{y}")


class Skille:
    """Które pliki skilli powołują dany akt: „2026/1476”, „2026 r. poz. 1476”, lista „2026/473, 830”."""

    def __init__(self, root: Path):
        self.teksty, self.akty, self.mp = {}, {}, {}
        for p in sorted(root.rglob("*.md")):
            rel = p.relative_to(root).as_posix()
            if NIE_TRESC.search("/" + rel):
                continue
            t = p.read_text(encoding="utf-8", errors="replace")
            self.teksty[rel] = t
            for m in re.finditer(r"(?<![\d/])((?:19|20)\d\d)/(\d{1,4})(?![\d/])", expand_tags(t)):
                # „rozporządzenie (UE) 2017/746” nosi ten sam zapis co Dz.U.
                if not re.search(r"(?:UE|WE|EWG|Euratom|\bnr|dyrektyw\w*|[Rr]ozporządzeni\w*|decyzj\w*)\W*$", m.string[max(0, m.start() - 22):m.start()]):
                    self.akty.setdefault(f"{m[1]}/{m[2]}", set()).add(rel)
            for m in re.finditer(r"((?:19|20)\d\d)(?:\s*r\.)?,?\s*(?:Nr\s*\d+,?\s*)?poz\.\s*(\d{1,4})(?!\d)", t):
                self.akty.setdefault(f"{m[1]}/{m[2]}", set()).add(rel)

            for m in re.finditer(r"(?:M\.\s?P\.|Monitor\w* Polski\w*|\bMP)[\s/]*(?:z\s+)?(20\d\d)(?:\s*r\.)?(?:,?\s*poz\.\s*|/)(\d{1,4})(?!\d)", t):
                self.mp.setdefault(f"MP/{m[1]}/{m[2]}", set()).add(rel)

    def ogloszenia(self, eli: str) -> set[str]:
        return self.mp.get(eli, set()) if eli.startswith("MP") else self.pliki(eli[3:])

    def pliki(self, tag: str) -> set[str]:
        return self.akty.get(tag, set())

    def z_data(self, tag: str, data: str) -> bool:
        rx = zapis_daty(data)
        return any(rx.search(self.teksty[p]) for p in self.pliki(tag))


def rodzina(d: dict, cache: Path) -> set[str]:
    """Wszystkie publikatory aktu zmienianego: pierwotny i kolejne t.j. (moduł powołuje jeden z nich)."""
    r = d.get("references", {})
    baza = next((x["id"] for x in r.get("Tekst jednolity dla aktu", [])), None)
    b = eli_json(baza, cache) if baza else d
    return {d["ELI"], b["ELI"]} | {x["id"] for x in b.get("references", {}).get("Inf. o tekście jednolitym", [])}


def wczytaj_akt(i: dict, cache: Path) -> dict:
    d = eli_json(i["ELI"], cache)
    ogl = d.get("promulgation") or d["announcementDate"]
    r = d.get("references", {})
    zm = [x["id"] for k, v in r.items() if k in ("Akty zmienione", "Akty uchylone", "Akty uznane za uchylone") for x in v]
    akt = {"tytul": d["title"], "typ": d["type"], "ogloszono": ogl,
           "etapy": etapy(amendment_text(i["ELI"], cache), dt.date.fromisoformat(ogl))}
    eli = d.get("entryIntoForce")
    if akt["etapy"][0][0] == "?" and eli:
        akt["etapy"][0][0] = eli
    if d["type"] == "Rozporządzenie" or re.search(r"\bo zmianie\b|zmieniając", d["title"]):
        zmieniane = set()
        for x in zm:
            if x.startswith("DU/"):
                zmieniane |= rodzina(eli_json(x, cache), cache)
        akt["zmienia"] = sorted(x[3:] for x in zmieniane)
    # Ustawa „zmieniająca ustawę o zmianie ustawy…” przesuwa daty wcześniejszej: tekst tamtej zostaje stary.
    if re.search(r"zmieniając\w+ ustawę o zmianie", d["title"]):
        akt["przesuwa"] = sorted(x[3:] for x in zm if x.startswith("DU/"))
    return akt


def lista(wyd: str, rok: int, cache: Path) -> list[dict]:
    import urllib.request
    from check_nowelizacje import API
    out = cache / f"lista-{wyd}-{rok}.json"
    if out.is_file() and dt.datetime.now().timestamp() - out.stat().st_mtime < 12 * 3600:
        d = json.loads(out.read_text(encoding="utf-8"))
        return d["items"] if isinstance(d, dict) else d
    with urllib.request.urlopen(f"{API}/{wyd}/{rok}", timeout=120) as resp:
        items = json.loads(resp.read().decode("utf-8"))["items"]
    out.write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
    return items


def znaleziska(akty: dict, s: Skille, dzis: str) -> list[str]:
    od, swieze = ((dt.date.fromisoformat(dzis) - dt.timedelta(days=n)).isoformat() for n in (WSTECZ, 120))
    out = []
    for eli, a in sorted(akty.items()):
        tag = eli[3:]
        if a.get("poza_zakresem"):
            continue
        pliki = s.pliki(tag)
        if a["typ"] == "Rozporządzenie":
            powolane = sorted({p for z in a.get("zmienia", ()) for p in s.pliki(z)})
            if powolane and not pliki:
                out.append(f"WEJSCIE_ROZP\t{tag}\tod {a['etapy'][0][0]}\t{a['tytul'][:140]}\tpowołane zmieniane w: {', '.join(powolane[:4])}")
            continue
        # Nowa samodzielna ustawa musi mieć omówienie w module; wzmianka w mapie albo SKILL.md nie wystarcza.
        if pliki and "zmienia" not in a and a["ogloszono"] >= swieze and not any("/modules/" in p or p.startswith(SHARED) for p in pliki):
            pliki = set()
        if not pliki:
            if a["ogloszono"] < swieze and not any(e[0] != "?" and e[0] >= od for e in a["etapy"]):
                continue  # dawna ustawa czekająca tylko na komunikat: kalendarz, część C
            if "zmienia" in a and not any(s.pliki(z) for z in a["zmienia"]):
                continue  # zmienia akty, których żaden moduł nie powołuje: zostaje w kalendarzu
            out.append(f"WEJSCIE_BRAK\t{tag}\t{'; '.join(sorted({e[0] for e in a['etapy']}))}\t{a['tytul'][:160]}")
            continue
        for data, jedn in a["etapy"]:
            if data != "?" and data >= od and data not in a.get("etapy_poza", {}) and not s.z_data(tag, data):
                out.append(f"WEJSCIE_ETAP\t{tag}\tod {data}\t{jedn[:160]}\tpliki: {', '.join(sorted(p.rsplit('/', 1)[-1] for p in pliki)[:4])}")
    return out


def _kom(x: str) -> str:
    return re.sub(r"\s+", " ", x).replace("|", "/").strip()


def kalendarz(akty: dict, s: Skille, dzis: str) -> str:
    od = (dt.date.fromisoformat(dzis) - dt.timedelta(days=WSTECZ)).isoformat()
    wiersze, niejasne = [], []
    for eli, a in akty.items():
        tag = eli[3:]
        pliki = s.pliki(tag) or ({p for z in a.get("zmienia", ()) for p in s.pliki(z)} if a["typ"] == "Rozporządzenie" else set())
        if a["typ"] == "Rozporządzenie" and not pliki:
            continue
        gdzie = sorted({p.rsplit("/", 1)[-1][:-3] for p in pliki if "/modules/" in p} or {p.rsplit("/", 1)[-1][:-3] for p in pliki})
        g = ", ".join(gdzie[:3]) + (f" i {len(gdzie) - 3} innych" if len(gdzie) > 3 else "") if gdzie else a.get("poza_zakresem") or ("zmienia akty spoza modułów" if "zmienia" in a else "brak modułu")
        zmienione = [e[3:] for e, b in akty.items() if tag in b.get("przesuwa", ())]
        uwaga = f" **Daty zmienia {', '.join(zmienione)}.**" if zmienione else ""
        for data, jedn in a["etapy"]:
            w = f"{tag} — {_kom(a['tytul'])[:150]} | {_kom(jedn)[:220]}{uwaga} | {g} |"
            if data == "?":
                niejasne.append(f"| {w}")
            elif data >= od:
                wiersze.append((data, f"| {data} | {w}"))
    wiersze.sort()
    glowa = "| Data | Akt | Jednostki | Moduły |\n|---|---|---|---|\n"
    weszlo = "\n".join(w for d, w in reversed(wiersze) if d <= dzis)
    wejdzie = "\n".join(w for d, w in wiersze if d > dzis)
    return (
        "# KALENDARZ WEJŚĆ W ŻYCIE — PL (`JUR:kalendarz-wejsc`)\n\n"
        f"Stan na {dzis}. Generowane z przepisów końcowych aktów w ELI (`audyt-systemu-v4/scripts/wejscia_w_zycie.py --zapisz`, codziennie) —\n"
        "**nie edytuj ręcznie**. Ustawy: wszystkie; rozporządzenia: te, które zmieniają albo zastępują rozporządzenie powołane w skillach.\n"
        "Kalendarz mówi, kiedy i która jednostka zaczyna obowiązywać; brzmienie i przepisy przejściowe czytasz w ELI (RZĄD 1).\n"
        "Zakres zmian w aktach modułów: `JUR:rejestr-zmian-w-czasie`. Kwoty ogłoszone na dany rok: `JUR:wartosci-roczne`.\n\n"
        f"## A. Weszło w życie w ostatnich {WSTECZ} dniach\n\n{glowa}{weszlo}\n\n"
        f"## B. Wejdzie w życie\n\n{glowa}{wejdzie}\n\n"
        "## C. Data zależy od innego zdarzenia (komunikat ministra, wdrożenie systemu)\n\n"
        "Przed powołaniem sprawdź w Dzienniku Ustaw albo Monitorze Polskim, czy komunikat już ogłoszono.\n\n"
        "| Akt | Jednostki | Moduły |\n|---|---|---|\n" + "\n".join(sorted(niejasne)) + "\n")


# Kwoty, stawki i wskaźniki z tytułu obwieszczenia; listy, kwalifikacje, statystyka i nabory to nie wartości do pisma.
KWOTA_TYTUL = re.compile(r"(?i)\b(?:w sprawie|o)\s+(?:ogłoszenia\s+|określenia\s+|ustalenia\s+|wysokości\s+)*(?:obowiązujących\s+(?:od|w)\s+[\w .]+?\s+)?"
                         r"(?:\w+\s+){0,6}?(?:kwot\w*|staw\w+|opłat\w*|wynagrodzeni\w+|składk\w+|wskaźnik\w*|odset\w+|próg\w*|prog\w+|limit\w*"
                         r"|wysokoś\w+|dochodu|kurs\w*|kapitaliz\w+|waloryzac\w+|średni\w+ dalsz\w+|jednostkow\w+|stopy procentowej|norm\w* szacunkow\w+)\b")
KWOTA_NIE = re.compile(r"(?i)wytyczn|monet|medal|uchwał|programu(?! emeryt)|programów|konkurs|sprawozdan|jednolitego tekstu|taryf|przeliczeniowych|badań statyst|kwalifikacj"
                       r"|czynnej służby|limitów|limitu zezwoleń|liczby osób|podziału|planu|wykazu|świadczeń rzeczowych|listy |statusu|radiacyjn|mobywatel"
                       r"|dotacji|paliw ciekłych na stacji|szacunk|rejestru|postępowania|kadencj|nauczycieli akademick|nagród|legitymac|wzor\w+ "
                       r"|kwalifikacji wojskowej|żołnierz|policjant|funkcjonariusz|strażak|aukcj|dodatku zagranicznego")


def rodzaj_kwoty(tytul: str) -> str:
    """Ten sam rodzaj obwieszczenia z kolejnych lat: sama treść po „w sprawie”, bez dat, lat, miesięcy i kwartałów."""
    t = re.split(r"\bw sprawie\b", tytul, maxsplit=1)[-1].lower()
    t = re.sub(r"\b(?:i{1,3}|iv|pierwsz\w+|drug\w+|trzeci\w+|czwart\w+)\s+(?=kwarta|półro)", "", t)
    t = re.sub(r"\b(?:" + "|".join(MONTHS) + r"|stycz\w+|lut\w+|marc\w+|kwietni\w+|maj\w*|czerwc\w+|lipc\w+|sierpni\w+|wrześni\w+|październik\w+|listopad\w+|grudni\w+)\b", "", t)
    t = re.sub(r"(art\.|§|ust\.)\s*(\d+)", lambda m: " nr" + "abcdefghij"[int(m[2][0])] + "".join("abcdefghij"[int(c)] for c in m[2][1:]), t)
    t = re.sub(r"\b(?:ogłoszenia|określenia|ustalenia|wysokości|obowiązując\w+|dnia|dniem|od|do|na|w|za|dla|okres\w*|rok\w*|r)\b", "", t)
    return re.sub(r"[\W\d_]+", " ", t).strip()


def zdanie_kwoty(tekst: str) -> str:
    t = re.sub(r"Dziennik Ustaw\s+[–-]\s*\d+\s*[–-]\s*Poz\.\s*\d+|Monitor Polski\s+[–-]\s*\d+\s*[–-]\s*Poz\.\s*\d+", " ", tekst.replace("\u00ad", ""))
    t = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", t)
    t = re.sub(r"\s+", " ", t)
    m = re.search(r"(?:ogłasza się,?\s*(?:że|co następuje:)|zarządza się, co następuje:)\s*(.+)", t)
    if not m:
        return ""
    z = re.split(r"\s(?:wz\. )?(?:Minister|Prezes|Przewodniczący)\s[^.;:]{3,90}:\s|§ 2\. (?:Rozporządzenie wchodzi|Traci moc)", m.group(1))[0]
    z = re.split(r"\sSzef Urzędu|\s\d\) Minister", z)[0]
    z = re.sub(r"(?<=zł\.)\d\)$", "", re.sub(r"^(?:§ 1\.|:)\s*", "", z).strip())
    return z if re.search(r"\d", z) and not re.search(r"\d\)\s+\d\)", z) and len(z) <= 1200 and "załącznik" not in z else ""


RYTMY = ((20, 45, "miesiąc"), (75, 110, "kwartał"), (160, 210, "pół roku"), (300, 430, "rok"))


def rytm(ogloszenia: list[str]) -> tuple[str, str | None]:
    """Jak często wychodzi obwieszczenie (z dat kolejnych ogłoszeń) i do kiedy powinno wyjść następne."""
    d = sorted({dt.date.fromisoformat(x) for x in ogloszenia})
    odst = sorted((b - a).days for a, b in zip(d, d[1:]) if (b - a).days > 10)
    if not odst:
        return "jedno ogłoszenie", None
    sr = odst[len(odst) // 2]
    nazwa = next((n for lo, hi, n in RYTMY if lo <= sr <= hi), "")
    if not nazwa or sum(abs(x - sr) > max(25, sr * 0.25) for x in odst) > len(odst) / 4:
        return "po zmianie", None
    # Zapas: najdłuższa dotychczasowa przerwa, co najmniej trzy tygodnie ponad zwykłą.
    return nazwa, (d[-1] + dt.timedelta(days=max(sr + 21, min(odst[-1], int(sr * 1.25)) + 7))).isoformat()


def kwoty(rej: dict, dzis: str, cache: Path) -> int:
    """Najnowsze obwieszczenie każdego rodzaju (MP i DU) do rej["kwoty"]; tekst pobierany tylko dla nowych pozycji."""
    od = (dt.date.fromisoformat(dzis) - dt.timedelta(days=400)).isoformat()
    grupy: dict[str, list[dict]] = {}
    for w in ("MP", "DU"):
        for rok in range(int(dzis[:4]) - 4, int(dzis[:4]) + 1):
            for i in lista(w, rok, cache):
                if ((i.get("promulgation") or "9") <= dzis and i.get("type") in ("Obwieszczenie", "Komunikat", "Rozporządzenie", "Ogłoszenie")
                        and KWOTA_TYTUL.search(i["title"]) and not KWOTA_NIE.search(i["title"]) and "zmieniające" not in i["title"]
                        and (w == "MP" or re.search(r"(?:w|na) (?:roku )?20\d\d\b", i["title"]))):
                    grupy.setdefault(rodzaj_kwoty(i["title"]), []).append(i)
    stare, nowe, czytaj, bledy = rej.get("kwoty", {}), {}, [], 0
    for k, g in grupy.items():
        g.sort(key=lambda i: (i["promulgation"], i["pos"]))
        i = g[-1]
        nazwa, termin = rytm([x["promulgation"] for x in g])
        # Zapomniane obwieszczenie zostaje w tabeli, dopóki nie minie rok ponad termin.
        if i["promulgation"] < od and not (termin and termin >= od):
            continue
        nowe[k] = {"eli": i["ELI"], "ogloszono": i["promulgation"], "tytul": re.sub(r"^.*?\bw sprawie\s+", "", i["title"]),
                   "rytm": nazwa, "termin": termin, "wczesniejsze": [x["ELI"] for x in g[:-1]],
                   "tresc": stare.get(k, {}).get("tresc", "")}
        if stare.get(k, {}).get("eli") == i["ELI"] and "poza_zakresem" in stare[k]:
            nowe[k]["poza_zakresem"] = stare[k]["poza_zakresem"]
        if stare.get(k, {}).get("eli") != i["ELI"]:
            czytaj.append(k)

    def jeden(k):
        try:
            return k, zdanie_kwoty(amendment_text(nowe[k]["eli"], cache)), None
        except Exception as exc:  # fail-closed: pozycja bez treści wraca w następnym przebiegu
            return k, "", exc
    with ThreadPoolExecutor(6) as ex:
        for k, z, err in ex.map(jeden, czytaj):
            nowe[k]["tresc"] = _kom(z)
            if err:
                print(f"ELI_ERROR\t{nowe[k]['eli']}\t{err}")
                bledy += 1
                nowe[k]["eli"] = ""
    rej["kwoty"] = {k: v for k, v in nowe.items() if v["eli"]}
    return bledy


def publ(eli: str) -> str:
    w, rok, poz = eli.split("/")
    return f"{'M.P.' if w == 'MP' else 'Dz.U.'} {rok} poz. {poz}"


def kwoty_znaleziska(rej: dict, s: Skille, dzis: str) -> list[str]:
    """KWOTA_BRAK: minął zwykły termin następnego obwieszczenia. KWOTA_STARA: plik powołuje starsze, a nie najnowsze."""
    out = []
    for v in rej.get("kwoty", {}).values():
        if v["termin"] and v["termin"] < dzis and "poza_zakresem" not in v:
            out.append(f"KWOTA_BRAK\t{publ(v['eli'])}\trytm: {v['rytm']}, spodziewane do {v['termin']}\t{v['tytul'][:140]}")
        stare = {p for e in v["wczesniejsze"] for p in s.ogloszenia(e)} - s.ogloszenia(v["eli"])
        if stare:
            out.append(f"KWOTA_STARA\t{publ(v['eli'])}\togłoszono {v['ogloszono']}\t{v['tytul'][:140]}\tstarsze obwieszczenie w: {', '.join(sorted(stare)[:4])}")
    return sorted(out)


def tresc(v: dict) -> str:
    # Stopa odsetek idzie za stopą NBP: w skillach zostaje publikator, liczbę odczytuje się przy użyciu (T28, W2).
    if re.search(r"odset", v["tytul"], re.I):
        return "stopa zmienna — odczytaj to obwieszczenie w ELI"
    return v["tresc"] or "tabela albo załącznik — odczytaj w ELI"


def kwoty_md(rej: dict, dzis: str) -> str:
    w = [f"| {_kom(v['tytul'])[:200]} | {tresc(v)} | {publ(v['eli'])} ({v['ogloszono']}) | "
         f"{v['rytm']}{', do ' + v['termin'] if v['termin'] else ''} |" for v in sorted(rej.get("kwoty", {}).values(), key=lambda v: v["tytul"])]
    return (
        "# WARTOŚCI OGŁASZANE OKRESOWO — PL (`JUR:wartosci-roczne`)\n\n"
        f"Stan na {dzis}. Generowane z Monitora Polskiego i Dziennika Ustaw (`audyt-systemu-v4/scripts/wejscia_w_zycie.py --zapisz`, codziennie) —\n"
        "**nie edytuj ręcznie**. Z każdego rodzaju obwieszczenia zostaje najnowsze; kolumna „Treść” to słowa aktu.\n"
        "Sprawdź okres, na który kwotę ogłoszono: do zdarzenia z innego okresu należy kwota tamtego okresu (wcześniejsze obwieszczenie w ELI).\n"
        "Kwota w module starsza niż tutaj jest nieaktualna; do pisma bierzesz kwotę z obwieszczenia i podajesz jego publikator.\n"
        "„Następne”: jak często wychodzi obwieszczenie i do kiedy powinno wyjść kolejne (wyliczone z dat poprzednich).\n\n"
        "| Czego dotyczy | Treść | Publikator (ogłoszono) | Następne |\n|---|---|---|---|\n" + "\n".join(w) + "\n")


def zgloszenie(rej: dict, s: Skille, z: list[str], dzis: str) -> str:
    """Treść stałego zgłoszenia na GitHubie, nadpisywana codziennie (podglad_inspekcji_pr.py pokazuje znaleziska do pracy)."""
    def dni(n: int) -> str:
        return (dt.date.fromisoformat(dzis) + dt.timedelta(days=n)).isoformat()

    def opis(tag: str, a: dict) -> str:
        pliki = {p.rsplit("/", 1)[-1][:-3] for p in s.pliki(tag) if "/modules/" in p}
        return ", ".join(sorted(pliki)[:3]) or (a.get("poza_zakresem") and "poza zakresem") or ("—" if "zmienia" in a else "brak")
    wiersze = sorted((d, k[3:], j, a) for k, a in rej["akty"].items() for d, j in a["etapy"] if d != "?" and dni(-30) <= d
                     and (a["typ"] == "Ustawa" or s.pliki(k[3:]) or any(s.pliki(x) for x in a.get("zmienia", ()))))

    def tabela(w: list) -> list[str]:
        return ["| Data | Akt | Które przepisy | Moduł |", "|---|---|---|---|",
                *(f"| {d} | {t} — {_kom(a['tytul'])[:110]} | {_kom(j)[:140]} | {opis(t, a)} |" for d, t, j, a in w)]
    nowe = sorted(((a["ogloszono"], k[3:], a) for k, a in rej["akty"].items() if a["ogloszono"] >= dni(-7) and a["typ"] == "Ustawa"), reverse=True)
    kw = sorted((v for v in rej.get("kwoty", {}).values() if v["ogloszono"] >= dni(-31)), key=lambda v: v["ogloszono"], reverse=True)
    wkrotce = sorted((v for v in rej.get("kwoty", {}).values() if v["termin"] and v["termin"] <= dni(45) and "poza_zakresem" not in v), key=lambda v: v["termin"])
    out = [f"Stan na {dzis}. Treść nadpisywana codziennie z Dziennika Ustaw i Monitora Polskiego (ELI).",
           f"Pełna baza: `{REJESTR}`, `{KALENDARZ}`, `{KWOTY}`.", "",
           f"## Do wprowadzenia do skilli: {len(z)}", "", "```", *(x[:230].replace("\t", " | ") for x in z[:60]), "```", "",
           f"## Ustawy ogłoszone w ostatnich 7 dniach: {len(nowe)}", ""]
    for o, t, a in nowe:
        out += [f"- **{t}** ({o}) {_kom(a['tytul'])[:200]}", *(f"  - {d if d != '?' else 'data nieustalona'}: {_kom(j)[:200]}" for d, j in a["etapy"])]
    out += ["", "## Wejdzie w życie w ciągu 90 dni", "", *tabela([w for w in wiersze if dzis < w[0] <= dni(90)]), "",
            "## Weszło w życie w ostatnich 30 dniach", "", *tabela([w for w in reversed(wiersze) if w[0] <= dzis]), "",
            f"## Kwoty ogłoszone w ostatnich 31 dniach: {len(kw)}", "", "| Czego dotyczy | Treść | Publikator | Rytm |", "|---|---|---|---|",
            *(f"| {_kom(v['tytul'])[:120]} | {v['tresc'][:220] or 'tabela w ELI'} | {publ(v['eli'])} ({v['ogloszono']}) | {v['rytm']} |" for v in kw), "",
            "## Kwoty, których następne obwieszczenie powinno wyjść w ciągu 45 dni albo już się spóźnia", "",
            "| Spodziewane do | Czego dotyczy | Ostatnie | Rytm |", "|---|---|---|---|",
            *(f"| {v['termin']}{' (spóźnione)' if v['termin'] < dzis else ''} | {_kom(v['tytul'])[:130]} | {publ(v['eli'])} | {v['rytm']} |" for v in wkrotce)]
    tekst = "\n".join(out) + "\n"
    return tekst if len(tekst) <= 62000 else tekst[:62000].rsplit("\n", 1)[0] + "\n\n… skrócone; pełna baza w plikach wyżej\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--dzis", default=dt.date.today().isoformat())
    ap.add_argument("--od", help="ustawy ogłoszone od dnia (domyślnie: dzień rejestru)")
    ap.add_argument("--od-rozporzadzen", help="rozporządzenia ogłoszone od dnia (domyślnie jak --od)")
    ap.add_argument("--cache", type=Path, default=Path(tempfile.gettempdir()) / "eli-json-cache")
    ap.add_argument("--zapisz", action="store_true")
    ap.add_argument("--sprawdz", action="store_true")
    ap.add_argument("--zgloszenie", type=Path, help="zapisz treść stałego zgłoszenia na GitHubie")
    ap.add_argument("--poza-zakresem", nargs=2, metavar=("AKT", "POWOD"),
                    help="akt (RRRR/poz), jeden etap aktu (RRRR/poz@RRRR-MM-DD) poza zakresem skilli albo obwieszczenie (MP/RRRR/poz), którego już się nie ogłasza")
    a = ap.parse_args()
    plik = a.root / REJESTR
    rej = json.loads(plik.read_text(encoding="utf-8")) if plik.is_file() else {"stan": None, "akty": {}}

    def zapisz_rejestr() -> None:
        plik.write_text(json.dumps(rej, ensure_ascii=False, indent=0, sort_keys=True) + "\n", encoding="utf-8")

    if a.poza_zakresem:
        nr, _, etap = a.poza_zakresem[0].partition("@")
        akt = rej["akty"].get(f"DU/{nr}") or next((v for v in rej.get("kwoty", {}).values() if nr in (v["eli"], v["eli"][3:])), None)
        if not akt:
            print(f"Nie ma w rejestrze: {a.poza_zakresem[0]}")
            return 1
        if etap and not any(e[0] == etap for e in akt["etapy"]):
            print(f"Akt {nr} nie ma etapu {etap}")
            return 1
        if etap:
            akt.setdefault("etapy_poza", {})[etap] = a.poza_zakresem[1]
        else:
            akt["poza_zakresem"] = a.poza_zakresem[1]
        zapisz_rejestr()
        return 0

    s, bledy = Skille(a.root), 0
    dzis = rej["stan"] if a.sprawdz else a.dzis
    if not a.sprawdz:
        a.cache.mkdir(parents=True, exist_ok=True)
        od = a.od or rej["stan"] or (dt.date.fromisoformat(a.dzis) - dt.timedelta(days=120)).isoformat()
        od_r = a.od_rozporzadzen or od
        nowe = [i for r in range(int(min(od, od_r)[:4]), int(a.dzis[:4]) + 1) for i in lista("DU", r, a.cache)
                if (od if i.get("type") == "Ustawa" else od_r) <= (i.get("promulgation") or "") <= a.dzis
                and i.get("type") in ("Ustawa", "Rozporządzenie") and i["ELI"] not in rej["akty"]]

        def czytaj(i):
            try:
                return i["ELI"], wczytaj_akt(i, a.cache), None
            except Exception as exc:  # fail-closed: akt wraca w następnym przebiegu
                return i["ELI"], None, exc
        nieodczytane = []
        with ThreadPoolExecutor(8) as ex:
            for eli, akt, err in ex.map(czytaj, nowe):
                if err:
                    print(f"ELI_ERROR\t{eli}\t{err}")
                    nieodczytane.append(next(i["promulgation"] for i in nowe if i["ELI"] == eli))
                else:
                    rej["akty"][eli] = akt
        bledy = len(nieodczytane)
        # Rejestr trzyma akty z etapem świeżym, przyszłym albo nieustalonym i wszystkie z ostatnich 120 dni.
        granica = (dt.date.fromisoformat(a.dzis) - dt.timedelta(days=WSTECZ)).isoformat()
        swieze = (dt.date.fromisoformat(a.dzis) - dt.timedelta(days=120)).isoformat()
        rej["akty"] = {k: v for k, v in rej["akty"].items() if v["ogloszono"] >= swieze or any(e[0] == "?" or e[0] >= granica for e in v["etapy"])}
        rej["stan"] = min([a.dzis, *nieodczytane])
        print(f"OD={od} NOWE_AKTY={len(nowe)} W_REJESTRZE={len(rej['akty'])}")
        bledy += kwoty(rej, a.dzis, a.cache)
        if a.zapisz:
            zapisz_rejestr()
            (a.root / KALENDARZ).write_text(kalendarz(rej["akty"], s, a.dzis), encoding="utf-8")
            (a.root / KWOTY).write_text(kwoty_md(rej, a.dzis), encoding="utf-8")
    z = znaleziska(rej["akty"], s, dzis) + kwoty_znaleziska(rej, s, dzis)
    if a.zgloszenie:
        a.zgloszenie.write_text(zgloszenie(rej, s, z, dzis), encoding="utf-8")
    print("\n".join(z))
    print(f"STAN={dzis} AKTY={len(rej['akty'])} ZNALEZISKA={len(z)} BLEDY_ELI={bledy}")
    return 2 if bledy else 1 if z else 0


if __name__ == "__main__":
    sys.exit(main())
