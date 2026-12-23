# CHANGELOG — analiza-sadowa-v6

- 6.24 (2026-12-23): Orzeczenia SN sprawdzone w pełnych tekstach z API SN: poprawione tezy, daty i cytaty
- 6.23 (2026-12-22): Weryfikacja źródła przez użytkownika także w czacie: okno gov.pl/sn.pl w konektorze sn (zrodlo_okno_otworz, zrodlo_okno_odczytaj), bez konektora wklejony tekst z kontrolą sygnatury, daty i cytatu, potem wznowienie kroku
- 6.22 (2026-12-22): PRZEGLĄD ŚCIEŻEK: spójne kroki i checkpointy, zasada wtrąceń (CP-GATE §3D), naprawa odesłań
- 6.21 (2026-12-16): Migracja PL (E4): normy z narzędzi wykonawczych do prawo-polskie-moduly-v1 (klucze JUR), korekty merytoryczne wg t.j. ELI 2026-12-16
- 6.20 (2026-11-06): migracja prawa polskiego E3: moduły prawa krajowego tego skilla i shared przeniesione do prawo-polskie-v2/krajowe/; odwołania jako klucze `JUR:` (manifest jurysdykcji prawo-polskie-v2/JURYSDYKCJA.md)
- 6.19 (2026-11-06, porównanie aplikacja/czat — wezwanie do zapłaty kar umownych): lista PP-1…PP-8 dla każdego pisma strony przeciwnej (fakty, konstrukcja instytucji, rachunek sankcji, weryfikacja przepisów powołanych przez przeciwnika, właściwość i tryb, nadawca w KRS, CAL-GATE podstawy umownej, orzecznictwo SN i sądów powszechnych bez zatrzymania na captcha); wynik w tabeli „Zarzuty wobec pisma”.
- 6.18 (2026-11-03): KROK 0 SD-GATE-0: wzmianka o dokumencie bez pliku -> SD-GATE-0-INFO i REJESTR BRAK-DOK (shared/CP-GATE.md §3B), bez STOP; lokalna kopia bramki przeslaniala modul wspolny.
- 6.17 (2026-10-15b, AUDYT-2026-10-15b): Przejście II krok 8 — przesłanka związku przyczynowego (szkoda, krzywda, skutek, przestępstwo skutkowe) badana krokowo przez `shared/MOD-GRAF-PRZYCZYNOWY.md` (dowód mechanizmu, csqn, post hoc, przerwanie, alternatywy MET-ACH); linia ZWIĄZEK PRZYCZYNOWY w macierzy fakt-norma; pytanie w PUNKCIE STOP. Kolejność dat ≠ związek.

- 6.16 (2026-10-10b, AUDYT-2026-10-10b): Ścieżki katalogu wyjściowego neutralne względem hosta; sekwencja wyszukiwania orzeczeń zgodna z Fazą 1-0.

- 6.15 (2026-10-05j, AUDYT-2026-10-05j): Etap KOLEJNA-TURA: Przejście III, Przejście IV, format raportu końcowego i sekwencja po raporcie (każde przejście to osobna wiadomość) dołączane od drugiej tury wątku. Treść bez zmian.

- 6.14 (2026-10-05h, AUDYT-2026-10-05h): TRYB B: `assets/widget-analiza.html` (10 zakładek, wartości tekst/lista/tabela/podsekcje); W6: szablon raportu sytuacyjnego zamiast kodu. Warianty z kodem w sekcjach WIDGET-DANE.

- 6.13 (2026-09-27e, AUDYT-2026-09-27e): claude.ai po dodaniu marketplace instalował wyłącznie 4 z 32 pluginów (shared, prawny-router-v3, analizator-dowodow-v3, przesluchanie-swiadkow-v2-min90); jedyna cecha wspólna tych 4, nieobecna w żadnym z 28 pozostałych, to klucz `dependencies` we frontmatterze SKILL.md. Dodano go (`requires: [shared]` — zgodnie ze stanem faktycznym) oraz jawny manifest pluginu (name, description = description z SKILL.md, author, repository, license) — host nie musi niczego wnioskować z SKILL.md. `version` w manifeście = `version:` z SKILL.md (pilnuje T38 w audyt-systemu-v4) — host rozpoznaje aktualizację po podbiciu wersji. Treść skilla bez zmian.
- 6.12 (2026-09-27d, AUDYT-2026-09-27d, F-207): **odtworzone** wywołanie `shared/MOD-WEJSCIE-DOKUMENTU.md` (bramka WD-1…WD-3, F-200) — jedyna zmiana tego skilla z wydania 6.11, które nie dotarło do repozytorium. Treść reguł nie jest kopiowana; obecność wywołania pilnuje T35.
- 6.11 — WYDANIE NIEDOSTARCZONE (F-207): odnotowane w AUDIT-JOURNAL, AUDYT-2026-09-26 §7 (wywołanie WD, F-200), nieobecne na żadnej gałęzi `michaleiatrak-star/Lex-Machina`. Zakres odtworzony w 6.12; numer 6.11 nie jest używany ponownie.

