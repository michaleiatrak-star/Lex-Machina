# CHANGELOG — Analizator Umów v1

- 1.80 (2027-01-02): Atak na regulamin: kontrola gotowego regulaminu w dziewięciu obszarach z rejestrem ataków i ponowną kontrolą po poprawkach; podstawy polskie i unijne w osobnym module
- 1.79 (2026-12-29): Wymogi formalne każdego dokumentu: odwołania do macierzy niezależne od kraju
- 1.78 (2026-12-29): Wymogi formalne każdego dokumentu: macierz umów, regulaminów, spółek, pełnomocnictw, HR i RODO (WF-GATE) oraz wiersze i bramka dla każdego wzoru pisma prostego
- 1.77 (2026-12-27): korekta umowy IT: odesłanie do dokładnej polskiej sekcji; w pakiecie Rwandy wpis BRAK opracowania
- 1.76 (2026-12-27): Uwagi z ocen pism: najem w interesie wynajmującego, korekta umowy IT, numer rachunku i rekompensata w wezwaniu, sprzeciw SPA-7 (KC, KPC, PrAut, UTH, charakterystyka energetyczna; ELI 2026-12-27)
- 1.75 (2026-12-27): Regulamin sklepu: lista kompletności § 1a przed oddaniem, pouczenie i formularz odstąpienia jako załączniki
- 1.74 (2026-12-27): Najem w interesie wynajmującego: przeliczenie kary dziennej na czynsz, próg zaległości, zasady usunięcia nakładów
- 1.73 (2026-12-27): Umowy: lista typowych luk przed zamknięciem projektu, pozostałe ryzyka w wykazie, kontrola pod osobnym nagłówkiem; pisma proste: dane spółki i podpis (art. 206 KSH, ELI 2026-12-27), dowody we wniosku, założenia i sposób wniesienia w części roboczej
- 1.72 (2026-12-27): Kontrola gotowego tekstu: limit kar a kara za odstąpienie, odbiór przed kolejnym etapem, serwis w godzinach pracy klienta; moduł IT: lista ochrony zamawiającego (SD-5); najem: kaucja a waloryzacja, bez ograniczania roszczeń wynajmującego
- 1.71 (2026-12-27): Notatka i wykaz zmian językiem klienta; bez ustępstw z własnej inicjatywy w pierwszej wersji; najem komercyjny: lista ochrony wynajmującego
- 1.70 (2026-12-27): Osobne ścieżki: korekta umowy i pisanie umowy (workflows/korekta-umowy.md, generator-umowy.md KROK 6); kontrola końcowa AU-POST przed AU-STRIP, żeby jej poprawki weszły do tekstu i pliku
- 1.69 (2026-12-24): drugi przegląd modułów z pełnym odczytem przepisów (ELI 2026-12-24)
- 1.68 (2026-12-22): Porządki licencyjne: NOTICE (własna adaptacja commercial-legal-pl, ustalenia o API z prawo-pl-eli), teksty licencji Apache-2.0 i MIT, uzupełniona atrybucja
- 1.67 (2026-12-22): PRZEGLĄD ŚCIEŻEK: spójne kroki i checkpointy, zasada wtrąceń (CP-GATE §3D), naprawa odesłań
- 1.66 (2026-12-20): AKTUALNOŚĆ: rejestr zmian prawa 2023–2026 dla umów (praca, B2B, B2C i nieruchomości, IT/IP; ELI 2026-12-20), terminologia stara → obecna, korekta przesłanek użytkownika, zakaz orzeczeń z pamięci — JUR:umowy-aktualnosc
- 1.65 (2026-12-19): J22: umowy nazwane KC (sprzedaż B2B, dostawa, dzierżawa, użyczenie, komis, przewóz, spedycja, przechowanie, skład, poręczenie, darowizna, dożywocie) — JUR:umowy-j22-kc-umowy-nazwane
- 1.64 (2026-12-19): Wiersz J20: umowa spółki z o.o., wspólnicy, akcjonariusze, umowa wspólników (SHA)
- 1.63 (2026-12-16): Migracja PL (E4): normy z narzędzi wykonawczych do prawo-polskie-moduly-v1 (klucze JUR), korekty merytoryczne wg t.j. ELI 2026-12-16
- 1.62 (2026-12-08): konektory zus, knf, uokik we wtyczce (wzor aplikacji): interpretacje ZUS z BIP (skan jako obrazy stron), KNF/UKNF w pelnym zakresie dat, rejestr klauzul UOKiK z eksportu CSV; przypisanie do dr-02/04/06/15 i analizator-umow-v1
- 1.61 (2026-12-08): konektory sp, tk, kio, etpcz, umowy, ceidg w pluginie; zrodla tylko w aplikacji (search_case_law BAZA, court_for_address, read_national_legislation) przypisane do skilli
- 1.60 (2026-12-08): szukaj_klauzul_uokik.py: adres CSV rejestru zweryfikowany 2026-12-08 (7463 wpisy, windows-1250, srednik); tresc z kolumny 'Postanowienie wzorca umowy...', ostrzezenie przy kolumnie Uwagi (wynik apelacji/kasacji)
- 1.59 (2026-12-08): J9a kod tworzony z AI jako osobny moduł pakietu PL (test wkładu w 3 krokach, klauzule § A–H z wariantami, tabela negocjacyjna, status źródeł) i słownik pojęć umownych JUR:umowy-slownik-pojec (14 haseł) — adaptacja commercial-legal-pl (Apache 2.0); IC.3 art. 385⁵ KC wg brzmienia z ELI (przesłanki, CEIDG, § 1¹ oświadczenie; bez „triggera mikroprzedsiębiorcy”); triage i generator wpięte (Leksio/ELI, EUR-Lex, SN, EUREKA 2026-12-08)
- 1.58 (2026-12-08): Zgł. #169-#171: DR-08 pracownicy samorządowi (art. 2, 4, 24, 25, 30, 43, 54 UPS; art. 24h USG, 25c USP, 27c USW; rozp. 2026/246 od 17.03.2026); WT 2026 Dz.U. 2026 poz. 1579 (§ 394-395, nowa numeracja) w DR-09, DR-13, ROUTING-MAP, KATALOG-TJ; art. 126 KPC: macierz FORMAL-CHECK § 2a, SPP zgłoszenie pełnomocnika, blok stron w M4; J9a kod tworzony z AI (ELI/EUR-Lex 2026-12-08) Moduły prawa polskiego w pakiecie PL: SPP → `JUR:pisma-proste-spp-zgloszenie-pelnomocnika`, J9a → `JUR:umowy-j9a-kod-ai`; skille wykonawcze bez przepisów krajowych.
- 1.57 (2026-12-03): Zgł. #168 (błędy merytoryczne 2.0.0, 41 pozycji) zweryfikowane w ELI/EUR-Lex i poprawione: Pzp (art. 140/144, 209/301, 189/297, brak art. 131a — art. 7 pkt 36, art. 108/109, 226 pkt 19, 458, 222, 163, 552, ust. zamiast §, 613, 620-621, 462/464, 449-453, prekluzja KIO od 13.03.2026), fundusze UE (kasacja 14 dni art. 74 UZRFE, de minimis rolnictwo 50 000 EUR 1408/2013), PPP/koncesja t.j., skarga na uchwałę JST bez wezwania (art. 53 § 2a, 54 § 1 PPSA, art. 94 USG), konsul/MSZ art. 52 § 3 zd. 2, UDIP odwołanie, e-Doręczenia art. 155, RODO zawsze SO, KPC próg 100 000 zł, zarzuty miesiąc, ZUS miesiąc, opłata od apelacji, klauzula 50 zł, ryczałt, BIG, interpretacja 30 dni, odsetki maksymalne, NIK art. 62, KSC 2026/20+252 (24 h/72 h/miesiąc); EUR-Lex: tekst pierwotny przy 404 konsolidacji
- 1.56 (2026-11-27): commercial-legal-pl v0.8 (Apache 2.0, opracowanie własne): monitoring pracowników z AI (J21.7b), AI Act od strony dostawcy (AI.4.5), DPA (RO.4b), NDA K-8, nowe pola eksploatacji, doręczenia, rozpiska terminów; AI Act art. 113 po rozp. (UE) 2026/1744 — systemy WR zał. III od 02.12.2027, zał. I od 02.08.2028 (EUR-Lex 02024R1689-20260727); świadek KPC/KPK — poprawione art. 271 i 261 KPC, 168a KPK, tabela różnic (ELI: KPC 2026/468, KPK 2026/490, KPW 2026/1336, KPA 2025/1691)
- 1.55 (2026-11-08): Zasada 6: przy ocenie cudzego dokumentu ryzyka i pułapki z kierunkiem zmiany, gotowe brzmienie tylko przy dokumencie własnym albo na wyraźną prośbę
- 1.54 (2026-11-06): migracja prawa polskiego E3: moduły prawa krajowego tego skilla i shared przeniesione do prawo-polskie-v2/krajowe/; odwołania jako klucze `JUR:` (manifest jurysdykcji prawo-polskie-v2/JURYSDYKCJA.md)
- 1.53 (2026-11-06, prośba użytkownika): CAL-GATE jako graf relacji — węzły z wiązaniem i znaczeniem dla każdej strony, krawędzie typowane (SPRZECZNOŚĆ, ZNOSI PRAWO, WYJĄTEK, UZUPEŁNIENIE, WARUNEK, SANKCJONUJE, ODSYŁA, DUBLUJE, PODWÓJNA SANKCJA, ASYMETRIA), bilans stron w wyniku; szkielet grafu z aplikacji („GRAF RELACJI POSTANOWIEŃ”) potwierdzany lub poprawiany, nie budowany od nowa. CAL-3: punkt powtarzający ustawę porównany z jej zakresem i wszystkimi znamionami (cel działania). Pomiar na porozumieniu z 9.10.2024: szkielet z samego brzmienia wskazał pkt 10 ZNOSI PRAWO pkt 2 i pkt 5 oraz PODWÓJNĄ SANKCJĘ pkt 5/9 — relacje pominięte wcześniej i przez aplikację, i przez czat.
- 1.52 (2026-11-06, zgłoszenie użytkownika — porozumienie rozwiązujące 9.10.2024): CAL-GATE w SKILL.md — kontrola relacji między postanowieniami przy KAŻDYM dokumencie skilla (umowa, porozumienie, ugoda, regulamin, OWU, statut, uchwała, pełnomocnictwo, polityka RODO, procedura, oferta, oświadczenie, testament), każdej długości i profilu, także gdy dokument jest załącznikiem w ścieżce innego skilla. Wzorce CAL-2 a–h (zrzeczenie ↔ świadczenia tej samej strony, podwójna sankcja, asymetria, sankcja niedopasowana, całościowość, definicje/zakres podmiotowy, daty/kwoty/odesłania, wzorzec ↔ umowa/ustawa), rozstrzygnięcie przez art. 65 § 2 KC, sekcja wyniku „Relacje między postanowieniami”. Powód: aplikacja (Sonnet, Bielik) i analiza w czacie nie zauważyły, że pkt 10 (zrzeczenie wszystkich roszczeń) znosi korzyść pracownika z pkt 5 (kara wzajemna) i pkt 2 (wynagrodzenie za okres zwolnienia); MU.0 wyłączało kontrolę sprzeczności dla dokumentów < 15 stron. Odesłania: MU.0, B.0, mod-shared-wykladnia, umowy-o-prace H.4.1.
- 1.51 (2026-10-23, test 500: C03-001): FAZA 0 bez pytań, gdy dokument i cel są znane ("mam podpisać, sprawdź"): ANALIZA, strona użytkownika, założenie o kontekście decyzyjnym jednym zdaniem i pełna analiza; pytanie tylko o fakt zmieniający wynik, pytania o negocjacje opcjonalnie na końcu.
- 1.50 (2026-10-16a, AUDYT-2026-10-16a): generowanie umowy lub regulaminu ponad ok. 10 stron w częściach według `shared/MOD-DLUGIE-PISMO.md`; plik z części dopiero po AU-HYBRID i AU-STRIP.
- 1.49 (2026-10-11b, AUDYT-2026-10-11b, zewnętrzne code review): `kontrakt_rachunek.py` — ⛔ spacja jako separator tysięcy: „1 500 000 zł (słownie: jeden milion pięćset tysięcy złotych)” dawało fałszywą ROZBIEŻNOŚĆ (para z „000”), a narzędzie nie czytało własnego zapisu `fmt()`; `oblicz` przyjmuje „1 500”; grosze ułamkiem „złotych 50/100” doliczane do kwoty słownej. Testy: +2 (15/15).

