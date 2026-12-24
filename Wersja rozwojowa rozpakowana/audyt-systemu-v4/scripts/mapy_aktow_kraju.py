#!/usr/bin/env python3
"""Mapy aktów pakietu kraju w układzie map polskich (dr-XX/MAPA-AKTOW.md i MAPA-POKRYCIA.md).

Dla `jurysdykcje/<kraj>/<xx-NN>/MAPA-AKTOW.md` zapisuje z modułów i z bazy prawa kraju aplikacji:
  - kolumny aktu jak w Polsce: Akt prawny / zakres | źródło bieżące | Moduł | Status bieżący;
  - „Zakres artykułów": wiersz akt + artykuły → moduł (aplikacja dobiera moduł po numerze artykułu);
  - migawkę stanu prawnego: zmiany znane bazie; „otwarte" = zmieniony artykuł, który moduł powołuje, a zmiany nie wymienia;
  - pokrycie: ile artykułów aktu powołują moduły (w Polsce osobny plik; tu sekcja — limit 200 plików pakietu).

  --kraj rwanda --baza law.sqlite [--data RRRR-MM-DD]   zapisuje mapy
  --kraj rwanda --sprawdz                               (offline) FAIL: moduł, którego nie ma mapa, wiersz do
                                                        nieistniejącego modułu, zakres niezgodny z modułem
Kod wyjścia: 0 zgodne, 1 FAIL.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
START, END = "<!-- migawka:start -->", "<!-- migawka:koniec -->"
HEAD = "| Akt prawny / zakres | Official Gazette / źródło bieżące | Moduł | Status bieżący |\n|---|---|---|---|\n"
ACT_ROW = re.compile(r"^\| (?P<abb>[^\W\d_a-z][\w-]{0,15}) \| (?P<name>[^|]+) \|.*?(?P<url>https?://\S*/view/doc/(?P<ref>\d+)/\d+)", re.M)
CITED = re.compile(r"(?<![\w-])([A-Z][\w-]{0,15}) art\. ([\d][^\];|A-Z]*)")


def articles(text: str) -> list[str]:
    """„5, 11, 107–110, 12 bis" -> kolejne artykuły (ustęp po numerze pomijany)."""
    out: list[str] = []
    for part in re.split(r",|\bi\b|\boraz\b", text):
        m = re.match(r"\s*(?:art\. )?(\d+)( (?:bis|ter|quater))?(?:\s*[–-]\s*(\d+))?", part)
        if not m:
            continue
        if m[3] and int(m[1]) < int(m[3]) <= int(m[1]) + 150:
            out += [str(n) for n in range(int(m[1]), int(m[3]) + 1)]
        else:
            out.append(m[1] + (m[2] or ""))
    return out


def order(article: str) -> tuple[int, str]:
    return int(article.split()[0]), article


def ranged(found: set[str]) -> str:
    out: list[str] = []
    run: list[int] = []

    def close() -> None:
        if run:
            out.append(str(run[0]) if len(run) == 1 else f"{run[0]}–{run[-1]}")
            run.clear()
    for item in sorted(found, key=order):
        if not item.isdigit():
            close(); out.append(item)
        elif run and int(item) == run[-1] + 1:
            run.append(int(item))
        else:
            close(); run.append(int(item))
    close()
    return ", ".join(out)


def modules(skill: Path) -> dict[str, dict]:
    """moduł -> {"ref -> (skrót, nazwa, url, artykuły)"}; części podzielonego modułu liczą się do indeksu."""
    out = {}
    for path in sorted((skill / "modules").glob("mod-*.md")):
        text = path.read_text(encoding="utf-8")
        parts = skill / "modules" / path.stem.removeprefix("mod-KK-")
        texts = [text] + ([p.read_text(encoding="utf-8") for p in sorted(parts.glob("*.md"))] if parts.is_dir() else [])
        acts: dict[str, dict] = {}
        for body in texts:
            named = {m["abb"]: m for m in ACT_ROW.finditer(body)}
            for abb, m in named.items():
                acts.setdefault(m["ref"], {"abb": abb, "name": m["name"].strip(), "url": m["url"], "art": set()})
            for abb, listed in CITED.findall(body):
                if abb in named:
                    acts[named[abb]["ref"]]["art"].update(articles(listed))
        out[path.stem] = {"acts": acts, "text": "\n".join(texts)}
    return out


def scope_rows(found: dict) -> list[str]:
    rows = []
    for module, item in found.items():
        for act in item["acts"].values():
            if act["art"]:
                rows.append(f"| {act['abb']} ({act['name'].replace('(', '').replace(')', '')}) — art. {ranged(act['art'])} | {act['url']} | `{module}` | treść w module |")
    return rows


def section(title: str, rows: list[str], note: str = "") -> str:
    return f"### {title}\n\n{note + chr(10) + chr(10) if note else ''}{HEAD}" + "\n".join(rows) + "\n"


