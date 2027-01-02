#!/usr/bin/env python3
"""T62 — wejscia_w_zycie.py: daty etapów z przepisu końcowego, znaleziska, poza zakresem, rytm obwieszczeń (offline)."""
import datetime as dt
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import wejscia_w_zycie as w  # noqa: E402

OGL = dt.date(2026, 3, 10)


def skille(pliki: dict) -> w.Skille:
    with tempfile.TemporaryDirectory() as tmp:
        for p, t in pliki.items():
            (Path(tmp) / p).parent.mkdir(parents=True, exist_ok=True)
            (Path(tmp) / p).write_text(t, encoding="utf-8")
        return w.Skille(Path(tmp))


def akt(**kw) -> dict:
    return {"tytul": "Ustawa o próbie", "typ": "Ustawa", "ogloszono": "2026-12-01", "etapy": [["2027-01-01", "całość"]], **kw}


class Etapy(unittest.TestCase):
    def daty(self, tekst):
        return [d for d, _ in w.etapy(tekst, OGL)]

    def test_dzien_ogloszenia_nie_liczy_sie(self):
        self.assertEqual(self.daty("Art. 9. Ustawa wchodzi w życie po upływie 14 dni od dnia ogłoszenia."), ["2026-03-25"])

    def test_od_wejscia_w_zycie_tez_bez_pierwszego_dnia(self):
        t = ("Art. 9. Ustawa wchodzi w życie po upływie 14 dni od dnia ogłoszenia, z wyjątkiem art. 5, który wchodzi w życie "
             "po upływie 6 miesięcy od dnia wejścia w życie ustawy.")
        self.assertEqual(self.daty(t), ["2026-03-25", "2026-09-26"])

    def test_wyjatki_z_wlasnymi_datami(self):
        t = ("Art. 20. Ustawa wchodzi w życie z dniem 1 stycznia 2027 r., z wyjątkiem: 1) art. 3, który wchodzi w życie z dniem "
             "następującym po dniu ogłoszenia; 2) art. 7 i 8, które wchodzą w życie pierwszego dnia miesiąca następującego po "
             "upływie 5 miesięcy od dnia ogłoszenia.")
        self.assertEqual(w.etapy(t, OGL), [["2027-01-01", "całość"], ["2026-03-11", "art. 3"], ["2026-09-01", "art. 7 i 8"]])

    def test_termin_w_latach_i_miesiacach(self):
        self.assertEqual(self.daty("Art. 2. Ustawa wchodzi w życie po upływie 5 lat i 3 miesięcy od dnia ogłoszenia."), ["2031-06-11"])

    def test_data_zalezna_od_komunikatu(self):
        self.assertEqual(self.daty("Art. 2. Ustawa wchodzi w życie z dniem określonym w komunikacie ministra."), ["?"])

    def test_moc_wsteczna_to_nie_wejscie(self):
        t = "§ 2. Rozporządzenie wchodzi w życie z dniem następującym po dniu ogłoszenia, z mocą od dnia 1 stycznia 2026 r."
        self.assertEqual(self.daty(t), ["2026-03-11"])


class Kwoty(unittest.TestCase):
    def test_stopa_odsetek_bez_liczby(self):
        self.assertNotRegex(w.tresc({"tytul": "Obwieszczenie w sprawie wysokości odsetek ustawowych za opóźnienie", "tresc": "9,25%"}), r"\d")

    def test_kwota_slowami_aktu_albo_odeslanie(self):
        self.assertEqual(w.tresc({"tytul": "Obwieszczenie w sprawie wynagrodzenia", "tresc": "8000 zł"}), "8000 zł")
        self.assertIn("ELI", w.tresc({"tytul": "Obwieszczenie w sprawie wynagrodzenia", "tresc": ""}))


class Znaleziska(unittest.TestCase):
    def z(self, akty, pliki):
        return [x.split("\t")[0] for x in w.znaleziska(akty, skille(pliki), "2027-01-02")]

    def test_nowa_ustawa_bez_modulu(self):
        self.assertEqual(self.z({"DU/2026/9": akt()}, {"dr-01/modules/a.md": "nic"}), ["WEJSCIE_BRAK"])

    def test_wzmianka_poza_modulem_nie_wystarcza(self):
        self.assertEqual(self.z({"DU/2026/9": akt()}, {"dr-01/SKILL.md": "Dz.U. 2026 poz. 9 od 1.01.2027"}), ["WEJSCIE_BRAK"])

    def test_katalog_to_nie_tresc(self):
        self.assertEqual(self.z({"DU/2026/9": akt()}, {"dr-01/KATALOG-TJ.md": "Dz.U. 2026 poz. 9 od 1.01.2027"}), ["WEJSCIE_BRAK"])

    def test_brak_daty_etapu_i_poza_zakresem(self):
        a = akt(etapy=[["2027-01-01", "całość"], ["2028-05-01", "art. 7"]])
        p = {"dr-01/modules/a.md": "Dz.U. 2026 poz. 9, w życie 1 stycznia 2027"}
        self.assertEqual(self.z({"DU/2026/9": a}, p), ["WEJSCIE_ETAP"])
        self.assertEqual(self.z({"DU/2026/9": {**a, "etapy_poza": {"2028-05-01": "x"}}}, p), [])
        self.assertEqual(self.z({"DU/2026/9": a}, {"dr-01/modules/a.md": "Dz.U. 2026 poz. 9 (2027-01-01; art. 7 od 1.05.2028)"}), [])
        self.assertEqual(self.z({"DU/2026/9": akt(poza_zakresem="x")}, {"b.md": ""}), [])

    def test_rozporzadzenie_zmienia_powolane(self):
        r = akt(typ="Rozporządzenie", zmienia=["2020/5"])
        self.assertEqual(self.z({"DU/2026/9": r}, {"dr-01/modules/a.md": "Dz.U. 2020 poz. 5"}), ["WEJSCIE_ROZP"])
        self.assertEqual(self.z({"DU/2026/9": r}, {"dr-01/modules/a.md": "Dz.U. 2020 poz. 6"}), [])

    def test_rozporzadzenie_unijne_to_nie_dzu(self):
        self.assertEqual(skille({"a.md": "rozporządzenie (UE) 2026/9"}).pliki("2026/9"), set())


class Kwoty(unittest.TestCase):
    def test_rytm_i_termin(self):
        kw = ["2026-02-10", "2026-05-12", "2026-08-11", "2026-11-10"]
        self.assertEqual(w.rytm(kw)[0], "kwartał")
        self.assertGreater(w.rytm(kw)[1], "2027-02-10")
        self.assertEqual(w.rytm(["2024-10-01", "2025-10-02", "2026-10-01"])[0], "rok")

    def test_brak_i_stare_obwieszczenie(self):
        rej = {"kwoty": {"x": {"eli": "MP/2026/8", "ogloszono": "2026-10-01", "termin": "2027-10-30", "rytm": "rok", "tytul": "t", "wczesniejsze": ["MP/2025/7"]},
                         "y": {"eli": "MP/2025/3", "ogloszono": "2025-10-01", "termin": "2026-10-30", "rytm": "rok", "tytul": "u", "wczesniejsze": []}}}
        z = w.kwoty_znaleziska(rej, skille({"a.md": "M.P. 2025 poz. 7"}), "2027-01-02")
        self.assertEqual([x.split("\t")[0] for x in z], ["KWOTA_BRAK", "KWOTA_STARA"])


if __name__ == "__main__":
    unittest.main()