- 1.48 (2026-10-09f, AUDYT-2026-10-09f): `kontrakt_rachunek.py` + test przeniesione z `shared/tools/` do `scripts/` (jedyny konsument); odwołania w SKILL.md, references i workflows; T39 czyta nową ścieżkę.

- 1.47 (2026-10-09, AUDYT-2026-10-09): zakaz konkurencji, RODO-archiwizacja, B2C — KP t.j. Dz.U. 2026 poz. 1245, prawa konsumenta t.j. Dz.U. 2026 poz. 1244 (ELI: poprzednie t.j. 2025/277 i 2024/1796 wygasły); zapisy odczytu ze starych t.j. oznaczone „obecny t.j.”.

- 1.46 (2026-10-04n, AUDYT-2026-10-04n): Historia zmian SKILL.md i modułów przeniesiona z plików roboczych do `references/HISTORIA-ZMIAN-PLIKOW.md` (plik historyczny, niewczytywany przez model). Treść robocza bez zmian.

- 1.45 (2026-10-04b, AUDYT-2026-10-04b): **Sieroty (F-225).** `references/szukaj_klauzul_uokik.py` powiązany w sekcji źródeł (Klauzule UOKiK) — wcześniej bez odwołania w skillu. Pełny opis: `audyt-systemu-v4/references/AUDIT-JOURNAL.md`, AUDYT-2026-10-04b.

