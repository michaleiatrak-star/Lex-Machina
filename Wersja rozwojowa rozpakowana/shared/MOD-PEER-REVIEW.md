# MOD-PEER-REVIEW — weryfikacja krzyżowa pisma przed złożeniem

> Wersja: 2.1.0 (2026-12-19, F-246: trzecia rola — przeciwnik procesowy; reguła R-8 o przypisywaniu twierdzeń
> przeciwnikowi; F-245: sędzia referent właściwy dla sprawy i red team strony) | Typ: moduł jakości | shared/
> Wywoływany z: pisma-procesowe-v3 (W3, krok W3.7 — po HYBRID-VALIDATION)
> Opcjonalny: TAK — aktywuj gdy pismo ma status GOTOWE DO ZŁOŻENIA i dotyczy
>             sprawy o wartości powyżej progu istotności lub wysokiego ryzyka
> Podstawa ekspercka: Suntum ALI-ABA 2007 ("No pleading of substance leaves the office without first being
> freely circulated to at least one other attorney."); A. Scalia, B.A. Garner, Making Your Case: The Art of
> Persuading Judges (2008) — jak sędzia czyta pismo; G. Klein, Performing a Project Premortem, Harvard Business
> Review, wrzesień 2007 — pre-mortem; art. 233 § 1 k.p.c. — ocena całego zebranego materiału.

---

## 1. Cel

Trzy niezależne przeglądy gotowego pisma, każdy w osobnym kontekście:
- **sędzia referent** (§3.1) — organ, który rozstrzyga na podstawie pisma, dobrany do tej sprawy;
- **red team strony** (§3.2) — zespół strony, który zakłada przegraną i szuka jej przyczyn;
- **przeciwnik procesowy** (§3.3) — pełnomocnik drugiej strony, który szuka każdej nieprawdy w piśmie,
  zaczynając od twierdzeń przypisanych jego klientom (R-8).

Niezależność to izolacja techniczna, nie polecenie „bądź bezstronny” (LEGAL GAUNTLET v3, II.4): nowy kontekst,
brak historii autora, na wejściu tylko pismo (bez CZĘŚCI ROBOCZEJ), wcześniejsze pisma strony, akta i lista
powołań zweryfikowanych. Trzy tryby:

| Środowisko | Jak | Izolacja |
|---|---|---|
| Claude Code | subagenci `shared:sedzia-referent`, `shared:red-team-strony` i `shared:przeciwnik-procesowy` (`shared/agents/`), uruchamiani równolegle | BLIND |
| Aplikacja Lex Machina (modele w chmurze, sprawa z aktami) | narzędzie `independent_review`: trzy osobne wywołania modelu (sędzia, red team, przeciwnik) bez historii; akta czyta aplikacja (każdy dokument, także materiał przeciwnika); test znacznika autora | BLIND albo NON_BLIND (wynik narzędzia) |
| Pozostałe (claude.ai, API, Codex, model lokalny) | role kolejno w tym samym kontekście co autor | NON_BLIND |

**NON_BLIND** = wewnętrzny przegląd, nie niezależna ocena. Napisz to w raporcie wprost. Do żadnej roli nie
przekazuj: własnych ocen, listy mocnych tez, wyników wcześniejszego przeglądu ani oczekiwanego werdyktu.
Red team dostaje dodatkowo wiążące decyzje użytkownika i limit stron (to decyzje, nie rozumowanie autora);
sędzia i przeciwnik ich nie dostają. Druga runda = nowe wywołanie (nowy subagent / nowe `independent_review`),
nigdy pytanie w starej sesji; najwyżej 2 rundy i tylko po materialnej zmianie pisma.

Wejście wszystkich ról:
1. pismo do przeglądu;
2. WSZYSTKIE wcześniejsze pisma tej samej strony w sprawie (R-1);
3. akta, także pisma i dowody przeciwnika, ze skanami;
4. lista powołań zweryfikowanych w W3.1/W3.2 (przepis, orzeczenie, karta akt sprawdzona na skanie) (R-4).

---

## 2. Warunek aktywacji

```
AKTYWUJ MOD-PEER-REVIEW gdy WSZYSTKIE są prawdą:
  ✓ Pismo ma status GOTOWE DO ZŁOŻENIA (W3.6 zamknięte)
  ✓ Co najmniej jedno z:
    - wartość przedmiotu sporu > 50 000 zł, LUB
    - pismo zawiera ≥3 żądania, LUB
    - pismo jest apelacją / zażaleniem do SN/SA, LUB
    - użytkownik wpisał "peer review" / "sprawdź jeszcze raz" / "adwokat diabła" / "sędzia" / "red team" / "przeciwnik"

NIE AKTYWUJ gdy:
  - pisma-proste-v2 (pisma jednotemowe — peer review nadmiarowy)
  - użytkownik wyraźnie rezygnuje: "pomiń peer review" / "złóż bez weryfikacji"
```

---

## 3. Role

### 3.1 Sędzia referent właściwy dla sprawy (`shared:sedzia-referent`)

SR-1 PROFIL — z oznaczenia pisma i akt: organ, rodzaj, instancja, wydział, tryb, stadium, skład, czy strona ma
profesjonalnego pełnomocnika. Rola stosuje reguły TEGO organu:

| Organ | Czym rozstrzyga pismo | Na co patrzy najpierw |
|---|---|---|
| Sąd powszechny, I instancja (cywilny, gospodarczy, rodzinny) | k.p.c. | forma pisma (205³), istotność dowodów (227, 235²), ciężar dowodu, fakty przyznane (229, 230) |
| Sąd pracy i ubezpieczeń społecznych | k.p.c., przepisy o sprawach z zakresu prawa pracy | jak wyżej oraz pouczenia i ustne zgłoszenia pracownika bez pełnomocnika |
| Sąd odwoławczy (SO, SA) | k.p.c. / k.p.k. — postępowanie odwoławcze | granice zaskarżenia, zarzuty, nowe fakty i dowody (prekluzja) |
| SN (skarga kasacyjna, nadzwyczajna) | k.p.c. / k.p.k., ustawa o SN | przedsąd, podstawy kasacyjne, wymogi formalne |
| Sąd karny / wykroczeniowy | k.p.k. / k.p.w. | dopuszczalność, inicjatywa dowodowa, granice oskarżenia |
| WSA / NSA | p.p.s.a. | kontrola legalności, wyczerpanie środków, termin skargi |
| Organ administracji | k.p.a. / Ordynacja podatkowa | właściwość, strona, termin, uzasadnienie faktyczne i prawne |
| KIO | p.z.p. | termin, interes, zarzuty w odwołaniu |
| Sąd lub rzecznik dyscyplinarny | ustawa ustrojowa zawodu, regulamin | przedmiot przewinienia, przedawnienie |
| Organ zagraniczny | procedura tej jurysdykcji (UP-5) | dopuszczalność według tamtego prawa |

SR-2 Dopuszczalność przed meritum (MOD-DOPUSZCZALNOSC-GATE D1–D8). Wada wykluczająca żądanie = KRYTYCZNA.
SR-3 Rozstrzygnięcie KAŻDEGO wniosku (petitum i dowody): uwzględniam / częściowo / pomijam / oddalam / zwrot,
     z podstawą. Wnioski ewentualne oceniaj także pod kątem, czy chronią przed zwrotem całego pisma.
SR-4 Oceny 1–10 obu stron: siła merytoryczna, warsztat, zgodność z aktami, wiarygodność autora.
SR-5 Co przekonuje i co pomija jako dygresję — u każdej strony, z cytatem.
SR-6 Pytania na rozprawę: po 5 do każdej strony.
SR-7 Notatka referenta: najbardziej narażone żądania i podmioty, kluczowe ustalenia, rola biegłego, kwota;
     odbiór autorów (amator / profesjonalista / strona zaangażowana w konflikt) ze zdaniami.
Pytania kontrolne z dawnej roli sądu pozostają: czy po dwóch akapitach wiadomo, o co chodzi; czy żądanie da się
wpisać do sentencji; czy każde twierdzenie ma dowód; czy język jest procesowy; czy pismo jest dłuższe niż
trzeba (MOD-KONCENTRACJA); czy forma pozwala je przyjąć (MOD-PISMO-W-TOKU PT-1/PT-2).

### 3.2 Red team strony (`shared:red-team-strony`)

RT-1 Pre-mortem (Klein): strona przegrała — 5–7 przyczyn od najgroźniejszej, także z urzędu.
RT-2 Steelman przeciwnika z akt dla każdej przyczyny; czy pisma strony to rozbrajają (TAK / CZĘŚCIOWO / NIE).
RT-3 Nieużyte atuty z akt (z adnotacją R-2 i miejscem w aktach).
RT-4 Najwyżej 6 poprawek według wpływu: brzmienie, miejsce, uzasadnienie, adnotacja R-2, budżet stron (R-5).
RT-5 Czego nie ruszać — mocne fragmenty z funkcją.
RT-6 Interes strony i spójność: żądania z W1, czego strona nie chce ujawniać, zgodność z jej wcześniejszymi
     pismami i zeznaniami, oś pisma w trzech zdaniach, przyznania niekorzystne (także ukryte), zdania, które
     wyrwane z kontekstu szkodzą, cytaty zarzutów przeciwnika zamiast ich ucięcia (MOD-ATAK-NA-SWIADKA SW-CYT).

### 3.3 Przeciwnik procesowy (`shared:przeciwnik-procesowy`)

Profesjonalny pełnomocnik drugiej strony, który chce wygrać — nie bezstronny recenzent. Red team pyta „dlaczego
przegramy”; przeciwnik robi to, co naprawdę zrobi druga strona: sprawdza każde słowo przypisane swoim klientom.

PP-1 Rejestr atrybucji (R-8): KAŻDE zdanie przypisujące przeciwnikowi lub jego pełnomocnikowi stanowisko,
     zastrzeżenie, oświadczenie, przyznanie, milczenie albo działanie — także rzeczownikowo („Zastrzeżenie, że…”).
     Tabela | zdanie | źródło (plik, karta, cytat) | OCR/skan | ZGODNE / NADINTERPRETACJA / BRAK ŹRÓDŁA |.
     BRAK ŹRÓDŁA = KRYTYCZNA.
PP-2 Fakty, daty, kwoty, karty i cytaty z akt porównane ze źródłem.
PP-3 Wnioski procesowe przeciwnika: zwrot lub odrzucenie pisma, pominięcie dowodów, zaprzeczenia
     (art. 229–230 k.p.c. albo odpowiednik procedury).
PP-4 Szkic odpowiedzi: 5–8 akapitów z cytatami z akt.
PP-5 Czego przeciwnik nie odeprze (3–5 punktów z cytatem).
PP-6 Odbiór autora i jak przeciwnik go wykorzysta.

### 3.4 Reguły wspólne R-1…R-8 (F-245, F-246)

Każda reguła odpowiada błędowi zmierzonemu w teście na rzeczywistej sprawie z zakresu prawa pracy (dwie rundy recenzji):

| Reguła | Treść | Błąd, który zamyka |
|---|---|---|
| R-1 | Czytaj ŁĄCZNIE pismo i wszystkie wcześniejsze pisma strony; argument z wcześniejszego pisma jest w sprawie. | Recenzenci proponowali dopisać argumenty obecne we wcześniejszym piśmie strony. |
| R-2 | Każda propozycja dodania: wynik wyszukiwania w pismach strony („brak w …” albo „jest w … pkt X — odpada”). Propozycja bez adnotacji jest nieważna. | Jak wyżej. |
| R-3 | Brak w OCR ≠ brak w aktach. Przed „brak w aktach” wyrenderuj stronę skanu i obejrzyj ją; podaj, czy sprawdzono OCR, czy skan. | Cytat z karty akt uznany za nieistniejący, bo OCR go zgubił. |
| R-4 | Powołań z listy zweryfikowanych nie oznaczaj jako niesprawdzonych; możesz kwestionować ich zastosowanie. Hipotezy o prawie bez źródła = [NIEWERYFIKOWANE], bez wniosków. | Sprawdzone przepisy oznaczane jako niesprawdzone; niesprawdzona hipoteza o zmianie numeracji zbioru zasad etyki podana jak fakt. |
| R-5 | Propozycja skrócenia lub usunięcia musi wskazać funkcję fragmentu i stratę. Dosłowny cytat przeciwnika użyty do wykazania różnicy miar lub sprzeczności to dowód, nie emocje. | Zalecenie usunięcia zestawienia z pismem przeciwnika jako „emocjonalnego”; skrót, który usunął z niego kluczowy cytat. |
| R-6 | Sędzia ocenia według reguł organu z SR-1, nie ogólnego „sądu”. | Ogólna rola sądu nie widziała przepisów szczególnych dla sprawy pracy. |
| R-7 | Decyzje użytkownika przekazane red teamowi są wiążące; wskazuje się tylko, jak je zabezpieczyć. | Recenzenci wracali do decyzji, które użytkownik już podjął. |
| R-8 | Każde zdanie przypisujące przeciwnikowi stanowisko, zastrzeżenie, oświadczenie, przyznanie, milczenie lub działanie — także w formie rzeczownikowej — sprawdza się w jego pismach (skan przy braku w OCR). Brak źródła = KRYTYCZNA. Mechanicznie: flaga ATRYBUCJA w `rejestr_twierdzen.py lista` (RT-9) łapie też formy rzeczownikowe. | W piśmie pozostało zdanie „Zastrzeżenie, że pełnomocnik nie odpowiada za informacje uzyskane od klienta…”, którego przeciwnik nigdy nie napisał; flaga ATRYBUCJA szukała tylko czasowników, a dwie rundy recenzentów go nie sprawdziły. |

---

## 4. Raport peer review (format wyjściowy)

```
RAPORT MOD-PEER-REVIEW
═══════════════════════════════════════════════════════════
Pismo:      [typ] | Sprawa: [sygn./opis] | Data: [data] | Wersja: [nr]
Weryfikacja: pisma-procesowe-v3 W3.7
Izolacja:   [BLIND — tryb: subagenci / independent_review | NON_BLIND — powód]
═══════════════════════════════════════════════════════════

SĘDZIA REFERENT — profil: [organ, wydział, instancja, tryb]
  Rozstrzygnięcia wniosków: | wniosek | rozstrzygnięcie | podstawa | uzasadnienie |
  Oceny 1–10 (strona / przeciwnik): merytorycznie, warsztat, zgodność z aktami, wiarygodność
  Przekonuje / pomija: [z cytatami]
  Pytania na rozprawę: [5 + 5]
  Notatka referenta: [narażone żądania, ustalenia, biegły, kwota; odbiór autorów]
  Werdykt sędziego: PEER-OK / PEER-UWAGI / PEER-STOP

RED TEAM STRONY
  Pre-mortem: | przyczyna | steelman przeciwnika | rozbraja (TAK/CZĘŚCIOWO/NIE) | poprawka |
  Nieużyte atuty: [z adnotacją R-2]
  Poprawki (≤ 6): | brzmienie | miejsce | adnotacja R-2 | co skrócić |
  Nie ruszać: [fragment — funkcja]
  Interes strony i spójność: [oś w 3 zdaniach; przyznania; ujawnienia]
  Werdykt red teamu: PEER-OK / PEER-UWAGI / PEER-STOP

PRZECIWNIK PROCESOWY — profil: [organ, procedura]
  Rejestr atrybucji (PP-1): | zdanie | źródło | OCR/skan | ZGODNE / NADINTERPRETACJA / BRAK ŹRÓDŁA |
  Fakty i cytaty (PP-2): [rozbieżności ze źródłem]
  Wnioski przeciwnika (PP-3) i szkic odpowiedzi (PP-4)
  Czego nie odeprze (PP-5); odbiór autora (PP-6)
  Werdykt przeciwnika: PEER-OK / PEER-UWAGI / PEER-STOP

═══════════════════════════════════════════════════════════
WYNIK PEER REVIEW (najgorszy z trzech werdyktów):
  ✅ PEER-OK    — pismo gotowe bez zastrzeżeń
  ⚠️ PEER-UWAGI — pismo gotowe, uwagi do rozważenia przed złożeniem
  🔴 PEER-STOP  — pismo wymaga korekty przed złożeniem (wada KRYTYCZNA, zwrot
                  lub odrzucenie u sędziego, przyczyna przegranej oceniona NIE,
                  atrybucja BRAK ŹRÓDŁA u przeciwnika)
═══════════════════════════════════════════════════════════
```

---

## 5. Integracja z pipeline

```
W3.5 HYBRID-VALIDATION
  ↓
W3.6 Pismo finalne
  ↓
W3.7 MOD-PEER-REVIEW (gdy warunek aktywacji spełniony)
  view shared/MOD-PEER-REVIEW.md
  → Uruchom trzy role (§3.1, §3.2, §3.3) z wejściem z §1
  → Wyświetl RAPORT MOD-PEER-REVIEW
  → Wynik PEER-OK lub PEER-UWAGI → generuj .docx
  → Wynik PEER-STOP → powróć do W2 z listą korekt
  → Po każdej korekcie materialnej (fakt, kwota, data, żądanie, podstawa prawna):
    kontrola regresji (nowy fakt? inny ciężar dowodu? sprzeczność z wcześniejszym pismem? termin?),
    ponowne W3.5 HYBRID-VALIDATION i nowa runda W3.7 w nowym kontekście.
    Korekta czysto redakcyjna (literówka) — bez nowej rundy.
  → Każda wersja oddawana po wersji zrecenzowanej (także poprawka na prośbę użytkownika,
    skrót, przywrócenie treści): recenzja ZMIAN (F-243, MOD-REJESTR-TWIERDZEN RT-7).
    Role dostają: nową wersję, ostatnią oddaną wersję, wynik `rejestr_twierdzen.py regresja`
    i listę swoich wcześniejszych zarzutów; oceniają zmienione fragmenty i każdy wcześniejszy zarzut
    (usunięty / pozostał / nowy). Werdykt wpisz do ST-FINAL z numerem wersji.
  ↓
W3.7a PEER-APPLY (F-240, F-245) — przed wprowadzeniem uwag
  ↓
W3.8 (po PEER-OK / PEER-UWAGI) → .docx → present_files
```

## 6. PEER-APPLY — wprowadzanie uwag (F-240, F-245)

```
Uwaga sędziego lub red teamu to hipoteza, nie polecenie. Przed usunięciem lub osłabieniem twierdzenia:
PA-1 Przeczytaj źródło twierdzenia w CAŁOŚCI we WSZYSTKICH protokołach / dokumentach
     (recenzent mógł widzieć tylko cytowany fragment). Kotwica w innym protokole
     (SW-P6) = uwaga odrzucona albo twierdzenie przeformułowane, nie usunięte.
PA-2 Kierunek twierdzenia sprawdź wobec DOSŁOWNEJ tezy dowodowej / żądania, nie wobec
     parafrazy recenzenta.
PA-3 Twierdzenie, które użytkownik wskazał lub o które prosił, oraz wypowiedź KORZ z SW-INW:
     usunięcie tylko po pytaniu użytkownika.
PA-4 Raport dla użytkownika: tabela | uwaga | decyzja (WPROWADZONA / ODRZUCONA / ZMIENIONA) |
     co usunięto z pisma | powód. Ciche usunięcie treści = błąd.
PA-5 Po zmianach: SW-INW z --pismo ponownie (MOD-ATAK-NA-SWIADKA FAZA 1A).
PA-6 Uwaga, której treść jest już we wcześniejszym piśmie strony (R-1/R-2) = ODRZUCONA
     albo zastąpiona odesłaniem do tamtego pisma — nie powtarzaj argumentu.
PA-7 Skrót (także na prośbę o mniejszą liczbę stron): przed usunięciem cytatu przeciwnika lub
     zdania z cytatem sprawdź jego funkcję (R-5). Cytat dowodowy zostaje; skracaj opisy, powtórzenia
     i odesłania. Każdy usunięty cytat wymień użytkownikowi z nazwy przed oddaniem wersji.
Luka źródłowa F-240: uwaga „sprzeczność słaba” przyjęta bez odczytu drugiego protokołu.
Luka źródłowa F-245: skrót do limitu stron usunął kluczowy cytat przeciwnika z zestawienia
podwójnej miary; użytkownik musiał to wychwycić sam.
```
