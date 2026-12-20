#!/usr/bin/env python3
"""Testy walidator_odczytu.py (F-249). Dane syntetyczne, offline; testy skanów wymagają tesseract + pol."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

W = str(Path(__file__).with_name('walidator_odczytu.py'))
TESS = shutil.which('tesseract') and 'pol' in subprocess.run(
    ['tesseract', '--list-langs'], capture_output=True, text=True).stdout

TEKST = ('Powód wezwał pozwanego do zapłaty kwoty dwudziestu tysięcy złotych w terminie siedmiu dni. '
         'Pozwany odpowiedział, że roszczenie jest nieuzasadnione i nie zostanie zaspokojone. ') * 30


def run(*args, cwd):
    return subprocess.run([sys.executable, W, *args], cwd=cwd, capture_output=True, text=True)


def wpis(plik, n, cyt, sposob='tekst'):
    return json.dumps({'plik': plik, 'jednostki': [n], 'sposob': sposob, 'cytat': cyt,
                       'notatka': 'notatka testowa do jednostki'}, ensure_ascii=False)


class Baza(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.akta = self.d / 'akta'
        self.akta.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def inwentarz(self):
        r = run('inwentarz', str(self.akta), '-o', 'inw.json', cwd=self.d)
        self.assertEqual(r.returncode, 0, r.stderr)
        return {x['plik']: x for x in json.loads((self.d / 'inw.json').read_text())['pliki']}

    def sprawdz(self, *linie):
        (self.d / 'rej.jsonl').write_text('\n'.join(linie) + '\n', encoding='utf-8')
        r = run('sprawdz', 'inw.json', 'rej.jsonl', '-o', 'd.json', cwd=self.d)
        return r, json.loads((self.d / 'd.json').read_text())


class TestTekst(Baza):
    def setUp(self):
        super().setUp()
        (self.akta / 'pismo.txt').write_text(TEKST, encoding='utf-8')
        (self.akta / 'kopia.txt').write_text(TEKST, encoding='utf-8')
        self.inw = self.inwentarz()
        self.n = self.inw['kopia.txt']['jednostki'] or self.inw['pismo.txt']['jednostki']

    def wszystkie(self, cyt='Pozwany odpowiedział, że roszczenie jest nieuzasadnione'):
        plik = next(k for k, v in self.inw.items() if v['typ'] == 'tekst')
        return [wpis(plik, n, cyt) for n in range(1, self.inw[plik]['jednostki'] + 1)]

    def test_inwentarz_jednostki_i_duplikat(self):
        typy = sorted(v['typ'] for v in self.inw.values())
        self.assertEqual(typy, ['duplikat', 'tekst'])
        tekst = next(v for v in self.inw.values() if v['typ'] == 'tekst')
        self.assertEqual(tekst['jednostki'], -(-len(TEKST) // 4000))

    def test_komplet(self):
        r, d = self.sprawdz(*self.wszystkie())
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn('STATUS: KOMPLETNY', r.stdout)
        self.assertEqual(d, {})

    def test_brak_jednostki_do_doczytania(self):
        r, d = self.sprawdz(*self.wszystkie()[:-1])
        self.assertEqual(r.returncode, 1)
        plik = next(iter(d))
        self.assertEqual(d[plik]['nieodczytane'], [self.inw[plik]['jednostki']])

    def test_zmyslony_cytat_do_poprawy(self):
        linie = self.wszystkie()
        plik = json.loads(linie[0])['plik']
        linie[0] = wpis(plik, 1, 'księżyc jest zrobiony z zielonego sera')
        r, d = self.sprawdz(*linie)
        self.assertEqual(r.returncode, 1)
        self.assertEqual(d[plik]['popraw_cytat'], [1])

    def test_pozniejszy_poprawny_wpis_zamyka(self):
        linie = self.wszystkie()
        plik = json.loads(linie[0])['plik']
        r, _ = self.sprawdz(wpis(plik, 1, 'księżyc jest zrobiony z zielonego sera'), *linie)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_krotki_cytat_odrzucony(self):
        linie = self.wszystkie()
        plik = json.loads(linie[0])['plik']
        linie[0] = wpis(plik, 1, 'Powód wezwał')
        r, d = self.sprawdz(*linie)
        self.assertIn('BŁĄD REJESTRU', r.stdout)
        self.assertEqual(d[plik]['nieodczytane'], [1])


@unittest.skipUnless(TESS, 'brak tesseract z językiem pol')
class TestSkan(Baza):
    def setUp(self):
        super().setUp()
        from PIL import Image, ImageDraw, ImageFont
        try:
            font = ImageFont.truetype('DejaVuSans.ttf', 34)
        except OSError:
            font = ImageFont.load_default()
        strony = []
        tresci = ['Sąd Okręgowy oddalił wniosek o zabezpieczenie roszczenia w całości.',
                  'Świadek zeznał, że umowę podpisano w obecności dwóch pracowników.',
                  'Pełnomocnik wniósł o zasądzenie kosztów zastępstwa procesowego.',
                  'Komornik umorzył postępowanie egzekucyjne wobec braku majątku dłużnika.']
        for t in tresci:
            im = Image.new('RGB', (1700, 900), 'white')
            dr = ImageDraw.Draw(im)
            dr.text((80, 120), 'Numer dowodu: SMS-001 Godzina widoczna na ekranie', fill='black', font=font)
            dr.text((80, 400), t, fill='black', font=font)
            strony.append(im)
        strony[0].save(self.akta / 'skan.pdf', save_all=True, append_images=strony[1:])
        self.tresci = tresci
        self.inw = self.inwentarz()
        r = run('ocr', 'inw.json', cwd=self.d)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_skan_wykryty(self):
        self.assertEqual(self.inw['skan.pdf']['skany'], [1, 2, 3, 4])

    def test_prawdziwe_cytaty_przechodza(self):
        r, _ = self.sprawdz(*[wpis('skan.pdf', i + 1, t, 'obraz') for i, t in enumerate(self.tresci)])
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_zmyslony_i_cudzy_cytat_odrzucony(self):
        linie = [wpis('skan.pdf', i + 1, t, 'obraz') for i, t in enumerate(self.tresci)]
        linie[0] = wpis('skan.pdf', 1, 'Kierownik budowy potwierdził odbiór robót dachowych bez zastrzeżeń', 'obraz')
        linie[1] = wpis('skan.pdf', 2, self.tresci[2], 'obraz')  # cytat z innej strony
        r, d = self.sprawdz(*linie)
        self.assertEqual(d['skan.pdf']['popraw_cytat'], [1, 2])

    def test_cytat_szablonowy_odrzucony(self):
        linie = [wpis('skan.pdf', i + 1, t, 'obraz') for i, t in enumerate(self.tresci)]
        linie[3] = wpis('skan.pdf', 4, 'Numer dowodu: SMS-001 Godzina widoczna na ekranie', 'obraz')
        r, d = self.sprawdz(*linie)
        self.assertIn('szablonowy', r.stdout)
        self.assertEqual(d['skan.pdf']['popraw_cytat'], [4])

    def test_bez_ocr_niesprawdzalne_blokuje(self):
        shutil.rmtree(self.d / 'ocr_cache')
        r, d = self.sprawdz(*[wpis('skan.pdf', i + 1, t, 'obraz') for i, t in enumerate(self.tresci)])
        self.assertEqual(r.returncode, 1)
        self.assertEqual(d['skan.pdf']['niesprawdzalne'], [1, 2, 3, 4])


if __name__ == '__main__':
    unittest.main()
