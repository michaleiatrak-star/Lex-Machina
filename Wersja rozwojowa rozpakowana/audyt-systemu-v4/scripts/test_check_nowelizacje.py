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
from check_nowelizacje import collective_until, marker_owner  # noqa: E402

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

    def test_collective_count_must_match(self):
        changes = [("DU/2025/637", "", "2025-05-15", ""), ("DU/2025/1734", "", "2025-12-09", "")]
        self.assertEqual(collective_until("(2 zmiany; ELI 2026-01-01)", changes), "2026-01-01")
        self.assertEqual(collective_until("(1 zmiana; ELI 2025-06-01)", changes), "2025-06-01")
        self.assertEqual(collective_until("(1 zmiana; ELI 2026-01-01)", changes), "")
        out, _ = run(AKT + " (1 zmiana; ELI 2025-06-01).")
        self.assertNotIn("2025/637", out)
        self.assertIn("2025/1734 od 2026-06-10", out)


if __name__ == "__main__":
    unittest.main()
