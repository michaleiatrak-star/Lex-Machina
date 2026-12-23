#!/usr/bin/env python3
"""Walidator odczytu akt (MOD-AUDYT-AKT AA-0, F-249).

Agent nie deklaruje kompletności lektury - wylicza ją skrypt z rejestru odczytu.

  inwentarz <katalog> -o inw.json [--wyklucz NAZWA ...]
  ocr <inw.json> [-j 2]                     # OCR każdej strony-skanu (tesseract pol) do ocr_cache/ obok inw.json
  jednostka <inw.json> <plik> <n>          # tekst jednostki n dla docx/html/txt
  sprawdz <inw.json> <rejestr.jsonl ...> [-o doczytaj.json] [--ocr ocr.txt ...]  # exit 1 gdy braki

Jednostka: strona PDF; dla docx/html/txt fragment ~4000 znaków; obraz = 1.
Rejestr (JSONL, wpis na jednostkę lub zakres):
  {"plik": "...", "jednostki": [1,2], "sposob": "obraz|tekst|ocr",
   "cytat": "min. 5 słów dosłownie z jednostki", "notatka": "co zawiera"}
"""
import argparse, hashlib, json, os, re, subprocess, sys, unicodedata

CHUNK = 4000
TEKST_MIN = 80  # znaków warstwy tekstowej, poniżej = skan


# Strony idą równolegle (-j), więc każdy proces OCR ma jeden wątek: inaczej wszystkie walczą o te same
# rdzenie (zmierzone na 4 rdzeniach pod obciążeniem: 18 s zamiast ponad 85 s, tekst ten sam).
OCR_ENV = {**os.environ, 'OMP_THREAD_LIMIT': '1'}

def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def tekst_dok(p):
    ext = os.path.splitext(p)[1].lower()
    if ext == '.docx':
        return run(['pandoc', '-t', 'plain', '--wrap=none', p])
    if ext in ('.html', '.htm'):
        raw = open(p, encoding='utf-8', errors='replace').read()
        raw = re.sub(r'(?is)<(script|style).*?</\1>', ' ', raw)
        return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', raw))
    return open(p, encoding='utf-8', errors='replace').read()


def norm(s):
    s = unicodedata.normalize('NFKC', s).lower()
    s = re.sub(r'[„”"«»‚’\'`]', '', s)
    return re.sub(r'\s+', ' ', s).strip()


