#!/usr/bin/env python3
"""Lint formy pisma procesowego (F-250, MOD-KONTROLA-MERYTORYCZNA KM-6). Działa na .docx lub .txt.

  lint_pisma.py pismo.docx [--json]     # exit 1 = są uwagi BŁĄD

Reguły:
  NAWIAS-CYTAT  nawias kwadratowy w cytacie lub tuż przy nim (zmiana fleksji, [s], […]) → przeredaguj zdanie
  NUMERACJA     punkt listy wpisany ręcznie innym separatorem niż sąsiednie punkty (spacja zamiast tabulatora)
  PODWOJNA      podwójna kropka/przecinek, spacja przed znakiem interpunkcyjnym
  BRAK-SPACJI   brak spacji po kropce przed wielką literą (np. „94/25.W”)
  MYSLNIK       łącznik otoczony spacjami zamiast półpauzy; zakres liczb z łącznikiem („114-122”)
  CUDZYSLOW     niesparowane cudzysłowy „ ” w akapicie
"""
import json
import re
import sys
import zipfile
from html import unescape

ABBR_OK = re.compile(r'\b(?:art|ust|pkt|lit|poz|sygn|zob|por|tj|np|r|nr|s|k|ok|tzw|dot|godz|zm|t\.j)\.$', re.I)


def akapity_docx(p):
    xml = zipfile.ZipFile(p).read('word/document.xml').decode('utf-8')
    out = []
    for para in re.findall(r'<w:p[ >].*?</w:p>', xml, re.S):
        tekst = ''
        for m in re.finditer(r'<w:t(?:\s[^>]*)?>([^<]*)</w:t>|<w:tab/>', para):
            tekst += unescape(m.group(1)) if m.group(1) is not None else '\t'
        if tekst.strip():
            out.append(tekst)
    return out


def akapity_txt(p):
    return [a for a in open(p, encoding='utf-8').read().split('\n') if a.strip()]


def sprawdz(akapity):
    uwagi = []

    def u(reg, nr, frag, rada, poziom='BŁĄD'):
        uwagi.append({'regula': reg, 'akapit': nr, 'fragment': frag.strip()[:90], 'rada': rada, 'poziom': poziom})

    for nr, a in enumerate(akapity, 1):
        for m in re.finditer(r'„[^”]*\[[^\]]*\][^”]*”|\[[^\]]{0,4}\][\wąćęłńóśźż]+|[\wąćęłńóśźż]+\[[^\]]{1,4}\]', a):
            u('NAWIAS-CYTAT', nr, m.group(0), 'cytuj w brzmieniu źródła; przeredaguj zdanie zamiast zmieniać formę w nawiasie; pominięcie: (…)')
        for m in re.finditer(r'(?<![.…])\.\.(?!\.)|,,|\s+[,;:](?!\))', a):
            u('PODWOJNA', nr, a[max(0, m.start() - 25):m.end() + 10], 'usuń zdublowany znak / spację przed interpunkcją')
        for m in re.finditer(r'([\wąćęłńóśźż/)]{2,})\.([A-ZĄĆĘŁŃÓŚŹŻ][a-ząćęłńóśźż]*)', a):
            przed = a[max(0, m.start() - 12):m.start() + len(m.group(1)) + 1]
            pocz = max(a.rfind(' ', 0, m.start()), a.rfind('(', 0, m.start())) + 1
            kon = a.find(' ', m.end()); kon = len(a) if kon < 0 else kon
            sygnatura = a[pocz:kon].count('.') >= 2  # 4107-4.Ds.112.2026.Spc – sygnatura, nie zdanie
            if not sygnatura and not ABBR_OK.search(przed) and not re.search(r'\b[A-Z]\.$', przed):
                u('BRAK-SPACJI', nr, a[max(0, m.start() - 20):m.end() + 15], 'dodaj spację po kropce')
        for m in re.finditer(r'(?<=\S) - (?=\S)', a):
            u('MYSLNIK', nr, a[max(0, m.start() - 25):m.end() + 15], 'zamiast łącznika użyj półpauzy: –', 'UWAGA')
        for m in re.finditer(r'\b(\d{1,4})-(\d{1,4})\b', a):
            if not re.fullmatch(r'\d{2}-\d{3}', m.group(0)) and int(m.group(1)) < int(m.group(2)):
                u('MYSLNIK', nr, a[max(0, m.start() - 20):m.end() + 10], 'zakres liczb: półpauza (114–122)', 'UWAGA')
        if a.count('„') != a.count('”'):
            u('CUDZYSLOW', nr, a[:80], f'„ x{a.count("„")} vs ” x{a.count("”")}', 'UWAGA')
    # numeracja: grupy kolejnych akapitów zaczynających się od "N." – separator musi być ten sam
    num = [(i, re.match(r'^\s*(\d{1,2})\.(\t| +)', a)) for i, a in enumerate(akapity, 1)]
    for k in range(1, len(num)):
        (i0, m0), (i1, m1) = num[k - 1], num[k]
        if m0 and m1 and i1 == i0 + 1 and int(m1.group(1)) == int(m0.group(1)) + 1:
            if (m0.group(2) == '\t') != (m1.group(2) == '\t'):
                u('NUMERACJA', i1, akapity[i1 - 1][:60], 'punkt wpisany ręcznie: ten sam separator (tabulator) co w punktach sąsiednich')
    return uwagi


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    p = sys.argv[1]
    ak = akapity_docx(p) if p.lower().endswith('.docx') else akapity_txt(p)
    uw = sprawdz(ak)
    if '--json' in sys.argv:
        print(json.dumps(uw, ensure_ascii=False, indent=1))
    else:
        for x in uw:
            print(f"{x['poziom']:5} {x['regula']:12} akapit {x['akapit']:3}: {x['fragment']}  → {x['rada']}")
        b = sum(1 for x in uw if x['poziom'] == 'BŁĄD')
        print(f'WYNIK: {"FAIL" if b else "PASS"} — błędy {b}, uwagi {len(uw) - b}')
    sys.exit(1 if any(x['poziom'] == 'BŁĄD' for x in uw) else 0)


if __name__ == '__main__':
    main()
