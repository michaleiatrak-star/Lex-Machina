#!/usr/bin/env python3
"""Nowelizacje po t.j. i zmiany z datą przyszłą dla modułów DR (metodyka W-2, W-4, W-5).

Dla modułu: akty z t.j. w nagłówku (30 wierszy, jak check_uchylone.py). Dla każdego t.j.
z ELI: akt bazowy, jego „Akty zmieniające” ogłoszone po stanie prawnym t.j.
(legalStatusDate) i data, od której każda zmiana działa wobec tego aktu.
Zgłasza:
  BRAK_NOWELIZACJI   nowelizacja po t.j. nieodnotowana w nagłówku modułu („RRRR/poz”)
  PRZEGLAD_STARY     nowelizacja ogłoszona od dnia (włącznie) „sprawdzone … RRRR-MM-DD” w nagłówku
  NOWY_TJ            jest nowszy t.j. niż w nagłówku (numer aktualizuje aktualizuj_tj.py)
  ZMIANA_WESZLA      znacznik „[OD RRRR-MM-DD: RRRR/poz]” z datą ≤ dziś: wdrożyć jako brzmienie
                     obowiązujące („w brzmieniu od RRRR-MM-DD”), dawne — jako „do RRRR-MM-DD”
  WESZLA_PO_PRZEGLADZIE  nowelizacja weszła w życie od dnia (włącznie) „sprawdzone …” modułu
  BRAK_NAGLOWKA_TJ   moduł bez rozpoznawalnego „t.j. Dz.U. RRRR poz. N” w nagłówku — nie da się go monitorować
                     (pomijany: „**Akt:** brak — moduł metodyczny …”)
  AKT_BEZ_WIERSZA    część wstępna modułu opiera się na t.j. ustawy, której nie ma w wierszu „**Akt:**” — monitoring
                     jej nie widzi: dodaj wiersz aktu
  BEZ_ZNACZNIKA      nowelizacja z datą przyszłą odnotowana w nagłówku bez „[OD RRRR-MM-DD: RRRR/poz]”
  BRAK_ZMIANY_PRZYSZLEJ_W_TJ  zmiana ogłoszona przed t.j. (w jego tekście jako brzmienie przyszłe) z datą
                     wejścia po dniu dzisiejszym, nieodnotowana w wierszu aktu nagłówka (W-5)
Raport monitoringu (--raport) wypisuje też wszystkie zmiany wchodzące po dniu dzisiejszym.
  ZAKRES_TYLKO_W_REJESTRZE, WIERSZ_TYLKO_W_REJESTRZE  uściślenie dopisane ręcznie w tabeli A rejestru, bez
                     odpowiednika w wierszu aktu modułu: zostaje w rejestrze i jest zgłaszane do przeniesienia
Ani przepisów przejściowych, ani treści zmian skrypt nie ocenia: to krok W-4 (człowiek/model
z brzmieniem nowelizacji z ELI).

--rejestr PLIK: utrzymuje `prawo-polskie-v2/krajowe/shared/REJESTR-ZMIAN-W-CZASIE.md` —
tabela A (zmiany nadchodzące) generowana od nowa, tabela B (przepisy czasowe) bez wierszy
z datą „Do” wcześniejszą niż dziś (USUNIETY_PRZEPIS_CZASOWY) i z kontrolą, że nowelizacja
istnieje w ELI (PRZEPIS_CZASOWY_BEZ_AKTU); tabela C (odczyt W-4) — każda nowelizacja z tabeli A
ma wiersz (BRAK_W4), wiersze nowelizacji spoza A i bez wierszy w B są usuwane. Dla brakującego
wiersza skrypt czyta nowelizację z ELI (artykuł zmieniający akt, przepisy przejściowe z odesłaniem
do niego, przepis o wejściu w życie z wyjątkami) i dopisuje wiersz „DO POTWIERDZENIA”
(W4_DO_POTWIERDZENIA, dopóki człowiek albo model nie zatwierdzi wyniku po odczycie).

--brak-zmian: zamiast modułów sprawdza we wszystkich plikach .md twierdzenia „brak zmian po t.j.”,
„zero nowelizacji po …” wobec ELI. BRAK_ZMIAN_NIEAKTUALNE: po t.j. najbliższym przed twierdzeniem są nowelizacje,
których wiersz nie wymienia. (Dodane 2026-12-24: monitoring czytał tylko nagłówki modułów, więc takie zapisy
w mapach i treści starzały się niezauważone.)

Kod wyjścia: 0 brak znalezisk, 1 znaleziska, 2 błąd ELI.
Użycie: check_nowelizacje.py --root "Wersja rozwojowa rozpakowana" [--skill dr-02-…]
        [--tylko-wskazania] [--raport plik.md] [pliki…]
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import tempfile
import urllib.request
from pathlib import Path

# Bez zapisu .pyc: __pycache__ jest śledzony w repozytorium (fałszywe „zmiany” skilli).
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_uchylone import monitored_acts, undeclared_acts, undeclared_acts  # noqa: E402
import korekty_eli  # noqa: E402

KOREKTY = korekty_eli.load()

API = "https://api.sejm.gov.pl/eli/acts"
CHECKED_RE = re.compile(r"sprawdzon\w*[^\n]{0,40}?(\d{4}-\d{2}-\d{2})", re.I)
CONVERTED = "Moduł wskazuje przepis"
MARK_RE = re.compile(r"\[OD (\d{4}-\d{2}-\d{2}): (\d{4})/(\d+)\]")  # format „wskazanie + kwalifikator”
STAGE_RE = re.compile(MARK_RE.pattern + r"\**(?:\s*—\s*((?:\([^()\n]*\)|[^;()\n|])+))?")


def eli_json(act_id: str, cache: Path) -> dict:
    out = cache / (act_id.replace("/", "-") + ".json")
    if out.is_file() and (dt.datetime.now().timestamp() - out.stat().st_mtime) < 12 * 3600:
        return json.loads(out.read_text(encoding="utf-8"))
    with urllib.request.urlopen(f"{API}/{act_id}", timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    out.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return data


def _gate():
    """Liczenie nowelizacji po t.j. z check_wyjatek_gate_eli.py (F-153/F-155: unia metody
    datowej i sekcji API) — jedno źródło reguły, jak w T24 check_nowelizacje_po_tj.py."""
    import importlib.util
    path = Path(__file__).resolve().parent / "check_wyjatek_gate_eli.py"
    spec = importlib.util.spec_from_file_location("wyjgate", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


GATE = None


def changes_after(tj_id: str, cache: Path) -> dict:
    """{'base','legal','newer_tj':[ids], 'changes':[(id, date_for_act, promulgation, title)]}"""
    global GATE
    GATE = GATE or _gate()
    tj = eli_json(tj_id, cache)
    refs = tj.get("references", {})
    base = next((r["id"] for r in refs.get("Tekst jednolity dla aktu", [])), None)
    # Próg: wcześniejsza z dat — stan prawny t.j. albo ogłoszenie (zmiana ogłoszona między nimi
    # nie jest w t.j.).
    legal = min(d for d in (tj.get("legalStatusDate"), tj.get("promulgation"), tj.get("announcementDate")) if d)
    out = {"base": base, "legal": legal, "newer_tj": [], "changes": [], "future_in_tj": []}
    if not base:
        # Akt pierwotny bez t.j.: sam jest aktem bazowym — liczą się wszystkie jego nowelizacje.
        if "Akty zmienione" in refs and "jednolitego tekstu" in (tj.get("title") or ""):
            return out
        out["base"] = tj_id
        out["original"] = True
        out["newer_tj"] = [r["id"] for r in refs.get("Inf. o tekście jednolitym", [])]
        wrong = {k["zmieniajacy"] for k in KOREKTY if k["w_eli"] == tj_id != k["poprawnie"]}
        for it in refs.get("Akty zmieniające", []):
            if it.get("id") and it["id"] not in wrong:
                act = eli_json(it["id"], cache)
                out["changes"].append((it["id"], it.get("date") or act.get("entryIntoForce") or "",
                                       act.get("promulgation") or act.get("announcementDate") or "", act.get("title", "")))
        return out
    b = eli_json(base, cache)
    brefs = b.get("references", {})
    for r in brefs.get("Inf. o tekście jednolitym", []):
        other = eli_json(r["id"], cache)
        if (other.get("legalStatusDate") or "") > (tj.get("legalStatusDate") or legal):
            out["newer_tj"].append(r["id"])
    # Unia (F-155) na danych /references obwieszczenia i aktu bazowego.
    tj_refs = eli_json(tj_id + "/references", cache)
    base_refs = eli_json(base + "/references", cache)
    merged = GATE.merge_amendments(GATE.amendments_after(base_refs, legal), GATE.amendments_from_api(tj_refs), base_refs)
    # Data zmiany dla tego aktu: /references, a w nim brakującą uzupełniają metadane — ELI przez kilka dni po
    # ogłoszeniu podaje powiązanie tylko w jednym z nich (2026/1801 → UNRF: 2027-10-01, nie ogólne 2027-01-01).
    effective = {(r.get("act") or {}).get("ELI"): r.get("date") or "" for r in (base_refs or {}).get("Akty zmieniające") or []}
    effective.update({r["id"]: r["date"] for r in brefs.get("Akty zmieniające", []) if r.get("date")})
    addr_to_eli = {}
    for it in (base_refs or {}).get("Akty zmieniające") or []:
        act = it.get("act") if isinstance(it, dict) and isinstance(it.get("act"), dict) else it
        if isinstance(act, dict) and act.get("ELI"):
            addr_to_eli[act.get("displayAddress") or act["ELI"]] = act["ELI"]
    for prom, addr, title, _src in merged:
        eli = addr_to_eli.get(addr, addr if str(addr).startswith("DU/") else None)
        if not eli:
            m = re.search(r"(\d{4}) poz\. (\d+)", str(addr))
            eli = f"DU/{m.group(1)}/{m.group(2)}" if m else str(addr)
        date = effective.get(eli) or eli_json(eli, cache).get("entryIntoForce") or ""
        out["changes"].append((eli, date, prom, title))
    # Błędne powiązania aktów w ELI poprawione po odczycie tekstu (JUR:korekty-eli, T53).
    out["changes"] = korekty_eli.apply(out["changes"], base, legal, eli_json, cache, KOREKTY)
    # Zmiany ogłoszone przed t.j. (w jego tekście jako brzmienie przyszłe, przypisy obwieszczenia), z datą
    # wejścia dla aktu: wywołujący wybiera te po dniu dzisiejszym (W-5: znacznik [OD …] mimo braku „po t.j.”).
    after = {c[0] for c in out["changes"]}
    wrong = {k["zmieniajacy"] for k in KOREKTY if k["w_eli"] == base != k["poprawnie"]}
    # Korekta samej daty (T53) dotyczy też zmian ujętych w t.j.: 2023/1904 → UOZ, wejście przesunięte przez 2026/1799.
    daty = {k["zmieniajacy"]: k["data"] for k in KOREKTY if k["w_eli"] == base == k["poprawnie"]}
    for it in brefs.get("Akty zmieniające", []):
        cid, date = it.get("id"), daty.get(it.get("id")) or it.get("date") or ""
        # date ≤ stan prawny t.j. = zmiana już obowiązująca w t.j. (nie przyszła) — bez pobierania metadanych.
        if cid and date > legal and cid not in after and cid not in wrong:
            act = eli_json(cid, cache)
            out["future_in_tj"].append((cid, date, act.get("promulgation") or act.get("announcementDate") or "", act.get("title", "")))
    return out


MONTHS = "stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia".split()


def amendment_text(eli: str, cache: Path) -> str:
    out = cache / (eli.replace("/", "-") + ".txt")
    if out.is_file() and out.stat().st_size:
        return out.read_text(encoding="utf-8")
    import os
    import subprocess
    with urllib.request.urlopen(f"{API}/{eli}/text.pdf", timeout=180) as resp:
        data = resp.read()
    # Windows: an open NamedTemporaryFile is locked for pdftotext; xpdf defaults to Latin1 (zgł. 2026-12).
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as pdf:
        pdf.write(data)
    try:
        text = subprocess.run(["pdftotext", "-enc", "UTF-8", pdf.name, "-"], check=True,
                              capture_output=True, text=True, encoding="utf-8").stdout
    finally:
        os.unlink(pdf.name)
    out.write_text(text, encoding="utf-8")
    return text


def draft_w4(amendment: str, base: str, cache: Path) -> str:
    """Szkic wiersza tabeli C z treści nowelizacji (do potwierdzenia po odczycie)."""
    title = eli_json(base, cache).get("title", "")
    m = re.search(r"z dnia (\d{1,2}) (\w+) (\d{4}) r\.", title)
    if not m:
        return "nie ustalono daty aktu bazowego — odczyt ręczny"
    text = re.sub(r"\s+", " ", re.sub(r"\n\s*Dziennik Ustaw\s*–\s*\d+\s*–\s*Poz\. \d+\s*\n", "\n", amendment_text(amendment, cache)))
    # Data i tytuł: kilka ustaw ma tę samą datę (29 sierpnia 1997 r.: NBP i Ordynacja podatkowa).
    name = re.sub(r"^[\s\-–]+", "", title[m.end():]).strip().rstrip(".")
    words = r"\s+".join(re.escape(w) for w in name.split()[:4])
    head = re.search(rf"Art\. (\d+)\. W ustawie z dnia {m.group(1)} {m.group(2)} {m.group(3)} r\.\s*[–-]?\s*{words}", text)
    own = head is not None and re.search(rf"^.{{0,400}}?Ustawa z dnia [^.]*? o zmianie ustawy", text) is None
    k = head.group(1) if head else None
    parts = []
    if k:
        parts.append(f"zmiany: art. {k}")
    else:
        parts.append("artykuł zmieniający nie znaleziony (ustawa samodzielna albo inny zapis)")
    trans = []
    for t in re.finditer(r"Art\. (\d+)\. ((?:(?!Art\. \d+\. ).){0,700})", text):
        body = t.group(2)
        if re.match(r"W ustawie z dnia", body):
            continue
        refers = k and re.search(rf"zmienian\w* w art\. {k}\b", body)
        generic = re.search(r"dotychczasow|wszczęt\w* i niezakończon|przed dniem wejścia w życie niniejszej ustawy|zachowuj\w* moc|dostosuj\w*|w terminie \d+ (?:dni|miesięcy|lat) od dnia wejścia w życie", body)
        if refers or (generic and not re.search(r"zmienian\w* w art\. \d+", body)):
            trans.append(f"art. {t.group(1)}" + ("" if refers else " (ogólny)"))
    parts.append("przejściowe: " + (", ".join(dict.fromkeys(trans)) if trans else "nie znaleziono"))
    entry = re.search(r"Art\. (\d+)\. Ustawa wchodzi w życie ((?:(?!Prezydent).){0,3000})", text)
    if entry:
        exc = False
        if k:
            n = int(k)
            for a_, b_ in re.findall(r"(\d+)\s*[–-]\s*(\d+)", entry.group(2)):
                exc = exc or int(a_) <= n <= int(b_)
            exc = exc or bool(re.search(rf"\bart\. {k}\b(?!\s*(?:ust|pkt|§))", entry.group(2)))
        parts.append(f"wejście: art. {entry.group(1)}" + (f" — art. {k} wśród wyjątków" if exc else " — reguła ogólna"))
    return "; ".join(parts)


def update_registry(path: Path, upcoming: dict, scopes: dict, today: str, cache: Path, report, per_act: dict | None = None) -> tuple[int, int]:
    """Tabela A od nowa; z tabeli B usuwa wiersze po terminie i sprawdza nowelizacje w ELI."""
    text = path.read_text(encoding="utf-8")
    start, end = "<!-- GENEROWANE:check_nowelizacje.py START -->", "<!-- GENEROWANE:check_nowelizacje.py KONIEC -->"
    rows = ["| Wchodzi | Nowelizacja | Akt (t.j.) | Zakres | Moduły |", "|---|---|---|---|---|"]
    before = previous_rows(text[text.index(start):text.index(end)])
    lost = []
    for (date, cid, title, tj_id), mods in sorted(upcoming.items()):
        mods_s = ", ".join(sorted(m.split("/")[0].split("-prawo")[0] + "/" + Path(m).stem for m in mods))
        scope = "; ".join(sorted(scopes.get((date, cid, tj_id), []))) or "—"
        old = before.pop((date, short(cid), short(tj_id)), ("", ""))[0]
        if keep_scope(old, scope):
            lost.append(f"ZAKRES_TYLKO_W_REJESTRZE\t{date}\t{short(cid)}\t{short(tj_id)}\tprzenieś do wiersza „**Akt:**” modułu albo popraw rejestr: {old[:160]}")
            scope = old
        rows.append(f"| {date} | {short(cid)} — {title[:80]} | {short(tj_id)} | {scope} | {mods_s} |")
    # Wiersz z datą przyszłą, którego nie daje już żaden nagłówek, zostaje, dopóki akt jest monitorowany.
    monitored = {short(a) for a in (per_act or {})}
    kept_rows = []
    for (date, tag, tj), (_, line) in before.items():
        if date > today and tj in monitored:
            lost.append(f"WIERSZ_TYLKO_W_REJESTRZE\t{date}\t{tag}\t{tj}\tdopisz znacznik [OD {date}: {tag}] w wierszu „**Akt:**” modułu albo usuń wiersz")
            kept_rows.append(line)
    if kept_rows:
        rows = rows[:2] + sorted(rows[2:] + kept_rows)
    if len(rows) == 2:
        rows.append("| — | brak zmian z datą przyszłą | | | |")
    i, j = text.index(start) + len(start), text.index(end)
    text = text[:i] + "\n" + "\n".join(rows) + "\n" + text[j:]
    found, errors = len(lost), 0
    for item in lost:
        report(item)
    kept = []
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("| 20") else None
        if cells and len(cells) == 6 and re.match(r"\d{4}/\d+ art", cells[0]):
            do = cells[4]
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", do) and do < today:
                report(f"USUNIETY_PRZEPIS_CZASOWY\t{cells[0]}\tdo {do}\t{cells[2][:100]}")
                continue
            year, pos = re.match(r"(\d{4})/(\d+)", cells[0]).groups()
            try:
                if not eli_json(f"DU/{year}/{pos}", cache).get("title"):
                    found += 1
                    report(f"PRZEPIS_CZASOWY_BEZ_AKTU\t{cells[0]}")
            except Exception as exc:
                errors += 1
                report(f"ELI_ERROR\tREJESTR\t{cells[0]}\t{exc}")
        kept.append(line)
    # Tabela C: odczyt W-4 dla każdej nowelizacji z tabeli A.
    pending = {short(cid) for (_, cid, _, _) in upcoming}
    in_b = {re.match(r"\| (\d{4}/\d+) art", l).group(1) for l in kept if re.match(r"\| \d{4}/\d+ art", l)}
    final, read = [], set()
    in_c = False
    for line in kept:
        if line.startswith("## C."):
            in_c = True
        elif line.startswith("## "):
            in_c = False
        m = re.match(r"\| (\d{4}/\d+) \| (\d{4}-\d{2}-\d{2}) \|", line) if in_c else None
        if m:
            if m.group(1) not in pending and m.group(1) not in in_b:
                report(f"USUNIETY_ODCZYT_W4\t{m.group(1)}")
                continue
            read.add(m.group(1))
        final.append(line)
    bases = {cid: (per_act or {}).get(tj_id, {}).get("base") for (_, cid, _, tj_id) in upcoming}
    drafts = []
    for tag in sorted(pending - read):
        found += 1
        cid = "DU/" + tag
        try:
            draft = draft_w4(cid, bases[cid], cache) if bases.get(cid) else "brak aktu bazowego"
        except Exception as exc:
            draft = f"odczyt nieudany ({exc})"
        report(f"BRAK_W4\t{tag}\tszkic z treści nowelizacji: {draft}")
        drafts.append(f"| {tag} | {today} | DO POTWIERDZENIA: {draft} |")
    for line in final:
        if re.match(r"\| \d{4}/\d+ \| \d{4}-\d{2}-\d{2} \| DO POTWIERDZENIA", line):
            found += 1
            report(f"W4_DO_POTWIERDZENIA\t{line.split('|')[1].strip()}\tzatwierdź wynik po odczycie nowelizacji (METODYKA W-4)")
    if drafts:
        # Wiersze szkicu na końcu tabeli C.
        final = final + drafts if final[-1].startswith("|") else final[:-1] + drafts if not final[-1].strip() else final + drafts
    path.write_text("\n".join(final) + "\n", encoding="utf-8")
    return found, errors


UNIT_RE = re.compile(r"\d+[a-z]*[⁰¹²³⁴⁵⁶⁷⁸⁹]*[a-z]*")


def previous_rows(block: str) -> dict:
    """Tabela A sprzed odtworzenia: {(data, nowelizacja, akt): (zakres, wiersz)}."""
    out = {}
    for line in block.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 5 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", cells[0]):
            out[(cells[0], cells[1].split(" ")[0], cells[2])] = (cells[3], line)
    return out


def keep_scope(old: str, new: str) -> bool:
    """Zakres z rejestru wymienia jednostki, których nie ma w wierszu aktu modułu — nie wolno go nadpisać."""
    return old not in ("", "—") and bool(set(UNIT_RE.findall(old)) - set(UNIT_RE.findall(new)))


def marker_owner(scope: str, at: int, acts, default: tuple) -> tuple:
    """Akt, do którego należy znacznik na pozycji `at`: ostatni zadeklarowany t.j. przed nim w tym samym wierszu
    (wiersz z kilkoma aktami nie przypisuje znacznika każdemu z nich)."""
    segment = scope[scope.rfind("\n", 0, at) + 1:at]
    # Znacznik w nawiasie „Dz.U. RRRR poz. N (zm. … [OD …])” należy do aktu sprzed nawiasu, także gdy ten akt
    # nie ma wiersza „**Akt:**” (nowela KPC trafiała do FUS wymienionej wcześniej w tym samym wierszu, 2026-12-25).
    depth = 0
    for k in range(len(segment) - 1, -1, -1):
        depth += (segment[k] == ")") - (segment[k] == "(")
        if depth < 0:
            m = re.search(r"\bDz\.\s*U\.?\s*(?:z\s*)?(\d{4})(?:\s*r\.)?\s*poz\.\s*(\d+)(?:\s*t\.\s?j\.)?\W{0,4}$", segment[:k])
            if m:
                return m.groups()
            depth = 0
    best = (-1, default)
    for year, pos in (a for a in acts if a):
        for m in re.finditer(rf"\b{year}\s*poz\.\s*{pos}\b|(?<![\d/]){year}/{pos}\b", segment):
            best = max(best, (m.start(), (year, pos)))
    return best[1]


def collective_until(scope: str, changes: list) -> str:
    """Akt bez t.j. zapisany zbiorczo „(N zmian; … ELI RRRR-MM-DD)”: data odczytu, jeżeli N zgadza się z ELI
    (zmiany ogłoszone przed tą datą); przy innej liczbie "" — każda niewymieniona zmiana jest znaleziskiem."""
    m = re.search(r"\b(\d+) zmian(?:a|y)?\b[^\n]*?ELI (\d{4}-\d{2}-\d{2})", scope)
    if not m:
        return ""
    return m.group(2) if int(m.group(1)) == sum(1 for c in changes if c[2] < m.group(2)) else ""


def expand_tags(text: str) -> str:
    """„2026/473, 830 i 1003” -> dopisuje „2026/830 2026/1003”: lista numerów z rokiem tylko przy pierwszym."""
    extra = []
    for m in re.finditer(r"\b(\d{4})/(\d+)((?:\s*(?:,|i|oraz)\s*\d{2,5}\b(?!/|\s*poz))+)", text):
        extra += [f"{m.group(1)}/{n}" for n in re.findall(r"\d{2,5}", m.group(3))]
    return text + (" " + " ".join(extra) if extra else "")


def short(act_id: str) -> str:
    _, year, pos = act_id.split("/")
    return f"{year}/{pos}"


NO_CHANGES_RE = re.compile(r"(?:brak|zero|bez) (?:zmian|nowelizacji) po (?:t\.\s?j\.|tekście jednolitym|nim\b|niej\b)"
                           r"|po (?:t\.\s?j\.|tekście jednolitym) (?:brak|zero) (?:zmian|nowelizacji)", re.I)
ACT_ANY_RE = re.compile(r"\b((?:19|20)\d{2})(?:\s*poz\.\s*|/)(\d{1,4})\b(?!/)")
# Zapis historyczny („ELI 2026-10-20”) mówi o stanie na tę datę, ale bez późniejszych zmian wprowadza w błąd — też zgłaszany.
NO_CHANGES_SKIP = {"CHANGELOG.md", "AUDIT-JOURNAL.md", "HISTORIA-ZMIAN-PLIKOW.md"}


def stale_no_change_claims(root: Path, cache: Path, report) -> tuple[int, int]:
    """Twierdzenia o braku nowelizacji sprzeczne z ELI: (znaleziska, błędy ELI)."""
    found = errors = 0
    for path in sorted(root.rglob("*.md")):
        if path.name in NO_CHANGES_SKIP or path.name.startswith("mapa_dzu") or "audyt-systemu-v4" in path.parts:
            continue
        for no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for m in NO_CHANGES_RE.finditer(line):
                if re.match(r"\s*(?:w tych|w powołan)", line[m.end():]) or line.endswith(m.group(0) + " w tych"):
                    continue  # twierdzenie tylko o wskazanych przepisach
                named = {f"{a.group(1)}/{a.group(2)}" for a in ACT_ANY_RE.finditer(line)}
                info = tj = None
                # Najbliższa przed twierdzeniem pozycja, która jest t.j. (nie nowelizacją objętą t.j.).
                for a in reversed(list(ACT_ANY_RE.finditer(line, 0, m.start()))):
                    if re.search(r"poprzedni\w*[^;)]{0,30}$|zastąpił[^;)]{0,20}$", line[:a.start()]):
                        continue
                    act_id = f"DU/{a.group(1)}/{a.group(2)}"
                    try:
                        if "jednolitego tekstu" in (eli_json(act_id, cache).get("title") or ""):
                            tj, info = act_id, changes_after(act_id, cache)
                            break
                    except Exception as exc:  # fail-closed
                        errors += 1
                        report(f"ELI_ERROR\t{path.relative_to(root)}:{no}\t{act_id}\t{exc}")
                        break
                if not info:
                    continue
                missing = [f"{short(cid)} od {date}" for cid, date, _, _ in info["changes"] if short(cid) not in named]
                if missing or info["newer_tj"]:
                    found += 1
                    newer = f"; nowszy t.j. {', '.join(info['newer_tj'])}" if info["newer_tj"] else ""
                    report(f"BRAK_ZMIAN_NIEAKTUALNE\t{path.relative_to(root)}:{no}\t{short(tj)}\tpo t.j.: {', '.join(missing) or '—'}{newer}")
    return found, errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--skill", action="append", default=[])
    ap.add_argument("--tylko-wskazania", action="store_true", help="tylko moduły w formacie wskazanie + kwalifikator albo z „Przegląd METODYKA” (W-2/W-4)")
    ap.add_argument("--raport", type=Path)
    ap.add_argument("--rejestr", type=Path, help="REJESTR-ZMIAN-W-CZASIE.md do aktualizacji")
    ap.add_argument("--brak-zmian", action="store_true", help="twierdzenia „brak zmian po t.j.” wobec ELI, wszystkie pliki .md")
    ap.add_argument("--dzis", default=dt.date.today().isoformat())
    ap.add_argument("--cache", type=Path, default=Path(tempfile.gettempdir()) / "eli-json-cache")
    ap.add_argument("pliki", nargs="*", type=Path)
    args = ap.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    if args.brak_zmian:
        n, bad = stale_no_change_claims(args.root, args.cache, lambda line: print(line, flush=True))
        print(f"TWIERDZENIA_NIEAKTUALNE={n} BLEDY_ELI={bad}")
        return 2 if bad else 1 if n else 0
    files = list(args.pliki)
    for skill in args.skill or ([] if files else [d.name for d in sorted(args.root.glob("dr-*"))]):
        files += sorted((args.root / skill / "modules").rglob("*.md"))

    found = errors = 0
    lines_out: list[str] = []

    def report(line: str) -> None:
        lines_out.append(line)
        print(line, flush=True)
    per_act: dict[str, dict] = {}
    # Jeden tytuł na nowelizację: ELI podaje w /references tytuł skrócony, w metadanych pełny —
    # różne tytuły w kluczu dublowały wiersze tabeli A.
    titles: dict[str, str] = {}
    upcoming: dict[tuple, set] = {}
    scopes: dict[tuple, set] = {}
    for path in files:
        text = path.read_text(encoding="utf-8")
        if args.tylko_wskazania and CONVERTED.lower() not in text[:3000].lower() and "Przegląd METODYKA" not in text[:3000]:
            continue
        head = "\n".join(text.splitlines()[:30])
        acts = monitored_acts(text.splitlines())
        # Także „Tekst jednolity: Dz.U. RRRR poz. N” (moduły sprzed formatu wskazań).
        for m in re.finditer(r"[Tt]ekst(?:u|em)? jednolit\w*\W{0,6}(?:Dz\.\s*U\.?\s*(?:z\s*)?)(\d{4})(?:\s*r\.)?\s*poz\.\s*(\d+)", head):
            acts.add((m.group(1), m.group(2)))
        if not acts and re.search(r"^\*\*Akt:\*\*\s*brak\s+—\s+moduł metodyczny", head, re.M):
            continue  # moduł metodyczny bez aktu własnego (np. kontroler kompletności)
        if not acts:
            found += 1
            report(f"BRAK_NAGLOWKA_TJ\t{path.relative_to(args.root) if args.root in path.parents else path}")
            continue
        checked = CHECKED_RE.search(head)
        for no, (y, p) in undeclared_acts(text.splitlines()):
            try:
                act = eli_json(f"DU/{y}/{p}", args.cache)
                base = next((r["id"] for r in act.get("references", {}).get("Tekst jednolity dla aktu", [])), None)
                rodziny = {next((r["id"] for r in eli_json(f"DU/{a}/{b}", args.cache).get("references", {}).get("Tekst jednolity dla aktu", [])), None)
                           for a, b in acts}
            except Exception as exc:  # fail-closed
                report(f"ELI_ERROR\t{path.name}:{no}\tDU/{y}/{p}\t{exc}")
                errors += 1
                continue
            if base and base not in rodziny and "jednolitego tekstu ustawy" in act.get("title", ""):
                found += 1
                report(f"AKT_BEZ_WIERSZA\t{path.name}:{no}\t{y}/{p}\t{act['title'][-110:]}")
        rel = path.relative_to(args.root) if args.root in path.parents else path
        for lineno, line in enumerate(text.splitlines(), 1):
            for m in MARK_RE.finditer(line):
                if m.group(1) <= args.dzis:
                    found += 1
                    report(f"ZMIANA_WESZLA\t{rel}:{lineno}\t{m.group(2)}/{m.group(3)} od {m.group(1)}\t{line.strip()[:140]}")
        for year, pos in sorted(a for a in acts if a):
            tj_id = f"DU/{year}/{pos}"
            try:
                if tj_id not in per_act:
                    per_act[tj_id] = changes_after(tj_id, args.cache)
            except Exception as exc:  # fail-closed
                report(f"ELI_ERROR\t{rel}\t{tj_id}\t{exc}")
                errors += 1
                continue
            info = per_act[tj_id]
            # Nagłówek z kilkoma aktami: nowelizację liczy się tylko w wierszu z t.j. tego aktu (METODYKA, „Znane granice”).
            scope = head
            if len(acts) > 1:
                own = [ln for ln in head.splitlines() if re.search(rf"\b{year}\s*poz\.\s*{pos}\b|\b{year}/{pos}\b", ln)]
                if own:
                    scope = "\n".join(own)
            for newer in info["newer_tj"]:
                found += 1
                report(f"NOWY_TJ\t{rel}\t{tj_id} -> {newer}")
            for cid, date, prom, title in info["changes"]:
                tag = short(cid)
                year_c, pos_c = tag.split("/")
                mentioned = tag in expand_tags(scope) or re.search(rf"{year_c}\s*poz\.\s*{pos_c}\b", scope)
                if not mentioned and info.get("original") and collective_until(scope, info["changes"]) > prom:
                    continue  # ujęta liczbą w zapisie zbiorczym aktu bez t.j.
                if not mentioned:
                    found += 1
                    report(f"BRAK_NOWELIZACJI\t{rel}\t{tj_id}\t{tag} od {date}\t{title[:110]}")
                elif checked and prom >= checked.group(1):
                    found += 1
                    report(f"PRZEGLAD_STARY\t{rel}\t{tag} ogłoszona {prom} >= sprawdzono {checked.group(1)}")
                elif re.search(rf"(?<![\d/]){re.escape(tag)} od {re.escape(date)}\b", expand_tags(scope)):
                    pass  # W-6 wykonane (także z wyprzedzeniem): „RRRR/poz od DATA” — zmiana ujęta w treści
                # Wejście w życie w dniu przeglądu też (dzień zakończenia = pierwszy dzień następnego badania).
                elif checked and checked.group(1) <= date <= args.dzis:
                    found += 1
                    report(f"WESZLA_PO_PRZEGLADZIE\t{rel}\t{tag} od {date} >= sprawdzono {checked.group(1)}")
                elif date > args.dzis and not re.search(rf"\[OD {re.escape(date)}: {year_c}/{pos_c}\]", text):
                    found += 1
                    report(f"BEZ_ZNACZNIKA\t{rel}\t{tag} od {date}: brak [OD {date}: {tag}]")
                if date > args.dzis:
                    upcoming.setdefault((date, cid, titles.setdefault(cid, title), tj_id), set()).add(rel.as_posix())
            # W-5: zmiana z datą przyszłą ujęta już w t.j. (ogłoszona przed jego stanem prawnym) — w nagłówku
            # w wierszu aktu jako „przyszłe ujęte w t.j.: RRRR/poz [OD DATA: RRRR/poz] — jednostki” (METODYKA W-5).
            for cid, date, prom, title in info["future_in_tj"]:
                if date <= args.dzis:
                    continue
                tag = short(cid)
                year_c, pos_c = tag.split("/")
                if not (tag in expand_tags(scope) or re.search(rf"{year_c}\s*poz\.\s*{pos_c}\b", scope)):
                    found += 1
                    report(f"BRAK_ZMIANY_PRZYSZLEJ_W_TJ\t{rel}\t{tj_id}\t{tag} od {date}\t{title[:110]}")
                elif not re.search(rf"\[OD {re.escape(date)}: {year_c}/{pos_c}\]", text):
                    found += 1
                    report(f"BEZ_ZNACZNIKA\t{rel}\t{tag} od {date}: brak [OD {date}: {tag}]")
                upcoming.setdefault((date, cid, titles.setdefault(cid, title), tj_id), set()).add(rel.as_posix())
            # Zakres z wiersza aktu; także dalsze etapy wejścia w życie (ELI podaje jedną datę na akt) i zmiany
            # aktu bez t.j. — z samych znaczników nagłówka.
            for zm in STAGE_RE.finditer(scope):
                date, cid = zm.group(1), f"DU/{zm.group(2)}/{zm.group(3)}"
                if date <= args.dzis or marker_owner(scope, zm.start(), acts, (year, pos)) != (year, pos):
                    continue
                try:
                    title = titles.get(cid) or eli_json(cid, args.cache).get("title", "")
                except Exception as exc:  # fail-closed
                    report(f"ELI_ERROR\t{rel}\t{cid}\t{exc}")
                    errors += 1
                    continue
                upcoming.setdefault((date, cid, titles.setdefault(cid, title), tj_id), set()).add(rel.as_posix())
                if zm.group(4):
                    scopes.setdefault((date, cid, tj_id), set()).add(zm.group(4).replace("*", "").strip().rstrip("."))
    if args.rejestr:
        found_r, errors_r = update_registry(args.rejestr, upcoming, scopes, args.dzis, args.cache, report, per_act)
        found += found_r
        errors += errors_r
        print(f"REJESTR={args.rejestr} ZMIANY_NADCHODZACE={len(upcoming)}")
    print(f"PLIKI={len(files)} ZNALEZISKA={found} BLEDY_ELI={errors}")

    if args.raport:
        lines = [f"## Nadchodzące zmiany w aktach modułów DR (stan ELI {args.dzis})", ""]
        if upcoming:
            lines += ["| Wchodzi | Nowelizacja | Akt (t.j.) | Moduły |", "|---|---|---|---|"]
            for (date, cid, title, tj_id), mods in sorted(upcoming.items()):
                lines.append(f"| {date} | {short(cid)} — {title[:90]} | {short(tj_id)} | {', '.join(sorted(mods))} |")
        else:
            lines.append("Brak zmian z datą przyszłą.")
        if lines_out:
            lines += ["", "### Znaleziska", "", "```", *lines_out, "```"]
        lines += ["", f"Znaleziska kontroli: {found}, błędy ELI: {errors}. Procedura: "
                  "`audyt-systemu-v4/references/METODYKA-MODULY-DR.md` (W-1…W-7)."]
        args.raport.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 2 if errors else (1 if found else 0)


if __name__ == "__main__":
    sys.exit(main())
