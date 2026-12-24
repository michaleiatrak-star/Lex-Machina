#!/usr/bin/env python3
"""T61 — pakiety prawa innych krajów: jurysdykcje/<kraj>/<skill>.

Prawo polskie ma własne kontrole (mapy Dz.U., ELI); pakiet innego kraju — tę jedną, offline:

  A. fasada z JURYSDYKCJA.md (dokładnie jedna w kraju): pola dostawcy, klucze o nazwach z manifestu PL,
     moduły na dysku, `prefiks-dziedzin` zgodny z katalogami;
  B. każdy skill: frontmatter (name = katalog, version, description do 200 znaków), do 200 plików;
  C. skill dziedzinowy: MAPA-AKTOW.md, każdy moduł w rejestrze SKILL.md i odwrotnie, moduł do 1000 wierszy;
  D. moduł: tabela „Akty” z adresem źródła, każde odwołanie [SKRÓT art. N] ma swój skrót w tabeli;
  E. żadnych polskich źródeł i skilli dziedzinowych (dr-NN, Dz.U., ISAP) w pakiecie innego kraju;
  F. ścieżki do modułów istnieją;
  G. schemat sekcji: gdy skill wykonawczy odsyła do sekcji modułu krajowego (`JUR:klucz`, sekcja „X”),
     moduł kraju ma nagłówek o tym samym kodzie albo nazwie; brak instytucji = treść „NIE DOTYCZY”.

Użycie: check_jurysdykcje_krajow.py [katalog_skilli]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from mapy_aktow_kraju import check as check_act_maps  # noqa: E402

HERE = Path(__file__).resolve()
ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parents[2]
KEY_ROW = re.compile(r"^\|\s*`JUR:([a-z0-9-]+)`\s*\|\s*`([^`]+)`\s*\|", re.M)
FIELD_ROW = re.compile(r"^\|\s*`([a-z][a-z0-9-]*)`\s*\|\s*`([^`]+)`\s*\|", re.M)
FIELDS = ("kraj", "nazwa", "jezyk", "waluta", "dziedziny", "prefiks-dziedzin", "weryfikacja-przepisow", "hierarchia-zrodel", "orzecznictwo")
REFERENCE = re.compile(r"\[([^\[\]|]{1,40}?) art\. [^\[\]]+\]")
POLISH = re.compile(r"\bdr-\d\d-[a-z]|\bDz\. ?U\.|\bisap\.sejm|api\.sejm\.gov\.pl", re.I)


TOOLS = ("shared", "prawny-router-v3", "analiz*", "pisma-*", "przes*", "orzecz*", "przew*", "raport*", "chron*")
SECTION = re.compile(r"JUR:([a-z0-9-]+)`?[\s,(→]{0,6}\(?(sekcja |§ ?)([^\n]*)")
CODE = re.compile(r"(?=\S*\d)[A-Z][A-Z0-9.\-]*[a-z]?$")


def section_name(raw):
    """Stała część nazwy sekcji: kod (SZ1, IP-2, OEK.3a), nazwa pliku albo tekst przed nawiasem i myślnikiem."""
    name = re.split(r" — | – |[(:]", raw.strip())[0].strip().rstrip(".,")
    first = name.split(" ")[0]
    return first if CODE.match(first) else name


def used_sections():
    """{klucz: {(sekcja, punkt wewnątrz): plik:wiersz}} ze skilli wykonawczych, wspólnych dla wszystkich krajów."""
    used = {}
    for pattern in TOOLS:
        for path in sorted(p for d in ROOT.glob(pattern) for p in d.rglob("*.md")):
            if "CHANGELOG" in path.name or "archiw" in path.as_posix().lower():
                continue
            for number, line in enumerate(read(path).splitlines(), 1):
                for match in SECTION.finditer(line):
                    rest = re.sub(r"\(„[^”]*”\)", "", match.group(3).split("JUR:")[0])
                    quoted = re.match(r"((?:[„\"][^”\"]+”?[, ]*)+)", rest)
                    if quoted:
                        names = re.findall(r"„([^”„]+)", rest[:quoted.end()])
                    elif match.group(2)[0] == "§":
                        names = [("" if n[0].isalpha() else "§") + n for n in re.findall(r"^([A-Z]*[\d.]*\d[a-z]?)", rest)]
                    else:
                        names = [n for n in re.findall(r"^([A-Z]+[\d.-]*[a-z]?)\b", rest) if CODE.match(n) or n.startswith("SP")]
                    for place, name in enumerate(names):
                        # pierwsza nazwa to nagłówek, kolejne to punkty w jego treści
                        used.setdefault(match.group(1), {}).setdefault((section_name(name), place > 0), f"{path.relative_to(ROOT).as_posix()}:{number}")
    return used


def missing_sections(keys, target, used):
    errors = []
    for key, sections in sorted(used.items()):
        if key not in keys or not target(keys[key]).is_file():
            continue
        text = read(target(keys[key]))
        heads = re.findall(r"^#{1,6} (.+)$", text, re.M)
        for (section, inside), where in sorted(sections.items()):
            wanted = re.compile(r"(?:^|(?<=[\s(/]))" + (r"(?:§ ?)?" + re.escape(section[1:]) if section[0] == "§" else re.escape(section)) + r"(?!\w)", re.I)
            if not any(wanted.search(head) for head in ([text] if inside else heads)):
                errors.append(f"G: JUR:{key} → {keys[key]}: brak sekcji „{section}” (odsyła {where})")
    return errors


def read(path):
    return path.read_text(encoding="utf-8")


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---", text, re.S)
    return dict(re.findall(r'^(name|version|description):\s*"?(.*?)"?\s*$', match.group(1), re.M)) if match else {}


def check_country(country, polish_keys, used):
    errors = []
    skills = {p.name: p for p in sorted(country.iterdir()) if p.is_dir()}
    facades = [p for p in skills.values() if (p / "JURYSDYKCJA.md").is_file()]
    if len(facades) != 1:
        return [f"A: {country.name}: fasad z JURYSDYKCJA.md {len(facades)}, ma być 1"], 0

    def target(relative):
        first, _, rest = relative.partition("/")
        return (skills[first] / rest if rest else skills[first]) if first in skills else ROOT / relative

    manifest = read(facades[0] / "JURYSDYKCJA.md")
    fields, keys = dict(FIELD_ROW.findall(manifest)), dict(KEY_ROW.findall(manifest))
    errors += [f"A: {country.name}: brak pola `{f}`" for f in FIELDS if not fields.get(f)]
    if fields.get("dziedziny") and not target(fields["dziedziny"]).is_file():
        errors.append(f"A: `dziedziny` → {fields['dziedziny']}: brak pliku")
    if fields.get("hierarchia-zrodel", "")[4:] not in keys:
        errors.append("A: `hierarchia-zrodel`: klucz spoza manifestu")
    for key, module in keys.items():
        if key not in polish_keys:
            errors.append(f"A: JUR:{key}: nazwy nie ma w manifeście PL")
        if not target(module).is_file():
            errors.append(f"A: JUR:{key} → {module}: brak modułu")

    errors += missing_sections(keys, target, used)

    prefix = fields.get("prefiks-dziedzin", "??")
    modules = {m.name for p in skills.values() for m in p.glob("*/*.md")}
    count = 0
    for name, skill in skills.items():
        files = [p for p in skill.rglob("*") if p.is_file()]
        if len(files) > 200:
            errors.append(f"B: {name}: {len(files)} plików")
        if not (skill / "SKILL.md").is_file():
            errors.append(f"B: {name}: brak SKILL.md")
            continue
        entry = read(skill / "SKILL.md")
        meta = frontmatter(entry)
        if meta.get("name") != name:
            errors.append(f"B: {name}: name „{meta.get('name')}”")
        if not meta.get("version") or not 0 < len(meta.get("description", "")) <= 200:
            errors.append(f"B: {name}: version albo description (1–200 znaków)")
        if skill != facades[0]:
            if not re.fullmatch(prefix + r"-\d\d-[a-z0-9-]+", name):
                errors.append(f"C: {name}: nazwa niezgodna z prefiksem `{prefix}`")
            if not (skill / "MAPA-AKTOW.md").is_file():
                errors.append(f"C: {name}: brak MAPA-AKTOW.md")
            on_disk = {p.name for p in (skill / "modules").glob("*.md")}
            listed = set(re.findall(r"`modules/([^`/]+\.md)`", entry))
            errors += [f"C: {name}: moduł {m} poza rejestrem SKILL.md" for m in sorted(on_disk - listed)]
            errors += [f"C: {name}: rejestr wskazuje brakujący {m}" for m in sorted(listed - on_disk)]
        for path in files:
            if path.suffix != ".md":
                continue
            text, where = read(path), path.relative_to(country).as_posix()
            if text.count("\n") > 1000 and path.name not in ("INDEKS-AKTOW.md", "MAPA-AKTOW.md"):
                errors.append(f"C: {where}: ponad 1000 wierszy")
            for number, line in enumerate(text.splitlines(), 1):
                if POLISH.search(line):
                    errors.append(f"E: {where}:{number}: polskie źródło albo skill")
            for ref in set(re.findall(r"`((?:%s-\d\d-[a-z0-9-]+|%s)/[^`…]+\.md)`" % (prefix, facades[0].name), text)):
                if "XX" not in ref and not target(ref).is_file():
                    errors.append(f"F: {where}: {ref}: brak pliku")
            for ref in set(re.findall(r"`(?:%s-\d\d-…/)?(?:modules/)?(mod-[a-z0-9-]+)(?:\.md)?`" % prefix, text)):
                if ref + ".md" not in modules:
                    errors.append(f"F: {where}: {ref}: brak modułu")
            if path.parent == skill:
                continue
            count += 1
            acts = {m.strip("`* ") for m in re.findall(r"^\|\s*([^|]+?)\s*\|[^\n]*https://", text, re.M)}
            if path.parent.name == "modules" and not acts:
                errors.append(f"D: {where}: brak tabeli „Akty” z adresem źródła")
            for short in sorted({m.strip() for m in REFERENCE.findall(text)} - acts):
                if path.parent.name == "modules" or acts:
                    errors.append(f"D: {where}: skrót „{short}” spoza tabeli „Akty”")
    return errors, count


def main():
    polish = {k for k, _ in KEY_ROW.findall(read(ROOT / "prawo-polskie-v2" / "JURYSDYKCJA.md"))}
    base = ROOT / "jurysdykcje"
    countries = sorted(p for p in base.iterdir() if p.is_dir()) if base.is_dir() else []
    used = used_sections()
    errors, modules = [], 0
    for country in countries:
        found, count = check_country(country, polish, used)
        errors += found + check_act_maps(country)
        modules += count
    print(f"T61: kraje {len(countries)}, moduły {modules}, wywoływane sekcje {sum(map(len, used.values()))}")
    for error in errors:
        print("  ✗ " + error)
    print("WYNIK T61: " + ("FAIL" if errors else "PASS"))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
