#!/usr/bin/env python3
"""Sprawdza deklaracje tekstów jednolitych w repozytorium względem Sejm ELI.

Waliduje, czy wskazana pozycja istnieje, czy rzeczywiście jest obwieszczeniem
o tekście jednolitym oraz czy ELI nie zna nowszego tekstu jednolitego tej samej
ustawy/rozporządzenia. Bez `--napraw` nie modyfikuje plików.

`--napraw`: w wierszu z NEWER_TJ zamienia tylko tę jedną parę rok/pozycja na
najnowszy t.j. z ELI. Pomija wiersze-zapisy weryfikacji (REKORD_RE): numer
w nich opisuje stan sprawdzony w dniu zapisu. Wynik: `--raport-json`.
"""

from __future__ import annotations

import argparse
import json
import re
import threading
import unicodedata
import urllib.error
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from datetime import date

PAIR_RE = re.compile(
    r"Dz\.\s*U\.?\s*(?:z\s*)?(?P<year>19\d{2}|20\d{2})"
    r"(?:\s*r\.)?\s*(?:poz\.?|nr)\s*(?P<pos>\d+)", re.I
)
TJ_RE = re.compile(r"(?:\bt\.?\s*j\.?\b|tekst(?:u|em)?\s+jednolit)", re.I)
# W tabeli mapy aktów „Dz.U. RRRR poz. N ze zm.” bez dopisku t.j. też wskazuje aktualny tekst
# aktu (zgł. Windows 2026-12, pkt 7: „| Ustawa o produktach biobójczych | Dz.U. 2021 poz. 24 ze zm. |”
# nie był sprawdzany, a nieaktualny numer zostawał w ROUTING-MAP).
ZE_ZM_RE = re.compile(r"\bze\s+zm\.?", re.I)
MAP_FILES = {"ROUTING-MAP.md", "MAPA-AKTOW.md"}
HIST_RE = re.compile(
    r"(?:poprzedni|poprzednio|archiwaln|historyczn|zastąpion|zastepion|"
    r"\bbyło\b|\bbylo\b)", re.I
)
# Wiersz-zapis wykonanej weryfikacji: zmiana numeru sfałszowałaby historię.
REKORD_RE = re.compile(
    r"(?:potwierdz|zweryfikow|re-?ver|wersja\s+od|openlex|dopisane\s+obok)", re.I
)
ZMIANA_RE = re.compile(r"\b(20\d{2})\s*(?:/|\s+poz\.\s*)(\d+)\b")
KONTEKST_RE = re.compile(r"(?:obwieszczeni|stan\w*\s+prawn|późniejsze|po\s+t\.\s*j\.)", re.I)
TITLE_STOPWORDS = {
    "ustawa", "ustawy", "rozporzadzenie", "oraz",
    "sprawie", "tekst", "jednolity", "jednolitego", "polskiej", "rzeczypospolitej",
}


PLIK_ALIASOW = "references/ALIASY-NAZW-AKTOW.md"


def wczytaj_aliasy(root):
    """(rok, poz, nazwa_robocza_zfoldowana) — rozstrzygnięcia człowieka.

    F-148(a), 2026-09-10c. Rejestr NIE jest listą wyciszeń: każdy wpis znaczy,
    że nazwę roboczą porównano z tytułem urzędowym w ELI i uznano za ten sam
    akt. Zgłoszenie spoza rejestru pozostaje problemem, a zmiana nazwy
    w rejestrze operacyjnym unieważnia alias i przywraca sygnał — celowo.
    """
    import re as _re
    plik = root / "audyt-systemu-v4" / PLIK_ALIASOW
    out = set()
    if not plik.is_file():
        return out
    wzor = _re.compile(r"Dz\.U\.\s*(\d{4})\s*poz\.\s*(\d+)")
    for linia in plik.read_text(encoding="utf-8").split("\n"):
        if not linia.startswith("| Dz.U."):
            continue
        kol = [c.strip() for c in linia.strip().strip("|").split("|")]
        if len(kol) < 4 or not kol[3]:
            continue          # pusta kolumna "Sprawdzone" = wpis nieważny
        m = wzor.search(kol[0])
        if m:
            out.add((int(m.group(1)), int(m.group(2)), fold(kol[1])))
    return out


ETYKIETY_AKTU_PIERWOTNEGO = ("akt pierwotny", "akt bazowy", "akt macierzysty")
OKNO_SASIEDZTWA = 6   # F-148(b) — promień w wierszach; patrz komentarz przy blok_claims


def fold(value: str) -> str:
    value = value.translate(str.maketrans({"ł": "l", "Ł": "L"}))
    value = unicodedata.normalize("NFKD", value)
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    value = value.lower().replace("–", "-").replace("—", "-")
    return re.sub(r"[^a-z0-9]+", " ", value).strip()


