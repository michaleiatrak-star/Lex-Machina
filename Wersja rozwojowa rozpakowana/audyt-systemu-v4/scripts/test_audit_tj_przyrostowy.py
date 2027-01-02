#!/usr/bin/env python3
"""audit_tj_inventory.py, tryb przyrostowy (--stan): tylko t.j. ogłoszone od dnia ostatniego
przeglądu (włącznie), metryki powołań z pamięci stanu, stan zapisany po przebiegu. Bez sieci."""
import io
import json
import sys
import tempfile
import unittest
import urllib.error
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
        self.assertEqual(self.lata, list(range(2026, audit.date.today().year + 1)))  # bez pełnych roczników 1997…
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

    def test_zostaja_jednostki_wchodzace_pozniej(self):
        """ELI podaje jedną datę wejścia nowelizacji (2024/1562: 2024-11-05); jednostki od 2027-01-01 zostają."""
        line = ("**Akt:** UPol (ustawa o Policji) — t.j. Dz.U. 2026 poz. 1781 (zm. po t.j.: 2026/1281 od 2026-10-31 — art. 19; "
                "2026/187 [OD 2028-05-19: 2026/187] — art. 25, 35a; przyszłe ujęte w t.j.: "
                "2024/1562 [OD 2027-01-01: 2024/1562] — art. 28 ust. 5 (uchylony), 28b (dodany)).")
        out = audit.przebuduj_naglowek(line, {"changes": [], "future_in_tj": [("DU/2026/187", "2028-05-19", "", "")]}, "2026-12-30")
        self.assertEqual(out, "**Akt:** UPol (ustawa o Policji) — t.j. Dz.U. 2026 poz. 1781 (przyszłe ujęte w t.j.: "
                         "2024/1562 [OD 2027-01-01: 2024/1562] — art. 28 ust. 5 (uchylony), 28b (dodany); "
                         "2026/187 [OD 2028-05-19: 2026/187] — art. 25, 35a).")

    def test_kilka_dat_jednej_nowelizacji(self):
        line = ("**Akt:** X — t.j. Dz.U. 2026 poz. 9 (zm. po t.j.: 2026/5 od 2026-04-16 — art. 1; "
                "2026/5 [OD 2027-06-30: 2026/5] — art. 2; 2026/5 [OD dnia z komunikatu (art. 21)] — art. 3).")
        ujete = audit.przebuduj_naglowek(line, {"changes": [], "future_in_tj": []}, "2026-12-30")
        self.assertNotIn("art. 1;", ujete)
        self.assertIn("2026/5 [OD 2027-06-30: 2026/5] — art. 2", ujete)
        self.assertIn("dnia z komunikatu", ujete)
        po = audit.przebuduj_naglowek(line, {"changes": [("DU/2026/5", "2026-04-16", "", "")], "future_in_tj": []}, "2026-12-30")
        self.assertIn("2026/5 od 2026-04-16 — art. 1; 2026/5 [OD 2027-06-30: 2026/5] — art. 2", po)

    def test_data_obwieszczenia(self):
        z = audit.zamien_date_obwieszczenia
        self.assertEqual(z("Dz.U. 2026 poz. 1781 t.j. (obwieszczenie Marszałka Sejmu z 10.04.2025)", "2025-04-10", "2026-12-04"),
                         "Dz.U. 2026 poz. 1781 t.j. (obwieszczenie Marszałka Sejmu z 4.12.2026)".replace("z 4.12", "z 04.12"))
        self.assertEqual(z("obwieszczenie z 9 maja 2025 r.", "2025-05-09", "2026-12-04"), "obwieszczenie z 4 grudnia 2026 r.")
        self.assertEqual(z("stan na 10.04.2025", "2025-04-10", "2026-12-04"), "stan na 10.04.2025")

    def test_bez_zmian_po_tj(self):
        out = audit.przebuduj_naglowek("**Akt:** KW — t.j. Dz.U. 2026 poz. 1372 (zm. po t.j.: 2025/1 od 2025-01-01 — art. 1).",
                                       {"changes": [], "future_in_tj": []}, "2026-12-21")
        self.assertEqual(out, "**Akt:** KW — t.j. Dz.U. 2026 poz. 1372 (po t.j. bez zmian, ELI 2026-12-21).")


class AwariaLacza(unittest.TestCase):
    """Brak połączenia z ELI kończy próby szybko; chwilowe 404/5xx są dalej ponawiane."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "ROUTING-MAP.md").write_text("| UOO | t.j. Dz.U. 2025 poz. 825 |\n", encoding="utf-8")
        self.bezp = audit.Bezpiecznik()
        self.bezp.awaria.wait = lambda _s=None: self.bezp.awaria.is_set()  # bez czekania
        self.proby = []

    def run_audit(self, odpowiedz):
        def urlopen(request, timeout):
            self.proby.append(request.full_url)
            return odpowiedz(len(self.proby), request.full_url)
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["audit", "--root", str(self.root), "--mode", "maps"]), \
                mock.patch.object(audit, "BEZPIECZNIK", self.bezp), mock.patch.object(sys, "stdout", out), \
                mock.patch.object(audit.urllib.request, "urlopen", urlopen):
            return audit.main(), out.getvalue()

    def test_brak_polaczenia_konczy_proby(self):
        def awaria(_n, _url):
            raise TimeoutError("timed out")
        kod, out = self.run_audit(awaria)
        self.assertEqual(kod, 2)  # nigdy pusty sukces
        self.assertIn("ELI_NIEDOSTEPNE", out)
        self.assertLessEqual(len(self.proby), audit.PROG_AWARII + audit.WATKI)

    def test_blad_http_nie_uruchamia_bezpiecznika(self):
        def http(_n, url):
            raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)
        kod, out = self.run_audit(http)
        self.assertEqual(kod, 2)
        self.assertNotIn("ELI_NIEDOSTEPNE", out)
        self.assertEqual(len(self.proby) % audit.PROB_ROCZNIKA, 0)
        self.assertGreater(len(self.proby), 100)  # każdy rocznik: pełna liczba prób

    def test_pojedyncze_przerwy_nie_koncza_przegladu(self):
        def przerywane(n, url):
            if n % 3 == 0:
                raise TimeoutError("timed out")
            items = [{"pos": 825, "title": UOO}] if "/2025" in url else []
            return io.StringIO(json.dumps({"items": items}))
        kod, out = self.run_audit(przerywane)
        self.assertEqual(kod, 0, out)
        self.assertIn("VALID_TJ_CLAIMS=1", out)


if __name__ == "__main__":
    unittest.main()
