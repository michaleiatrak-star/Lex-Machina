#!/usr/bin/env python3
"""Kontrola odwrotna (METODYKA W-2): od nowo ogłoszonych aktów do modułów DR.

`check_nowelizacje.py` idzie od modułu do „Akty zmieniające” aktu bazowego — a ELI dopisuje to
powiązanie z opóźnieniem. Tu kierunek jest odwrotny: każda ustawa i każdy akt zmieniający ogłoszony
od --od (domyślnie 120 dni) → akty, które zmienia, według (1) jej własnych metadanych i (2) jej
tekstu („Art. N. W ustawie … (Dz. U. z RRRR r. poz. N …)”) → moduły oparte na tych aktach.
  ODWROTNA_BRAK          moduł nie odnotowuje nowelizacji w wierszu aktu (obsługa: W-2…W-6)
Pomija zmiany, których data wejścia i ogłoszenia poprzedza stan prawny t.j. modułu, oraz pary z JUR:korekty-eli.
Kod wyjścia: 0 brak znalezisk, 1 znaleziska, 2 błąd ELI.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import tempfile
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_nowelizacje import API, KOREKTY, amendment_text, collective_until, eli_json, expand_tags, short  # noqa: E402
from check_uchylone import monitored_acts  # noqa: E402

# Jednostka zmieniająca: „Art. 6. W ustawie z dnia … – Tytuł (Dz. U. z 2025 r. poz. 1226, z późn. zm.) …”.
ZMIENIA_RE = re.compile(r"Art\.\s*\d+[a-z]*\.\s*(?:1\.\s*)?W\s+(?:ustawie|Kodeksie|dekrecie|rozporządzeniu)[^()]{3,400}?\(([^)]{5,400})\)")
PUBL_RE = re.compile(r"\s*Dz\.\s*U\.\s*(?:z\s*)?(?:(\d{4})\s*r\.\s*)?(?:Nr\s*\d+,?\s*)?poz\.\s*(\d+)")


def zmieniane_z_tekstu(text: str) -> set[str]:
    """Publikatory aktów zmienianych — pierwszy w nawiasie to t.j. albo tekst pierwotny aktu."""
    out = set()
    for m in ZMIENIA_RE.finditer(re.sub(r"\s+", " ", text)):
        p = PUBL_RE.match(m.group(1))
        if p:
            rok = p.group(1)
            if not rok:  # „(Dz. U. poz. 2005, z 2024 r. poz. 1572…)” — rok ogłoszenia = rok z daty aktu
                d = re.search(r"z dnia \d{1,2} \w+ (\d{4}) r", m.group(0))
                rok = d and d.group(1)
            if rok:
                out.add(f"DU/{rok}/{p.group(2)}")
    return out


def lista_roku(rok: int, cache: Path) -> list[dict]:
    out = cache / f"lista-DU-{rok}.json"
    if out.is_file() and dt.datetime.now().timestamp() - out.stat().st_mtime < 12 * 3600:
        return json.loads(out.read_text(encoding="utf-8"))
    with urllib.request.urlopen(f"{API}/DU/{rok}", timeout=120) as resp:
        items = json.loads(resp.read().decode("utf-8"))["items"]
    out.write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
    return items


def nowe_akty(od: str, dzis: str, cache: Path) -> list[dict]:
    items = [i for rok in range(int(od[:4]), int(dzis[:4]) + 1) for i in lista_roku(rok, cache)]
    return [i for i in items if od <= (i.get("promulgation") or i.get("announcementDate") or "") <= dzis
            and "jednolitego tekstu" not in i.get("title", "")
            and (i.get("type") == "Ustawa" or re.search(r"zmieniając", i.get("title", "")))]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--dzis", default=dt.date.today().isoformat())
    ap.add_argument("--od", help="akty ogłoszone od dnia (domyślnie 120 dni wstecz)")
    ap.add_argument("--cache", type=Path, default=Path(tempfile.gettempdir()) / "eli-json-cache")
    a = ap.parse_args()
    a.cache.mkdir(parents=True, exist_ok=True)
    od = a.od or (dt.date.fromisoformat(a.dzis) - dt.timedelta(days=120)).isoformat()
    bledy = 0

    # Akt modułu → wszystkie jego publikatory (bazowy i kolejne t.j.): nowelizacja cytuje bywa starszy.
    moduly: dict[str, list] = {}
    for f in sorted(p for d in a.root.glob("dr-*") for p in (d / "modules").rglob("*.md")):
        lines = f.read_text(encoding="utf-8").splitlines()
        for y, p in monitored_acts(lines):
            moduly.setdefault(f"DU/{y}/{p}", []).append((str(f.relative_to(a.root)), lines[:45]))

    def metryka(tj: str):
        d = eli_json(tj, a.cache)
        base = next((r["id"] for r in d.get("references", {}).get("Tekst jednolity dla aktu", [])), tj)
        b = eli_json(base, a.cache) if base != tj else d
        publ = {tj, base} | {r["id"] for r in b.get("references", {}).get("Inf. o tekście jednolitym", [])}
        stan = min(x for x in (d.get("legalStatusDate"), d.get("promulgation"), d.get("announcementDate")) if x)
        return base, publ, stan

    def akt(i: dict):
        d = eli_json(i["ELI"], a.cache)
        z = {r["id"]: r.get("date") or "" for r in d.get("references", {}).get("Akty zmienione", [])}
        if i.get("type") == "Ustawa":
            for p in zmieniane_z_tekstu(amendment_text(i["ELI"], a.cache)):
                z.setdefault(p, "")
        return d, z

    def bezpiecznie(fn, x):
        try:
            return fn(x), None
        except Exception as exc:  # fail-closed
            return None, exc

    akty = nowe_akty(od, a.dzis, a.cache)
    with ThreadPoolExecutor(8) as ex:
        metryki = dict(zip(moduly, ex.map(lambda t: bezpiecznie(metryka, t), list(moduly))))
        nowe = list(zip(akty, ex.map(lambda i: bezpiecznie(akt, i), akty)))
    po_publ: dict[str, set] = {}
    for tj, (m, err) in metryki.items():
        if err:
            print(f"ELI_ERROR\t{tj}\t{err}")
            bledy += 1
            continue
        for p in m[1]:
            po_publ.setdefault(p, set()).add(tj)

    zle = {(k["zmieniajacy"], k["w_eli"]) for k in KOREKTY}
    n = 0
    for i, (wynik, err) in nowe:
        if err:
            print(f"ELI_ERROR\t{i['ELI']}\t{err}")
            bledy += 1
            continue
        d, zmieniane = wynik
        cid, prom = i["ELI"], d.get("promulgation") or d.get("announcementDate") or ""
        tag = short(cid)
        for tj in sorted({t for p in zmieniane for t in po_publ.get(p, ())}):
            base, publ, stan = metryki[tj][0]
            if cid in publ or (cid, base) in zle:
                continue
            data = next((zmieniane[p] for p in publ if zmieniane.get(p)), "") or d.get("entryIntoForce") or ""
            if prom < stan and data <= a.dzis:
                continue  # ujęta w t.j.
            y, p = tag.split("/")
            for rel, head in moduly[tj]:
                wiersze = "\n".join(ln for ln in head if re.search(rf"\b{tj[3:7]}(?:\s*r\.)?\s*poz\.\s*{tj[8:]}\b|\b{tj[3:]}\b", ln))
                if tag in expand_tags(wiersze) or re.search(rf"{y}\s*poz\.\s*{p}\b", wiersze):
                    continue
                if base == tj and collective_until(wiersze, [(cid, data, prom, "")]) > prom:
                    continue
                n += 1
                print(f"ODWROTNA_BRAK\t{rel}\t{tj}\t{tag} od {data}\t{d.get('title', '')[:110]}")
    print(f"OD={od} NOWE_AKTY={len(akty)} AKTY_MODULOW={len(moduly)} ZNALEZISKA={n} BLEDY_ELI={bledy}")
    return 2 if bledy else (1 if n else 0)


if __name__ == "__main__":
    sys.exit(main())
