"""Testy kalkulatory.py na przykładach przeliczonych ręcznie (offline)."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalkulatory as k  # noqa: E402


class Terminy(unittest.TestCase):
    def test_wigilia_od_2025_i_swieta_z_weekendem(self):
        # Doręczenie czw. 10.12.2026 + 14 dni = 24.12 (Wigilia, wolna od 2025), 25-26.12 święta,
        # 26.12 to też sobota, 27.12 niedziela: koniec pon. 28.12.2026 (art. 115 KC).
        wynik = k.termin("2026-12-10", 14, "dni", "KPC")
        self.assertEqual(wynik["koniec"], "2026-12-28")
        self.assertEqual(wynik["kroki"][2]["podstawa"], "art. 115 KC w zw. z art. 165 § 1 KPC")

    def test_wigilia_przed_2025_nie_byla_wolna(self):
        self.assertEqual(k.termin("2024-12-10", 14)["koniec"], "2024-12-24")

    def test_trzech_kroli_od_2011(self):
        self.assertEqual(k.termin("2009-12-23", 14)["koniec"], "2010-01-06")
        self.assertEqual(k.termin("2010-12-23", 14)["koniec"], "2011-01-07")

    def test_miesiac_kpa_ostatni_dzien_i_sobota(self):
        wynik = k.termin("2026-01-31", 1, "miesiace", "KPA")
        self.assertEqual((wynik["nominalny"], wynik["koniec"]), ("2026-02-28", "2026-03-02"))
        self.assertIn("art. 57 § 4 KPA", [krok["podstawa"] for krok in wynik["kroki"]])

    def test_dodatkowy_dzien_wolny_z_art_1a(self):
        self.assertEqual(k.termin("2026-06-01", 9, dni_wolne_dodatkowe=("2026-06-10",))["koniec"], "2026-06-11")

    def test_przed_1990_poza_zakresem(self):
        self.assertEqual(k.oblicz("termin", {"zdarzenie": "1989-01-02", "ile": 7})["status"], "OUT_OF_SCOPE")


class Odsetki(unittest.TestCase):
    def test_zmiana_stopy_w_okresie(self):
        # 9,75% do 3.12.2025 (3 dni), 9,5% od 4.12.2025 (28 dni): 8,01 + 72,88.
        wynik = k.odsetki_od_kwoty(10000, "2025-12-01", "2025-12-31")
        self.assertEqual([o["odsetki"] for o in wynik["rozbicie"]], ["8.01", "72.88"])
        self.assertEqual(wynik["odsetki"], "80.89")

    def test_stopy_z_obwieszczen(self):
        self.assertEqual(k.stopa("za_opoznienie", k.d("2022-09-08"))[0], 12.25)
        self.assertEqual(k.stopa("ustawowe", k.d("2020-04-09"))[0], 4.0)
        self.assertEqual(k.stopa("handlowe", k.d("2026-07-01"))[0], 13.75)
        self.assertEqual(k.stopa("handlowe", k.d("2026-07-01"), podmiot_leczniczy=True)[0], 11.75)
        self.assertEqual(k.stopa("maksymalne_za_opoznienie", k.d("2026-03-05"))[0], 18.5)

    def test_stopa_umowna_obnizona_do_maksymalnej(self):
        wynik = k.odsetki_od_kwoty(1000, "2026-04-01", "2026-04-30", stopa_umowna=25)
        self.assertEqual(wynik["rozbicie"][0]["stopa"], 18.5)

    def test_umowa_handlowa_sprzed_2020(self):
        # Art. 20 ust. 1 ustawy z 19.07.2019: dotychczasowe 8 pp także za dni po 1.01.2020.
        self.assertEqual(k.stopa("handlowe", k.d("2026-07-01"), data_umowy="2019-05-10")[0], 11.75)
        self.assertEqual(k.stopa("handlowe", k.d("2026-07-01"), data_umowy="2020-01-02")[0], 13.75)
        self.assertEqual(k.oblicz("odsetki", {"kwota": 100, "od": "2026-01-01", "do": "2026-01-31", "rodzaj": "handlowe", "data_umowy": "2015-05-10"})["status"], "OUT_OF_SCOPE")

    def test_stopa_umowna_w_transakcji_handlowej(self):
        # Limit z art. 481 § 2[1] KC (18,5%), a niższa od ustawowej nie działa (art. 7 ust. 1 ustawy).
        self.assertEqual(k.odsetki_od_kwoty(1000, "2026-07-01", "2026-07-31", "handlowe", 25)["rozbicie"][0]["stopa"], 18.5)
        self.assertEqual(k.odsetki_od_kwoty(1000, "2026-07-01", "2026-07-31", "handlowe", 5)["rozbicie"][0]["stopa"], 13.75)

    def test_odsetki_za_zwloke(self):
        # Art. 56 § 1 OP: 2 x 4,25% + 2 pp = 10,5%; przy stopie lombardowej 0,5% działa minimum 8%.
        self.assertEqual(k.stopa("za_zwloke", k.d("2026-07-01"))[0], 10.5)
        self.assertEqual(k.stopa("za_zwloke_zus", k.d("2021-01-01"))[0], 8.0)
        self.assertEqual(k.odsetki_od_kwoty(10000, "2026-07-01", "2026-07-31", "za_zwloke")["odsetki"], "89.00")

    def test_okres_jednej_stopy_bez_podzialu(self):
        wynik = k.odsetki_od_kwoty(1000, "2024-01-01", "2024-12-31", "handlowe")
        self.assertEqual([o["dni"] for o in wynik["rozbicie"]], [366])

    def test_przed_2016_poza_zakresem(self):
        self.assertEqual(k.oblicz("odsetki", {"kwota": 100, "od": "2015-06-01", "do": "2015-06-30"})["status"], "OUT_OF_SCOPE")


class Okresowe(unittest.TestCase):
    def test_wplata_najpierw_na_odsetki(self):
        # Rata 1000 zł płatna 10.01.2026; wpłata 500 zł 9.02.2026: 30 dni po 9,5% = 7,81 zł odsetek,
        # 492,19 zł na kapitał, zostaje 507,81 zł (art. 451 § 1 zd. 2 KC).
        wynik = k.okresowe([{"kwota": 1000, "termin": "2026-01-10"}], "2026-02-09", wplaty=[{"data": "2026-02-09", "kwota": 500}])
        self.assertEqual(wynik["raty"][0]["pozostaly_kapital"], "507.81")
        self.assertEqual(wynik["odsetki_zalegle"], "0.00")

    def test_wynagrodzenie_termin_i_odsetki(self):
        wynik = k.wynagrodzenie([{"miesiac": "2026-04", "kwota": 5000}, {"miesiac": "2026-11", "kwota": 5000}], "2026-12-31")
        # 10.05.2026 to niedziela, 9.05 sobota: wypłata w piątek 8.05 (art. 85 § 3 KP).
        self.assertEqual(wynik["raty"][0]["termin"], "2026-05-08")
        # Za listopad: 11-31.12.2026, 21 dni po 9,25%: 26,61 zł.
        self.assertEqual(wynik["raty"][1]["odsetki_zalegle"], "26.61")

    def test_alimenty_zalegle_i_przedawnienie(self):
        wynik = k.alimenty_zalegle(800, "2022-01", "2022-03", "2026-12-31", zmiany=[{"od_miesiaca": "2022-03", "kwota": 900}])
        self.assertEqual([r["kwota"] for r in wynik["raty"]], ["800.00", "800.00", "900.00"])
        self.assertTrue(all(r["mozliwie_przedawniona"] for r in wynik["raty"]))

    def test_alimenty_wplata_przed_terminem_i_ze_wskazaniem_raty(self):
        # 10.01.2026 to sobota: termin upływa w poniedziałek 12.01 (art. 115 KC). Wpłata 5.01 zmniejsza ratę, nie jest nadpłatą.
        wynik = k.alimenty_zalegle(1000, "2026-01", "2026-02", "2026-02-28", wplaty=[{"data": "2026-01-05", "kwota": 400}, {"data": "2026-02-10", "kwota": 1000, "za": "2026-02"}])
        self.assertEqual(wynik["raty"][0]["termin"], "2026-01-12")
        self.assertEqual([r["pozostaly_kapital"] for r in wynik["raty"]], ["600.00", "0.00"])
        self.assertEqual(wynik["nadplata"], "0.00")


class Inne(unittest.TestCase):
    def test_alimenty_podzial(self):
        wynik = k.alimenty_podzial(2000, {"A": 6000, "B": 4000}, {"B": 500})
        self.assertEqual(wynik["zobowiazani"]["A"]["swiadczenie_pieniezne"], "1200.00")
        self.assertEqual(wynik["zobowiazani"]["B"]["swiadczenie_pieniezne"], "300.00")

    def test_oplata(self):
        self.assertEqual(k.oplata(25000)["oplata"], "1250")
        self.assertEqual(k.oplata(20000.5)["oplata"], "1001")
        self.assertEqual(k.oplata(10000, "epu")["oplata"], "125")
        self.assertEqual(k.oplata(5_000_000, data_wniesienia="2026-01-15")["oplata"], "100000")
        self.assertEqual(k.oplata(5_000_000, data_wniesienia="2025-09-01")["oplata"], "200000")

    def test_przedawnienie_koniec_roku(self):
        self.assertEqual(k.przedawnienie("2023-05-10", 6)["koniec"], "2029-12-31")
        self.assertEqual(k.przedawnienie("2023-05-10", 1)["koniec"], "2024-05-10")

    def test_zachowek(self):
        self.assertEqual(k.zachowek(90000, True, 10000)["do_zaplaty"], "50000.00")


if __name__ == "__main__":
    unittest.main()
