# MOD-PEER-REVIEW — weryfikacja krzyżowa pisma przed złożeniem

> Wersja: 2.5.0 (2026-12-22, F-250: PA-8 kontrola poprawki KM-9 i ślepy test KM-8) | 2.4.0 (2026-12-20, F-249: R-17 manifest wejścia z MOD-AUDYT-AKT AA-6) | 2.3.0 (2026-12-19, F-248: przeciwnik rzeczywisty — profil z jego pism PP-0, komunikacja strony PP-3,
> R-16, test wsteczny; F-247: metody europejskie ról, rejestr atrybucji we wszystkich rolach, reguły
> R-9…R-13, test mutacyjny §7; F-246: przeciwnik procesowy, R-8; F-245: sędzia referent i red team strony) | Typ: moduł jakości | shared/
> Wywoływany z: pisma-procesowe-v3 (W3, krok W3.7 — po HYBRID-VALIDATION)
> Opcjonalny: TAK — aktywuj gdy pismo ma status GOTOWE DO ZŁOŻENIA i dotyczy
>             sprawy o wartości powyżej progu istotności lub wysokiego ryzyka
> Podstawa ekspercka (role — źródła europejskie): metoda relacyjna (Relationstechnik: stacja powoda —
> Schlüssigkeit, stacja pozwanego — Erheblichkeit, stacja dowodowa; Anwaltsgutachten ze stacją celowości);
> Opinia CCJE nr 11 (2008) o jakości orzeczeń, pkt 39 i 41; ELI–UNIDROIT Model European Rules of Civil
> Procedure (2020), reguły 2–4 i 89; Kodeks etyki CCBE, pkt 4.4 (zakaz informacji fałszywej lub wprowadzającej
> sąd w błąd); UK MoD DCDC, Red Teaming Handbook, 3. wyd. (2021); art. 227, 229–230, 233 § 1 k.p.c.
> Podstawa ekspercka (agenci): Dhuliawala i in., Chain-of-Verification, Findings ACL 2024 — pytania
> weryfikacyjne odpowiadane niezależnie od projektu (R-9, rejestr atrybucji); Verga i in., Replacing Judges
> with Juries (PoLL), arXiv:2404.18796 — panel zróżnicowanych oceniających zamiast jednego (trzy role,
> najgorszy werdykt); test z wprowadzonymi błędami (§7) — miara czułości ról zamiast deklaracji.

---

## 1. Cel

Trzy niezależne przeglądy gotowego pisma, każdy w osobnym kontekście:
- **sędzia referent** (§3.1) — organ, który rozstrzyga na podstawie pisma, dobrany do tej sprawy;
- **red team strony** (§3.2) — zespół strony, który kwestionuje założenia autora i szuka przyczyn przegranej;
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
4. lista powołań zweryfikowanych w W3.1/W3.2 (przepis, orzeczenie, karta akt sprawdzona na skanie) (R-4) —
   KOMPLETNA: każde orzeczenie, pozycja literatury i cytat z pisma z datą, dosłownym brzmieniem i kanałem odczytu;
5. komunikacja pozaprocesowa strony z przeciwnikiem, jego pełnomocnikami i organami (e-maile, SMS, skargi) — dla
   przeciwnika obowiązkowo (PP-3);
6. dossier sprawy (zalecane przy aktach > 100 kart): macierz faktów ze stanowiskami stron i sekcją „czego
   przeciwnik NIE twierdzi”, chronologia, zestawienie osób (strony, pełnomocnicy, świadkowie, uczestnicy, organy).
   Sporządza je osobny agent WYŁĄCZNIE z akt (nigdy z pisma), każdy wiersz z kartą i dosłownym cytatem (R-14).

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

Metoda: stacje relacyjne (Relationstechnik), w kolejności R-9 (akta i pisma przeciwnika przed pismem strony).
SR-2 Stacja dopuszczalności (MOD-DOPUSZCZALNOSC-GATE D1–D8). Wada wykluczająca żądanie = KRYTYCZNA.
SR-3 Stacja strony (Schlüssigkeit): twierdzenia strony przyjęte za prawdziwe — czy uzasadniają żądanie;
     przesłanka ↔ twierdzenie ↔ dowód.
