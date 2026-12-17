#!/usr/bin/env python3
"""Testy rejestr_twierdzen.py (F-243). Dane syntetyczne, offline."""
import json
import tempfile
import unittest
from pathlib import Path

import rejestr_twierdzen as rt

ZRODLO = ("Pozwany wskazuje, że działał w imieniu klienta celem zrealizowania jego uprawnień. "
          "Z uwagi na powyższe wszelkie Pana żądania dotyczące zapłaty jakichkolwiek kwot należy uznać "
          "za nieuprawnione. Kara umowna zostaje nałożona na Pana w kwocie 20 000 zł.")


class Baza(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        (self.d / "zrodla").mkdir()
        (self.d / "zrodla" / "pismo_strony.txt").write_text(ZRODLO, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def plik(self, nazwa, tekst):
        p = self.d / nazwa
        p.write_text(tekst, encoding="utf-8")
        return str(p)


class Cytaty(Baza):
    def test_dokladny_cytat_zgodny(self):
        p = self.plik("p.txt", "Pozwany działał „w imieniu klienta celem zrealizowania jego uprawnień” (k. 12).")
        self.assertEqual(rt.main(["cytaty", p, "--zrodla", str(self.d / "zrodla")]), 0)

    def test_urwany_lub_zmieniony_cytat_blokuje(self):
        # F-243 K1: cytat przypisany stronie, którego w jej piśmie nie ma
        p = self.plik("p.txt", "Pozwany działał „na wyraźne polecenie klienta i w jego interesie” (k. 12).")
        self.assertEqual(rt.main(["cytaty", p, "--zrodla", str(self.d / "zrodla")]), 1)

    def test_szum_ocr_daje_zblizony_nie_brak(self):
        (self.d / "zrodla" / "pismo_strony.txt").write_text(
            ZRODLO.replace("nieuprawnione", "niguprawnione").replace("nałożona", "nalożona"), encoding="utf-8")
        p = self.plik("p.txt", "Pismo stwierdza, że „wszelkie Pana żądania dotyczące zapłaty jakichkolwiek "
                               "kwot należy uznać za nieuprawnione”.")
        w = rt.cytaty(rt.czytaj(Path(p)), rt.zrodla([self.d / "zrodla"]))
        self.assertEqual(w[0]["status"], "ZBLIZONY")
        self.assertEqual(rt.main(["cytaty", p, "--zrodla", str(self.d / "zrodla")]), 0)
        self.assertEqual(rt.main(["cytaty", p, "--zrodla", str(self.d / "zrodla"), "--scisle"]), 1)

    def test_pominiecie_i_edycja_w_nawiasie(self):
        p = self.plik("p.txt", "Pismo: „Z uwagi na powyższe […] wszelkie Pana żądania dotyczące zapłaty "
                               "jakichkolwiek kwot” oraz kara „zostaje nałożon[a] na Pana”.")
        self.assertEqual(rt.main(["cytaty", p, "--zrodla", str(self.d / "zrodla")]), 0)

    def test_cytat_z_orzeczenia_poza_aktami_oznaczony_prawniczy(self):
        p = self.plik("p.txt", "Sąd uznał, że „skierowanie nawet jednego wezwania jest bezprawne” "
                               "(wyrok SA w Warszawie z 14 listopada 2019 r., VI ACa 60/18).")
        w = rt.cytaty(rt.czytaj(Path(p)), rt.zrodla([self.d / "zrodla"]))
        self.assertEqual(w[0]["status"], "PRAWNICZY")
        self.assertEqual(rt.main(["cytaty", p, "--zrodla", str(self.d / "zrodla"), "--scisle"]), 1)

    def test_potwierdzone_na_skanie_odblokowuje(self):
        p = self.plik("p.txt", "Pozwany działał „na wyraźne polecenie klienta i w jego interesie”.")
        pot = self.plik("pot.txt", "na wyraźne polecenie klienta | skan s. 3, wiersze nieczytelne w OCR\n")
        self.assertEqual(rt.main(["cytaty", p, "--zrodla", str(self.d / "zrodla"), "--potwierdzone", pot]), 0)

    def test_potwierdzone_bez_uzasadnienia_odrzucone(self):
        p = self.plik("p.txt", "Pozwany działał „na wyraźne polecenie klienta i w jego interesie”.")
        pot = self.plik("pot.txt", "na wyraźne polecenie klienta\n")
        with self.assertRaises(SystemExit):
            rt.main(["cytaty", p, "--zrodla", str(self.d / "zrodla"), "--potwierdzone", pot])


class Regresja(Baza):
    STARY = ("Powód powołuje wyrok z 10 kwietnia 2019 r., I ACa 682/18. Spotkanie odbyło się w tym samym budynku, "
             "w którym siedzibę ma pozwana, co pozwani przyznali w piśmie z 3 grudnia 2026 r. (k. 230).\n"
             "[TABELA] Lp. | Fakt przyznany | Miejsce przyznania\n1 | zlecenie pism | k. 232")
    NOWY = "Powód odsyła do pisma z 3 grudnia 2026 r. (k. 230)."

    def test_utrata_kotwic_blokuje(self):
        # F-243 K9: skrót usunął orzeczenie, tabelę i argument
        u, z = rt.regresja(self.STARY, self.NOWY, [])
        rodzaje = {(x["rodzaj"], x["pozycja"]) for x in u}
        self.assertIn(("sygnatura", "I ACa 682/18"), rodzaje)
        self.assertIn(("tabela", "Lp. | Fakt przyznany | Miejsce przyznania"), rodzaje)
        self.assertIn(("karta", "k. 232"), rodzaje)
        self.assertTrue(any("tym samym budynku" in x["zdanie"] for x in z))
        s, n = self.plik("s.txt", self.STARY), self.plik("n.txt", self.NOWY)
        self.assertEqual(rt.main(["regresja", s, n]), 1)

    def test_akceptacja_z_powodem_odblokowuje(self):
        s, n = self.plik("s.txt", self.STARY), self.plik("n.txt", self.NOWY)
        a = self.plik("a.txt", "I ACa 682/18 | przeniesione do pisma z 19 listopada\n"
                               "10 kwietnia 2019 | data tego wyroku\n"
                               "Lp. | tabela zbędna, fakty w akapicie\nk. 232 | jw.\n")
        self.assertEqual(rt.main(["regresja", s, n, "--akceptuj", a]), 0)
        self.assertEqual(rt.main(["regresja", s, n, "--akceptuj", a, "--scisle"]), 1)

    def test_przeformulowanie_bez_utraty_przechodzi(self):
        s = self.plik("s.txt", "Wyrok I ACa 682/18 z 10 kwietnia 2019 r. dotyczy pomocnika (k. 12).")
        n = self.plik("n.txt", "Pomocnika dotyczy wyrok z 10 kwietnia 2019 r., I ACa 682/18 (k. 12).")
        self.assertEqual(rt.main(["regresja", s, n]), 0)


class Rejestr(Baza):
    REJ = {
        "sprawy_rownolegle": [{"sygnatura": "VII P 1/25", "stanowisko": "strona kwestionuje ustanie stosunku pracy",
                               "ryzykowne": [r"ustani\w*\W*\s*stosunku pracy.{0,80}31 października 2024"],
                               "kwalifikatory": ["według pozwanych", "powód to kwestionuje"]}],
        "fakty": [{"id": "F1", "wzorzec": r"zawiadomienie\w* powoda .{0,60}art\. 238",
                   "pochodzenie": "OSWIADCZENIE_STRONY", "kwalifikatory": ["według powoda"]}],
        "role": [{"osoba": r"Jan\w* Nowak\w*", "rola": "pozwany (strona)",
                  "zakazane_role": [r"pełnomocnik\w*"]}],
    }

    def sprawdz(self, tekst):
        r = self.plik("r.json", json.dumps(self.REJ, ensure_ascii=False))
        return rt.main(["rejestr", self.plik("p.txt", tekst), "--rejestr", r])

    def test_przyznanie_szkodliwe_w_innej_sprawie(self):
        self.assertEqual(self.sprawdz("Zakazy obowiązują po „ustaniu” stosunku pracy, które nastąpiło "
                                      "31 października 2024 r."), 1)
        self.assertEqual(self.sprawdz("Zakazy obowiązują po „ustaniu” stosunku pracy, które według pozwanych "
                                      "nastąpiło 31 października 2024 r."), 0)

    def test_fakt_ze_slow_strony_wymaga_zastrzezenia(self):
        self.assertEqual(self.sprawdz("Zawiadomienie powoda obejmowało czyn z art. 238 k.k."), 1)
        self.assertEqual(self.sprawdz("Według powoda zawiadomienie powoda obejmowało czyn z art. 238 k.k."), 0)

    def test_pomylenie_roli(self):
        self.assertEqual(self.sprawdz("Wiadomość skierowano do Jana Nowaka jako pełnomocnika pozwanej."), 1)
        self.assertEqual(self.sprawdz("Wzmianka dotyczy Jana Nowaka, który jest stroną."), 0)


class Inwentarz(unittest.TestCase):
    def test_kotwice(self):
        t = ("Art. 205³ § 5 k.p.c., art. 24 § 1 k.c., k. 219–221, 3 grudnia 2024 r., 60 000 zł, VI ACa 153/15, "
             "SDo 60/26, C.II. 1627/37, „to jest cytat z pisma”.")
        i = rt.inwentarz(t)
        self.assertIn("art. 24 § 1 k.c.", i["przepis"])
        self.assertIn("k. 219–221", i["karta"])
        self.assertIn("60 000 zł", i["kwota"])
        self.assertTrue({"VI ACa 153/15", "SDo 60/26", "C.II. 1627/37"} <= set(i["sygnatura"]))
        self.assertIn("to jest cytat z pisma", i["cytat"])

    def test_docx(self):
        import docx
        with tempfile.TemporaryDirectory() as d:
            doc = docx.Document()
            doc.add_paragraph("Wyrok VI ACa 60/18 i „cytat z dokumentu strony”.")
            t = doc.add_table(rows=2, cols=2)
            t.cell(0, 0).text, t.cell(0, 1).text = "Data", "Zdarzenie"
            p = Path(d) / "x.docx"
            doc.save(str(p))
            i = rt.inwentarz(rt.czytaj(p))
            self.assertIn("VI ACa 60/18", i["sygnatura"])
            self.assertIn("Data | Zdarzenie", i["tabela"])


if __name__ == "__main__":
    unittest.main()
