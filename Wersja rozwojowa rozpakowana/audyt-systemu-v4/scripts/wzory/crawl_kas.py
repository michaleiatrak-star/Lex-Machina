#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Crawler urzędowych wzorów formularzy podatkowych z podatki.gov.pl (MF / KAS).

Użycie:
  python3 -I crawl_kas.py [--out KATALOG]                 # pełne pobranie -> KATALOG/KAS.json
  python3 -I crawl_kas.py --sprawdz KAS.json [--out KAT]   # wykrycie zmian względem rejestru
  python3 -I crawl_kas.py --offline-html KATALOG_HTML ...  # (opcjonalnie) strony z kopii lokalnej

Tryb --sprawdz pobiera strony i pliki na nowo (do katalogu tymczasowego w KAT/_sprawdz_KAS),
porównuje z rejestrem po polu "klucz" i wypisuje: ZMIENIONY / USUNIETY / NOWY / BEZ_ZMIAN.
Kod wyjścia zawsze 0 (raport, nie blokada); raport JSON zapisywany do KAT/_sprawdz_KAS/raport.json.

Zależności: biblioteka standardowa + pdftotext (poppler) w PATH.
"""
import argparse, datetime, hashlib, html, io, json, os, re, subprocess, sys, time
import urllib.request, urllib.error, urllib.parse, zipfile, collections

UA = 'Mozilla/5.0 (X11; Linux x86_64)'
BASE = 'https://podatki.gov.pl'
WYDAWCA = 'Ministerstwo Finansów / Krajowa Administracja Skarbowa'
ODSTEP = 0.5  # max ~2 zapytania/s

# Strony źródłowe: wszystkie strony "formularze" z mapy strony (sitemap.xml) + strony z wnioskami/wzorami.
SITEMAP = BASE + '/sitemap.xml'
DODATKOWE = [
    '/akcyza/wnioski-akcyzowe',
    '/interpretacje-podatkowe/wnioski-do-pobrania',
    '/zaswiadczenia-podatkowe-jak-zlozyc-wniosek',
    '/eurzad-skarbowy-zalatw-sprawy-podatkowe-online/konto-osoby-fizycznej-w-eurzedzie-skarbowym',
    '/eurzad-skarbowy-zalatw-sprawy-podatkowe-online/konto-organizacji-w-eurzedzie-skarbowym',
    '/wiazace-informacje-podatkowe-i-celne/wiazaca-informacja-stawkowa-wis/pliki-do-pobrania',
    '/wiazace-informacje-podatkowe-i-celne/wiazaca-informacja-akcyzowa-wia/pliki-do-pobrania',
    '/pozostale/tax-free-vat-refund-vap-oss-i-ioss/punkt-kompleksowej-obslugi-oss-i-ioss',
    '/pozostale/program-wspoldzialania-pw/zgloszenie-do-programu',
]
KANALY_ELEKTRONICZNE = {
    'e-formularze.mf.gov.pl': 'https://e-formularze.mf.gov.pl/ (formularze interaktywne MF, podpis kwalifikowany / dane autoryzujące)',
    'urzadskarbowy.gov.pl': 'https://urzadskarbowy.gov.pl/ (e-Urząd Skarbowy)',
    'puesc.gov.pl': 'https://puesc.gov.pl/ (PUESC, e-formularze skarbowo-celne)',
    'podatki-arch.mf.gov.pl': 'https://podatki-arch.mf.gov.pl/ (archiwum: formularze z poprzednich lat, formularze do druku)',
}

FILE_EXT = ('pdf', 'doc', 'docx', 'xls', 'xlsx', 'odt', 'rtf')

# Kategoria (podatek) wg ścieżki strony źródłowej — kolejność ma znaczenie.
KATEGORIE = [
    ('/podatki-osobiste/pit/', 'PIT'), ('/podatki-firmowe/pit/', 'PIT'), ('/wzor-oswiadczenia-', 'PIT'),
    ('/podatki-firmowe/cit/', 'CIT'), ('/podatki-firmowe/vat/', 'VAT'), ('/podatki-osobiste/pcc/', 'PCC'),
    ('/podatki-osobiste/sd/', 'SD'), ('/podatki-lokalne/', 'PODATKI_LOKALNE'), ('/akcyza/', 'AKCYZA'),
    ('/wiazaca-informacja-akcyzowa-wia/', 'AKCYZA'), ('/wiazaca-informacja-stawkowa-wis/', 'VAT'),
    ('/punkt-kompleksowej-obslugi-oss-i-ioss', 'VAT'),
    ('/pelnomocnictwa/', 'ORDYNACJA'), ('/interpretacje-podatkowe/', 'ORDYNACJA'), ('/pozostale-formularze', 'ORDYNACJA'),
    ('/zaswiadczenia-podatkowe', 'ORDYNACJA'), ('/eurzad-skarbowy', 'ORDYNACJA'), ('/program-wspoldzialania-pw/', 'ORDYNACJA'),
    ('/formularze-rejestracja', 'NIP'),
    ('/globe-opodatkowanie-wyrownawcze/', 'GLOBE'), ('/podatek-od-gier/', 'GRY'),
    ('/podatek-od-niektorych-instytucji-finansowych/', 'PODATEK_OD_INSTYTUCJI_FINANSOWYCH'),
    ('/podatek-od-sprzedazy-detalicznej/', 'PODATEK_OD_SPRZEDAZY_DETALICZNEJ'),
    ('/podatek-od-wydobycia-niektorych-kopalin/', 'PODATEK_OD_KOPALIN'), ('/podatek-tonazowy/', 'PODATEK_TONAZOWY'),
    ('/oplata-cukrowa/', 'OPLATA_CUKROWA'), ('/oplata-od-sprzedazy-alkoholu', 'OPLATA_MALPKOWA'),
    ('/formularze-inne-podatki', 'INNE'),
]

# Słowa, po których na stronach "nie-formularzowych" uznajemy odnośnik za wzór.
WZOR_KW = re.compile(r'wniosek|wniosku|formularz|wz[oó]r|zg[lł]oszeni|deklaracj|o[sś]wiadczeni|pe[lł]nomocnictw|zawiadomieni|potwierdzeni|za[sś]wiadczeni|certyfikat rezydencji|(?-i:\b[A-Z]{2,}[A-Z0-9]*-[A-Z0-9]+\b)', re.I)
NIE_WZOR_KW = re.compile(r'zasady rozliczania|principles|informacje dla|guidance|przewodnik|webinarium|noty wyja|przygotuj swoj|podr[eę]cznik|katalog|poradnik', re.I)


def log(*a):
    print(*a, file=sys.stderr, flush=True)


class Pobieracz:
    def __init__(self):
        self.ostatnie = 0.0

    def get(self, url, proby=4):
        err = None
        for i in range(proby):
            dt = time.time() - self.ostatnie
            if dt < ODSTEP:
                time.sleep(ODSTEP - dt)
            self.ostatnie = time.time()
            try:
                req = urllib.request.Request(urllib.parse.quote(url, safe=":/?&=%#~+@!$,;'()*[]"),
                                             headers={'User-Agent': UA})
                with urllib.request.urlopen(req, timeout=60) as r:
                    return r.read(), r.geturl(), dict(r.headers)
            except urllib.error.HTTPError as e:
                err = 'HTTP %s' % e.code
                if e.code in (403, 404, 410):
                    break
            except Exception as e:
                err = '%s: %s' % (type(e).__name__, e)
            time.sleep(2 * (i + 1))
        raise RuntimeError(err)


def clean(s):
    s = re.sub(r'<br\s*/?>', ' ', s or '')
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()


def norm_symbol(s):
    s = clean(s).replace('\u2013', '-').replace('\u2014', '-')
    s = re.sub(r'\s*-\s*', '-', s)
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'^([A-Z]{2,}) (\d{1,2})\b', r'\1-\2', s)
    return s


def wyglada_na_symbol(s):
    return bool(re.fullmatch(r'[A-ZĄĆĘŁŃÓŚŹŻ0-9][A-ZĄĆĘŁŃÓŚŹŻ0-9a-z/\-_. ]{0,40}', s)) and bool(re.search(r'[A-Z]{2}', s)) \
        and len(s.split()) <= 4 and not re.search(r'[a-z]{4,}', s)


def kategoria(url):
    p = urllib.parse.urlparse(url).path
    for k, v in KATEGORIE:
        if k in p:
            return v
    return 'INNE'


def typ_pliku_z_linku(tekst, nazwa):
    t = (tekst + ' ' + nazwa).lower()
    if 'broszur' in t:
        return 'broszura'
    if re.search(r'obja[sś]nie|instrukcj|informator|objasn', t):
        return 'objasnienie'
    return 'wzor'


def strona_data_aktualizacji(h):
    m = re.search(r'Data aktualizacji:\s*(?:</[^>]+>\s*)?([0-9]{1,2}\.[0-9]{1,2}\.[0-9]{4})', h)
    if not m:
        m = re.search(r'Data aktualizacji:\s*([0-9]{1,2}\.[0-9]{1,2}\.[0-9]{4})', clean(h))
    if not m:
        return None
    d, mth, y = m.group(1).split('.')
    return '%s-%02d-%02d' % (y, int(mth), int(d))


def linki_plikow(fragment):
    """Zwraca listę (url_abs, tekst_linku, title, kontekst_poprzedzajacy)."""
    out = []
    for m in re.finditer(r'<a\b([^>]*)>(.*?)</a>', fragment, re.S | re.I):
        attrs, inner = m.group(1), m.group(2)
        hm = re.search(r'href="([^"]+)"', attrs)
        if not hm:
            continue
        href = html.unescape(hm.group(1))
        low = href.lower().split('?')[0]
        is_file = low.rsplit('.', 1)[-1] in FILE_EXT and '/media/' in low or re.search(r'\.(pdf|docx?|xlsx?|odt|rtf)$', low) \
            or 'gov.pl/attachment/' in low
        if not is_file:
            continue
        tm = re.search(r'title="([^"]*)"', attrs)
        title = clean(tm.group(1)) if tm else ''
        title = re.sub(r'^Pobierz\s+', '', title)
        przed = fragment[max(0, m.start() - 700):m.start()]
        ctx = re.findall(r'<p class="pt-2">(.*?)</p>', przed, re.S)
        out.append((urllib.parse.urljoin(BASE + '/', href), clean(inner), title, clean(ctx[-1]) if ctx else ''))
    return out


def linki_elektroniczne(fragment):
    out = []
    for href in re.findall(r'href="([^"]+)"', fragment):
        href = html.unescape(href)
        host = urllib.parse.urlparse(href).netloc
        if host in KANALY_ELEKTRONICZNE and href not in out:
            out.append(href)
    return out


def parsuj_strone(url, h):
    """Zwraca listę kandydatów: dict(symbol_strona, tytul, wariant_strona, okres, linki, kanaly, karta)."""
    main = h
    i = main.find('<main')
    if i >= 0:
        main = main[i:]
        j = main.find('</main>')
        if j > 0:
            main = main[:j]
    kandydaci = []
    karty = main.split('<div class="card p-4 mb-4">')
    if len(karty) > 1:
        for c in karty[1:]:
            hm = re.search(r'<h2[^>]*>(.*?)</h2>', c, re.S)
            naglowek = norm_symbol(hm.group(1)) if hm else ''
            am = re.search(r'Aktualny formularz\s*<strong>(.*?)</strong>', c, re.S)
            wariant_strona = None
            if am:
                wm = re.search(r'\((\d{1,3})\)\s*$', clean(am.group(1)))
                wariant_strona = wm.group(1) if wm else None
            pm = re.search(r'<p>\s*<p>(.*?)</p>', c, re.S)
            opis = clean(pm.group(1)) if pm else ''
            linki = linki_plikow(c)
            # wariant/okres z kontekstu "Wersja papierowa PIT-36 (32) za 2025 r."
            okres = None
            for (_, _, ti, ctx) in linki:
                for s in (ctx, ti):
                    om = re.search(r'za (\d{4}) r', s)
                    if om and not okres and typ_pliku_z_linku(ti, '') == 'wzor':
                        okres = om.group(1)
                    if not wariant_strona and naglowek:
                        wm = re.search(re.escape(naglowek) + r'\s*\((\d{1,3})\)', s)
                        if wm:
                            wariant_strona = wm.group(1)
            kand = re.sub(r'\s*\([A-Z]{2,6}\)$', '', naglowek)
            sym = kand if wyglada_na_symbol(kand) else None
            kandydaci.append(dict(symbol_strona=sym, tytul=opis or naglowek, naglowek=naglowek,
                                  wariant_strona=wariant_strona, okres=okres, linki=linki,
                                  kanaly=linki_elektroniczne(c), karta=True))
    else:
        formularzowa = '/formularze' in url or 'formularze-' in url
        linki = linki_plikow(main)
        grupy = collections.OrderedDict()
        for (u, tekst, ti, ctx) in linki:
            etyk = re.sub(r'\s*(PDF|DOCX?|XLSX?|ODT|RTF)\s*,\s*[\d,.]+\s*[kKMG]?B\s*$', '', tekst).strip()
            etyk = re.sub(r'\s*\((PDF|DOCX?)[^)]*\)\s*$', '', etyk).strip()
            if not etyk or etyk.lower() == 'pobierz':
                etyk = ti or os.path.basename(urllib.parse.urlparse(u).path)
            nazwa = os.path.basename(urllib.parse.unquote(urllib.parse.urlparse(u).path))
            if not formularzowa:
                if NIE_WZOR_KW.search(etyk) or not WZOR_KW.search(etyk + ' ' + nazwa):
                    continue
            jezyk = 'EN' if re.search(r'(^|[-_])en([-_.]|$)', nazwa.lower()) else ''
            key = (etyk.lower(), jezyk)
            g = grupy.setdefault(key, dict(etyk=etyk, jezyk=jezyk, linki=[]))
            if u not in [x[0] for x in g['linki']]:
                g['linki'].append((u, tekst, ti, ctx))
        for g in grupy.values():
            etyk = g['etyk']
            sm = re.match(r'^([A-Z]{2,}[A-Z0-9]*(?:[-/ ][A-Z0-9]{1,6})*)\b', etyk)
            sym = norm_symbol(sm.group(1)) if sm and re.search(r'[-/]|\d', sm.group(1)) else None
            if sym and g['jezyk']:
                sym = sym + ' (EN)'
            tyt = etyk
            om = re.search(r'za (\d{4}) r', etyk)
            kandydaci.append(dict(symbol_strona=sym, tytul=tyt, naglowek=etyk, wariant_strona=None,
                                  okres=om.group(1) if om else None, linki=g['linki'], kanaly=[], karta=False))
    return kandydaci


def tekst_html_wzoru(h):
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', h, flags=re.S)
    i = t.find('<h1')
    t = t[i:] if i >= 0 else t
    j = t.find('<footer')
    t = t[:j] if j > 0 else t
    t = re.sub(r'</(p|div|h\d|li|br)>|<br\s*/?>', '\n', t)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    lines = [re.sub(r'[ \t\xa0]+', ' ', l).strip() for l in t.split('\n')]
    lines = [l for l in lines if l]
    # odetnij nawigację i daty publikacji (zmienne elementy strony)
    out = [l for l in lines if not l.startswith('Data publikacji') and not l.startswith('Data aktualizacji')]
    return '\n'.join(out)


def wyciagnij_tekst(sciezka, rozszerzenie):
    if rozszerzenie == 'pdf':
        try:
            r = subprocess.run(['pdftotext', sciezka, '-'], capture_output=True, timeout=180)
            t = r.stdout.decode('utf-8', 'replace')
        except Exception as e:
            log('pdftotext błąd', sciezka, e)
            return None
    elif rozszerzenie == 'docx':
        try:
            with zipfile.ZipFile(sciezka) as z:
                x = z.read('word/document.xml').decode('utf-8', 'replace')
            x = re.sub(r'</w:p>', '\n', x)
            x = re.sub(r'<w:tab/>', '\t', x)
            t = html.unescape(re.sub(r'<[^>]+>', '', x))
        except Exception as e:
            log('docx błąd', sciezka, e)
            return None
    else:
        return None
    t = t.replace('\f', '\n')
    t = re.sub(r'[ \t]+\n', '\n', t)
    t = re.sub(r'\n{2,}', '\n', t)
    return t.strip() + '\n'


def sym_regex(sym):
    parts = []
    for ch in sym:
        if ch in '-–/ ':
            parts.append(r'\s*[-–/]?\s*')
        else:
            parts.append(re.escape(ch))
    return ''.join(parts)


def _n(x):
    return re.sub(r'[-–/ _.]', '', x or '').upper()


def wariant_z_tekstu(tekst, symbol):
    """Szuka w tekście PDF oznaczeń "SYMBOL(n)". Gdy symbol jest znany ze strony, przyjmuje tylko
    oznaczenia o tym samym symbolu (po usunięciu separatorów -, /, spacji; dla symboli złożonych
    "A/B" również każdą część osobno, a dla "PPD-1 WIS" pierwszy człon). Gdy symbolu brak - najczęstsze
    oznaczenie w dokumencie. Zwraca (symbol_z_pdf, wariant) albo (None, None)."""
    if not tekst:
        return None, None
    wszystkie = collections.Counter()
    for m in re.finditer(r'(?<![A-Za-z0-9])([A-Z]{2,}[A-Z0-9]*(?:\s?[-/–]\s?[A-Z0-9]{1,6}){0,3})\s?\((\d{1,3})\)', tekst):
        sy = re.sub(r'\s', '', m.group(1)).replace('–', '-')
        wszystkie[(sy, m.group(2))] += 1
    if symbol:
        baza = symbol.replace(' (EN)', '')
        warianty = {_n(baza)} | {_n(x) for x in re.split(r'/(?=[A-Z]{2,})', baza)} | {_n(baza.split(' ')[0])}
        def czesci(x):
            return {_n(x)} | {_n(c) for c in re.split(r'/(?=[A-Z]{2,})', x)}
        pasujace = collections.Counter({k: v for k, v in wszystkie.items() if czesci(k[0]) & warianty})
        if pasujace:
            (sy, w), _ = pasujace.most_common(1)[0]
            return sy, w
        return None, None
    kandydaci = collections.Counter({k: v for k, v in wszystkie.items()
                                     if re.search(r'[-/]|\d', k[0]) and not re.match(r'(PLN|EUR|ISO|NIP|PESEL|REGON|KRS|PKD|CN|PKWiU)\b', k[0])})
    if kandydaci:
        (sy, w), _ = kandydaci.most_common(1)[0]
        return sy, w
    return None, None


ETYKIETY_STOP = re.compile(r'^(Składający|Termin składania|Termin|Miejsce składania|Organ podatkowy|Organ|Urząd|Adresat|Pola jasne|POLA JASNE|Wypełnia|Formularz przeznaczony|Zeznanie składa|Deklarację składa|Informację składa|A\.|B\.|\d+\.\s)', re.I)


def podstawa_prawna(tekst):
    """Cytat z nagłówka formularza. Obsługuje układ liniowy ("Podstawa prawna: Art. ...") i kolumnowy
    pdftotext (etykiety "Podstawa prawna:", "Składający:", ... a dopiero potem wartości w tej samej kolejności)."""
    if not tekst:
        return None
    lines = tekst.split('\n')
    etykieta = re.compile(r'^[A-ZĄĆĘŁŃÓŚŹŻ][^:]{0,45}:$')
    for i, l in enumerate(lines[:400]):
        m = re.match(r'\s*Podstawa prawna\s*:\s*(.*)$', l)
        if not m:
            continue  # bez dwukropka to zwykle nagłówek kolumny tabeli ("Podstawa prawna zwolnienia")
        czesci = [m.group(1).strip()] if m.group(1).strip() else []
        if czesci and not re.match(r'^\s*(Art\.|art\.|Ustaw[aąy]\b|§|Rozporządzeni|Na podstawie|Przepis)', czesci[0]):
            continue
        j = i + 1
        if not czesci:
            # układ kolumnowy: wartość zaczyna się od pierwszej linii wyglądającej na przepis
            poczatek = re.compile(r'^\s*(Art\.|art\.|Ustaw[aąy]\b|§|Rozporządzeni|Na podstawie|Przepis)')
            k = next((x for x in range(j, min(j + 15, len(lines))) if poczatek.match(lines[x])), None)
            if k is None:
                return None
            j = k
        for l2 in lines[j:j + 6]:
            s = l2.strip()
            if not s or etykieta.match(s) or (czesci and ETYKIETY_STOP.match(s)):
                break
            czesci.append(s)
            if s.endswith('.'):
                break
        wynik = oczysc_pp(' '.join(czesci))
        return wynik or None
    return None


def oczysc_pp(s):
    """Usuwa wyłącznie artefakty ekstrakcji (ramki pól formularza, ciągi kresek), nie zmienia treści."""
    s = re.sub(r'[\u2500-\u257f]+', ' ', s or '')
    s = re.sub(r'-{3,}', '', s)
    s = re.sub(r'^\s*(/\s*)+', '', s)
    return re.sub(r'\s{2,}', ' ', s).strip()


def obowiazywanie(tekst):
    """Tylko wprost wskazany okres stosowania wzoru (np. "Wzór stosuje się od 1 stycznia 2026 r.",
    "Formularz obowiązuje od ...", "dotyczy dochodów osiągniętych od 1 stycznia 2025 r."). Bez przepisów
    "w brzmieniu obowiązującym do ..."."""
    if not tekst:
        return None
    pat = re.compile(r'(?:wzór|formularz|deklaracj\w*|zeznani\w*|informacj\w*|zgłoszeni\w*)[^\n.]{0,60}?'
                     r'(?:obowiązuje|stosuje się|ma zastosowanie)\s+(?:od|począwszy od|do)\s+(?:dnia\s+)?\d[^\n]{0,120}', re.I)
    for m in pat.finditer(tekst[:30000]):
        t = re.sub(r'\s+', ' ', m.group(0)).strip()
        if 'brzmieniu' in t:
            continue
        return t[:300]
    return None


def safe_id(s):
    return s.replace('/', '_').replace(':', '_').replace('(', '_').replace(')', '_').replace(' ', '_')


def slug(s, n=60):
    s = s.lower()
    tr = str.maketrans('ąćęłńóśźż', 'acelnoszz')
    s = s.translate(tr)
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return s[:n].strip('-')


def nazwa_z_naglowkow(hdr, url):
    cd = ''
    for k, v in hdr.items():
        if k.lower() == 'content-disposition':
            cd = v
    m = re.search(r"filename\*=UTF-8''([^;]+)", cd, re.I)
    if m:
        return urllib.parse.unquote(m.group(1))
    m = re.search(r'filename="?([^";]+)"?', cd, re.I)
    if m:
        try:
            return m.group(1).encode('latin-1').decode('utf-8')
        except Exception:
            return m.group(1)
    return os.path.basename(urllib.parse.unquote(urllib.parse.urlparse(url).path))


def rozszerzenie(nazwa, ctype):
    e = nazwa.rsplit('.', 1)[-1].lower() if '.' in nazwa else ''
    if e in FILE_EXT:
        return e
    ct = (ctype or '').lower()
    if 'pdf' in ct:
        return 'pdf'
    if 'wordprocessingml' in ct:
        return 'docx'
    if 'msword' in ct:
        return 'doc'
    return e or 'bin'


def lista_stron(p):
    data, _, _ = p.get(SITEMAP)
    locs = re.findall(r'<loc>([^<]+)</loc>', data.decode('utf-8', 'replace'))
    strony = []
    for l in locs:
        l = html.unescape(l).replace('http://', 'https://')
        path = urllib.parse.urlparse(l).path
        if '/aktualnosci/' in path or '/pytania-i-odpowiedzi' in path or path.startswith(('/en/', '/uk/')):
            continue
        seg = path.rstrip('/').split('/')[-1]
        if seg.startswith('formularze') or path in ('/pozostale-formularze',) or seg.startswith('wzor-oswiadczenia'):
            strony.append(l)
    for d in DODATKOWE:
        strony.append(BASE + d)
    out = []
    for s in strony:
        if s not in out:
            out.append(s)
    return out


def crawl(out_dir, html_dir=None):
    p = Pobieracz()
    dzis = datetime.date.today().isoformat()
    pliki_dir = os.path.join(out_dir, 'pliki', 'KAS')
    teksty_dir = os.path.join(out_dir, 'teksty')
    os.makedirs(pliki_dir, exist_ok=True)
    os.makedirs(teksty_dir, exist_ok=True)
    bledy = []
    strony = lista_stron(p)
    log('stron źródłowych:', len(strony))
    cache = {}  # url -> dict(plik) | {'blad':...}
    teksty_plikow = {}
    rekordy = []
    strony_meta = []

    def pobierz_plik(u):
        if u in cache:
            return cache[u]
        try:
            data, final, hdr = p.get(u)
        except Exception as e:
            cache[u] = {'blad': str(e)}
            bledy.append({'url': u, 'blad': str(e)})
            log('BŁĄD', u, e)
            return cache[u]
        nazwa = nazwa_z_naglowkow(hdr, final)
        ctype = next((v for k, v in hdr.items() if k.lower() == 'content-type'), '')
        roz = rozszerzenie(nazwa, ctype)
        if '.' not in nazwa:
            nazwa = nazwa + '.' + roz
        if 'text/html' in ctype.lower():
            cache[u] = {'blad': 'odpowiedź HTML zamiast pliku'}
            bledy.append({'url': u, 'blad': 'odpowiedź HTML zamiast pliku'})
            return cache[u]
        sha = hashlib.sha256(data).hexdigest()
        lok = '%s-%s' % (sha[:16], re.sub(r'[^A-Za-z0-9._-]+', '_', slug(nazwa.rsplit('.', 1)[0], 80) + '.' + roz))
        sciezka = os.path.join(pliki_dir, lok)
        if not os.path.exists(sciezka):
            with open(sciezka, 'wb') as f:
                f.write(data)
        tx = wyciagnij_tekst(sciezka, roz)
        cache[u] = {'url': u, 'nazwa': nazwa, 'sha256': sha, 'rozmiar': len(data), 'typ': roz,
                    'sciezka': 'pliki/KAS/' + lok}
        if tx and 'Please wait' in tx[:300] and 'Adobe Reader' in tx[:600]:
            cache[u]['uwaga'] = 'PDF XFA (formularz dynamiczny Adobe) - pdftotext nie wydobywa treści'
            tx = None
        elif roz in ('pdf', 'docx') and (tx is None or not tx.strip()):
            cache[u]['uwaga'] = 'brak warstwy tekstowej (skan?) - tekst niedostępny'
            tx = None
        elif roz not in ('pdf', 'docx'):
            cache[u]['uwaga'] = 'format %s - tekst nie jest wyciągany' % roz
        teksty_plikow[sha] = tx
        if final != u:
            cache[u]['url_koncowy'] = final
        return cache[u]

    for s in strony:
        try:
            data, _, _ = p.get(s)
        except Exception as e:
            bledy.append({'url': s, 'blad': str(e)})
            strony_meta.append({'url': s, 'blad': str(e)})
            continue
        h = data.decode('utf-8', 'replace')
        akt = strona_data_aktualizacji(h)
        kat = kategoria(s)
        kandydaci = parsuj_strone(s, h)
        strony_meta.append({'url': s, 'kategoria': kat, 'aktualizacja': akt, 'pozycji': len(kandydaci)})
        log('strona', s, 'pozycji', len(kandydaci))
        if '/wzor-oswiadczenia-' in s:
            t = tekst_html_wzoru(h)
            tm = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
            tyt = clean(tm.group(1)) if tm else s
            sha = hashlib.sha256(t.encode('utf-8')).hexdigest()
            teksty_plikow[sha] = t + '\n'
            kandydaci = [dict(symbol_strona=None, tytul=tyt, naglowek=tyt, wariant_strona=None, okres=None,
                              linki=[], kanaly=[], karta=False,
                              html_plik={'url': s, 'nazwa': os.path.basename(s) + '.html', 'sha256': sha,
                                         'rozmiar': len(t.encode('utf-8')), 'typ': 'html',
                                         'uwaga': 'sha256 liczony z tekstu treści strony (bez dat publikacji/aktualizacji)'})]
        for k in kandydaci:
            wz, inne = [], []
            for (u, tekst, ti, ctx) in k['linki']:
                t = typ_pliku_z_linku(tekst + ' ' + ti, os.path.basename(u))
                (wz if t == 'wzor' else inne).append((u, tekst, ti, ctx, t))
            # objaśnienia / broszury jako osobne wpisy
            for (u, tekst, ti, ctx, t) in inne:
                f = pobierz_plik(u)
                if 'blad' in f:
                    continue
                tyt = re.sub(r'\s*(PDF|DOCX?)\s*,.*$', '', tekst).strip() or ti
                om = re.search(r'za (\d{4}) r', tyt)
                rekordy.append(dict(_kl=('ob', u), symbol=k['symbol_strona'], symbol_zrodlo='strona' if k['symbol_strona'] else None, wariant=None, wariant_zrodlo=None,
                                    tytul=tyt, typ=t, kategoria=kat, okres=om.group(1) if om else None,
                                    strona_url=s, pliki=[f], aktualizacja_zrodla=akt, kanaly=[],
                                    dotyczy=k['naglowek']))
            pliki = []
            if k.get('html_plik'):
                pliki.append(k['html_plik'])
            for (u, tekst, ti, ctx, t) in wz:
                f = pobierz_plik(u)
                if 'blad' in f:
                    continue
                pliki.append(f)
            if not pliki and not k['kanaly']:
                continue
            # wariant z PDF (grupowanie po wariancie, gdy pliki mają różne warianty)
            grupy = collections.OrderedDict()
            for f in pliki:
                ts = teksty_plikow.get(f['sha256'])
                s_pdf, w_pdf = wariant_z_tekstu(ts, k['symbol_strona'])
                grupy.setdefault(w_pdf, []).append((f, s_pdf))
            if not grupy:
                grupy[None] = []
            # pliki bez wariantu (np. DOC) dołącz do jedynej grupy z wariantem
            if None in grupy and len(grupy) == 2:
                bez = grupy.pop(None)
                list(grupy.values())[0].extend(bez)
            for w_pdf, fl in grupy.items():
                s_pdf = next((x[1] for x in fl if x[1]), None)
                symbol = k['symbol_strona'] or s_pdf
                sym_zr = 'strona' if k['symbol_strona'] else ('pdf' if s_pdf else None)
                if not symbol and not fl:
                    for kk in k['kanaly']:
                        em = re.match(r'https://e-formularze\.mf\.gov\.pl/form/[^/]+/([a-z]{2,}[a-z0-9]*(?:-[a-z0-9]{1,3}){0,2})$', kk)
                        if em:
                            symbol, sym_zr = em.group(1).upper(), 'url_e-formularza'
                if w_pdf:
                    wariant, wz_zr = w_pdf, 'pdf'
                elif k['wariant_strona']:
                    wariant, wz_zr = k['wariant_strona'], 'strona'
                else:
                    wariant, wz_zr = None, None
                uw = []
                if w_pdf and k['wariant_strona'] and w_pdf != k['wariant_strona']:
                    uw.append('wariant na stronie (%s) różni się od wariantu w PDF (%s)' % (k['wariant_strona'], w_pdf))
                if k['symbol_strona'] and s_pdf and s_pdf.replace(' ', '') != k['symbol_strona'].replace(' (EN)', '').replace(' ', '') \
                        and k['symbol_strona'].replace(' (EN)', '') not in s_pdf and s_pdf not in k['symbol_strona']:
                    uw.append('symbol w PDF: %s' % s_pdf)
                if not k['symbol_strona'] and s_pdf:
                    uw.append('symbol ustalony z tekstu PDF')
                rekordy.append(dict(_kl=('wz', s, k['naglowek'], w_pdf if len(grupy) > 1 else None),
                                    symbol=symbol, symbol_zrodlo=sym_zr, wariant=wariant, wariant_zrodlo=wz_zr, tytul=k['tytul'], typ='wzor',
                                    kategoria=kat, okres=k['okres'], strona_url=s, pliki=[x[0] for x in fl],
                                    aktualizacja_zrodla=akt, kanaly=k['kanaly'], uwagi=uw,
                                    wariant_strona=k['wariant_strona'], dotyczy=None))

    # scalanie duplikatów (ten sam typ + symbol + zestaw plików z kilku stron)
    scalone = collections.OrderedDict()
    for r in rekordy:
        shas = tuple(sorted(f['sha256'] for f in r['pliki']))
        key = (r['typ'], r['symbol'] if r['typ'] == 'wzor' else None, shas if shas else ((r['symbol'],) if r['symbol'] else (r['strona_url'], r['tytul'])))
        if key in scalone:
            o = scalone[key]
            if r['strona_url'] not in o['strony_url']:
                o['strony_url'].append(r['strona_url'])
            for kk in r.get('kanaly', []):
                if kk not in o['kanaly']:
                    o['kanaly'].append(kk)
            continue
        r['strony_url'] = [r['strona_url']]
        scalone[key] = r

    wynik, uzyte = [], collections.Counter()
    for r in scalone.values():
        if r['typ'] == 'wzor':
            base = r['symbol'] or slug(r['tytul'], 120)
            rid = 'KAS:%s(%s)' % (base, r['wariant']) if r['wariant'] else 'KAS:%s' % base
        else:
            nazwa = r['pliki'][0]['nazwa'].rsplit('.', 1)[0]
            rid = 'KAS:%s:%s' % (r['typ'], slug(nazwa, 120))
        uzyte[rid] += 1
        if uzyte[rid] > 1:
            rid = '%s#%s' % (rid, slug(urllib.parse.urlparse(r['strona_url']).path.strip('/').replace('/', '-'), 40))
            if uzyte[rid] > 0 and rid in [w['id'] for w in wynik]:
                rid = '%s-%d' % (rid, uzyte[rid])
        # klucz stabilny do porównań (nie zależy od wariantu ani plików)
        if r['typ'] == 'wzor':
            klucz = '%s|wzor|%s|%s' % (r['strona_url'], r['symbol'] or slug(r['tytul'], 120),
                                       r['_kl'][3] if r['_kl'][0] == 'wz' and r['_kl'][3] else '')
        else:
            klucz = '%s|%s|%s' % (r['strona_url'], r['typ'], r['pliki'][0]['url'])
        # teksty
        tekst_rel = None
        czesci = []
        for f in r['pliki']:
            ts = teksty_plikow.get(f['sha256'])
            if ts:
                czesci.append((f, ts))
        if czesci:
            tekst_rel = 'teksty/%s.txt' % safe_id(rid)
            with open(os.path.join(out_dir, tekst_rel), 'w', encoding='utf-8') as fh:
                if len(czesci) == 1:
                    fh.write(czesci[0][1])
                else:
                    for f, ts in czesci:
                        fh.write('=== plik: %s ===\n%s\n' % (f['nazwa'], ts))
        glowny = next((ts for f, ts in czesci if f['typ'] in ('pdf', 'html', 'docx')), None)
        pp = podstawa_prawna(glowny) if r['typ'] == 'wzor' else None
        ob = obowiazywanie(glowny) if r['typ'] == 'wzor' else None
        odcisk = hashlib.sha256(json.dumps([r['wariant'], sorted(f['sha256'] for f in r['pliki'])],
                                           ensure_ascii=False).encode('utf-8')).hexdigest()
        rec = collections.OrderedDict()
        rec['id'] = rid
        rec['klucz'] = klucz
        rec['zrodlo'] = 'KAS'
        rec['wydawca'] = WYDAWCA
        rec['symbol'] = r['symbol']
        rec['symbol_zrodlo'] = r.get('symbol_zrodlo')
        rec['wariant'] = r['wariant']
        rec['wariant_zrodlo'] = r['wariant_zrodlo']
        rec['tytul'] = r['tytul']
        rec['kategoria'] = r['kategoria']
        rec['typ'] = r['typ']
        rec['okres'] = r['okres']
        rec['strona_url'] = r['strona_url']
        if len(r['strony_url']) > 1:
            rec['strony_url'] = r['strony_url']
        rec['pliki'] = [{k: v for k, v in f.items()} for f in r['pliki']]
        rec['tylko_elektronicznie'] = (r['typ'] == 'wzor' and not r['pliki'])
        rec['kanaly_elektroniczne'] = r.get('kanaly', [])
        rec['aktualizacja_zrodla'] = r['aktualizacja_zrodla']
        rec['podstawa_prawna'] = pp
        rec['obowiazywanie_z_pdf'] = ob
        if r.get('dotyczy'):
            rec['dotyczy'] = r['dotyczy']
        if r.get('uwagi'):
            rec['uwagi'] = r['uwagi']
        rec['pobrano'] = dzis
        rec['odcisk'] = odcisk
        rec['tekst'] = tekst_rel
        wynik.append(rec)

    meta = {'zrodlo': 'KAS', 'wydawca': WYDAWCA, 'serwis': BASE + '/', 'mapa_strony': SITEMAP,
            'pobrano': dzis, 'strony_zrodlowe': strony_meta, 'kanaly_elektroniczne': list(KANALY_ELEKTRONICZNE.values()),
            'bledy': bledy,
            'obowiazek_sprawdzania': 'python3 -I crawl_kas.py --sprawdz KAS.json (porównanie po polu "klucz"; ZMIENIONY/USUNIETY/NOWY/BEZ_ZMIAN)'}
    return wynik, meta


def porownaj(stary, nowy):
    so = {r['klucz']: r for r in stary}
    no = {r['klucz']: r for r in nowy}
    raport = []
    for k, r in so.items():
        if k not in no:
            raport.append({'status': 'USUNIETY', 'id': r['id'], 'klucz': k})
            continue
        n = no[k]
        zm = []
        if r.get('wariant') != n.get('wariant'):
            zm.append('wariant: %s -> %s' % (r.get('wariant'), n.get('wariant')))
        s1 = sorted(f['sha256'] for f in r['pliki'])
        s2 = sorted(f['sha256'] for f in n['pliki'])
        if s1 != s2:
            zm.append('sha256 plików zmienione')
        u1 = sorted(f['url'] for f in r['pliki'])
        u2 = sorted(f['url'] for f in n['pliki'])
        if u1 != u2:
            zm.append('URL plików: %s -> %s' % (u1, u2))
        if zm:
            raport.append({'status': 'ZMIENIONY', 'id': r['id'], 'nowe_id': n['id'], 'klucz': k, 'zmiany': zm})
        else:
            raport.append({'status': 'BEZ_ZMIAN', 'id': r['id'], 'klucz': k})
    for k, n in no.items():
        if k not in so:
            raport.append({'status': 'NOWY', 'id': n['id'], 'klucz': k})
    return raport


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out', default=os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument('--sprawdz', metavar='REJESTR.json')
    a = ap.parse_args()
    if a.sprawdz:
        stary = json.load(open(a.sprawdz, encoding='utf-8'))
        tmp = os.path.join(a.out, '_sprawdz_KAS')
        nowy, meta = crawl(tmp)
        raport = porownaj(stary, nowy)
        licz = collections.Counter(r['status'] for r in raport)
        with open(os.path.join(tmp, 'raport.json'), 'w', encoding='utf-8') as f:
            json.dump({'data': datetime.date.today().isoformat(), 'podsumowanie': licz, 'pozycje': raport,
                       'bledy_pobierania': meta['bledy']}, f, ensure_ascii=False, indent=1)
        with open(os.path.join(tmp, 'KAS.json'), 'w', encoding='utf-8') as f:
            json.dump(nowy, f, ensure_ascii=False, indent=1)
        for r in raport:
            if r['status'] != 'BEZ_ZMIAN':
                print(r['status'], r['id'], '; '.join(r.get('zmiany', [])))
        print('PODSUMOWANIE:', dict(licz), 'błędy pobierania:', len(meta['bledy']))
        sys.exit(0)
    wynik, meta = crawl(a.out)
    with open(os.path.join(a.out, 'KAS.json'), 'w', encoding='utf-8') as f:
        json.dump(wynik, f, ensure_ascii=False, indent=1)
    with open(os.path.join(a.out, 'KAS_zrodla.json'), 'w', encoding='utf-8') as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    print('zapisano', len(wynik), 'pozycji; błędy:', len(meta['bledy']))


if __name__ == '__main__':
    main()