def canonical_title(title: str) -> str:
    folded = fold(title)
    for marker in (
        "w sprawie ogloszenia jednolitego tekstu ustawy ",
        "w sprawie ogloszenia jednolitego tekstu rozporzadzenia ",
    ):
        if marker in folded:
            return folded.split(marker, 1)[1]
    return ""


def title_tokens(title: str) -> set[str]:
    return {
        token for token in fold(title).split()
        if len(token) >= 4 and token not in TITLE_STOPWORDS
    }


def expected_act_title(cell: str) -> str:
    """Odetnij zakres modułu od jednoznacznej formalnej nazwy aktu.

    Kontrola jest celowo konserwatywna: skróty i nazwy warsztatowe (KPK,
    „prawo medyczne”, „specustawa”) pozostają poza automatem.
    """
    base = re.split(r"\s+[—–-]\s+|\s+\+\s+|\s+\(", cell.strip(), maxsplit=1)[0]
    normalized = fold(base.strip("* "))
    formal_prefixes = (
        "prawo o ", "prawo ochrony ", "prawo upadlosciowe",
        "prawo restrukturyzacyjne", "kodeks cywilny", "kodeks karny",
        "kodeks postepowania ", "kodeks pracy", "kodeks wykroczen",
        # F-148(a), 2026-09-10c — rozszerzenie zakresu porównania tytułów.
        #
        # Do tej pory lista obejmowała wyłącznie kodeksy i „prawo …", więc
        # nazwa zaczynająca się od „Ustawa o …" NIE była z niczym porównywana.
        # Skutkiem była ślepota na PODMIANĘ AKTU: numer istnieje, jest
        # obwieszczeniem i jest najnowszym t.j. SWOJEGO aktu, więc przechodził
        # kontrolę także wtedy, gdy lokalnie opisano nim inną ustawę.
        # Tak przeszedł błąd F-149(3): Dz.U. 2026 poz. 884 (t.j. ustawy
        # rehabilitacyjnej) przypisany ustawie o świadczeniu uzupełniającym.
        # Wykrył to CZŁOWIEK czytający kontekst, nie test.
        #
        # „Ustawa o …" i „Ustawa z …" to nazwy formalne i jednoznaczne, więc
        # nadają się do porównania tokenowego. Skróty i nazwy warsztatowe
        # (KPK, „prawo medyczne", „specustawa") nadal pozostają poza automatem —
        # próg zgodności 0,66 i wymóg ≥2 tokenów bez zmian.
        "ustawa o ", "ustawa z ", "ustawa - ",
    )
    return base.strip("* ") if normalized.startswith(formal_prefixes) else ""


PROB_ROCZNIKA = 7

# Awaria łącza (ELI w ogóle nie odpowiada) to co innego niż chwilowe 404/5xx: bez bezpiecznika każdy
# rocznik czekał osobno 7 × 90 s i T15 trwał 51 min (CI 2026-12-22). Tyle nieudanych połączeń z rzędu,
# bez żadnej odpowiedzi serwera pomiędzy, kończy próby wszystkich wątków; wynik to nadal kod 2.
WATKI = 8
PROG_AWARII = WATKI


class EliNiedostepne(RuntimeError):
    """ELI nie odpowiada na połączenia; dalsze próby wstrzymane."""


class Bezpiecznik:
    def __init__(self, prog: int = PROG_AWARII):
        self.prog = prog
        self.z_rzedu = 0
        self.awaria = threading.Event()
        self._lock = threading.Lock()

    def sprawdz(self) -> None:
        if self.awaria.is_set():
            raise EliNiedostepne("ELI niedostępne, próby wstrzymane")

    def odpowiedz(self) -> None:
        with self._lock:
            self.z_rzedu = 0

    def blad(self, exc: Exception) -> None:
        # Odpowiedź HTTP (404, 5xx) albo błędna treść: serwer jest osiągalny.
        if isinstance(exc, urllib.error.HTTPError) or not isinstance(exc, OSError):
            self.odpowiedz()
            return
        with self._lock:
            self.z_rzedu += 1
            if self.z_rzedu >= self.prog:
                self.awaria.set()


BEZPIECZNIK = Bezpiecznik()


def fetch_year(year: int) -> dict[int, dict]:
    # Indeks roczny bez parametrów zwraca 404 (API Sejmu, od 2026-12-20); z offset=0 pełna lista.
    url = f"https://api.sejm.gov.pl/eli/acts/DU/{year}?offset=0"
    # Rocznik istnieje, a API odpowiada na przemian 200 i 404/5xx (zgł. 2026-12-21, pkt 3: 5 z 10 prób
    # co 2 s): to błąd przejściowy, więc więcej prób z rosnącym odstępem (łącznie ok. 2 min).
    last_error = None
    for attempt in range(PROB_ROCZNIKA):
        BEZPIECZNIK.sprawdz()
        try:
            request = urllib.request.Request(
                url, headers={"User-Agent": "lex-machina-tj-audit/1.0"}
            )
            with urllib.request.urlopen(request, timeout=90) as response:
                payload = json.load(response)
            BEZPIECZNIK.odpowiedz()
            return {int(item["pos"]): item for item in payload.get("items", [])}
        except Exception as exc:
            last_error = exc
            BEZPIECZNIK.blad(exc)
            if attempt < PROB_ROCZNIKA - 1:
                BEZPIECZNIK.awaria.wait(min(30, 2 * 2 ** attempt))
    raise RuntimeError(f"ELI {year}: {last_error}")


