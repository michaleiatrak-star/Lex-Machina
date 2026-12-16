#!/usr/bin/env python3
"""T53 — korekty błędnych powiązań aktów w ELI (moduł klucza `JUR:korekty-eli`).

Rejestr (prawo-polskie-v2/krajowe/shared/KOREKTY-ELI.md): akt zmieniający, akt, któremu ELI błędnie
przypisuje zmianę, akt zmieniany według tekstu w Dz.U., data wejścia w życie z tekstu i dowód (cytat).
`apply()` stosuje go w check_nowelizacje.changes_after — wszędzie, gdzie liczy się nowelizacje po t.j.

  --sprawdz   (offline, regresja T53) FAIL: zły identyfikator, data, pusty dowód, „W ELI” = „Poprawnie”,
              powtórzony akt zmieniający.
  --eli       (ELI) KOREKTA_ZBEDNA: ELI nie wiąże już zmiany z aktem „W ELI” (usunąć wiersz);
              PODEJRZANE_POWIAZANIE: rozporządzenie „zmieniające rozporządzenie w sprawie X” powiązane
              z aktem o innym tytule (akty bazowe z pamięci podręcznej ELI, --cache).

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
        if base == k["w_eli"]:
            out = [c for c in out if c[0] != k["zmieniajacy"]]
        elif base == k["poprawnie"] and all(c[0] != k["zmieniajacy"] for c in out):
            act = eli_json(k["zmieniajacy"], cache)
            prom = act.get("promulgation") or act.get("announcementDate") or ""
            if prom and prom >= legal:
                out.append((k["zmieniajacy"], k["data"], prom, act.get("title", "")))
    return sorted(out, key=lambda c: c[1])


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
        if r["w_eli"] == r["poprawnie"]:
            bledy.append("„W ELI” = „Poprawnie”")
        if r["zmieniajacy"] in seen:
            bledy.append("powtórzony akt zmieniający")
        seen.add(r["zmieniajacy"])
        for b in bledy:
            fails += 1
            print(f"FAIL\t{r['zmieniajacy']}\t{b}")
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
