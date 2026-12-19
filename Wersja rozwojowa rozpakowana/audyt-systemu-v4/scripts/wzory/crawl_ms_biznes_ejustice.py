#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Crawler urzędowych wzorów/formularzy publikowanych na stronach urzędów:
  MS       - Ministerstwo Sprawiedliwości (gov.pl/web/sprawiedliwosc + arch-bip.ms.gov.pl)
  BIZNES   - biznes.gov.pl (opisy usług: pliki wzorów + usługi elektroniczne)
  EJUSTICE - Portal e-Sprawiedliwość UE (formularze standardowe/dynamiczne, wersja PL)

Wyłącznie stdlib + zewnętrzne `pdftotext` (opcjonalnie `pandoc` dla DOCX/ODT/RTF).

Użycie:
  python3 -I crawl_ms_biznes_ejustice.py [--zrodla MS,BIZNES,EJUSTICE] [--out KATALOG]
  python3 -I crawl_ms_biznes_ejustice.py --sprawdz KATALOG/MS.json [--raport plik.json]

Tryb --sprawdz: ponownie przechodzi źródło (pliki pobiera do katalogu tymczasowego,
nie nadpisuje kolekcji), porównuje odciski i wypisuje status każdego wpisu:
  BEZ_ZMIAN / ZMIENIONY / USUNIĘTY / NOWY  (+ BLAD_POBIERANIA, gdy wpisu nie dało się
  zweryfikować, bo pobranie pliku/strony się nie udało). Zawsze kod wyjścia 0 (raport).
