#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Crawler urzędowych wzorów formularzy ZUS i KRUS (tylko stdlib + pdftotext).

Źródła:
  ZUS  - https://www.zus.pl/wzory-formularzy (drzewo kategorii /wzory-formularzy/<grupa>/<kategoria>,
         strony formularzy https://www.zus.pl/-/<slug>)
  KRUS - https://www.gov.pl/web/krus/formularze-i-wnioski (www.krus.gov.pl przekierowuje na gov.pl/web/krus;
         formularze są załącznikami /attachment/<uuid> na stronach tematycznych)

Użycie:
  python3 crawl_zus_krus.py [--out KATALOG] [--tylko ZUS|KRUS] [--cache KATALOG]   # pełny zbiór od zera
      --cache: zapis odpowiedzi HTTP na dysk, by wznowić przerwany zbiór (nie używać do zbioru „na świeżo”
      po upływie czasu - cache nie wygasa; tryb --sprawdz nigdy nie korzysta z cache).
  python3 crawl_zus_krus.py --sprawdz rejestr.json [--szybko] [--raport plik.json]
      Raport zmian: dla każdego wpisu ZMIENIONY / USUNIĘTY / BEZ_ZMIAN, dla nowych formularzy NOWY.
      Kod wyjścia zawsze 0 (raport, nie blokada).
      --szybko: nie pobiera ponownie pliku, jeśli URL (z parametrem ?t=) jest identyczny jak w rejestrze.