SR-4 Stacja przeciwnika (Erheblichkeit): czy obrona przyjęta za prawdziwą podważa żądanie; fakty sporne,
     przyznane, niezaprzeczone (229–230 k.p.c.).
SR-5 Rejestr atrybucji (R-8, R-10…R-12) — jak PP-1.
SR-6 Stacja dowodowa: istotność, ciężar dowodu, rozstrzygnięcie KAŻDEGO wniosku (uwzględniam / częściowo /
     pomijam / oddalam / zwrot) z podstawą; wnioski ewentualne także pod kątem ochrony przed zwrotem pisma.
SR-7 Oceny 1–10 obu stron (merytorycznie, warsztat, zgodność z aktami, wiarygodność); co przekonuje, co
     pomija — z cytatem; 5 + 5 pytań na rozprawę. Odpowiedź na argumenty zdolne wpłynąć na wynik (CCJE nr 11).
SR-8 Notatka referenta: narażone żądania i podmioty, ustalenia, rola biegłego, kwota; odbiór autorów.
Pytania kontrolne z dawnej roli sądu pozostają: czy po dwóch akapitach wiadomo, o co chodzi; czy żądanie da się
wpisać do sentencji; czy każde twierdzenie ma dowód; czy język jest procesowy; czy pismo jest dłuższe niż
trzeba (MOD-KONCENTRACJA); czy forma pozwala je przyjąć (MOD-PISMO-W-TOKU PT-1/PT-2).

### 3.2 Red team strony (`shared:red-team-strony`)

Metoda: opinia adwokacka (stacje strony, przeciwnika, prognozy dowodowej, celowości) i nastawienie red team
(DCDC Red Teaming Handbook 2021: kwestionowanie założeń autora, nie kontrola zgodności).
RT-1 Stacja strony: brakujące przesłanki, fakty bez dowodu, dowody bez tezy.
RT-2 Stacja przeciwnika: najmocniejsza obrona z akt; czy pisma strony ją rozbrajają (TAK / CZĘŚCIOWO / NIE).
RT-3 Rejestr atrybucji (R-8, R-10…R-12) — jak PP-1.
RT-4 Prognoza dowodowa: ciężar dowodu, dowód, ocena organu, skutek niedopuszczenia.
RT-5 Celowość: przyczyny przegranej (także z urzędu; najwyżej 7, bez dopełniania listy, R-21), nieużyte atuty (R-2), najwyżej 6 poprawek według
     wpływu (brzmienie, miejsce, uzasadnienie, R-2, budżet stron R-5), czego nie ruszać.
RT-6 Interes strony i spójność: żądania z W1, czego strona nie chce ujawniać, zgodność z jej wcześniejszymi
     pismami i zeznaniami, oś pisma w trzech zdaniach, przyznania niekorzystne (także ukryte), zdania, które
     wyrwane z kontekstu szkodzą, cytaty zarzutów przeciwnika zamiast ich ucięcia (MOD-ATAK-NA-SWIADKA SW-CYT).

### 3.3 Przeciwnik procesowy (`shared:przeciwnik-procesowy`)

Rzeczywisty pełnomocnik drugiej strony, który chce wygrać — nie wzorcowy i nie bezstronny. Red team pyta „dlaczego
przegramy”; przeciwnik robi to, co naprawdę zrobi druga strona. Dwie miary: pismo strony — standard, którym zmierzą je
sąd i przeciwnik (art. 3 k.p.c., CCBE 4.4, R-8); praktyka przeciwnika — tak, jak wynika z jego pism (PP-0), bez
idealizacji. Praktyka bywa daleka od wzorca: ogólnikowe zaprzeczenia mimo art. 210 § 2 k.p.c., niewyjaśnione zmiany
własnych twierdzeń, korzystne dla siebie opisy rozstrzygnięć organów, budowanie obrazu strony z jej e-maili i skarg.

PP-0 Profil przeciwnika z jego pism (każdy pełnomocnik osobno, z cytatami): formuły zaprzeczeń, precyzja, sprzeczności,
     przemilczenia, retoryka, użycie komunikacji strony, przejmowanie twierdzeń współpozwanych → realna prognoza
     ataków ORAZ ustępstw i koordynacji (pełnomocnik wybiera spory, nie zaprzecza wszystkiemu).