- 6.10 (2026-09-23, AUDYT-2026-09-23b): kanon E-1…E-5 (`shared/HIERARCHIA-ZRODEL.md` 1.10): instrukcje weryfikacji „w ISAP” / „isap.sejm.gov.pl →” zamienione na „w ELI (RZĄD 1)” (2 plików); ISAP pozostaje adresem dla człowieka; wpisy historyczne („zweryfikowano w ISAP …”) bez zmian.
- 6.9 (2026-09-16, F-189): ODTWORZENIE utraconego wydania 6.8 (F-189): marker T28-OK na linii opisującej usuniętą jednostkę „art. 13 ust. 1a KSCU” w references/koszty-terminy.md. Treść merytoryczna bez zmian.
- 6.8 — LUKA JAWNA: wydanie AUDYT-2026-09-12f nieobecne na dysku — odtworzone w 6.9
- 6.7 (2026-09-12, O-11 c.d.): references/koszty-terminy: sekcje kosztowe przebudowane z ODCZYTU TRESCI. OBALONE i usuniete: "sprawy gospodarcze 5% max 20 000 zl (art. 13 ust. 1a KSCU)" - jednostka art. 13 ust. 1a NIE ISTNIEJE; "sprawy pracownicze 5% WPS min 30 max 1000 zl" - normy brak w tekscie; wpis WSA 200/500/1000/2000 - wpis stosunkowy to 4/3/2/1% z podlogami 100/400/1500/2000 i capem 100 000 zl (rozp. RM t.j. Dz.U. 2021 poz. 535, par. 1), a wpis staly zalezy od RODZAJU aktu (par. 2); stawka pracownicza 180/120/240 zl - jest 360 zl (par. 9 ust. 1 pkt 1), a 120/240 to PODLOGI z par. 10; apelacja karna 420 zl - jest 840 zl przed SO i 1200 zl przed SA (par. 11 ust. 2 pkt 4-5); tabela par. 2 gubila prog 5 000 000 zl i stawke 25 000 zl. Dopisane: KROK 0 z art. 104a (brak zwolnien na wniosek w EPU i S24), rozwod i sprawy rodzinne z art. 26-38 wraz ze zwrotem z art. 79, oplaty karne (Dz.U. 2023 poz. 123), par. 9/10/11/17 obu taks, sekcja ryzyka kosztowego z KPC (art. 98-103, 520) z ostrzezeniem art. 102 KPC != art. 102 KSCU. NAPRAWA TERMINU: "zarzuty od nakazu 14 dni, art. 493 par. 1 KPC" - art. 493 par. 1 nie zawiera terminu; art. 480[2] par. 2 KPC: miesiac (nakazowy, doreczenie w UE), 2 tygodnie (upominawczy, w kraju), 3 miesiace (poza UE)
- 6.6 (2026-09-10x, O-11): references/koszty-terminy: sekcja KOSZTY SADOWE opatrzona KROKIEM 0 i odeslaniem do tabeli ustanawiajacej; kwoty w module sa orientacyjne
- 6.5 (2026-08-24, sesja audytowa audyt-systemu-v4, flaga **F-129**): pole `changelog:` w YAML liczyło 39 linii, czyli pełną historię zamiast skrótu — T12 zgłaszał to jako ⚠️. Wyniesione 1:1 do tego pliku, w YAML został 7-linijkowy skrót z odesłaniem. Pełny opis: `audyt-systemu-v4/references/AUDIT-JOURNAL.md`, wpis AUDYT-2026-08-24b.

- 6.4 (2026-08-23i, sesja audytowa audyt-systemu-v4, flaga F-115): self-check ANTY-FASADA podłączony jako WYWOŁANIE modułu kanonicznego `shared/SELF-CHECK-ANTY-FASADA.md`, kopia treści zastąpiona wywołaniem. Powód modułu zamiast kopii: gdy F-117 dodała regułę AF-6 i drugą pozycję listy do `shared/PRAWO-HARDGATE.md`, żadna z 7 istniejących kopii nie została zaktualizowana — źródło miało 2 pozycje, kopie 1. Pełny opis: `audyt-systemu-v4/references/AUDIT-JOURNAL.md`, wpis AUDYT-2026-08-23i.

