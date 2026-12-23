# CHANGELOG — orzeczenia-sadowe-v2

- 2.45 (2026-12-23): Weryfikacja sygnatur w źródłach alternatywnych: SN niedostępne w bazie, sądy powszechne, NSA i WSA; sprostowane tezy, daty i sygnatury
- 2.44 (2026-12-23): Orzeczenia SN sprawdzone w pełnych tekstach z API SN: poprawione tezy, daty i cytaty
- 2.43 (2026-12-22): Orzeczenia SN przez API repozytorium SN (konektor sn 1.8.0): bez weryfikacji czlowieka, wiersze tekstu w kolejnosci strony
- 2.42 (2026-12-22): Sądy dyscyplinarne izb adwokackich: przegląd 24 izb z listy NRA, drugie orzeczenie Poznania (SD 30/21) z biblioteki plików
- 2.41 (2026-12-22): Weryfikacja źródła przez użytkownika także w czacie: okno gov.pl/sn.pl w konektorze sn (zrodlo_okno_otworz, zrodlo_okno_odczytaj), bez konektora wklejony tekst z kontrolą sygnatury, daty i cytatu, potem wznowienie kroku
- 2.40 (2026-12-16): W-5: zmiany przyszłe ujęte w t.j. w nagłówkach modułów (288 wpisów, odczyt W-4 37 par); znaczniki [OD] dla 2023/1904, 2026/507, 2026/176; rejestr zmian w czasie (W-4 11 nowelizacji); podstawy prawne pism prostych w warstwie PL (PODSTAWY-PISM-PROSTYCH.md, klucze pisma-proste-*-podstawy); uzupełnienia DR-02/03/04/08/09; KATALOG-TJ z segmentem przyszłych zmian (ELI 2026-12-16)
- 2.39 (2026-12-09): eurlex_tekst: wyrok TSUE po urzedowych punktach i sentencja; saos_pobierz: wyrok z osobnym uzasadnieniem; isap_tekst spis: dzialy z zakresem artykulow i klucze jednostek (wzor Leksio)
- 2.38 (2026-12-09): sn_pobierz, cbosa_pobierz: uzasadnienie wedlug autora (wlasne_rozwazania, relacja_innej_instancji, argumenty_stron, bez_granicy) i zakres_rozstrzygniecia; isap_tekst historia zmian przepisu z okresami (wzor Leksio)
- 2.37 (2026-12-08): konektory sp, tk, kio, etpcz, umowy, ceidg w pluginie; zrodla tylko w aplikacji (search_case_law BAZA, court_for_address, read_national_legislation) przypisane do skilli
- 2.36 (2026-12-08): saos_przepis: orzeczenia powolujace przepis sprawdzone w pelnym tekscie (wzor Leksio get_provision_materials); wybor fragmentow sn/cbosa w dokumentacji
- 2.35 (2026-12-01): Faza 3: aktualność orzeczenia wobec zmian prawa (references/AKTUALNOSC-ORZECZEN.md: kryterium TK P 7/98 i IV CSK 120/13 sprawdzone w SAOS, procedura brzmienia na dzień orzeczenia i dzień odniesienia)
- 2.34 (2026-11-14): Bazy urzędów i sądów dyscyplinarnych w orzeczenia-sadowe-v2; KAS na t.j. 2026/1492 (poprawki art. 63, 77, 82-83 UKAS); DR-02: Prawo przedsiębiorców, zastaw rejestrowy (2025/1792 i 2026/1073 jeszcze nie obowiązują)
- 2.33 (2026-11-06): migracja prawa polskiego E3: moduły prawa krajowego tego skilla i shared przeniesione do prawo-polskie-v2/krajowe/; odwołania jako klucze `JUR:` (manifest jurysdykcji prawo-polskie-v2/JURYSDYKCJA.md)
- 2.32 (2026-10-13e, AUDYT-2026-10-13e): Faza 1-Z pkt 7–8 — teza tylko ze stanowiska właściwego organu (nie zarzut, wniosek, stanowisko wnioskodawcy, zdanie odrębne); określenie sprawy z metryki porównywane z pytaniem przed lekturą tekstu, przy liście kandydatów odsiew po przedmiocie. Opis kontroli aplikacji: role fragmentów, przypięte określenie sprawy, korekta tylko przy NO_MATCH lub twierdzeniu nie w pełni wspartym, CASE_COURT_ATTRIBUTION. Kalibracja 1000 przypadków: trafność decyzji o korekcie 0,993, pominięte korekty 0.

