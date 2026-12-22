# MOD-KONTROLA-MERYTORYCZNA — kontrola argumentacji gotowego projektu pisma

> Wersja: 1.1.0 (2026-12-22, F-250: KM-9 kontrola poprawki, kontrola ślepoty w KM-8) | Typ: moduł jakości | shared/
> Wywoływany z: pisma-procesowe-v3 W2.5 (po W2.4, przed W3 i MOD-PEER-REVIEW) oraz MOD-PEER-REVIEW PA-8; wynik KM = wejście red teamu.
> Wyzwalacz: każde pismo z wnioskami procesowymi albo odpowiedź na pismo przeciwnika.

⛔ MOD-AUDYT-AKT sprawdza, czy fakty z akt są w piśmie. Ten moduł sprawdza, czy argumentacja jest kompletna i nie szkodzi stronie. Recenzenci oceniają to, co napisano; KM szuka tego, czego nie napisano.

Pomiar F-250 (v50, wzorzec 8 przeoczeń zamrożony przed testem): red team strony 1/8, ten moduł w wersji bez przykładów 7/8.

Luka źródłowa F-250: po trzech rundach recenzji (sędzia, red team, przeciwnik) prawnik znalazł w gotowym piśmie: wniosek ewentualny niewykonalny w warunku, w którym miał działać; dwie podstawy nieważności postanowień umowy, na które powołał się przeciwnik; twierdzenie bez wniosku dowodowego; obronę przed zarzutem tajemnicy bez wariantu „nawet gdyby”; zdanie wspierające narrację przeciwnika; usterki formy. Żadna z ról nie miała tych testów w zadaniach.

## KM-1 Instrumenty przeciwnika — test ważności i zakresu

Lista: każda umowa, postanowienie, kara, zrzeczenie, oświadczenie, wezwanie albo przepis, na którym przeciwnik opiera swoje zachowanie lub obronę.

| instrument (cytat, karta) | jak go użył przeciwnik | ważność | zakres podmiotowy | zakres czasowy | zgodność użycia z treścią | wniosek do pisma |
|---|---|---|---|---|---|---|

Ważność: przepisy bezwzględnie obowiązujące właściwe dla relacji stron (praca: art. 18, 84, 114–122 k.p.; konsument: art. 385¹ k.c.; inne — wg DR-xx), art. 58 § 1–3, 473 § 2, 483 § 1 (świadczenie niepieniężne), 484 § 2 k.c., wymogi formy. Zakres podmiotowy: kogo instrument wiąże i chroni. Zakres czasowy: przeszłe/przyszłe roszczenia, okres stosunku (w trakcie/po ustaniu). Każda podstawa ze świeżym odczytem (HARD GATE); orzeczenie tylko z pełnego tekstu.
⛔ Instrument, na którym przeciwnik oparł sporne działanie, bez wiersza KM-1 = luka KRYTYCZNA.
⛔ Test kontrargumentu: dla każdej podstawy nieważności wskaż najmocniejszą odpowiedź przeciwnika (wyjątek, ugoda z art. 917 k.c., orzecznictwo przeciwne) i zawęź tezę do zakresu, którego ta odpowiedź nie obala. Nieważność „w całości” bez tego testu = NADINTERPRETACJA. (Test F-250: dwa niezależne przebiegi oparły nieważność zrzeczenia na zbyt szerokiej podstawie; SN dopuszcza zrzeczenie się roszczeń niepewnych w ugodzie, nieważność pewna tylko co do wynagrodzenia, art. 84 k.p.)

## KM-2 Symulacja wniosków

Dla każdego wniosku (główny, ewentualny, dowodowy, formalny): `warunek, w którym działa → stan procesowy w tym warunku → czy sąd może go wtedy rozpoznać`.
Przykład luki: wniosek ewentualny „na wypadek braku zarządzenia” zawarty w piśmie, które bez zarządzenia podlega zwrotowi — w warunku działania wniosek nie istnieje. Zamiast tego: żądanie pouczenia i zgłoszenie na rozprawie.