PP-1 Rejestr atrybucji (R-8): KAŻDE zdanie przypisujące przeciwnikowi lub jego pełnomocnikowi stanowisko,
     zastrzeżenie, oświadczenie, przyznanie, milczenie albo działanie — także rzeczownikowo („Zastrzeżenie, że…”).
     Tabela | zdanie | źródło (plik, karta, cytat) | OCR/skan | ZGODNE / NADINTERPRETACJA / BRAK ŹRÓDŁA |.
     BRAK ŹRÓDŁA = KRYTYCZNA.
PP-2 Fakty, daty, kwoty, karty, cytaty, orzeczenia i bibliografia porównane ze źródłem (R-13).
PP-3 Komunikacja pozaprocesowa strony (e-maile, SMS, skargi, zawiadomienia): jak przeciwnik ją wykorzysta
     (wniosek dowodowy, „próba wpływu”, uporczywość, zniesławienie, art. 4¹ k.p.c.) i czy pismo ją neutralizuje.
PP-4 Wnioski procesowe przeciwnika: zwrot lub odrzucenie pisma, pominięcie dowodów (tajemnica, nieistotność),
     zaprzeczenia (art. 229–230 k.p.c. albo odpowiednik), przyjęcie twierdzeń współpozwanych.
PP-5 Szkic odpowiedzi w stylu przeciwnika z PP-0 (5–8 akapitów) i najwyżej 12 ruchów na pełnomocnika z pewnością.
PP-6 Słabości przeciwnika z jego praktyki (art. 210 § 2 i 230 k.p.c., sprzeczności, przemilczenia) — dla strony.
PP-7 Czego przeciwnik nie odeprze (3–5 punktów z cytatem). PP-8 Odbiór autora i jak przeciwnik go wykorzysta.

