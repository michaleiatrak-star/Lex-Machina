#!/usr/bin/env python3
"""Testy lint_pisma.py (F-250). Dane syntetyczne."""
import unittest

from lint_pisma import sprawdz


def reguly(*akapity):
    return [u['regula'] for u in sprawdz(list(akapity))]


class TestLint(unittest.TestCase):
    def test_nawias_w_cytacie(self):
        self.assertIn('NAWIAS-CYTAT', reguly('Pozwana przyznała „sporządzeni[a] pism” (k. 232).'))
        self.assertIn('NAWIAS-CYTAT', reguly('Sąd uznał, że „[s]kierowanie wezwania było bezprawne”.'))
        self.assertIn('NAWIAS-CYTAT', reguly('„nie wolno […] grozić”'))
        self.assertNotIn('NAWIAS-CYTAT', reguly('Pozwana działała, „zlecając sporządzenie pism” (k. 232).'))

    def test_podwojna_kropka_i_spacja(self):
        self.assertIn('PODWOJNA', reguly('co do jego przebiegu.. Pozwani'))
        self.assertNotIn('PODWOJNA', reguly('i tak dalej… Dalej'))
        self.assertIn('BRAK-SPACJI', reguly('w sprawie VII P 94/25.W orzecznictwie'))
        self.assertIn('BRAK-SPACJI', reguly('(wniosek nr 4).Teza nie dotyczy'))

    def test_bez_falszywych_alarmow(self):
        self.assertEqual(reguly('sygn. 4107-4.Ds.112.2026.Spc, art. 5 k.p.c. Sąd orzekł.'), [])
        self.assertEqual(reguly('Wyrok z 8 stycznia 2008 r. Teza jest jasna; kod 40-847 Katowice.'), [])

    def test_myslnik(self):
        self.assertIn('MYSLNIK', reguly('(art. 114-122 k.p.)'))
        self.assertIn('MYSLNIK', reguly('zapis nagrania 00:15:39) - także'))

    def test_numeracja_reczna(self):
        self.assertIn('NUMERACJA', reguly('9.\tdokumenty wskazane w pkt XI.9;', '10. protokoły zeznań świadka.'))
        self.assertNotIn('NUMERACJA', reguly('9.\tdokumenty;', '10.\tprotokoły.'))

    def test_cudzyslow(self):
        self.assertIn('CUDZYSLOW', reguly('Napisał „coś i nie zamknął.'))


if __name__ == '__main__':
    unittest.main()
