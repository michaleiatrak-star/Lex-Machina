#!/usr/bin/env python3
"""Testy kontrola_poprawki.py (KM-9) na syntetycznym pismie; wzorowane na bledach z F-250."""
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile

NARZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kontrola_poprawki.py")

PISMO = """IV. WEZWANIE Z 4 MAJA 2026 R.

Wezwanie żądało zaprzestania wykorzystywania danych „w jakiejkolwiek formie”. Powód z powodu niepełnosprawności wzroku prowadzi sprawy osobiście, posługując się narzędziami informatycznymi. Spełnienie żądania pozbawiłoby powoda narzędzia, którym kompensuje niepełnosprawność – a wezwanie łączyło je z art. 190a § 1 k.k. i zapowiedzią „wszelkich dostępnych kroków prawnych”. Wezwania „nakierowane na zastraszenie” adresata mogą naruszać dobra osobiste (wyrok Sądu Apelacyjnego w Warszawie z 17 listopada 2015 r., I ACa 310/15). Świadczy to o winie pozwanych 1 i 3 w sprawie VII P 94/25.

V. ODPOWIEDZIALNOŚĆ

Pozwani 2–4 odpowiadają solidarnie z pozwaną 1 za pisma z 3 grudnia 2024 r.

VI. WYSOKOŚĆ

Za kwotą przemawiają: a) brak przeprosin; g) objęcie wezwaniem także narzędzi, którymi powód – o czym pozwani wiedzieli – kompensuje niepełnosprawność wzroku (pkt IV).
"""

STARY = ("Wezwania „nakierowane na zastraszenie” adresata mogą naruszać dobra osobiste "
         "(wyrok Sądu Apelacyjnego w Warszawie z 17 listopada 2015 r., I ACa 310/15).")
PELNY = ("Za naruszające dobra osobiste mogą być uznane wezwania „nadmierne, nakierowane na "
         "zastraszenie dłużnika, noszące znamiona przemocy emocjonalnej” (wyrok Sądu Apelacyjnego "
         "w Warszawie z 17 listopada 2015 r., I ACa 310/15, dotyczący wezwań do zapłaty).")


def uruchom(*args):
    r = subprocess.run([sys.executable, NARZ, *args], capture_output=True, text=True)
    return r.returncode, r.stdout


def docx(sciezka, data, core=b"<core/>"):
    xml = ('<?xml version="1.0"?><w:document xmlns:w="w"><w:body>'
           f'<w:p><w:r><w:t>Katowice, dnia {data} 2026 r.</w:t></w:r></w:p>'
           '<w:p><w:r><w:t>Treść pisma.</w:t></w:r></w:p></w:body></w:document>')
    with zipfile.ZipFile(sciezka, "w") as z:
        z.writestr("word/document.xml", xml)
        z.writestr("docProps/core.xml", core)


class TestKontrolaPoprawki(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.pismo = os.path.join(cls.tmp, "pismo.txt")
        with open(cls.pismo, "w", encoding="utf-8") as f:
            f.write(PISMO)

    def test_powtorzenie_lokalne_wykryte(self):
        nowy = PELNY + " Takie było wezwanie, które łączyło żądanie z art. 190a § 1 k.k. i zapowiedzią „wszelkich dostępnych kroków prawnych”."
        kod, out = uruchom("poprawka", self.pismo, "--kotwica", STARY, "--nowy", nowy)
        self.assertEqual(kod, 1)
        self.assertIn("POWTÓRZENIE-LOKALNE", out)

    def test_pelny_cytat_przechodzi(self):
        kod, out = uruchom("poprawka", self.pismo, "--kotwica", STARY, "--nowy", PELNY)
        self.assertEqual(kod, 0, out)

    def test_podmioty_spoza_powiazanych(self):
        kod, out = uruchom("poprawka", self.pismo, "--kotwica", "o czym pozwani wiedzieli",
                           "--nowy", "o czym wiedzieli pozwani 3 i 4, pełnomocnicy pozwanej 1")
        self.assertEqual(kod, 1)
        self.assertIn("PODMIOTY: poprawka obejmuje ['4']", out)

    def test_pozwani_bez_numeru(self):
        kod, out = uruchom("poprawka", self.pismo, "--kotwica", "o czym pozwani wiedzieli",
                           "--nowy", "o czym pozwani wiedzieli")
        self.assertEqual(kod, 1)
        self.assertIn("bez numerów", out)

    def test_podmiot_minimalny_przechodzi(self):
        kod, out = uruchom("poprawka", self.pismo, "--kotwica", "o czym pozwani wiedzieli",
                           "--nowy", "o czym wiedział pozwany 3, pełnomocnik pozwanej 1 w sprawie VII P 94/25")
        self.assertEqual(kod, 0, out)
        self.assertNotIn("VII P 94/25'] także", out)

    def test_kontekst_pelny(self):
        kod, out = uruchom("poprawka", self.pismo, "--kotwica", STARY, "--nowy", PELNY)
        self.assertIn("[KOTWICA] Wezwanie żądało zaprzestania", out)
        self.assertIn("Świadczy to o winie pozwanych 1 i 3", out)

    def test_kotwica_niejednoznaczna(self):
        kod, _ = uruchom("poprawka", self.pismo, "--kotwica", "pozwan", "--nowy", "x")
        self.assertEqual(kod, 2)

    def test_slepota(self):
        a, b, c = (os.path.join(self.tmp, n) for n in ("a.docx", "b.docx", "c.docx"))
        docx(a, "18 grudnia")
        docx(b, "22 grudnia")
        docx(c, "18 grudnia")
        kod, out = uruchom("slepota", a, b)
        self.assertEqual(kod, 1)
        self.assertIn("DATA", out)
        self.assertEqual(uruchom("slepota", a, c)[0], 0)
        docx(c, "18 grudnia", core=b"<core>inny</core>")
        kod, out = uruchom("slepota", a, c)
        self.assertEqual(kod, 1)
        self.assertIn("METADANE", out)


if __name__ == "__main__":
    unittest.main()
