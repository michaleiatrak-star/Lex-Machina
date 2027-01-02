#!/usr/bin/env python3
"""Akty UE powołane w skillach: co je zmienia albo uchyla i od kiedy (METODYKA W-11, część UE).

`wejscia_w_zycie.py` idzie od Dziennika Ustaw i nie widzi prawa UE. Ta kontrola zbiera z treści skilli każde
rozporządzenie i każdą dyrektywę UE, pyta Cellar (SPARQL) o akty, które je zmieniają albo uchylają, i zapisuje je
z datami wejścia w życie do references/WEJSCIA-UE.json, a czytelną listę do
prawo-polskie-v2/krajowe/shared/KALENDARZ-WEJSC-UE.md.
Znaleziska:
  UE_ZMIANA_BRAK   akt zmieniający przyjęty od dnia początkowego rejestru, o którym nie mówi żaden plik treści skilli
  UE_UCHYLONY      akt powołany w treści jest uchylony, a żaden plik nie wymienia aktu, który go uchylił
Obsługa: odczyt aktu w EUR-Lex (eurlex_tekst z CELEX), zapis w module (numer RRRR/nr i data) albo
  --poza-zakresem CELEX "powód"
Użycie:
  --zapisz   pobiera z Cellar i zapisuje rejestr oraz kalendarz
  --sprawdz  bez sieci: rejestr wobec treści skilli na dzień rejestru
Kod wyjścia: 0 brak znalezisk, 1 znaleziska, 2 błąd Cellar.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.dont_write_bytecode = True
REJESTR = "audyt-systemu-v4/references/WEJSCIA-UE.json"
KALENDARZ = "prawo-polskie-v2/krajowe/shared/KALENDARZ-WEJSC-UE.md"
SPARQL = "https://publications.europa.eu/webapi/rdf/sparql"
OD = "2026-01-01"  # zmiany przyjęte wcześniej obejmowały pełne przeglądy modułów; z nich liczą się daty jeszcze przyszłe
WSTECZ = 60
# Akty wykonawcze Komisji i listy sankcyjne Rady zmieniają załączniki kilka razy w miesiącu; moduł odsyła do wersji
# skonsolidowanej, więc trafiają do kalendarza bez znaleziska. Wyjątek: progi, kwoty, stawki i cła — te moduły podają liczbą.
TECHNICZNY = re.compile(r"^(?:Rozporządzenie|Dyrektywa|Decyzja)(?: wykonawcz\w+| delegowan\w+)? (?:Komisji|\((?:UE|WE)\).{0,40}Komisji)|środk\w+ ograniczając|dotyczące wykonania rozporządzenia", re.I)
LICZBOWY = re.compile(r"\bprog\w*|\bpróg|kwot|stawk|\bcła\b|\bcło\b|opłat|EUR\b", re.I)
NIE_TRESC = re.compile(r"(^|/)(audyt-systemu-v4|jurysdykcje|mcp-servers)/|CHANGELOG|KALENDARZ-WEJSC|WARTOSCI-ROCZNE|[Bb]enchmark|HISTORIA|AUDIT-JOURNAL")
# „(UE) 2016/679”, „(UE) nr 909/2014”, „(WE) nr 561/2006”, „2014/59/UE”, „93/13/EWG”; bez oznaczenia UE: „rozp. 2016/679”.
ZNAK = r"(?:\((?:UE|WE|EWG|Euratom|UE, Euratom)\)|\b(?:UE|WE|EWG)\b)"
WZORY = [
    (re.compile(rf"{ZNAK}\s*(?:nr\s*)?(\d{{1,4}})/(\d{{2,4}})\b"), None),
    (re.compile(r"\b(\d{2,4})/(\d{1,4})/(?:UE|WE|EWG)\b"), "L"),
    (re.compile(r"\b[Dd]yr(?:ektyw\w*|\.)\s+(?:nr\s*)?(\d{4})/(\d{1,4})\b"), "L"),
    (re.compile(r"\b[Rr]ozp(?:orządzeni\w*|\.)\s+(?:UE\s+)?(?:nr\s*)?(\d{4})/(\d{1,4})\b"), "R"),
]


def rok_numer(a: str, b: str, nr: bool) -> tuple[int, int] | None:
    """Rozporządzenia do 2014 r. i „nr”: numer/rok; dyrektywy i akty od 2015 r.: rok/numer."""
    x, y = int(a), int(b)
    rok = lambda n, s: n if 1957 <= n <= 2100 else 1900 + n if len(s) == 2 and n >= 57 else None
    pierwszy, drugi = rok(x, a), rok(y, b)
    if nr and drugi and not (pierwszy and pierwszy >= 2015):
        return drugi, x
    if pierwszy and (pierwszy >= 2015 or not drugi or len(a) == 2):
        return pierwszy, y
    return (drugi, x) if drugi else None


def powolane(tekst: str) -> set[str]:
    wynik: set[str] = set()
    for wzor, rodzaj in WZORY:
        for m in wzor.finditer(tekst):
            nr = bool(re.search(r"nr\s*\d", m.group(0))) or (rodzaj is None and len(m.group(2)) == 4)
            para = rok_numer(m.group(1), m.group(2), nr and rodzaj != "L")
            if not para or not 1957 <= para[0] <= 2100:
                continue
            slowo = tekst[max(0, m.start() - 60):m.start()].lower()
            typ = rodzaj or ("L" if re.search(r"dyrektyw\w*[^.;,]*$|dyr\.\s*$", slowo) else "D" if re.search(r"decyzj\w*[^.;,]*$", slowo) else "R")
            wynik.add(f"3{para[0]}{typ}{para[1]:04d}")
    return wynik


def zapis(celex: str) -> re.Pattern:
    """Zapisy, którymi treść może wymienić akt: RRRR/nr, nr/RRRR albo CELEX."""
    rok, nr = celex[1:5], str(int(celex[6:10]))
    return re.compile(rf"(?<!\d)(?:{rok}/{nr}|{nr}/{rok}|{celex})(?!\d)")


class Skille:
    def __init__(self, root: Path):
        self.pliki = {}
        for p in sorted(root.rglob("*.md")):
            r = p.relative_to(root).as_posix()
            if not NIE_TRESC.search(r):
                self.pliki[r] = p.read_text(encoding="utf-8", errors="replace")
        self.akty: dict[str, list[str]] = {}
        for r, t in self.pliki.items():
            for c in powolane(t):
                self.akty.setdefault(c, []).append(r)

    def wymienia(self, celex: str) -> bool:
        w = zapis(celex)
        return any(w.search(t) for t in self.pliki.values())


def zapytaj(q: str) -> list[dict]:
    dane = urllib.parse.urlencode({"query": q, "format": "application/sparql-results+json"}).encode()
    blad: Exception | None = None
    for proba in range(4):
        try:
            req = urllib.request.Request(SPARQL, data=dane, headers={"Accept": "application/sparql-results+json", "User-Agent": "kontrola-aktow-ue"})
            with urllib.request.urlopen(req, timeout=90) as o:
                return [{k: v["value"] for k, v in w.items()} for w in json.load(o)["results"]["bindings"]]
        except Exception as e:  # noqa: BLE001
            blad = e
            time.sleep(3 * (proba + 1))
    raise RuntimeError(f"Cellar: {blad}")


def pobierz(celexy: list[str], od: str, dzis: str) -> dict:
    """CELEX aktu zmieniającego → {data, wejscie: [...], tytul, zmienia: [...], uchyla: [...]}."""
    akty: dict[str, dict] = {}
    prog = (dt.date.fromisoformat(dzis) - dt.timedelta(days=WSTECZ)).isoformat()
    for i in range(0, len(celexy), 40):
        wartosci = " ".join(f'"{c}"^^xsd:string' for c in celexy[i:i + 40])
        for rel, pole in (("amends", "zmienia"), ("repeals", "uchyla")):
            for w in zapytaj(f"""PREFIX cdm: <http://publications.europa.eu/ontology/cdm#> PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT DISTINCT ?b ?cx (STR(?d) AS ?data) (STR(?f) AS ?wejscie) WHERE {{ VALUES ?b {{ {wartosci} }}
