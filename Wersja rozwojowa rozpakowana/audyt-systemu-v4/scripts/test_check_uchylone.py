#!/usr/bin/env python3
"""check_uchylone: „(uchylony)” z odnośnikiem o przyszłej dacie to nie jednostka uchylona (offline)."""
import tempfile
import unittest
from pathlib import Path

from check_uchylone import repealed_split, scan

TEKST = """Załącznik do obwieszczenia
     Art. 14. 1. Oceny dokonuje lekarz.
    2a.5) Od orzeczenia przysługuje sprzeciw.
      2a. (uchylony)6)
     3. (uchylony)
     Art. 15. (uchylony)7)
     Art. 16. (uchylony)
5)   Obowiązuje do wejścia w życie zmiany, o której mowa w odnośniku 6.
6)   Przez art. 12 pkt 3 lit. b ustawy, o której mowa w odnośniku 1; wejdzie
w życie z dniem 1 stycznia 2027 r.
7)   Przez art. 13 ustawy, o której mowa w odnośniku 1; wejdzie w życie z dniem 1 marca 2027 r.
"""
AKT = ("2026", "1533")


class Uchylone(unittest.TestCase):
    def test_przed_data_i_po_dacie(self):
        self.assertEqual(repealed_split(TEKST, "2026-12-22"),
                         ({("14", "3"), ("16",)}, {("14", "2a"): "2027-01-01", ("15",): "2027-03-01"}))
        units, future = repealed_split(TEKST, "2027-01-01")
        self.assertIn(("14", "2a"), units)
        self.assertEqual(future, {("15",): "2027-03-01"})

    def test_wiersze_modulu(self):
        units, future = repealed_split(TEKST, "2026-12-22")
        with tempfile.TemporaryDirectory() as tmp:
            plik = Path(tmp) / "mod.md"
            plik.write_text("sprzeciw — art. 14 ust. 2a\nsprzeciw — art. 14 ust. 2a (do 31.12.2026)\n"
                            "stawka — art. 14 ust. 3\nart. 14 ust. 3 oznaczono jako nieaktualne\n", encoding="utf-8")
            hits = [(n, u) for n, u, _ in scan(plik, lambda a: units, AKT, {}, None, lambda a: future)]
        self.assertEqual(hits, [(1, "UCHYLANY_OD 2027-01-01 DU/2026/1533 art. 14 2a"), (3, "DU/2026/1533 art. 14 3")])


if __name__ == "__main__":
    unittest.main()