Schemat wpisu rejestru: patrz opis w README / funkcja make_entry().
"""
import argparse
import datetime
import hashlib
import html
import io
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
import xml.etree.ElementTree as ET

UA = 'Mozilla/5.0 (X11; Linux x86_64)'
MIN_ODSTEP = 0.55          # s między zapytaniami (< 2 zapytania/s)
PONOWIENIA = 4
ZUS_BASE = 'https://www.zus.pl'
ZUS_START = ZUS_BASE + '/wzory-formularzy'
KRUS_BASE = 'https://www.gov.pl'
KRUS_START = KRUS_BASE + '/web/krus/formularze-i-wnioski'

MIESIACE = {'stycznia': 1, 'lutego': 2, 'marca': 3, 'kwietnia': 4, 'maja': 5, 'czerwca': 6,
            'lipca': 7, 'sierpnia': 8, 'września': 9, 'wrzesnia': 9, 'października': 10,
            'pazdziernika': 10, 'listopada': 11, 'grudnia': 12}

_ostatnie = [0.0]
CACHE_DIR = [None]   # --cache: odpowiedzi HTTP 200 zapisywane na dysku (wznawianie przerwanego zbioru)


def log(*a):
    print(*a, file=sys.stderr, flush=True)


def pobierz(url, binarny=False, bez_cache=False):
    """Zwraca (status, bytes|str|None, final_url). 404/410 bez ponawiania."""
    ost_blad = None
    cpath = None
    if CACHE_DIR[0] and not bez_cache:
        cpath = os.path.join(CACHE_DIR[0], hashlib.sha1(url.encode('utf-8')).hexdigest())
        if os.path.exists(cpath):
            dane = open(cpath, 'rb').read()
            return 200, (dane if binarny else dane.decode('utf-8', errors='replace')), url
    for proba in range(PONOWIENIA):
        czekaj = MIN_ODSTEP - (time.time() - _ostatnie[0])
        if czekaj > 0:
            time.sleep(czekaj)
        _ostatnie[0] = time.time()
        req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'pl'})
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                dane = r.read()
                fin = r.geturl()
                if cpath and r.status == 200:
                    with open(cpath + '.tmp', 'wb') as fh:
                        fh.write(dane if binarny else dane.decode(r.headers.get_content_charset() or 'utf-8', errors='replace').encode('utf-8'))
                    os.replace(cpath + '.tmp', cpath)
                if binarny:
                    return r.status, dane, fin
                cs = r.headers.get_content_charset() or 'utf-8'
                return r.status, dane.decode(cs, errors='replace'), fin
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                return e.code, None, url
            ost_blad = 'HTTP %s' % e.code
        except Exception as e:  # sieć, timeout
            ost_blad = '%s: %s' % (type(e).__name__, e)
        time.sleep(2 * (proba + 1))
    log('  BŁĄD pobierania', url, ost_blad)
    return None, ost_blad, url


def tekst_html(s):
    s = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', s, flags=re.S | re.I)
    s = re.sub(r'<br\s*/?>|</p>|</li>|</h\d>|</div>', '\n', s, flags=re.I)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = html.unescape(s).replace('\u200b', '').replace('\xa0', ' ')
    linie = [re.sub(r'[ \t]+', ' ', l).strip() for l in s.split('\n')]
    return '\n'.join(l for l in linie if l)


_DATA = r'(\d{1,2})(?:\s+([a-ząćęłńóśźż]+)\s+|\.(\d{1,2})\.)(\d{4})'
# Kolejność = priorytet. Fraza kluczowa, potem do kilkudziesięciu znaków bez cyfr, potem data.
_WZORCE_DAT = [
    ('aktualizacja', r'(aktualizacj\w*|zaktualizowan\w*|data aktualizacji)([^\d]{0,45}?)' + _DATA),
    ('obowiazuje_od', r'(obowiązuje od)([^\d]{0,10}?)' + _DATA),
    ('publikacja', r'(data publikacji\w*|publikacj\w*|data dodania|dodany)([^\d]{0,30}?)' + _DATA),
]


def data_pl_fraza(t):
    """Szuka daty aktualizacji formularza w tekście opisu. Zwraca (data ISO, rodzaj, cytat) lub (None, None, None).
    Pomija daty „plików wzoru” (XSD/XML dla PUE), np. „Aktualizacja formularza (pliki wzoru): ...”."""
    t = re.sub(r'\s+', ' ', t.replace('\xa0', ' '))
    for rodzaj, w in _WZORCE_DAT:
        for m in re.finditer(w, t, flags=re.I):
            if 'wzor' in m.group(2).lower():
                continue
            d, mies_s, mies_n, r = m.group(3), m.group(4), m.group(5), m.group(6)
            mm = int(mies_n) if mies_n else MIESIACE.get((mies_s or '').lower())
            if not mm:
                continue
            try:
                return datetime.date(int(r), mm, int(d)).isoformat(), rodzaj, m.group(0).strip()
            except ValueError:
                continue
    return None, None, None


def data_pl(t):
    return data_pl_fraza(t)[0]


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def odcisk(aktualizacja, shas):
    return hashlib.sha256(json.dumps([aktualizacja, sorted(shas)], ensure_ascii=False).encode('utf-8')).hexdigest()


def bezpieczna_nazwa(s, maks=120):
    s = re.sub(r'[\\/:*?"<>|\s]+', '_', s).strip('_.')
    return s[:maks] or 'plik'


def id_do_pliku(i):
    return re.sub(r'[/:\s]+', '_', i)


def typ_pliku(nazwa, url):
    for kand in (nazwa or '', urllib.parse.unquote(urllib.parse.urlparse(url).path)):
        m = re.search(r'\.([A-Za-z0-9]{2,5})$', kand.strip())
        if m:
            return m.group(1).lower()
    return None


def typ_z_zawartosci(b):
    if b[:5] == b'%PDF-':
        return 'pdf'
    if b[:4] == b'PK\x03\x04':
        try:
            n = zipfile.ZipFile(io.BytesIO(b)).namelist()
            if 'word/document.xml' in n:
                return 'docx'
            if 'xl/workbook.xml' in n:
                return 'xlsx'
            if 'content.xml' in n:
                return 'odt'
        except Exception:
            pass
        return 'zip'
    if b[:8] == b'\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1':
        return 'ole'  # doc/xls
    return None


def wyciagnij_tekst(sciezka, typ):
    """PDF: pdftotext (bez -layout); docx/xlsx/odt/ods: XML ze stdlib. Zwraca tekst lub None."""
    t = None
    try:
        if typ == 'pdf':
            r = subprocess.run(['pdftotext', sciezka, '-'], capture_output=True, timeout=180)
            if r.returncode == 0:
                t = r.stdout.decode('utf-8', errors='replace')
        elif typ in ('docx', 'xlsx', 'odt', 'ods'):
            z = zipfile.ZipFile(sciezka)
            czesci = {'docx': ['word/document.xml'], 'xlsx': ['xl/sharedStrings.xml'],
                      'odt': ['content.xml'], 'ods': ['content.xml']}[typ]
            out = []
            for c in czesci:
                if c in z.namelist():
                    root = ET.fromstring(z.read(c))
                    for el in root.iter():
                        tag = el.tag.split('}')[-1]
                        if tag in ('p', 'si', 'h') :
                            out.append(''.join(el.itertext()))
            t = '\n'.join(out)
    except Exception as e:
        log('  tekst: błąd', sciezka, e)
        return None
    if t is None:
        return None
    t = t.replace('\f', '\n')
    linie = [l.rstrip() for l in t.split('\n')]
    wynik, pusta = [], False
    for l in linie:
        if not l.strip():
            if not pusta and wynik:
                wynik.append('')
            pusta = True
        else:
            wynik.append(l)
            pusta = False
    return '\n'.join(wynik).strip() + '\n'


# ----------------------------------------------------------------------------------------- ZUS

def zus_norm_kat(href):
    p = urllib.parse.urlparse(urllib.parse.urljoin(ZUS_BASE, html.unescape(href)))
    if p.netloc and p.netloc != 'www.zus.pl':
        return None
    path = urllib.parse.unquote(p.path)
    if not path.startswith('/wzory-formularzy') or '/-/' in path:
        return None
    return path.rstrip('/')


def zus_slug_z_linku(href):
    href = html.unescape(href)
    m = re.search(r'/-/asset_publisher/[^/]+/content/([^?#"/]+)', href) or \
        re.search(r'(?:^|zus\.pl)/-/([^?#"/]+)', href)
    if m:
        return urllib.parse.unquote(m.group(1))
    return None


def zus_kategoria_z_sciezki(path):
    k = path[len('/wzory-formularzy'):].strip('/')
    return k or None


def zus_parsuj_liste(h):
    """Wiersze list formularzy w portletach asset publisher: [(slug, symbol, naglowek, opis, url)]."""
    wyn = []
    for m in re.finditer(r'<li class="row zus-content-list__li small-no-tr[^"]*"[^>]*>(.*?)(?=<li class="row zus-content-list__li|</ul>)', h, flags=re.S):
        li = m.group(1)
        a = re.search(r'<a href="([^"]+)"[^>]*>\s*<span>(.*?)</span>', li, flags=re.S)
        if not a:
            continue
        slug = zus_slug_z_linku(a.group(1))
        if not slug:
            continue
        sym = re.search(r'col-4[^"]*"[^>]*>\s*<div class="journal-content-article\s*"[^>]*>(.*?)</div>', li, flags=re.S)
        symbol = tekst_html(sym.group(1)).strip() if sym else ''
        opis = ''
        o = re.search(r'</a>\s*</p>\s*<p>\s*<div class="journal-content-article\s*"[^>]*>(.*?)</div>\s*</p>', li, flags=re.S)
        if o:
            opis = tekst_html(o.group(1))
        u = urllib.parse.urljoin(ZUS_BASE, html.unescape(a.group(1))).split('?')[0].split('#')[0]
        wyn.append((slug, symbol or None, tekst_html(a.group(2)), opis, u))
    return wyn


def zus_odkryj(maks_stron=1500, rundy_uzupelniajace=4):
    """BFS po drzewie /wzory-formularzy (ze stronicowaniem list po 10 pozycji).
    Kolejność pozycji na listach ZUS nie jest stabilna między zapytaniami, więc pozycja może
    „przeskoczyć” między stronami. Dlatego dla każdej listy porównujemy liczbę zebranych pozycji
    z deklarowaną sumą („1 - 10 z 23.”) i w razie braków ponownie pobieramy strony (z pominięciem cache).
    Zwraca (formy: slug -> {kategorie, lista, urls}, kategorie, kat_puste, braki)."""
    kolejka = [('/wzory-formularzy', '')]
    widziane = {'/wzory-formularzy'}
    strony_wid = set()
    formy = {}
    kat_puste = []
    listy = {}   # path -> {'suma': int|None, 'slugi': set, 'zapytania': set}
    n = 0

    def przetworz(path, query, h):
        kat = zus_kategoria_z_sciezki(path)
        wiersze = zus_parsuj_liste(h)
        info = listy.setdefault(path, {'suma': None, 'slugi': set(), 'zapytania': {''}})
        info['zapytania'].add(query)
        m = re.search(r'Pozycji\s+na\s+stronie.*?\d+\s*-\s*\d+\s+z\s+(\d+)', tekst_html(h[h.find('lfr-pagination'):][:20000]) if 'lfr-pagination' in h else '', flags=re.S)
        if m:
            info['suma'] = int(m.group(1))
        dodatkowe = set()
        for href in re.findall(r'href="([^"]*/wzory-formularzy/[^"]*/-/asset_publisher/[^"]+/content/[^"?#]+)', h):
            p = urllib.parse.unquote(urllib.parse.urlparse(html.unescape(href)).path)
            kk = zus_kategoria_z_sciezki(p.split('/-/')[0])
            dodatkowe.add((zus_slug_z_linku(href), kk, urllib.parse.urljoin(ZUS_BASE, html.unescape(href))))
        for slug, symbol, nagl, opis, u in wiersze:
            info['slugi'].add(slug)
            f = formy.setdefault(slug, {'kategorie': [], 'lista': [], 'urls': []})
            if '/asset_publisher/' in u and u not in f['urls']:
                f['urls'].append(u)
            if kat and kat not in f['kategorie']:
                f['kategorie'].append(kat)
            if not any(l['kategoria'] == kat for l in f['lista']):
                f['lista'].append({'kategoria': kat, 'symbol': symbol, 'naglowek': nagl, 'opis': opis})
        for slug, kk, u in sorted(dodatkowe):
            if not slug:
                continue
            f = formy.setdefault(slug, {'kategorie': [], 'lista': [], 'urls': []})
            if u not in f['urls']:
                f['urls'].append(u)
            if kk and kk not in f['kategorie']:
                f['kategorie'].append(kk)
        return wiersze

    while kolejka and n < maks_stron:
        path, query = kolejka.pop(0)
        n += 1
        st, h, fin = pobierz(ZUS_BASE + urllib.parse.quote(path, safe='/-._~') + ('?' + query if query else ''))
        if st != 200 or not h:
            log('  kategoria niedostępna', path, query, st)
            continue
        for href in re.findall(r'href="([^"]+)"', h):
            k = zus_norm_kat(href)
            if not k:
                continue
            q = urllib.parse.urlparse(html.unescape(href)).query
            curm = re.search(r'(_INSTANCE_\w+?)_cur=(\d+)', q)
            if curm and k == path:
                # stronicowanie listy (asset publisher, 10 pozycji na stronę)
                klucz = (k, curm.group(1), curm.group(2))
                if klucz not in strony_wid and curm.group(2) != '1':
                    strony_wid.add(klucz)
                    kolejka.append((k, q))
                continue
            if k not in widziane:
                widziane.add(k)
                kolejka.append((k, ''))
        wiersze = przetworz(path, query, h)
        if not wiersze and not query:
            kat_puste.append(path)
        cur = re.search(r'_cur=(\d+)', query)
        log('ZUS kat %-90s s.%s wierszy=%d  (kolejka %d, formularzy %d)' % (path[:90], cur.group(1) if cur else '1', len(wiersze), len(kolejka), len(formy)))

    for runda in range(rundy_uzupelniajace):
        niepelne = [(p, i) for p, i in sorted(listy.items()) if i['suma'] and len(i['slugi']) < i['suma']]
        if not niepelne:
            break
        for path, info in niepelne:
            log('ZUS lista niepełna (%d/%d), runda %d: %s' % (len(info['slugi']), info['suma'], runda + 1, path))
            for q in sorted(info['zapytania']):
                st, h, fin = pobierz(ZUS_BASE + urllib.parse.quote(path, safe='/-._~') + ('?' + q if q else ''), bez_cache=True)
                if st == 200 and h:
                    przetworz(path, q, h)
    braki = {p: '%d/%d' % (len(i['slugi']), i['suma']) for p, i in listy.items() if i['suma'] and len(i['slugi']) < i['suma']}
    for f in formy.values():
        # "najpopularniejsze" to wybór, nie kategoria merytoryczna - na koniec
        f['kategorie'].sort(key=lambda k: (k.startswith('najpopularniejsze'), 0))
    return formy, sorted(widziane), kat_puste, braki


def zus_parsuj_formularz(h):
    """Z bloku treści formularza (asset-full-content) wyciąga: nagłówek, opis, datę, pliki, wzory crd."""
    i = h.find('asset-full-content')
    if i < 0:
        return None
    koniec = len(h)
    for zn in ('id="to-left"', 'class="page-actions"', '<footer'):
        j = h.find(zn, i)
        if j > 0:
            koniec = min(koniec, j)
    b = h[i:koniec]
    wyn = {}
    m = re.search(r'<h1[^>]*asset-title[^>]*>(.*?)</h1>', b, flags=re.S)
    wyn['naglowek'] = tekst_html(m.group(1)) if m else None
    m = re.search(r'<h2[^>]*>\s*Opis:?\s*</h2>(.*?)(?=<h2[^>]*>\s*Formularz|<div id="applicationFormDetails"|$)', b, flags=re.S)
    opis_html = m.group(1) if m else ''
    wyn['opis'] = tekst_html(opis_html)
    wyn['aktualizacja'], wyn['aktualizacja_rodzaj'], wyn['aktualizacja_cytat'] = data_pl_fraza(wyn['opis'])
    glowne, wypelnij, dodatkowe, crd = [], [], [], []
    for a in re.finditer(r'<a\s+href="([^"]*)"([^>]*)>(.*?)</a>', b, flags=re.S):
        href, attrs, txt = html.unescape(a.group(1)), a.group(2), a.group(3)
        if not href:
            continue
        absu = urllib.parse.urljoin(ZUS_BASE + '/', href)
        if 'crd.gov.pl' in absu:
            if absu not in crd:
                crd.append(absu)
            continue
        if '/documents/' not in absu:
            continue
        nazwa = None
        n = re.search(r'acc-hide[^>]*>\s*"?([^"<]+?)"?\s*</span>', txt)
        if n:
            nazwa = n.group(1).strip()
        widoczny = tekst_html(txt)
        if not nazwa:
            nazwa = urllib.parse.unquote(urllib.parse.urlparse(absu).path.split('/')[-2]).replace('+', ' ') \
                if absu.count('/') >= 6 else urllib.parse.unquote(absu.rsplit('/', 1)[-1])
        rec = {'url': absu, 'nazwa': nazwa}
        if 'Pobierz plik' in txt:
            rec['rola'] = 'glowny'
            glowne.append(rec)
        elif 'WYPEŁNIJ' in txt.upper() and 'WYDRUKUJ' in txt.upper():
            rec['rola'] = 'wypelnij_i_wydrukuj'
            wypelnij.append(rec)
        else:
            rec['rola'] = 'dodatkowy'
            rec['opis'] = widoczny
            dodatkowe.append(rec)
    if not glowne and wypelnij:
        glowne, wypelnij = wypelnij[:1], wypelnij[1:]
        glowne[0]['rola'] = 'glowny'
    if not glowne and dodatkowe:
        glowne, dodatkowe = dodatkowe[:1], dodatkowe[1:]
        glowne[0]['rola'] = 'glowny'
    wyn['glowne'] = glowne
    wyn['dodatkowe'] = wypelnij + dodatkowe
    wyn['wzor_crd'] = crd
    # podstawa prawna - tylko jeśli treść formularza podaje ją wprost
    pp = None
    tb = tekst_html(b)
    m = re.search(r'Podstaw[ay] prawn[ae]\s*:?\s*\n?(.{5,400}?)(?:\n|$)', tb)
    if m:
        pp = ('Podstawa prawna: ' + m.group(1).strip())
    wyn['podstawa_prawna'] = pp
    return wyn


# ----------------------------------------------------------------------------------------- KRUS

def krus_main(h):
    i = h.find('<main')
    j = h.find('</main>', i)
    s = h[i:j] if i >= 0 else h
    s = re.sub(r'<nav class="breadcrumbs.*?</nav>', '', s, flags=re.S)
    s = re.sub(r'<div class="main-container return-button">.*?</div>', '', s, flags=re.S)
    return s


def krus_data_strony(m):
    daty = re.findall(r'(\d{2})\.(\d{2})\.(\d{4}) \d{2}:\d{2}', m)
    if not daty:
        return None
    return max(datetime.date(int(r), int(mm), int(d)) for d, mm, r in daty).isoformat()


# dokumenty publikowane obok formularzy, które nie są wzorami formularzy (klauzula RODO na każdej stronie)
KRUS_POMIJANE = re.compile(r'^Klauzula informacyjna', re.I)
_KRAJE = r'(?:PL|AU|KR|MD|QC|UA|CAN|US|USA)'
_WERSJA = r'(?:\s*/\s*|[_\- ]?)((?:19|20)\d{2})(?:[_\-\s](\d{2})(?!\d))?(?:_n)?'
RE_MIEDZYNAR = re.compile(r'^(' + _KRAJE + r')[\s_\-]+(?:-[\s_]+)?(' + _KRAJE + r')[\s_\-]*(\d+[A-Za-z]?)(?:\s*\((\w+)\))?'
                          r'(?:' + _WERSJA + r')?(?=$|[\s_\-.])')
RE_KRAJOWY = re.compile(r'^([A-ZĄĆĘŁŃÓŚŹŻ]{1,4})([_\-]|\s(?=\d))(\d+[A-Za-z]{0,2}?)'
                        r'(?:' + _WERSJA + r')?(?=$|[\s_\-.(])')
RE_WERSJA_KONCOWA = re.compile(r'\s+(?:(\d{2})\s+)?((?:19|20)\d{2})\s*$')


def krus_rozbierz(tytul):
    """Tytuł załącznika KRUS -> (symbol|None, wersja_wzoru|None, tytuł oczyszczony).
    Przykłady: 'KRUS UD-89a2021_02 Zgłoszenie...' -> ('UD-89a', '2021-02', 'Zgłoszenie...');
    'PL-CAN 1 (DI) - Wniosek...' -> ('PL-CAN-1-DI', None, 'Wniosek...'); 'KRUS SR 8 ...' -> ('SR-8', ...)."""
    t = tytul.strip()
    krus = re.match(r'^KRUS[\s_\-]+', t)
    if krus:
        t = t[krus.end():]
    sym = wer = None
    m = RE_MIEDZYNAR.match(t)
    if m:
        sym = '%s-%s-%s' % (m.group(1), m.group(2), m.group(3)) + ('-' + m.group(4) if m.group(4) else '')
        if m.group(5):
            wer = m.group(5) + ('-' + m.group(6) if m.group(6) else '')
        t = t[m.end():]
    else:
        m = RE_KRAJOWY.match(t)
        if m and (m.group(2) != ' ' or krus):
            sym = '%s-%s' % (m.group(1), m.group(3))
            if m.group(4):
                wer = m.group(4) + ('-' + m.group(5) if m.group(5) else '')
            t = t[m.end():]
    if '_' in t and ' ' not in t.strip('_ '):
        t = t.replace('_', ' ')
    elif t.count('_') >= 2:
        t = t.replace('_', ' ')
    t = re.sub(r'\s*\(?(?:wydrukuj i wypełnij|wypełnij i wydrukuj)\)?\s*', ' ', t, flags=re.I)
    t = re.sub(r'\s+wraz z informacją\.*', ' ', t, flags=re.I)
    t = re.sub(r'\s+', ' ', t).strip(' .-–_')
    m = RE_WERSJA_KONCOWA.search(t)
    if m:
        if not wer:
            wer = m.group(2) + ('-' + m.group(1) if m.group(1) else '')
        t = t[:m.start()].strip(' .-–_')
    return sym, wer, t or tytul.strip()


def slugify(t):
    tr = str.maketrans('ąćęłńóśźżĄĆĘŁŃÓŚŹŻ', 'acelnoszzACELNOSZZ')
    t = t.translate(tr).lower()
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')
    return t[:80]


def krus_parsuj_strone(h):
    m = krus_main(h)
    tyt = re.search(r'<h2>(.*?)</h2>', m, flags=re.S)
    linki = []
    for blok in re.findall(r'<div class="art-prev[^"]*"[^>]*>(.*?)</ul>', m, flags=re.S) + \
            re.findall(r'<ul class="relative-articles__children">(.*?)</ul>', m, flags=re.S):
        for href in re.findall(r'href="(/web/krus/[^"#?]+)"', blok):
            linki.append(href.strip())
    zal = []
    for a in re.finditer(r'<a class="file-download" href="([^"]+)"[^>]*aria-label="([^"]*)"[^>]*>(.*?)</a>', m, flags=re.S):
        href, aria, wn = a.groups()
        tytul = tekst_html(wn.split('<br')[0])
        ext = re.search(r'<span class="extension">(.*?)</span>', wn, flags=re.S)
        nazwa = tekst_html(ext.group(1)) if ext else None
        fm = re.search(r'Format:\s*(\w+)', html.unescape(aria))
        zal.append({'url': urllib.parse.urljoin(KRUS_BASE, html.unescape(href)), 'tytul': tytul,
                    'nazwa': nazwa, 'format': fm.group(1).lower() if fm else None})
    return {'tytul': tekst_html(tyt.group(1)) if tyt else None, 'linki': linki, 'zalaczniki': zal,
            'data_strony': krus_data_strony(m), 'tekst': tekst_html(m)}


def krus_odkryj(maks_stron=200):
    kolejka = ['/web/krus/formularze-i-wnioski']
    widziane = set(kolejka)
    strony = {}
    while kolejka and len(strony) < maks_stron:
        p = kolejka.pop(0)
        st, h, fin = pobierz(KRUS_BASE + p)
        if st != 200 or not h:
            log('  KRUS strona niedostępna', p, st)
            continue
        s = krus_parsuj_strone(h)
        strony[p] = s
        log('KRUS %-100s zał=%d' % (p[:100], len(s['zalaczniki'])))
        for l in s['linki']:
            if l not in widziane:
                widziane.add(l)
                kolejka.append(l)
    return strony


def krus_grupuj(strony):
    """Grupuje załączniki w formularze: po symbolu (np. SR-20), inaczej po tytule. Zwraca dict klucz -> dane."""
    formy = {}
    for p, s in strony.items():
        kat = p.split('/web/krus/', 1)[1]
        for z in s['zalaczniki']:
            if KRUS_POMIJANE.search(z['tytul']):
                continue
            sym, wer, tyt = krus_rozbierz(z['tytul'])
            z['wersja_wzoru'] = wer
            klucz = sym or slugify(tyt)
            if not sym and klucz in formy and kat not in formy[klucz]['kategorie'] and \
                    z['url'] not in [x['url'] for x in formy[klucz]['zalaczniki']]:
                klucz = klucz + '--' + slugify(kat)[:40]  # ten sam tytuł, inny dokument na innej stronie
            f = formy.setdefault(klucz, {'symbol': sym, 'kategorie': [], 'strony': [], 'zalaczniki': [],
                                         'tytuly': [], 'tytul': tyt, 'data_strony': s['data_strony']})
            if kat not in f['kategorie']:
                f['kategorie'].append(kat)
                f['strony'].append(KRUS_BASE + p)
            if z['url'] not in [x['url'] for x in f['zalaczniki']]:
                f['zalaczniki'].append(z)
            if z['tytul'] not in f['tytuly']:
                f['tytuly'].append(z['tytul'])
    for f in formy.values():
        # plik główny: PDF (wersja do druku), potem inne formaty
        kol = {'pdf': 0, 'docx': 1, 'doc': 2, 'odt': 3, 'xlsx': 4, 'xls': 5, 'ods': 6}
        f['zalaczniki'].sort(key=lambda z: (kol.get(z['format'] or typ_pliku(z['nazwa'], z['url']) or '', 9),
                                            'informacja' in z['tytul'].lower()))
    return formy


# ----------------------------------------------------------------------------------------- wspólne

class Pobieracz:
    def __init__(self, out, zrodlo):
        self.out = out
        self.zrodlo = zrodlo
        self.cache = {}
        self.bledy = []

    def plik(self, url, id_, nazwa, zapisz=True):
        if url in self.cache:
            return self.cache[url]
        st, b, fin = pobierz(url, binarny=True)
        if st != 200 or not isinstance(b, (bytes, bytearray)):
            self.bledy.append({'url': url, 'id': id_, 'przyczyna': 'HTTP %s' % st if st else str(b)})
            self.cache[url] = None
            return None
        typ = typ_pliku(nazwa, url)
        tz = typ_z_zawartosci(b)
        if tz in ('pdf', 'docx', 'xlsx', 'odt') and typ != tz:
            typ = tz
        if typ is None:
            typ = tz or 'bin'
        if tz is None and b[:200].lstrip().lower().startswith((b'<!doctype html', b'<html')):
            self.bledy.append({'url': url, 'id': id_, 'przyczyna': 'zwrócono HTML zamiast pliku'})
            self.cache[url] = None
            return None
        rec = {'url': url, 'nazwa': nazwa, 'sha256': sha256_bytes(b), 'rozmiar': len(b), 'typ': typ}
        if zapisz:
            nz = bezpieczna_nazwa(id_do_pliku(id_)) + '__' + bezpieczna_nazwa(re.sub(r'\.[A-Za-z0-9]{2,5}$', '', nazwa or 'plik'), 80) + '.' + typ
            sc = os.path.join(self.out, 'pliki', self.zrodlo, nz)
            with open(sc, 'wb') as fh:
                fh.write(b)
            rec['sciezka'] = os.path.relpath(sc, self.out)
        self.cache[url] = rec
        return rec


def zapisz_tekst(out, id_, rec):
    if not rec or 'sciezka' not in rec:
        return None
    t = wyciagnij_tekst(os.path.join(out, rec['sciezka']), rec['typ'])
    if not t or not t.strip():
        return None
    rel = os.path.join('teksty', id_do_pliku(id_) + '.txt')
    with open(os.path.join(out, rel), 'w', encoding='utf-8') as fh:
        fh.write(t)
    return rel


def nadaj_id(prefix, elementy):
    """elementy: lista (klucz_unikalny, symbol). Kolizje symboli -> PREFIX:symbol:klucz."""
    licz = {}
    for k, s in elementy:
        licz[s] = licz.get(s, 0) + 1
    return {k: ('%s:%s' % (prefix, s) if licz[s] == 1 else '%s:%s:%s' % (prefix, s, k)) for k, s in elementy}


def zbuduj_zus(out, dzis):
    formy, kategorie, kat_puste, braki = zus_odkryj()
    log('ZUS: kategorii %d, formularzy (slugów) %d' % (len(kategorie), len(formy)))
    pob = Pobieracz(out, 'ZUS')
    surowe = {}
    for n, (slug, f) in enumerate(sorted(formy.items()), 1):
        kandydaci = [ZUS_BASE + '/-/' + urllib.parse.quote(slug, safe='-._~%')] + f.get('urls', [])
        wynik = None
        for url in kandydaci:
            st, h, fin = pobierz(url)
            if st == 200 and h and 'asset-full-content' in h:
                wynik = (url, zus_parsuj_formularz(h))
                break
        if not wynik:
            log('  [%d] strona formularza niedostępna %s' % (n, kandydaci))
            wynik = (kandydaci[-1], None)
        surowe[slug] = wynik
        log('  [%d/%d] %s -> %s' % (n, len(formy), slug, wynik[0]))
    elementy = []
    for slug, f in sorted(formy.items()):
        sym = next((l['symbol'] for l in f['lista'] if l['symbol']), None) or slug
        elementy.append((slug, sym))
    ids = nadaj_id('ZUS', elementy)
    rejestr = []
    for slug, sym in elementy:
        f = formy[slug]
        url, p = surowe[slug]
        lista0 = f['lista'][0] if f['lista'] else {}
        akt, akt_rodz, akt_cyt = ((p or {}).get('aktualizacja'), (p or {}).get('aktualizacja_rodzaj'), (p or {}).get('aktualizacja_cytat'))
        if not akt:  # rezerwowo: opis z listy kategorii
            akt, akt_rodz, akt_cyt = next((data_pl_fraza(l['opis']) for l in f['lista'] if data_pl(l['opis'])), (None, None, None))
        opis = (p or {}).get('opis') or lista0.get('opis') or ''
        tytul = (opis.split('\n')[0].strip().rstrip('.') if opis else None) or (p or {}).get('naglowek') or lista0.get('naglowek')
        if tytul and re.match(r'^(Aktualizacja|data aktualizacji)', tytul, flags=re.I):
            tytul = (p or {}).get('naglowek') or lista0.get('naglowek')
        id_ = ids[slug]
        pliki = []
        for g in (p or {}).get('glowne', []):
            r = pob.plik(g['url'], id_, g['nazwa'])
            if r:
                pliki.append({k: r[k] for k in ('url', 'nazwa', 'sha256', 'rozmiar', 'typ', 'sciezka')})
        tekst = None
        for r in pliki:
            if r['typ'] in ('pdf', 'docx', 'xlsx', 'odt'):
                tekst = zapisz_tekst(out, id_, r)
                if tekst:
                    break
        kat = f['kategorie'] or [None]
        rejestr.append({
            'id': id_, 'zrodlo': 'ZUS', 'wydawca': 'Zakład Ubezpieczeń Społecznych', 'symbol': sym,
            'tytul': tytul, 'naglowek': (p or {}).get('naglowek') or lista0.get('naglowek'),
            'kategoria': kat[0], 'kategorie': f['kategorie'], 'slug': slug, 'strona_url': url,
            'pliki': pliki,
            'pliki_dodatkowe': [{k: d[k] for k in ('url', 'nazwa', 'rola')} for d in (p or {}).get('dodatkowe', [])],
            'wzor_crd': (p or {}).get('wzor_crd', []),
            'aktualizacja_zrodla': akt, 'aktualizacja_rodzaj': akt_rodz, 'aktualizacja_cytat': akt_cyt,
            'podstawa_prawna': (p or {}).get('podstawa_prawna'),
            'pobrano': dzis, 'odcisk': odcisk(akt, [x['sha256'] for x in pliki]), 'tekst': tekst,
            'uwagi': None if p else 'strona formularza niedostępna',
        })
    meta = {'kategorie': kategorie, 'kategorie_bez_listy': kat_puste, 'listy_niepelne': braki, 'bledy_pobierania': pob.bledy}
    return rejestr, meta


def zbuduj_krus(out, dzis):
    strony = krus_odkryj()
    formy = krus_grupuj(strony)
    log('KRUS: stron %d, formularzy %d' % (len(strony), len(formy)))
    pob = Pobieracz(out, 'KRUS')
    elementy = [(k, f['symbol'] or k) for k, f in sorted(formy.items())]
    ids = nadaj_id('KRUS', elementy)
    rejestr = []
    for k, sym in elementy:
        f = formy[k]
        id_ = ids[k]
        glowny = f['zalaczniki'][0]
        pliki = []
        r = pob.plik(glowny['url'], id_, glowny['nazwa'])
        if r:
            pliki.append({x: r[x] for x in ('url', 'nazwa', 'sha256', 'rozmiar', 'typ', 'sciezka')})
            pliki[0]['tytul_zalacznika'] = glowny['tytul']
        tekst = zapisz_tekst(out, id_, r) if r else None
        rejestr.append({
            'id': id_, 'zrodlo': 'KRUS', 'wydawca': 'Kasa Rolniczego Ubezpieczenia Społecznego', 'symbol': sym,
            'tytul': f['tytul'], 'tytul_zrodlowy': f['tytuly'][0],
            'wersja_wzoru': glowny.get('wersja_wzoru'), 'kategoria': f['kategorie'][0], 'kategorie': f['kategorie'],
            'strona_url': f['strony'][0], 'strony_url': f['strony'], 'klucz': k,
            'pliki': pliki,
            'pliki_dodatkowe': [{'url': z['url'], 'nazwa': z['nazwa'], 'tytul': z['tytul'], 'typ': z['format']}
                                for z in f['zalaczniki'][1:]],
            'aktualizacja_zrodla': None, 'aktualizacja_rodzaj': None, 'aktualizacja_cytat': None,
            'aktualizacja_strony': f['data_strony'],
            'podstawa_prawna': None, 'pobrano': dzis,
            'odcisk': odcisk(None, [x['sha256'] for x in pliki]), 'tekst': tekst,
        })
    meta = {'strony': sorted(KRUS_BASE + p for p in strony), 'bledy_pobierania': pob.bledy}
    return rejestr, meta


# ----------------------------------------------------------------------------------------- sprawdzanie

def sha_url(url):
    st, b, fin = pobierz(url, binarny=True)
    if st != 200 or not isinstance(b, (bytes, bytearray)):
        return None, 'HTTP %s' % st
    return sha256_bytes(b), None


def porownaj_pliki(stare, nowe_urls, szybko):
    """stare: lista plików z rejestru; nowe_urls: lista URL głównych plików ze strony."""
    powody = []
    stare_url = {p['url']: p['sha256'] for p in stare}
    nowe_sha = []
    for u in nowe_urls:
        if szybko and u in stare_url:
            nowe_sha.append(stare_url[u])
            continue
        s, err = sha_url(u)
        if s is None:
            powody.append('plik niedostępny (%s): %s' % (err, u))
        else:
            nowe_sha.append(s)
    if sorted(nowe_sha) != sorted(p['sha256'] for p in stare) and not powody:
        powody.append('zmiana zawartości pliku (sha256)')
    elif len(nowe_urls) != len(stare):
        powody.append('zmiana liczby plików (%d -> %d)' % (len(stare), len(nowe_urls)))
    return powody


def sprawdz(sciezka, szybko=False, raport=None):
    rejestr = json.load(open(sciezka, encoding='utf-8'))
    wyniki = []
    zrodla = sorted(set(e['zrodlo'] for e in rejestr))
    if 'ZUS' in zrodla:
        wpisy = [e for e in rejestr if e['zrodlo'] == 'ZUS']
        formy, _, _, braki = zus_odkryj()
        znane = set(e.get('slug') for e in wpisy)
        for nr, e in enumerate(wpisy, 1):
            log('  sprawdzam [%d/%d] %s' % (nr, len(wpisy), e['id']))
            st, h, fin = pobierz(e['strona_url'])
            if st in (404, 410):
                wyniki.append(('USUNIĘTY', e['id'], 'strona formularza zwraca %s' % st))
                continue
            if st != 200 or not h:
                wyniki.append(('BŁĄD', e['id'], 'nie udało się pobrać strony: %s' % (h,)))
                continue
            p = zus_parsuj_formularz(h)
            if p is None:
                wyniki.append(('USUNIĘTY', e['id'], 'strona nie zawiera treści formularza'))
                continue
            powody = []
            akt = p['aktualizacja']
            if not akt and formy.get(e.get('slug')):
                akt = next((data_pl(l['opis']) for l in formy[e['slug']]['lista'] if data_pl(l['opis'])), None)
            if akt != e.get('aktualizacja_zrodla'):
                powody.append('data aktualizacji: %s -> %s' % (e.get('aktualizacja_zrodla'), akt))
            powody += porownaj_pliki(e['pliki'], [g['url'] for g in p['glowne']], szybko)
            uw = '' if e.get('slug') in formy else ' (uwaga: formularza nie ma już na listach kategorii)'
            if powody:
                wyniki.append(('ZMIENIONY', e['id'], '; '.join(powody) + uw))
            else:
                wyniki.append(('BEZ_ZMIAN', e['id'], uw.strip()))
        for slug in sorted(set(formy) - znane):
            f = formy[slug]
            sym = next((l['symbol'] for l in f['lista'] if l['symbol']), None) or slug
            wyniki.append(('NOWY', 'ZUS:%s' % sym, '%s/-/%s (kategorie: %s)' % (ZUS_BASE, slug, ', '.join(f['kategorie']))))
    if 'KRUS' in zrodla:
        wpisy = [e for e in rejestr if e['zrodlo'] == 'KRUS']
        strony = krus_odkryj()
        formy = krus_grupuj(strony)
        for e in wpisy:
            k = e.get('klucz')
            f = formy.get(k)
            if not f:
                wyniki.append(('USUNIĘTY', e['id'], 'brak załącznika o tym symbolu/tytule na stronach KRUS'))
                continue
            powody = porownaj_pliki(e['pliki'], [f['zalaczniki'][0]['url']], szybko)
            wyniki.append(('ZMIENIONY' if powody else 'BEZ_ZMIAN', e['id'], '; '.join(powody)))
        znane = set(e.get('klucz') for e in wpisy)
        for k in sorted(set(formy) - znane):
            wyniki.append(('NOWY', 'KRUS:%s' % (formy[k]['symbol'] or k), '%s (%s)' % (formy[k]['tytuly'][0], formy[k]['strony'][0])))
    licz = {}
    for st, i, op in wyniki:
        licz[st] = licz.get(st, 0) + 1
        print('%-10s %-45s %s' % (st, i, op))
    print('PODSUMOWANIE: ' + ', '.join('%s=%d' % kv for kv in sorted(licz.items())))
    if raport:
        json.dump({'rejestr': sciezka, 'sprawdzono': datetime.datetime.now().isoformat(timespec='seconds'),
                   'wyniki': [{'status': s, 'id': i, 'opis': o} for s, i, o in wyniki], 'podsumowanie': licz},
                  open(raport, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out', default=os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument('--tylko', choices=['ZUS', 'KRUS'])
    ap.add_argument('--sprawdz', metavar='REJESTR.json')
    ap.add_argument('--szybko', action='store_true')
    ap.add_argument('--raport', metavar='PLIK.json')
    ap.add_argument('--cache', metavar='KATALOG', help='tylko przy budowie zbioru: cache odpowiedzi HTTP (wznawianie)')
    a = ap.parse_args()
    if a.cache and not a.sprawdz:
        os.makedirs(a.cache, exist_ok=True)
        CACHE_DIR[0] = a.cache
    if a.sprawdz:
        try:
            sprawdz(a.sprawdz, a.szybko, a.raport)
        except Exception as e:  # raport, nie blokada
            print('BŁĄD sprawdzania: %s: %s' % (type(e).__name__, e))
        sys.exit(0)
    dzis = datetime.date.today().isoformat()
    for zr in ('ZUS', 'KRUS'):
        if a.tylko and a.tylko != zr:
            continue
        os.makedirs(os.path.join(a.out, 'pliki', zr), exist_ok=True)
        os.makedirs(os.path.join(a.out, 'teksty'), exist_ok=True)
        rej, meta = (zbuduj_zus if zr == 'ZUS' else zbuduj_krus)(a.out, dzis)
        rej.sort(key=lambda e: e['id'])
        with open(os.path.join(a.out, zr + '.json'), 'w', encoding='utf-8') as fh:
            json.dump(rej, fh, ensure_ascii=False, indent=1)
        meta.update({'zrodlo': zr, 'pobrano': dzis, 'liczba_formularzy': len(rej),
                     'start': ZUS_START if zr == 'ZUS' else KRUS_START})
        with open(os.path.join(a.out, zr + '.meta.json'), 'w', encoding='utf-8') as fh:
            json.dump(meta, fh, ensure_ascii=False, indent=1)
        log('%s: zapisano %d wpisów, błędów pobierania %d' % (zr, len(rej), len(meta['bledy_pobierania'])))


if __name__ == '__main__':
    main()