def number(value: str) -> str:
    return value.split("|")[0]


def amended_articles(db: sqlite3.Connection, doc: int, target: str) -> set[str]:
    """Artykuły zmienianego aktu wymienione w przepisach aktu zmieniającego; pusty zbiór = nie ustalono."""
    first, year = target.split("/")[0], target.split("/")[1].split("|")[0]
    found: set[str] = set()
    for (body,) in db.execute("SELECT body FROM unit WHERE doc=? AND lang='en'", (doc,)):
        flat = re.sub(r"\s+", " ", body)[:700]
        for m in re.finditer(r"Articles?\s+((?:\d+(?: (?:bis|ter|quater))?(?:,? and |, )?)+)(?:(?!Article)[^“”«»]){0,60}?of (?:the )?(?:Organic )?Law\s*(?:n[°ºo.]*|No\.?)?\s*0*(\d+)\s*(?:bis|ter)?\s*/\s*(\d{4})", flat, re.I):
            if m[2] == re.match(r"\d+", first)[0] and m[3] == year:
                found.update(articles(m[1].replace(" and ", ", ")))
    return found


def write(country: Path, base: Path, day: str) -> None:
    db = sqlite3.connect(f"file:{base}?mode=ro", uri=True)
    docs = {r[0]: r[1:] for r in db.execute("SELECT ref, id, name, date, number, url, section FROM doc")}
    refs = {v[0]: k for k, v in docs.items()}
    changes: dict[str, list[tuple[str, str, str, int]]] = {}
    for num, date, target, kind, source in db.execute("SELECT doc.number, doc.date, link.target, link.kind, doc.id FROM link JOIN doc ON doc.id=link.doc WHERE doc.section='act' ORDER BY doc.date"):
        if num:
            changes.setdefault(target, []).append((number(num), date, kind, source))
    total = 0
    for skill in sorted(country.glob("[a-z][a-z]-[0-9][0-9]-*")):
        path = skill / "MAPA-AKTOW.md"
        text = path.read_text(encoding="utf-8")
        text = re.split(r"\n## Reguła użycia\n", text)[0]
        text = re.sub(r"\n### Zakres artykułów\n.*?(?=\n### )", "", text, flags=re.S)
        text = re.sub(r"^# (\S+) — .*", r"# \1 — Lokalna Mapa Aktów Prawnych", text, count=1, flags=re.M)
        out = []
        for line in text.rstrip("\n").split("\n"):
            cells = [c.strip() for c in line.split("|")[1:-1]]
            if cells == ["Akt prawny", "Official Gazette", "Gdzie w skillu", "Status", "Źródło"]:
                line = HEAD.split("\n")[0]
            elif cells and set("".join(cells)) <= {"-"} and len(cells) == 5:
                line = HEAD.split("\n")[1]
            elif len(cells) == 5 and cells[4].startswith("http"):
                line = f"| {cells[0]} | {cells[1]} — {cells[4]} | {cells[2]} | {cells[3]} |"
            ref = re.search(r"/view/doc/(\d+)/", line) if line.startswith("|") else None
            if ref and ref[1] in docs:
                # Zmiany z bazy przy akcie, jak „zm. 2026/1347" w mapach polskich.
                known = changes.get(docs[ref[1]][3] or "-", [])
                cells = [c.strip() for c in line.split("|")[1:-1]]
                cells[1] = re.sub(r"; zm\. [^—]*(?= — )", "", cells[1])
                amended = ", ".join(n for n, _, k, _ in known if k == "AMENDS")
                if amended:
                    cells[1] = cells[1].replace(" — ", f"; zm. {amended} — ", 1)
                line = f"| {' | '.join(cells)} |"
            out.append(line)
        text = "\n".join(out).rstrip("\n") + "\n"
        found = modules(skill)
        scope = section("Zakres artykułów", scope_rows(found), "Akt i artykuły powołane w module; skrót jak w tabeli „Akty” modułu. Przepisu spoza listy szukaj w tekście aktu.")
        first = text.find("\n### ", text.index("### Tematy") + 5)
        text = text[:first] + "\n" + scope + text[first:] if first > 0 else text + "\n" + scope
        snap, cover = [], []
        merged: dict[str, dict] = {}
        for module, item in found.items():
            for ref, act in item["acts"].items():
                entry = merged.setdefault(ref, {"act": act, "modules": {}, "art": set()})
                entry["modules"][module] = item
                entry["art"] |= act["art"]
        for ref, entry in sorted(merged.items(), key=lambda kv: kv[1]["act"]["name"]):
            if ref not in docs:
                continue
            doc_id, name, date, num, url, _ = docs[ref]
            label = f"{entry['act']['abb']} — {entry['act']['name']}"
            known = changes.get(num or "-", [])
            said = [f"{n} ({d}{'' if k == 'AMENDS' else ', uchyla' if k == 'REPEALS' else ', uchyla część'})" for n, d, k, _ in known]
            missing = []
            for n, _, _, source in known:
                touched = amended_articles(db, source, num)
                for module, item in entry["modules"].items():
                    said_there = re.search(rf"(?<!\d)0*{re.escape(n.split('/')[0])}\s*/\s*{re.escape(n.split('/')[1])}|/view/doc/{refs[source]}/", item["text"])
                    hit = touched & item["acts"][ref]["art"]
                    if not said_there and hit:
                        missing.append(f"{n} (art. {ranged(hit)}): `{module}`")
            total += len(missing)
            snap.append(f"| {label} | {', '.join(said) or '—'} | {', '.join(missing) or '—'} | {len(entry['modules'])} |")
            units = {re.sub(r"\D*(\d+).*", r"\1", u) for (u,) in db.execute("SELECT DISTINCT unit FROM unit WHERE doc=? AND lang='en'", (doc_id,)) if re.search(r"\d", u)}
            cited = {a.split()[0] for a in entry["art"]} & units if units else set()
            share = len(cited) / len(units) if units else 0
            grade = "pogłębione" if share >= 0.5 else "operacyjne" if share >= 0.15 else "wybrane przepisy" if cited else "tylko wzmianka"
            cover.append(f"| {label} | {f'{len(cited)} z {len(units)}' if units else 'brak tekstu w bazie'} | {grade} | {', '.join(f'`{m}`' for m in entry['modules'])} |")
        text = (
            text.rstrip("\n")
            + "\n\n## Reguła użycia\n\n- Mapa wskazuje akt i moduł, nie brzmienie: przepis odczytaj z portalu przed powołaniem.\n- Akt bez modułu („—”) ma tylko tekst w bazie kraju (`read_country_law`).\n- Sekcje „Zakres artykułów”, migawka i pokrycie zapisuje `audyt-systemu-v4/scripts/mapy_aktow_kraju.py`; nie poprawiaj ich ręcznie.\n"
            + "\n## Pokrycie treściowe\n\nLiczba artykułów aktu powołanych w modułach. „Pogłębione” od połowy, „operacyjne” od 15%; żaden stan nie oznacza omówienia całego aktu.\n\n| Akt | Artykuły powołane | Pokrycie | Moduły |\n|---|---|---|---|\n" + "\n".join(cover)
            + f"\n\n{START}\n## Migawka stanu prawnego\n\n**Zamknięcie stanu:** {day} — zmiany znane bazie prawa kraju (urzędowy portal). „Otwarte” = zmieniono artykuł, który moduł powołuje, a moduł tej zmiany nie wymienia; do wdrożenia.\n\n| Akt | Zmiany ogłoszone po akcie | Otwarte w modułach | Moduły |\n|---|---|---|---|\n" + "\n".join(snap) + f"\n{END}\n"
        )
        path.write_text(text, encoding="utf-8")
    print(f"zapisano mapy; otwarte pozycje: {total}")


