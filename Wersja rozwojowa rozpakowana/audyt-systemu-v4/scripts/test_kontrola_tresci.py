#!/usr/bin/env python3
"""T59 — kontrola_tresci.py, roznice_artykulow.py (T60) i kontrola_odwrotna.py na zmyślonym akcie (offline)."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path, PureWindowsPath

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kontrola_tresci as kt  # noqa: E402
import roznice_artykulow as ra  # noqa: E402
from kontrola_odwrotna import zmieniane_z_tekstu  # noqa: E402


def akt(artykuly: dict) -> kt.Akt:
    a = object.__new__(kt.Akt)
    a.art, a._w, a.uchylone, a.zrodlo, a.indeksy = dict(artykuly), {}, set(), "html", {}
    return a


STARY = {"5": "Art. 5. 1. Termin wynosi 14 dni. 2. Kara do 500 zł.", "6": "Art. 6. Organ wydaje decyzję w sprawie zezwolenia.",
         "7": "Art. 7. 1. Wniosek składa strona. 2. Organem jest starosta.", "8": "Art. 8. Bez zmian: 30 dni."}
NOWY = {"5": "Art. 5. 1. Termin wynosi 21 dni. 2. Kara do 500 zł.", "6": "Art. 6. (uchylony)",
        "7": "Art. 7. 1. Wniosek składa strona. 2. Organem jest wojewoda.", "8": "Art. 8. Bez zmian: 30 dni."}
GLOWA = "# M\n\n**Akt:** UX (ustawa X) — t.j. Dz.U. 2026 poz. 10.\n" + "\n" * 28


def modul(root: Path, wiersze: str) -> Path:
    f = root / "dr-99-x" / "modules" / "mod-x.md"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(GLOWA + wiersze + "\n", encoding="utf-8")
    return f


class Tresc(unittest.TestCase):
    def kody(self, wiersz: str) -> list:
        with tempfile.TemporaryDirectory() as t:
            f = modul(Path(t), wiersz)
            return [z[0] for z in kt.kontroluj(f, "mod-x.md", lambda a: akt(NOWY), Path(t))["znaleziska"]]

    def test_wartosc_spoza_przepisu(self):
        self.assertEqual(self.kody("- odwołanie w terminie 14 dni (art. 5 ust. 1 UX)"), ["WARTOSC_SPOZA_PRZEPISU"])

    def test_wartosc_zgodna(self):
        self.assertEqual(self.kody("- odwołanie w terminie 21 dni (art. 5 ust. 1 UX)"), [])


class Roznice(unittest.TestCase):
    def kody(self, wiersz: str) -> list:
        with tempfile.TemporaryDirectory() as t:
            f = modul(Path(t), wiersz)
            return [z[0] for z in ra.wiersze(Path(t), [f], {"DU/2026/10": ra.roznice(akt(STARY), akt(NOWY))}, Path(t))]

    def test_znaleziska(self):
        self.assertEqual(self.kody("- termin 14 dni (art. 5 ust. 1 UX)"), ["STARA_WARTOSC"])
        self.assertEqual(self.kody("- zezwolenie (art. 6 UX)"), ["BRAK_ARTYKULU"])
        self.assertEqual(self.kody("- organ (art. 7 ust. 2 UX)"), ["ZMIENIONY_PRZEPIS"])

    def test_bez_falszywych_alarmow(self):
        self.assertEqual(self.kody("- wniosek (art. 7 ust. 1 UX)"), [])  # zmienił się inny ustęp
        self.assertEqual(self.kody("- 30 dni (art. 8 UX)"), [])
        self.assertNotIn("STARA_WARTOSC", self.kody("- termin 21 dni (art. 5 ust. 1 UX)"))


class Odwrotna(unittest.TestCase):
    def test_publikatory(self):
        t = ("Art. 1. W ustawie z dnia 30 sierpnia 2023 r. o zmianie ustawy (Dz. U. poz. 2005, z 2024 r. poz. 1572) w art. 30: … "
             "Art. 3. W ustawie z dnia 20 marca 2025 r. o rynku pracy (Dz. U. z 2026 r. poz. 1575 i 1605) w art. 290 …")
        self.assertEqual(zmieniane_z_tekstu(t), {"DU/2023/2005", "DU/2026/1575"})


class Rejestry(unittest.TestCase):
    def test_klucz_w_windows(self):
        root = PureWindowsPath(r"C:\lex")
        self.assertEqual(kt.sciezka_rejestru(root / "dr-99-x" / "modules" / "mod-x.md", root), "dr-99-x/modules/mod-x.md")

    def test_offline(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            modul(root, "- x")
            ref = root / "audyt-systemu-v4" / "references"
            ref.mkdir(parents=True)

            def kod(skrypt):
                return subprocess.run([sys.executable, str(HERE / skrypt), "--sprawdz", "--root", t], capture_output=True, env=os.environ).returncode
            self.assertEqual(kod("roznice_artykulow.py"), 1)
            (ref / "ROZNICE-TJ.json").write_text(json.dumps({"DU/2026/10": {}}), encoding="utf-8")
            self.assertEqual(kod("roznice_artykulow.py"), 0)
            wpis = {"sha": "x", "data": "2026-12-22", "otwarte": 0, "mechaniczna": {}}
            for otwarte, oczekiwany in ((0, 0), (1, 1)):
                rel = "dr-99-x/modules/mod-x.md"
                m = {**wpis, "sha": kt.sha((root / rel).read_text(encoding="utf-8")), "otwarte": otwarte}
                (ref / "KONTROLA-TRESCI.json").write_text(json.dumps({"moduly": {rel: m}, "decyzje": {}}), encoding="utf-8")
                self.assertEqual(kod("kontrola_tresci.py"), oczekiwany)


if __name__ == "__main__":
    unittest.main(verbosity=1)
