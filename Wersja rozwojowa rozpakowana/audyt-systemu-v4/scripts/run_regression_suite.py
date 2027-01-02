#!/usr/bin/env python3
"""run_regression_suite.py — orkiestrator testów regresyjnych Lex-Machina.

Root repo jest jawnie propagowany do testów, które go obsługują. Dzięki temu
zestaw działa z rozpakowanego ZIP-a / checkoutu bez założenia `/mnt/skills/user`.
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent


def auto_root() -> Path:
    env = os.environ.get("LEX_MACHINA_ROOT") or os.environ.get("REPO_ROOT")
    if env:
        return Path(env).resolve()
    return SCRIPT_DIR.parents[1]


def run_script(name: str, args: list[str]) -> tuple[int | None, str]:
    path = SCRIPT_DIR / name
    if not path.exists():
        return None, f"SKRYPT NIEOBECNY: {name}"
    # UTF-8 jawnie: na Windows text=True dekodował cp1250, znak spoza tej strony kodowej zabijał
    # wątek czytający i stdout=None przerywał zestaw po T5 (zgł. 2026-12-21, pkt 1).
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
    result = subprocess.run(
        [sys.executable, str(path)] + args,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    )
    return result.returncode, (result.stdout or "") + (result.stderr or "")


def sekcja(tytul: str):
    print("── " + tytul + " " + "─" * max(3, 66 - len(tytul)))


# ---------------------------------------------------------------------------
# PREFLIGHT — kompletność korzenia (flaga O-5, 2026-09-10b)
#
# PO CO ISTNIEJE
#   Na hoście rozdzielającym skille na kilka punktów montowania (np. część
#   w `plugins/`, część w `user/`) testy T3 i T11 — oba KRYTYCZNE — kończyły się
#   `KeyError: 'prawo-polskie-v2'`. Komunikat był NIEODRÓŻNIALNY od realnego
#   braku skilla w repozytorium, więc czytający dostawał FAIL wyglądający jak
#   usterka systemu, a będący usterką środowiska. Zmierzone 2026-09-09.
#
# ⛔ Preflight NIE zastępuje testów i niczego nie naprawia. Zatrzymuje przebieg
#   ZANIM zielone/czerwone wyniki zaczną wprowadzać w błąd, i nazywa przyczynę.
# ---------------------------------------------------------------------------
SKILLE_OCZEKIWANE = 33  # + prawo-polskie-moduly-v1 (2026-12-16)
SKILLE_KRYTYCZNE = ("shared", "prawny-router-v3", "prawo-polskie-v2", "audyt-systemu-v4")


def preflight(root: Path) -> bool:
    """Zwraca True, gdy korzeń nadaje się do przebiegu."""
    obecne = sorted(d.name for d in root.iterdir()
                    if d.is_dir() and (d / "SKILL.md").is_file())
    brakujace = [s for s in SKILLE_KRYTYCZNE if s not in obecne]

    print(f"PREFLIGHT: skilli w korzeniu: {len(obecne)} (oczekiwane: {SKILLE_OCZEKIWANE})")
    if not brakujace and len(obecne) >= SKILLE_OCZEKIWANE:
        return True

    # Szukamy skilli krytycznych poza tym korzeniem — to rozstrzyga,
    # czy mamy do czynienia z brakiem, czy z rozdzieleniem drzewa.
    gdzie_indziej = {}
    for kandydat in (root.parent, *[p for p in root.parent.iterdir() if p.is_dir()]):
        for s in brakujace:
            if (kandydat / s / "SKILL.md").is_file():
                gdzie_indziej.setdefault(s, str(kandydat / s))

    print("=" * 72)
    if gdzie_indziej:
        print("⛔ KORZEŃ NIEKOMPLETNY — SKILLE SĄ, ALE POZA TYM KATALOGIEM.")
        print("   To NIE jest usterka systemu. To rozdzielone drzewo.")
        for s, gdzie in sorted(gdzie_indziej.items()):
            print(f"     • {s} → {gdzie}")
        print("\n   Zestaw zakłada JEDEN korzeń. Scal drzewo i uruchom ponownie:")
        print("     mkdir /tmp/lex && cp -r <korzeń-1>/* <korzeń-2>/* /tmp/lex/")
        print("     python3 run_regression_suite.py --repo-root /tmp/lex")
    else:
        print("⛔ KORZEŃ NIEKOMPLETNY — SKILLI NIE MA NIGDZIE W POBLIŻU.")
        print("   To wygląda na realny brak, nie na rozdzielone drzewo.")
        for s in brakujace:
            print(f"     • brak: {s}")
        if len(obecne) < SKILLE_OCZEKIWANE:
            print(f"   Ponadto: {len(obecne)} < {SKILLE_OCZEKIWANE} skilli.")
    print("=" * 72)
    print("PRZEBIEG PRZERWANY — wyniki na niekompletnym korzeniu wprowadzałyby w błąd.")
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-root", default=None)
    args = ap.parse_args()

    root = Path(args.repo_root).resolve() if args.repo_root else auto_root()
    repo_args = ["--repo-root", str(root)]

    print("=" * 72)
    print("ZESTAW TESTÓW REGRESYJNYCH — Lex-Machina")
    print(f"ROOT: {root}")
    print("=" * 72)

    if not preflight(root):
        return 2

    results = {}

    for key, label, script, sargs in [
        ("T23", "T23 — Pokrycie orkiestratora (O-4)", "test_pokrycie_orkiestratora.py", repo_args),
        ("T1", "T1 KRYTYCZNY — Rejestracja modułów", "test_module_registration.py", repo_args),
        ("T2", "T2 WYSOKI — Zgodność liczników", "test_module_count.py", repo_args),
        ("T3", "T3 KRYTYCZNY/heurystyka — Spójność Dz.U.", "test_cross_map_dzu.py", repo_args),
    ]:
        sekcja(label)
        code, out = run_script(script, sargs)
        print(out)
        results[key] = code

    sekcja("T4 KRYTYCZNY — Integralność nagłówków")
    print("RĘCZNY: test_header_snapshot.py --snapshot/--verify wokół edycji .md.\n")
    results["T4"] = "MANUAL"

    sekcja("T5 WYSOKI — Widmowe pokrycie")
    print("RĘCZNY: wymaga osądu treści, nie tylko obecności deklaracji.\n")
    results["T5"] = "MANUAL"

    sekcja("T6/T7 KRYTYCZNY/ŚREDNI — Odwołania, duplikaty, portability")
    code, out = run_script("ci_check_shared.py", repo_args)
    print(out)
    results["T6_T7"] = code

    for key, label, script, sargs in [
        ("T8", "T8 WYSOKI — Zakres tytuł-vs-treść", "test_title_scope_match.py", repo_args),
        ("T9", "T9 WYSOKI — Przeniesienia do shared", "test_moved_to_shared.py", repo_args),
        ("T11", "T11 WYSOKI — Synchronizacja aktów", "check_sync_aktow.py", repo_args + ["--limit", "10"]),
        # AUDYT-2026-10-09: T15 (ELI, sieć) nie był w zestawie — 17 map wskazywało t.j.,
        # które ELI oznacza „wygaśnięcie aktu”, i żaden test zestawu tego nie zgłosił.
        # Bez sieci kod 2 (BŁĄD, nie blocker): wynik do przejrzenia, nie pusty sukces.
        ("T15", "T15 WYSOKI — aktualność t.j. w mapach aktów (Sejm ELI, sieć)", "audit_tj_inventory.py", ["--root", str(root), "--mode", "maps"]),
        ("T12", "T12 ŚREDNI — Zgodność wersji/changelogu", "check_wersje_changelog.py", [str(root)]),
        ("T13", "T13 ŚREDNI — Długość modułów", "check_dlugosc_modulow.py", [str(root)]),
        ("T14", "T14 KRYTYCZNY — description ≤200", "check_description.py", [str(root)]),
        ("T17", "T17 KRYTYCZNY — kontrakt routera", "test_router_contract.py", repo_args),
        ("T18", "T18 KRYTYCZNY — spójność map pokrycia i routingu", "check_coverage_coherence.py", [str(root)]),
        ("T19", "T19 KRYTYCZNY — F-108: 52/52 inventory, 52/52 COV, 0 FULL i metryki", "test_f108_consistency.py", repo_args),
        ("T19b", "T19b — F-108/46: stawki, rejestr 52/52, propagacja, mutacje", "test_f108_trade.py", repo_args),
        # 2027-01-02: dotąd poza zestawem („po przeliczeniu sum”), więc lokalnie zielono, a CI padało na T21.
        # Sumy przelicza teraz repack_development_archives.py, uruchamiany przed każdym pełnym przebiegiem.
        ("T21", "T21 KRYTYCZNY — CHECKSUMS.sha256: komplet i zgodność", "check_checksums.py", [str(root)]),
        ("T22", "T22 KRYTYCZNY — samo-rejestracja frontmatteru", "check_frontmatter_rejestracja.py", [str(root)]),
        # F-189 (2026-09-16): T28 i T29 są offline i deterministyczne. SKRYPTY-RECZNE
        # deklarował T28 jako „wchodzi do orkiestratora", ale nie był wołany — 20 FAIL
        # nie zmieniało wyniku pełnego przebiegu.
        ("T28", "T28 KRYTYCZNY — wartości i cytaty (W1/W2 FAIL, W3 WARN)", "check_wartosci_prawne.py", ["--katalog", str(root), "--tylko-fail"]),
        ("T29", "T29 WYSOKI — integralność podziału TABELE-OPLAT", "check_oplaty_mapa.py", ["--katalog", str(root)]),
        # F-189 (2026-09-16c): utrata treści bez cofnięcia numeru — T12 tego nie widzi.
        ("T30", "T30 KRYTYCZNY — utrata treści vs AUDIT-JOURNAL", "check_utrata_tresci.py", ["--repo-root", str(root)]),
        # O-11(b), 2026-09-16e: FAIL tylko przy pliku z rejestru, którego nie ma; kwota bez podstawy = WARN.
        ("T32", "T32 WYSOKI — tabele satelickie opłat: kwota bez podstawy", "check_tabele_satelickie.py", ["--repo-root", str(root)]),
        # 2026-09-17r: kontrola PO wydaniu. Brak katalogu paczek → PASS, więc test nie przeszkadza
        # w środowiskach bez wydań; rozjazd paczka↔drzewo jest jednak twardym FAIL.
        ("T34", "T34 KRYTYCZNY — drzewo ↔ paczki ZIP repozytorium", "check_archiwa_repo.py", ["--repo-root", str(root)]),
        # 2026-09-26 (F-200): bramka materiału wejściowego wołana, nie kopiowana.
        ("T35", "T35 KRYTYCZNY — wywołanie MOD-WEJSCIE-DOKUMENTU u konsumentów", "check_wejscie_dokumentu.py", ["--repo-root", str(root)]),
        # 2026-09-26 (F-201): ekstrakcja jednostki z t.j. — treść obwieszczenia nie jest przepisem.
        ("T36", "T36 KRYTYCZNY — ekstraktor jednostek ELI (offline)", "check_eli_extract.py", ["--repo-root", str(root)]),
        # 2026-09-27e: manifest pluginu = SKILL.md; import z marketplace (claude.ai) i aktualizacje.
        ("T38", "T38 KRYTYCZNY — plugin.json ↔ SKILL.md ↔ marketplace.json", "check_plugin_manifest.py", ["--repo-root", str(root)]),
        # 2026-09-29 (F-215): rachunek umowy liczony deterministycznie, nie „w głowie” modelu.
        ("T39", "T39 KRYTYCZNY — kontrakt_rachunek: testy + korpus posiane-wady", "check_kontrakt_rachunek.py", ["--repo-root", str(root)]),
        # 2026-09-29 (F-216/F-217): JWT (także z PESEL w ładunku), klucze, PESEL z poprawną sumą.
        ("T40", "T40 KRYTYCZNY — sekrety i PESEL w drzewie", "check_sekrety.py", ["--repo-root", str(root)]),
        # 2026-09-29c: skill < 200 plików (reguła użytkownika); WARN od 190.
        ("T41", "T41 KRYTYCZNY — liczba plików skilla < 200", "check_limit_plikow.py", ["--repo-root", str(root)]),
        # 2026-10-01b: MOD-GRAF-PRZYCZYNOWY — selftest silnika, parytet Python↔JS widgetu, regresja rachunku łańcucha.
        ("T42", "T42 KRYTYCZNY — graf przyczynowy: silnik, parytet widgetu, rachunek łańcucha", "check_graf_przyczynowy.py", ["--repo-root", str(root)]),
        # 2026-10-04b: sieroty — plik bez ścieżki wywołania (F-225).
        ("T43", "T43 KRYTYCZNY — sieroty: pliki bez ścieżki wywołania", "check_sieroty.py", ["--repo-root", str(root)]),
        # 2026-10-04d: osiągalność shared ze skilli produkcyjnych (T43 mierzy istnienie odwołania, T44 — ścieżkę).
        ("T44", "T44 KRYTYCZNY — osiągalność shared ze skilli produkcyjnych", "check_osiagalnosc_shared.py", ["--repo-root", str(root)]),
        # 2026-10-04e: mapy aktów czytelne maszynowo i kompletne wobec modułów (F-229).
        ("T45", "T45 KRYTYCZNY — mapy aktów: struktura tabel, pokrycie modułów, odesłania", "check_mapy_aktow.py", ["--repo-root", str(root)]),
        ("T46", "T46 WYSOKI — litery Mac CE w aktach 2000–2009: mapa, wykrycie, pagina, zgodność PY↔JS", "test_mac_ce_litery.py", ["--repo-root", str(root)]),
        ("T47", "T47 WYSOKI — wyjątek RZĄD 1: czysty tekst ujednolicony Konstytucji (zgł. #83)", "test_konstytucja_tekst_czysty.py", ["--repo-root", str(root)]),
        # 2026-10-11 (AUDYT-2026-10-11b, zewnętrzne code review): testy jednostkowe skilli nie były
        # wołane przez nic (test_cbosa_parser.py nie importował się od dodania); 0 testów = FAIL.
        ("T48", "T48 KRYTYCZNY — testy jednostkowe skilli (unittest, offline)", "check_testy_skilli.py", ["--repo-root", str(root)]),
        # 2026-10-11: mutacje z AUDYT-2026-10-10a utrwalone — każdy bloker musi umieć się nie udać.
        ("T49", "T49 KRYTYCZNY — mutacje: każdy bloker wykrywa wprowadzony defekt", "test_mutacje_zestawu.py", ["--repo-root", str(root)]),
        # 2026-11-06: migracja prawa polskiego — klucze JUR: i równoważność przeniesionych wierszy.
        ("T50", "T50 WYSOKI — klucze jurysdykcji JUR: i równoważność migracji", "check_jurysdykcja.py", [str(root)]),
        # 2026-11-10: LEGAL GAUNTLET v3 cz. VII — każdy test T01–T38 ma regułę w skillach albo jawną LUKĘ z etapem.
        ("T51", "T51 KRYTYCZNY — kontrakt testów akceptacyjnych LEGAL GAUNTLET v3", "check_gauntlet_akceptacja.py", ["--repo-root", str(root)]),
        # 2026-12-16: migawka stanu prawnego (METODYKA-MODULY-DR W-8) — nagłówki modułów DR zgodne z migawką.
        ("T52", "T52 WYSOKI — migawka stanu prawnego DR i systemu", "migawka_stanu.py", ["--sprawdz", "--root", str(root)]),
        # 2026-12-16: błędne powiązania aktów w ELI — rejestr korekt (JUR:korekty-eli) poprawny formalnie.
        ("T53", "T53 WYSOKI — korekty błędnych powiązań aktów w ELI", "korekty_eli.py", ["--sprawdz", "--root", str(root)]),
        # 2026-12-19: wzory urzędowe (JUR:wzory-urzedowe) — rejestry kompletne, kopie zgodne z sumami,
        # wiek kontroli online (> 31 dni = ostrzeżenie, nie blokada; kontrolę online robi workflow).
        ("T54", "T54 WYSOKI — wzory urzędowe: rejestry, kopie, aktualność", "wzory_urzedowe.py", ["sprawdz"]),
        # 2026-12-21: przegląd t.j. od dnia ostatniego przeglądu (STAN-PRZEGLADU-TJ.json) i przeliczenie nagłówków **Akt:**.
        ("T55", "T55 WYSOKI — przegląd t.j. przyrostowy i przeliczenie listy zmian po t.j. (unittest, offline)", "test_audit_tj_przyrostowy.py", []),
        ("T56", "T56 WYSOKI — uchylenie z datą przyszłą to nie jednostka uchylona (unittest, offline)", "test_check_uchylone.py", []),
        ("T57", "T57 WYSOKI — status projektu ustawy: weto, Trybunał, zakończenie, ogłoszenie (unittest, offline)", "test_check_procedowane.py", []),
        ("T58", "T58 WYSOKI — nowelizacje: akt bez t.j., dalsze etapy w rejestrze, zapis zbiorczy (unittest, offline)", "test_check_nowelizacje.py", []),
        # 2026-12-22: treść modułów wobec ELI (W-9) i test różnicowy artykułów przy zmianie t.j. (W-10).
        ("T59", "T59 WYSOKI — kontrola treści, test różnicowy, kontrola odwrotna (unittest, offline)", "test_kontrola_tresci.py", []),
        ("T59r", "T59r WYSOKI — rejestr kontroli treści z ELI bez otwartych znalezisk", "kontrola_tresci.py", ["--sprawdz", "--root", str(root)]),
        ("T60", "T60 WYSOKI — każdy t.j. po teście różnicowym artykułów", "roznice_artykulow.py", ["--sprawdz", "--root", str(root)]),
        # 2026-12-23: pakiety prawa innych krajów (jurysdykcje/<kraj>), offline.
        ("T61", "T61 WYSOKI — pakiety innych krajów: fasada, klucze, moduły, odwołania", "check_jurysdykcje_krajow.py", [str(root)]),
        # 2027-01-02: daty wejścia w życie nowych aktów i kwoty ogłaszane okresowo (W-11).
        ("T62", "T62 WYSOKI — daty wejścia w życie, nowe akty, rytm obwieszczeń (unittest, offline)", "test_wejscia_w_zycie.py", []),
        ("T62r", "T62r WYSOKI — nowe akty i kwoty wprowadzone do modułów na dzień rejestru", "wejscia_w_zycie.py", ["--sprawdz", "--root", str(root)]),
        ("T63", "T63 WYSOKI — zmiany prawa UE: rozpoznanie powołań, znaleziska, kalendarz (unittest, offline)", "test_wejscia_ue.py", []),
        ("T63r", "T63r WYSOKI — zmiany aktów UE wprowadzone do modułów na dzień rejestru", "wejscia_ue.py", ["--sprawdz", "--root", str(root)]),
        ("MOCK", "MOCK — self-test sync_dzu_eli wobec lokalnego mock-ELI", "mock_eli_server_test.py", []),
    ]:
        sekcja(label)
        code, out = run_script(script, sargs)
        print(out)
        results[key] = code

    print("=" * 72)
    print("PODSUMOWANIE")
    print("=" * 72)

    # T1 i T6/T7 są twardymi blockerami strukturalnymi na każdym etapie migracji.
    # T22 dołączył do nich 2026-09-01 (F-147): rozjazd rejestr-vs-dysk potrafi
    # wyciszyć inny test KRYTYCZNY, więc nie może być zwykłym ostrzeżeniem.
    # T14 może być czerwony przejściowo, dopóki kolejne skille nie zostaną skrócone
    # do profilu uniwersalnego; nadal jest jawnie raportowany.
    # T28 i T29 dołączyły 2026-09-16 (F-189): W1 to nawrót błędu JUŻ naprawionego
    # po odczycie treści — dokładnie ta klasa, którą regresja ma blokować.
    # T34–T36 dołączyły 2026-09-26 (F-196, F-200, F-201).
    # T38 dołączył 2026-09-27e (AUDYT-2026-09-27e).
    # T39 i T40 dołączyły 2026-09-29 (F-215, F-216/F-217); T41 — 2026-09-29c (limit plików).
    # 2026-10-11 (AUDYT-2026-10-11b, zewnętrzne code review — „CI uruchamia garstkę, część nie
    # potrafi się nie udać”): blokerem jest każdy test deterministyczny i offline; wcześniej
    # KRYTYCZNE T14, T17, T42 i WYSOKIE T47 były zielone bez względu na wynik. Poza blokerami
    # zostają: T3 i T8 (heurystyki, wymagają osądu), T62r (nowy akt z Dziennika Ustaw czeka na odczyt) i T15 (sieć: ELI Sejmu). T33 usunięty (6.251):
    # był pustym sukcesem, kontrolę paczek pełni T34 (także `--archiwa` dla wydań sesji). T50 blokuje
    # od migracji E3 (treść krajowa tylko przez klucze JUR:). Każdy bloker ma mutację w T49
    # poza T19b (własne mutacje w pamięci) i T30 (wymaga historii dziennika).
    BLOCKERY = ("T1", "T2", "T6_T7", "T9", "T11", "T12", "T13", "T14", "T17", "T18", "T19", "T19b",
                "T21", "T22", "T23", "T28", "T29", "T30", "T32", "T34", "T35", "T36", "T38", "T39", "T40",
                "T41", "T42", "T43", "T44", "T45", "T46", "T47", "T48", "T49", "T50", "T51", "T52", "T53", "T54", "T59", "T59r", "T60", "T61", "T62", "MOCK")
    critical_fail = False
    for key, code in results.items():
        if code == "MANUAL":
            status = "⏸ RĘCZNY"
        elif code == 0:
            status = "✅ PASS"
        elif code == 1:
            status = "⚠️ WARN/FAIL — patrz sekcja"
            if key in BLOCKERY:
                critical_fail = True
        else:
            status = f"❌ BŁĄD (kod {code})"
            if key in BLOCKERY:
                critical_fail = True
        print(f"  {key}: {status}")

    if critical_fail:
        print("\nWYNIK KOŃCOWY: ❌ FAIL — aktywny blocker strukturalny.")
        return 1

    print("\nWYNIK KOŃCOWY: ✅ PASS STRUKTURALNY — przejrzyj WARN i testy ręczne przed wydaniem.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
