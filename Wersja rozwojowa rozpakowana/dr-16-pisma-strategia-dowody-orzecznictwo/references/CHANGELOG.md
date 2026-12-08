# CHANGELOG — dr-16-pisma-strategia-dowody-orzecznictwo

- 3.20 (2026-12-08): konektory sp, tk, kio, etpcz, umowy, ceidg w pluginie; zrodla tylko w aplikacji (search_case_law BAZA, court_for_address, read_national_legislation) przypisane do skilli
- 3.19 (2026-12-08): Zgł. #172 pkt 3/4/6/7/8/11: nagłówek „Stan prawny na dzień” w modułach DR (T45 D); WT 2002→2026 tabela odpowiedników (DU/2026/1579); konektory lex-dzu (dzienniki wojewódzkie) i lex-bzp (BZP); moduły BHP-oświetlenie-monitory (t.j. 2003/1650, 2025/58, 2026/927) i termomodernizacja-CEEB (t.j. 2026/920); lista domen w README (ELI 2026-12-08)
- 3.18 (2026-12-08): Zgł. #169-#171: DR-08 pracownicy samorządowi (art. 2, 4, 24, 25, 30, 43, 54 UPS; art. 24h USG, 25c USP, 27c USW; rozp. 2026/246 od 17.03.2026); WT 2026 Dz.U. 2026 poz. 1579 (§ 394-395, nowa numeracja) w DR-09, DR-13, ROUTING-MAP, KATALOG-TJ; art. 126 KPC: macierz FORMAL-CHECK § 2a, SPP zgłoszenie pełnomocnika, blok stron w M4; J9a kod tworzony z AI (ELI/EUR-Lex 2026-12-08)
- 3.17 (2026-12-02): Kalkulatory w shared: terminy z dniami wolnymi, odsetki ze stopami z M.P./NBP, wynagrodzenie, alimenty, opłata, przedawnienie, zachowek
- 3.16 (2026-11-19): automatyczna aktualizacja numerów t.j. z ELI 2026-11-19: o narodowym zasobie archiwalnym i archiwach 2020/164 → 2026/1519 (sam numer t.j.; treść przepisów nie porównywana)
- 3.15 (2026-11-06): migracja prawa polskiego E3: ścieżki odwołań do modułów przeniesionych z shared i skilli wykonawczych do prawo-polskie-v2/krajowe/ (treść bez zmian)
- 3.14 (2026-10-20, AUDYT-2026-10-20g): SKILL.md: znacznik `lex:wykonuje-aplikacja: REJESTR-MODULOW` nad rejestrem modułów — w trybie mechanicznym aplikacja podaje modelowi indeks nazw (moduły aktów dobiera z MAPA-AKTOW), w AUTO rejestr w całości
- 3.13 (2026-10-09c, AUDYT-2026-10-09c): mod-ustawa-prawo-prasowe-media i mod-ustawa-obywatelstwo-paszporty-ewidencja: linie „Hasła spraw” (sprostowanie prasowe, sprostowanie artykułu, gazeta; wymeldowanie, zameldowanie, PESEL). Treść prawna bez zmian.

- 3.12 (2026-10-04n, AUDYT-2026-10-04n): Historia zmian SKILL.md i modułów przeniesiona z plików roboczych do `references/HISTORIA-ZMIAN-PLIKOW.md` (plik historyczny, niewczytywany przez model). Treść robocza bez zmian.

- 3.11 (2026-10-04b, AUDYT-2026-10-04b): **Sieroty (F-225).** `MAPA-POKRYCIA.md` bez wywołania — dodany `view` (sekcja „Mapa pokrycia treściowego”, wzorem DR-02…DR-06). Pełny opis: `audyt-systemu-v4/references/AUDIT-JOURNAL.md`, AUDYT-2026-10-04b.

- 3.10 (2026-09-27e, AUDYT-2026-09-27e): claude.ai po dodaniu marketplace instalował wyłącznie 4 z 32 pluginów (shared, prawny-router-v3, analizator-dowodow-v3, przesluchanie-swiadkow-v2-min90); jedyna cecha wspólna tych 4, nieobecna w żadnym z 28 pozostałych, to klucz `dependencies` we frontmatterze SKILL.md. Dodano go (`requires: [shared]` — zgodnie ze stanem faktycznym) oraz jawny manifest pluginu (name, description = description z SKILL.md, author, repository, license) — host nie musi niczego wnioskować z SKILL.md. `version` w manifeście = `version:` z SKILL.md (pilnuje T38 w audyt-systemu-v4) — host rozpoznaje aktualizację po podbiciu wersji. Treść skilla bez zmian.
- 3.9 (2026-09-23, AUDYT-2026-09-23b): kanon E-1…E-5 (`shared/HIERARCHIA-ZRODEL.md` 1.10): instrukcje weryfikacji „w ISAP” / „isap.sejm.gov.pl →” zamienione na „w ELI (RZĄD 1)” (5 plików); ISAP pozostaje adresem dla człowieka; wpisy historyczne („zweryfikowano w ISAP …”) bez zmian.
- 3.8 (2026-09-16, F-189): mod-narzedzie-kalkulatory — sprzeciw od orzeczenia ZUS: art. 14 ust. 2a FUS do 31.12.2026, od 1.01.2027 art. 85f ustawy o systemie ubezpieczeń społecznych (ustawa 2026/26; F-135, RZĄD 1).
- 3.7 (2026-09-16, F-189): mod-narzedzie-kalkulatory — zachowek: „od otwarcia testamentu” (nieistniejący punkt startowy) → ogłoszenie testamentu (art. 1007 § 1) albo otwarcie spadku (§ 2–4); art. 994 § 1 — precyzyjnie, kogo dotyczy granica 10 lat (F-135, RZĄD 1).
- 3.6 (2026-09-16, F-189): T28 W1 (RZĄD 1): uchylony art. 503 KPC → art. 505 § 1 z terminem z art. 480² § 2 (2 miejsca; termin sprzeciwu 2 tygodnie/miesiąc/3 miesiące zamiast „14 dni”); „art. 94 KPSW” → art. 94 § 1 KPW w zw. z art. 506 § 1 KPK (2 miejsca).
- 3.5 (2026-08-26): zsynchronizowano licznik istniejących modułów 12/12.
- 3.4 (2026-08-26): skorygowano metrykę aktu używanego w module kalkulatorów.
