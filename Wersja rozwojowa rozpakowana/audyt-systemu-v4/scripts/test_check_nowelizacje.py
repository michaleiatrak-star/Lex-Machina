#!/usr/bin/env python3
"""T58 — check_nowelizacje.py: akt bez t.j., dalszy etap wejścia w życie w tabeli A, zapis zbiorczy „N zmian”."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
SCRIPT = Path(__file__).resolve().parent / "check_nowelizacje.py"
sys.path.insert(0, str(SCRIPT.parent))
import check_nowelizacje  # noqa: E402
from check_nowelizacje import collective_until, keep_scope, marker_owner, previous_rows, stale_no_change_claims  # noqa: E402

ACTS = {
    "DU/2024/1221": {"title": "Ustawa A", "promulgation": "2024-08-12", "references": {"Akty zmieniające": [
        {"id": "DU/2025/637", "date": "2025-05-30"}, {"id": "DU/2025/1734", "date": "2026-06-10"}]}},
    "DU/2025/637": {"title": "Ustawa o zmianie A", "promulgation": "2025-05-15", "references": {}},
    "DU/2025/1734": {"title": "Druga ustawa o zmianie A", "promulgation": "2025-12-09", "references": {}},
}
REG = ("<!-- GENEROWANE:check_nowelizacje.py START -->\n<!-- GENEROWANE:check_nowelizacje.py KONIEC -->\n"
       "## C. Odczyt W-4\n\n| Nowelizacja | Odczyt | Wynik |\n|---|---|---|\n| 2025/1734 | 2026-12-22 | odczyt |\n")


def run(header: str) -> tuple[str, str]:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        cache, mods = root / "cache", root / "dr-11-x" / "modules"
        cache.mkdir()
        mods.mkdir(parents=True)
        for act, data in ACTS.items():
            (cache / (act.replace("/", "-") + ".json")).write_text(json.dumps(data), encoding="utf-8")
        (mods / "mod-a.md").write_text(f"# A\n\n{header}\n", encoding="utf-8")
        reg = root / "rejestr.md"
        reg.write_text(REG, encoding="utf-8")
        out = subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), "--cache", str(cache), "--dzis", "2026-12-22",
                              "--rejestr", str(reg)], capture_output=True, text=True, encoding="utf-8")
        return out.stdout + out.stderr, reg.read_text(encoding="utf-8")


AKT = "**Akt:** A (ustawa A) — akt pierwotny, bez t.j.: Dz.U. 2024 poz. 1221"


class OriginalActTest(unittest.TestCase):
    def test_missing_amendment_is_reported(self):
        out, _ = run(AKT + ".")
        self.assertIn("2025/637 od 2025-05-30", out)
        self.assertIn("ZNALEZISKA=2", out)

    def test_later_stage_reaches_registry(self):
        out, reg = run(AKT + " (zm.: 2025/637 od 2025-05-30 — art. 337; 2025/1734 od 2026-06-10 — art. 1; "
                       "2025/1734 [OD 2027-01-18: 2025/1734] — art. 72a (dodany), 73).")
        self.assertIn("ZNALEZISKA=0", out)
        self.assertRegex(reg, r"\| 2027-01-18 \| 2025/1734 — Druga ustawa o zmianie A \| 2024/1221 \| art\. 72a \(dodany\), 73 \|")

    def test_marker_belongs_to_nearest_act(self):
        line = "A — t.j. Dz.U. 2026 poz. 10 (zm. 2026/50 [OD 2027-01-01: 2026/50]); B — t.j. Dz.U. 2026 poz. 20 (zm. 2026/60 [OD 2027-02-01: 2026/60])"
        acts = [("2026", "10"), ("2026", "20")]
        first, second = line.index("[OD 2027-01"), line.index("[OD 2027-02")
        for default in acts:
            self.assertEqual(marker_owner(line, first, acts, default), ("2026", "10"))
            self.assertEqual(marker_owner(line, second, acts, default), ("2026", "20"))

    def test_marker_in_brackets_belongs_to_act_before_them(self):
        line = "FUS — Dz.U. 2026 poz. 1533 t.j. | KPC art. 477 — Dz.U. 2026 poz. 468 (zm. 2026/1608 [OD 2027-01-03: 2026/1608] — art. 477)"
        at = line.index("[OD")
        self.assertEqual(marker_owner(line, at, [("2026", "1533")], ("2026", "1533")), ("2026", "468"))

    def test_registry_only_details_survive(self):
        row = "| 2027-01-18 | 2025/1734 — Druga | 2024/1221 | art. 72a, 74 (dodany) | dr-02/mod |"
        self.assertEqual(previous_rows(row)[("2027-01-18", "2025/1734", "2024/1221")][0], "art. 72a, 74 (dodany)")
        self.assertTrue(keep_scope("art. 72a, 74 (dodany)", "art. 72a"))
        self.assertTrue(keep_scope("art. 9 pkt 6", "—"))
        self.assertFalse(keep_scope("art. 72a", "art. 72a, 74"))
        self.assertFalse(keep_scope("—", "art. 1"))

    def test_collective_count_must_match(self):
        changes = [("DU/2025/637", "", "2025-05-15", ""), ("DU/2025/1734", "", "2025-12-09", "")]
        self.assertEqual(collective_until("(2 zmiany; ELI 2026-01-01)", changes), "2026-01-01")
        self.assertEqual(collective_until("(1 zmiana; ELI 2025-06-01)", changes), "2025-06-01")
        self.assertEqual(collective_until("(1 zmiana; ELI 2026-01-01)", changes), "")
        out, _ = run(AKT + " (1 zmiana; ELI 2025-06-01).")
        self.assertNotIn("2025/637", out)
        self.assertIn("2025/1734 od 2026-06-10", out)


class StaleNoChangeClaimTest(unittest.TestCase):
    """--brak-zmian: twierdzenie „brak zmian po t.j.” wobec listy nowelizacji aktu."""

    def claims(self, line: str) -> list[str]:
        real = check_nowelizacje.eli_json, check_nowelizacje.changes_after
        check_nowelizacje.eli_json = lambda act, cache: {"title": "" if act == "DU/2026/90" else "ogłoszenia jednolitego tekstu ustawy A"}
        check_nowelizacje.changes_after = lambda act, cache: {"newer_tj": [], "changes": [("DU/2026/90", "2026-12-10", "", "")]}
        try:
            with tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / "MAPA.md").write_text(line + "\n", encoding="utf-8")
                out: list[str] = []
                stale_no_change_claims(Path(tmp), Path(tmp), out.append)
                return out
        finally:
            check_nowelizacje.eli_json, check_nowelizacje.changes_after = real

    def test_stale_claim_is_reported(self):
        for claim in ("brak zmian po t.j.", "zero nowelizacji po tekście jednolitym", "ZERO nowelizacji po nim", "po t.j. brak zmian"):
            out = self.claims(f"| A | Dz.U. 2026 poz. 10 t.j. ({claim}) |")
            self.assertEqual(len(out), 1, claim)
            self.assertIn("2026/90 od 2026-12-10", out[0])

    def test_listed_scoped_and_previous_are_not(self):
        for line in ("Dz.U. 2026 poz. 10 t.j. (brak zmian po t.j. do 2026-10-15; po t.j.: 2026/90 od 2026-12-10)",
                     "Dz.U. 2026 poz. 10; brzmienie bez zmian po t.j. w tych przepisach",
                     "poprzedni t.j. Dz.U. 2022 poz. 10; brak zmian po t.j."):
            self.assertEqual(self.claims(line), [], line)



class DatyZmianTest(unittest.TestCase):
    """Data wejścia zmiany dla aktu: metadane i /references bywają niepełne; korekta daty także dla zmian ujętych w t.j."""

    def zmiany(self, meta: list, refs: list, korekty=()) -> dict:
        akty = {
            "DU/2026/1": {"title": "t.j. A", "legalStatusDate": "2026-05-01", "promulgation": "2026-05-10",
                          "references": {"Tekst jednolity dla aktu": [{"id": "DU/2006/1"}]}},
            "DU/2006/1": {"title": "Ustawa A", "references": {"Akty zmieniające": meta}},
            "DU/2026/90": {"title": "Zmiana A", "promulgation": "2026-12-29", "entryIntoForce": "2027-01-01"},
            "DU/2023/9": {"title": "Reforma A", "promulgation": "2023-09-18", "entryIntoForce": "2027-01-01"},
            "DU/2026/1/references": {}, "DU/2006/1/references": {"Akty zmieniające": refs}}
        real = check_nowelizacje.eli_json, check_nowelizacje.KOREKTY
        check_nowelizacje.eli_json = lambda act, cache: akty[act]
        check_nowelizacje.KOREKTY = list(korekty)
        try:
            return check_nowelizacje.changes_after("DU/2026/1", Path("."))
        finally:
            check_nowelizacje.eli_json, check_nowelizacje.KOREKTY = real

    def test_data_z_references_gdy_brak_w_metadanych(self):
        ref = {"act": {"ELI": "DU/2026/90", "displayAddress": "Dz.U. 2026 poz. 90", "promulgation": "2026-12-29",
                       "title": "Zmiana A"}, "date": "2027-10-01"}
        self.assertEqual([c[:2] for c in self.zmiany([], [ref])["changes"]], [("DU/2026/90", "2027-10-01")])

    def test_korekta_daty_zmiany_ujetej_w_tj(self):
        meta = [{"id": "DU/2023/9", "date": "2027-01-01"}]
        k = {"zmieniajacy": "DU/2023/9", "w_eli": "DU/2006/1", "poprawnie": "DU/2006/1", "data": "2028-01-01"}
        self.assertEqual(self.zmiany(meta, [])["future_in_tj"][0][:2], ("DU/2023/9", "2027-01-01"))
        self.assertEqual(self.zmiany(meta, [], [k])["future_in_tj"][0][:2], ("DU/2023/9", "2028-01-01"))


if __name__ == "__main__":
    unittest.main()