- 2.31 (2026-10-13d, AUDYT-2026-10-13d): Faza 1-Z — kontrola zgodności trafienia z pytaniem przed prezentacją: tożsamość i przedmiot sprawy z pobranego tekstu, treść orzeczenia tylko z dokumentu, każde kryterium pytania osobno, brak trafień = wprost (bez dopasowania zastępczego przy dopytaniu), zakaz zapowiedzi zamiast wyniku, analiza błędu z rejestru aplikacji; opis kontroli aplikacji: leksykalnej (CASE_CONTENT_GROUNDING) i znaczeniowej (CASE_SEMANTIC_CHECK — orzeczenia, interpretacje, TK/KIO/TSUE/UODO/ETPC, przepisy z ELI). ⛔ Klasa błędu z aplikacji 0.1.27: II SAB/Po 175/26 (informacja publiczna) podany jako orzeczenie o halucynacjach AI pełnomocnika.

- 2.30 (2026-10-13c, AUDYT-2026-10-13c): ⛔ „Jedno trafienie w portalach 1–6 = zweryfikowane” obejmowało NSA/WSA wbrew regule snapshotu — teraz portale 1–2 i 4–6; CBOSA = 🟨 snapshot bez awansu, brak trafienia = OUT_OF_SCOPE. F-3: wyniki z LEX, Legalis i serwisów wtórnych nie są lekceważone — tropy (sygnatura i data, Dz.U. nowelizacji, data wejścia w życie) sprawdzane według gradacji źródeł. F-1: brak web_search to brak tropów z sieci, rejestry urzędowe działają dalej. Google `site:` → `web_search` z operatorem `site:` (wyszukiwarka hosta).

- 2.29 (2026-10-11b, AUDYT-2026-10-11b): `tests/test_cbosa_parser.py` — ⛔ nie importował się od dodania (moduł w `tools/`, brak ścieżki) i wymagał pytesta spoza środowiska; nic go nie uruchamiało, więc błąd był niewidoczny. Przepisany na stdlib (unittest, te same asercje): 24/24; uruchamiany przez T48 zestawu audytu.

- 2.28 (2026-10-10b, AUDYT-2026-10-10b): Faza 1-0: kolejność odkrywania (A znana sygnatura → rejestr; B nowsze → web_search + sn.pl/CBOSA; C starsze i SP → SAOS + web_search, SAOS jako cytator; D blokada sn.pl → SAOS tylko sprzed 2017); ze źródła wtórnego tylko sygnatura.

- 2.27 (2026-10-09f, AUDYT-2026-10-09f): `ORZECZENIA-OUTPUT-SCHEMA.md` przeniesiony z `shared/` do `references/` (jedyny konsument).