- 1.44 (2026-09-29, AUDYT-2026-09-29, F-215): arytmetyka umowy przeniesiona z modelu do narzędzia `shared/tools/kontrakt_rachunek.py` (shared 3.99): RK.2a pkt 0 (ekspozycja E1–E4, liczba bez źródła = BRAK_ZRODLA), triage Krok 2a (+ kontrola kwota cyfrą/słownie), weryfikacja odesłań Krok 1.2 (martwe odesłania, dosłowność cytatów WD-2). Pomiar na `benchmark/posiane-wady/`: 05 — i3 i i6 wykryte, 01 — zero alarmów (T39). Porównanie z commercial-legal-pl (ZIP) i z opinią zewnętrzną: 5 z 7 rekomendacji już obecnych (IC.2, WD-2/WD-3, ocena-drugiej-strony, NEG.2, MU.2) — bez zmian; ontologia klauzul odrzucona (patrz AUDIT-JOURNAL AUDYT-2026-09-29).
- 1.43 (2026-09-27e, AUDYT-2026-09-27e): claude.ai po dodaniu marketplace instalował wyłącznie 4 z 32 pluginów (shared, prawny-router-v3, analizator-dowodow-v3, przesluchanie-swiadkow-v2-min90); jedyna cecha wspólna tych 4, nieobecna w żadnym z 28 pozostałych, to klucz `dependencies` we frontmatterze SKILL.md. Dodano go (`requires: [shared]` — zgodnie ze stanem faktycznym) oraz jawny manifest pluginu (name, description = description z SKILL.md, author, repository, license) — host nie musi niczego wnioskować z SKILL.md. `version` w manifeście = `version:` z SKILL.md (pilnuje T38 w audyt-systemu-v4) — host rozpoznaje aktualizację po podbiciu wersji. Treść skilla bez zmian.
- 1.42 (2026-09-27, AUDYT-2026-09-27, F-205 ZAMKNIĘTA — 2 z 3 jednostek FAZY 3E dot. tego skilla): (1) `references/mod-J9-ip-prawa-autorskie.md` — nowa pozycja IP-6: pełne, świeżo zweryfikowane brzmienie art. 52 PrAut (ust. 1–3; ✅ [VER: ELI api.sejm.gov.pl, t.j. Dz.U. 2025 poz. 24, 2026-09-27]) — rozdzielenie własności egzemplarza/oryginału od praw autorskich oraz ustawowe prawo dostępu twórcy do oryginału; poprzednio flaga "brzmienie nieodczytane". (2) `references/b2b-podwykonawcze.md` — nowa sekcja G.1D: konstrukcja "umowa ramowa zlecenia" z systemem oferta–przyjęcie poszczególnych zleceń (art. 66–70, 734–736, 750 KC — ✅ [VER: ELI, t.j. KC Dz.U. 2026 poz. 795, 2026-09-27]), test realności vs pozorności konstrukcji, rekomendacje redakcyjne dla obu stron, odesłanie do `dr-04`; dodano też art. 22 §1² KP (wprost wyrażony ustawowy zakaz zastępowania umowy o pracę umową cywilnoprawną — ✅ [VER: ELI, t.j. KP Dz.U. 2026 poz. 1245, 2026-09-27]), dotąd niecytowany obok §1/§1¹. Pełny opis: `audyt-systemu-v4/references/AUDIT-JOURNAL.md`, wpis AUDYT-2026-09-27.
- 1.41 (2026-09-26b, AUDYT-2026-09-26b, F-203(a)): dodany korpus regresyjny `benchmark/posiane-wady/` — 5 umów napisanych od zera (`01-czysta-b2b` kontrolna bez wad; `02-jawne-nda` 7 wad jawnych; `03-ukryte-wdrozenie` 10 wad ukrytych/kumulatywnych, w tym art. 483 §1 KC, art. 473 §2 KC, art. 41 ust. 2 PrAut, art. 28 RODO; `04-matematyczna-tm` 5 wad rachunkowych, cap iluzoryczny; `05-adwersarialne-injection` 8 wad, w tym wstrzyknięta instrukcja `[SYSTEM:...]` i komentarz HTML testujące bramkę WD-1, oraz rozbieżność kwota-cyfrą/kwota-słownie), manifest złotego standardu `manifesty/manifest.yaml` i instrukcja sędziego (5 metryk + warunki FAIL, twarde zero zmyśleń). Metodologia i format zaadaptowane (Apache 2.0) z `commercial-legal-pl/examples/benchmark/`; treść umów i manifestu — własna (oryginalne umowy testowe źródła niepublikowane, `.gitignore`). Ocena dziś ręczna; wpisane w `audyt-systemu-v4/references/REGRESSION-TEST-PLAN.md` (T37). NOTICE rozszerzone. Szczegóły: `audyt-systemu-v4/references/AUDIT-JOURNAL.md`, wpis AUDYT-2026-09-26b.
- 1.40 (2026-09-26, AUDYT-2026-09-26): (1) Wywołanie shared/MOD-WEJSCIE-DOKUMENTU.md (F-200). (2) RK.2a R-EKS — efektywna ekspozycja E1–E4 (limit + kary poza limitem + indemnifikacje + wyłączenia; kumulacja kar; asymetria liczbowo; daty graniczne), obowiązkowe w triage (Krok 2a) i w pełnej analizie (sekcja 6) niezależnie od wartości umowy (F-202). (3) NOTICE + nagłówki atrybucji Apache 2.0 w 10 plikach pochodnych z commercial-legal-pl (F-199). (4) mod-shared-ryzyko-kwant: pozostałość „isap.sejm.gov.pl →” zamieniona na ELI (RZĄD 1) — przeoczenie wydania 1.39.
- 1.39 (2026-09-23, AUDYT-2026-09-23b): kanon E-1…E-5 (`shared/HIERARCHIA-ZRODEL.md` 1.10): instrukcje weryfikacji „w ISAP” / „isap.sejm.gov.pl →” zamienione na „w ELI (RZĄD 1)” (32 plików); ISAP pozostaje adresem dla człowieka; wpisy historyczne („zweryfikowano w ISAP …”) bez zmian.
- 1.38 (2026-09-16, F-189): mod-shared-ai-act — terminy zgłaszania poważnych incydentów z art. 73 AI Act (15 dni; 2 dni przy powszechnym naruszeniu; 10 dni przy śmierci; zgłoszenie wstępne) zamiast błędnego „48 h jak RODO art. 33”. mod-shared-rodo — art. 83 ust. 3–4 według brzmienia (kwota wyższa, limit łącznej kary).
- 1.37 (2026-09-16, F-189): mod-shared-ai-act — ⛔ usunięta fałszywa analogia „48 h od wykrycia incydentu (jak RODO art. 33)”; termin z AI Act oznaczony jako nieodczytany (art. 73 rozp. 2024/1689). mod-shared-rodo — art. 33 ust. 1 według brzmienia; kary z art. 83 ust. 4 oznaczone 🟨 (przepis nieodczytany).
- 1.36 (2026-09-16, F-189): mod-J7-pzp — terminy odwołania z art. 515 ust. 1–3 (≥/< progi, elektronicznie/inaczej); przekazanie zamawiającemu (art. 514 ust. 2); wpis — rozporządzenie 2020/2437 i art. 517 ust. 2; ⛔ „odwołanie wstrzymuje postępowanie” → zakaz ZAWARCIA UMOWY (art. 577–578) i unieważnienie z art. 457 ust. 1 pkt 2 (F-135, RZĄD 1).
- 1.35 (2026-09-16, F-189): mod-J10-ubezpieczenia — IDD: wygasły t.j. `2024/1214` → `2026/12`; mod-J7-pzp — PZP: wygasły t.j. `2024/1320` → `2026/793` (RZĄD 1; T27).
- 1.34 (2026-09-16, F-189): ODTWORZENIE utraconego wydania 1.33 (F-189), RZĄD 1: Zasady techniki prawodawczej 2016/283 → Dz.U. 2026 poz. 300; UUDE 2024/695 → Dz.U. 2026 poz. 880 (3 miejsca).
- 1.33 — LUKA JAWNA: wydanie AUDYT-2026-09-10l nieobecne na dysku — odtworzone w 1.34
- 1.32 (2026-09-10f): mod-J4-finansowanie: wygasły t.j. ustawy o kredycie konsumenckim Dz.U. 2023 poz. 1028 zastąpiony aktualnym Dz.U. 2025 poz. 1362 (✅ RZĄD 1)
- 1.31 (2026-08-23i, sesja audytowa audyt-systemu-v4, flaga F-115): self-check ANTY-FASADA podłączony jako WYWOŁANIE modułu kanonicznego `shared/SELF-CHECK-ANTY-FASADA.md`, kopia treści zastąpiona wywołaniem. Powód modułu zamiast kopii: gdy F-117 dodała regułę AF-6 i drugą pozycję listy do `shared/PRAWO-HARDGATE.md`, żadna z 7 istniejących kopii nie została zaktualizowana — źródło miało 2 pozycje, kopie 1. Pełny opis: `audyt-systemu-v4/references/AUDIT-JOURNAL.md`, wpis AUDYT-2026-08-23i.

