#!/usr/bin/env python3
"""T53 — korekty błędnych powiązań aktów w ELI (moduł klucza `JUR:korekty-eli`).

Rejestr (prawo-polskie-v2/krajowe/shared/KOREKTY-ELI.md): akt zmieniający, akt, któremu ELI błędnie
przypisuje zmianę, akt zmieniany według tekstu w Dz.U., data wejścia w życie z tekstu i dowód (cytat).
`apply()` stosuje go w check_nowelizacje.changes_after — wszędzie, gdzie liczy się nowelizacje po t.j.

  --sprawdz   (offline, regresja T53) FAIL: zły identyfikator, data, pusty dowód, powtórzona para (akt zmieniający, „W ELI”).
              „W ELI” = „Poprawnie”: korekta samej daty zmiany (powiązanie dobre, data w /references błędna).
  --eli       (ELI) KOREKTA_ZBEDNA: ELI nie wiąże już zmiany z aktem „W ELI” (usunąć wiersz);
              PODEJRZANE_POWIAZANIE: rozporządzenie „zmieniające rozporządzenie w sprawie X” powiązane
              z aktem o innym tytule (akty bazowe z pamięci podręcznej ELI, --cache);
              DATA_ROZBIEZNA: data zmiany w /references różna od entryIntoForce aktu zmieniającego
              (ogłoszonego w ostatnich 120 dniach, bez „z wyjątkiem…” w przepisie o wejściu w życie).

Kod wyjścia: 0 brak znalezisk, 1 znaleziska/FAIL, 2 błąd ELI.
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import os
import re
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lex_common import modul_jurysdykcji  # noqa: E402

KLUCZ = "JUR:korekty-eli"
DATY_DNI = 120  # DATA_ROZBIEZNA: tylko akty ogłoszone ostatnio (starsze pary nie są przeglądane)
DOMYSLNY = "prawo-polskie-v2/krajowe/shared/KOREKTY-ELI.md"
ID = re.compile(r"^DU/\d{4}/\d+$")
WIERSZ = re.compile(r"^\|\s*(DU/[^|]*?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|\s*$")


def plik(root: Path) -> Path:
    return Path(root) / (modul_jurysdykcji(str(root), KLUCZ, DOMYSLNY) or DOMYSLNY)


def load(root: Path | None = None) -> list[dict]:
    root = Path(root) if root else Path(__file__).resolve().parents[2]
    path = plik(root)
    if not path.is_file():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = WIERSZ.match(line)
        if m:
            out.append(dict(zip(("zmieniajacy", "w_eli", "poprawnie", "data", "dowod", "stwierdzono"), m.groups())))
    return out


def apply(changes: list, base: str, legal: str, eli_json, cache, korekty: list[dict]) -> list:
    """changes: [(eli, data, ogłoszenie, tytuł)] dla aktu `base` (próg ogłoszenia: `legal`)."""
    out = list(changes)
    for k in korekty:
        # „W ELI” = „Poprawnie”: powiązanie dobre, błędna data zmiany w /references (zgł. 2026-12-21, pkt 4.2:
        # 2026/1412 → 2016/1372 z datą 2026-11-28, a § 3 i entryIntoForce: 2026-10-28). Data z tekstu aktu.
        if k["w_eli"] == k["poprawnie"]:
            if base == k["w_eli"]:
                out = [(c[0], k["data"], *c[2:]) if c[0] == k["zmieniajacy"] else c for c in out]
            continue
        if base == k["w_eli"]:
            out = [c for c in out if c[0] != k["zmieniajacy"]]
        elif base == k["poprawnie"] and all(c[0] != k["zmieniajacy"] for c in out):
            act = eli_json(k["zmieniajacy"], cache)
            prom = act.get("promulgation") or act.get("announcementDate") or ""
            if prom and prom >= legal:
                out.append((k["zmieniajacy"], k["data"], prom, act.get("title", "")))
    return sorted(out, key=lambda c: c[1])


def bledne_daty(root: Path, rows: list[dict]) -> list[tuple]:
    """Katalogi i nagłówki modułów z datą, którą korekta samej daty odrzuca („/references …: RRRR-MM-DD” w dowodzie)."""
    # Ta sama data bywa dobra dla innego aktu zmienianego tą samą ustawą (2026/1733: UOO od 2027-01-02,
    # PIT dopiero od 2027-06-19) — takiej pary po samym numerze nie da się rozstrzygnąć, więc się jej nie zgłasza.
    dobre = {(r["zmieniajacy"].removeprefix("DU/"), r["data"]) for r in rows}
    zle = set()
    for r in rows:
        m = re.search(r"/references[^;)]*?(\d{4}-\d{2}-\d{2})", r["dowod"])
        if r["w_eli"] == r["poprawnie"] and m and m.group(1) != r["data"]:
            zle.add((r["zmieniajacy"].removeprefix("DU/"), m.group(1)))
    zle = sorted(zle - dobre)
    out = []
    for path in sorted(Path(root).rglob("*.md")) if zle else []:
        if path.name != "KATALOG-TJ.md" and path.parent.name != "modules":
            continue
        text = path.read_text(encoding="utf-8")
        out += [(path.relative_to(root), akt, data) for akt, data in zle
                if f"{akt} od {data}" in text or f"{akt} [OD {data}" in text]
    return out


def sprawdz(root: Path) -> int:
    path = plik(root)
    if not path.is_file():
        print(f"FAIL\tbrak rejestru {path}")
        return 1
    rows, fails, seen = load(root), 0, set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("| DU/") and not WIERSZ.match(line):
            fails += 1
            print(f"FAIL\twiersz spoza formatu (6 kolumn): {line[:80]}")
    for r in rows:
        bledy = [f"zły identyfikator {r[k]}" for k in ("zmieniajacy", "w_eli", "poprawnie") if not ID.match(r[k])]
        for k in ("data", "stwierdzono"):
            try:
                dt.date.fromisoformat(r[k])
            except ValueError:
                bledy.append(f"zła data {r[k]!r}")
        if len(r["dowod"]) < 20:
            bledy.append("brak dowodu (cytat z tekstu aktu zmieniającego)")
        if (r["zmieniajacy"], r["w_eli"]) in seen:
            bledy.append("powtórzona para: akt zmieniający i akt „W ELI”")
        seen.add((r["zmieniajacy"], r["w_eli"]))
        for b in bledy:
            fails += 1
            print(f"FAIL\t{r['zmieniajacy']}\t{b}")
    for where, akt, data in bledne_daty(root, rows):
        fails += 1
        print(f"FAIL\t{akt}\t{where}: błędna data z ELI {data} mimo korekty w rejestrze")
    print(f"WYNIK T53: {'FAIL' if fails else 'PASS'} — korekty ELI {len(rows)}, błędy {fails}")
    return 1 if fails else 0


def _slowa(s: str) -> list[str]:
    return re.sub(r"[^a-ząćęłńóśźż0-9 ]", " ", s.lower()).split()


def podejrzane(cache: Path) -> list[tuple]:
    """Rozporządzenie zmieniające jedno rozporządzenie, którego przedmiot (tytuł) nie pasuje do aktu zmienionego."""
    out = []
    for rf in glob.glob(str(cache / "DU-*-references.json")):
        bf = rf.replace("-references.json", ".json")
        if not os.path.exists(bf):
            continue
        base = json.load(open(bf, encoding="utf-8"))
        tytul = set(_slowa(base.get("title", "")))
        for it in json.load(open(rf, encoding="utf-8")).get("Akty zmieniające", []):
            act = it.get("act", {}) if isinstance(it, dict) else {}
            t = (act.get("title") or "").replace("\n", " ")
            if not t.startswith("Rozporządzenie") or " oraz " in t or "niektórych" in t:
                continue
            m = re.search(r"(?:zmieniające|w sprawie zmiany) rozporządzeni\w+ (?:w sprawie )?(.+?)\.?$", t)
            klucz = [w for w in _slowa(m.group(1)) if len(w) > 3][:6] if m else []
            if len(klucz) >= 3 and sum(w in tytul for w in klucz) / len(klucz) < 0.5:
                out.append((act.get("ELI"), base.get("ELI"), t[:120]))
    return out


def _wyjatki(eli: str, cache: Path) -> bool:
    """Akt z różnymi datami wejścia w życie („z wyjątkiem…”): inna data wobec jednego z aktów jest prawidłowa."""
    from check_nowelizacje import amendment_text  # import w locie: check_nowelizacje importuje ten moduł
    try:
        t = re.sub(r"\s+", " ", amendment_text(eli, cache))
    except Exception:
        return False  # fail-closed: bez tekstu para zostaje do odczytu
    return any("wyjątkiem" in t[m.start():m.start() + 400] for m in re.finditer(r"wchodz[ią]\w* w życie", t))


def daty_rozbiezne(cache: Path, korekty: list[dict]) -> list[tuple]:
    """Data zmiany w /references aktu zmienionego różna od wejścia w życie aktu zmieniającego (oba z pamięci
    podręcznej ELI): do odczytu tekstu — przepisy o różnych terminach są poprawne, błąd danych ELI też się zdarza."""
    znane = {(k["zmieniajacy"], k["w_eli"]) for k in korekty}
    out = []
    od = (dt.date.today() - dt.timedelta(days=DATY_DNI)).isoformat()
    for rf in glob.glob(str(cache / "DU-*-references.json")):
        base = Path(rf).name[:-len("-references.json")].replace("-", "/")
        for it in json.load(open(rf, encoding="utf-8")).get("Akty zmieniające", []):
            act = it.get("act", {}) if isinstance(it, dict) else {}
            eli, data = act.get("ELI"), it.get("date") if isinstance(it, dict) else None
            af = cache / (str(eli).replace("/", "-") + ".json")
            if not eli or not data or (eli, base) in znane or not af.exists():
                continue
            zm = json.load(open(af, encoding="utf-8"))
            wejscie = zm.get("entryIntoForce")
            if (zm.get("promulgation") or zm.get("announcementDate") or "9") < od:
                continue
            if wejscie and data != wejscie and data < "2100" and not _wyjatki(str(eli), cache):
                out.append((eli, base, data, wejscie))
    return out


def eli_mode(root: Path, cache: Path) -> int:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from check_nowelizacje import eli_json  # noqa: E402
    cache.mkdir(parents=True, exist_ok=True)
    found = 0
    korekty = load(root)
    try:
        for k in korekty:
            refs = eli_json(k["w_eli"] + "/references", cache)
            ids = [(x.get("act") or {}).get("ELI") for x in refs.get("Akty zmieniające", [])]
            if k["w_eli"] == k["poprawnie"]:
                daty = [x.get("date") for x in refs.get("Akty zmieniające", []) if (x.get("act") or {}).get("ELI") == k["zmieniajacy"]]
                # Metadane aktu i /references bywają rozbieżne przez kilka dni po ogłoszeniu (2026/1799: tylko metadane).
                akt = eli_json(k["w_eli"], cache).get("references", {})
                daty += [x.get("date") for x in akt.get("Akty zmieniające", []) if x.get("id") == k["zmieniajacy"]]
                if not daty or all(d == k["data"] for d in daty):
                    found += 1
                    print(f"KOREKTA_ZBEDNA\t{k['zmieniajacy']}\tELI ma już datę {k['data']} dla {k['w_eli']} (albo brak powiązania): usunąć wiersz")
                continue
            if k["zmieniajacy"] not in ids:
                found += 1
                print(f"KOREKTA_ZBEDNA\t{k['zmieniajacy']}\tELI nie wiąże już zmiany z {k['w_eli']}: usunąć wiersz")
    except Exception as exc:
        print(f"ELI_ERROR\t{exc}")
        return 2
    znane = {(k["zmieniajacy"], k["w_eli"]) for k in korekty}
    for zm, base, t in podejrzane(cache):
        if (zm, base) not in znane:
            found += 1
            print(f"PODEJRZANE_POWIAZANIE\t{zm} -> {base}\t{t}")
    for zm, base, data, wejscie in daty_rozbiezne(cache, korekty):
        found += 1
        print(f"DATA_ROZBIEZNA\t{zm} -> {base}\t/references: {data}, entryIntoForce: {wejscie} — odczytaj przepis o wejściu w życie")
    print(f"KOREKTY={len(korekty)} ZNALEZISKA={found}")
    return 1 if found else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--sprawdz", action="store_true")
    mode.add_argument("--eli", action="store_true")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--cache", type=Path, default=Path(tempfile.gettempdir()) / "eli-json-cache")
    a = ap.parse_args()
    return sprawdz(a.root) if a.sprawdz else eli_mode(a.root, a.cache)


if __name__ == "__main__":
    sys.exit(main())