def fetch_item(year: int, pos: int) -> dict | None:
    """Metryka jednej pozycji (tryb przyrostowy: numer powołany w korpusie, spoza pamięci stanu)."""
    url = f"https://api.sejm.gov.pl/eli/acts/DU/{year}/{pos}"
    last_error = None
    for attempt in range(PROB_ROCZNIKA):
        BEZPIECZNIK.sprawdz()
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "lex-machina-tj-audit/1.0"})
            with urllib.request.urlopen(request, timeout=60) as response:
                item = json.load(response)
            BEZPIECZNIK.odpowiedz()
            return item
        except Exception as exc:
            last_error = exc
            BEZPIECZNIK.blad(exc)
            if attempt < PROB_ROCZNIKA - 1:
                BEZPIECZNIK.awaria.wait(min(30, 2 * 2 ** attempt))
    raise RuntimeError(f"ELI {year}/{pos}: {last_error}")


# Stan przeglądu t.j. (zgł. 2026-12-21): dzień ostatniego zakończonego przeglądu jest pierwszym dniem
# następnego — przyrostowo sprawdzane są tylko obwieszczenia t.j. ogłoszone od tego dnia (włącznie).
# Stan zapisuje się wyłącznie po przebiegu bez błędu API; gałąź automatu nie scalona do main zostawia
# w main starszą datę, więc następny przebieg obejmie ten okres jeszcze raz (bezpiecznie, idempotentnie).
STAN_HISTORIA_MAX = 60


