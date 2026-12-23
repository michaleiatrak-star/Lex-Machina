#!/usr/bin/env python3
"""Wynik codziennej inspekcji jako podgląd w otwartych PR do main.

Jeden komentarz na PR (znacznik MARKER), nadpisywany codziennie. Pomija PR z forków i gałęzie auto/*
(tam raport jest w opisie PR). Bez otwartych PR: jedno zgłoszenie TYTUL. Gdy podgląd trafił do PR,
otwarte zgłoszenie bota zostaje zamknięte.

Użycie: podglad_inspekcji_pr.py --repo wlasciciel/repo --przebieg URL --dzien RRRR-MM-DD
        --monitoring monitoring.txt [--nadchodzace monitoring.md] [--sekcja "Tytuł=plik.txt" …] [--na-sucho]
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

MARKER = "<!-- inspekcja-dzienna -->"
TYTUL = "Monitoring zmian w aktach modułów DR"
BOT = "github-actions[bot]"
LIMIT = 60000  # GitHub: 65 536 znaków
WESZLY = ("ZMIANA_WESZLA\t", "WESZLA_PO_PRZEGLADZIE\t")


def gh(*args: str, dane: dict | None = None):
    cmd = ["gh", "api", *args]
    if dane is not None:
        cmd += ["--input", "-"]
    out = subprocess.run(cmd, check=True, capture_output=True, text=True,
                         input=json.dumps(dane) if dane is not None else None).stdout
    return json.loads(out) if out.strip() else None


def lista(sciezka: str) -> list[dict]:
    wynik, strona = [], 1
    while True:
        czesc = gh(f"{sciezka}{'&' if '?' in sciezka else '?'}per_page=100&page={strona}")
        wynik += czesc
        if len(czesc) < 100:
            return wynik
        strona += 1


def czytaj(plik: str | None) -> str | None:
    if not plik or not Path(plik).is_file():
        return None
    return Path(plik).read_text(encoding="utf-8", errors="replace").strip()


def blok(wiersze: list[str], ile: int) -> list[str]:
    reszta = [f"… i {len(wiersze) - ile} dalszych (artefakt)"] if len(wiersze) > ile else []
    return ["```", *(w[:260].replace("```", "'''") for w in wiersze[:ile]), *reszta, "```"]


def zbuduj(a) -> str:
    out = [MARKER, f"## Inspekcja dzienna {a.dzien} (podgląd)", "",
           f"Stan gałęzi `main`, nie tego PR. Pełny raport: artefakt `monitoring-dr` w {a.przebieg}", ""]
    mon = czytaj(a.monitoring)
    if mon is None:
        out += ["**Monitoring nie zwrócił wyniku — sprawdź przebieg.**", ""]
    else:
        wiersze = [w for w in mon.splitlines() if "\t" in w]
        weszly = [w for w in wiersze if w.startswith(WESZLY)]
        inne = [w for w in wiersze if not w.startswith(WESZLY)]
        out += [f"### Weszły w życie, do wdrożenia (W-6): {len(weszly)}", ""]
        out += [*blok(weszly, 40), ""] if weszly else []
        out += [f"### Pozostałe znaleziska monitoringu: {len(inne)}", ""]
        out += [*blok(inne, 30), ""] if inne else []
        if not wiersze and mon:
            out += [*blok(mon.splitlines()[-3:], 3), ""]
    for s in a.sekcja:
        tytul, _, plik = s.partition("=")
        tresc = czytaj(plik)
        out += [f"### {tytul}", ""]
        if not tresc:
            out += ["Brak wyniku.", ""]
            continue
        w = tresc.splitlines()
        out += [*blok([w[-1], *w[:-1]], 20), ""]
    nad = czytaj(a.nadchodzace)
    if nad:
        tab = [w for w in nad.splitlines() if w.startswith("| 20")]
        if tab:
            out += [f"<details><summary>Nadchodzące zmiany: {len(tab)}</summary>", "",
                    "| Wchodzi | Nowelizacja | Akt (t.j.) |", "|---|---|---|",
                    *("|".join(w.split("|")[:4]) + "|" for w in tab[:60]), "", "</details>"]
    tekst = "\n".join(out)
    if len(tekst) > LIMIT:
        tekst = tekst[:LIMIT].rsplit("\n", 1)[0] + "\n\n… podgląd skrócony"
    return tekst + "\n"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--repo", required=True)
    p.add_argument("--przebieg", required=True)
    p.add_argument("--dzien", required=True)
    p.add_argument("--monitoring", required=True)
    p.add_argument("--nadchodzace")
    p.add_argument("--sekcja", action="append", default=[])
    p.add_argument("--na-sucho", action="store_true")
    a = p.parse_args()
    tekst = zbuduj(a)
    if a.na_sucho:
        print(tekst)
        return 0
    r = f"repos/{a.repo}"
    pry = [x for x in lista(f"{r}/pulls?state=open&base=main")
           if (x["head"]["repo"] or {}).get("full_name", "").lower() == a.repo.lower()
           and not x["head"]["ref"].startswith("auto/")]
    for x in pry:
        nr = x["number"]
        stary = next((k["id"] for k in lista(f"{r}/issues/{nr}/comments")
                      if k["user"]["login"] == BOT and k["body"].startswith(MARKER)), None)
        if stary:
            gh("-X", "PATCH", f"{r}/issues/comments/{stary}", dane={"body": tekst})
        else:
            gh(f"{r}/issues/{nr}/comments", dane={"body": tekst})
        print(f"PODGLAD\t#{nr}\t{'zaktualizowany' if stary else 'dodany'}")
    zgl = next((i for i in lista(f"{r}/issues?state=open&creator=github-actions%5Bbot%5D")
                if "pull_request" not in i and i["title"] == TYTUL), None)
    if pry and zgl:
        gh(f"{r}/issues/{zgl['number']}/comments",
           dane={"body": "Podgląd inspekcji jest teraz w otwartych PR: " + ", ".join(f"#{x['number']}" for x in pry)})
        gh("-X", "PATCH", f"{r}/issues/{zgl['number']}", dane={"state": "closed"})
        print(f"ZGLOSZENIE_ZAMKNIETE\t#{zgl['number']}")
    elif not pry and zgl:
        gh("-X", "PATCH", f"{r}/issues/{zgl['number']}", dane={"body": tekst})
        print(f"ZGLOSZENIE\t#{zgl['number']}")
    elif not pry:
        nowe = gh(f"{r}/issues", dane={"title": TYTUL, "body": tekst})
        print(f"ZGLOSZENIE\t#{nowe['number']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
