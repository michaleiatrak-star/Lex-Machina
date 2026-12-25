#!/usr/bin/env python3
"""Czy codzienna aktualizacja t.j. może wejść do main bez człowieka (tj-eli-codziennie.yml).

Zgoda tylko przy regresji PASS, zerze znalezisk i błędów ELI w każdej kontroli oraz zmianach wyłącznie
w plikach aktualizacji. Brak pliku wyniku, brak wiersza z liczbami albo inny plik = odmowa (fail-closed);
wtedy aktualizacja czeka w PR na gałęzi auto/tj-eli jak dotąd.

Użycie: zgoda_na_scalenie.py --regresja KOD --wynik plik.txt [--wynik …] < lista_zmienionych_plików
Kod wyjścia: 0 zgoda, 1 odmowa (powody na wyjściu).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Liczniki, które muszą wynosić 0: znaleziska, błędy odczytu, wiersze czekające na odczyt człowieka.
LICZNIK_RE = re.compile(r"\b(ZNALEZISKA\w*|BLEDY_ELI|STARA_WARTOSC|BRAK_ARTYKULU|ZMIENIONY_PRZEPIS)=(\d+)")
ROZWOJOWA, PACZKI = "Wersja rozwojowa rozpakowana/", "WERSJA ROZWOJOWA/"


def powody(regresja: str, wyniki: list[Path], pliki: list[str]) -> list[str]:
    out = [] if regresja == "0" else [f"regresja: kod {regresja or 'brak'}"]
    for plik in wyniki:
        liczniki = LICZNIK_RE.findall(plik.read_text(encoding="utf-8")) if plik.is_file() else []
        nazwy = {nazwa for nazwa, _ in liczniki}
        if not any(n.startswith("ZNALEZISKA") or n == "ZMIENIONY_PRZEPIS" for n in nazwy) or "BLEDY_ELI" not in nazwy:
            out.append(f"{plik.name}: brak wyniku kontroli")
        out += [f"{plik.name}: {nazwa}={ile}" for nazwa, ile in dict.fromkeys(liczniki) if ile != "0"]
    if not pliki:
        out.append("brak listy zmienionych plików")
    for nazwa in pliki:
        dane = nazwa.startswith(ROZWOJOWA) and nazwa.endswith((".md", ".json"))
        paczka = nazwa.startswith(PACZKI) and nazwa.endswith((".zip", ".json", ".txt"))
        if not (dane or paczka):
            out.append(f"plik spoza aktualizacji: {nazwa}")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--regresja", required=True)
    ap.add_argument("--wynik", action="append", type=Path, required=True)
    args = ap.parse_args()
    odmowa = powody(args.regresja, args.wynik, [w for w in sys.stdin.read().splitlines() if w])
    print("ZGODA" if not odmowa else "ODMOWA\n" + "\n".join(f"- {p}" for p in odmowa))
    return 1 if odmowa else 0


if __name__ == "__main__":
    sys.exit(main())