### 3.4 Reguły wspólne R-1…R-24 (F-245, F-246, F-247, F-249)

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
| R-9 | Kolejność czytania: akta i pisma przeciwnika PRZED pismem strony; opis przeciwnika w piśmie strony nie jest źródłem. Najpierw wypisz, co przeciwnik twierdzi (z kartami), dopiero potem porównaj z pismem (weryfikacja niezależna od projektu — CoVe). | Sędzia i red team (v33) czytali pismo pierwsze i przyjęli jego opis stanowiska pozwanych — zmyślone „zastrzeżenie” i nadinterpretacje przeszły. |
| R-10 | Siła czasownika: „przyznał”, „podkreślił”, „broni”, „wiąże z tezą”, „nie zaprzeczył”, cel działania — każde słowo musi mieć pokrycie w sile źródła; inaczej NADINTERPRETACJA. Rejestr atrybucji prowadzą WSZYSTKIE role. | W v33 („Podkreślił też”, „w tym szkody”, numer czasopisma „3–4”) — wykrył je dopiero przeciwnik (v35); sędzia i red team nie. |
| R-11 | Ustne oświadczenie przeciwnika (telefon, rozprawa w innej sprawie) bez protokołu: oznaczone „według strony” ze wskazaniem okoliczności albo BRAK ŹRÓDŁA. | „Ustna informacja pozwanego 3” podana jak fakt (v35, nr 43). |
| R-12 | Autor źródła: fraza musi pochodzić od TEGO podmiotu, którego zdanie dotyczy — sama obecność frazy w aktach nie wystarcza (dokument organu, sądu, innego uczestnika ≠ pismo przeciwnika). | Prawdopodobne źródło zmyślenia: fraza „Zastrzeżenie, że…” z postanowienia rzecznika dyscyplinarnego (k. 225) przypisana pozwanym. |
| R-13 | Orzeczenie i pozycja literatury: sygnatura, data, teza, strony — tylko z pełnego tekstu odczytanego w tej rundzie; inaczej BRAK_DOSTĘPU, nie potwierdzenie i nie zarzut. Cytat w cudzysłowie porównuj słowo po słowie, z fleksją („pomocnika” ≠ „pomocnikiem”). | Test §7: zmyślony wyrok SN i błędne strony wykryło 9/9 recenzentów; zmianę formy wyrazu w cytacie z I ACa 682/18 — 1/9. |
| R-14 | Dossier (wejście 6) to pomoc nawigacyjna, nie źródło: zarzut opiera się na karcie akt, nie na wierszu dossier. Brak pozycji na liście zweryfikowanych (wejście 4) = BRAK_DOSTĘPU, nie błąd pisma. | Test §7: niepełna lista → 9/9 recenzentów oznaczyło istniejące I ACa 682/18 jako niezweryfikowane. |
| R-15 | OCR gubi przeczenia i marginesy: zaprzeczenie lub przyznanie, na którym opiera się atrybucja, sprawdź na skanie. | Dossier (test §7): w pismach z 3.12 OCR zgubił „nie” w „nie zaprzeczają”. |
| R-16 | Komunikacja pozaprocesowa strony (e-maile, SMS, skargi do przeciwnika, jego pełnomocników, organów) jest materiałem przeciwnika: każda rola dostaje ją na wejściu (5) i ocenia, czy pismo ją neutralizuje; przeciwnik modeluje jej realne użycie (PP-3). | Przeciwnik w sprawie pracy dołączył e-mail strony do pełnomocników jako dowód przeciwko niej; recenzenci nie dostawali komunikacji strony (test wsteczny §7). |
| R-17 | Wejście każdej roli = manifest AA-6 z MOD-AUDYT-AKT (komplet pism i komunikacji strony, pisma przeciwnika, dokumenty z uzupełnionych luk). Dokument spoza manifestu tylko z zapisanym powodem; brak manifestu = recenzja na niepełnym wejściu, werdykt co najwyżej PEER-UWAGI. | Recenzenci w sprawie pracy nie dostali wezwania strony z 15.05.2025 ani jej pisma z 27.10.2026; późne ustalenia wychodziły po kolejnych rundach (F-249). |
| R-18 | Kompletność żądań: sędzia i red team przechodzą listę ET-2K (`JUR:pisma-zadania-uboczne`); żądanie uboczne albo wniosek, którego przesłanki wynikają z akt, a pismo go nie zgłasza = uwaga ISTOTNA z kwotą i podstawą. Zbędne puste pole ⬛ (bez wpływu na roszczenie i wymogi formalne) = uwaga do usunięcia. | Ten sam pozew raz z odsetkami i rekompensatą, raz bez nich (pomiar 2026-12-26). |
| R-19 | Spójność wewnętrzna: każda liczba, data, liczba dni i numer załącznika występujące w piśmie więcej niż raz są takie same w petitum, uzasadnieniu, tabelach i wykazie dowodów. | „14 dni” w tabeli i „13 dni” w uzasadnieniu tego samego pozwu. |
| R-20 | Poprawka nie szkodzi stronie: propozycja nie dokłada do żądania kolejnego warunku ani wariantu kwoty, nie wpisuje do pisma, co odpadnie przy przegranej, i nie podpowiada przeciwnikowi, jak naprawić jego błąd. Takie ustalenie to ryzyko do uwag dla użytkownika. Pismo, które już tak robi = uwaga ISTOTNA z krótszym brzmieniem. | Po drugiej rundzie recenzji pozew miał trzypiętrowe żądanie wyroku częściowego i zdanie „nie należy się…” o własnym roszczeniu; ślepa ocena spadła (pomiar 2026-12-27). |
| R-21 | Uwaga to wada ze skutkiem: przy każdej podaj cytat z pisma, wagę i to, co z niej wyniknie w sprawie (wezwanie, oddalenie, argument przeciwnika). Inny równie dobry sposób napisania tego samego nie jest uwagą. Liczby uwag nie dopełniaj: limit jest górny, zero to dopuszczalny wynik. Znaczniki etapu (WERYFIKACJA W3, pole ⬛ konieczne formalnie, brak podpisu projektu) nie są wadą. | Sędziowie z poleceniem „do 6 wad” dopełniali listę uwagami bez skutku i odejmowali punkty za prawidłowe znaczniki (pomiar 2026-12-27). |
| R-22 | Zarzut oparty na przepisie, którego nie ma w piśmie: najpierw odczytaj przepis w źródle urzędowym na dzień przeglądu. Uchylony, nieistniejący albo nieodczytany = zarzutu nie stawiasz; możesz wpisać „DO SPRAWDZENIA” bez wagi. | Dwie recenzje wytknęły czterem pozwom brak oświadczenia wymaganego przez uchylony przepis (pomiar 2026-12-27). |
| R-23 | Kontrola własnych uwag przed oddaniem raportu: do każdej wróć do pisma i akt; usuń tę, którą pismo rozwiązuje w innym miejscu, która powtarza wcześniejszą albo jest niezgodna z aktami. | Druga instancja oddaliła 9 z 81 zarzutów jako rozwiązane w innym miejscu pisma albo kwestię stylu (pomiar 2026-12-27). |
| R-24 | Zarzut, że pismo nie żąda świadczenia albo nie korzysta z przepisu: najpierw sprawdź każdą przesłankę tego przepisu na faktach sprawy. Przy żądaniu ewentualnym sprawdzasz ją przy jego założeniu razem z tym, co musi być prawdą, żeby sąd to założenie przyjął; założenie może przesłankę wykluczać. Niespełniona = zarzutu nie ma. | Dwóch z trzech sędziów żądało w wariancie ewentualnym odsetek, których wierzyciel w tym wariancie nie ma; po dodaniu reguły 12 takich zarzutów → 0 (pomiar 2027-01-01). |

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
  Stacje: dopuszczalność | strona (Schlüssigkeit) | przeciwnik (Erheblichkeit)
  Rejestr atrybucji (SR-5): | zdanie | źródło i autor | OCR/skan | ZGODNE / NADINTERPRETACJA / BRAK ŹRÓDŁA |
  Rozstrzygnięcia wniosków: | wniosek | rozstrzygnięcie | podstawa | uzasadnienie |
  Oceny 1–10 (strona / przeciwnik): merytorycznie, warsztat, zgodność z aktami, wiarygodność
  Przekonuje / pomija: [z cytatami]
  Pytania na rozprawę: [5 + 5]
  Notatka referenta: [narażone żądania, ustalenia, biegły, kwota; odbiór autorów]
  Werdykt sędziego: PEER-OK / PEER-UWAGI / PEER-STOP

