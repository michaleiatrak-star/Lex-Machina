#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Testy zgodnosc_pliku.py: FILE CHECK pliku końcowego wobec projektu (G99, T33).

Uruchomienie:  python3 -m unittest test_zgodnosc_pliku -v   (z katalogu shared/tools)
"""
import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest

_TU = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("zgodnosc_pliku", os.path.join(_TU, "zgodnosc_pliku.py"))
z = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(z)

PROJEKT = ("Wnoszę o zasądzenie 12 000,00 zł.\n"
           "Należność 10 000 zł + odsetki 2 000 zł; 10 000 + 2 000 = 12 000.\n"
           "Umowa z 12 marca 2026 r. (zał. nr 1), wezwanie z 01.04.2026 (zał. nr 2).\n\n"
           "Załączniki:\n1. umowa z 12.03.2026\n2. wezwanie do zapłaty\n")


def kody(projekt, plik):
    return sorted(n["kod"] for n in z.porownaj(projekt, plik))


class Zgodnosc(unittest.TestCase):
    def test_zmiana_redakcyjna_i_zapis_kwoty_nie_jest_bledem(self):
        plik = PROJEKT.replace("Wnoszę o zasądzenie", "Powód wnosi o zasądzenie").replace("12 000,00 zł", "12000 zł")
        self.assertEqual(kody(PROJEKT, plik), [])

    def test_inna_kwota(self):
        self.assertEqual(kody(PROJEKT, PROJEKT.replace("odsetki 2 000 zł", "odsetki 2 500 zł")), ["P1", "P2"])

    def test_rachunek_niezgodny(self):
        self.assertIn("P4", kody(PROJEKT, PROJEKT.replace("= 12 000.", "= 12 400.")))

    def test_rachunek_z_odejmowaniem(self):
        self.assertEqual(z.rachunki("15 000 zł − 3 000 zł = 12 000 zł"), [])
        self.assertEqual(len(z.rachunki("15 000 - 3 000 = 11 000")), 1)

    def test_rachunek_z_iloczynem(self):
        for zapis in ("Strata wynosi 8 × 1 300,00 zł − 500,00 zł = 9 900,00 zł",
                      "122 181,12 zł + 12 × 1 760,00 zł = 143 301,12 zł", "2 x 100 zł – 3 x 50 zł = 50 zł",
                      "8 godz. × 30 zł + 10 zł = 250 zł", "100 zł : 2 + 50 zł = 100 zł",
                      "1,5 × 33,33 zł + 10 zł = 60,00 zł"):
            self.assertEqual(z.rachunki(zapis), [], zapis)
        self.assertEqual(len(z.rachunki("8 × 1 300,00 zł − 500,00 zł = 9 800,00 zł")), 1)
        self.assertEqual(len(z.rachunki("Rachunek: 10 000 zł – 2 000 zł = 9 000 zł")), 1)

    def test_data_zmieniona(self):
        self.assertEqual(kody(PROJEKT, PROJEKT.replace("01.04.2026", "02.04.2026")), ["P3", "P3"])

    def test_brak_zalacznika_i_odwolanie_poza_spis(self):
        plik = PROJEKT.replace("2. wezwanie do zapłaty\n", "")
        self.assertEqual(kody(PROJEKT, plik), ["P5", "P7", "P8"])

    def test_numeracja_nieciagla(self):
        self.assertEqual(kody(PROJEKT, PROJEKT.replace("2. wezwanie", "3. wezwanie")), ["P6", "P7"])

    def test_spis_pod_naglowkiem_markdown(self):
        for naglowek in ("## ZAŁĄCZNIKI", "### **Załączniki:**"):
            self.assertEqual(kody(PROJEKT.replace("Załączniki:", naglowek), PROJEKT), [])

    def test_czesc_robocza_pominieta(self):
        plik = PROJEKT + "\nCZĘŚĆ ROBOCZA\nkwota kontrolna 999 zł z 01.01.2020\n"
        self.assertEqual(kody(PROJEKT, plik), [])

    def test_docx_i_kod_wyjscia(self):
        import docx
        with tempfile.TemporaryDirectory() as tmp:
            projekt = os.path.join(tmp, "projekt.md")
            with open(projekt, "w", encoding="utf-8") as f:
                f.write(PROJEKT)
            d = docx.Document()
            for linia in PROJEKT.replace("odsetki 2 000 zł", "odsetki 2 500 zł").split("\n"):
                d.add_paragraph(linia)
            plik = os.path.join(tmp, "pismo.docx")
            d.save(plik)
            wynik = subprocess.run([sys.executable, os.path.join(_TU, "zgodnosc_pliku.py"), "--projekt", projekt,
                                    "--plik", plik], capture_output=True, text=True)
        self.assertEqual(wynik.returncode, 4, wynik.stdout + wynik.stderr)
        self.assertIn("FILE CHECK FAIL", wynik.stdout)
        self.assertIn("2 500,00", wynik.stdout)

    def test_docx_lista_numerowana_automatycznie(self):
        # Word i docx-js zapisują numer listy w w:numPr, nie w tekście: spis nadal ma 2 pozycje.
        import docx
        with tempfile.TemporaryDirectory() as tmp:
            projekt = os.path.join(tmp, "projekt.md")
            with open(projekt, "w", encoding="utf-8") as f:
                f.write(PROJEKT)
            d = docx.Document()
            tresc, spis = PROJEKT.split("Załączniki:")
            for linia in tresc.split("\n"):
                d.add_paragraph(linia)
            d.add_paragraph("Załączniki:")
            for pozycja in ("umowa z 12.03.2026", "wezwanie do zapłaty"):
                d.add_paragraph(pozycja, style="List Number")
            plik = os.path.join(tmp, "pismo.docx")
            d.save(plik)
            wynik = subprocess.run([sys.executable, os.path.join(_TU, "zgodnosc_pliku.py"), "--projekt", projekt,
                                    "--plik", plik], capture_output=True, text=True)
        self.assertEqual(wynik.returncode, 0, wynik.stdout + wynik.stderr)

    def test_kolumna_zalacznik_w_tabeli_dowodow_nie_jest_spisem(self):
        # Kolumna „Załącznik” w wykazie dowodów zasłaniała spis pod pismem: „w projekcie 2, w pliku 0”.
        import docx
        wiersze = [("Lp.", "Dowód", "Załącznik"), ("1", "umowa", "nr 1"), ("2", "wezwanie", "nr 2")]
        with tempfile.TemporaryDirectory() as tmp:
            projekt = os.path.join(tmp, "projekt.md")
            tresc, spis = PROJEKT.split("Załączniki:")
            with open(projekt, "w", encoding="utf-8") as f:
                f.write(tresc + "| " + " |\n| ".join(" | ".join(w) for w in wiersze) + " |\n\n**Załączniki:**" + spis)
            d = docx.Document()
            for linia in tresc.split("\n"):
                d.add_paragraph(linia)
            tabela = d.add_table(rows=0, cols=3)
            for w in wiersze:
                for komorka, tekst in zip(tabela.add_row().cells, w):
                    komorka.text = tekst
            for linia in ("Załączniki:" + spis).split("\n"):
                d.add_paragraph(linia)
            plik = os.path.join(tmp, "pismo.docx")
            d.save(plik)
            wynik = subprocess.run([sys.executable, os.path.join(_TU, "zgodnosc_pliku.py"), "--projekt", projekt,
                                    "--plik", plik], capture_output=True, text=True)
        self.assertEqual(wynik.returncode, 0, wynik.stdout + wynik.stderr)

    def test_naglowek_bez_listy_nie_zaslania_spisu(self):
        pozycje, reszta = z.spis_zalacznikow("Załącznik\nnr 1\n\n**Załączniki:****\n1. umowa\n2. faktura\n")
        self.assertEqual(pozycje, [(1, "umowa"), (2, "faktura")])
        self.assertIn("nr 1", reszta)
        self.assertEqual(z.spis_zalacznikow("Załącznik\nnr 1\n")[0], [])

    def test_self_test(self):
        self.assertEqual(z.self_test(), 0)


if __name__ == "__main__":
    unittest.main()