## KM-3 Pokrycie twierdzeń dowodami

Każde twierdzenie faktyczne sporne albo nowe → `karta akt | wniosek dowodowy w tym piśmie (nr) | wniosek z wcześniejszego pisma (pismo, pkt) | BRAK DOWODU`. Fakt z zeznań w innej sprawie wymaga wniosku o dokument (protokół) albo odesłania do wcześniejszego wniosku z rozszerzeniem tezy.

## KM-4 Autoszkoda

Każde zdanie o własnym zachowaniu strony (skargi, zawiadomienia, wiadomości, żądania, warunki) porównaj z tezami przeciwnika (AA-3, AA-4). Zdanie, które dostarcza faktu narracji przeciwnika i nie jest potrzebne do żądania ani obrony → USUŃ albo przeformułuj. „Dla pełności” bez funkcji procesowej = podejrzane.

## KM-5 Obrona przed zarzutem procesowym — trzy poziomy

Każdy zarzut przeciwnika (tajemnica, spóźnienie, niedopuszczalność dowodu, brak legitymacji):
1. zakres przepisu — czy obejmuje tę tezę;
2. skutek nawet przy przyjęciu zarzutu — najłagodniejsza konsekwencja (np. odmowa odpowiedzi na pytanie, a nie pominięcie dowodu);
3. dowód zastępczy — kto inny może zeznać o tym samym (np. strona przesłuchana w trybie art. 299 k.p.c.).

## KM-7 Ofensywa — błędy i słabości przeciwnika

Inwentarz z pism przeciwnika, jego załączników i jego świadków (nie z pisma strony):

| kategoria | szukaj |
|---|---|
| sprzeczności | pismo vs pismo tego samego pełnomocnika; współuczestnik vs współuczestnik; pismo vs dokument, który sam złożył; pismo vs zeznanie jego świadka |
| przyznania | fakty korzystne dla strony, ograniczenia celu dowodu („nie na treść, lecz na ilość”) |
| błędy prawne | przepis niepasujący do sytuacji, orzeczenie z innego reżimu lub sprzed zmiany prawa, błędne oznaczenie organu, pominięta nieprawomocność |
| chochoły i przekręcenia | stanowisko strony opisane fałszywie; dokument strony użyty w innym kontekście (AA-3) |
| ciężar dowodu | twierdzenia pozytywne przeciwnika bez wniosku dowodowego albo z dowodem, któremu sam się sprzeciwia |
| formalne | daty pisma vs wydruku i stempla, terminy, pełnomocnictwa, adresy i domeny ujawniające powiązania |

Każda pozycja: `błąd (cytat, karta) | wykorzystany w piśmie? (miejsce) | jeśli nie: korzyść | obosieczność | koszt stron | UŻYJ / ROZWAŻ / NIE UŻYWAJ`.
⛔ Obosieczność przed zaleceniem: czy wykorzystanie otwiera temat, w którym przeciwnik ma lepsze dowody (np. dokument z treścią niekorzystną dla strony, zeznanie z niekorzystnymi zdaniami). Tak → ROZWAŻ z opisem ryzyka albo NIE UŻYWAJ. Błędy redakcyjne bez wpływu na rozstrzygnięcie → NIE UŻYWAJ (ton).
⛔ Każda nowa pozycja do pisma przechodzi test skutku (KM-8) przed wprowadzeniem.

## KM-8 Test skutku zmian (przed wprowadzeniem)

Zmiany z KM-1…KM-7 nie trafiają do pisma bez porównania. Wersja obecna (X) i kandydacka (Y, wszystkie zmiany) idą do ról MOD-PEER-REVIEW w losowej kolejności, bez informacji, która jest nowsza. Każda rola ocenia obie (merytorycznie / warsztat / zgodność / wiarygodność, łatwość obalenia) i każdą różnicę osobno: POMAGA / OBOJĘTNA / SZKODZI. Zmiana wchodzi, gdy żadna rola nie ocenia jej jako SZKODZI z uzasadnieniem z akt; zmiana sporna → decyzja użytkownika z argumentami obu stron. Limit stron sprawdzany na Y. Przed wysłaniem do ról: `python3 shared/tools/kontrola_poprawki.py slepota X.docx Y.docx` – różna data pisma albo metadane zdradzają kolejność; exit 1 → wyrównaj (data w treści, `docProps/*`) i powtórz.

