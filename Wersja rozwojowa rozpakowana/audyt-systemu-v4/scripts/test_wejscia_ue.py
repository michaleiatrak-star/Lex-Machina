#!/usr/bin/env python3
"""T63 — wejscia_ue.py: rozpoznanie powołań aktów UE, znaleziska, kalendarz (offline)."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import wejscia_ue as w  # noqa: E402


def skille(pliki: dict) -> w.Skille:
    with tempfile.TemporaryDirectory() as tmp:
        for p, t in pliki.items():
            (Path(tmp) / p).parent.mkdir(parents=True, exist_ok=True)
            (Path(tmp) / p).write_text(t, encoding="utf-8")
        return w.Skille(Path(tmp))


def akt(**kw) -> dict:
    return {"data": "2026-12-01", "wejscie": ["2027-01-18"], "zmienia": ["32016R0679"], "uchyla": [],
            "tytul": "Rozporządzenie Parlamentu Europejskiego i Rady (UE) 2026/9999 z dnia 1 grudnia 2026 r.", **kw}


class Powolania(unittest.TestCase):
    def test_zapisy_numerow(self):
        for tekst, celex in (("rozporządzenie (UE) 2016/679", "32016R0679"), ("rozp. (WE) nr 561/2006", "32006R0561"),
                             ("rozporządzenie (UE) nr 952/2013", "32013R0952"), ("dyrektywa 93/13/EWG", "31993L0013"),
                             ("dyrektywa (UE) 2019/1937", "32019L1937"), ("dyrektywa 2006/112/WE", "32006L0112")):
            self.assertIn(celex, w.powolane(tekst), tekst)

    def test_polski_publikator_to_nie_akt_ue(self):
        self.assertEqual(w.powolane("Dz.U. 2026 poz. 795; sygn. II CSK 12/2019"), set())


class Znaleziska(unittest.TestCase):
    M = {"dr-11/modules/m.md": "rozporządzenie (UE) 2016/679"}

    def z(self, a, pliki=None, poza=None):
        return [x.split()[0] for x in w.znaleziska({"akty": {"32026R9999": a}, "poza_zakresem": poza or {}}, skille(pliki or self.M))]

    def test_zmiana_bez_wzmianki(self):
        self.assertEqual(self.z(akt()), ["UE_ZMIANA_BRAK"])

    def test_wzmianka_zamyka(self):
        self.assertEqual(self.z(akt(), {"dr-11/modules/m.md": "rozporządzenie (UE) 2016/679 [OD 2027-01-18: 2026/9999]"}), [])

    def test_wzmianka_w_changelogu_nie_zamyka(self):
        self.assertEqual(self.z(akt(), {**self.M, "dr-11/CHANGELOG.md": "2026/9999"}), ["UE_ZMIANA_BRAK"])

    def test_techniczna_tylko_w_kalendarzu(self):
        t = "Rozporządzenie wykonawcze Komisji (UE) 2026/9999 zmieniające załącznik II"
        self.assertEqual(self.z(akt(tytul=t)), [])
        self.assertIn("32026R9999", w.kalendarz({"stan": "2027-01-02", "akty": {"32026R9999": akt(tytul=t)}}, "2027-01-02").split("## Załączniki")[1])

    def test_techniczna_z_kwota_jest_znaleziskiem(self):
        self.assertEqual(self.z(akt(tytul="Rozporządzenie delegowane Komisji (UE) 2026/9999 w odniesieniu do progów")), ["UE_ZMIANA_BRAK"])

    def test_uchylenie_zawsze(self):
        t = "Rozporządzenie wykonawcze Komisji (UE) 2026/9999"
        self.assertEqual(self.z(akt(tytul=t, zmienia=[], uchyla=["32016R0679"])), ["UE_UCHYLONY"])

    def test_poza_zakresem(self):
        self.assertEqual(self.z(akt(), poza={"32026R9999": "powód"}), [])


if __name__ == "__main__":
    unittest.main()
