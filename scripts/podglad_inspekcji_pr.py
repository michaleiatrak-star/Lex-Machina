#!/usr/bin/env python3
"""Wynik codziennej inspekcji: stałe zgłoszenie TYTUL i podgląd w otwartych PR do main.

Zgłoszenie jest nadpisywane codziennie i nigdy nie jest zamykane przez skrypt. Osobno pokazuje znaleziska nowe
od poprzedniego sprawdzenia i nadal otwarte; wdrożone znikają (zostaje ich liczba). Poprzedni stan: skróty
znalezisk w ukrytym wierszu STAN treści zgłoszenia. PR: jeden komentarz (znacznik MARKER) z tą samą treścią;
pomija PR z forków i gałęzie auto/*.

Użycie: podglad_inspekcji_pr.py --repo wlasciciel/repo --przebieg URL --dzien RRRR-MM-DD
        --monitoring monitoring.txt [--nadchodzace monitoring.md] [--sekcja "Tytuł=plik.txt" …] [--na-sucho]
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

MARKER = "<!-- inspekcja-dzienna -->"
TYTUL = "Monitoring zmian w aktach modułów DR"
BOT = "github-actions[bot]"
LIMIT = 60000  # GitHub: 65 536 znaków
STAN = re.compile(r"<!-- stan-inspekcji: (\{.*?\}) -->")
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


def znaleziska(tekst: str) -> list[str]:
    return list(dict.fromkeys(w for w in tekst.splitlines() if "\t" in w))


def skrot(wiersz: str) -> str:
    """Tożsamość znaleziska: rodzaj, moduł, akt, zmiana; bez tytułu, który bywa przycinany inaczej."""
    return hashlib.sha256("\t".join(wiersz.split("\t")[:4]).encode()).hexdigest()[:10]


def odczytaj_stan(tresc: str | None) -> dict | None:
    m = STAN.search(tresc or "")
    try:
        return json.loads(m.group(1)) if m else None
    except ValueError:
        return None


def zbuduj(a, poprzedni: dict | None = None) -> str:
    """Raport; poprzedni = odczytaj_stan(treść zgłoszenia), None przy pierwszym sprawdzeniu."""
    dawne = (poprzedni or {}).get("z", {})
    od = (poprzedni or {}).get("dzien")
    zrodla = [("Monitoring nowelizacji", czytaj(a.monitoring))]
    for s in a.sekcja:
        tytul, _, plik = s.partition("=")
        zrodla.append((tytul, czytaj(plik)))

    stan, nowe, otwarte, zamkniete, kontrole = {}, [], [], 0, []
    for tytul, tresc in zrodla:
        byly = set(dawne.get(tytul, []))
        wynik = re.findall(r"^.*\bBLEDY_ELI=(\d+).*$", tresc or "", re.M)
        if not wynik:
            # Brak wyniku albo sam komunikat błędu: nic nie zostało sprawdzone, znaleziska nie są załatwione.
            stan[tytul] = sorted(byly)
            kontrole.append(f"- **{tytul}: brak wyniku — sprawdź przebieg** (wcześniej otwarte: {len(byly)})")
            continue
        wiersze = znaleziska(tresc)
        teraz = {skrot(w) for w in wiersze}
        # Część aktów nieodczytana z ELI: brak pozycji na liście nie znaczy, że jest załatwiona.
        niepewne = byly - teraz if int(wynik[-1]) else set()
        teraz |= niepewne
        stan[tytul] = sorted(teraz)
        zamkniete += len(byly - teraz)
        nowe += [w for w in wiersze if skrot(w) not in byly]
        otwarte += [w for w in wiersze if skrot(w) in byly]
        ostatni = [w for w in tresc.splitlines() if w.strip() and "\t" not in w][-1:]
        kontrole.append(f"- {tytul}: {len(wiersze)}" + (f" (`{ostatni[0].strip()[:200]}`)" if ostatni else "")
                        + (f"; niesprawdzone przez błędy ELI: {len(niepewne)}" if niepewne else ""))
    # Jedna zmiana bywa w monitoringu i w kontroli odwrotnej; weszłe w życie na początku.
    nowe.sort(key=lambda w: not w.startswith(WESZLY))
    otwarte.sort(key=lambda w: not w.startswith(WESZLY))

    out = [MARKER, f"## Inspekcja dzienna {a.dzien}", "",
           f"Stan gałęzi `main`. Pełny raport: artefakt `monitoring-dr` w {a.przebieg}", "",
           f"### Nowe od poprzedniego sprawdzenia{f' ({od})' if od else ''}: {len(nowe)}", ""]
    out += [*blok(nowe, 60), ""] if nowe else []
    out += [f"### Nadal otwarte z wcześniejszych dni: {len(otwarte)}", ""]
    if otwarte:
        out += ["<details><summary>Lista</summary>", "", *blok(otwarte, 60), "", "</details>", ""]
    out += [f"Załatwione od poprzedniego sprawdzenia (usunięte z listy): {zamkniete}", "",
            "### Kontrole", "", *kontrole, ""]
    nad = czytaj(a.nadchodzace)
    if nad:
        tab = [w for w in nad.splitlines() if w.startswith("| 20")]
        if tab:
            out += [f"<details><summary>Nadchodzące zmiany, odnotowane w modułach: {len(tab)}</summary>", "",
                    "| Wchodzi | Nowelizacja | Akt (t.j.) |", "|---|---|---|",
                    *("|".join(w.split("|")[:4]) + "|" for w in tab[:60]), "", "</details>"]
    tekst = "\n".join(out)
    # Stan na początku: limit znaków ucina koniec.
    znak = f"<!-- stan-inspekcji: {json.dumps({'dzien': a.dzien, 'z': stan}, ensure_ascii=False, separators=(',', ':'))} -->"
    tekst = tekst.replace(MARKER, f"{MARKER}\n{znak}", 1)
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
    p.add_argument("--poprzednie", help="z --na-sucho: plik z poprzednią treścią zgłoszenia")
    a = p.parse_args()
    if a.na_sucho:
        print(zbuduj(a, odczytaj_stan(czytaj(a.poprzednie))))
        return 0
    r = f"repos/{a.repo}"
    zgl = next((i for i in lista(f"{r}/issues?state=open&creator=github-actions%5Bbot%5D")
                if "pull_request" not in i and i["title"] == TYTUL), None)
    tekst = zbuduj(a, odczytaj_stan(zgl["body"]) if zgl else None)
    # Zgłoszenie zostaje otwarte na stałe: jest też pamięcią poprzedniego sprawdzenia.
    if zgl:
        gh("-X", "PATCH", f"{r}/issues/{zgl['number']}", dane={"body": tekst})
        print(f"ZGLOSZENIE\t#{zgl['number']}")
    else:
        nowe = gh(f"{r}/issues", dane={"title": TYTUL, "body": tekst})
        print(f"ZGLOSZENIE\t#{nowe['number']}")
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
    return 0


if __name__ == "__main__":
    sys.exit(main())
