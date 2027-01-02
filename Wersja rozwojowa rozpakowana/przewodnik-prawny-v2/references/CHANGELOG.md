# CHANGELOG — przewodnik-prawny-v2

- 2.18 (2027-01-02): Przewodnik prawny działa tylko na świadomy wybór użytkownika (po nazwie albo z menu); bez wyboru pracuje skill następny w wierszu routingu
- 2.17 (2026-12-29): PESEL w piśmie tylko, gdy wymaga go przepis lub formularz; bez PESEL w pismach do organów i funduszy, wezwaniach i dalszych pismach w sprawie (KPC, PPSA, KPA, POŚ; ELI 2026-12-29)
- 2.16 (2026-12-29): Indeks górny w numerze przepisu zawsze jako ¹²³ (np. art. 385¹, § 1¹) zamiast ^1, [1], (1); bez zmian treści
- 2.15 (2026-12-22): Jeden próg porcjowania dowodów (16, od 30 zgoda na plan), poprawka językowa nie otwiera kroków pisma, próba, segregator i wsparcie na sali na żądanie, stały porządek kroków przewodnika
- 2.14 (2026-12-16): Migracja PL (E4): normy z narzędzi wykonawczych do prawo-polskie-moduly-v1 (klucze JUR), korekty merytoryczne wg t.j. ELI 2026-12-16
- 2.13 (2026-12-03): Zgł. #168 (błędy merytoryczne 2.0.0, 41 pozycji) zweryfikowane w ELI/EUR-Lex i poprawione: Pzp (art. 140/144, 209/301, 189/297, brak art. 131a — art. 7 pkt 36, art. 108/109, 226 pkt 19, 458, 222, 163, 552, ust. zamiast §, 613, 620-621, 462/464, 449-453, prekluzja KIO od 13.03.2026), fundusze UE (kasacja 14 dni art. 74 UZRFE, de minimis rolnictwo 50 000 EUR 1408/2013), PPP/koncesja t.j., skarga na uchwałę JST bez wezwania (art. 53 § 2a, 54 § 1 PPSA, art. 94 USG), konsul/MSZ art. 52 § 3 zd. 2, UDIP odwołanie, e-Doręczenia art. 155, RODO zawsze SO, KPC próg 100 000 zł, zarzuty miesiąc, ZUS miesiąc, opłata od apelacji, klauzula 50 zł, ryczałt, BIG, interpretacja 30 dni, odsetki maksymalne, NIK art. 62, KSC 2026/20+252 (24 h/72 h/miesiąc); EUR-Lex: tekst pierwotny przy 404 konsolidacji
- 2.12 (2026-11-06): migracja prawa polskiego E3: moduły prawa krajowego tego skilla i shared przeniesione do prawo-polskie-v2/krajowe/; odwołania jako klucze `JUR:` (manifest jurysdykcji prawo-polskie-v2/JURYSDYKCJA.md)
- 2.11 (2026-10-10b, AUDYT-2026-10-10b): Katalog wyjściowy hosta zamiast stałej ścieżki /mnt/user-data.

- 2.10 (2026-09-27e, AUDYT-2026-09-27e): claude.ai po dodaniu marketplace instalował wyłącznie 4 z 32 pluginów (shared, prawny-router-v3, analizator-dowodow-v3, przesluchanie-swiadkow-v2-min90); jedyna cecha wspólna tych 4, nieobecna w żadnym z 28 pozostałych, to klucz `dependencies` we frontmatterze SKILL.md. Dodano go (`requires: [shared]` — zgodnie ze stanem faktycznym) oraz jawny manifest pluginu (name, description = description z SKILL.md, author, repository, license) — host nie musi niczego wnioskować z SKILL.md. `version` w manifeście = `version:` z SKILL.md (pilnuje T38 w audyt-systemu-v4) — host rozpoznaje aktualizację po podbiciu wersji. Treść skilla bez zmian.
- 2.9 (2026-09-23, AUDYT-2026-09-23c): Zasada 3 i procedura Q&A: E-3/E-4 przy BRAKU-AKTU w RZĘDZIE 1 (awaria, timeout, blokada).
- 2.8 (2026-09-23, AUDYT-2026-09-23b): kanon E-1…E-5 (`shared/HIERARCHIA-ZRODEL.md` 1.10): instrukcje weryfikacji „w ISAP” / „isap.sejm.gov.pl →” zamienione na „w ELI (RZĄD 1)” (3 plików); ISAP pozostaje adresem dla człowieka; wpisy historyczne („zweryfikowano w ISAP …”) bez zmian.
- 2.7 (2026-09-16, F-189): KROK-F: przykład wyniku powoływał uchylony art. 503 KPC jako „POPRAWNY” — zastąpiony art. 505 § 1 KPC z odesłaniem do terminu z art. 480² § 2 (RZĄD 1, Dz.U. 2026 poz. 468; T28 W1-503).
- 2.6 (2026-08-23i, sesja audytowa audyt-systemu-v4, flaga F-115): self-check ANTY-FASADA podłączony jako WYWOŁANIE modułu kanonicznego `shared/SELF-CHECK-ANTY-FASADA.md`, kopia treści zastąpiona wywołaniem. Powód modułu zamiast kopii: gdy F-117 dodała regułę AF-6 i drugą pozycję listy do `shared/PRAWO-HARDGATE.md`, żadna z 7 istniejących kopii nie została zaktualizowana — źródło miało 2 pozycje, kopie 1. Pełny opis: `audyt-systemu-v4/references/AUDIT-JOURNAL.md`, wpis AUDYT-2026-08-23i.

> Lokalizacja kanoniczna historii wersji (ZASADA 15). Plik założony 2026-08-23i;
> wersje wcześniejsze nieodtworzone — ślad w audyt-systemu-v4/references/AUDIT-JOURNAL.md.