?w cdm:resource_legal_id_celex ?b . ?a cdm:resource_legal_{rel}_resource_legal ?w ; cdm:resource_legal_id_celex ?cx ; cdm:work_date_document ?d .
OPTIONAL {{ ?a cdm:resource_legal_date_entry-into-force ?f . }} FILTER(STR(?d) >= "{od}" || STR(?f) >= "{prog}") }} LIMIT 5000"""):
                a = akty.setdefault(w["cx"], {"data": w["data"][:10], "wejscie": [], "zmienia": [], "uchyla": []})
                if w.get("wejscie") and w["wejscie"][:10] not in a["wejscie"]:
                    a["wejscie"].append(w["wejscie"][:10])
                if w["b"] not in a[pole]:
                    a[pole].append(w["b"])
    lista = sorted(akty)
    for i in range(0, len(lista), 40):
        wartosci = " ".join(f'"{c}"^^xsd:string' for c in lista[i:i + 40])
        for w in zapytaj(f"""PREFIX cdm: <http://publications.europa.eu/ontology/cdm#> PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT DISTINCT ?cx ?t WHERE {{ VALUES ?cx {{ {wartosci} }} ?w cdm:resource_legal_id_celex ?cx . ?e cdm:expression_belongs_to_work ?w ;
cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/POL> ; cdm:expression_title ?t }}"""):
            akty[w["cx"]]["tytul"] = re.sub(r"\s+", " ", w["t"]).strip()[:400]
    for a in akty.values():
        for k in ("wejscie", "zmienia", "uchyla"):
            a[k].sort()
    return dict(sorted(akty.items()))


def techniczny(a: dict) -> bool:
    return bool(TECHNICZNY.search(a.get("tytul", "")[:400])) and not LICZBOWY.search(a.get("tytul", ""))


def znaleziska(rej: dict, s: Skille) -> list[str]:
    wynik = []
    poza = rej.get("poza_zakresem", {})
    for cx, a in rej["akty"].items():
        if cx in poza or not re.fullmatch(r"3\d{4}[A-Z]{1,2}\d{4}", cx) or s.wymienia(cx):
            continue
        cele = [c for c in a["zmienia"] + a["uchyla"] if c in s.akty]
        if not cele:
            continue
        if techniczny(a) and not a["uchyla"]:
            continue
        kod = "UE_UCHYLONY" if a["uchyla"] else "UE_ZMIANA_BRAK"
        wynik.append(f"{kod} {cx} (w życie {', '.join(a['wejscie']) or '?'}) → {', '.join(cele)}: {a.get('tytul', '')[:160]} "
                     f"[{', '.join(sorted({p for c in cele for p in s.akty[c]})[:3])}]")
    return wynik


def publ(celex: str) -> str:
    return f"{celex[1:5]}/{int(celex[6:10])}"


def kalendarz(rej: dict, dzis: str) -> str:
    prog = (dt.date.fromisoformat(dzis) - dt.timedelta(days=WSTECZ)).isoformat()
    w = ["# Kalendarz zmian prawa UE powołanego w skillach", "",
         f"Stan Cellar (EUR-Lex): {rej['stan']}. Plik tworzy `wejscia_ue.py`; nie poprawiaj go ręcznie. Daty obejmują wejście w życie i "
         "rozpoczęcie stosowania z metryki aktu; datę dla pojedynczego przepisu czytaj w ostatnim artykule aktu zmieniającego "
         "(`eurlex_tekst` z CELEX).", "", "| Data | Akt zmieniający | Zmienia albo uchyla | Czego dotyczy |", "|---|---|---|---|"]
    wiersze: list[tuple] = []
    techniczne: list[tuple] = []
    for cx, a in rej["akty"].items():
        if cx in rej.get("poza_zakresem", {}):
            continue
        for d in a["wejscie"]:
            if d >= prog:
                (techniczne if techniczny(a) else wiersze).append((d, cx, a))
    for i, (d, cx, a) in enumerate(sorted(wiersze, key=lambda x: x[:2]) + sorted(techniczne, key=lambda x: x[:2])):
        if i == len(wiersze):
            w += ["", "## Załączniki, listy i akty wykonawcze", "", "Zmiany techniczne: przed użyciem progu, listy substancji albo listy "
                  "sankcyjnej otwórz wersję skonsolidowaną.", "", "| Data | Akt zmieniający | Zmienia albo uchyla | Czego dotyczy |", "|---|---|---|---|"]
        cele = ", ".join(publ(c) for c in a["zmienia"]) + (" uchyla: " + ", ".join(publ(c) for c in a["uchyla"]) if a["uchyla"] else "")
        w.append(f"| {d} | {publ(cx)} ({cx}) | {cele.strip()} | {a.get('tytul', '').replace('|', '/')[:220]} |")
    return "\n".join(w) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--dzis", default=dt.date.today().isoformat())
    ap.add_argument("--zapisz", action="store_true")
    ap.add_argument("--sprawdz", action="store_true")
    ap.add_argument("--poza-zakresem", nargs=2, metavar=("CELEX", "POWOD"))
    a = ap.parse_args()
    plik = a.root / REJESTR
    rej = json.loads(plik.read_text(encoding="utf-8")) if plik.exists() else {"stan": OD, "od": OD, "akty": {}, "poza_zakresem": {}}
    s = Skille(a.root)
    if a.zapisz:
        try:
            rej["akty"] = pobierz(sorted(s.akty), rej["od"], a.dzis)
        except RuntimeError as e:
            print(e)
            return 2
        rej["stan"] = a.dzis
    if a.poza_zakresem:
        rej["poza_zakresem"][a.poza_zakresem[0]] = a.poza_zakresem[1]
    if a.zapisz or a.poza_zakresem:
        plik.write_text(json.dumps(rej, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (a.root / KALENDARZ).write_text(kalendarz(rej, rej["stan"]), encoding="utf-8")
    z = znaleziska(rej, s)
    print("\n".join(z))
    print(f"Akty UE powołane: {len(s.akty)}, akty zmieniające w rejestrze: {len(rej['akty'])}, stan {rej['stan']}")
    print(f"ZNALEZISKA={len(z)}")
    return 1 if z else 0


if __name__ == "__main__":
    sys.exit(main())
