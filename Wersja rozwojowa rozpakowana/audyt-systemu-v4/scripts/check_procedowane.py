#!/usr/bin/env python3
"""Monitoring projektów ustaw w toku (Sejm) i lista zmian od ostatniej aktualizacji systemu.

Baza zmian dla modułów i map:
  prawo-polskie-v2/krajowe/shared/PROJEKTY-W-TOKU.md        projekty ustaw w toku i uchwalone, nieogłoszone
  prawo-polskie-v2/krajowe/shared/ZMIANY-OD-AKTUALIZACJI.md  zdarzenia od daty ostatniej aktualizacji systemu
                                                             (projekty: nowy, nowy etap, uchwalony, ogłoszony;
                                                             Dz.U.: nowelizacje ogłoszone po tej dacie) — z aktami,
                                                             dziedzinami i modułami do zmiany
  prawo-polskie-v2/krajowe/shared/STAN-AKTUALIZACJI.json     data ostatniej aktualizacji + stan procesów z tej chwili

Projekt nie jest źródłem brzmienia: w odpowiedzi tylko „projekt w toku (druk N, etap)”. Po ogłoszeniu
(pole ELI procesu) zmianę przejmuje monitoring ogłoszonych nowelizacji (check_nowelizacje.py, W-4).

Akty zmieniane: z tytułu projektu dopasowane do KATALOG-TJ (nazwy aktów z ELI). Projekt „o zmianie niektórych
ustaw” albo nowa ustawa bez dopasowania → „do przeglądu” (wykaz zmienianych ustaw jest w treści druku).

Użycie:
  python3 check_procedowane.py --root "Wersja rozwojowa rozpakowana" [--zapisz]
  python3 check_procedowane.py --root ... --zatwierdz [RRRR-MM-DD]   # zmiany wprowadzone: nowa data i stan
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

API = "https://api.sejm.gov.pl/sejm"
ELI = "https://api.sejm.gov.pl/eli/acts"
SHARED = ("prawo-polskie-v2", "krajowe", "shared")
START, KONIEC = "<!-- procedowane:start -->", "<!-- procedowane:koniec -->"


_LAST_REQUEST = 0.0


def get(url, cache_dir=None, ttl=12 * 3600):
    path = None
    if cache_dir:
        os.makedirs(cache_dir, exist_ok=True)
        path = os.path.join(cache_dir, re.sub(r"[^A-Za-z0-9]+", "-", url.split("//", 1)[1]) + ".json")
        if os.path.exists(path) and time.time() - os.path.getmtime(path) < ttl:
            with open(path, encoding="utf-8") as fh:
                return json.load(fh)
    # Tempo wobec API Sejmu (raport porównawczy 29.11.2026): co najmniej 1 s między zapytaniami bez
    # cache; 403/429 kończy przebieg bez ponowień (źródło odmawia, ponawianie tylko pogarsza).
    # 5xx i błędy sieci (np. 502 Proxy Error z 15.12.2026) są zwykle chwilowe: 5 prób z rosnącą przerwą.
    global _LAST_REQUEST
    delays = (5, 15, 30, 60)
    for attempt in range(len(delays) + 1):
        wait = _LAST_REQUEST + 1.0 - time.time()
        if wait > 0:
            time.sleep(wait)
        _LAST_REQUEST = time.time()
        try:
            with urllib.request.urlopen(url, timeout=120) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as error:
            if error.code in (403, 429) or error.code < 500 or attempt == len(delays):
                raise
            time.sleep(delays[attempt])
        except Exception:
            if attempt == len(delays):
                raise
            time.sleep(delays[attempt])
    if path:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False)
    return data


def norm(text):
    text = (text or "").lower().replace(" ", " ")
    text = re.sub(r"[–—-]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def table_rows(path):
    if not os.path.exists(path):
        return []
    rows = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("| ") and not line.startswith("| Akt |") and "---" not in line[:6]:
                rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows


def acts_index(root):
    """Akty z KATALOG-TJ: nazwa do dopasowania, t.j., dziedziny, moduły."""
    acts = {}
    shared = os.path.join(root, *SHARED, "KATALOG-TJ.md")
    for cells in table_rows(shared):
        if len(cells) < 3:
            continue
        label, text, domains = cells[0], cells[1], cells[2]
        if re.match(r"^(Rozporządzenie|Obwieszczenie|Dekret|Zarządzenie|Uchwała)\b", label):
            continue  # projekty ustaw zmieniają ustawy
        m = re.search(r"Dz\.U\. (\d{4}) poz\. (\d+)", text)
        if not m:
            continue
        name = label.split(" — ", 1)[1] if " — " in label else label
        abbr = label.split(" — ", 1)[0] if " — " in label else ""
        key = f"{m.group(1)}/{m.group(2)}"
        acts[key] = {"name": name, "abbr": abbr, "norm": norm(name), "tj": key, "domains": [d.strip() for d in domains.split(",") if d.strip()], "modules": []}
    for dr in sorted(os.listdir(root)):
        for cells in table_rows(os.path.join(root, dr, "KATALOG-TJ.md")):
            if len(cells) < 3:
                continue
            m = re.search(r"Dz\.U\. (\d{4}) poz\. (\d+)", cells[1])
            if m and f"{m.group(1)}/{m.group(2)}" in acts and cells[2] not in ("—", ""):
                act = acts[f"{m.group(1)}/{m.group(2)}"]
                act["modules"] += [x.strip() for x in cells[2].split(",") if x.strip() not in act["modules"]]
    return acts


def amended_acts(title, acts):
    """Akty, których nazwa występuje w tytule projektu; dłuższa nazwa wygrywa z zawartą w niej krótszą."""
    t = norm(title)
    # Najpierw zwykłe zawieranie: przy ponad 1000 aktach wyrażenia nie mieszczą się w pamięci podręcznej
    # modułu re i kompilowałyby się od nowa dla każdego projektu (22.12.2026: 7 min procesora na przebieg).
    hits = [a for a in acts.values() if len(a["norm"]) >= 10 and a["norm"] in t and re.search(r"(?<![a-ząćęłńóśźż])" + re.escape(a["norm"]) + r"(?![a-ząćęłńóśźż])", t)]
    hits.sort(key=lambda a: -len(a["norm"]))
    chosen = []
    for a in hits:
        if not any(a["norm"] in b["norm"] for b in chosen):
            chosen.append(a)
    return chosen


def last_stage(process):
    """Najpóźniejszy etap; etap podrzędny z nazwą etapu nadrzędnego („Stanowisko Senatu › Skierowanie”)."""
    best = ("", "")
    def walk(stages, parent=""):
        nonlocal best
        for s in stages or []:
            date = s.get("date") or ""
            name = s.get("stageName") or ""
            label = f"{parent} › {name}" if parent else name
            if date >= best[0]:
                best = (date, label)
            walk(s.get("children"), name)
    walk(process.get("stages"))
    return best


def flat_stages(stages, parent=""):
    for s in stages or []:
        yield (s.get("date") or "", parent, s.get("stageName") or "", s.get("decision") or "")
        yield from flat_stages(s.get("children"), s.get("stageName") or "")


def announced_index(items):
    """Ustawy z listy rocznika Dz.U.: tytuł bez daty -> [(ELI, data ustawy, data ogłoszenia)]."""
    out = {}
    for x in items:
        m = re.match(r"^Ustawa z dnia .+? \d{4} r\.\s*(.*)$", x.get("title") or "", re.S)
        if m and x.get("type") == "Ustawa":
            out.setdefault(norm(m.group(1)), []).append((x["ELI"], x.get("announcementDate") or "", x.get("promulgation") or ""))
    return out


def bill_status(process, announced):
    """(status, ELI). Pole „passed” oznacza tylko uchwalenie przez Sejm: weto, Trybunał i zakończenie
    procesu wynikają z etapów. ELI bywa dopisywane przez Sejm z opóźnieniem — wtedy ustawę szuka się
    w roczniku Dz.U. po tytule i dacie ustawy, która musi być datą etapu tego procesu."""
    eli = process.get("ELI")
    if eli:
        return "OGŁOSZONA", eli
    stages = list(flat_stages(process.get("stages")))
    names = " | ".join(s[2] for s in stages)
    if any("nie uchwalona ponownie" in s[3] for s in stages):
        return "ZAKOŃCZONY", None
    if not process.get("passed"):
        return ("ZAKOŃCZONY" if process.get("closureDate") else "W TOKU"), None
    dates = {s[0] for s in stages if s[0]}
    last = max(dates, default="")
    title = norm(process.get("titleFinal") or "")
    for act, act_date, promulgated in announced.get(title, []) if title else []:
        if act_date in dates and promulgated >= last:
            return "OGŁOSZONA", act
    if "Trybuna" in names:
        return "W TRYBUNALE", None
    if "(weto)" in names:
        return "WETO", None
    return "UCHWALONA", None


def bill_type(title):
    m = re.match(r"^(\w+)\s+projekt ustawy", title or "")
    return m.group(1) if m else ""


def short_title(title):
    return re.sub(r"^\w+\s+projekt ustawy\s+", "", title or "").strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--cache", default=os.environ.get("PROCEDOWANE_CACHE", "/tmp/sejm-cache"))
    ap.add_argument("--zapisz", action="store_true")
    ap.add_argument("--zatwierdz", nargs="?", const=dt.date.today().isoformat())
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    shared = os.path.join(root, *SHARED)
    state_file = os.path.join(shared, "STAN-AKTUALIZACJI.json")
    state = {"ostatnia_aktualizacja": "2026-11-14", "kadencja": None, "procesy": {}}
    if os.path.exists(state_file):
        with open(state_file, encoding="utf-8") as fh:
            state.update(json.load(fh))

    terms = get(f"{API}/term", args.cache)
    term = next((t["num"] for t in terms if t.get("current")), max(t["num"] for t in terms))
    processes = []
    offset = 0
    while True:
        page = get(f"{API}/term{term}/processes?limit=500&offset={offset}", args.cache, ttl=3 * 3600)
        processes += page
        if len(page) < 500:
            break
        offset += 500
    bills = [p for p in processes if "projekt ustawy" in (p.get("documentType") or "")]
    acts = acts_index(root)

    year = dt.date.today().year
    announced = {}
    for y in (year - 1, year):
        for title, found_acts in announced_index(get(f"{ELI}/DU/{y}", args.cache, ttl=3 * 3600).get("items") or []).items():
            announced.setdefault(title, []).extend(found_acts)

    current = {}
    rows = []
    missing = []
    saved = (state.get("procesy") or {}) if state.get("kadencja") == term else {}
    for p in bills:
        num = str(p.get("number"))
        old = saved.get(num) or {}
        # Szczegóły tylko procesów zmienionych od zapisanego stanu (changeDate z listy): zwykle kilka
        # zapytań zamiast setek (raport 29.11.2026).
        if old.get("changeDate") and old.get("changeDate") == p.get("changeDate") and "opis_akty" in old and old.get("status") != "UCHWALONA":
            date, stage, eli, status = old.get("data", ""), old.get("etap", ""), old.get("eli"), old.get("status", "W TOKU")
            description = old.get("opis", "")
        else:
            try:
                detail = get(f"{API}/term{term}/processes/{num}", args.cache, ttl=(3 * 3600 if not p.get("ELI") else 30 * 86400))
            except Exception as error:
                # Jeden niedostępny proces nie zatrzymuje przebiegu: zostaje poprzedni stan lub dane z listy,
                # bez changeDate, więc następny przebieg pobierze szczegóły ponownie.
                print(f"BRAK_SZCZEGOLOW\tdruk {num}\t{error}", file=sys.stderr)
                missing.append(num)
                detail = None
            if detail is None:
                eli = p.get("ELI") or old.get("eli")
                date, stage = old.get("data", ""), old.get("etap", "")
                status = "OGŁOSZONA" if eli else ("UCHWALONA" if p.get("passed") else old.get("status", "W TOKU"))
                description = old.get("opis", "")
            else:
                date, stage = last_stage(detail)
                status, eli = bill_status({**detail, "ELI": detail.get("ELI") or p.get("ELI"), "passed": detail.get("passed") or p.get("passed")}, announced)
                description = " ".join(x for x in (detail.get("description"), detail.get("titleFinal")) if x)
        found = amended_acts(p.get("title", ""), acts)
        # Ustawa zbiorcza („o zmianie niektórych ustaw”): zmieniane akty z opisu procesu, oznaczone
        # do sprawdzenia, bo tytuł ich nie wymienia (np. Dz.U. 2026 poz. 875).
        from_description = [a for a in amended_acts(description, acts) if a not in found] if description else []
        current[num] = {"etap": stage, "data": date, "status": status, "eli": eli, "changeDate": None if num in missing else p.get("changeDate"), "opis": description[:2000], "opis_akty": len(from_description)}
        rows.append({"num": num, "title": p.get("title", ""), "found": found + from_description, "collective": bool(from_description), "date": date, "stage": stage, "status": status, "eli": eli,
                     "url": f"https://www.sejm.gov.pl/Sejm{term}.nsf/PrzebiegProc.xsp?nr={num}"})

    def acts_cell(r):
        if r["found"]:
            listed = "; ".join(f"{(a['abbr'] + ' — ') if a['abbr'] else ''}{a['name']} (t.j. Dz.U. {a['tj'].replace('/', ' poz. ')})" for a in r["found"])
            return listed + (" — ze zbiorczego, sprawdzić" if r.get("collective") else "")
        return "do przeglądu: wykaz zmienianych ustaw w treści druku" if "zmianie" in norm(r["title"]) else "nowa ustawa — przypisz dziedzinę"

    def where_cell(r):
        doms = sorted({d for a in r["found"] for d in a["domains"]})
        mods = sorted({m for a in r["found"] for m in a["modules"]})
        return (", ".join(doms) or "—") + (": " + ", ".join(mods[:8]) + (" …" if len(mods) > 8 else "") if mods else "")

    def line(r):
        typ = bill_type(r["title"])
        return (f"| [druk {r['num']}]({r['url']}) | {typ + ' — ' if typ else ''}{short_title(r['title'])[:200]} | {acts_cell(r)} | "
                f"{r['stage']} ({r['date'] or '—'}) | {where_cell(r)} | {r['status']}{' ' + r['eli'] if r['eli'] else ''} |")

    head = "| Proces | Projekt | Zmienia (akt, t.j.) | Ostatni etap (data) | Dziedziny: moduły | Status |\n|---|---|---|---|---|---|"
    open_rows = sorted([r for r in rows if r["status"] not in ("OGŁOSZONA", "ZAKOŃCZONY")], key=lambda r: r["date"], reverse=True)
    projekty = "\n".join([
        "# PROJEKTY-W-TOKU — projekty ustaw w Sejmie (monitoring)", "",
        START, "",
        f"Generowane przez `audyt-systemu-v4/scripts/check_procedowane.py` z API Sejmu (kadencja {term}). "
        "Projekt to informacja o kierunku zmian, nie brzmienie przepisu: w odpowiedzi tylko „projekt w toku (druk N, etap)”. "
        "Status: W TOKU; UCHWALONA (przez Sejm, przed ogłoszeniem); WETO (Sejm nie rozpatrzył jeszcze weta); W TRYBUNALE. "
        "Projekty odrzucone, wycofane i nieuchwalone ponownie po wecie nie są wykazywane. "
        "Po ogłoszeniu zmianę przejmuje monitoring nowelizacji (REJESTR-ZMIAN-W-CZASIE.md, W-4).", "",
        f"## Projekty w toku, uchwalone, zawetowane i w Trybunale, nieogłoszone ({len(open_rows)})", "", head,
        *[line(r) for r in open_rows], "", KONIEC, ""])

    # Zdarzenia od ostatniej aktualizacji: różnica stanu procesów względem zapisanego (bez stanu: etap od tej daty).
    since = state["ostatnia_aktualizacja"]
    before = state.get("procesy") or {}
    events = []
    for r in rows:
        old = before.get(r["num"])
        if old is None and before:
            what = "nowy projekt" if r["status"] == "W TOKU" else r["status"].lower()
        elif old is None:
            what = "zmiana etapu" if r["date"] >= since else None
        elif r["status"] in ("WETO", "W TRYBUNALE", "ZAKOŃCZONY") and old.get("status") != r["status"] and r["date"] < since:
            what = None  # przeklasyfikowanie dawnego etapu, nie zdarzenie od ostatniej aktualizacji
        elif old.get("status") != r["status"]:
            what = {"UCHWALONA": "uchwalona przez Sejm", "OGŁOSZONA": "ogłoszona (ELI) — do monitoringu nowelizacji",
                    "WETO": "weto Prezydenta", "W TRYBUNALE": "skierowana do Trybunału Konstytucyjnego", "ZAKOŃCZONY": "zakończony bez ustawy"}.get(r["status"], r["status"].lower())
        elif (old.get("etap"), old.get("data")) != (r["stage"], r["date"]):
            what = "nowy etap"
        else:
            what = None
        if what:
            events.append((r["date"], f"| {r['date'] or '—'} | {what} | [druk {r['num']}]({r['url']}) {short_title(r['title'])[:150]} | {acts_cell(r)} | {where_cell(r)} | {r['stage']} |"))
    # Dz.U.: nowelizacje z rejestru zmian ogłoszone od daty ostatniej aktualizacji (włącznie).
    rejestr = os.path.join(shared, "REJESTR-ZMIAN-W-CZASIE.md")
    dzu = []
    if os.path.exists(rejestr):
        seen = set()
        with open(rejestr, encoding="utf-8") as fh:
            for row in fh:
                m = re.match(r"^\| (\d{4}-\d{2}-\d{2}) \| (\d{4}/\d+) — ([^|]+)\| (\d{4}/\d+) \| ([^|]*)\| ([^|]*)\|", row)
                if not m or m.group(2) in seen:
                    continue
                seen.add(m.group(2))
                try:
                    act = get(f"{ELI}/DU/{m.group(2)}", args.cache, ttl=30 * 86400)
                except Exception:
                    continue
                prom = act.get("promulgation") or act.get("announcementDate") or ""
                # Od dnia ostatniej aktualizacji włącznie (zgł. 2026-12-21: dzień zakończenia jest pierwszym dniem badania).
                if prom and prom >= since:
                    mods = ", ".join(sorted({x.strip().split("/")[-1] for x in m.group(6).split(",") if x.strip()})[:8])
                    dzu.append((prom, f"| {prom} | ogłoszona nowelizacja (wchodzi {m.group(1)}) | Dz.U. {m.group(2).replace('/', ' poz. ')} — {m.group(3).strip()[:120]} | t.j. {m.group(4)} | {mods or '—'} | W-4: REJESTR-ZMIAN-W-CZASIE C |"))
    zmiany = "\n".join([
        "# ZMIANY-OD-AKTUALIZACJI — lista robocza zmian w modułach i mapach", "",
        START, "",
        f"Ostatnia aktualizacja systemu: **{since}**. Zdarzenia od tej daty (włącznie): projekty ustaw (Sejm) i nowelizacje ogłoszone w Dz.U. "
        "Każde zdarzenie wskazuje akt, dziedziny i moduły do przejrzenia. Po wprowadzeniu zmian: "
        "`check_procedowane.py --zatwierdz` (nowa data i stan procesów).", "",
        f"## Nowelizacje ogłoszone w Dz.U. ({len(dzu)})", "",
        "| Ogłoszono | Zdarzenie | Akt zmieniający | Zmienia (t.j.) | Moduły | Odczyt |", "|---|---|---|---|---|---|",
        *[x for _, x in sorted(dzu, reverse=True)], "",
        f"## Projekty ustaw ({len(events)})", "",
        "| Data | Zdarzenie | Projekt | Zmienia (akt, t.j.) | Dziedziny: moduły | Etap |", "|---|---|---|---|---|---|",
        *[x for _, x in sorted(events, reverse=True)], "", KONIEC, ""])

    print(f"KADENCJA={term} PROJEKTY={len(bills)} W_TOKU={sum(1 for r in rows if r['status'] == 'W TOKU')} "
          f"UCHWALONE={sum(1 for r in rows if r['status'] == 'UCHWALONA')} WETO={sum(1 for r in rows if r['status'] == 'WETO')} "
          f"W_TRYBUNALE={sum(1 for r in rows if r['status'] == 'W TRYBUNALE')} ZAKONCZONE={sum(1 for r in rows if r['status'] == 'ZAKOŃCZONY')} BEZ_AKTU={sum(1 for r in open_rows if not r['found'])} "
          f"ZDARZENIA_PROJEKTY={len(events)} ZDARZENIA_DZU={len(dzu)} OD={since} BRAK_SZCZEGOLOW={len(missing)}")
    if args.zapisz and not args.zatwierdz:
        for name, body in (("PROJEKTY-W-TOKU.md", projekty), ("ZMIANY-OD-AKTUALIZACJI.md", zmiany)):
            with open(os.path.join(shared, name), "w", encoding="utf-8") as fh:
                fh.write(body)
    if args.zatwierdz:
        state = {"ostatnia_aktualizacja": args.zatwierdz, "kadencja": term, "procesy": current}
        with open(state_file, "w", encoding="utf-8") as fh:
            json.dump(state, fh, ensure_ascii=False, indent=1, sort_keys=True)
        print(f"ZATWIERDZONO {args.zatwierdz}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
