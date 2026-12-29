#!/usr/bin/env python3
"""T59 — kontrola treści modułów DR z brzmieniem przepisu w ELI (METODYKA-MODULY-DR W-9).

Monitoring nowelizacji (W-2…W-8) nie widzi błędu, który był w module od początku. Ta kontrola bierze
z wiersza modułu powołany artykuł oraz wartości (termin, procent, kwota) i skutek prawny („z mocy prawa”,
„wygasa”, „nieważny”…) i sprawdza, czy występują w tekście tego artykułu w ELI (t.j. i nowelizacje po nim).

  --sprawdz-eli [--skill dr-XX ...] [pliki]   (ELI) znaleziska; --zapisz aktualizuje rejestr
  --sprawdz                                   (offline, regresja T59) spójność rejestru

Znaleziska (do odczytu przepisu, nie automatycznej poprawki):
  WARTOSC_SPOZA_PRZEPISU   termin/procent/kwota nie występuje w żadnym artykule powołanym w wierszu
  SKUTEK_SPOZA_PRZEPISU    skutek prawny nie występuje w powołanym artykule
  UCHYLONA_JEDNOSTKA       jednostka (także pkt) uchylona, a wiersz o uchyleniu nie mówi
  ZGUBIONY_INDEKS          „art. 183c” zamiast art. 18³ᶜ: akt nie ma takiego numeru, ma go z indeksem górnym

Decyzja po odczycie: `--potwierdz PLIK --zapisz` → rejestr `references/KONTROLA-TRESCI.json`, pole `decyzje`
(klucz = skrót wiersza, akt i artykuł). Zmiana wiersza, tekstu jednolitego albo brzmienia artykułu unieważnia decyzję — wiersz wraca do odczytu.
Zgodność wartości nie dowodzi, że moduł poprawnie opisuje przesłanki: poziom `odczyt` w rejestrze ma tylko
artykuł przeczytany w całości, poziom `mechaniczna` — porównany skryptem. `odczyt`: data, sha modułu po odczycie,
akty z artykułami, inne źródła, pozycje nieodczytane; `--sprawdz` podaje liczbę modułów z odczytem.
Kod wyjścia: 0 brak, 1 znaleziska/FAIL, 2 błąd ELI.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html as htmllib
import json
import re
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_uchylone import (ART_RE, HTML_ID_RE, LOWER_WORDS, PAIR_RE, REF_RE, STOP,  # noqa: E402
                            canon_art, eli_html, eli_text, header_acts, html_units, monitored_acts, repealed_split,
                            undeclared_acts)

REJESTR = Path("audyt-systemu-v4/references/KONTROLA-TRESCI.json")

# --- wartości -------------------------------------------------------------------------------------
LICZEBNIKI = {
    1: "jeden jedna jedno jednego jednej jednym", 2: "dwa dwie dwóch dwu", 3: "trzy trzech", 4: "cztery czterech",
    5: "pięć pięciu", 6: "sześć sześciu", 7: "siedem siedmiu", 8: "osiem ośmiu", 9: "dziewięć dziewięciu",
    10: "dziesięć dziesięciu", 12: "dwanaście dwunastu", 14: "czternaście czternastu", 15: "piętnaście piętnastu",
    18: "osiemnaście osiemnastu", 20: "dwadzieścia dwudziestu", 30: "trzydzieści trzydziestu", 40: "czterdziestu", 50: "pięćdziesięciu",
    60: "sześćdziesięciu", 70: "siedemdziesięciu", 90: "dziewięćdziesięciu", 100: "stu",
}
SLOWA = {w: n for n, forms in LICZEBNIKI.items() for w in forms.split()}
SLOWA |= {"dwudziestu jeden": 21, "dwadzieścia cztery": 24, "dwudziestu czterech": 24, "dwadzieścia pięć": 25, "dwudziestu pięciu": 25}
PREFIKSY = {"jedno": 1, "dwu": 2, "trzy": 3, "cztero": 4, "pięcio": 5, "sześcio": 6, "siedmio": 7, "ośmio": 8, "dziesięcio": 10,
            "dwunasto": 12, "czternasto": 14, "trzydziesto": 30}
JEDN = {"h": r"godz(?:in\w*|\.)", "d": r"dni(?:a|ach|om|ami)?\b|dzień|dniow\w*|dnia", "w": r"tyg(?:odni\w*|odzień|\.)|tygodniow\w*",
        "m": r"mies(?:iąc\w*|ięcy|ięczn\w*|\.)|m-c\w*", "y": r"lat(?:a|ach|ami|om)?\b|rok(?:u|iem)?\b|roczn\w*|letni\w*"}
SL = "|".join(sorted(map(re.escape, SLOWA), key=len, reverse=True))
CZAS_RE = re.compile(rf"(?<![\w.,/–-])(?P<n>\d{{1,3}}|{SL})(?:\s*[-–]?\s*)(?:(?:kolejn|pełn|robocz|kalendarzow|ostatni|następn|najbliższ)\w*\s+|następując\w+\s+po\s+sobie\s+)?(?P<u>"
                     + "|".join(f"(?P<{k}>{v})" for k, v in JEDN.items()) + ")", re.I)
ZLOZONE_RE = re.compile(r"\b(" + "|".join(PREFIKSY) + r")(godzinn|dniow|tygodniow|miesięczn|letni|roczn)\w*", re.I)
ZLOZONE_J = {"godzinn": "h", "dniow": "d", "tygodniow": "w", "miesięczn": "m", "letni": "y", "roczn": "y"}
POJEDYNCZE_RE = re.compile(r"\b(?P<m>miesiąca|miesiącem|miesiąc)\b|\b(?P<y>roku|rok)\b(?!\s*(?:\d|życia|kalendarz\w*|podatk\w*|obrot\w*|szkoln\w*|budżet\w*))"
                           r"|\b(?P<w>tygodnia|tydzień)\b|\b(?P<pol>pół roku|półroczn\w*|półrocz\w)\b", re.I)
# „do lat 5”, „lat trzydzieści”, „od lat 2 do 12”, „miesięcy sześć” — szyk ustawowy (KC, KK).
ODWR_RE = re.compile(rf"\b(?P<u>lat|miesięcy|dni|tygodni)\s+(?P<n>\d{{1,3}}|{SL})\b(?:\s+do\s+(?P<n2>\d{{1,2}})\b)?", re.I)
ODWR_J = {"lat": "y", "miesięcy": "m", "dni": "d", "tygodni": "w"}
# „od 3 do 15 lat”, „1–3 lata”, „14 lub 30 dni”, „5 oraz 10 lat”: jednostka tylko przy ostatniej liczbie.
ZAKRES_RE = re.compile(rf"(?<![\w.,/–-])(\d{{1,3}}|{SL})\s*(?:[–/-]|do|lub|albo|i|oraz|,)\s*(?:\d{{1,3}}|{SL})\s*[-–]?\s*(?:" +
                       "|".join(f"(?P<{k}>{v})" for k, v in JEDN.items()) + ")", re.I)
PROC_RE = re.compile(r"(?<![\d,.])(\d{1,3}(?:[,.]\d+)?)\s*(?:%|proc\.|procent\w*)")
KWOTA_RE = re.compile(r"(?<![\d,.])(\d{1,3}(?:[ .\u00a0\u202f]\d{3})+|\d+)(?:,\d\d)?\s*(tys\.|mln|mld|tysięcy|milion\w*)?\s*zł(?:ot\w+)?\b", re.I)
SLOWNE_ZL = {"tysiąc": 1000, "dwóch tysięcy": 2000, "dwa tysiące": 2000, "pięćset": 500, "pięciuset": 500, "sto": 100, "stu": 100,
             "dziesięciu tysięcy": 10000, "dziesięć tysięcy": 10000, "sto tysięcy": 10 ** 5, "stu tysięcy": 10 ** 5, "milion": 10 ** 6}
SLOWNE_ZL_RE = re.compile(r"\b(" + "|".join(sorted(SLOWNE_ZL, key=len, reverse=True)) + r")\s+zł(?:ot\w+)?\b", re.I)
MNOZ = {"tys.": 1000, "tysięcy": 1000, "mln": 10 ** 6, "mld": 10 ** 9}


def wartosci(text: str, luzno: bool = False) -> set[tuple]:
    """{(rodzaj, liczba)}; luzno=True: także „miesiąc”, „rok” bez liczby (tekst przepisu)."""
    text = text.replace("\u00ad", "").replace("**", "")
    out: set[tuple] = set()
    for m in CZAS_RE.finditer(text):
        n = m["n"].lower()
        num = int(n) if n.isdigit() else SLOWA.get(re.sub(r"\s+", " ", n))
        unit = next(k for k in JEDN if m[k])
        if m["u"].lower() == "dnia" and n.isdigit() and re.match(r"\s*(?:\d|" + "|".join(MIES) + ")", text[m.end():], re.I):
            continue
        if num is not None:
            out.add((unit, num))
    for m in ODWR_RE.finditer(text):
        for n in (m["n"].lower(), m["n2"]):
            if n:
                out.add((ODWR_J[m["u"].lower()], int(n) if n.isdigit() else SLOWA[n]))
    if luzno:
        for m in ZAKRES_RE.finditer(text):
            n = m[1].lower()
            out.add((next(k for k in JEDN if m[k]), int(n) if n.isdigit() else SLOWA[n]))
        for m in SLOWNE_ZL_RE.finditer(text):
            out.add(("zł", SLOWNE_ZL[m[1].lower()]))
    for m in ZLOZONE_RE.finditer(text):
        out.add((ZLOZONE_J[m[2].lower()], PREFIKSY[m[1].lower()]))
    if luzno:
        for m in POJEDYNCZE_RE.finditer(text):
            out.add(("m", 6) if m["pol"] else (next(k for k in "myw" if m[k]), 1))
    for m in PROC_RE.finditer(text):
        out.add(("%", float(m[1].replace(",", "."))))
    for m in KWOTA_RE.finditer(text):
        num = int(re.sub(r"\D", "", m[1]))
        mn = (m[2] or "").lower()
        out.add(("zł", num * (10 ** 6 if mn.startswith("milion") else MNOZ.get(mn, 1))))
    return out


MIES = "stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia".split()


def rowne(v: tuple, zbior: set[tuple]) -> bool:
    """Ta sama wartość także w innej jednostce: 12 mies. = 1 rok, 2 tyg. = 14 dni, 24 h = 1 dzień — tylko całe krotności."""
    if v in zbior:
        return True
    k, n = v
    zam = {"y": [("m", n * 12)], "w": [("d", n * 7)], "m": [("y", n / 12)], "d": [("w", n / 7), ("h", n * 24)], "h": [("d", n / 24)]}
    return any(z in zbior for z in zam.get(k, []))


SKUTKI = {  # wzorzec w module -> wzorce, z których jeden musi być w artykule
    "z mocy prawa": (r"z mocy (?:samego )?(?:prawa|ustawy)", r"z mocy|ex lege|wygas|usta[jw]|nieważn|przechodz|uważa się|staje się|wstępuj|następuje"),
    "nieważność": (r"(?<!stwierdzeni[eu] )\bnieważn(?:a|y|e|ość)\b", r"nieważn|pod rygorem|bezskuteczn"),
    "wygaśnięcie": (r"\bwygas(?:a|ają|ł\w*|nięci\w*)\b", r"wygas|usta[jw]|przeda|utrac|traci"),
}


# --- przepisy -------------------------------------------------------------------------------------
class BrakArtykulow(RuntimeError):
    """Akt bez artykułów (rozporządzenie z §, umowa międzynarodowa) — poza zakresem kontroli."""


PRZYPIS_RE = re.compile(r"^\s*\d+[a-z]?\)\s+(?:Ze zmian|Dodan|W brzmieniu|Uchylon|Przez art|Zmian[ya]? |Obecnie|Na podstawie art|"
                        r"Oznaczenie|Wprowadzenie|Zdanie|Skreślon|Utracił|Wszed|Niniejsz|Tekst jednolity|Artykuł|W tym brzmieniu)", re.M)


def bez_przypisow(text: str) -> str:
    """Przypisy z dołu stron PDF rozrywają artykuł przechodzący na następną stronę."""
    return "\n".join(s[:m.start()] if (m := PRZYPIS_RE.search(s)) else s for s in text.split("\f"))


class Akt:
    """Tekst artykułów t.j. (HTML z identyfikatorami, inaczej PDF)."""

    def __init__(self, act: tuple[str, str], cache: Path, pdf: bool = False):
        page = None if pdf else eli_html(*act, cache)
        self.art: dict[str, str] = {}
        self._w: dict[str, set] = {}
        if page and "arti_" in page:
            self.zrodlo = "html"
            self.uchylone = html_units(page)[2]
            self._html(page)
        else:
            self.zrodlo = "pdf"
            text = eli_text(*act, cache)
            self.uchylone = repealed_split(text)[0]
            self._pdf(text)
        # „183c” zamiast 18³ᶜ: numer bez indeksu górnego, którego akt nie ma.
        self.indeksy = {k.replace("_", ""): k for k in self.art if "_" in k and k.replace("_", "") not in self.art}
        if not self.art:
            raise BrakArtykulow(f"brak artykułów w tekście DU/{act[0]}/{act[1]}")

    def _html(self, page: str) -> None:
        # Obwieszczenie przytacza przepisy końcowe nowelizacji („Art. 4. Ustawa wchodzi w życie…”): to nie jest t.j.
        zal = re.search(r"Załącznik\s*(?:-|–|do obwieszczenia)", page)
        page = page[zal.start():] if zal and "arti_" in page[zal.start():] else page
        marks = []
        for m in HTML_ID_RE.finditer(page):
            art = re.search(r"arti_([^-]+)", m.group(1)).group(1)
            if not marks or marks[-1][0] != art:
                marks.append((art, m.start()))
        for i, (art, start) in enumerate(marks):
            end = marks[i + 1][1] if i + 1 < len(marks) else len(page)
            body = htmllib.unescape(re.sub(r"<[^>]+>", " ", page[page.find(">", start) + 1:end]))
            self.art[art] = (self.art.get(art, "") + " " + re.sub(r"\s+", " ", body)).strip()

    def _pdf(self, text: str) -> None:
        start = text.find("Załącznik do obwieszczenia")
        cur, baza = None, ""
        for line in bez_przypisow(text[max(start, 0):]).splitlines():
            line = re.sub(r"(?<=\d)\[(\d+[a-z]?)\]", r"_\1", line)
            if re.match(r"\s*(?:Dziennik Ustaw\s*[–-]|©|\d{4}-\d\d-\d\d\s*$)", line):
                continue
            m = ART_RE.match(line)
            if m:
                nr = m.group(1)
                # Starsze PDF gubią indeks górny: „Art. 183c” po art. 18² to art. 18³ᶜ (numeracja artykułów rośnie).
                g = re.match(r"\d+", nr).group()
                if "_" not in nr and baza and g.startswith(baza) and len(g) > len(baza) and int(g) != int(baza) + 1:
                    nr = f"{baza}_{nr[len(baza):]}"
                    m_ok = True
                else:
                    m_ok = "_" in nr or not baza or int(g) >= int(baza)
                if m_ok:
                    baza = re.match(r"\d+", nr).group()
                cur = nr if nr not in self.art else None  # powtórzony numer: przepisy innych ustaw w przypisach
                if cur:
                    self.art[cur] = ""
            if cur:
                # Przeniesienie wyrazu na końcu wiersza PDF.
                old = self.art[cur]
                self.art[cur] = old[:-1] + line.strip() if re.search(r"\w-$", old) else old + " " + line.strip()

    def tekst(self, art: str) -> str | None:
        return self.art.get(art)

    def wartosci(self, art: str) -> set[tuple]:
        if art not in self._w:
            self._w[art] = wartosci(self.art.get(art, ""), luzno=True)
        return self._w[art]


_NOWELE: dict[tuple, str] = {}


ZAKRES_ART_RE = re.compile(r"art\.\s*(\d+)[a-z]?\s*[–-]\s*(\d+)", re.I)
GOLE_RE = re.compile(r"(?:[(→/,–-]|\bz|\bi)\s*(\d{2,3}[a-z]{0,2})(?=\s*(?:[)/,;–-]|ust\.|§|\bi\b))|\*\*(\d{2,3}[a-z]{0,2}):")


def pobliskie(lines: list[str], no: int, acts: list, akt_of) -> list[tuple]:
    """Artykuły, które mogą potwierdzić wartość (nigdy jej podważyć): z sąsiednich wierszy, z zakresu „art. 16–29”
    i z numerów bez „art.” w module jednego aktu („zaliczka (230 / 267)”)."""
    nr: set[str] = set()
    for l in lines[max(0, no - 3):no + 2]:
        nr |= {canon_art(m["art"]) for m in REF_RE.finditer(l)}
    line = lines[no - 1]
    for m in ZAKRES_ART_RE.finditer(line):
        a, b = int(m[1]), int(m[2])
        if 0 < b - a <= 60:
            nr |= {str(n) for n in range(a, b + 1)}
    if len(acts) == 1:
        nr |= {g for m in GOLE_RE.finditer(line) for g in m.groups() if g}
    return [(a, n) for a in acts for n in sorted(nr) if akt_of(a).tekst(n)]


def nowele(head: str, act: tuple[str, str], art: str, cache_n: Path) -> str:
    """Tekst nowelizacji z nagłówka aktu, które wymieniają artykuł — tylko fragment „w art. N …”."""
    from check_nowelizacje import amendment_text
    seg = next((s for s in head.splitlines() if f"{act[0]} poz. {act[1]}" in s), "")
    out = []
    nr = re.sub(r"_", "", art)
    for y, p in dict.fromkeys(re.findall(r"\b(20\d\d)/(\d+)\b", seg)):
        if (y, p) not in _NOWELE:
            _NOWELE[y, p] = re.sub(r"\[(\d+[a-z]?)\]", r"\1", amendment_text(f"DU/{y}/{p}", cache_n))
        flat = _NOWELE[y, p]
        for m in re.finditer(rf"(?:\bw art\.|\bpo art\.|„Art\.|\bart\.)\s*{re.escape(nr)}\b", flat):
            out.append(flat[m.start():m.start() + 6000])
    return " ".join(out)


# --- moduł ----------------------------------------------------------------------------------------
def powolania(line: str, main, abbr: dict, single: bool) -> tuple[list[tuple], list[tuple], int]:
    """([(akt, art, ust, pkt, poz)], [(art, ust, pkt, poz)] bez jednoznacznego aktu, liczba powołań innych aktów)."""
    out, unknown = [], 0
    pairs = set(PAIR_RE.findall(line))
    refs = list(REF_RE.finditer(line))
    # „art. 233 i 234 KK”, „art. 6 ust. 1, art. 7 SUS”: skrót po ostatnim powołaniu obejmuje wcześniejsze bez skrótu.
    pend: list = []
    for i, m in enumerate(refs):
        after = line[m.end("pkt") if m["pkt"] else m.end("ust") if m["ust"] else m.end("art"):][:46]
        before = line[max(0, m.start() - 16):m.start()]
        tok = re.match(r"^\s*(?:(?:§|ust\.|pkt|zd\.|lit\.)\s*[\w–-]+\s*|i\s+(?:n|nast)\.\s*|(?:[/,–-]|i|oraz)\s*(?:§|ust\.|pkt)?\s*\d+\w*\s*)*"
                       r"([A-ZŁŚŻ][A-Za-zŁŚŻłśżźćńąęó.]{0,12})", after)
        name = tok[1].rstrip(".") if tok else None
        pre = re.search(r"\b([A-ZŁŚŻ][A-Za-zŁŚŻłśżźćń]{0,9})[\s:(]*$", before)
        cand = name if name in abbr else (pre[1] if pre and pre[1] in abbr else None)
        inny = re.search(r"\b(?:ustaw\w*|rozporządz\w*|rozp\.|kodeks\w*|konwencj\w*|umow\w* międzynar\w*|dyrektyw\w*|TFUE|RODO|Konstytucj\w*)", after, re.I)
        obcy = name and name not in abbr and (name.isupper() and len(name) > 1 or sum(c.isupper() for c in name) > 1) and name not in STOP
        obcy = obcy or (pre and pre[1] not in abbr and sum(c.isupper() for c in pre[1]) > 1 and pre[1] not in STOP)
        low = re.match(r"^\s*([a-ząćęłńóśźż]{2,5})\b", after)
        obcy = obcy or bool(low and low[1] not in LOWER_WORDS and re.fullmatch(r"k[a-z]{1,3}|u[a-z]{2,4}|kpc|kpa|kpk", low[1]))
        ref = (canon_art(m["art"]), canon_art(m["ust"]) if m["ust"] else None, m["pkt"], m.start())
        if cand:
            act = abbr[cand]
            out += [(act, *r) for r in pend]
            pend = []
            out.append((act, *ref))
        elif obcy or inny:
            unknown += 1
        elif len(pairs) == 1:
            out.append((next(iter(pairs)), *ref))
        elif single:
            out.append((main or next(iter(abbr.values())), *ref))
        else:
            pend.append(ref)
    return out, pend, unknown


POMIN = re.compile(r"uchyl|dawn|poprzedn|\bbył[aoy]?\b|nie obowiązuje|historyczn|nieaktualn|wyrok|uchwał|sygn\.|orzecz\w+ (?:SN|NSA|TK)|np\.|przykład", re.I)


def czysty(line: str) -> str:
    return re.sub(r"\s+", " ", line).strip()


def klucz(rel: str, line: str, act: tuple, art: str) -> str:
    return hashlib.sha256(f"{rel}|{czysty(line)}|{act[0]}/{act[1]}|{art}".encode()).hexdigest()[:16]


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()[:12]


def kontroluj(path: Path, rel: str, akt_of, cache_n: Path) -> dict:
    lines = path.read_text(encoding="utf-8").splitlines()
    main, abbr = header_acts(lines)
    head = "\n".join(lines[:30])
    acts = []
    for a in sorted(monitored_acts(lines) | {k for _, k in undeclared_acts(lines)}):
        try:
            if akt_of(a).art:
                acts.append(a)
        except BrakArtykulow:
            continue
    res = {"znaleziska": [], "artykuly": {}, "wartosci": 0, "porownane": 0, "akty": acts}
    if not acts:
        return res
    abbr = {k: v for k, v in abbr.items() if v in acts}
    single = len(acts) == 1
    if single:
        main = acts[0]
    kontekst: list = []
    for no, line in enumerate(lines, 1):
        if no <= 30 and re.match(r"\*\*(?:Akt|Stan prawny|Moduł wskazuje|Brzmienie|Data|Źródło|Status|Wersja)", line):
            continue
        opis = re.sub(r"(?:\bnie|⛔[^„]{0,20}|było|zamiast|błędn\w+)\s*„[^”\"]*[”\"]|\(nie \d[^)]*\)", " ", line, flags=re.I)
        opis = re.sub(r"\[(?:OD|VER)[^\]]*\]|\([^()]*\b20\d\d/\d+[^()]*\)", " ", opis)
        w = wartosci(opis)
        res["wartosci"] += len(w)
        refs, pend, obce = powolania(line, main, abbr, single)
        # Powołanie bez skrótu przy kilku aktach: sprawdzane z artykułem o tym numerze w każdym akcie modułu.
        pewne = [(a, art) for a, art, *_ in refs]
        teksty = [(a, art, akt_of(a).tekst(art)) for a, art in pewne if a in acts]
        teksty += [(a, art, akt_of(a).tekst(art)) for art, *_ in pend for a in acts]
        teksty = [x for x in dict.fromkeys(teksty) if x[2]]
        for a, art, _ in teksty:
            res["artykuly"].setdefault(f"DU/{a[0]}/{a[1]}", set()).add(art)
        if line.startswith("#"):
            kontekst = teksty
        for act, art, ust, pkt, _ in refs:
            if act in acts and akt_of(act).tekst(art) is None and art in akt_of(act).indeksy:
                res["znaleziska"].append(("ZGUBIONY_INDEKS", no, act, art, f"art. {art} → art. {akt_of(act).indeksy[art]}", line))
            if act in acts and not re.search(r"uchyl|\bdo\s+\d|\[OD|dawn|poprzedn|skreśl", line, re.I):
                u = akt_of(act).uchylone
                if any(k in u for k in ([(art, ust, pkt)] if pkt else []) + ([(art, ust)] if ust else []) + [(art,)]):
                    co = f"art. {art}" + (f" ust./§ {ust}" if ust else "") + (f" pkt {pkt}" if pkt else "")
                    res["znaleziska"].append(("UCHYLONA_JEDNOSTKA", no, act, art, co, line))
        if obce or POMIN.search(line) or (not teksty and not (kontekst and w)):
            continue
        if not teksty:  # wartość w wierszu bez powołania: tylko potwierdzenie z artykułów nagłówka sekcji
            zb = set().union(*(akt_of(a).wartosci(x) for a, x, _ in kontekst))
            res["porownane"] += sum(rowne(v, zb) for v in w)
            continue
        prawo = " ".join(x[2] for x in teksty)
        zb = set().union(*(akt_of(a).wartosci(x) for a, x, _ in teksty))
        res["porownane"] += len(w)
        brak = [v for v in w if not rowne(v, zb)]
        skutki = [n for n, (a, b) in SKUTKI.items() if re.search(a, opis, re.I) and not re.search(b, prawo, re.I)]
        if brak or skutki:
            zm = " ".join(nowele(head, a, x, cache_n) for a, x in dict.fromkeys((a, x) for a, x, _ in teksty))
            zb = wartosci(zm, luzno=True).union(*(akt_of(a).wartosci(x) for a, x in [k[:2] for k in kontekst] + pobliskie(lines, no, acts, akt_of)))
            brak = [v for v in brak if not rowne(v, zb)]
            zm += " " + " ".join(akt_of(a).tekst(x) for a, x in [k[:2] for k in kontekst] + pobliskie(lines, no, acts, akt_of))
            skutki = [n for n in skutki if not re.search(SKUTKI[n][1], zm, re.I)]
        act, art, _ = teksty[0]
        etykieta = ", ".join(dict.fromkeys(f"art. {x}" for _, x, _ in teksty))
        if brak:
            res["znaleziska"].append(("WARTOSC_SPOZA_PRZEPISU", no, act, art, f"{etykieta}: " + ", ".join(f"{n:g} {k}" for k, n in sorted(brak)), line))
        if skutki:
            res["znaleziska"].append(("SKUTEK_SPOZA_PRZEPISU", no, act, art, f"{etykieta}: " + ", ".join(skutki), line))
    return res


def wczytaj(root: Path) -> dict:
    p = root / REJESTR
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {"moduly": {}, "decyzje": {}}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    tryb = ap.add_mutually_exclusive_group(required=True)
    tryb.add_argument("--sprawdz-eli", action="store_true")
    tryb.add_argument("--sprawdz", action="store_true")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--skill", action="append", default=[])
    ap.add_argument("--zapisz", action="store_true")
    ap.add_argument("--potwierdz", type=Path, help="plik z wierszami znalezisk przeczytanych w ELI i uznanych za zgodne (ostatnie pole po tabulatorze „# …” = uwaga)")
    ap.add_argument("--cache", type=Path, default=Path(tempfile.gettempdir()) / "eli-tj-cache")
    ap.add_argument("--cache-nowel", type=Path, default=Path(tempfile.gettempdir()) / "eli-json-cache")
    ap.add_argument("pliki", nargs="*", type=Path)
    a = ap.parse_args()
    rej = wczytaj(a.root)
    if a.sprawdz:
        return sprawdz_offline(a.root, rej)
    for c in (a.cache, a.cache_nowel):
        c.mkdir(parents=True, exist_ok=True)
    pliki = list(a.pliki)
    for skill in a.skill or ([] if pliki else sorted(d.name for d in a.root.glob("dr-*"))):
        pliki += sorted((a.root / skill / "modules").rglob("*.md"))
    zgodne = {}
    for w in a.potwierdz.read_text(encoding="utf-8").splitlines() if a.potwierdz else []:
        c = w.split("\t")
        if len(c) >= 6:
            zgodne[c[4]] = c[-1][2:] if c[-1].startswith("# ") else ""
    akty: dict = {}

    def akt_of(act):
        if act not in akty:
            try:
                akty[act] = Akt(act, a.cache)
            except BrakArtykulow as exc:
                akty[act] = exc
        if isinstance(akty[act], BrakArtykulow):
            raise akty[act]
        return akty[act]

    n = bledy = wart = por = 0
    uzyte: set = set()
    for p in pliki:
        rel = sciezka_rejestru(p.resolve(), a.root.resolve()) if a.root.resolve() in p.resolve().parents else p.name
        try:
            r = kontroluj(p, rel, akt_of, a.cache_nowel)
        except Exception as exc:  # fail-closed
            print(f"ELI_ERROR\t{rel}\t{exc}")
            bledy += 1
            continue
        wart += r["wartosci"]
        por += r["porownane"]
        otwarte = 0
        for kod, no, act, art, co, line in r["znaleziska"]:
            k = klucz(rel, line, act, art)
            dec = rej["decyzje"].get(k)
            uzyte |= {k} if dec else set()
            if dec and dec["brzmienie"] == sha(akt_of(act).tekst(art) or "") and dec["wynik"] == "zgodne":
                continue
            if k in zgodne:
                rej["decyzje"][k] = {"wynik": "zgodne", "data": dt.date.today().isoformat(), "wiersz": f"{rel}: {line.strip()[:120]}",
                                     "przepis": f"DU/{act[0]}/{act[1]} {co}", "brzmienie": sha(akt_of(act).tekst(art) or ""),
                                     **({"uwaga": zgodne[k]} if zgodne[k] else {})}
                uzyte.add(k)
                continue
            otwarte += 1
            print(f"{kod}\t{rel}:{no}\tDU/{act[0]}/{act[1]}\t{co}\t{k}\t{czysty(line)[:260]}")
        n += otwarte
        if r["artykuly"] or p.resolve().is_relative_to(a.root.resolve()):  # także ścieżka względna
            stary = rej["moduly"].get(rel, {})
            wpis = {"sha": sha(p.read_text(encoding="utf-8")), "data": dt.date.today().isoformat(), "otwarte": otwarte,
                                  "wartosci": r["wartosci"], "porownane": r["porownane"],
                                  "mechaniczna": {k: sorted(v) for k, v in sorted(r["artykuly"].items())},
                                  **({"odczyt": stary["odczyt"]} if "odczyt" in stary else {})}
            if {**wpis, "data": stary.get("data")} != stary:  # bez zmian wyniku data zostaje: codzienny przebieg nie robi szumu w PR
                rej["moduly"][rel] = wpis
    print(f"PLIKI={len(pliki)} WARTOSCI={wart} POROWNANE={por} ZNALEZISKA={n} BLEDY_ELI={bledy}")
    if a.zapisz and not bledy:
        if not a.skill and not a.pliki:  # pełny przebieg: decyzje o wierszach, których już nie ma
            rej["decyzje"] = {k: v for k, v in rej["decyzje"].items() if k in uzyte}
            rej["moduly"] = {k: v for k, v in rej["moduly"].items() if (a.root / k).is_file()}
        (a.root / REJESTR).write_text(json.dumps(rej, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return 2 if bledy else (1 if n else 0)


def sciezka_rejestru(p, root) -> str:
    """Klucz modułu w rejestrze: zawsze z „/”, także w Windows (inaczej otwarte znalezisko nie jest widziane)."""
    return p.relative_to(root).as_posix()


def sprawdz_offline(root: Path, rej: dict) -> int:
    """T59: FAIL — otwarte znaleziska, niepełna decyzja, brak rejestru. WARN — moduł zmieniony albo dodany po
    kontroli z ELI: sprawdza go codzienny workflow (`--sprawdz-eli --zapisz`)."""
    if not rej["moduly"]:
        print(f"FAIL\tbrak rejestru {REJESTR}")
        return 1
    zle = uwagi = 0
    for f in sorted(p for d in root.glob("dr-*") for p in (d / "modules").rglob("*.md")):
        text, rel = f.read_text(encoding="utf-8"), sciezka_rejestru(f, root)
        wpis = rej["moduly"].get(rel)
        if wpis is None and monitored_acts(text.splitlines()):
            print(f"WARN NIEKONTROLOWANY\t{rel}")
            uwagi += 1
        elif wpis and wpis["sha"] != sha(text):
            print(f"WARN ZMIENIONY_PO_KONTROLI\t{rel}\t{wpis['data']}")
            uwagi += 1
        elif wpis and wpis["otwarte"]:
            print(f"OTWARTE\t{rel}\t{wpis['otwarte']}")
            zle += 1
    for k, d in rej["decyzje"].items():
        if d.get("wynik") != "zgodne" or not all(d.get(p) for p in ("brzmienie", "data", "wiersz", "przepis")):
            print(f"DECYZJA_NIEPELNA\t{k}")
            zle += 1
    art = sum(len(v) for m in rej["moduly"].values() for v in m["mechaniczna"].values())
    print(f"MODULY={len(rej['moduly'])} ARTYKULY={art} DECYZJE={len(rej['decyzje'])} OTWARTE={zle} DO_KONTROLI={uwagi}")
    odcz = {k: m for k, m in rej["moduly"].items() if m.get("odczyt")}
    po = sum(m["odczyt"].get("sha") != m["sha"] for m in odcz.values())
    print(f"ODCZYT_W_CALOSCI={len(odcz)}/{len(rej['moduly'])} ZMIENIONE_PO_ODCZYCIE={po}")
    return 1 if zle else 0


if __name__ == "__main__":
    sys.exit(main())
