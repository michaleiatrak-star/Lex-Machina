#!/usr/bin/env python3
"""Raport inspekcji: nowe / nadal otwarte / załatwione i zgłoszenie, którego skrypt nie zamyka."""
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import podglad_inspekcji_pr as p

A = "BRAK_NOWELIZACJI\tdr-01/mod-a.md\tDU/2026/1\t2026/10 od 2027-01-01\tUstawa A"
B = "ZMIANA_WESZLA\tdr-02/mod-b.md\tDU/2026/2\t2026/11 od 2026-12-01\tUstawa B"
OK = "ZNALEZISKA=1 BLEDY_ELI=0"
C = "ODWROTNA_BRAK\tdr-03/mod-c.md\tDU/2026/3\t2026/12 od 2027-02-01\tUstawa C"


class Raport(unittest.TestCase):
    def setUp(self):
        self.kat = Path(tempfile.mkdtemp())

    def raport(self, dzien, mon, odw="", poprzednia=None):
        for nazwa, tresc in (("mon", mon), ("odw", odw)):
            plik = self.kat / nazwa
            plik.unlink(missing_ok=True)
            if tresc is not None:
                plik.write_text(tresc, encoding="utf-8")
        a = SimpleNamespace(dzien=dzien, przebieg="URL", monitoring=str(self.kat / "mon"), nadchodzace=None,
                            sekcja=[f"Kontrola odwrotna={self.kat / 'odw'}"])
        return p.zbuduj(a, p.odczytaj_stan(poprzednia))

    def test_nowe_otwarte_zalatwione(self):
        d1 = self.raport("2026-12-30", f"{A}\n{B}\nZNALEZISKA=2 BLEDY_ELI=0", "ZNALEZISKA=0 BLEDY_ELI=0")
        self.assertIn("Nowe od poprzedniego sprawdzenia: 2", d1)
        self.assertLess(d1.index("ZMIANA_WESZLA"), d1.index("BRAK_NOWELIZACJI"))
        # B wdrożone, A zostaje (tytuł przycięty inaczej), C doszło.
        d2 = self.raport("2026-12-31", f"{A[:-3]}\nZNALEZISKA=1 BLEDY_ELI=0", f"{C}\nZNALEZISKA=1 BLEDY_ELI=0", d1)
        self.assertIn("Nowe od poprzedniego sprawdzenia (2026-12-30): 1", d2)
        self.assertIn("Nadal otwarte z wcześniejszych dni: 1", d2)
        self.assertIn("(usunięte z listy): 1", d2)
        self.assertNotIn("Ustawa B", d2)
        self.assertLess(d2.index("Ustawa C"), d2.index("mod-a.md"))
        d3 = self.raport("2027-01-01", "ZNALEZISKA=0 BLEDY_ELI=0", "ZNALEZISKA=0 BLEDY_ELI=0", d2)
        self.assertIn("(2026-12-31): 0", d3)
        self.assertIn("wcześniejszych dni: 0", d3)
        self.assertIn("(usunięte z listy): 2", d3)

    def test_brak_wyniku_niczego_nie_zalatwia(self):
        d1 = self.raport("2026-12-30", f"{A}\n{OK}")
        for zepsuty in (None, "Traceback…\nskrypt.py: error: brak argumentu"):
            d2 = self.raport("2026-12-31", zepsuty, "", d1)
            self.assertIn("brak wyniku", d2)
            self.assertIn("(usunięte z listy): 0", d2)
        d3 = self.raport("2027-01-01", f"{A}\n{OK}", "", d2)
        self.assertIn("(2026-12-31): 0", d3)
        self.assertIn("wcześniejszych dni: 1", d3)

    def test_bledy_eli_niczego_nie_zalatwiaja(self):
        d1 = self.raport("2026-12-30", f"{A}\n{OK}")
        d2 = self.raport("2026-12-31", "ZNALEZISKA=0 BLEDY_ELI=3", "", d1)
        self.assertIn("niesprawdzone przez błędy ELI: 1", d2)
        self.assertIn("(usunięte z listy): 0", d2)
        self.assertIn("wcześniejszych dni: 1", self.raport("2027-01-01", f"{A}\n{OK}", "", d2))

    def test_stan_mimo_skrocenia(self):
        wiele = "\n".join(f"BRAK\tmod-{i}.md\tDU/2026/{i}\tx\t{'t' * 200}" for i in range(500)) + f"\n{OK}"
        with mock.patch.object(p, "LIMIT", 12000):
            d1 = self.raport("2026-12-30", wiele)
        self.assertIn("podgląd skrócony", d1)
        self.assertIn("(2026-12-30): 0", self.raport("2026-12-31", wiele, "", d1))

    def test_zgloszenie_zostaje_otwarte_przy_otwartym_pr(self):
        (self.kat / "mon").write_text(A, encoding="utf-8")
        wywolania = []
        pr = {"number": 7, "head": {"ref": "claude/x", "repo": {"full_name": "o/r"}}}
        zgl = {"number": 250, "title": p.TYTUL, "body": ""}

        def lista(sciezka):
            return [pr] if "/pulls?" in sciezka else [zgl] if "/issues?" in sciezka else []
        argv = ["x", "--repo", "o/r", "--przebieg", "U", "--dzien", "2026-12-30", "--monitoring", str(self.kat / "mon")]
        with mock.patch.object(p, "lista", lista), mock.patch.object(p, "gh", lambda *a, dane=None: wywolania.append((a, dane))), \
                mock.patch("sys.argv", argv):
            self.assertEqual(p.main(), 0)
        self.assertEqual([a[-1] for a, _ in wywolania], ["repos/o/r/issues/250", "repos/o/r/issues/7/comments"])
        self.assertFalse(any("state" in dane for _, dane in wywolania))


if __name__ == "__main__":
    unittest.main()