def wczytaj_stan(path: Path | None) -> dict:
    if not path or not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def zapisz_stan(path: Path, stan: dict, od: str | None, tryb: str, nowe_tj: list, naprawione: int, newer: int) -> None:
    dzis = date.today().isoformat()
    historia = list(stan.get("historia", []))
    historia.append({"od": od, "do": dzis, "tryb": tryb, "nowe_tj": nowe_tj[:200],
                     "naprawione": naprawione, "nieaktualne_przed_naprawa": newer})
    stan = {**stan, "ostatni_przeglad": dzis, "historia": historia[-STAN_HISTORIA_MAX:]}
    stan["tytuly"] = dict(sorted(stan.get("tytuly", {}).items()))
    path.write_text(json.dumps(stan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def iter_md_files(root: Path, mode: str):
    if mode == "all":
        yield from root.rglob("*.md")
        return
    if mode == "maps":
        yield from root.rglob("MAPA-AKTOW.md")
        yield from root.rglob("ROUTING-MAP.md")
        return
    # Operacyjna treść skilli: bez dzienników, map historycznych i raportów.
    for path in root.rglob("*.md"):
        rel = path.relative_to(root)
        # krajowe/: moduły prawa polskiego przeniesione z shared i skilli
        # wykonawczych (migracja E3), także te z dawnych katalogów references/.
        if "krajowe" in rel.parts[:2] and "CHANGELOG" not in path.name:
            yield path
            continue
        if "references" in rel.parts:
            continue
        if path.name == "SKILL.md" or "modules" in rel.parts or path.name in {
            "MAPA-AKTOW.md", "ROUTING-MAP.md"
        }:
            yield path


def zamien_pare(line: str, year: int, pos: int, new_year: int, new_pos: int) -> str | None:
    """Zamienia pierwszą parę (year, pos) w wierszu; None, gdy jej brak."""
    for match in PAIR_RE.finditer(line):
        if int(match.group("year")) == year and int(match.group("pos")) == pos:
            text = match.group(0)
            ps, pe = match.span("pos")
            base = match.start()
            text = (text[:ps - base].replace(str(year), str(new_year), 1)
                    + str(new_pos) + text[pe - base:])
            return line[:match.start()] + text + line[match.end():]
    return None


NAGLOWEK_RE = re.compile(r"^(\*\*Akt:\*\*.*?t\.j\. Dz\.U\. (\d{4}) poz\. (\d+))\s*(\((.*)\))?(\.?)\s*$")
POZYCJA_RE = re.compile(r"(\d{4}/\d+)\b[^—]*?—\s*(.+)$")


def przebuduj_naglowek(line: str, info: dict, dzis: str) -> str | None:
    """Nagłówek **Akt:** po zamianie t.j.: lista zmian liczona od nowa względem nowego t.j. (ELI,
    check_nowelizacje.changes_after). Opis zakresu zostaje przy zmianie, która dalej jest po t.j.;
    nowa pozycja dostaje „zakres: tekst nowelizacji w ELI” (W-2 do uzupełnienia). Zmiany, które nowy t.j.
    już obejmuje, wypadają (zgł. 2026-12-21: UOO 2026/1730 z listą zmian sprzed t.j.). Zostaje każdy
    znacznik [OD …] z datą po dniu przeglądu: ELI zna jedną datę wejścia nowelizacji, więc jednostek
    wchodzących później (UPol art. 28b, 2024/1562 od 2027-01-01) nie zgłasza (2026-12-30)."""
    m = NAGLOWEK_RE.match(line)
    if not m:
        return None
    stare = []  # (nowelizacja, data „RRRR-MM-DD” albo opis, czy znacznik [OD …], zakres)
    for czesc in re.split(r";\s+(?=\d{4}/\d+\b)|;\s+przyszłe ujęte w t\.j\.:\s*", (m.group(5) or "")):
        czesc = re.sub(r"^(zm\. po t\.j\.[^:]*|przyszłe ujęte w t\.j\.|zm\.):\s*", "", czesc.strip())
        mm = POZYCJA_RE.match(czesc)
        if mm:
            od = re.search(r"\[OD ([^\]]+?)(?::\s*\d{4}/\d+)?\]", czesc.split("—")[0])
            data = od.group(1) if od else (re.search(r"\bod (\d{4}-\d{2}-\d{2})", czesc.split("—")[0]) or [None, ""])[1]
            stare.append((mm.group(1), data, bool(od), mm.group(2).strip()))

    def przyszla(data: str) -> bool:
        return bool(data) and (data > dzis or not data[:4].isdigit())

    def poz(k: str, data: str, zakres: str) -> str:
        znak = f"{k} [OD {data}: {k}]" if przyszla(data) else f"{k} od {data or '?'}"
        return f"{znak} — {zakres}"

    def klucz(c) -> str:
        return "/".join(c[0].split("/")[1:])

    nowe = {klucz(c): c[1] or "" for c in info.get("changes", [])}
    w_tj = {klucz(c): c[1] or "" for c in info.get("future_in_tj", []) if (c[1] or "") > dzis}
    znane = {k for k, *_ in stare}
    brak = "zakres: tekst nowelizacji w ELI"
    po = sorted([(d, poz(k, d, z)) for k, d, _od, z in stare if k in nowe]
                + [(d, poz(k, d, brak)) for k, d in nowe.items() if k not in znane])
    przyszle = sorted([(d, poz(k, d, z)) for k, d, od, z in stare if k not in nowe and od and przyszla(d)]
                      + [(d, poz(k, d, brak)) for k, d in w_tj.items() if k not in znane and k not in nowe])
    po, przyszle = [x for _d, x in po], [x for _d, x in przyszle]
    czesci = (["zm. po t.j.: " + "; ".join(po)] if po else []) + (["przyszłe ujęte w t.j.: " + "; ".join(przyszle)] if przyszle else [])
    nawias = "; ".join(czesci) if czesci else f"po t.j. bez zmian, ELI {dzis}"
    return f"{m.group(1)} ({nawias}){m.group(6)}"


def _przebuduj_eli():
    """Przeliczenie nagłówka z ELI (check_nowelizacje.changes_after, pamięć podręczna w katalogu tymczasowym)."""
    import sys
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from check_nowelizacje import changes_after  # noqa: E402
    cache = Path(tempfile.gettempdir()) / "eli-json-cache"
    cache.mkdir(parents=True, exist_ok=True)
    dzis = date.today().isoformat()
    return lambda line, tj_id: przebuduj_naglowek(line, changes_after(tj_id, cache), dzis)


MIESIACE = ("stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września",
            "października", "listopada", "grudnia")


def zapisy_daty(iso: str) -> list[str]:
    """Sposoby zapisu daty obwieszczenia w modułach: 10.04.2025, 9.05.2025, 10 kwietnia 2025, 2025-04-10."""
    r, m, d = iso.split("-")
    return [f"{d}.{m}.{r}", f"{int(d)}.{m}.{r}", f"{int(d)} {MIESIACE[int(m) - 1]} {r}", iso]


def zamien_date_obwieszczenia(line: str, stara: str, nowa: str) -> str:
    """Data obwieszczenia starego t.j. w wierszu z nowym numerem → data nowego (2026-12-30: UPol 2026/1781)."""
    if "bwieszcz" not in line or not stara or not nowa:
        return line
    for a, b in zip(zapisy_daty(stara), zapisy_daty(nowa)):
        line = re.sub(rf"(?<![\d.]){re.escape(a)}(?!\d)", b, line)
    return line


def _daty_eli():
    """Data obwieszczenia t.j. z ELI (announcementDate)."""
    import sys
    import tempfile
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from check_nowelizacje import eli_json  # noqa: E402
    cache = Path(tempfile.gettempdir()) / "eli-json-cache"
    cache.mkdir(parents=True, exist_ok=True)
    return lambda tj_id: eli_json(tj_id, cache).get("announcementDate") or ""


def napraw(fixes, apply: bool, przebuduj=None, daty=None) -> dict:
    """Stosuje poprawki NEWER_TJ; zwraca raport z naprawionymi i pominiętymi."""
    report = {"naprawione": [], "do_przegladu": []}
    by_file = defaultdict(list)
    for fix in fixes:
        by_file[fix[0]].append(fix)
    for path, items in by_file.items():
        text = path.read_text(encoding="utf-8")
        lines = text.split("\n")
        changed = False
        for _path, rel, lineno, year, pos, new_year, new_pos, title in items:
            entry = {"plik": rel.as_posix(), "wiersz": lineno, "stary": f"{year}/{pos}",
                     "nowy": f"{new_year}/{new_pos}", "tytul": title}
            line = lines[lineno - 1]
            if REKORD_RE.search(line):
                report["do_przegladu"].append({**entry, "powod": "zapis weryfikacji"})
                continue
            new_line = zamien_pare(line, year, pos, new_year, new_pos)
            if new_line is None:
                report["do_przegladu"].append({**entry, "powod": "brak pary w wierszu"})
                continue
            if daty is not None and "bwieszcz" in new_line:
                try:
                    new_line = zamien_date_obwieszczenia(new_line, daty(f"DU/{year}/{pos}"), daty(f"DU/{new_year}/{new_pos}"))
                except Exception as exc:  # brak ELI: data zostaje, wiersz i tak ma flagę „do sprawdzenia”
                    entry["eli"] = str(exc)[:120]
            lines[lineno - 1] = new_line
            changed = True
            # Linki ELI do obwieszczenia starego t.j. w pobliżu: ten sam schemat
            # adresu, więc zamiana jest jednoznaczna. Daty i opisy obok: flaga.
            window = range(max(0, lineno - 4), min(len(lines), lineno + 6))
            for i in window:
                lines[i] = lines[i].replace(f"/DU/{year}/{pos}/", f"/DU/{new_year}/{new_pos}/")
            if any(KONTEKST_RE.search(lines[i]) for i in window):
                entry["kontekst"] = "daty obwieszczenia / stan prawny / zmiany obok — do sprawdzenia"
            # Nagłówek **Akt:**: lista zmian od nowa względem nowego t.j. (ELI); bez ELI — uwaga jak dotąd.
            if NAGLOWEK_RE.match(new_line) and przebuduj is not None:
                try:
                    przebudowany = przebuduj(new_line, f"DU/{new_year}/{new_pos}")
                except Exception as exc:  # brak ELI: numer poprawiony, lista do ręcznego sprawdzenia
                    przebudowany, entry["eli"] = None, str(exc)[:120]
                if przebudowany:
                    lines[lineno - 1] = new_line = przebudowany
                    entry["lista_zmian"] = "przeliczona względem nowego t.j. (ELI)"
                    report["naprawione"].append(entry)
                    continue
            # Zmiany wymienione obok starego t.j. mogą już być w nowym:
            # numer poprawiony, lista zmian do ręcznego sprawdzenia.
            starsze = [f"{a}/{b}" for a, b in ZMIANA_RE.findall(new_line)
                       if (int(a), int(b)) < (new_year, new_pos)
                       and (int(a), int(b)) != (year, pos)]
            if starsze and re.search(r"\bzm(?:\.|ian)", new_line, re.I):
                entry["uwaga"] = "zmiany obok t.j. do sprawdzenia: " + ", ".join(starsze)
            report["naprawione"].append(entry)
        if apply and changed:
            path.write_text("\n".join(lines), encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--mode", choices=("maps", "operational", "all"), default="operational")
    parser.add_argument("--year-from", type=int, default=1997)
    parser.add_argument("--year-to", type=int, default=date.today().year)
    parser.add_argument("--bez-przeliczenia", action="store_true",
                        help="przy --napraw nie przeliczaj listy zmian w nagłówkach **Akt:** (bez ELI)")
    parser.add_argument("--napraw", action="store_true",
                        help="zamień nieaktualne numery t.j. (NEWER_TJ) w plikach")
    parser.add_argument("--raport-json", type=Path,
                        help="zapisz listę poprawek i pominięć (JSON)")
    parser.add_argument("--stan", type=Path,
                        help="plik stanu przeglądu t.j. (references/STAN-PRZEGLADU-TJ.json): z datą ostatniego "
                             "przeglądu sprawdza tylko t.j. ogłoszone od tego dnia włącznie")
    parser.add_argument("--pelny", action="store_true",
                        help="pełny przegląd wszystkich roczników mimo daty w stanie")
    parser.add_argument("--zapisz-stan", action="store_true",
                        help="po przebiegu bez błędu API zapisz dzisiejszą datę jako ostatni przegląd")
    args = parser.parse_args()
    stan = wczytaj_stan(args.stan)
    # Bez pamięci tytułów (pierwszy przebieg) przegląd pełny: wypełnia ją zamiast tysięcy zapytań.
    od_dnia = None if args.pelny or not stan.get("tytuly") else stan.get("ostatni_przeglad")
    przyrostowy = bool(od_dnia)

    claims = []
    for path in iter_md_files(args.root, args.mode):
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        for lineno, line in enumerate(lines, 1):
            cells = line.split("|")
            citation = cells[2] if len(cells) >= 4 else line
            in_map = path.name in MAP_FILES and line.lstrip().startswith("|")
            if not TJ_RE.search(citation) and not (in_map and ZE_ZM_RE.search(citation)):
                continue
            matches = list(PAIR_RE.finditer(citation))
            for index, match in enumerate(matches):
                end = matches[index + 1].start() if index + 1 < len(matches) else len(citation)
                # Wiersz złamany w środku opisu („… po\nt.j.: Dz.U."): kontekst
                # z końca poprzedniego wiersza.
                carry = lines[lineno - 2][-90:] + " " if lineno > 1 and len(cells) < 4 else ""
                before = (carry + citation[:match.start()])[-24:]
                history = (carry + citation[:match.start()])[-90:]
                after = citation[match.end():min(end, match.end() + 28)]
                # Znacznik t.j. może mieć formatowanie Markdown między sobą a numerem:
                # „**Tekst jednolity:** Dz.U. …", „aktualny t.j. **Dz.U. …".
                # „po t.j.: Dz.U. …" to nowelizacja, nie tekst jednolity.
                prefixed = (re.search(r"(?:t\.?\s*j\.?|tekst\s+jednolity)[\s:*]*$", before, re.I)
                            and not re.search(r"\bpo\s+(?:t\.?\s*j\.?|tekst\w*\s+jednolit\w*)[\s:*]*$",
                                              before, re.I))
                suffixed = re.match(r"^[\s*(),;:-]*(?:t\.?\s*j\.?|tekst\s+jednolity)", after, re.I)
                ze_zm = bool(not (prefixed or suffixed) and in_map
                             and re.match(r"^[\s*(),;:-]*ze\s+zm\.?", after, re.I))
                suffixed = suffixed or ze_zm
                if not (prefixed or suffixed) or HIST_RE.search(history):
                    continue
                year, pos = int(match.group("year")), int(match.group("pos"))
                if args.year_from <= year <= args.year_to:
                    # Tytuł z pierwszej komórki jest wiarygodnym oczekiwanym
                    # tytułem tylko dla jednoaktowego wiersza mapy. Wiersze
                    # wieloaktowe pozostają poza tym testem, aby uniknąć
                    # przypisania jednego nagłówka do kilku metryk.
                    expected_title = ""
                    # Tylko wiersz tabeli („| … |”). Linia prozy z aktami rozdzielonymi „|”
                    # („**Akty:** Konstytucja … | Prawo pocztowe — t.j. Dz.U. 2026 poz. 558”)
                    # nie ma komórki z nazwą aktu: brała pierwszy akt z linii (zgł. 2026-12).
                    if line.lstrip().startswith("|") and len(cells) >= 4 and len(matches) == 1:
                        expected_title = expected_act_title(cells[1])
                    claims.append((path, lineno, line, year, pos, expected_title, ze_zm))

    # Przyrostowo: pełne roczniki tylko od roku ostatniego przeglądu; metryki numerów powołanych
    # w korpusie z pamięci stanu (tytuł pozycji Dz.U. się nie zmienia), brakujące pojedynczo z ELI.
    years = (list(range(int(od_dnia[:4]), date.today().year + 1)) if przyrostowy
             else list(range(args.year_from, args.year_to + 1)))
    metadata: dict[int, dict[int, dict]] = defaultdict(dict)
    api_errors = []
    with ThreadPoolExecutor(max_workers=WATKI) as pool:
        futures = {pool.submit(fetch_year, year): year for year in years}
        for future in as_completed(futures):
            year = futures[future]
            try:
                metadata[year] = future.result()
            except Exception as exc:  # jawny fail-closed, nie pusty sukces
                api_errors.append((year, exc))
    tytuly = dict(stan.get("tytuly", {}))
    if przyrostowy and not api_errors:
        brak = sorted({(y, p) for *_, y, p, _e, _z in claims
                       if p not in metadata[y] and f"{y}/{p}" not in tytuly})
        with ThreadPoolExecutor(max_workers=WATKI) as pool:
            futures = {pool.submit(fetch_item, y, p): (y, p) for y, p in brak}
            for future in as_completed(futures):
                y, p = futures[future]
                try:
                    item = future.result()
                    if item:
                        tytuly[f"{y}/{p}"] = item.get("title", "")
                except Exception as exc:
                    api_errors.append((f"{y}/{p}", exc))
        for *_, y, p, _e, _z in claims:
            if p not in metadata[y] and f"{y}/{p}" in tytuly:
                metadata[y][p] = {"title": tytuly[f"{y}/{p}"]}

    if api_errors:
        for year, exc in sorted(api_errors, key=lambda e: str(e[0])):
            print(f"API_ERROR\t{year}\t{exc}")
        if BEZPIECZNIK.awaria.is_set():
            print("ELI_NIEDOSTEPNE\taktualność t.j. NIE została sprawdzona; powtórz, gdy ELI odpowiada")
        return 2
    for *_, y, p, _e, _z in claims:
        if p in metadata[y]:
            tytuly[f"{y}/{p}"] = metadata[y][p].get("title", "")

    tj_by_title = defaultdict(list)
    nowe_tj = []
    for year in years:
        for pos, item in metadata[year].items():
            key = canonical_title(item.get("title", ""))
            if not key:
                continue
            ogloszony = str(item.get("promulgation") or item.get("announcementDate") or "")[:10]
            if przyrostowy and (not ogloszony or ogloszony < od_dnia):
                continue
            tj_by_title[key].append((year, pos, item.get("title", "")))
            if przyrostowy:
                nowe_tj.append(f"{year}/{pos}")

    problems = []
    newer_fixes = []
    valid = 0
    row_claims = defaultdict(set)
    blok_claims = defaultdict(set)   # F-148(b): sąsiedztwo, nie tylko wiersz
    pokryte_sasiedztwem = 0
    pierwotne_opisane = 0
    pierwotne_ze_zm = 0
    aliasy = wczytaj_aliasy(args.root)
    aliasy_uzyte = 0     # F-148(b): numery jawnie opisane jako akt pierwotny
    for path, lineno, _line, year, pos, _expected_title, _ze_zm in claims:
        item = metadata[year].get(pos)
        key = canonical_title(item.get("title", "")) if item else ""
        if key:
            row_claims[(path, lineno, key)].add((year, pos))
            # F-148(b), 2026-09-10c — poszerzenie czułości z WIERSZA na SĄSIEDZTWO.
            #
            # Dotychczas sygnał NEWER_TJ tłumiło wyłącznie powołanie nowszego t.j.
            # w TYM SAMYM wierszu. Dawało to trwałe fałszywe trafienia tam, gdzie
            # moduł świadomie cytuje starszy t.j. jako odesłanie historyczne,
            # a bieżący podaje wiersz obok — zmierzony przypadek:
            # dr-03/.../mod-KW-art119-131-przeciwko-mieniu.md:220 (wiersz 219
            # cytuje bieżący t.j. 2025/734).
            #
            # ⛔ Poprawka NALEŻY DO SKRYPTU, nie do korpusu: edycja treści dla
            # uciszenia testu jest gorsza od szumu (zapis flagi F-148, ta sama
            # zasada co przy poprawce czułości T11 w F-106).
            #
            # ⚠️ Okno jest heurystyką i ma cenę: powołanie nowszego t.j. tego
            # samego aktu w promieniu 6 wierszy stłumi sygnał także wtedy, gdy
            # oba wiersze opisują różne rzeczy. Przyjęte świadomie — 6 wierszy
            # to typowa lista źródeł w sekcji „LITERATURA", a fałszywy negatyw
            # na sąsiedztwie jest tańszy niż stały szum, który uczy ignorować test.
            blok_claims[(path, key)].add((year, pos, lineno))

    for path, lineno, line, year, pos, expected_title, ze_zm in claims:
        item = metadata[year].get(pos)
        rel = path.relative_to(args.root)
        if item is None:
            if not przyrostowy:
                problems.append(("MISSING", year, pos, rel, lineno, "brak pozycji w ELI", line))
            continue
        title = item.get("title", "")
        key = canonical_title(title)
        if not key and ze_zm:
            # „Dz.U. … ze zm.” w mapie: akt pierwotny z nowelizacjami jest poprawny, dopóki
            # nie ogłoszono jego tekstu jednolitego; wtedy numer t.j. powinien zastąpić pierwotny.
            base = re.sub(r"^(?:ustawa|rozporzadzenie)\s+", "", fold(title))
            ogloszone = sorted(tj_by_title.get(base, []))
            if ogloszone:
                y, p, title_new = ogloszone[-1]
                problems.append(("NEWER_TJ", year, pos, rel, lineno,
                                 f"akt ma t.j.: Dz.U. {y} poz. {p} — {title_new}", line))
                newer_fixes.append((path, rel, lineno, year, pos, y, p, title_new))
            else:
                pierwotne_ze_zm += 1
            continue
        if not key:
            # F-148(b), przypadek 1 — 2026-09-10c.
            # Numer JAWNIE opisany w tym samym wierszu jako akt pierwotny/bazowy
            # NIE jest deklaracją tekstu jednolitego, więc NOT_TJ jest fałszywy.
            # Zmierzony przypadek: prawo-polskie-v2/ROUTING-MAP.md:219 —
            # „akt pierwotny Dz.U. 2023 poz. 1285" obok poprawnego t.j. 2024/1111.
            # Potwierdzone niezależnie jako fałszywy alarm parsera przy F-172.
            # ⛔ Warunek jest KONIUNKCJĄ: sama etykieta nie wystarcza — w wierszu
            # musi też stać powołanie t.j., inaczej tłumilibyśmy realne braki.
            etykieta = any(t in fold(line) for t in ETYKIETY_AKTU_PIERWOTNEGO)
            if etykieta and "t.j." in line:
                pierwotne_opisane += 1
                continue
            problems.append(("NOT_TJ", year, pos, rel, lineno, title, line))
            continue
        expected_tokens = title_tokens(expected_title)
        actual_tokens = title_tokens(key)
        overlap = len(expected_tokens & actual_tokens) / len(expected_tokens) if expected_tokens else 1.0
        if (year, pos, fold(expected_title)) in aliasy:
            aliasy_uzyte += 1
        elif len(expected_tokens) >= 2 and overlap < 0.66:
            problems.append((
                "TITLE_MISMATCH", year, pos, rel, lineno,
                f"wiersz: {expected_title} — ELI: {title}", line,
            ))
            continue
        valid += 1
        newer = sorted((y, p, t) for y, p, t in tj_by_title[key] if (y, p) > (year, pos))
        if any(pair > (year, pos) for pair in row_claims[(path, lineno, key)]):
            continue
        if any((y2, p2) > (year, pos) and abs(l2 - lineno) <= OKNO_SASIEDZTWA
               for y2, p2, l2 in blok_claims[(path, key)]):
            pokryte_sasiedztwem += 1
            continue
        if newer:
            y, p, title_new = newer[-1]
            problems.append(("NEWER_TJ", year, pos, rel, lineno,
                             f"nowszy: Dz.U. {y} poz. {p} — {title_new}", line))
            newer_fixes.append((path, rel, lineno, year, pos, y, p, title_new))

    newer_przed = len(newer_fixes)
    if przyrostowy:
        # Przyrostowo tylko nowe t.j.; poprawność samych powołań sprawdza przegląd pełny.
        problems = [pr for pr in problems if pr[0] == "NEWER_TJ"]
    report = {"naprawione": [], "do_przegladu": []}
    if args.napraw or args.raport_json:
        report = napraw(newer_fixes, apply=args.napraw, przebuduj=None if args.bez_przeliczenia else _przebuduj_eli(),
                         daty=None if args.bez_przeliczenia else _daty_eli())
        if args.raport_json:
            args.raport_json.write_text(json.dumps(report, ensure_ascii=False, indent=1),
                                        encoding="utf-8")
        print(f"NAPRAWIONE={len(report['naprawione'])}")
        print(f"DO_PRZEGLADU={len(report['do_przegladu'])}")
        if args.napraw:
            fixed = {(r["plik"], r["wiersz"], r["stary"]) for r in report["naprawione"]}
            problems = [pr for pr in problems if not (
                pr[0] == "NEWER_TJ"
                and (pr[3].as_posix(), pr[4], f"{pr[1]}/{pr[2]}") in fixed)]

    if args.zapisz_stan and args.stan:
        stan["tytuly"] = tytuly
        zapisz_stan(args.stan, stan, od_dnia, "przyrostowy" if przyrostowy else "pelny",
                    sorted(set(nowe_tj)), len(report["naprawione"]), newer_przed)
    print(f"TRYB={'PRZYROSTOWY od ' + od_dnia + ' (włącznie)' if przyrostowy else 'PELNY'}")
    if przyrostowy:
        print(f"NOWE_TJ_OD_DNIA={len(set(nowe_tj))}")
    print(f"FILES={len(set(path for path, *_ in claims))}")
    print(f"CLAIMS={len(claims)}")
    print(f"UNIQUE_CLAIMS={len({(year, pos) for *_, year, pos, _expected, _ze_zm in claims})}")
    print(f"VALID_TJ_CLAIMS={valid}")
    print(f"ALIASY_NAZW={aliasy_uzyte}   # F-148(a): nazwa robocza rozstrzygnięta w references/ALIASY-NAZW-AKTOW.md")
    print(f"AKT_PIERWOTNY_ZE_ZM={pierwotne_ze_zm}   # „ze zm.” w mapie: akt bez ogłoszonego t.j.")
    print(f"AKT_PIERWOTNY_OPISANY={pierwotne_opisane}   # F-148(b): numer opisany w wierszu jako akt pierwotny obok t.j.")
    print(f"POKRYTE_SASIEDZTWEM={pokryte_sasiedztwem}   # F-148(b): nowszy t.j. tego samego aktu powołany w promieniu {OKNO_SASIEDZTWA} wierszy")
    print(f"PROBLEMS={len(problems)}")
    for kind, year, pos, path, lineno, detail, line in problems:
        print(f"{kind}\tDz.U. {year} poz. {pos}\t{path}:{lineno}\t{detail}\t{line.strip()}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
