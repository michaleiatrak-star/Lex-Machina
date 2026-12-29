#!/usr/bin/env python3
"""T52 — migawka stanu prawnego: zamknięcie stanu t.j. i nowelizacji na datę (METODYKA-MODULY-DR W-8).

Migawka DR (sekcja `<!-- migawka:start -->` w `dr-XX/MAPA-AKTOW.md`): data zamknięcia, każdy t.j.
z nagłówków modułów, nowelizacje po nim znane w ELI w tym dniu i otwarte pozycje (nowelizacje
nieodnotowane w nagłówku co najmniej jednego modułu). Migawka systemu (ta sama sekcja
w `prawo-polskie-v2/ROUTING-MAP.md`): data każdej DR; data systemu = najstarsza migawka DR.
Kolejne sprawdzenie bada tylko to, co ELI ogłosiło po dacie migawki.

  --zamknij [--skill dr-XX ...] [--data RRRR-MM-DD]   (ELI) zapisuje migawkę DR i mapę systemu
  --od-migawki [--skill dr-XX ...]                    (ELI) zmiany od daty migawki:
        NOWY_TJ_OD_MIGAWKI       nowszy t.j. niż w migawce
        NOWELIZACJA_OD_MIGAWKI   akt zmieniający spoza migawki (ogłoszony po jej dacie)
        WESZLA_OD_MIGAWKI        nowelizacja z migawki weszła w życie po jej dacie (wdrożyć brzmienie)
  --sprawdz                                          (offline, regresja T52) FAIL, gdy:
        brak migawki DR albo mapy systemu, zła data, zbiór t.j. migawki różny od nagłówków
        modułów (moduł zmieniony bez zamknięcia migawki), mapa systemu niezgodna z migawkami DR.
        WARN (bez FAIL): migawka starsza niż 31 dni, otwarte pozycje.

Kod wyjścia: 0 brak znalezisk/FAIL, 1 znaleziska/FAIL, 2 błąd ELI.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_nowelizacje import _gate, changes_after, eli_json, expand_tags, monitored_acts, short  # noqa: E402

START, END = "<!-- migawka:start -->", "<!-- migawka:koniec -->"
BASE_IN_HEAD = re.compile(r"akt pierwotny[^:\n]{0,40}:\s*Dz\.U\.\s*(\d{4})\s*poz\.\s*(\d+)|Dz\.U\.\s*(\d{4})\s*poz\.\s*(\d+)\s*\(akt pierwotny")
TJ_IN_HEAD = re.compile(r"[Tt]ekst(?:u|em)? jednolit\w*\W{0,6}(?:Dz\.\s*U\.?\s*(?:z\s*)?)(\d{4})(?:\s*r\.)?\s*poz\.\s*(\d+)")
DATE_RE = re.compile(r"\*\*Zamknięcie stanu:\*\* (\d{4}-\d{2}-\d{2})")
ROW_RE = re.compile(r"^\| (DU/\d{4}/\d+) \| ([^|]*)\| ([^|]*)\| (\d+) \|$")
SYS_ROW_RE = re.compile(r"^\| (dr-[^ |]+) \| (\d{4}-\d{2}-\d{2}) \| (\d+) \| (\d+) \| (\d+) \|$")
MAX_AGE = 31
STAN_RE = re.compile(r"\*\*Stan prawny na dzień:\*\*\s*(\d{4}-\d{2}-\d{2})")
OD_ROKU = "2023-01-01"  # akt pierwotny bez daty stanu w module: zakres przeglądu od 2023 r.


def module_acts(root: Path, skill: str) -> dict[str, list[tuple[str, str]]]:
    """t.j. -> [(moduł, nagłówek)] — te same reguły co check_nowelizacje.py."""
    acts: dict[str, list[tuple[str, str]]] = {}
    for path in sorted((root / skill / "modules").rglob("*.md")):
        lines = path.read_text(encoding="utf-8").splitlines()
        head = "\n".join(lines[:30])
        found = monitored_acts(lines)
        found |= {(m.group(1), m.group(2)) for m in TJ_IN_HEAD.finditer(head)}
        found |= {(m.group(1) or m.group(3), m.group(2) or m.group(4)) for m in BASE_IN_HEAD.finditer(head)}
        for year, pos in found:
            acts.setdefault(f"DU/{year}/{pos}", []).append((path.relative_to(root / skill).as_posix(), head))
    return acts


def changes_for(act_id: str, cache: Path) -> dict:
    """changes_after() dla t.j.; dla aktu pierwotnego (bez t.j.): nowelizacje ogłoszone po jego
    ogłoszeniu (metoda datowa F-153) i t.j. ogłoszony od tego czasu (newer_tj)."""
    act = eli_json(act_id, cache)
    refs = act.get("references", {})
    if refs.get("Tekst jednolity dla aktu"):
        return changes_after(act_id, cache)
    prom = act.get("promulgation") or act.get("announcementDate") or ""
    out = {"base": act_id, "legal": prom, "newer_tj": [], "changes": []}
    base_refs = eli_json(act_id + "/references", cache)
    picked = _gate()._pick_tj(base_refs)
    if picked:  # akt ma t.j.: monitoruje się t.j., nie akt pierwotny
        out["base_tj"] = picked[2]
        return out
    by_addr = {}
    for it in (base_refs or {}).get("Akty zmieniające") or []:
        a = it.get("act") if isinstance(it, dict) and isinstance(it.get("act"), dict) else it
        if isinstance(a, dict) and a.get("ELI"):
            by_addr[a.get("displayAddress") or a["ELI"]] = a["ELI"]
    effective = {r["id"]: r.get("date") or "" for r in refs.get("Akty zmieniające", [])}
    for prom_c, addr, title in _gate().amendments_after(base_refs, prom):
        eli = by_addr.get(addr, addr)
        date = effective.get(eli) or eli_json(eli, cache).get("entryIntoForce") or ""
        out["changes"].append((eli, date, prom_c, title))
    out["changes"].sort(key=lambda c: c[1])
    return out


def skills(root: Path, chosen: list[str]) -> list[str]:
    return chosen or [d.name for d in sorted(root.glob("dr-*")) if (d / "MAPA-AKTOW.md").is_file()]


def replace_section(text: str, body: str) -> str:
    block = f"{START}\n{body.rstrip()}\n{END}"
    if START in text and END in text:
        return text[: text.index(START)] + block + text[text.index(END) + len(END):]
    return text.rstrip() + "\n\n" + block + "\n"


def section(text: str) -> str | None:
    if START in text and END in text:
        return text[text.index(START): text.index(END)]
    return None


def read_snapshot(map_file: Path) -> tuple[str | None, dict[str, tuple[str, str, int]]]:
    body = section(map_file.read_text(encoding="utf-8")) or ""
    date = DATE_RE.search(body)
    rows = {m.group(1): (m.group(2).strip(), m.group(3).strip(), int(m.group(4)))
            for m in map(ROW_RE.match, body.splitlines()) if m}
    return (date.group(1) if date else None), rows


def close(root: Path, chosen: list[str], day: str, cache: Path) -> int:
    errors = 0
    for skill in skills(root, chosen):
        rows = []
        acts = module_acts(root, skill)
        for tj_id, mods in sorted(acts.items(), key=lambda kv: tuple(map(int, kv[0].split("/")[1:]))):
            try:
                info = changes_for(tj_id, cache)
            except Exception as exc:  # fail-closed: bez ELI nie ma migawki
                print(f"ELI_ERROR\t{skill}\t{tj_id}\t{exc}")
                errors += 1
                continue
            if info.get("base_tj"):
                in_snapshot = info["base_tj"] in acts
                rows.append(f"| {tj_id} | akt bazowy — t.j. {info['base_tj']} | "
                            f"{'—' if in_snapshot else 'nowszy t.j.: ' + info['base_tj']} | {len(mods)} |")
                continue
            known = [c for c in info["changes"] if (c[2] or "") <= day]
            base_act = info["base"] == tj_id  # akt pierwotny bez t.j.

            def unnoted(c, head):
                y, p = short(c[0]).split("/")
                if short(c[0]) in expand_tags(head) or re.search(rf"{y}\s*poz\.\s*{p}\b", head):
                    return False
                if base_act:  # przed datą stanu prawnego modułu: objęte deklaracją autora (T45 D)
                    stan = STAN_RE.search(head)
                    return (c[2] or "") > (stan.group(1) if stan else OD_ROKU)
                return True
            shown = [c for c in known if not base_act or (c[2] or "") >= OD_ROKU]
            listed = ", ".join(f"{c[0]} (od {c[1] or '?'})" for c in shown) or "—"
            if len(shown) < len(known):
                listed += f" (+{len(known) - len(shown)} ogłoszonych przed {OD_ROKU[:4]} r.)"
            open_ = [c[0] for c in known if any(unnoted(c, head) for _m, head in mods)]
            if info["newer_tj"]:
                open_.append("nowszy t.j.: " + ", ".join(info["newer_tj"]))
            rows.append(f"| {tj_id} | {listed} | {', '.join(open_) or '—'} | {len(mods)} |")
        if errors:
            continue
        body = "\n".join([
            "## Migawka stanu prawnego",
            "",
            f"**Zamknięcie stanu:** {day} — teksty jednolite i nowelizacje po nich według ELI na ten dzień "
            "(`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie "
            f"bada akty ogłoszone od {day} włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku "
            "co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.",
            "",
            "| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |",
            "|---|---|---|---|",
            *rows,
        ])
        map_file = root / skill / "MAPA-AKTOW.md"
        map_file.write_text(replace_section(map_file.read_text(encoding="utf-8"), body), encoding="utf-8")
        print(f"MIGAWKA\t{skill}\t{day}\takty={len(rows)}\totwarte={sum(0 if r.split('|')[3].strip() == '—' else len(r.split('|')[3].split(', ')) for r in rows)}")
    write_system(root)
    return 2 if errors else 0


def system_rows(root: Path) -> list[str]:
    rows = []
    for skill in skills(root, []):
        date, snap = read_snapshot(root / skill / "MAPA-AKTOW.md")
        if not date:
            continue
        amendments = sum(r[0].count("(od ") for r in snap.values())
        open_ = sum(0 if r[1] == "—" else len(r[1].split(", ")) for r in snap.values())
        rows.append(f"| {skill} | {date} | {len(snap)} | {amendments} | {open_} |")
    return rows


def write_system(root: Path) -> None:
    rows = system_rows(root)
    oldest = min((r.split(" | ")[1] for r in rows), default="—")
    body = "\n".join([
        "## Migawka stanu prawnego systemu",
        "",
        f"**Zamknięcie stanu systemu:** {oldest} — najstarsza migawka dziedziny. Szczegóły i otwarte pozycje: "
        "sekcja „Migawka stanu prawnego” w `dr-XX/MAPA-AKTOW.md`. Kolejne sprawdzenie bada akty ogłoszone od daty "
        "migawki dziedziny włącznie (`audyt-systemu-v4/scripts/migawka_stanu.py --od-migawki`, METODYKA-MODULY-DR W-8).",
        "",
        "| Dziedzina | Zamknięcie stanu | Teksty jednolite | Nowelizacje po t.j. | Otwarte |",
        "|---|---|---:|---:|---:|",
        *rows,
    ])
    path = root / "prawo-polskie-v2" / "ROUTING-MAP.md"
    path.write_text(replace_section(path.read_text(encoding="utf-8"), body), encoding="utf-8")


def since(root: Path, chosen: list[str], today: str, cache: Path) -> int:
    found = errors = 0
    for skill in skills(root, chosen):
        date, snap = read_snapshot(root / skill / "MAPA-AKTOW.md")
        if not date:
            print(f"BRAK_MIGAWKI\t{skill}")
            found += 1
            continue
        for tj_id, (listed, _open, _n) in snap.items():
            if listed.startswith("akt bazowy"):
                continue
            try:
                info = changes_for(tj_id, cache)
            except Exception as exc:
                print(f"ELI_ERROR\t{skill}\t{tj_id}\t{exc}")
                errors += 1
                continue
            for newer in info["newer_tj"]:
                found += 1
                print(f"NOWY_TJ_OD_MIGAWKI\t{skill}\t{tj_id} -> {newer}\t{eli_json(newer, cache).get('title', '')[:100]}")
            for cid, eff, prom, title in info["changes"]:
                # Od dnia migawki włącznie: akt ogłoszony tego dnia po jej zamknięciu nie wypada z badania
                # (zgł. 2026-12-21: dzień zakończenia jest pierwszym dniem następnego badania).
                if (prom or "") >= date and cid not in listed:
                    found += 1
                    print(f"NOWELIZACJA_OD_MIGAWKI\t{skill}\t{tj_id}\t{cid} ogłoszona {prom} od {eff}\t{title[:100]}")
                # W dniu migawki: zmiana, która weszła tego dnia, była już ujęta przy zamykaniu.
                elif eff and date < eff <= today:
                    found += 1
                    print(f"WESZLA_OD_MIGAWKI\t{skill}\t{tj_id}\t{cid} od {eff} (migawka {date})")
    print(f"ZNALEZISKA_OD_MIGAWKI={found} BLEDY_ELI={errors}")
    return 2 if errors else (1 if found else 0)


def check(root: Path, today: str) -> int:
    fails, warns = [], []
    expected = {}
    for skill in skills(root, []):
        map_file = root / skill / "MAPA-AKTOW.md"
        date, snap = read_snapshot(map_file)
        if section(map_file.read_text(encoding="utf-8")) is None or not date:
            fails.append(f"{skill}: brak migawki stanu prawnego w MAPA-AKTOW.md")
            continue
        try:
            age = (dt.date.fromisoformat(today) - dt.date.fromisoformat(date)).days
        except ValueError:
            fails.append(f"{skill}: zła data migawki {date}")
            continue
        if age < 0:
            fails.append(f"{skill}: data migawki {date} późniejsza niż dziś ({today})")
        elif age > MAX_AGE:
            warns.append(f"{skill}: migawka z {date} ({age} dni) — uruchom --od-migawki i zamknij stan ponownie")
        acts = set(module_acts(root, skill))
        missing, extra = sorted(acts - set(snap)), sorted(set(snap) - acts)
        if missing:
            fails.append(f"{skill}: t.j. w nagłówkach modułów spoza migawki {date}: {', '.join(missing)} — zamknij migawkę ponownie")
        if extra:
            fails.append(f"{skill}: t.j. w migawce {date} bez modułu: {', '.join(extra)} — zamknij migawkę ponownie")
        open_ = sum(0 if r[1] == "—" else len(r[1].split(", ")) for r in snap.values())
        if open_:
            warns.append(f"{skill}: {open_} otwartych pozycji w migawce {date}")
        expected[skill] = date
    routing = root / "prawo-polskie-v2" / "ROUTING-MAP.md"
    body = section(routing.read_text(encoding="utf-8"))
    if body is None:
        fails.append("prawo-polskie-v2/ROUTING-MAP.md: brak migawki stanu prawnego systemu")
    else:
        rows = {m.group(1): m.group(2) for m in map(SYS_ROW_RE.match, body.splitlines()) if m}
        if rows != expected:
            diff = sorted(set(rows.items()) ^ set(expected.items()))
            fails.append(f"ROUTING-MAP: migawka systemu niezgodna z migawkami DR: {diff}")
        sys_date = re.search(r"\*\*Zamknięcie stanu systemu:\*\* (\S+)", body)
        if expected and (not sys_date or sys_date.group(1) != min(expected.values())):
            fails.append(f"ROUTING-MAP: data systemu ≠ najstarsza migawka DR ({min(expected.values())})")
    for w in warns:
        print(f"WARN\t{w}")
    for f in fails:
        print(f"FAIL\t{f}")
    print(f"WYNIK T52: {'FAIL' if fails else 'PASS'} — dziedziny {len(expected)}, FAIL {len(fails)}, WARN {len(warns)}")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--zamknij", action="store_true")
    mode.add_argument("--od-migawki", action="store_true")
    mode.add_argument("--sprawdz", action="store_true")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--skill", action="append", default=[])
    ap.add_argument("--data", default=dt.date.today().isoformat())
    ap.add_argument("--cache", type=Path, default=Path(tempfile.gettempdir()) / "eli-json-cache")
    args = ap.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    if args.zamknij:
        return close(args.root, args.skill, args.data, args.cache)
    if args.od_migawki:
        return since(args.root, args.skill, args.data, args.cache)
    return check(args.root, args.data)


if __name__ == "__main__":
    sys.exit(main())