def check(country: Path) -> list[str]:
    """Rozbieżności map z modułami (offline; wołane też przez T61)."""
    fails = []
    for skill in sorted(country.glob("[a-z][a-z]-[0-9][0-9]-*")):
        text = (skill / "MAPA-AKTOW.md").read_text(encoding="utf-8")
        found = modules(skill)
        for module in found:
            if f"`{module}`" not in text:
                fails.append(f"{skill.name}: mapa nie wymienia {module}")
        for owner, module in re.findall(r"`(?:([a-z]{2}-\d{2}-[a-z0-9-]+)/(?:modules/)?)?(mod-[\w-]+)`", text):
            if not (country / (owner or skill.name) / "modules" / f"{module}.md").exists():
                fails.append(f"{skill.name}: brak modułu {owner + '/' if owner else ''}{module}")
        for row in scope_rows(found):
            if row not in text:
                fails.append(f"{skill.name}: zakres niezgodny z modułem: {row[:90]}")
        for wanted in ("## Migawka stanu prawnego", "## Pokrycie treściowe", "## Reguła użycia"):
            if wanted not in text:
                fails.append(f"{skill.name}: brak sekcji {wanted}")
    return fails


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--kraj", required=True)
    p.add_argument("--baza", type=Path)
    p.add_argument("--data", default=dt.date.today().isoformat())
    p.add_argument("--sprawdz", action="store_true")
    a = p.parse_args()
    folder = ROOT / "jurysdykcje" / a.kraj
    if a.baza and not a.sprawdz:
        write(folder, a.baza, a.data)
    problems = check(folder)
    print("\n".join(problems) or "mapy aktów kraju: zgodne z modułami")
    sys.exit(1 if problems else 0)