"""
import argparse
import datetime as dt
import hashlib
import html
import json
import os
import re
import shutil
import ssl
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64)"
TODAY = dt.date.today().isoformat()
FILE_EXT = ("pdf", "doc", "docx", "odt", "rtf", "xls", "xlsx", "ods", "zip", "xml")

WYDAWCA = {
    "MS": "Ministerstwo Sprawiedliwości",
    "BIZNES": "Ministerstwo Rozwoju i Technologii (biznes.gov.pl)",
    "EJUSTICE": "Komisja Europejska – Portal e-Sprawiedliwość",
}

# minimalny odstęp między zapytaniami do hosta (s)
HOST_DELAY = {"e-justice.europa.eu": 6.0}
DEFAULT_DELAY = 0.55
_last = {}
NET_FAIL = {}
LOG = []


def log(*a):
    msg = " ".join(str(x) for x in a)
    LOG.append(msg)
    print(msg, file=sys.stderr, flush=True)


# ---------------------------------------------------------------- HTTP
_LOCK = threading.Lock()


def _wait(host):
    d = HOST_DELAY.get(host, DEFAULT_DELAY)
    with _LOCK:
        t = _last.get(host, 0)
        now = time.time()
        slot = max(now, t + d)
        _last[host] = slot
    if slot > now:
        time.sleep(slot - now)


def iri_to_uri(url):
    """Koduje znaki spoza ASCII w adresie (np. polskie litery w nazwach plików)."""
    try:
        url.encode("ascii")
        return url
    except UnicodeEncodeError:
        return urllib.parse.quote(url, safe=":/?&=%#,;+@!$'()*[]~")


def fetch(url, headers=None, tries=4, max_retry_after=30):
    """Zwraca (status, body_bytes, headers_dict, final_url). Ponawia przy 5xx/429/błędach sieci.
    Przy 429 respektuje Retry-After (nie próbuje obchodzić limitu)."""
    url = iri_to_uri(url)
    host = urllib.parse.urlsplit(url).hostname or ""
    h = {"User-Agent": UA}
    if headers:
        h.update(headers)
    last_err = None
    if NET_FAIL.get(host, 0) >= 3:
        return None, b"", {"error": "host niedostępny (wcześniejsze przekroczenia czasu)"}, url
    for i in range(tries):
        _wait(host)
        try:
            req = urllib.request.Request(url, headers=h)
            with urllib.request.urlopen(req, timeout=45) as r:
                body = r.read()
                return r.status, body, {k.lower(): v for k, v in r.headers.items()}, r.geturl()
        except urllib.error.HTTPError as e:
            last_err = e
            code = e.code
            hd = {k.lower(): v for k, v in (e.headers or {}).items()}
            if code == 429 or code >= 500:
                ra = hd.get("retry-after")
                try:
                    wait = float(ra) if ra else 5 * (i + 1)
                except ValueError:
                    wait = 5 * (i + 1)
                wait = min(max(wait, 2.0), max_retry_after) + 1
                log(f"  HTTP {code} {url[:110]} -> czekam {wait:.0f}s (próba {i+1}/{tries})")
                time.sleep(wait)
                continue
            try:
                body = e.read()
            except Exception:
                body = b""
            return code, body, hd, url
        except (UnicodeError, ValueError) as e:  # błąd deterministyczny - bez ponawiania
            return None, b"", {"error": str(e)}, url
        except Exception as e:  # sieć
            last_err = e
            if isinstance(getattr(e, "reason", None), ssl.SSLCertVerificationError):
                log(f"  BŁĄD certyfikatu TLS {url[:110]}: {e}")
                return None, b"", {"error": f"certyfikat TLS: {e.reason}"}, url
            log(f"  BŁĄD sieci {url[:110]}: {e} (próba {i+1}/{tries})")
            if "timed out" in str(e):
                NET_FAIL[host] = NET_FAIL.get(host, 0) + 1
                if NET_FAIL[host] >= 3:
                    log(f"  host {host} uznany za niedostępny w tym przebiegu")
                    break
            time.sleep(3 * (i + 1))
    if isinstance(last_err, urllib.error.HTTPError):
        return last_err.code, b"", {}, url
    return None, b"", {"error": str(last_err)}, url


def get_html(url, **kw):
    st, body, hd, fu = fetch(url, **kw)
    if st != 200:
        return None, st
    return body.decode("utf-8", "replace"), st


# ---------------------------------------------------------------- tekst
def clean(s):
    if s is None:
        return ""
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<br\s*/?>|</p>|</li>|</h\d>|</td>|</tr>|</div>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s).replace("\u200b", "").replace("\xa0", " ")
    s = re.sub(r"[ \t\r\f\v]+", " ", s)
    s = re.sub(r" ?\n ?", "\n", s)
    s = re.sub(r"\n{2,}", "\n", s)
    return s.strip()


def oneline(s):
    return re.sub(r"\s+", " ", clean(s)).strip()


def slug(s, n=60):
    s = unicodedata.normalize("NFKD", s.replace("ł", "l").replace("Ł", "L"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
    return s[:n].strip("-") or "x"


def safe_id(i):
    return i.replace("/", "_").replace(":", "_")


def ext_of(url, fname=None, ctype=None):
    for cand in (fname or "", urllib.parse.urlsplit(url).path):
        m = re.search(r"\.([A-Za-z0-9]{2,4})$", cand)
        if m and m.group(1).lower() in FILE_EXT:
            return m.group(1).lower()
    if ctype:
        ct = ctype.lower()
        for k, v in (("pdf", "pdf"), ("rtf", "rtf"), ("msword", "doc"),
                     ("wordprocessingml", "docx"), ("opendocument.text", "odt")):
            if k in ct:
                return v
    return None


def fname_from(hd, url):
    cd = hd.get("content-disposition", "")
    m = re.search(r"filename\*=UTF-8''([^;]+)", cd, re.I)
    if m:
        return urllib.parse.unquote(m.group(1)).strip('"')
    m = re.search(r'filename="?([^";]+)"?', cd, re.I)
    if m:
        try:
            return m.group(1).encode("latin-1").decode("utf-8")
        except Exception:
            return m.group(1)
    return urllib.parse.unquote(os.path.basename(urllib.parse.urlsplit(url).path)) or "plik"


def text_of(path, typ):
    try:
        if typ == "pdf":
            r = subprocess.run(["pdftotext", path, "-"], capture_output=True, timeout=180)
            t = r.stdout.decode("utf-8", "replace")
        elif typ in ("docx", "odt", "rtf") and shutil.which("pandoc"):
            r = subprocess.run(["pandoc", "-f", typ, "-t", "plain", "--wrap=none", path],
                               capture_output=True, timeout=180)
            if r.returncode != 0:
                return None
            t = r.stdout.decode("utf-8", "replace")
        else:
            return None
    except Exception:
        return None
    t = re.sub(r"[ \t]+\n", "\n", t)
    t = re.sub(r"\n\s*\n+", "\n\n", t).strip()
    return t or None


# ---------------------------------------------------------------- pobieranie plików
REFUSED = {}


def endpoint_key(url):
    p = urllib.parse.urlsplit(url)
    return p.netloc + "/" + p.path.strip("/").split("/")[0]


class Store:
    def __init__(self, out, zrodlo, persist=True):
        self.out = out
        self.zrodlo = zrodlo
        self.persist = persist
        self.cache = {}  # url -> dict | {"blad":...}
        self.dir = os.path.join(out, "pliki", zrodlo)
        os.makedirs(self.dir, exist_ok=True)

    def get(self, url, entry_id, nazwa_hint=None, headers=None, tries=4):
        if url in self.cache:
            return self.cache[url]
        ep = endpoint_key(url)
        if REFUSED.get(ep, 0) >= 3:
            res = {"blad": "HTTP 429 (serwis odmawia; endpoint pominięty po 3 kolejnych odmowach)"}
            self.cache[url] = res
            return res
        st, body, hd, fu = fetch(url, headers=headers, tries=tries)
        if st == 429:
            REFUSED[ep] = REFUSED.get(ep, 0) + 1
        elif st == 200:
            REFUSED[ep] = 0
        if st != 200 or not body:
            res = {"blad": f"HTTP {st}" if st else f"sieć: {hd.get('error')}"}
            self.cache[url] = res
            return res
        ctype = hd.get("content-type", "")
        if "text/html" in ctype.lower() and not body[:5] == b"%PDF-":
            res = {"blad": "zwrócono HTML zamiast pliku"}
            self.cache[url] = res
            return res
        nazwa = fname_from(hd, fu) if hd.get("content-disposition") else (
            urllib.parse.unquote(os.path.basename(urllib.parse.urlsplit(fu).path)) or nazwa_hint or "plik")
        typ = ext_of(fu, nazwa, ctype) or ("pdf" if body[:5] == b"%PDF-" else "bin")
        if not re.search(r"\.[A-Za-z0-9]{2,4}$", nazwa):
            nazwa = f"{nazwa}.{typ}"
        sha = hashlib.sha256(body).hexdigest()
        stem, ext = os.path.splitext(re.sub(r"[^A-Za-z0-9._-]+", "_", nazwa))
        fn = f"{safe_id(entry_id)[:90]}__{sha[:10]}__{stem[:70]}{ext[:6]}"
        path = os.path.join(self.dir, fn)
        with open(path, "wb") as f:
            f.write(body)
        res = {"url": url, "nazwa": nazwa, "sha256": sha, "rozmiar": len(body), "typ": typ,
               "sciezka": os.path.relpath(path, self.out),
               "last_modified": hd.get("last-modified")}
        self.cache[url] = res
        return res


def finalize(entries, store, out, zrodlo, write_texts=True):
    """Pobiera pliki, liczy odcisk, zapisuje teksty."""
    tdir = os.path.join(out, "teksty")
    os.makedirs(tdir, exist_ok=True)
    for e in entries:
        pliki, bledy = [], []
        for f in e.pop("_pliki", []):
            r = store.get(f["url"], e["id"], f.get("nazwa"), headers=f.get("headers"),
                          tries=f.get("tries", 4))
            if "blad" in r:
                bledy.append({"url": f["url"], "blad": r["blad"]})
            else:
                pliki.append(dict(r))
        e["pliki"] = pliki
        if bledy:
            e["bledy_pobierania"] = bledy
        # kanał "plik", gdy strona wskazuje plik wzoru (nawet jeśli pobranie się nie udało -> bledy_pobierania)
        e["kanal"] = e.get("kanal") or ("plik" if (pliki or bledy) else "elektroniczny")
        e["pobrano"] = TODAY
        e["odcisk"] = hashlib.sha256(json.dumps(
            [e.get("aktualizacja_zrodla"), sorted(p["sha256"] for p in pliki)],
            ensure_ascii=False).encode("utf-8")).hexdigest()
        e["tekst"] = None
        if write_texts and pliki:
            order = {"pdf": 0, "docx": 1, "odt": 2, "rtf": 3}
            for p in sorted(pliki, key=lambda p: order.get(p["typ"], 9)):
                t = text_of(os.path.join(out, p["sciezka"]), p["typ"])
                if t:
                    rel = f"teksty/{safe_id(e['id'])}.txt"
                    with open(os.path.join(out, rel), "w", encoding="utf-8") as fh:
                        fh.write(t + "\n")
                    e["tekst"] = rel
                    break
    return entries


def uniq_ids(entries):
    seen = {}
    for e in entries:
        base = e["id"]
        if base in seen:
            seen[base] += 1
            e["id"] = f"{base}~{seen[base]}"
        else:
            seen[base] = 1
    return entries


# ================================================================ MS
MS_BASE = "https://www.gov.pl"
MS_LIST = "https://www.gov.pl/web/sprawiedliwosc/formularze"
MS_EXTRA = [
    "/web/sprawiedliwosc/pobierz-wniosek-z-obszaru-systemu-krs",
    "/web/sprawiedliwosc/pobierz-wniosek-w-zakresie-dzialalnosci-pozytku-publicznego",
    "/web/sprawiedliwosc/krajowy-rejestr-sadowy4",
    "/web/sprawiedliwosc/pobierz-dane-lub-zloz-wniosek-o-wydanie-dokumentu-z-centralnej-informacji-ksiag-wieczystych",
    "/web/sprawiedliwosc/centralna-informacja-o-zastawach-rejestrowych",
]
MS_FOLLOW = re.compile(r"formularz|wzor|wniosek|wnioski|wnioskow", re.I)

MS_KAT = [
    (r"ksieg|ksiag|centralnej-informacji-kw", "księgi wieczyste"),
    (r"fundacji-rodzinnych", "rejestr fundacji rodzinnych"),
    (r"zastaw|zestaw", "rejestr zastawów"),
    (r"krajowego-rejestru-karnego|krk", "Krajowy Rejestr Karny"),
    (r"krs|krajowego-rejestru-sadowego|rejestr-sadowy|pozytku", "Krajowy Rejestr Sądowy"),
    (r"upadlo|konsumenci", "upadłość"),
    (r"egzekucji|komornik", "egzekucja sądowa"),
    (r"uzasadnien", "postępowanie karne – uzasadnienia"),
    (r"lawnik", "ławnicy"),
    (r"prawa-pomocy", "pomoc prawna w sprawach transgranicznych (UE)"),
    (r"przemoc", "przemoc w rodzinie"),
    (r"opiekuna", "opiekun tymczasowy"),
    (r"pism-procesowych", "postępowanie cywilne"),
    (r"sprawozdania-z-dzialalnosci-fundacji", "fundacje"),
    (r"sprawcow-przestepstw", "rejestr sprawców przestępstw na tle seksualnym"),
    (r"monitora-sadowego", "Monitor Sądowy i Gospodarczy"),
    (r"praw-publicznych|praw-wyborczych|prawa-wybierania", "zawiadomienia o pozbawieniu praw wyborczych"),
    (r"wykazu-inwentarza", "spadki – wykaz inwentarza"),
    (r"europejskiego-nakazu-zaplaty", "europejski nakaz zapłaty"),
]

GENERIC_LABEL = re.compile(r"^(format\s+\w+|j[eę]zyk\s+\w+|pdf|rtf|docx?|odt|plik\s+\w+)$", re.I)


def ms_kat(slugpath, title, symbol):
    if symbol and symbol.startswith("KW-"):
        return "księgi wieczyste"
    if re.search(r"stanie rodzinnym|kosztów sądowych|opłat sądowych", title or "", re.I):
        return "koszty sądowe"
    for pat, k in MS_KAT:
        if re.search(pat, slugpath, re.I):
            return k
    return "inne"


MS_SYM_PATTERNS = [
    (re.compile(r"„\s*([A-Z][A-Z0-9_]*(?:-[A-Z0-9_]+)+)\s*”"), lambda m: m.group(1)),
    (re.compile(r"\b(CI KRS-[A-Z]+)\b"), lambda m: m.group(1)),
    (re.compile(r"\bKRS[ -]([A-Z]{1,2}\d{0,2}(?:[_-]OPP)?)\b"), lambda m: "KRS-" + m.group(1).replace("-OPP", "_OPP")),
    (re.compile(r"\b(KW-[A-Z]+)\b"), lambda m: m.group(1)),
    (re.compile(r"\b(RFR-[A-Z]*\d*)\b"), lambda m: m.group(1)),
    (re.compile(r"\b(RZ-[0-9A-Z]+)\b"), lambda m: m.group(1)),
    (re.compile(r"\bformularz\w*\s+(U[A-ZŁ]{1,2}\d?)\b"), lambda m: m.group(1)),
    (re.compile(r"\b(DW-\d+[A-Z]?)\b"), lambda m: m.group(1)),
    (re.compile(r"\(([A-Z]{2,}[A-Z0-9]*(?:-[A-Z0-9_]+)+)\)"), lambda m: m.group(1)),
    (re.compile(r"^\s*([A-Z]{2,5}(?:-[A-Z0-9_]{1,6})+)\s*$"), lambda m: m.group(1)),
]


def ms_symbol(*texts):
    for t in texts:
        if not t:
            continue
        for rx, f in MS_SYM_PATTERNS:
            m = rx.search(t)
            if m:
                return f(m)
    return None


RX_PODSTAWA = re.compile(r"[^.\n]*(?:rozporządzeni|ustaw[ay] z dnia)[^\n]*?(?:Dz\.\s?U\.[^)\n]*\)?|poz\.\s*\d+\)?)", re.I)


def ms_podstawa(text):
    if not text:
        return None
    m = RX_PODSTAWA.search(text)
    if m:
        return m.group(0).strip(" .-–")
    m = re.search(r"Dz\.\s?U\.\s*\d{4}\s*poz\.\s*\d+", text)
    return m.group(0) if m else None


def ms_article(h):
    i = h.find("<article")
    if i < 0:
        return ""
    j = h.find('class="metrics"', i)
    k = h.find("</article>", i)
    ends = [x for x in (j, k) if x > 0]
    return h[i:min(ends)] if ends else h[i:]


def ms_mod(h):
    m = re.search(r"Ostatnia modyfikacja:</dt>\s*<dd>(\d{2})\.(\d{2})\.(\d{4})", h)
    return f"{m.group(3)}-{m.group(2)}-{m.group(1)}" if m else None


def ms_title(h):
    m = re.search(r'<article[^>]*>\s*<h2>(.*?)</h2>', h, re.S)
    return oneline(m.group(1)) if m else None


FD = re.compile(r'<a class="file-download" href="([^"]+)"[^>]*aria-label="\s*Pobierz plik (.*?)\n\s*Rozmiar:[^"]*?Format:\s*(\w+)"[^>]*>(.*?)</a>', re.S)
FILELINK = re.compile(r'<a [^>]*href="([^"]+\.(?:pdf|rtf|docx?|odt))"[^>]*>(.*?)</a>', re.S | re.I)


def ms_parse_page(url, h):
    """Zwraca listę wpisów (bez plików pobranych) dla strony gov.pl MS."""
    slugpath = urllib.parse.urlsplit(url).path
    art = ms_article(h)
    page_title = ms_title(h)
    mod = ms_mod(h)
    page_text = clean(art)
    page_podst = ms_podstawa(page_text)
    entries = []

    def add(title, symbol, files, kontekst=None, podst=None):
        title = (title or "").strip()
        if not files:
            return
        entries.append({
            "_symbol": symbol, "tytul": title, "kontekst": kontekst,
            "strona_url": url, "strona_tytul": page_title, "aktualizacja_zrodla": mod,
            "podstawa_prawna": podst or page_podst, "_slugpath": slugpath,
            "_pliki": files,
        })

    # (1) tabele z linkami do plików (arch-bip); obsługa wierszy rozbitych przez rowspan
    def table(m):
        tab = m.group(0)
        if not FILELINK.search(tab):
            return tab
        pending = None
        for row in re.findall(r"<tr[^>]*>(.*?)</tr>", tab, re.S):
            tds = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)
            links = FILELINK.findall(row)
            txt_cells = [oneline(t) for t in tds if not FILELINK.search(t)]
            txt_cells = [t for t in txt_cells if t]
            if not links:
                if txt_cells:
                    pending = txt_cells
                continue
            cells = txt_cells or (pending or [])
            if not txt_cells and pending is None:
                cells = []
            sym_cell = cells[0] if cells else ""
            title = cells[1] if len(cells) > 1 else sym_cell
            sym = ms_symbol(sym_cell, title)
            files = [{"url": urllib.parse.urljoin(url, html.unescape(u)), "etykieta": oneline(t)} for u, t in links]
            add(title, sym, files, kontekst=sym_cell if sym_cell != title else None)
            pending = None
        return ""
    art2 = re.sub(r"<table.*?</table>", table, art, flags=re.S)
    # usuń tytuł strony, lead i daty
    art2 = re.sub(r"^<article[^>]*>\s*<h2>.*?</h2>", "", art2, flags=re.S)
    art2 = re.sub(r'<p class="intro">.*?</p>', "", art2, flags=re.S)

    # (2) linki "SYMBOL - opis" w akapitach (np. KRS-W-OPP - Działalność pożytku publicznego)
    def inline(m):
        sym = ms_symbol(oneline(m.group(2)))
        if not sym:
            return m.group(0)
        title = oneline(m.group(3)).strip(" -–")
        add(title or sym, sym, [{"url": urllib.parse.urljoin(url, html.unescape(m.group(1))), "etykieta": oneline(m.group(2))}])
        return ""
    art2 = re.sub(r'<a [^>]*href="([^"]+\.(?:pdf|rtf|docx?|odt))"[^>]*>\s*(?:<strong>)?\s*([A-Z][A-Za-z0-9 _-]{1,24}?)\s*(?:</strong>)?\s*</a>'
                  r'((?:\s|&nbsp;|<br\s*/?>|-|&ndash;|–)*[^<]{3,300})', inline, art2, flags=re.S | re.I)

    # (3) sekwencja: tekst kontekstu / pliki file-download / zwykłe linki do plików
    tokens = []
    pos = 0
    rx = re.compile(FD.pattern + "|" + FILELINK.pattern, re.S | re.I)
    for m in rx.finditer(art2):
        tokens.append(("t", art2[pos:m.start()]))
        if m.group(1):
            lab = oneline(m.group(2))
            tokens.append(("f", {"url": urllib.parse.urljoin(MS_BASE, m.group(1)), "etykieta": lab,
                                 "fmt": m.group(3).lower()}))
        else:
            lab = oneline(m.group(6))
            tokens.append(("f", {"url": urllib.parse.urljoin(url, html.unescape(m.group(5))), "etykieta": lab}))
        pos = m.end()
    groups = []  # [kontekst, [files]]
    for kind, v in tokens:
        if kind == "t":
            t = clean(v)
            t = re.sub(r"(?m)^\s*(Materiały|\d{2}\.\d{2}\.\d{4}|\(format \w+\))\s*$", "", t)
            t = re.sub(r"\n+", "\n", t).strip()
            if t:
                if groups and not groups[-1][1]:
                    groups[-1][0] += "\n" + t
                else:
                    groups.append([t, []])
            continue
        if not groups:
            groups.append(["", []])
        groups[-1][1].append(v)
    for ctx, files in groups:
        if not files:
            continue
        lines = [l.strip() for l in ctx.split("\n") if l.strip()]
        intro = [l for l in lines if re.search(r"rozporządzeni|Dz\.\s?U\.", l, re.I) and len(l) > 60]
        tlines = [l for l in lines if l not in intro]
        ctx_sym = ms_symbol(*tlines) if tlines else None
        # tytuł: linia z symbolem (+ następna, gdy linia z symbolem jest krótka); inaczej cały kontekst
        ctx_title = ""
        if ctx_sym:
            for k, l in enumerate(tlines):
                if ms_symbol(l) == ctx_sym:
                    ctx_title = l
                    if len(l) < 45 and k + 1 < len(tlines):
                        ctx_title += " " + tlines[k + 1]
                    break
        if not ctx_title:
            ctx_title = " ".join(tlines).strip()[:400]
        podst = ms_podstawa("\n".join(intro)) if intro else None

        def norm(l):
            l = re.sub(r"\s*\((?:format\s+)?(?:pdf|rtf|docx?|odt)\)\s*$", "", l, flags=re.I)
            return l.strip().lower()
        labels = []
        for f in files:
            n = norm(f["etykieta"])
            if n not in labels:
                labels.append(n)
        all_generic = all(GENERIC_LABEL.match(l) for l in labels)
        lab_syms = [ms_symbol(f["etykieta"]) for f in files]
        short_with_sym = bool(ctx_sym) and set(lab_syms) <= {ctx_sym, None} and (
            all(len(l) <= 45 for l in labels) or all(x == ctx_sym for x in lab_syms))
        if all_generic or len(labels) == 1 or short_with_sym:
            lab0 = files[0]["etykieta"]
            if ctx_title:
                title = ctx_title
            else:
                title = lab0
            sym = ms_symbol(lab0) if len(labels) == 1 else None
            sym = sym or ctx_sym
            add(title, sym, files, kontekst=ctx if ctx and ctx != title else None,
                podst=podst or ms_podstawa(lab0))
        else:
            for l in labels:
                fs = [f for f in files if norm(f["etykieta"]) == l]
                lab = fs[0]["etykieta"]
                sym = ms_symbol(lab)
                add(lab, sym, fs, kontekst=ctx or None, podst=podst or ms_podstawa(lab))
    # strony bez plików, ale z odesłaniem do usługi elektronicznej
    if not entries:
        ext = re.findall(r'href="(https?://(?:[a-z0-9-]+\.)*ms\.gov\.pl[^"]*)"', art)
        ext = [u for u in dict.fromkeys(ext) if not re.search(r"\.(pdf|rtf|docx?|odt)$", u, re.I)]
        svc = [u for u in ext if re.search(r"ekrs|prs\.ms|rps\.ms|ekw\.ms|krz\.ms|ekrk|e-krk|przegladarka|ems\.ms", u, re.I)]
        if svc:
            entries.append({
                "_symbol": None, "tytul": page_title, "kontekst": None, "strona_url": url,
                "strona_tytul": page_title, "aktualizacja_zrodla": mod, "podstawa_prawna": page_podst,
                "_slugpath": slugpath, "_pliki": [], "kanal": "elektroniczny", "uslugi_online": svc,
            })
    return entries


def rodzaj_of(title, url=""):
    t = (title or "").lower()
    if re.match(r"\s*(rozporządzenie|ustawa|obwieszczenie|dz\.\s?u\.|uchwała|komunikat|zarządzenie|regulamin)", t):
        return "akt prawny"
    if re.match(r"\s*(poradnik|instrukcj|podręcznik|ulotka|wykaz|przewodnik|informacj[ae]\b|broszur|pobierz informacj)", t):
        return "informacja/instrukcja"
    if re.search(r"poradnik|podręcznik|ulotka|przewodnik|instrukcj", t) and not re.match(r"\s*(wzór|formularz|wniosek)", t):
        return "informacja/instrukcja"
    return "wzór/formularz"


def crawl_ms(out, store):
    pages = []
    p = 1
    while True:
        h, st = get_html(f"{MS_LIST}?page={p}&size=10")
        if not h:
            log(f"MS: lista strona {p} HTTP {st}")
            break
        found = re.findall(r'<div class="title">\s*<a href="(/web/sprawiedliwosc/[^"]+)"', h)
        if not found:
            break
        pages += found
        p += 1
        if p > 30:
            break
    pages += MS_EXTRA
    seen, queue, entries = set(), list(dict.fromkeys(pages)), []
    depth = {u: 0 for u in queue}
    while queue:
        path = queue.pop(0)
        if path in seen:
            continue
        seen.add(path)
        url = MS_BASE + path
        h, st = get_html(url)
        if not h:
            log(f"MS: {url} HTTP {st}")
            continue
        es = ms_parse_page(url, h)
        log(f"MS: {path} -> {len(es)} wpisów")
        entries += es
        if depth[path] < 1:
            for l in re.findall(r'href="(?:https://www\.gov\.pl)?(/web/sprawiedliwosc/[^"#?]+)"', ms_article(h)):
                if l not in seen and l not in depth and MS_FOLLOW.search(l):
                    depth[l] = depth[path] + 1
                    queue.append(l)
    # deduplikacja: wpis, którego wszystkie pliki występują już we wcześniejszym wpisie -> scalenie
    kept, url_owner = [], {}
    for e in entries:
        urls = [f["url"] for f in e["_pliki"]]
        owners = [url_owner.get(u) for u in urls]
        if urls and all(o is not None for o in owners) and all(o is owners[0] for o in owners):
            k = owners[0]
            k.setdefault("takze_na_stronach", [])
            if e["strona_url"] not in k["takze_na_stronach"] and e["strona_url"] != k["strona_url"]:
                k["takze_na_stronach"].append(e["strona_url"])
            continue
        kept.append(e)
        for u in urls:
            url_owner.setdefault(u, e)
    entries = kept
    out_entries = []
    for e in entries:
        sym = e.pop("_symbol")
        sp = e.pop("_slugpath")
        base = sym if sym else slug(e["tytul"] or "bez-tytulu")
        e2 = {
            "id": f"MS:{base}", "zrodlo": "MS", "wydawca": WYDAWCA["MS"], "symbol": sym,
            "tytul": e["tytul"], "kategoria": ms_kat(sp, e["tytul"], sym),
            "rodzaj": "usługa elektroniczna" if e.get("kanal") == "elektroniczny" else rodzaj_of(e["tytul"]),
            "strona_url": e["strona_url"], "strona_tytul": e["strona_tytul"],
            "aktualizacja_zrodla": e["aktualizacja_zrodla"], "podstawa_prawna": e["podstawa_prawna"],
        }
        if e.get("kontekst"):
            e2["kontekst"] = e["kontekst"][:1500]
        if e.get("takze_na_stronach"):
            e2["takze_na_stronach"] = e["takze_na_stronach"]
        if e.get("kanal"):
            e2["kanal"] = e["kanal"]
            e2["uslugi_online"] = e.get("uslugi_online")
        e2["_pliki"] = [{"url": f["url"]} for f in e["_pliki"]]
        e2["etykiety_plikow"] = [f["etykieta"] for f in e["_pliki"]]
        out_entries.append(e2)
    # kolizje id w obrębie strony (wpisy bez symbolu) -> dłuższy slug tytułu
    cnt = {}
    for e in out_entries:
        cnt[(e["id"], e["strona_url"])] = cnt.get((e["id"], e["strona_url"]), 0) + 1
    for e in out_entries:
        if not e["symbol"] and cnt[(e["id"], e["strona_url"])] > 1:
            e["id"] = "MS:" + slug(e["tytul"] or "bez-tytulu", 160)
    # kolizje id: ten sam symbol na różnych stronach -> sufiks ze strony
    cnt = {}
    for e in out_entries:
        cnt[e["id"]] = cnt.get(e["id"], 0) + 1
    for e in out_entries:
        if cnt[e["id"]] > 1:
            e["id"] = e["id"] + "@" + slug(urllib.parse.urlsplit(e["strona_url"]).path.rsplit("/", 1)[-1], 28)
    uniq_ids(out_entries)
    return finalize(out_entries, store, out, "MS")


# ================================================================ BIZNES
BZ = "https://www.biznes.gov.pl"
BZ_SYM = re.compile(r"\b(CEIDG-[0-9A-Z]+|NIP-\d+[A-Z]?|VAT-[0-9A-Z]+|ZUS[ -][A-Z]{2,5}|ZAP-3|PIT-[0-9A-Z]+|CIT-[0-9A-Z/]+|"
                    r"RG-[0-9A-Z]+|KRS-[A-Z0-9]+|ORD-[A-Z0-9]+|PPS-1|UPL-1P?|AKC-[A-Z0-9]+|IFT-[0-9A-Z]+|PCC-\d+|"
                    r"SD-Z2|CUK-[A-Z0-9]+|ZAW-[A-Z]+|PEL|INF-\d+|BDO-?\w*|SG-\d+)\b")
# pomijane: pomoc techniczna portalu oraz teksty aktów prawnych (zbierane osobno z ELI/ISAP)
BZ_SKIP_FILE = re.compile(r"akademia\.biznes\.gov\.pl/images/BIZGOV_|isap\.sejm\.gov\.pl|eur-lex\.europa\.eu|dziennikustaw\.gov\.pl|monitorpolski\.gov\.pl", re.I)


def bz_categories():
    h, st = get_html(BZ + "/pl/portal/0534")
    if not h:
        return []
    return [(c, oneline(t)) for c, t in re.findall(r'class="tile-title"\s*href="(\d+)">\s*(.*?)\s*</a>', h, re.S)]


def bz_services(cat):
    h, st = get_html(f"{BZ}/pl/portal/api/category-service-descriptions?categoryId={cat}&maxPage=500",
                     headers={"Accept": "application/vnd.api+json"})
    if not h:
        log(f"BIZNES: kategoria {cat} HTTP {st}")
        return None
    return [(u, oneline(t)) for u, t in re.findall(r'<a href="(/pl/portal/[^"]+)" class="title">\s*(.*?)\s*</a>', h, re.S)]


def bz_parse_service(url, h):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)
    title = oneline(m.group(1)) if m else None
    i = h.find('id="maincontent"')
    j = h.find("Jak oceniasz tę stronę", i if i > 0 else 0)
    main = h[i:j] if i > 0 and j > 0 else h
    podst = None
    pm = re.search(r'<h2 class="divider">Podstawa prawna.*?</h2>(.*?)(?:<h2 |Instytucja odpowiedzialna|$)', main, re.S)
    if pm:
        items = [oneline(x) for x in re.findall(r"<li[^>]*>(.*?)</li>", pm.group(1), re.S)]
        items = [x for x in items if x]
        podst = "; ".join(items) if items else (oneline(pm.group(1))[:1000] or None)
    inst = None
    im = re.search(r"Instytucja odpowiedzialna:\s*(?:<[^>]+>\s*)*([^<]+)", main, re.S)
    if im:
        inst = oneline(im.group(1)) or None
    files, online = [], []
    for m in re.finditer(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', main, re.S):
        u = html.unescape(m.group(1)).strip()
        u = urllib.parse.urljoin(BZ, u)
        t = oneline(m.group(2))
        t = re.sub(r"\(Otwarcie okna w nowej karcie\)", "", t)
        # portal niekiedy zwraca nieprzetłumaczony klucz i18n zamiast "(Otwarcie okna w nowej karcie)"
        t = re.sub(r"\(\s*static\.smc\.[^)]*\)", "", t).strip()
        while True:  # etykiety bywają w postaci "... PDF PDF" albo "... (pdf) PDF"
            t2 = re.sub(r"\s*(?:format\s+)?\(?(PDF|DOCX?|RTF|ODT|XLSX?|ZIP|XML)\)?\s*$", "", t, flags=re.I).strip()
            if t2 == t:
                break
            t = t2
        path = urllib.parse.urlsplit(u).path
        if re.search(r"\.(" + "|".join(FILE_EXT) + r")$", path, re.I) or "pliki.biznes.gov.pl" in u:
            if BZ_SKIP_FILE.search(u):
                continue
            files.append({"url": u, "etykieta": t})
        elif "/pl/e-uslugi/" in u and "00_9998_00" not in u:
            online.append(u)
    return title, podst, inst, files, list(dict.fromkeys(online))


def crawl_biznes(out, store, limit=None):
    cats = bz_categories()
    log(f"BIZNES: {len(cats)} kategorii")
    svc = {}  # url -> (tytul, [kategorie])
    for c, cname in cats:
        lst = bz_services(c)
        if lst is None:
            continue
        log(f"BIZNES: kategoria {c} {cname}: {len(lst)} usług")
        for u, t in lst:
            svc.setdefault(u, [t, []])[1].append(cname)
    items = sorted(svc.items())
    if limit:
        items = items[:limit]
    entries, bez = [], 0
    with ThreadPoolExecutor(max_workers=2) as ex:
        pages = list(ex.map(lambda it: get_html(BZ + it[0]), items))
    for n, ((path, (lt, kats)), (h, st)) in enumerate(zip(items, pages), 1):
        url = BZ + path
        if not h:
            log(f"BIZNES: {url} HTTP {st}")
            continue
        title, podst, inst, files, online = bz_parse_service(url, h)
        title = title or lt
        sid = path.rsplit("/", 1)[-1]
        if n % 50 == 0:
            log(f"BIZNES: {n}/{len(items)} usług")
        base = {
            "zrodlo": "BIZNES", "wydawca": WYDAWCA["BIZNES"], "kategoria": kats[0],
            "kategorie": kats, "strona_url": url, "strona_tytul": title, "aktualizacja_zrodla": None,
            "podstawa_prawna": podst, "instytucja_odpowiedzialna": inst,
            "uslugi_online": online or None,
        }
        if files:
            groups = {}
            for f in files:
                stem = os.path.splitext(os.path.basename(urllib.parse.urlsplit(f["url"]).path))[0]
                key = (f["etykieta"] or stem).strip().lower()
                groups.setdefault(key, []).append(f)
            for key, fs in groups.items():
                lab = fs[0]["etykieta"] or os.path.basename(urllib.parse.urlsplit(fs[0]["url"]).path)
                m = BZ_SYM.search(lab) or BZ_SYM.search(os.path.basename(fs[0]["url"]))
                sym = m.group(1) if m else None
                e = dict(base)
                rodz = rodzaj_of(lab)
                suf = "" if rodz == "wzór/formularz" else ":info"
                e.update({"id": f"BIZNES:{sid}:{sym or slug(lab, 50)}{suf}", "symbol": sym, "tytul": lab,
                          "rodzaj": rodz, "etykiety_plikow": [f["etykieta"] for f in fs],
                          "_pliki": [{"url": f["url"]} for f in fs]})
                entries.append(e)
        elif online:
            e = dict(base)
            e.update({"id": f"BIZNES:{sid}", "symbol": None, "tytul": title, "rodzaj": "usługa elektroniczna",
                      "kanal": "elektroniczny", "_pliki": []})
            entries.append(e)
        else:
            bez += 1
    log(f"BIZNES: usług bez pliku i bez e-usługi biznes.gov.pl: {bez}")
    uniq_ids(entries)
    return finalize(entries, store, out, "BIZNES")


# ================================================================ EJUSTICE
EJ = "https://e-justice.europa.eu"
EJ_HUB = EJ + "/topics/taking-legal-action/online-forms_pl"
RX_AKT = re.compile(r"Rozporządzeni\w*\s+(?:Parlamentu Europejskiego i Rady\s+|Rady\s+|Komisji\s+)?"
                    r"\((?:WE|UE|EWG|EU)\)\s*(?:nr\s*)?\d+/\d+"
                    r"|Dyrektyw\w*\s+(?:Parlamentu Europejskiego i Rady\s+|Rady\s+)?(?:\d+/\d+/(?:WE|UE|EWG)|\((?:WE|UE)\)\s*\d+/\d+)", re.I)


def ej_main(h):
    i = h.find("<main")
    j = h.find("</main>", i)
    return h[i:j] if i >= 0 else h


def ej_parse(url, h):
    main = ej_main(h)
    m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)
    page_title = oneline(m.group(1)) if m else None
    txt = oneline(main)
    akt = None
    # preferuj akt podany jako tekst linku (zwykle akt podstawowy), potem pierwszy w treści
    for a_href, a_txt in re.findall(r'<a [^>]*href="([^"]*)"[^>]*>(.*?)</a>', main.split("<details", 1)[0], re.S):
        if "eur-lex.europa.eu" in a_href:
            t = re.split(r"\s+z dnia\s", oneline(a_txt))[0].strip()
            if re.search(r"rozporządzeni|dyrektyw|decyzj", t, re.I) and re.search(r"\d+/\d+", t):
                akt = t
                break
    if not akt:
        ma = RX_AKT.search(txt)
        if ma:
            akt = ma.group(0)
    entries = []
    fam = slug(urllib.parse.urlsplit(url).path.rsplit("/", 1)[-1].replace("_pl", ""), 40)
    for d in re.finditer(r"<details[^>]*>\s*<summary[^>]*>(.*?)<span.*?</summary>(.*?)</details>", main, re.S):
        title = oneline(d.group(1))
        body = d.group(2)
        fm = re.search(r'href="/form/([a-z0-9_-]+)_pl"', body)
        fo = re.search(r'<a href="([^"#]+)"[^>]*>\s*Wypełnij formularz online', body)
        bm = re.search(r'href="(/download-blank-pdf/[^"]+)"', body)
        static = re.findall(r'href="([^"]+\.pdf[^"]*)"', body)
        code = None
        if fm:
            code = fm.group(1).upper()
        elif bm:
            code = re.search(r"/download-blank-pdf/([a-z0-9_]+?)_pl", bm.group(1)).group(1).upper().replace("_", "-")
        files = []
        if bm:
            files.append({"url": EJ + html.unescape(bm.group(1)), "tries": 2})
        for s in static:
            files.append({"url": urllib.parse.urljoin(EJ, html.unescape(s))})
        if not (fm or files):
            continue
        entries.append({
            "id": f"EJUSTICE:{code or fam + ':' + slug(title, 40)}", "zrodlo": "EJUSTICE",
            "wydawca": WYDAWCA["EJUSTICE"], "symbol": code, "tytul": title, "kategoria": page_title,
            "rodzaj": "wzór/formularz", "strona_url": url, "strona_tytul": page_title,
            "aktualizacja_zrodla": None, "podstawa_prawna": akt, "akt_ue": akt, "jezyk": "pl",
            "formularz_online": (EJ + "/form/" + fm.group(1) + "_pl") if fm else (
                urllib.parse.urljoin(EJ, html.unescape(fo.group(1))) if fo else None),
            "_pliki": files,
        })
    # formularze generowane wyłącznie skryptem (np. wielojęzyczne formularze do dokumentów urzędowych, rozp. 2016/1191)
    for m in re.finditer(r'<div class="pd-title">\s*<span>(.*?)</span>(.*?)(?=<div class="pd-title">|$)', main, re.S):
        if "ejp-pd-download" not in m.group(2)[:3000]:
            continue
        title = oneline(m.group(1))
        rm = re.search(r"ZAŁĄCZNIK\s+([IVXL]+)", title)
        code = f"PD-{rm.group(1)}" if rm else None
        entries.append({
            "id": f"EJUSTICE:{code or fam + ':' + slug(title, 40)}", "zrodlo": "EJUSTICE",
            "wydawca": WYDAWCA["EJUSTICE"], "symbol": code, "tytul": title, "kategoria": page_title,
            "rodzaj": "wzór/formularz", "strona_url": url, "strona_tytul": page_title,
            "aktualizacja_zrodla": None, "podstawa_prawna": akt, "akt_ue": akt, "jezyk": "pl",
            "kanal": "elektroniczny",
            "uwaga": "PDF generowany skryptem (JS) po wyborze państwa i języków; brak statycznego pliku do pobrania; "
                     "strona podaje, że formularze są przeznaczone wyłącznie dla upoważnionych organów krajowych",
            "_pliki": [],
        })
    # powiązane dokumenty (przewodniki, statyczne PDF) poza akordeonami
    rest = re.sub(r"<details.*?</details>", "", main, flags=re.S)
    for u, t in re.findall(r'<a [^>]*href="([^"]*/sites/default/files/[^"]+\.pdf[^"]*)"[^>]*>(.*?)</a>', rest, re.S):
        t = oneline(t)
        t2 = re.sub(r"\s*\(\s*\d+\s*k?b\s*\)\s*$", "", t, flags=re.I)
        entries.append({
            "id": f"EJUSTICE:{fam}:{slug(t2, 50)}", "zrodlo": "EJUSTICE", "wydawca": WYDAWCA["EJUSTICE"],
            "symbol": None, "tytul": t2, "kategoria": page_title, "rodzaj": rodzaj_of(t2) if not re.search(r"przewodnik", t2, re.I) else "informacja/instrukcja",
            "strona_url": url, "strona_tytul": page_title, "aktualizacja_zrodla": None,
            "podstawa_prawna": akt, "akt_ue": akt, "jezyk": "pl" if re.search(r"_pl\.pdf|[-_]PL[._]", u) else None,
            "_pliki": [{"url": urllib.parse.urljoin(EJ, html.unescape(u))}],
        })
    return page_title, entries


def crawl_ejustice(out, store):
    h, st = get_html(EJ_HUB)
    if not h:
        log(f"EJUSTICE: hub HTTP {st}")
        return []
    subs = re.findall(r'href="((?:https://e-justice\.europa\.eu)?/topics/taking-legal-action/online-forms/[^"#?]+_pl)', h)
    subs = [s if s.startswith("http") else EJ + s for s in dict.fromkeys(subs)]
    subs = [s for s in subs if "start-wizard" not in s]
    log(f"EJUSTICE: {len(subs)} podstron formularzy")
    entries = []
    for u in subs:
        hh, st = get_html(u)
        if not hh:
            log(f"EJUSTICE: {u} HTTP {st}")
            continue
        pt, es = ej_parse(u, hh)
        log(f"EJUSTICE: {u.rsplit('/',1)[-1]} -> {len(es)} wpisów ({pt})")
        entries += es
    uniq_ids(entries)
    for e in entries:
        if e.get("formularz_online"):
            e["kanal_dodatkowy"] = "elektroniczny (formularz dynamiczny on-line)"
    res = finalize(entries, store, out, "EJUSTICE")
    for e in res:
        # brak pobranego PDF -> dostępny tylko formularz dynamiczny / generator PDF na portalu
        if not e["pliki"]:
            e["kanal"] = "elektroniczny"
    return res


# ================================================================ main / sprawdz
CRAWLERS = {"MS": crawl_ms, "BIZNES": crawl_biznes, "EJUSTICE": crawl_ejustice}


def run_source(z, out, persist=True):
    store = Store(out, z, persist)
    return CRAWLERS[z](out, store)


def sprawdz(rejestr, raport=None):
    with open(rejestr, encoding="utf-8") as f:
        old = json.load(f)
    if not old:
        print("Pusty rejestr.")
        return 0
    z = old[0]["zrodlo"]
    tmp = tempfile.mkdtemp(prefix=f"sprawdz_{z}_")
    try:
        new = run_source(z, tmp, persist=False)
    finally:
        pass
    o = {e["id"]: e for e in old}
    n = {e["id"]: e for e in new}
    wyn = []
    for i, e in o.items():
        if i not in n:
            wyn.append({"id": i, "status": "USUNIĘTY", "tytul": e.get("tytul")})
            continue
        ne = n[i]
        if ne["odcisk"] == e["odcisk"]:
            wyn.append({"id": i, "status": "BEZ_ZMIAN"})
            continue
        if ne.get("bledy_pobierania") and not e.get("bledy_pobierania"):
            wyn.append({"id": i, "status": "BLAD_POBIERANIA", "bledy": ne["bledy_pobierania"]})
            continue
        det = {}
        if ne.get("aktualizacja_zrodla") != e.get("aktualizacja_zrodla"):
            det["aktualizacja_zrodla"] = [e.get("aktualizacja_zrodla"), ne.get("aktualizacja_zrodla")]
        os_ = {p["sha256"] for p in e.get("pliki", [])}
        ns_ = {p["sha256"] for p in ne.get("pliki", [])}
        if os_ != ns_:
            det["pliki_usuniete"] = [p["url"] for p in e.get("pliki", []) if p["sha256"] not in ns_]
            det["pliki_nowe"] = [p["url"] for p in ne.get("pliki", []) if p["sha256"] not in os_]
        wyn.append({"id": i, "status": "ZMIENIONY", "tytul": e.get("tytul"), "szczegoly": det})
    for i, e in n.items():
        if i not in o:
            wyn.append({"id": i, "status": "NOWY", "tytul": e.get("tytul"), "strona_url": e.get("strona_url")})
    shutil.rmtree(tmp, ignore_errors=True)
    stat = {}
    for w in wyn:
        stat[w["status"]] = stat.get(w["status"], 0) + 1
    print(f"Sprawdzenie {rejestr} ({z}), {TODAY}: " + ", ".join(f"{k}={v}" for k, v in sorted(stat.items())))
    for w in wyn:
        if w["status"] != "BEZ_ZMIAN":
            print(json.dumps(w, ensure_ascii=False))
    if raport:
        with open(raport, "w", encoding="utf-8") as f:
            json.dump({"rejestr": rejestr, "data": TODAY, "statystyka": stat, "wyniki": wyn}, f,
                      ensure_ascii=False, indent=1)
    return 0


def odtworz_teksty(rejestr):
    """Odtwarza teksty/<id>.txt z plików zapisanych w kolekcji (np. po wyczyszczeniu katalogu teksty/)."""
    out = os.path.dirname(os.path.abspath(rejestr))
    with open(rejestr, encoding="utf-8") as f:
        reg = json.load(f)
    os.makedirs(os.path.join(out, "teksty"), exist_ok=True)
    n = 0
    order = {"pdf": 0, "docx": 1, "odt": 2, "rtf": 3}
    for e in reg:
        e["tekst"] = None
        for p in sorted(e.get("pliki", []), key=lambda p: order.get(p["typ"], 9)):
            path = os.path.join(out, p["sciezka"])
            if not os.path.exists(path):
                continue
            t = text_of(path, p["typ"])
            if t:
                rel = f"teksty/{safe_id(e['id'])}.txt"
                with open(os.path.join(out, rel), "w", encoding="utf-8") as fh:
                    fh.write(t + "\n")
                e["tekst"] = rel
                n += 1
                break
    with open(rejestr, "w", encoding="utf-8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=1)
    print(f"{rejestr}: odtworzono {n} tekstów")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zrodla", default="MS,BIZNES,EJUSTICE")
    ap.add_argument("--out", default=os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument("--sprawdz")
    ap.add_argument("--odtworz-teksty", dest="odtworz")
    ap.add_argument("--raport")
    ap.add_argument("--limit", type=int, help="(test) limit usług BIZNES")
    a = ap.parse_args()
    if a.sprawdz:
        sys.exit(sprawdz(a.sprawdz, a.raport))
    if a.odtworz:
        sys.exit(odtworz_teksty(a.odtworz))
    for z in [s.strip().upper() for s in a.zrodla.split(",") if s.strip()]:
        if z == "BIZNES" and a.limit:
            res = crawl_biznes(a.out, Store(a.out, z), limit=a.limit)
        else:
            res = run_source(z, a.out)
        for e in res:
            e.pop("_pliki", None)
        with open(os.path.join(a.out, f"{z}.json"), "w", encoding="utf-8") as f:
            json.dump(res, f, ensure_ascii=False, indent=1)
        log(f"{z}: zapisano {len(res)} wpisów")
    with open(os.path.join(a.out, "crawl.log"), "a", encoding="utf-8") as f:
        f.write(f"=== {dt.datetime.now().isoformat()}\n" + "\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