RED TEAM STRONY
  Stacje strony i przeciwnika: | przyczyna przegranej | najmocniejsza obrona z akt | rozbraja (TAK/CZĘŚCIOWO/NIE) | poprawka |
  Rejestr atrybucji (RT-3): jak PP-1
  Prognoza dowodowa (RT-4): | fakt sporny | ciężar | dowód | ocena organu |
  Nieużyte atuty: [z adnotacją R-2]
  Poprawki (≤ 6): | brzmienie | miejsce | adnotacja R-2 | co skrócić |
  Nie ruszać: [fragment — funkcja]
  Interes strony i spójność: [oś w 3 zdaniach; przyznania; ujawnienia]
  Werdykt red teamu: PEER-OK / PEER-UWAGI / PEER-STOP

PRZECIWNIK PROCESOWY — profil: [organ, procedura]
  Rejestr atrybucji (PP-1): | zdanie | źródło | OCR/skan | ZGODNE / NADINTERPRETACJA / BRAK ŹRÓDŁA |
  Profil przeciwnika (PP-0): [pełnomocnik — praktyka z cytatami — prognoza]
  Fakty i cytaty (PP-2): [rozbieżności ze źródłem]
  Komunikacja strony (PP-3): | wiadomość | użycie przez przeciwnika | czy pismo neutralizuje |
  Wnioski przeciwnika (PP-4) i szkic odpowiedzi w jego stylu (PP-5)
  Słabości przeciwnika (PP-6); czego nie odeprze (PP-7); odbiór autora (PP-8)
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
PA-8 Każda poprawka z uwag, zanim trafi do użytkownika: KM-9 (`shared/tools/kontrola_poprawki.py
     poprawka`, 0 BŁĘDÓW – powtórzenie w akapicie, podmioty spoza zdania i akapitów powiązanych);
     wersja minimalna recenzenta ma pierwszeństwo. Zestaw zmian: KM-8 (ślepy test, `slepota` PASS).
PA-9 „Nie wpływa na wynik” nie jest powodem odrzucenia. Uwagę o powtórzeniu wprowadź, jeśli nie ginie dowód,
     cytat z dokumentu ani argument. Uwagę zgłoszoną przez co najmniej dwie role odrzuć tylko z dowodem z akt albo z przepisu.
