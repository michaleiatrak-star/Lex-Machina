#!/usr/bin/env python3
"""T60 — test różnicowy artykułów przy zmianie tekstu jednolitego (METODYKA-MODULY-DR W-10).

Nowy t.j. podmienia w module numer Dz.U.; treść modułu zostaje stara. Test porównuje poprzedni t.j. z nowym
artykuł po artykule (i ustęp po ustępie) i wskazuje wiersze modułów, które powołują zmienioną jednostkę.
Bez różnicy brzmienia wiersza nie trzeba czytać ponownie.

  --sprawdz-eli [--akt RRRR/poz ...] [--skill dr-XX ...] [--wszystkie]   (ELI) t.j. spoza rejestru
                [--od RRRR/poz]  porównanie jednego --akt z wybranym starszym t.j.
                [--zapisz [--odczyt wartosci]]  wpis do rejestru po odczytaniu wskazanych wierszy (odmowa przy
                                 STARA_WARTOSC/BRAK_ARTYKULU); „wartosci” = przeczytano tylko wiersze z wartościami
                [--zapisz-czyste] wpis tylko t.j., których zmiany nie dotykają żadnego wiersza (automat)
  --sprawdz                       (offline) t.j. z nagłówków modułów bez przeglądu różnicowego

Znaleziska:
  STARA_WARTOSC       wiersz podaje termin/procent/kwotę z poprzedniego brzmienia, której nowe nie zawiera
  BRAK_ARTYKULU       powołany artykuł był w poprzednim t.j., w nowym go nie ma albo jest uchylony
  ZMIENIONY_PRZEPIS   powołana jednostka ma nowe brzmienie: przeczytaj i porównaj z wierszem

Granice: wykrywa przeterminowanie, nie błąd obecny w module od początku (to kontrola_tresci.py, W-9);
akty bez artykułów (rozporządzenia z §) i pierwszy t.j. aktu — poza zakresem (liczone w podsumowaniu).
Rejestr: `references/ROZNICE-TJ.json` {t.j.: {poprzedni, data, zmienione, wiersze, odczyt}}.
Kod wyjścia: 0 brak, 1 znaleziska, 2 błąd ELI.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_nowelizacje import eli_json  # noqa: E402
from check_uchylone import header_acts, monitored_acts  # noqa: E402
from kontrola_tresci import POMIN, Akt, BrakArtykulow, nowele, powolania, rowne, wartosci  # noqa: E402

REJESTR = Path("audyt-systemu-v4/references/ROZNICE-TJ.json")
PRZYPIS = re.compile(r"\d+\)\s*(?:Ze zmian|Dodan|W brzmieniu|Uchylon|Przez art|Zmiany tekstu|Obecnie|Na podstawie|Oznaczenie|Wprowadzenie|Zdanie"
                     r"|Skreślon|Zmian|Utracił|Wszed)[^§]*?(?:odnośniku \d+[a-z]?\s*\.?|w życie z dniem \d+ \w+ \d{4} r\.|z mocą od dnia \d+ \w+ \d{4} r\.)")
UST_RE = re.compile(r"(?:^|\s)(?:§\s*)?(\d{1,3}[a-z]{0,3}(?:_\d+)?)\.\s*(?:\d+\)\s*)?(?=[A-ZŁŚŻŹĆĄ(„])")


def norm(tekst: str) -> str:
    """Brzmienie bez przypisów, publikatorów innych ustaw, numerów odnośników, odstępów i interpunkcji."""
    t = PRZYPIS.sub(" ", re.sub(r"<[^>]*>|<\w+[^>]*$", " ", tekst))
    for _ in range(2):
        t = re.sub(r"\([^()]*Dz\s*\.\s*U[^()]*\)", " ", t)
    t = re.sub(r"\bpoz\. \d+(?:(?:,| i| oraz) \d+)*", " ", t)
    t = re.sub(r"(?<=\D)\d{1,3}\s?\)", " ", t)
    return re.sub(r"[^\wąćęłńóśźż%]+|_", "", t.lower())


def ustepy(tekst: str) -> dict[str, str]:
    m = list(UST_RE.finditer(re.sub(r"^\s*Art\.\s*\S+\s", " ", tekst)))
    t = re.sub(r"^\s*Art\.\s*\S+\s", " ", tekst)
    out: dict[str, str] = {}
    for i, x in enumerate(m):
        out.setdefault(x[1], t[x.end():m[i + 1].start() if i + 1 < len(m) else len(t)])
    return out


def roznice(stary: Akt, nowy: Akt) -> dict[str, dict]:
    """art -> {rodzaj: tekst|wartosc|brak, usuniete: wartości tylko w starym, dodane, ustepy: zmienione|None}."""
    out = {}
    indeks = {k.replace("_", ""): k for k in nowy.art if "_" in k}  # „4241” ze starszego PDF = 424¹
    for art, a in stary.art.items():
        if art not in nowy.art and indeks.get(art) and indeks[art] not in stary.art:
            art = indeks[art]
        b = nowy.tekst(art)
        if b is None or (len(b) < 60 and "uchylony" in b and "uchylony" not in a[:60]):
            out[art] = {"rodzaj": "brak", "usuniete": [], "dodane": [], "ustepy": None}
            continue
        if norm(a) == norm(b):
            continue
        va, vb = wartosci(a, luzno=True), nowy.wartosci(art)
        us = [v for v in va if not rowne(v, vb)]
        dod = [v for v in vb if not rowne(v, va)]
        ua, ub = ustepy(a), ustepy(b)
        zm = sorted(u for u in set(ua) | set(ub) if norm(ua.get(u, "")) != norm(ub.get(u, ""))) if ua and ub else None
        out[art] = {"rodzaj": "wartosc" if us or dod else "tekst", "usuniete": us, "dodane": dod, "ustepy": zm or None}
    return out


def poprzedni_tj(akt: str, cache: Path) -> str | None:
    refs = eli_json(akt, cache)["references"]
    baza = [x["id"] for x in refs.get("Tekst jednolity dla aktu", [])]
    if not baza:
        return None
    nr = lambda s: tuple(map(int, s.split("/")[1:]))  # noqa: E731
    lista = [x["id"] for x in eli_json(baza[0], cache)["references"].get("Inf. o tekście jednolitym", []) if x["id"].startswith("DU/")]
    return max((x for x in lista if nr(x) < nr(akt)), key=nr, default=None)


def para(stary: str, nowy: str, cache: Path) -> dict[str, dict]:
    k = lambda s: tuple(s.split("/")[1:])  # noqa: E731
    a, b = Akt(k(stary), cache), Akt(k(nowy), cache)
    if a.zrodlo != b.zrodlo:  # HTML z PDF daje różnice formatu, nie brzmienia
        a, b = Akt(k(stary), cache, pdf=True), Akt(k(nowy), cache, pdf=True)
    return roznice(a, b)


def _praca(x):
    nowy, stary, cache = x
    try:
        return nowy, stary, para(stary, nowy, cache), None
    except BrakArtykulow:
        return nowy, stary, None, None
    except Exception as exc:  # fail-closed
        return nowy, stary, None, f"{type(exc).__name__}: {exc}"


def wiersze(root: Path, pliki: list[Path], R: dict[str, dict], cache_n: Path) -> list[tuple]:
    out = []
    for f in pliki:
        ls = f.read_text(encoding="utf-8").splitlines()
        mon = monitored_acts(ls)
        if not any(f"DU/{a}/{b}" in R for a, b in mon):
            continue
        main, abbr = header_acts(ls)
        single = len(mon) == 1
        main = next(iter(mon)) if single else main
        head = "\n".join(ls[:30])
        for no, line in enumerate(ls, 1):
            if no <= 30 and line.startswith("**"):
                continue
            for act, art, ust, _, _ in dict.fromkeys((a, b, c, None, None) for a, b, c, *_ in powolania(line, main, abbr, single)[0]):
                akt = "/".join(("DU", *act))
                d = R.get(akt, {}).get(art)
                if not d:
                    continue
                if d["rodzaj"] == "brak":
                    if not POMIN.search(line):
                        out.append(("BRAK_ARTYKULU", str(f.relative_to(root)), no, akt, art, ust, "", line))
                    continue
                stare = [v for v in wartosci(line) if v in d["usuniete"]]
                if stare and not POMIN.search(line):
                    zm = wartosci(nowele(head, act, art, cache_n), luzno=True)
                    stare = [v for v in stare if not rowne(v, zm) and not any(x in wartosci(line) for x in d["dodane"])]
                    if stare:
                        out.append(("STARA_WARTOSC", str(f.relative_to(root)), no, akt, art, ust, ", ".join(f"{n:g} {k}" for k, n in stare), line))
                        continue
                if ust and d["ustepy"] is not None and ust not in d["ustepy"]:
                    continue
                out.append(("ZMIENIONY_PRZEPIS", str(f.relative_to(root)), no, akt, art, ust, d["rodzaj"], line))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    tryb = ap.add_mutually_exclusive_group(required=True)
    tryb.add_argument("--sprawdz-eli", action="store_true")
    tryb.add_argument("--sprawdz", action="store_true")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--akt", action="append", default=[])
    ap.add_argument("--od")
    ap.add_argument("--skill", action="append", default=[])
    ap.add_argument("--wszystkie", action="store_true", help="także t.j. już wpisane do rejestru")
    ap.add_argument("--zapisz", action="store_true")
    ap.add_argument("--zapisz-czyste", action="store_true")
    ap.add_argument("--odczyt", choices=("calosc", "wartosci"), default="calosc")
    ap.add_argument("--cache", type=Path, default=Path(tempfile.gettempdir()) / "eli-tj-cache")
    ap.add_argument("--cache-nowel", type=Path, default=Path(tempfile.gettempdir()) / "eli-json-cache")
    a = ap.parse_args()
    if a.od and len(a.akt) != 1:
        ap.error("--od wymaga jednego --akt")
    root = a.root.resolve()
    p = root / REJESTR
    rej = json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}
    pliki = sorted(f for d in root.glob("dr-*") if not a.skill or d.name in a.skill for f in (d / "modules").rglob("*.md"))
    akty: set[str] = set()
    for f in pliki:
        akty |= {f"DU/{y}/{n}" for y, n in monitored_acts(f.read_text(encoding="utf-8").splitlines())}
    if a.akt:
        akty &= {f"DU/{x}" for x in a.akt}
    nowe = sorted(x for x in akty if a.wszystkie or a.akt or x not in rej)
    if a.sprawdz:
        for x in nowe:
            print(f"TJ_BEZ_PRZEGLADU\t{x}\turuchom --sprawdz-eli --akt {x[3:]}")
        print(f"AKTY={len(akty)} BEZ_PRZEGLADU={len(nowe)}")
        return 1 if nowe else 0
    for c in (a.cache, a.cache_nowel):
        c.mkdir(parents=True, exist_ok=True)
    bledy = 0

    def poprz(x):
        try:
            return x, (f"DU/{a.od}" if a.od else poprzedni_tj(x, a.cache_nowel)), None
        except Exception as exc:
            return x, None, f"{type(exc).__name__}: {exc}"

    pary, bez = [], []
    with ThreadPoolExecutor(4) as ex:
        for x, s, blad in ex.map(poprz, nowe):
            if blad:
                print(f"ELI_ERROR\t{x}\t{blad}")
                bledy += 1
            elif s:
                pary.append((x, s, a.cache))
            else:
                bez.append(x)
    R, stare, poza = {}, {}, []
    with ProcessPoolExecutor(4) as ex:
        for x, s, d, blad in ex.map(_praca, pary, chunksize=2):
            if blad:
                print(f"ELI_ERROR\t{x}\t{s}\t{blad}")
                bledy += 1
            elif d is None:
                poza.append(x)
            else:
                R[x], stare[x] = d, s
    zn = wiersze(root, pliki, R, a.cache_nowel)
    kol = {"STARA_WARTOSC": 0, "BRAK_ARTYKULU": 1, "ZMIENIONY_PRZEPIS": 2}
    ile: dict[str, int] = {}
    for kod, rel, no, akt, art, ust, co, line in sorted(zn, key=lambda z: (kol[z[0]], z[1:3])):
        ile[akt] = ile.get(akt, 0) + 1
        print(f"{kod}\t{rel}:{no}\t{akt} (poprz. {stare[akt][3:]})\tart. {art}{' ust./§ ' + ust if ust else ''}\t{co}\t{line.strip()[:220]}")
    c = [sum(z[0] == k for z in zn) for k in kol]
    print(f"AKTY={len(nowe)} POROWNANE={len(R)} BEZ_POPRZEDNIEGO={len(bez)} BEZ_ARTYKULOW={len(poza)} ZMIENIONE_ART={sum(map(len, R.values()))} "
          f"STARA_WARTOSC={c[0]} BRAK_ARTYKULU={c[1]} ZMIENIONY_PRZEPIS={c[2]} BLEDY_ELI={bledy}")
    if a.zapisz and (c[0] or c[1]):
        print("ODMOWA ZAPISU: popraw wiersze STARA_WARTOSC i BRAK_ARTYKULU")
    elif (a.zapisz or a.zapisz_czyste) and not bledy:
        dzis = dt.date.today().isoformat()
        for x in nowe:
            if a.zapisz or not ile.get(x):
                rej[x] = {"poprzedni": stare.get(x), "data": dzis, "zmienione": len(R.get(x, {})), "wiersze": ile.get(x, 0),
                          **({"odczyt": a.odczyt} if ile.get(x) else {})}
        aktualne = {x for x in rej if x in akty} if not (a.akt or a.skill) else set(rej)
        p.write_text(json.dumps({k: rej[k] for k in sorted(aktualne)}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 2 if bledy else (1 if zn else 0)


if __name__ == "__main__":
    sys.exit(main())
