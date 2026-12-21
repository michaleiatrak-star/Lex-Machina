#!/usr/bin/env python3
"""audit_tj_inventory.py, tryb przyrostowy (--stan): tylko t.j. ogłoszone od dnia ostatniego
przeglądu (włącznie), metryki powołań z pamięci stanu, stan zapisany po przebiegu. Bez sieci."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_tj_inventory as audit  # noqa: E402

UOO = "Obwieszczenie Marszałka Sejmu RP w sprawie ogłoszenia jednolitego tekstu ustawy o obronie Ojczyzny"
ROCZNIK_2026 = {
    1730: {"title": UOO, "promulgation": "2026-12-19"},
    # Ogłoszony przed dniem przeglądu: przyrostowo poza zakresem.
    1500: {"title": UOO.replace("obronie Ojczyzny", "zawodzie psychologa"), "promulgation": "2026-11-02"},
}


class Przyrostowy(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        (root / "dr-13" / "modules").mkdir(parents=True)
        (root / "dr-13" / "modules" / "mod-a.md").write_text(
            "**Akt:** UOO — t.j. Dz.U. 2025 poz. 825\n"
            "Psycholog — t.j. Dz.U. 2024 poz. 10\n", encoding="utf-8")
        self.root = root
        self.stan = root / "stan.json"
        self.stan.write_text(json.dumps({"ostatni_przeglad": "2026-12-16", "tytuly": {
            "2025/825": UOO, "2024/10": UOO.replace("obronie Ojczyzny", "zawodzie psychologa")}}), encoding="utf-8")
        self.lata = []

    def tearDown(self):
        self.tmp.cleanup()

    def run_audit(self, *extra):
        def rocznik(rok):
            self.lata.append(rok)
            return dict(ROCZNIK_2026) if rok == 2026 else {}
        argv = ["audit", "--root", str(self.root), "--stan", str(self.stan), *extra]
        with mock.patch.object(sys, "argv", argv), mock.patch.object(audit, "fetch_year", rocznik), \
                mock.patch.object(audit, "fetch_item", side_effect=AssertionError("bez pobierania")):
            return audit.main()

    def test_tylko_nowe_od_dnia_przegladu_i_zapis_stanu(self):
        self.assertEqual(self.run_audit("--napraw", "--zapisz-stan"), 0)
        self.assertEqual(self.lata, [2026])  # bez pełnych roczników 1997…
        tekst = (self.root / "dr-13" / "modules" / "mod-a.md").read_text(encoding="utf-8")
        self.assertIn("Dz.U. 2026 poz. 1730", tekst)
        self.assertIn("Dz.U. 2024 poz. 10", tekst)  # 2026/1500 ogłoszony przed 16.12: nie ruszany
        stan = json.loads(self.stan.read_text(encoding="utf-8"))
        self.assertEqual(stan["ostatni_przeglad"], audit.date.today().isoformat())
        self.assertEqual(stan["historia"][-1]["od"], "2026-12-16")
        self.assertEqual(stan["historia"][-1]["nowe_tj"], ["2026/1730"])

    def test_blad_api_nie_zapisuje_stanu(self):
        def awaria(rok):
            raise RuntimeError("HTTP Error 404")
        argv = ["audit", "--root", str(self.root), "--stan", str(self.stan), "--zapisz-stan"]
        with mock.patch.object(sys, "argv", argv), mock.patch.object(audit, "fetch_year", awaria):
            self.assertEqual(audit.main(), 2)
        self.assertEqual(json.loads(self.stan.read_text(encoding="utf-8"))["ostatni_przeglad"], "2026-12-16")



class PrzebudowaNaglowka(unittest.TestCase):
    def test_lista_zmian_od_nowego_tj(self):
        line = ("**Akt:** UOO (ustawa o obronie Ojczyzny) — t.j. Dz.U. 2026 poz. 1730 (zm. po t.j.: 2025/1014 od 2025-08-12 — art. 2; "
                "2026/26 [OD 2027-01-01: 2026/26] — art. 525; 2026/1123 [OD 2028-01-01: 2026/1123] — art. 276, 279).")
        info = {"changes": [("DU/2026/1733", "2027-02-01", "2026-12-18", "")],
                "future_in_tj": [("DU/2026/26", "2027-01-01", "2026-01-12", ""), ("DU/2026/1123", "2028-01-01", "2026-08-25", "")]}
        out = audit.przebuduj_naglowek(line, info, "2026-12-21")
        self.assertNotIn("2025/1014", out)
        self.assertIn("zm. po t.j.: 2026/1733 [OD 2027-02-01: 2026/1733] — zakres: tekst nowelizacji w ELI", out)
        self.assertIn("przyszłe ujęte w t.j.: 2026/26 [OD 2027-01-01: 2026/26] — art. 525; 2026/1123 [OD 2028-01-01: 2026/1123] — art. 276, 279).", out)

    def test_bez_zmian_po_tj(self):
        out = audit.przebuduj_naglowek("**Akt:** KW — t.j. Dz.U. 2026 poz. 1372 (zm. po t.j.: 2025/1 od 2025-01-01 — art. 1).",
                                       {"changes": [], "future_in_tj": []}, "2026-12-21")
        self.assertEqual(out, "**Akt:** KW — t.j. Dz.U. 2026 poz. 1372 (po t.j. bez zmian, ELI 2026-12-21).")

if __name__ == "__main__":
    unittest.main()