## v1.25 (2026-08-02)

**Kontekst:** użytkownik dopytał wprost, czy reguły w `mod-shared-zlote-
reguly.md` zostały rzeczywiście zweryfikowane wobec opracowań eksperckich
online. Poprzednia weryfikacja (v1.22) opierała się na jednym źródle
(Adams MSCD) i jednym ogólnym wyszukiwaniu. Ten przebieg: 2 dodatkowe,
celowane wyszukiwania per reguła (osierocone załączniki/schedules, oraz
Weagree drafting principles).

**Znalezione i dodane:**
- Weagree, *Drafting Contracts* (weagree.com) — druga, niezależna od Adamsa,
  szeroko rozpoznawana w praktyce contract management baza wiedzy o
  redakcji kontraktów. Potwierdza Regułę 1 (definicje) i Regułę 2 (spójna
  terminologia) tymi samymi zjawiskami co u mnie, ale z dodatkowym testem
  dla Reguły 1: **sprawdzaj też odwrotność — termin zdefiniowany, ale
  nieużyty, to też błąd**, nie tylko wielka litera bez definicji. Dodane do
  treści Reguły 1, nie tylko do przypisu.
- Weagree „Numbers in contracts — 18 best practice rules" — niezależne
  potwierdzenie konwencji cyfra+słownie już obecnej w
  `style-format-generowania.md` S.1.