- 2.26 (2026-10-07g, AUDYT-2026-10-07g): `tools/cbosa_parser.py` — etykieta pola w zagnieżdżonej tabeli (`td.info-list-label > table > td.lista-label`) rozpoznana: dokument zwraca sąd i datę zamiast `null` (pomiar na żywo III OSK 1959/22 z PR #84, geek111); sekcja „powiązane” (`span.powiazane`) pominięta przy zbieraniu `/doc/{ID}`. Testy +2 (30/30); parytet z konektorem JS.

- 2.25 (2026-10-07): CBOSA — nadmiar unikalnych /doc/ ponad licznik „Znaleziono N" nie jest już driftem (strona wyników niesie też linki spoza trafień: orzeczenia powiązane, nawigacja). Parser referencyjny cbosa_parser.py: usunięto dwie gałęzie „> total → OUT_OF_SCOPE"; nadmiarowe ID to kandydaci filtrowani przez exact-match + fail-closed odczyt dokumentu. Test regresyjny (total=1, 2 linki → FOUND). Pozostałe bramki (nierozpoznany licznik, zatrzymana paginacja, niekompletny dokument, transport) bez zmian

- 2.24 (2026-10-06): SN: link = karta orzeczenia (sn.pl ?orzeczenie=ID), nie blob:/stary katalog PDF; SAOS = RZĄD 3 (agregator akademiczny), zastępczo przy awarii bazy urzędowej

- 2.23 (2026-10-05f, AUDYT-2026-10-05f): Znacznik `<!-- lex:wczytaj-gdy: ZAMOWIENIA-PUBLICZNE -->` nad „Faza 1-K — Orzecznictwo KIO / zamówienia publiczne (PZP)” (sekcja sama stanowi: „Stosuj gdy sprawa dotyczy zamówień publicznych”). Aplikacja Lex Machina dołącza ją, gdy rozpozna sprawę zamówień publicznych; w przeciwnym razie model dostaje nagłówek z informacją, że może przeczytać sekcję z pliku. Treść bez zmian.

- 2.22 (2026-10-05e, AUDYT-2026-10-05e): Nowy szablon `assets/widget-orzeczenia.html` zasilany danymi (ten sam wygląd i zakładki co `references/widget.md`; treść renderowana jako tekst, link tylko http(s)). Sekcja „Widget interaktywny”: wariant `show_widget(path, data)` ze schematem DANE oraz dotychczasowy wariant z kodem i paskiem MOD-WIDGET-IO (oznaczony `lex:wykonuje-aplikacja: WIDGET-DANE` — w aplikacji Lex Machina pomijany, na innych hostach bez zmian).

- 2.21 (2026-10-02, AUDYT-2026-10-02): `tools/cbosa_parser.py` — komórka wartości metryki CBOSA z zagnieżdżoną tabelą („Data orzeczenia”: data | „orzeczenie prawomocne”) była rozbijana na fałszywe pary; data obcinana do RRRR-MM-DD; test regresyjny (zmiana użytkownika, wdrożona z paczki `lex-mcp-kio.zip`; 25/25 testów, port JS w audyt-systemu-v4 zgodny — 26 przypadków).

**2.18 (2026-09-22, F-194) — Zasada 2B:** odwołanie do `GRAD-3b-SYM` (symbol CBOSA jako flaga wymuszająca odczyt przedmiotu) i `KALIBRACJA-PRZECIWNIK` z `shared/WERYFIKACJA-SLAD.md` 1.8; precedens NSA I OSK 590/26 jako 🟨 bez awansu (CBOSA 503, 2026-09-22).

**2.17 (2026-09-14) — retrieval/snapshot CBOSA jako materiał badawczy z jawnym provenance:**
- 2.20 (2026-09-27e, AUDYT-2026-09-27e): claude.ai po dodaniu marketplace instalował wyłącznie 4 z 32 pluginów (shared, prawny-router-v3, analizator-dowodow-v3, przesluchanie-swiadkow-v2-min90); jedyna cecha wspólna tych 4, nieobecna w żadnym z 28 pozostałych, to klucz `dependencies` we frontmatterze SKILL.md. Dodano go (`requires: [shared]` — zgodnie ze stanem faktycznym) oraz jawny manifest pluginu (name, description = description z SKILL.md, author, repository, license) — host nie musi niczego wnioskować z SKILL.md. `version` w manifeście = `version:` z SKILL.md (pilnuje T38 w audyt-systemu-v4) — host rozpoznaje aktualizację po podbiciu wersji. Treść skilla bez zmian.
- 2.19 (2026-09-23, AUDYT-2026-09-23b): kanon E-1…E-5 (`shared/HIERARCHIA-ZRODEL.md` 1.10): instrukcje weryfikacji „w ISAP” / „isap.sejm.gov.pl →” zamienione na „w ELI (RZĄD 1)” (1 plików); ISAP pozostaje adresem dla człowieka; wpisy historyczne („zweryfikowano w ISAP …”) bez zmian.
- fallback V-SYG-0.5 nie jest już redukowany do samego ISTNIENIA, gdy host
  faktycznie zwraca oficjalny snapshot `/doc/{ID}`;
- obowiązkowe: POST-CHECK HOSTA → exact-match → content_scope;
- `site:` nie jest filtrem bezpieczeństwa;
- snapshot może dostarczyć metrykę, sentencję i uzasadnienie, ale pozostaje
  `CRAWLED_OR_INDEXED` i sam nie uzyskuje ✅ [VER];
- direct parser i jego testy 22/22 pozostają bez zmian.
**2.16 (2026-09-14) — integracja adaptera CBOSA z kanonicznym routingiem źródeł:**
- CBOSA powiązana z `shared/HIERARCHIA-ZRODEL.md` jako RZĄD 2A oraz z
  `SYGNATURY`, `DOSTEP-MASZYNOWY-API`, `PRAWO-HARDGATE-ORZECZENIA` i MCP fallback.
- Parser hardened fail-closed: krytyczny drift HTML, nieznany licznik, przerwany
  transport, Content-Length mismatch i błąd kandydata → OUT_OF_SCOPE.
- Dodano sesyjną kontrolę paginacji i wykrywanie zapętlenia/duplikatów.
- Brak opublikowanego uzasadnienia = FOUND dla metryki/sentencji z
  `reasoning_available=false`; nie wolno wtedy przypisywać tezy z uzasadnienia.
- Zestaw regresyjny rozszerzony do **22/22 PASS**.
- Reguła 7: pełny skill wydawany jako ZIP, nie sam diff.

> Pełna historia napraw i zmian wersji. Wyniesiona z SKILL.md 2026-07-12
> (runda 2 — redukcja kosztu kontekstu) — treść skopiowana 1:1, bez zmian.
> Wczytuj TYLKO gdy potrzebujesz historii konkretnej naprawy.

**2.15 (2026-09-14) — bezpośredni adapter HTML CBOSA + exact-match NSA/WSA:**
- Dodano `references/CBOSA-ADAPTER.md`: odtworzony kontrakt formularza
  `POST /cbo/search`, sesyjnej paginacji `GET /cbo/find?p=N` i pełnego
  dokumentu `GET /doc/{ID}`. Dostępność CBOSA jest od tej wersji mierzona
  świeżo w bieżącym runtime; historyczny pomiar 503 nie jest globalnym stanem.
  Przy niedostępności pozostaje kanoniczny fallback `shared/SYGNATURY.md`,
  V-SYG-0.5.
- Dodano własny, bez-zależnościowy parser `tools/cbosa_parser.py`. Wyciąga
  `/doc/{ID}`, sygnaturę, sąd, datę, sentencję i pełne uzasadnienie; filtruje
  CAŁY zbiór po znormalizowanym exact-match. Wynik: `FOUND` / `NOT_FOUND` /
  `AMBIGUOUS` / `OUT_OF_SCOPE`; „blisko pasujące” sygnatury są jawnie
  odrzucane i raportowane.
- Fail-closed rozszerzono na kompletność wyniku: niepełna paginacja, zmiana
  kontraktu HTML albo błąd odczytu któregokolwiek kandydata blokują negatywny
  wniosek i dają `OUT_OF_SCOPE`.
- Zakres `FOUND` z direct CBOSA podniesiono do `ISTNIENIE+TREŚĆ` po faktycznym
  odczycie `/doc/{ID}`; poziom `FRAGMENT` nadal wymaga pinpointu zgodnie z
  `shared/WERYFIKACJA-SLAD.md`.
- Dodano `tests/test_cbosa_parser.py`. Test lokalny: **6/6 PASS** — deduplikacja
  doc-id, pełna treść, FOUND + odrzucenie near-match, NOT_FOUND, AMBIGUOUS,
  OUT_OF_SCOPE przy wymaganej paginacji. W trakcie testu wykryto i naprawiono
  dwa realne tryby regresji parsera: kropki w skrócie repertorium
  (`f.s.k.` → `FSK`) oraz `<br>` jako element pusty, który nie może
  zwiększać głębokości parsera sekcji.
- Kontrolę struktury wykonano dodatkowo na publicznym fixture CBOSA
  `II FSK 2870/18` z projektu `matematicsolutions/mcp-nsa`: rzeczywisty
  dokument zawiera tytuł, Sąd, Datę orzeczenia, Sentencję i ponad 51 tys.
  znaków HTML uzasadnienia; fixture listy wyników zawiera realne linki
  `/doc/{ID}`. To kontrola struktury realnego HTML, nie własny test live
  sieciowy.
- ⛔ Ograniczenie pomiaru tej sesji: środowisko kontenerowe nie miało DNS do
  CBOSA, więc nie raportuje się fikcyjnego „live socket testu”. Kształt requestu
  został niezależnie potwierdzony przez publiczne implementacje
  `matematicsolutions/mcp-nsa` i `worldwidelaw/legal-sources`, a runtime
  skilla ma obowiązek wykonać fresh probe.
- **Reguła 7 OUTPUT-COMPLETENESS:** zmiana jest wydawana jako cały
  `orzeczenia-sadowe-v2` ze wszystkimi plikami i podfolderami oraz
  zaktualizowanym manifestem/checksumami, nie jako sam diff.
- Wykryto pre-existing drift: `SKILL.md` był już w wersji 2.14, podczas gdy
  lokalny CHANGELOG kończył się na 2.11 (a stopka wskazywała 2.6). Wersja 2.15
  przywraca poprawny bieżący wpis bez wymyślania nieudokumentowanej historii
  wersji 2.12–2.14.

**2.7 (2026-07-12, runda 2):** wyniesienie tej sekcji CHANGELOG (112 linii,
wersje 2.1–2.6) z SKILL.md do osobnego pliku referencyjnego — SKILL.md
skrócony z 940 do 836 linii bez utraty ani jednej informacji. Powód: SKILL.md
jest wczytywany w całości przy każdym wywołaniu tego skilla, a historia
napraw jest potrzebna wyłącznie przy audycie/debugowaniu regresji, nie w
normalnym toku wyszukiwania orzeczeń.

- 2.11 (2026-08-24, sesja audytowa audyt-systemu-v4, flaga **F-127**): NAPRAWA wstawki F-115 z sesji 08-23i — blok `SELF-CHECK ANTY-FASADA` był wstawiony W ŚRODEK ZDANIA akapitu AKTUALIZACJA 2026-07-15 — rozerwał frazę „— jako HARD GATE ⟨blok⟩ aktywny w całym systemie", przez co zdanie o nadrzędności PRAWO-HARDGATE było nieczytelne. Blok przeniesiony za zamknięty akapit; zdanie sklejone i przywrócone do pierwotnego brzmienia. Klasa błędu: REGUŁA 5 bloku HARDGATE-AUDYT (`audyt-systemu-v4/references/WARN-OTWARTE.md`) — wstawianie treści bez kontroli struktury docelowej. Kontrola po naprawie: parzystość znaczników ``` zachowana, spis nagłówków identyczny przed/po. Pełny opis: `audyt-systemu-v4/references/AUDIT-JOURNAL.md`, wpis AUDYT-2026-08-24.

- 2.10 (2026-08-23i, sesja audytowa audyt-systemu-v4, flaga F-115): self-check ANTY-FASADA podłączony jako WYWOŁANIE modułu kanonicznego `shared/SELF-CHECK-ANTY-FASADA.md`, bramka dodana — skill jej NIE MIAŁ mimo że cytuje orzeczenia najczęściej w systemie (P1). Powód modułu zamiast kopii: gdy F-117 dodała regułę AF-6 i drugą pozycję listy do `shared/PRAWO-HARDGATE.md`, żadna z 7 istniejących kopii nie została zaktualizowana — źródło miało 2 pozycje, kopie 1. Pełny opis: `audyt-systemu-v4/references/AUDIT-JOURNAL.md`, wpis AUDYT-2026-08-23i.

## CHANGELOG

**2.9.1 (2026-07-17, naprawa YAML):** Usunięto z pola `description` w
`SKILL.md` wpisy changelog (v2.9/v2.7/v2.6/v2.5), które od wersji 2.7
(migracja CHANGELOG do tego pliku) błędnie pozostawały RÓWNIEŻ w opisie
wyzwalającym skilla, mimo że migracja miała je stamtąd usunąć — zamiast
tego kolejne wersje (2.9) dopisywały nowe wpisy w tym samym miejscu,
powtarzając błąd. Skutek: opis skilla (kluczowy dla trafności triggerowania
wg zasad skill-creator) był rozwadniany historią zmian zamiast zwięzłym
opisem funkcji. Poprawiono: `description` zawiera teraz wyłącznie
funkcjonalny opis + jedno zdanie odsyłające do tego pliku po pełną
historię. Żadna informacja nie została utracona — wszystkie 4 wpisy
(2.5, 2.6, 2.7, 2.9) już istniały w tym pliku przed naprawą. Zgłoszone
przez użytkownika jako "napraw yaml" po przesłaniu zip z poprzedniej tury.

**2.9 (2026-07-17):** Dodano Zasadę 5B — `otkzu.trybunal.gov.pl` (Zbiór
Urzędowy TK, oficjalne archiwum pełnych tekstów wyroków/postanowień) wpięty
jako źródło Tier 1, RÓWNOWAŻNE `trybunal.gov.pl/orzeczenia` (ten sam organ,
inny punkt dostępu do tej samej treści urzędowej — nie osobna instytucja).
Kontekst: użytkownik zapytał, czy baza orzeczeń TK jest wpięta jako źródło
do przeszukiwania; odpowiedź brzmiała "częściowo" — trybunal.gov.pl/orzeczenia
(wyszukiwarka) był już Tier 1 #4 od wcześniejszych wersji skilla, ale
otkzu.trybunal.gov.pl (archiwum pełnych tekstów, faktycznie użyte przy
weryfikacji orzeczeń wpiętych do DR-01 w tej samej sesji: P 31/02, K 8/98,
K 4/10, SK 37/19) nie był nigdzie osobno wymieniony. Dodano: wpis w opisie
skilla (nagłówek), Zasada 5 (rozszerzona), nowa Zasada 5B (pełny opis: kiedy
sięgać, format oznaczenia OTK ZU nr X/Rok poz. Y / OTK-A RRRR/N/poz., wzorzec
URL `downloadOTK?mpo=`), Zasada 7 (drzewo hierarchii Tier 1), Faza 1-T.4
(pełnotekstowe wyszukiwanie). Wzorowano na istniejącym wzorcu Zasady 5A
(sieć lokalna SA/SO/SR jako sub-źródło pod parasolem Tier 1 głównego portalu).

**2.6 (2026-07-06):**
- **Nowa Zasada 11 — PLAN MINIMUM: 5 orzeczeń wspierających + 5 linii
  przeciwnej (o ile istnieje), zawsze z przesłankami rozstrzygnięcia.**
  Wdrożone na wyraźne polecenie użytkownika, zgodnie z zaleceniem audytu:
  dotychczasowa Zasada 10 (BILANS) wymuszała UJAWNIENIE liczebnej przewagi
  linii przeciwnej, ale nie ustanawiała docelowej liczby orzeczeń do
  zaprezentowania ani obowiązku wskazania przesłanek/czynnika odróżniającego
  per orzeczenie — sama sygnatura + jednozdaniowa teza nie dawały pełnego
  obrazu, dlaczego sąd rozstrzygnął tak, a nie inaczej.
- Rozszerzono Fazę 1-D (Krok 2) o cel ilościowy: 5 orzeczeń linii przeciwnej,
  z instrukcją kontynuacji wyszukiwania (kolejne portale/frazy), jeśli po
  2 obowiązkowych zapytaniach jest ich mniej.
- Rozszerzono szablon Raportu końcowego (Faza 4) o sekcje [A]/[B] z listą do
  5+5 orzeczeń, przesłankami (2–4 zdania, parafraza, limit cytatu Zasada 3
  nadal obowiązuje) oraz — dla linii przeciwnej — obowiązkowym czynnikiem
  odróżniającym.
- Zaktualizowano sekwencję działania: nowy krok 9 „Zrealizuj PLAN MINIMUM"
  przed generowaniem raportu (poprzedni krok 9 → 10, poprzedni krok 10 → 11).
- Jakość ponad ilość: Zasada 11 wyraźnie zastrzega, że dopasowanie (Zasada 9)
  ma pierwszeństwo przed liczbą — zakaz „dopychania" do 5 orzeczeniem
  niedopasowanym lub o odwrotnym kierunku; gdy faktycznie istnieje mniej niż
  5, raport ma to wprost odnotować, nie ukrywać.
- **Poprawki z audytu audyt-systemu-v4 (2026-07-06, sesja WARN-DESC-ORZ):**
  description skrócone z 990/1020 (⚠️ WARN, blisko limitu 1024) do 835 znaków
  (✅ OK) — usunięto historyczny wpis v2.4 z description (pozostaje w
  CHANGELOG); `references/widget.md` uzupełniony o pole `.orz-przeslanki`
  (obie karty: Kat. 6A i zwykła) + styl CSS — bez tego widget nie odzwierciedlał
  nowego wymogu Zasady 11 (naruszenie ZASADY 7 OUTPUT-COMPLETENESS z
  audyt-systemu-v4 4.5, gdyby pozostało niescalone); zweryfikowano 2A (13/13
  ścieżek `view` istnieje na dysku), 2D-1 (0 zbędnych interlini), 2D-2 (0
  wstawek opisowych) — brak CRIT/WARN po naprawie.

**2.5 (2026-07-05d):**
- **Nowa Faza 1-K — orzecznictwo KIO / zamówienia publiczne.** Luka wykryta
  podczas oceny zewnętrznego repo `kio-orzeczenia-mcp`: portal `orzeczenia.
  uzp.gov.pl` (KIO + skargi SO/SA/SN) nie występował dotąd nigdzie w
  hierarchii portali tego skilla. Procedura wyszukiwania i cytowania
  zweryfikowana bezpośrednim fetchem (nie skopiowana z żadnego repo):
  `Home/Search?Phrase=...&Fle=...&SCnt=...`, strona szczegółów z pełnymi
  metadanymi (w tym otagowane pole "Sposób rozstrzygnięcia" — tańszy test
  GUARD INSTYTUCJA niż czytanie uzasadnienia), `Home/ContentHtml/{id}` /
  `Home/PdfContent/{id}` dla pełnej treści.
- **Korekta:** `kio.gov.pl` (używane w `dr-07/modules/mod-PZP-...-KIO.md`
  jako "wyszukiwarka wyroków") przekierowuje na strony informacyjne
  `uzp.gov.pl/kio`, NIE hostuje wyszukiwarki — poprawiono w obu miejscach.
- Zasada 5 i Zasada 7 (hierarchia Tier) rozszerzone o KIO/orzeczenia.uzp.gov.pl.
- Uczciwie odnotowano: rozbieżność endpointów względem `kio-orzeczenia-mcp`
  (ten POC deklaruje `/Home/HtmlContent/{id}`, żywy portal zwrócił
  `/Home/Details/{id}` + `/Home/ContentHtml/{id}`) — spójne z jego własnym
  zgłoszeniem 4/4 nieudanych testów live w CHANGELOG tamtego repo.

**2.4 (2026-07-05c) — SCALENIE dwóch rozgałęzionych dostaw 2.3:**
- Wykryto podczas przesłania pliku przez użytkownika: żywy system miał
  wersję 2.2 (bez Fazy 1-T i bez Zasady 2A) — obie poprzednie dostawy 2.3
  (ta niżej: Faza 1-T/SAOS-CBOSA; oraz równoległa: Zasada 2A/NSA I FZ 104/26)
  powstały NIEZALEŻNIE na tej samej bazie 2.2 i nigdy nie zostały scalone
  ani wdrożone — stąd kolizja numeru wersji 2.3 użytego dwukrotnie dla
  różnej treści.
- Ten plik = Faza 1-T (poniżej) + wstawiona Zasada 2A (w sekcji "Zasady
  fundamentalne", po Zasadzie 2) + zdanie łączące oba mechanizmy (gradient
  TREŚĆ stosuje się też do kandydatów z SAOS/CBOSA, nie tylko z web_search).
- Opis (`description`) przebudowany pod limit MOD-DESCRIPTION (864 znaki —
  status OK), skróceniu uległy szczegóły v2.1 (już nieaktualne priorytetowo).
- Od tej wersji: **każda przyszła zmiana wchodzi na TEN plik**, nie na
  równoległą kopię — zapobiega to powtórce tej kolizji.

**2.3 (2026-07-05):**
- **Naprawa CRIT (MOD-DESCRIPTION):** pierwsza wersja opisu v2.3 miała 1256 znaków
  (limit 1024) — skrócono do 888 znaków, zachowując triggery, wersję i kluczowe
  ograniczenia; szczegóły techniczne (parametry SAOS API, procedura CBOSA) przeniesione
  wyłącznie do treści skilla (Faza 1-T), zgodnie z procedurą naprawy MOD-DESCRIPTION.
- Dodano Fazę 1-T (wyszukiwanie pełnotekstowe po treści tezy) — na wyraźny wniosek
  użytkownika o zastąpienie pośredniego wyszukiwania (przez agregatory/web_search)
  bezpośrednim zapytaniem do źródeł indeksujących pełny tekst:
  - **SAOS REST API bezpośrednio** (`https://www.saos.org.pl/api/search/judgments`,
    parametr `all` do przeszukania treści/tezy/uzasadnienia + filtry
    `judgmentDateFrom/To`, `courtType`, `ccCourtType`, `ccCourtName`, `judgmentTypes`,
    `keywords`) — zweryfikowane wg oficjalnej dokumentacji API (CeON/saos,
    saos.org.pl/help).
  - **CBOSA (orzeczenia.nsa.gov.pl)** — udokumentowano, że NIE ma publicznego API
    (wniosek KIDP o jego udostępnienie pozostał bez odpowiedzi) i że dostęp do
    pola pełnotekstowego „Treść wyroku" jest wyłącznie przez formularz WWW
    (w odróżnieniu od pola „Powołane przepisy", które przeszukuje tylko słownik
    kontrolowany) — z zastrzeżeniem o blokadzie automatyzacji (captcha).
  - Procedura dwuetapowa dla obu źródeł: [1] zapytanie pełnotekstowe → kandydaci,
    [2] V-SYG + potwierdzenie w portalu Tier 1 dopiero przed cytowaniem (1-T.3) —
    SAOS/CBOSA jako etap wyszukania nie zwalnia z Zasady 1/5.
  - Zasada rozszerzona (1-T.4) na inne portale z polem pełnotekstowym (sn.pl,
    trybunal.gov.pl, część portali lokalnych SA/SO/SR).
  - Zaktualizowano „Strategię" w Fazie 1 i sekwencję działania (krok 5), by
    kierować do Fazy 1-T, gdy celem jest dopasowanie dosłownej tezy.

**2.2 (2026-07-01):**
- Rozszerzono bazę portali o sieć lokalną sądów apelacyjnych/okręgowych/rejonowych
  (Zasada 5A, Faza 1-L) — nowy plik `references/PORTALE-LOKALNE.md` ze wzorcem URL
  i listą portali głównych sądów.
- Doprecyzowano, że CBOSA (orzeczenia.nsa.gov.pl) obejmuje NSA oraz wszystkie 16 WSA
  jedną bazą (Zasada 7).
- Dodano Fazę 0-C (profil oczekiwanego rozstrzygnięcia) i Fazę 1-D (dopasowanie
  tezy + obowiązkowy test kierunku przeciwnego) — Zasada 9.
- Dodano ilościowy mechanizm BILANS LINII ORZECZNICZEJ z progami i alertem
  krytycznym 🔴 BILANS NIEKORZYSTNY przy przewadze lub równowadze linii
  przeciwnej — Zasada 10, Faza 2, Faza 4.
- Zaktualizowano tabelę obsługi błędów/fallback i sekwencję działania (10 kroków).
- `references/widget.md`: dodano mapowanie alertu BILANS oraz szablon bloku
  „Bilans linii orzeczniczej" w zakładce Raport.

**2.1:** uchwały 7 SN jako Kat. 6A z priorytetem; obsługa jurysdykcji zagranicznych
(Tier 4); fallback przy niedostępności narzędzi sieciowych; dziedzinowe progi
alertu STARE; szablon zakładki Alerty; integracja SYGNATURY.
