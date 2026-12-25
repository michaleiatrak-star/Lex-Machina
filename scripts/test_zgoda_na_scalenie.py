#!/usr/bin/env python3
"""Testy zgoda_na_scalenie.py: samodzielna aktualizacja tylko przy czystym wyniku."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zgoda_na_scalenie import powody  # noqa: E402

CZYSTE = {
    "monitoring.txt": "PLIKI=599 ZNALEZISKA=0 BLEDY_ELI=0",
    "roznice.txt": "AKTY=0 STARA_WARTOSC=0 BRAK_ARTYKULU=0 ZMIENIONY_PRZEPIS=0 BLEDY_ELI=0",
    "migawka.txt": "ZNALEZISKA_OD_MIGAWKI=0 BLEDY_ELI=0",
}
PLIKI = ["Wersja rozwojowa rozpakowana/dr-01-x/KATALOG-TJ.md", "WERSJA ROZWOJOWA/dr-01-x.zip"]


class Zgoda(unittest.TestCase):
    def sprawdz(self, regresja="0", pliki=None, bez=(), **zmiany):
        with tempfile.TemporaryDirectory() as tmp:
            for nazwa, tekst in {**CZYSTE, **{k.replace("_", "."): v for k, v in zmiany.items()}}.items():
                if nazwa not in bez:
                    (Path(tmp) / nazwa).write_text(tekst + "\n", encoding="utf-8")
            return powody(regresja, [Path(tmp) / n for n in CZYSTE], PLIKI if pliki is None else pliki)

    def test_czysty_wynik(self):
        self.assertEqual(self.sprawdz(), [])

    def test_odmowy(self):
        for opis, wynik in {
            "regresja": self.sprawdz(regresja="1"),
            "regresja bez kodu": self.sprawdz(regresja=""),
            "znalezisko": self.sprawdz(monitoring_txt="PLIKI=599 ZNALEZISKA=1 BLEDY_ELI=0"),
            "błąd ELI": self.sprawdz(migawka_txt="ZNALEZISKA_OD_MIGAWKI=0 BLEDY_ELI=2"),
            "przepis do przeczytania": self.sprawdz(roznice_txt="STARA_WARTOSC=0 ZMIENIONY_PRZEPIS=3 BLEDY_ELI=0"),
            "wyjątek zamiast wyniku": self.sprawdz(monitoring_txt="Traceback (most recent call last):"),
            "brak pliku": self.sprawdz(bez=("roznice.txt",)),
            "skrypt": self.sprawdz(pliki=[*PLIKI, "scripts/mapy_tj.py"]),
            "workflow": self.sprawdz(pliki=[".github/workflows/x.yml"]),
            "bez plików": self.sprawdz(pliki=[]),
        }.items():
            self.assertTrue(wynik, opis)


if __name__ == "__main__":
    unittest.main()