> Lokalizacja kanoniczna historii wersji (ZASADA 15). Plik założony 2026-08-23i;
> wersje wcześniejsze nieodtworzone — ślad w audyt-systemu-v4/references/AUDIT-JOURNAL.md.

---

## Wpisy przeniesione z pola `changelog:` YAML (F-129, 2026-08-24)

> T12 zgłaszał to pole jako ⚠️ — 39 linii to pełna historia, nie skrót
> (ZASADA 15 dopuszcza w YAML skrót do ~15 linii). Tekst poniżej przeniesiony
> 1:1, w oryginalnej składni listy YAML, bez przeredagowania i bez odtwarzania
> czegokolwiek z pamięci.

```yaml
changelog:
  - "6.2 (2026-07-12): ZAMKNIĘTE — WARN 'średni priorytet: 13 plików w
    references/ bez odwołań do shared/' (otwarty w sesji 6.1). Sprawdzono
    treść, nie tylko obecność odwołań, każdego z 13 plików: MOD-A..MOD-F
    (6 wąskich modułów tematycznych — błędy pełnomocnika, groźba bezprawna,
    nagrania, podwójna kwalifikacja kwoty, konto e-mail pracownika, szkoda
    od własnego pełnomocnika), PRZEBIEG-1/2/3 (model czteroprzebiegowy
    własny dla tego skilla — ekstrakcja/struktura/predykcja, nie istnieje
    odpowiednik w shared/ ani w analizator-dowodow-v3, który używa zupełnie
    innej architektury MP0-MP13 + macierz D×T), WERYFIKACJA-DOWODOW.md
    (protokół W1-W4/O1-O5 przypięty do własnego modelu Przejść I-IV, nie
    do FACT-SOURCE-LOCK/PRAWO-HARDGATE z shared/), filtry-analityczne.md
    (11 filtrów własnych, sprawdzone przeciw shared/MOD-NEGACJA-DOWODOW —
    inny zakres: filtry oceniają kompletność analizy, MOD-NEGACJA-DOWODOW
    ocenia odporność dowodu na obalenie), moduly-spec.md (świadomy fallback
    awaryjny agregujący MOD-A..F w jednym pliku na wypadek braku dostępu do
    plików osobnych — duplikacja WEWNĄTRZ tego samego skilla, udokumentowana
    i zamierzona, nie międzyskillowa). WYNIK: brak potwierdzonej duplikacji
    z shared/ ani z analizator-dowodow-v3 w żadnym z 13 plików — treść jest
    unikalna dla własnej metodologii tego skilla. Brak odwołań do shared/
    był więc fałszywym sygnałem ostrzegawczym, nie dowodem duplikacji.
    Żadna treść nie została zmieniona — to weryfikacja zamykająca, nie
    refaktor."
  - "6.1 (2026-07-12): naprawa nakładania kompetencji z analizator-dowodow-v3
    (WARN z audytu silnika). references/koszty-terminy.md i
    references/orzecznictwo.md przestały utrzymywać własne, niezależne
    kopie terminów procesowych i hierarchii orzecznictwa — teraz wskazują
    na kanoniczne shared/terminy.md i shared/ORZECZENIA-HIERARCHIA.md,
    zachowując lokalnie WYŁĄCZNIE pozycje uzupełniające (terminy) i format
    cytowania (orzecznictwo). Dodano sekcję 'GRANICA KOMPETENCJI vs.
    analizator-dowodow-v3'. Przy okazji wykryto i zgłoszono błędną
    klasyfikację 'Odpowiedź na pozew' (art. 207 §2 KPC) jako ZAWITY w
    shared/terminy.md, powinien być INSTRUKCYJNY — patrz changelog
    shared/terminy.md. UWAGA: pozostałe 13 plików w references/ (MOD-A..F,
    filtry-analityczne, PRZEBIEG-1..3, WERYFIKACJA-DOWODOW, moduly-spec,
    BLUEPRINT-SCHEMA) nadal nie mają żadnych odwołań do shared/ — to
    świadomie NIE zostało ruszone w tej sesji (brak w nich potwierdzonej
    duplikacji jak w terminy/orzecznictwo; wymaga osobnej sesji per plik,
    nie zgadywania). Zarejestrować w CHECKLIST-DEDUP.md i zamknąć
    odpowiednią pozycję w WARN-OTWARTE.md."
```
