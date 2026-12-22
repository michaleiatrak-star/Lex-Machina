#!/usr/bin/env python3
"""T57 — status projektu ustawy w check_procedowane.py: weto, Trybunał, zakończenie i ogłoszenie bez ELI z Sejmu."""
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_procedowane import announced_index, bill_status  # noqa: E402

DZU = announced_index([
    {"ELI": "DU/2026/1744", "type": "Ustawa", "announcementDate": "2026-11-06", "promulgation": "2026-12-18",
     "title": "Ustawa z dnia 6 listopada 2026 r. o zmianie ustawy - Karta Nauczyciela"},
    {"ELI": "DU/2025/1849", "type": "Ustawa", "announcementDate": "2025-11-21", "promulgation": "2025-12-23",
     "title": "Ustawa z dnia 21 listopada 2025 r. o zmianie ustawy - Karta Nauczyciela"},
])


def process(*stages, **extra):
    return {"passed": True, "titleFinal": "o zmianie ustawy – Karta Nauczyciela",
            "stages": [{"stageName": n, "date": d, "decision": x} for n, d, x in stages], **extra}


class StatusTest(unittest.TestCase):
    def test_announced_without_eli_in_sejm(self):
        p = process(("III czytanie na posiedzeniu Sejmu", "2026-11-06", "uchwalono"), ("Ustawę przekazano Prezydentowi do podpisu", "2026-11-27", None))
        self.assertEqual(bill_status(p, DZU), ("OGŁOSZONA", "DU/2026/1744"))

    def test_same_title_other_act_is_not_a_match(self):
        p = process(("III czytanie na posiedzeniu Sejmu", "2026-12-18", "uchwalono"))
        self.assertEqual(bill_status(p, DZU), ("UCHWALONA", None))

    def test_veto_and_tribunal(self):
        self.assertEqual(bill_status(process(("Wniosek Prezydenta (weto)", "2026-11-13", None)), DZU)[0], "WETO")
        self.assertEqual(bill_status(process(("Prezydent skierował ustawę do Trybunału Konstytucyjnego", "2026-11-13", None)), DZU)[0], "W TRYBUNALE")

    def test_closed(self):
        p = process(("Rozpatrywanie na forum Sejmu wniosku Prezydenta", "2026-12-01", "nie uchwalona ponownie"))
        self.assertEqual(bill_status(p, DZU)[0], "ZAKOŃCZONY")
        p = process(("Wycofano", "2026-12-01", None), passed=False, closureDate="2026-12-01")
        self.assertEqual(bill_status(p, DZU)[0], "ZAKOŃCZONY")
        self.assertEqual(bill_status(process(("I czytanie w komisjach", "2026-12-01", None), passed=False), DZU)[0], "W TOKU")


if __name__ == "__main__":
    unittest.main()