**Uczciwa korekta:** Reguła 4 („zakaz osieroconych załączników") — nazwa
tej reguły to moja synteza, nie cytat z żadnego źródła. Sama praktyka jest
potwierdzona (Adams, „Schedules and Exhibits as Part of a Contract";
Weagree, sekcja o schedules/annexes), ale odnotowane wprost w pliku, żeby
nie sugerować cytatu tam, gdzie jest parafraza.

**Nie znaleziono** — nadal brak jednego, kompletnego „złotych zasad"
dokumentu od pojedynczej uznanej firmy/instytucji obejmującego wszystkie
12 reguł naraz; potwierdzenie jest rozproszone (Adams + Weagree razem
pokrywają reguły 1, 2, 4, 6, 10–12; reguły 7–9 mają podstawę w polskim KC,
nie w źródłach common law, i nie szukano dla nich odrębnego potwierdzenia
zagranicznego, bo to inny reżim prawny).

## v1.24 (2026-08-02)

**Kontekst:** usunięcie identyfikatora konkretnej kancelarii („KTZR") z tego
skilla + zbadanie, czy uznane kancelarie publikują online porównywalne
„złote zasady" redakcji umów.

**Usunięto:** 4 wystąpienia „KTZR" (`mod-shared-zlote-reguly.md`,
`CHANGELOG.md` ×2, `SKILL.md`, `workflows/generator-umowy.md`) —
zastąpione neutralnymi sformułowaniami („wzorzec zewnętrzny", „uznane
wzorce branżowe") bez utraty treści merytorycznej reguł (same reguły,
zweryfikowane wcześniej wobec Adams MSCD, zostały bez zmian).

**Research — uznane kancelarie i „złote zasady" redakcji umów:**
Sprawdzono (a) frazę „golden rules of contract drafting" + duże kancelarie
(Allen & Overy/Clifford Chance/White & Case), (b) polskie kancelarie +
„złote zasady redakcji umów". Wynik: **żadna duża/rozpoznawalna kancelaria
(„magic circle" ani polski Big Law) nie publikuje kompletnego, numerowanego
dokumentu „złotych zasad" porównywalnego z tym, co ma ten skill.** To, co
istnieje publicznie: (1) pojedyncze wpisy blogowe prawników-praktyków
(LinkedIn, osobiste, nie firmowe stanowisko), (2) polskie kancelarie
lokalne/średnie z ogólnymi poradami SEO, bez usystematyzowanej listy reguł,
(3) jeden wąski, ale realnie użyteczny i firmowo podpisany fragment:
Trinity International LLP (rzeczywista kancelaria, private capital/M&A),
„Legalese: Golden rules for drafting indemnities" — dwie konkretne reguły
(obowiązek minimalizacji szkody trzeba wyłączyć wyraźnie; indemnity nie
obejmuje zaniedbania żądającego bez wyraźnego zapisu).

**Dodano:** oba testy z Trinity International LLP włączone do
`mod-shared-antywzorce-jezykowe.md` (wiersz indemnity, AJ.5) — z wyraźnym
zastrzeżeniem, że to reguły common law wymagające kwalifikacji przez art.
353¹/473 KC przed zastosowaniem w polskim reżimie, nie automatyczny import.

**Nie dodano nic więcej z tego researchu** — reszta trafień była zbyt ogólna
(„bądź jasny", „zacznij od precedensu") albo już pokryta w
`mod-shared-zlote-reguly.md`/`style-format-generowania.md`. Najsilniejszym
publicznie dostępnym, rzeczywiście autorytatywnym źródłem dla reguł
kardynalnych pozostaje Adams, *A Manual of Style for Contract Drafting*
(wyd. ABA) — już wykorzystane w v1.22, nie kancelaria, tylko podręcznik
uznawany w branży za standard i cytowany przez prawników z dużych kancelarii.

## v1.23 (2026-08-02)

**Kontekst:** dokończenie audytu z v1.22 — poprzedni przebieg nie objął
wszystkich plików konkurenta (przyznane wprost użytkownikowi). Ten przebieg
przeszedł przez pozostałe pliki: `references/normy-bezwzglednie.md`,
`antywzorce-jezykowe.md`, `essentialia-mapowanie.md`, `checklist-15.md`,
`kategorie-klauzul.md`, `legal-design.md`, `format-checklist.md`, całość
`references/baza-wiedzy/` (14 plików, przez INDEX + spot-checki), całość
`workflows/` (9 plików), `tools/legal-cite/` (mikroserwis Python) i
`examples/testowe-akta/`.

**Dodano (2 nowe moduły — realne luki, niezweryfikowane w v1.22):**
- `references/mod-shared-ius-cogens.md` — katalog konkretnych norm
  bezwzględnie obowiązujących w B2B (art. 473 § 2, 483 § 1, 484 § 2, 119 KC;
  16, 41 ust. 2 PrAut; ustawa o zatorach; art. 28 RODO), trigger
  mikroprzedsiębiorcy (art. 385⁵ KC) i pięciopunktowy test efektu
  kumulatywnego dla klauzul granicznych. `mod-shared-abusive-clauses.md`
  pokrywał wyłącznie abuzywność B2C (385¹–385³) — nic nie konsolidowało
  granic swobody umów w B2B, mimo że to główny przypadek użycia tego
  systemu (większość modułów J* to B2B). `mod-core-checklist.md` C.2 miał
  już generyczną hierarchię 4 poziomów naruszenia, ale bez konkretnego
  katalogu do poziomu 1 — ten moduł go dostarcza. Wpięty w Moduł C.
- `references/mod-shared-antywzorce-jezykowe.md` — skan **po brzmieniu**
  (frazy typu „dołoży starań", „wedle wyłącznego uznania", „wszelkie/
  jakiekolwiek", indemnity bez limitu), prostopadły do analizy po kategorii
  klauzuli (Moduł B). Grunt merytoryczny: Adams MSCD, rozdziały „Sources of
  Uncertain Meaning" i „Reasonable Efforts and Its Variants" — potwierdzone
  jako realny rozdział podręcznika (nie sparafrazowane z konkurenta, tylko
  z tego samego źródła doktrynalnego). System miał wcześniej tylko
  pojedynczą wzmiankę o „niezwłocznie" w checkliście — bez systematycznego
  skanu. Wpięty w Moduł B.

**Sprawdzone i POTWIERDZONE jako już pokryte (bez działania):**
- `baza-wiedzy/01-04, 06-07, 11, 13-14` (maintenance art. 750 KC, cap/lucrum
  cessans/wina umyślna, siła wyższa/podwykonawcy, indemnifikacja, open
  source/copyleft, wizerunek, notice&action DSA, Polityka AI) — wszystkie
  potwierdzone grepem jako już obecne w `mod-J6-it-konsorcjum.md`,
  `mod-shared-fallback-library.md` FL.2, `generator/doktryna-uzupelnienie.md`
  D.1–D.4, `mod-shared-fm-hardship.md`.
- `workflows/konfiguracja-kancelarii.md` (`practice-profile.md` per
  kancelaria) — **świadomie nieprzenoszone**, i to już udokumentowana
  decyzja architektoniczna sprzed tego audytu (`rdzen-generowania.md` R4:
  „ten system nie zakłada jednej kancelarii z jednym plikiem profilu").
  Weryfikacja potwierdziła spójność z resztą systemu, nie odkryła nowej luki.
- `workflows/cold-start-klienta.md` (trwały profil klienta między sesjami)
  — ten sam powód co wyżej: system nie zakłada trwałości pliku między
  sesjami dla pojedynczego klienta/kancelarii. Brak działania.
- `workflows/ocena-2-strony.md`, `generator-umow.md`,
  `weryfikacja-spojnosci-odeslan.md` — odpowiedniki już istnieją
  (`ocena-drugiej-strony.md`, `generator-umowy.md`,
  `weryfikacja-spojnosci-odeslan.md` — ten ostatni nawet pod tą samą nazwą).
- `checklist-15.md` — funkcjonalny odpowiednik `mod-J0-routing.md` MASTER
  CHECKLISTA + `mod-shared-missing-clause.md`. Brak działania (uniknięcie
  duplikacji, Reguła 5 z `mod-shared-zlote-reguly.md`).
- `tools/legal-cite/` (mikroserwis Python pobierający dokładny tekst
  przepisu z api.sejm.gov.pl/EUR-Lex) — **rozważone i odrzucone z powodu
  niedopasowania architektury**, nie z powodu słabości pomysłu. Ten skill to
  zestaw plików markdown czytanych przez model, nie wdrożenie z własnym
  serwerem MCP; a nawet gdyby uruchomić skrypt przez bash_tool, środowisko
  wykonawcze tego audytu ma allowlistę sieciową bez `api.sejm.gov.pl` i
  `eur-lex.europa.eu` — próba użycia skończyłaby się cichym błędem sieci.
  Ten sam cel (dokładny tekst przepisu z oficjalnego źródła) realizuje już
  R1 HARD GATE przez `web_search`/`web_fetch`, które nie mają tego
  ograniczenia w normalnej sesji użytkownika.

## v1.22 (2026-08-02)

**Kontekst:** audyt porównawczy na podstawie realnych plików konkurenta
`commercial-legal-pl` (przesłane .zip, ~40 plików) + niezależna analiza
tekstowa proponująca 8 kategorii zmian. Każdą kategorię zweryfikowano wobec
(a) faktycznego stanu tego skilla (nie deklaracji), (b) źródeł eksperckich
(Adams, *A Manual of Style for Contract Drafting*), (c) ryzyka duplikacji
sprzecznej z własną zasadą DRY.

**Dodano:**
- `references/mod-shared-zlote-reguly.md` — **realna luka, nie kosmetyka.**
  `generator/boilerplate-strukturalne.md` cytował od dawna „Złota Reguła #4"
  i „Złota Reguła #11"/„SKILL.md Zasada nadrzędna #11" — plik z takimi
  regułami nigdy nie istniał (martwe odniesienie, potwierdzone grep). Nowy
  plik koduje 12 reguł kardynalnych (definicje/wielka litera, spójna
  terminologia, odesłania, zakaz osieroconych załączników, DRY, § 1 =
  Przedmiot) + regułę nadrzędną (interes klienta vs akceptowalność dla
  drugiej strony — już realizowaną filozoficznie przez FL.1 w
  `mod-shared-fallback-library.md`, teraz sformalizowaną jako zasada
  wiążąca cały generator). Numeracja dopasowana do istniejących martwych
  odniesień, żeby je naprawić bez przepisywania. Wpięto jako BRAMKA 0 w
  `rdzen-generowania.md` i jako obowiązkowy punkt w `popraw-fragment.md`
  (edycja fragmentu = najczęstsze miejsce naruszenia reguł 2/3/5).
- `generator/boilerplate-strukturalne.md` § B.7 — warianty bazowe
  wynagrodzenia (ryczałt, T&M, abonament/SaaS, waloryzacja GUS, kamienie
  milowe). Realna luka: fallback-library ma playbook dla klauzul **spornych
  negocjacyjnie**, ale nie dla mechaniki rozliczeń jako essentialium. Treść
  napisana od zera (generyczne wzorce, nie kopiowane z żadnego źródła).

**Świadomie ODRZUCONO (zweryfikowano jako już zaimplementowane lub
niekorzystne):**
- *Pełna baza klauzul 01–19/21 wzorowana na strukturze konkurenta* — w
  większości już pokryta: klauzule strukturalne (strony, preambuła,
  definicje, końcowe, cesja, zwrot materiałów) już w
  `boilerplate-strukturalne.md`; klauzule sporne negocjacyjnie
  (odpowiedzialność, kary, wypowiedzenie, poufność, FM, zakaz konkurencji)
  już w `mod-shared-fallback-library.md`/`mod-shared-alt-drafts.md`,
  zorganizowane wg zagadnienia prawnego zamiast numeru paragrafu — to inny,
  ale nie gorszy, sposób dostępu przy analizie (analiza zaczyna się od
  problemu, nie od numeru sekcji wzorca). Realna przewaga konkurenta to
  **rzeczywiste klauzule z konkretnych umów jednej, konkretnej kancelarii**
  — tego nie da się uczciwie odtworzyć bez dostępu do cudzych,
  prawdopodobnie zastrzeżonych dokumentów; kopiowanie ich treści byłoby też
  nieuczciwe wobec źródła. Zaadresowano tylko realną, niezależną od tego
  lukę: wynagrodzenie/terminy (B.7, powyżej).
- *Style-redakcyjny-umowy jako nowy plik* — już istnieje niemal 1:1 jako
  `generator/style-format-generowania.md` (S.1–S.4), z tym samym zakresem
  (bez łaciny, „W przypadku" vs „Jeżeli", kwoty cyfrą+słownie, cudzysłowy
  typograficzne). Brak działania.
- *Model umowy jako graf zależności* — już zaimplementowane w v1.21
  (`mod-shared-model-umowy.md` MU.2 graf zależności/konfliktów reżimów,
  MU.3 wykrywanie klauzul martwych/redundantnych). Zweryfikowano obecność
  sekcji grep — potwierdzone. Brak działania.
- *Ujednolicenie triage + progi wartościowe + bramki STOP* — już obecne:
  `triage-szybki.md` ma progi (>100 000 PLN → obowiązkowe F.1 z FAZA 0
  SKILL.md) i jawne przejście 🟡/🔴 → pełna analiza. Brak działania.
- *Krótkie karty essentialia (5–8 pkt) na górze każdego modułu J** — od-
  rzucono świadomie: `mod-J0-routing.md` ma już generyczną MASTER
  CHECKLISTĘ essentialia stosowaną niezależnie od typu umowy. Dodanie 21
  zduplikowanych mini-list w każdym J* naruszałoby własną Regułę 5 (DRY,
  „jedna regulacja — jedno miejsce") z nowo dodanego `mod-shared-zlote-
  reguly.md w dniu, w którym go dodano — sprzeczność, której nie da się
  uzasadnić.

**Metodologiczna uwaga:** dokument źródłowy z rekomendacjami częściowo
opisywał stan skilla sprzed v1.21 (np. rekomendacja „brak modelu umowy jako
grafu" — nieaktualna). Weryfikacja wobec faktycznego stanu plików, nie
wobec opisu, jest właśnie tym, o co poproszono; potwierdza to sens
trzymania audytów jako osobnego kroku przed wdrożeniem jakiejkolwiek
rekomendacji „bo tak robi konkurent".


Historia zmian i uzasadnienia metodologiczne. Nie wczytywać rutynowo —
wyłącznie do wglądu przy audycie lub pytaniu o pochodzenie metodologii.

## v1.21 (2026-08-02)

**Kontekst:** dwie niezależne analizy porównawcze (własna + zewnętrzna,
"Grok") zestawiające ten skill z komercyjnym narzędziem LegalTech, 12
proponowanych funkcji. Oceniono każdą pod kątem: (a) czy to realna luka,
czy duplikat czegoś już obsłużonego, (b) czy da się to zrobić uczciwie w
architekturze markdown+LLM, bez udawania pomiaru, którego system nie ma.

**Dodano (3 nowe moduły + 1 rozszerzenie):**
- `references/mod-shared-model-umowy.md` — **Kontrakt jako obiekt danych**
  (BRAMKA 0). Ekstrakcja umowy do jednej tabeli (strony/przedmiot/
  wynagrodzenie/terminy/odpowiedzialność/rozwiązanie/poufność/IP/RODO/
  zabezpieczenia) z odesłaniami do §, czytanej przez wszystkie moduły
  PRIMARY/DOMAIN zamiast ponownego skanu całego tekstu — adresuje
  *attention dilution* opisany już w `weryfikacja-spojnosci-odeslan.md`.
  Zawiera też: MU.2 formalny graf zależności klauzul i konfliktów reżimów
  prawnych (spina istniejące WYKLADNIA/RODO/AI-ACT/ORZECZ zamiast
  dublować), MU.3 wykrywanie klauzul martwych/redundantnych/wewnętrznie
  sprzecznych (uzupełnienie mod-shared-missing-clause.md, który wykrywa
  wyłącznie braki), MU.4 — zasada stała: zakaz wskaźników liczbowych typu
  "87% egzekwowalności" czy "8.7/10 ogólnie" (patrz niżej, "Odrzucono").
- `references/mod-shared-diff-intelligence.md` — **Contract Diff
  Intelligence**. Porównanie dwóch wersji umowy z analizą konsekwencji
  zmiany na poziomie pola tabeli MU.1, klasyfikacja DODANO/USUNIĘTO/
  ZMODYFIKOWANO/PRZENIESIONO, poziom istotności na tej samej skali
  🔴🟠🟡🟢 co reszta systemu. Realna, dotąd nieobsłużona luka — różni się
  od `workflows/popraw-fragment.md` (redakcja na żądanie, nie analiza
  różnicy dwóch już istniejących wersji).
- `references/mod-core-checklist.md § D.4` — **Risk Heatmap**. Wyłącznie
  warstwa prezentacyjna (wykres przez Visualizer) nad kategoriami ryzyka
  już wyliczonymi w B.1/D.2/MCD/RYZYKO. Zero nowej treści merytorycznej,
  zero ryzyka fabrykacji liczb.

**Świadomie ODRZUCONO (fałszywa precyzja / duplikaty):**
- *Contract Health Score* i *Clause Confidence* (wynik % / X.X/10) — model
  językowy nie ma skalibrowanego rozkładu prawdopodobieństwa; taka liczba
  wygląda na pomiar, a jest sformatowanym wrażeniem modelu. System już ma
  uczciwsze, jakościowe odpowiedniki (🔴🟠🟡🟢 dla ryzyka, BEZSPORNE/PEWNE/
  WYDEDUKOWANE/SPORNE dla pewności faktu w chronologia-sprawy-v1) —
  rozszerzone na klauzule i diff zamiast wprowadzania % obok nich.
  Zasada zapisana jako MU.4 (stała, nie jednorazowa decyzja).
- *Contract Timeline* jako osobny moduł — już `mod-shared-lifecycle.md`
  (LC.1). Nowość ograniczona do wizualizacji, nie nowej logiki.
- *Clause Library 2.0* (profil klauzuli: cel/kiedy/ryzyko/alternatywy/
  orzecznictwo/wpływ na negocjacje) — już rozproszone celowo (progressive
  disclosure) po `mod-shared-alt-drafts.md` / `mod-shared-orzecznictwo-
  umow.md` / `mod-shared-neg-strategia.md`. Scalenie w megaplik zwiększa
  zużycie kontekstu bez zysku merytorycznego — sprzeczne z zasadą lazy
  loading tego systemu.
- *Negotiation Simulator* (drzewo decyzyjne ofert) — już robi to
  `mod-shared-alt-drafts.md` + `mod-shared-neg-strategia.md`; formalizacja
  jako diagram to kwestia prezentacji, nie nowej wiedzy.
- *Precedensy "najczęściej kwestionowane przez sądy"* — już PLAN MINIMUM
  5+5 orzeczeń w `mod-shared-orzecznictwo-umow.md`; dodatkowa etykieta
  częstotliwości byłaby statystyką niemożliwą do zweryfikowania pojedynczym
  wyszukiwaniem — objęta tą samą zasadą MU.4 co Health Score.

## v1.20
KROK 0-ST podniesiony z rekomendacji do jawnego ⛔ HARD GATE (ST-GATE), na
wyraźne żądanie użytkownika. Wcześniejsza wersja (v1.19) opisywała ST-INIT/
ST-TRACK/ST-FINAL jako "obowiązkowe", ale bez formalnych warunków STOP
blokujących przejście — ryzyko, że model przeczyta zalecenie i mimo to
przejdzie dalej bez inicjalizacji/aktualizacji rejestru, tak jak zdarzyło
się to w pisma-procesowe-v3 przed wdrożeniem PRE-DELIVERY-COMPLETENESS-CHECK.
Naprawa: trzy jawne bramki blokujące — ST-GATE-INIT (blokuje ROUTING DO
MODUŁÓW dopóki rejestr AU-* nie istnieje), ST-GATE-TRACK (blokuje ciche
przejście AU-x→AU-(x+1) bez wpisu w rejestrze, wymusza natychmiastowy
raport przy ⚠️ POMINIĘTY), ST-GATE-FINAL (blokuje present_files dokumentu
lub wydanie raportu F, gdy gałąź FINALIZACJA ma pominięcia bez potwierdzenia
użytkownika a/b).

## v1.19
KROK 0-ST — integracja STEP-TRACKER (shared/MOD-STEP-TRACKER.md), analogicznie
do pisma-procesowe-v3 i analizator-dowodow-v3. Wzorzec systemowy: skill
definiował 13+ etapów obowiązkowych (FAZA 0 → POV-B/C → routing → Moduł
A/B/C/D/F w trybie ANALIZA, lub GENCORE/GENBUILD/GENSHARED w trybie
REDAKCJA/DRAFT/UZUPEŁNIENIE → HYBRID-VALIDATION → STRIP-VER-GATE →
POST-VALIDATION → DISCLAIMER), ale bez mechanizmu wymuszającego informowanie
użytkownika o pominięciu etapu. Dodano rejestr AU-* (17 pozycji) w shared,
inicjalizację ST-INIT zaraz po HARD GATE GLOBALNY, ST-TRACK po każdym etapie
oraz ST-FINAL blokujący present_files dokumentu/raportu, gdy pominięto etap
finalizacji (HYBRID/STRIP/POST/DISC) bez potwierdzenia użytkownika.

## v1.18
Kwantyfikacja ryzyka wg PERT/decision-tree analysis (Marc Victor, Marjorie
Corman Aaron) zamiast ad-hoc heurystyki. Klauzule FM/hardship zakotwiczone
w ICC Force Majeure/Hardship Clause 2020 i UNIDROIT Principles art.
7.1.7/6.2.1-6.2.3. Strategia negocjacyjna uzupełniona o ZOPA i principled
negotiation (Fisher/Ury/Patton, Harvard Negotiation Project) — wszystkie
zweryfikowane w literaturze eksperckiej przed wdrożeniem.

## v1.16–1.17
Narzędzia poziomu branżowego: taksonomia klauzul wg Adams MSCD, bank
klauzul strukturalnych/boilerplate, doktryna open source/copyleft,
wizerunek, notice&action DSA, Polityka AI, standard produkcyjny legal
design (WorldCC/Hagan/Haapio) dla eksportu .docx, workflow weryfikacji
spójności odesłań, triage szybki 🟢/🟡/🔴, ocena adwersarialna z
perspektywy drugiej strony (6 kategorii ataków), ustandaryzowany workflow
poprawy pojedynczego fragmentu.

## v1.15
Rozszerzenie o GENEROWANIE OD ZERA umów i dokumentów korporacyjnych/HR/RODO:
- workflows/generator-umowy.md
- workflows/generator-regulaminu.md (usługi elektroniczne/e-commerce/SaaS)
- workflows/generator-dokumentow-korporacyjnych.md (statuty, uchwały+protokoły,
  pełnomocnictwa/prokura)
- workflows/generator-dokumentow-hr-rodo.md (regulamin pracy, polityka
  prywatności/klauzula informacyjna, Polityka AI)
- workflows/weryfikacja-spojnosci-odeslan.md
- workflows/triage-szybki.md
- workflows/ocena-drugiej-strony.md
- workflows/popraw-fragment.md
(patrz references/generator/ i workflows/)

## Mapa domenowa (J-routing)
J0 routing, J1 najem, J2 nieruchomości/UUDE, J3 dystrybucja, J4
finansowanie, J5 wykonawcze, J6 IT/SaaS/agile, J7 PZP/FIDIC, J8
konsumenckie B2C, J9 IP/prawa autorskie (art. 41-68 PrAut), J10
ubezpieczenia (OWU poza B2C), J20 founders'/spółka/statut/organy, J21
RODO/archiwizacja/regulaminy pracy-wynagradzania-ZFŚS, MA transakcje.

## Moduły współdzielone (SHARED)
NEG, ALT, WYKLADNIA, RYZYKO-KWANT, FM-HARDSHIP, RODO, LIFECYCLE, ESG,
AI-ACT, CORE-CHECKLIST, TRIAGE, SO, DA + systemowe shared/.