def inwentarz(a):
    pliki, widziane = [], {}
    for n in sorted(os.listdir(a.katalog)):
        p = os.path.join(a.katalog, n)
        if not os.path.isfile(p) or n in (a.wyklucz or []):
            continue
        h = md5(p)
        ext = os.path.splitext(n)[1].lower()
        rec = {'plik': n, 'sciezka': os.path.realpath(p), 'md5': h}
        if h in widziane:
            rec.update(typ='duplikat', duplikat_z=widziane[h], jednostki=0)
            pliki.append(rec)
            continue
        widziane[h] = n
        if ext == '.pdf':
            info = run(['pdfinfo', p])
            m = re.search(r'Pages:\s+(\d+)', info)
            k = int(m.group(1)) if m else 1
            skany = [i for i in range(1, k + 1)
                     if len(run(['pdftotext', '-f', str(i), '-l', str(i), p, '-']).strip()) < TEKST_MIN]
            rec.update(typ='pdf', jednostki=k, skany=skany)
        elif ext in ('.jpg', '.jpeg', '.png', '.gif', '.webp'):
            rec.update(typ='obraz', jednostki=1, skany=[1])
        else:
            t = tekst_dok(p)
            rec.update(typ='tekst', jednostki=max(1, -(-len(t) // CHUNK)), znaki=len(t))
        pliki.append(rec)
    json.dump({'katalog': os.path.realpath(a.katalog), 'pliki': pliki}, open(a.o, 'w'), ensure_ascii=False, indent=1)
    suma = sum(r['jednostki'] for r in pliki)
    print(f'{len(pliki)} plików, {suma} jednostek do odczytu -> {a.o}')


def ocr_sciezka(inw_path, r, n):
    return os.path.join(os.path.dirname(os.path.abspath(inw_path)), 'ocr_cache', f'{r["md5"]}_{n}.txt')


def jakosc(t):
    tok = re.findall(r'\S+', t)
    if not tok:
        return 0.0
    dobre = [x for x in tok if re.fullmatch(r'[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]{3,}[.,;:]?', x)]
    return len(dobre) / len(tok)


def _ocr_jedna(arg):
    sciezka, typ, n, out = arg
    if os.path.exists(out):
        return
    tmp = out + '.png'
    if typ == 'pdf':
        subprocess.run(['pdftoppm', '-r', '200', '-f', str(n), '-l', str(n), '-png', '-singlefile', sciezka, tmp[:-4]], capture_output=True)
        src = tmp
    else:
        src = sciezka
    t = subprocess.run(['tesseract', src, '-', '-l', 'pol+eng'], capture_output=True, text=True, env=OCR_ENV).stdout
    if jakosc(t) < 0.6:  # obcy alfabet, krzywe zdjęcie lub szum: 300 dpi, automatyczny układ, kilka języków
        if typ == 'pdf':
            subprocess.run(['pdftoppm', '-r', '300', '-f', str(n), '-l', str(n), '-png', '-singlefile', sciezka, tmp[:-4]], capture_output=True)
        for jez in ('pol+eng', 'kor+eng', 'chi_sim+eng', 'rus+eng'):
            t += '\n' + subprocess.run(['tesseract', src, '-', '-l', jez, '--psm', '1'], capture_output=True, text=True, env=OCR_ENV).stdout
    open(out, 'w').write(t)
    if os.path.exists(tmp):
        os.remove(tmp)


def ocr(a):
    from concurrent.futures import ThreadPoolExecutor
    inw = json.load(open(a.inw))
    os.makedirs(os.path.join(os.path.dirname(os.path.abspath(a.inw)), 'ocr_cache'), exist_ok=True)
    zad = [(r['sciezka'], r['typ'], n, ocr_sciezka(a.inw, r, n)) for r in inw['pliki'] for n in r.get('skany', [])]
    if a.popraw_slabe:
        for z in zad:
            if os.path.exists(z[3]) and jakosc(open(z[3]).read()) < 0.6:
                os.remove(z[3])
    with ThreadPoolExecutor(int(a.j)) as ex:
        list(ex.map(_ocr_jedna, zad))
    print(f'OCR: {len(zad)} stron-skanów')


def jednostka(a):
    inw = json.load(open(a.inw))
    r = next(x for x in inw['pliki'] if x['plik'] == a.plik)
    t = tekst_dok(r['sciezka'])
    n = int(a.n)
    print(t[(n - 1) * CHUNK: n * CHUNK])


def tekst_jednostki(r, n):
    if r['typ'] == 'pdf':
        return run(['pdftotext', '-f', str(n), '-l', str(n), r['sciezka'], '-'])
    if r['typ'] == 'tekst':
        return tekst_dok(r['sciezka'])[(n - 1) * CHUNK: n * CHUNK + 300]
    return ''


def szyngle(cyt, korpus, k=3):
    w = [x for x in re.findall(r'\w+', norm(cyt)) if len(x) > 2]
    if len(w) < k:
        return False
    kor = ' '.join(re.findall(r'\w+', korpus))
    trafione = sum(1 for i in range(len(w) - k + 1) if ' '.join(w[i:i + k]) in kor)
    return trafione >= max(1, (len(w) - k + 1) // 3)


KONTROLNE = ['Pozwany przyznaje, że nigdy nie otrzymał żadnego wezwania od powoda',
             'Sąd postanowił oddalić wniosek dowodowy w całości jako spóźniony',
             'umowa najmu lokalu mieszkalnego została zawarta na czas nieokreślony',
             'świadek zeznał, że samochód stał na parkingu przez cały dzień']


def fuzzy(q, t):
    import difflib
    q = re.sub(r'\W', '', norm(q)); t = re.sub(r'\W', '', norm(t))
    if not q or not t:
        return 0.0
    L, best = len(q), 0.0
    for i in range(0, max(1, len(t) - L + 1), max(1, L // 4)):
        sm = difflib.SequenceMatcher(None, q, t[i:i + L], autojunk=False)
        if sm.real_quick_ratio() > best:
            best = max(best, sm.ratio())
    return best


_BAZA = {}


def pasuje(cyt, strona):
    """Szyngle słów albo dopasowanie znakowe wyraźnie ponad zdania kontrolne na tej stronie (OCR zdjęć, obce alfabety)."""
    if szyngle(cyt, strona):
        return True
    k = hash(strona)
    if k not in _BAZA:
        _BAZA[k] = max(fuzzy(x, strona) for x in KONTROLNE)
    baza = _BAZA[k]
    return fuzzy(cyt, strona) >= max(0.55, baza + 0.12)


def werdykt(a, r, j, cyt, ocr_korpus):
    """Zwraca (status, opis): status OK | ZLY | NIESPRAWDZALNY."""
    tl = norm(''.join(tekst_jednostki(r, n) for n in j[:3]))
    if len(tl) >= TEKST_MIN:
        return ('OK', '') if norm(cyt)[:60] in tl else ('ZLY', 'brak w tekście jednostki')
    if all(os.path.exists(ocr_sciezka(a.inw, r, n)) for n in j[:3]):
        strona = norm(' '.join(open(ocr_sciezka(a.inw, r, n)).read() for n in j[:3]))
        if not pasuje(cyt, strona):
            return 'ZLY', 'skan, brak w OCR strony'
        inne = [m for m in range(1, r['jednostki'] + 1) if m not in j and os.path.exists(ocr_sciezka(a.inw, r, m))
                and szyngle(cyt, norm(open(ocr_sciezka(a.inw, r, m)).read()))]
        if len(inne) > 2:
            return 'ZLY', f'cytat szablonowy, pasuje też do stron {inne[:5]}'
        return 'OK', ''
    if ocr_korpus:
        return ('OK', '') if szyngle(cyt, ocr_korpus) else ('ZLY', 'skan, brak w OCR')
    return 'NIESPRAWDZALNY', 'skan bez OCR: uruchom `ocr`'


def sprawdz(a):
    inw = json.load(open(a.inw))
    idx = {r['plik']: r for r in inw['pliki']}
    ocr_korpus = norm(' '.join(open(f, encoding='utf-8', errors='replace').read() for f in (a.ocr or [])))
    bledy = []
    # stan jednostki: ostatni wpis decyduje; (status, opis, cytat)
    stan = {k: {} for k in idx}
    for rp in a.rejestr:
        for i, line in enumerate(open(rp, encoding='utf-8'), 1):
            if not line.strip():
                continue
            try:
                w = json.loads(line)
            except json.JSONDecodeError:
                bledy.append(f'{rp}:{i} niepoprawny JSON'); continue
            r = idx.get(w.get('plik'))
            if not r:
                bledy.append(f'{rp}:{i} plik spoza inwentarza: {w.get("plik")}'); continue
            j = w.get('jednostki') or []
            if w.get('sposob') not in ('obraz', 'tekst', 'ocr'):
                bledy.append(f'{rp}:{i} sposob musi być obraz|tekst|ocr'); continue
            cyt = (w.get('cytat') or '').strip()
            if len(cyt.split()) < 5 or len((w.get('notatka') or '').strip()) < 20:
                bledy.append(f'{rp}:{i} {r["plik"]} {j}: brak cytatu (>=5 słów) lub notatki (>=20 znaków)'); continue
            if not j or any(not isinstance(n, int) or n < 1 or n > r['jednostki'] for n in j):
                bledy.append(f'{rp}:{i} {r["plik"]}: jednostki poza zakresem 1..{r["jednostki"]}'); continue
            st, opis = werdykt(a, r, j, cyt, ocr_korpus)
            for n in j:
                poprz = stan[r['plik']].get(n)
                if poprz and poprz[0] == 'OK' and st != 'OK':
                    continue  # poprawny wcześniejszy wpis nie jest unieważniany
                stan[r['plik']][n] = (st, opis, cyt)
    braki, popraw, niespr, pelne, czesciowe, zero = {}, {}, {}, 0, 0, 0
    for k, r in idx.items():
        if r['jednostki'] == 0:
            continue
        brak = [n for n in range(1, r['jednostki'] + 1) if n not in stan[k]]
        zle = sorted(n for n, v in stan[k].items() if v[0] == 'ZLY')
        ns = sorted(n for n, v in stan[k].items() if v[0] == 'NIESPRAWDZALNY')
        if brak:
            braki[k] = brak
            zero += len(brak) == r['jednostki']
            czesciowe += len(brak) < r['jednostki']
        else:
            pelne += 1
        if zle:
            popraw[k] = zle
        if ns:
            niespr[k] = ns
    wym = sum(r['jednostki'] for r in idx.values())
    prz = sum(len(v) for v in stan.values())
    ok = sum(1 for v in stan.values() for x in v.values() if x[0] == 'OK')
    print(f'POKRYCIE: {prz}/{wym} jednostek ({100*prz/max(wym,1):.1f}%); pliki: pełne {pelne}, częściowe {czesciowe}, nieodczytane {zero}')
    print(f'CYTATY: zgodne {ok}, niesprawdzalne {sum(map(len, niespr.values()))}, NIEZGODNE {sum(map(len, popraw.values()))}')
    for k, ns in popraw.items():
        for n in ns:
            _, opis, cyt = stan[k][n]
            print(f'  NIEZGODNY CYTAT: {k} [{n}] ({opis}): "{cyt[:60]}"')
    for k, ns in niespr.items():
        print(f'  NIESPRAWDZALNY: {k}: {ns} (uruchom `ocr`)')
    for b in bledy:
        print('  BŁĄD REJESTRU:', b)
    for k, v in braki.items():
        print(f'  DOCZYTAJ: {k}: {v}')
    if a.o:
        out = {}
        for k in set(braki) | set(popraw) | set(niespr):
            out[k] = {x: y for x, y in (('nieodczytane', braki.get(k)), ('popraw_cytat', popraw.get(k)),
                                         ('niesprawdzalne', niespr.get(k))) if y}
        json.dump(out, open(a.o, 'w'), ensure_ascii=False, indent=1)
    status = 'KOMPLETNY' if not (braki or popraw or niespr) else 'BRAKI'
    print('STATUS:', status)
    sys.exit(0 if status == 'KOMPLETNY' else 1)


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('inwentarz'); p.add_argument('katalog'); p.add_argument('-o', required=True); p.add_argument('--wyklucz', nargs='*')
    p.set_defaults(f=inwentarz)
    p = sp.add_parser('ocr'); p.add_argument('inw'); p.add_argument('-j', default='2'); p.add_argument('--popraw-slabe', action='store_true', help='powtórz OCR stron o niskiej jakości'); p.set_defaults(f=ocr)
    p = sp.add_parser('jednostka'); p.add_argument('inw'); p.add_argument('plik'); p.add_argument('n'); p.set_defaults(f=jednostka)
    p = sp.add_parser('sprawdz'); p.add_argument('inw'); p.add_argument('rejestr', nargs='+'); p.add_argument('-o'); p.add_argument('--ocr', nargs='*', help='pliki OCR do kontroli cytatów ze skanów'); p.set_defaults(f=sprawdz)
    a = ap.parse_args(); a.f(a)


if __name__ == '__main__':
    main()