## KM-9 Kontrola poprawki (przed pokazaniem użytkownikowi)

Dotyczy każdej proponowanej zmiany brzmienia – z KM-1…KM-8, od recenzenta albo własnej – zanim trafi do użytkownika lub do pisma.

```
python3 shared/tools/kontrola_poprawki.py poprawka pismo.docx --kotwica "…" --nowy "…" [--tryb wstaw] --wczesniej pismo_poprzednie.txt
```

1. Czytaj pełny akapit kotwicy z sąsiadami z wyjścia narzędzia, nigdy wycinek diffu ani streszczenie.
2. BŁĄD `POWTÓRZENIE-LOKALNE` (przepis, orzeczenie lub cytat już w akapicie/sąsiedzie) → usuń powtórzony element; `W-PIŚMIE`/`WCZEŚNIEJSZE-PISMO` → odesłanie, chyba że inna funkcja.
3. BŁĄD `PODMIOTY` → poprawka obejmuje stronę spoza zdania kotwicy i akapitów powiązanych albo pisze „pozwani” bez numerów; zawęź do podmiotów z źródłem.
4. Recenzent dał wersję minimalną → zacznij od niej; szerszą tylko z uzasadnieniem i ponownym KM-9.

Testy: `tools/test_kontrola_poprawki.py` (powtórzenie lokalne, pełny cytat, podmioty, „pozwani” bez numerów, ślepota).

Zmierzone (F-250, sprawa pracy): dwie poprawki pokazane użytkownikowi bez KM-9 – powtórzenie art. 190a i zapowiedzi „kroków prawnych” w tym samym akapicie oraz „pozwani 3 i 4” wbrew „winie pozwanych 1 i 3” w akapicie powiązanym – narzędzie wykrywa obie; cztery zmiany przyjęte w ślepym teście K8 przechodzą (0 BŁĘDÓW).

## KM-6 Forma

`python3 shared/tools/lint_pisma.py pismo.docx` — nawiasy w cytatach, ręczna numeracja, podwójna interpunkcja, brak spacji, łączniki, cudzysłowy. Exit 1 → popraw przed W3. Testy: `tools/test_lint_pisma.py`.

## Wyjście

Blok `KONTROLA-MERYTORYCZNA`: KM-1…KM-5 i KM-7 jako tabele + wynik KM-6; potem KM-9 dla każdej poprawki i KM-8. Każda luka: miejsce w piśmie, proponowane brzmienie (≤3 zdania), źródło. Luki KRYTYCZNE wprowadź przed W3; pozostałe — decyzja użytkownika. Limit stron: najpierw cięcia (REM-GATE), nie pomijanie luk.

## Self-check

- [ ] KM-1 ma wiersz dla każdego instrumentu przeciwnika, z ważnością, zakresem podmiotowym i czasowym oraz testem kontrargumentu
- [ ] KM-2 obejmuje każdy wniosek z petitum, także ewentualne
- [ ] KM-3: zero twierdzeń spornych bez dowodu albo jawne BRAK DOWODU
- [ ] KM-4 przejrzał wszystkie zdania o zachowaniu strony
- [ ] KM-5 ma trzy poziomy przy każdym zarzucie przeciwnika
- [ ] KM-6: lint PASS
- [ ] KM-7: inwentarz błędów przeciwnika z oceną obosieczności przy każdym zaleceniu
- [ ] KM-8: zmiany wprowadzone dopiero po teście skutku; `slepota` PASS przed testem
- [ ] KM-9: każda poprawka pokazana użytkownikowi przeszła `kontrola_poprawki.py poprawka` (0 BŁĘDÓW)