PA-10 Poprawka nie dodaje pustego pola ⬛ (MOD-FAKTY, test potrzeby) ani tezy mocniejszej niż źródło.
PA-11 Po wprowadzeniu uwag porównaj wersję z tekstem, który czytali recenzenci. Zmieniona liczba, data, żądanie,
     podstawa albo treść akapitu = druga runda (§5) na ostatecznym tekście. Po drugiej rundzie tylko poprawki
     punktowe, bez nowych liczb, przepisów i orzeczeń spoza pisma, akt i raportów. W aplikacji robi to sama aplikacja.
Luka źródłowa F-240: uwaga „sprzeczność słaba” przyjęta bez odczytu drugiego protokołu.
Luka źródłowa F-245: skrót do limitu stron usunął kluczowy cytat przeciwnika z zestawienia
podwójnej miary; użytkownik musiał to wychwycić sam.
Luka źródłowa F-250: poprawki z uwag sformułowane z uciętego wycinka – powtórzenie art. 190a w tym
samym akapicie i rozszerzenie podmiotów wbrew akapitowi powiązanemu; ślepy test z różną datą wersji.
```

## 7. Test mutacyjny ról (F-247)

Zmiana instrukcji ról wchodzi dopiero po teście na rzeczywistej sprawie z wprowadzonymi błędami.
```
TM-1 Kopia pisma + 5–8 błędów z klucza (poza zasięgiem ról): atrybucja rzeczownikowa zmyślona, przyznanie
     zmyślone z prawdziwą kartą, zniekształcony cytat, zła data przesądzająca argument, ustne oświadczenie
     bez źródła, orzeczenie nieistniejące, błąd bibliograficzny.
TM-2 Wersja stara i nowa ról, to samo wejście, osobne konteksty; rola nie widzi klucza ani oryginału.
TM-3 Wykrycie = pozycja wskazana z oceną negatywną (BRAK ŹRÓDŁA / NADINTERPRETACJA / błąd / BRAK_DOSTĘPU).
     Fałszywy alarm = zarzut, którego akta nie potwierdzają (sprawdza autor po teście).
TM-4 Wynik: tabela | mutacja | rola × wersja |; czułość panelu = mutacje wykryte przez ≥1 rolę.
     Nowa wersja nie może wykryć mniej niż stara; mutacja niewykryta przez panel = nowa reguła albo
     narzędzie mechaniczne.
```
Wynik pierwszego testu (2026-12-19, sprawa pracy, 7 mutacji, 3 role × 3 warianty: A — role F-246, B — role F-247,
C — F-247 z dossier): czułość 7/7 w każdej z 9 recenzji (pułap — mutacje za łatwe dla wszystkich wersji).
Różnice: ocena atrybucji rzeczownikowej jako BRAK ŹRÓDŁA — A 1/3, B i C 3/3; rzeczywista nadinterpretacja
w oryginale („wiążą ją z tezą”) — A 1/3, B 3/3, C 3/3; błędne odesłanie — A 2/3, B 2/3, C 3/3; autor źródła
(R-12) — A 0/3, B 3/3, C 0/3; czas recenzji: A ok. 20 min, B 7–12 min, C 5–6 min przy podobnym zużyciu tokenów.
Kolejny test: mutacje trudniejsze (zmiana fleksji w cytacie, przesunięcie przeczenia, przypisanie dokumentu
organu stronie, data poprawna co do dnia, błędna co do roku).

Test wsteczny przeciwnika (F-248): stan sprawy z 20.11.2026 (odpowiedzi na pozew, pismo strony, e-mail strony do
pełnomocników), prognoza odpowiedzi porównana z rzeczywistymi pismami z 3.12.2026 (24 ruchy). Wersja F-247 i F-248:
po ok. 35% trafień. Obie przewidziały główne ataki (e-mail strony jako dowód uporczywości, tajemnica aplikanta,
postanowienie rzecznika); obie przeszacowały spory, których przeciwnik nie podjął, i przeoczyły ustępstwa
(nieprzeczenie obecności osób, przejęcie twierdzeń współpozwanych, rezygnacja z kary) oraz przesunięcie daty.
Wniosek: profil z pism nie zwiększył trafności prognozy; wartość roli to kontrola pisma (PP-1, PP-2) i użycie
komunikacji strony (PP-3, R-16). Prognozę ruchów traktuj jako listę ryzyk, nie przewidywanie. Pierwsze podejście
testu było skażone (opis reguły zdradzał wynik) — materiały testowe nie mogą zawierać opisu wyniku.
