# mod-ustawa-badania-kliniczne

**Akt:** UBK (ustawa z 9.03.2023 o badaniach klinicznych produktów leczniczych stosowanych u ludzi) — t.j. Dz.U. 2026 poz. 2.
**Akt UE:** rozporządzenie (UE) nr 536/2014 w sprawie badań klinicznych produktów leczniczych stosowanych u ludzi (CELEX 32014R0536) — stosowane wprost; zmiana: rozporządzenie (UE) 2026/2648, art. 183 (zob. sekcja 12).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-25, z rozporządzeniem 536/2014 w wersji skonsolidowanej z 5.12.2022 (EUR-Lex).
**Stan prawny na dzień:** 2026-12-25 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

---

## 1. Zakres i rozgraniczenie

| Sprawa | Moduł |
|---|---|
| badanie kliniczne produktu leczniczego u ludzi: pozwolenie, ocena etyczna, zgoda, szkoda uczestnika, inspekcja, kary | ten moduł |
| badanie kliniczne wyrobu medycznego | `mod-wyroby-medyczne.md` (rozp. 2017/745) |
| eksperyment medyczny niebędący badaniem klinicznym produktu | `mod-ustawa-zawod-lekarza.md` |
| dopuszczenie leku do obrotu, reklama, obrót | `mod-PrFarm-prawo-farmaceutyczne.md`, `mod-PrFarm-szczegolowy.md` |
| leki sieroce | `mod-rzadkie-choroby-genetyczne-plan-leki-sieroce.md` |
| zdarzenie medyczne w szpitalu poza badaniem (Fundusz Kompensacyjny Zdarzeń Medycznych) | `mod-ustawa-prawa-pacjenta-framework.md` |

⚠️ Dwa różne fundusze przy Rzeczniku Praw Pacjenta: Fundusz Kompensacyjny **Badań Klinicznych** (UBK art. 41–57) i Fundusz Kompensacyjny
**Zdarzeń Medycznych** (ustawa o prawach pacjenta). Inny wniosek, inne przesłanki i kwoty.

Spis treści UBK (status pokrycia: 🟢 opisane niżej, 🟡 wskazane, ⚪ poza zakresem):

| Rozdział / artykuły | Treść | Status |
|---|---|---|
| art. 1–8 | zakres, zakazy, badanie niekomercyjne, ograniczenia RODO | 🟢 |
| art. 9–14 | postępowanie przed Prezesem Urzędu | 🟢 |
| art. 15–20 | Naczelna Komisja Bioetyczna i lista komisji | 🟢 |
| art. 21–35 | ocena etyczna i terminy | 🟢 |
| art. 36–38 | sponsor, badacz | 🟢 |
| art. 39–40 | odpowiedzialność cywilna i OC | 🟢 |
| art. 41–57 | Fundusz i świadczenie kompensacyjne | 🟢 |
| art. 58 | opłaty | 🟢 |
| art. 59–60 | finansowanie świadczeń, zawiadomienia NFZ | 🟢 |
| art. 61–76 | inspekcja | 🟡 |
| art. 77–79 | przepisy karne | 🟢 |
| art. 80–88 | zmiany w innych ustawach | ⚪ |
| art. 89–93 | przejściowe | 🟢 |

## 2. Zasady absolutne

1. Pozwolenie wydaje się według rozporządzenia 536/2014; ustawa uzupełnia je w sprawach krajowych. Sprawdzaj oba akty.
2. ⛔ Nie przenoś terminów z dawnego Prawa farmaceutycznego (rozdział 2a) ani z dyrektywy 2001/20/WE.
3. ⛔ Zakaz udziału (UBK art. 4): żołnierz w czynnej służbie i inna osoba w zależności hierarchicznej ograniczającej swobodę zgody, osoba pozbawiona wolności
   albo poddana detencji. Naruszenie jest przestępstwem (art. 77 pkt 3).
4. Zgodę można wycofać w każdej chwili, bez szkody i bez uzasadnienia (rozp. art. 28 ust. 3).
5. Świadczenie kompensacyjne z Funduszu nie wymaga winy, ale wyłącza je naturalny przebieg choroby (UBK art. 44 ust. 3).
6. Kwoty opłat i świadczeń z ustawy podlegają waloryzacji — aktualną kwotę sprawdź na stronie Rzecznika Praw Pacjenta przed wniesieniem wniosku.

## 3. Akty i organy

| Organ / podmiot | Rola | Podstawa |
|---|---|---|
| Prezes Urzędu Rejestracji Produktów Leczniczych, Wyrobów Medycznych i Produktów Biobójczych | pozwolenia, zmiany, cofnięcie, zawieszenie, inspekcja | UBK art. 9 ust. 2–3, art. 61 |
| Naczelna Komisja Bioetyczna przy Agencji Badań Medycznych | ocena etyczna albo wyznaczenie komisji z listy | art. 15–16, 18, 21 |
| Rzecznik Praw Pacjenta | dysponent Funduszu, decyzja o świadczeniu | art. 41 ust. 2, art. 52 |
| Komisja Odwoławcza do spraw Świadczeń z Funduszu | odwołanie od decyzji Rzecznika | art. 54 |

Akty wykonawcze: 2023/2343 (ustalanie wysokości świadczenia), 2023/2097 (Zespół do spraw Świadczeń), 2023/2276 (Komisja Odwoławcza),
2023/1702 — t.j. Dz.U. 2025 poz. 416 (regulamin Naczelnej Komisji Bioetycznej; zm. 2026/1559 od 2026-12-11), 2023/1484 (oświadczenie o braku konfliktu interesów).

## 4. Intake

```
□ Rola klienta: uczestnik / bliski zmarłego / sponsor / badacz / ośrodek / komisja bioetyczna
□ Numer badania UE, protokół i jego wersja, faza, komercyjne czy niekomercyjne
□ Data rozpoczęcia badania i data zdarzenia (Fundusz: tylko badania rozpoczęte po wejściu ustawy w życie, art. 89 ust. 2)
□ Data dowiedzenia się o uszkodzeniu ciała, rozstroju zdrowia albo śmierci — biegnie roczny termin (art. 46 ust. 3)
□ Czy toczy się albo prawomocnie zakończył się proces o odszkodowanie lub zadośćuczynienie (art. 48 ust. 1)
□ Czy wypłacono coś z OC lub od sponsora i ile (art. 52 ust. 2, art. 56 ust. 3)
□ Dokument świadomej zgody z datą, informacja dla uczestnika, polisa OC, dokumentacja medyczna
□ Decyzja Prezesa Urzędu: data doręczenia i pouczenie
```

## 5. Postępowanie w sprawie pozwolenia

### 5.1 Rozporządzenie 536/2014 — terminy podstawowe

| Czynność | Termin | Przepis |
|---|---|---|
| walidacja wniosku złożonego przez portal UE | 10 dni; uzupełnienie do 10 dni; brak zawiadomienia w terminie = wniosek kompletny | art. 5 |
| część I sprawozdania z oceny | 45 dni od walidacji; do +31 dni na dodatkowe informacje; do +50 dni przy m.in. terapii zaawansowanej | art. 6 |
| część II (zgoda, wynagrodzenia, nabór, dane, kwalifikacje, odszkodowanie) | 45 dni od walidacji; do +31 dni | art. 7 |
| odpowiedź sponsora na żądanie informacji | do 12 dni; brak odpowiedzi = wniosek traci ważność (część I: we wszystkich państwach; część II: w danym państwie) | art. 6 ust. 8, art. 7 ust. 3 |
| decyzja państwa | 5 dni od sprawozdania albo od ostatniego dnia oceny | art. 8 ust. 1 |
| brak decyzji w terminie | konkluzja części I jest decyzją | art. 8 ust. 6 |
| wygaśnięcie pozwolenia | brak uczestnika w państwie przez 2 lata od zawiadomienia o pozwoleniu, chyba że przedłużono | art. 8 ust. 9 |
| dołączenie kolejnego państwa | 52 dni | art. 14 |

### 5.2 Ocena etyczna w Polsce (UBK art. 21–35)

| Sytuacja | Termin przekazania oceny |
|---|---|
| badanie tylko w Polsce | 35 dni od walidacji (art. 24 ust. 1) |
| wiele państw, Polska sprawozdawcą | 21 dni (ust. 2) |
| wiele państw, Polska nie jest sprawozdawcą | 30 dni (ust. 3) |
| ocena ostateczna po odpowiedzi sponsora | 12 dni od dodatkowych informacji |
| wniosek ograniczony do części II | 35 dni (art. 25) |
| dodanie Polski jako kolejnego państwa | 40 dni od wpływu wniosku (art. 26) |
| istotna zmiana, część I | tylko Polska 30 dni, sprawozdawca 15 dni, pozostałe 25 dni (art. 27) |
| istotna zmiana, część II | 30 dni od walidacji (art. 28) |

Uchwała zespołu zapada większością 3/4 w głosowaniu jawnym; brak większości = ocena negatywna; do uchwały nie stosuje się KPA (art. 33).

### 5.3 Decyzja i środki zaskarżenia

- Rozstrzygnięcia zapadają decyzją Prezesa Urzędu (art. 9 ust. 3); KPA stosuje się w zakresie nieuregulowanym (ust. 4).
- Rozpoczęcie badania dopiero po decyzji, z uwzględnieniem art. 8 ust. 6 i art. 14 ust. 11 rozporządzenia (art. 11).
- ⛔ Od negatywnej oceny etycznej nie ma osobnego odwołania (art. 34 ust. 1). Zarzuty podnosi się w środku od decyzji; Prezes Urzędu w 3 dni robocze
  zwraca się o ponowną ocenę, a sporządza ją inna komisja albo inny zespół (ust. 2–3).
- Ustawa mówi o „odwołaniu”, lecz nie wskazuje organu ani terminu. Prezes Urzędu jest centralnym organem administracji rządowej (ustawa o Urzędzie, t.j. Dz.U. 2023
  poz. 1223, art. 2 ust. 1), dlatego sprawdź pouczenie i art. 127 § 3 KPA (wniosek o ponowne rozpatrzenie sprawy); termin z art. 129 § 2 KPA — 14 dni od doręczenia. Potem skarga do WSA (PPSA).
- Podstawy odmowy są zamknięte (rozp. art. 8 ust. 4): niezgoda na konkluzję części I z przyczyn z ust. 2 (gorsze leczenie niż standardowa praktyka, prawo krajowe z art. 90, bezpieczeństwo
  uczestników lub wiarygodność danych), brak zgodności z częścią II albo negatywna opinia etyczna. Sprawdź, którą podstawę wskazano i czy ją uzasadniono.

### 5.4 Opłaty za wniosek (art. 58 ust. 2)

| Wniosek | Opłata |
|---|---|
| komercyjne, fazy I–III, Polska sprawozdawcą | 30 000 zł |
| komercyjne, fazy I–III, Polska nie jest sprawozdawcą albo art. 14 rozp.; faza IV, Polska sprawozdawcą | 25 000 zł |
| faza IV, Polska nie jest sprawozdawcą albo art. 14 rozp. | 21 000 zł |
| niekomercyjne, Polska sprawozdawcą | 8000 zł |
| niekomercyjne w pozostałych przypadkach | 6000 zł |
| istotna zmiana — część I, Polska sprawozdawcą | 7000 zł |
| istotna zmiana — część I bez roli sprawozdawcy albo tylko część II | 6500 zł |
| istotna zmiana — część I (Polska sprawozdawcą) i część II | 7500 zł |
| istotna zmiana — część I (bez roli sprawozdawcy) i część II | 6500 zł |

Opłatę dzieli się na dwa rachunki: Agencji Badań Medycznych i Urzędu. Każdy wniosek — osobna opłata (ust. 4). Waloryzacja co 5 lat (ust. 6). Dowód opłaty jest załącznikiem (art. 9 ust. 5).

## 6. Uczestnik: zgoda i ochrona

| Zagadnienie | Rozporządzenie 536/2014 |
|---|---|
| warunki ogólne, wycofanie zgody | art. 28 |
| zgoda na piśmie, z datą, po rozmowie; egzemplarz dla uczestnika; świadek, gdy uczestnik nie może pisać | art. 29 |
| zgoda uproszczona (badania grupowe w jednym państwie) | art. 30 |
| osoba niezdolna do zgody; zakaz zachęt poza zwrotem wydatków i utraconych zarobków | art. 31 |
| małoletni; po uzyskaniu zdolności potrzebna własna zgoda | art. 32 |
| kobieta w ciąży lub karmiąca | art. 33 |
| sytuacje nagłe | art. 35 |

Dane osobowe: UBK art. 8 ogranicza prawa z art. 15, 16, 18 i 21 RODO w zakresie w nim wskazanym — nie zakładaj pełnego wyłączenia RODO.
Koszty: sponsor finansuje świadczenia spoza gwarantowanych oraz leczenie działań niepożądanych i badania kwalifikacyjne (art. 59 ust. 1–2); badania niekomercyjne — wyjątki z ust. 3.

## 7. Szkoda uczestnika — dwie drogi

| | Świadczenie z Funduszu | Proces cywilny |
|---|---|---|
| Przeciwnik | Rzecznik Praw Pacjenta (organ) | sponsor, badacz, ubezpieczyciel OC |
| Podstawa | UBK art. 44–56 | UBK art. 39; KC (czyny niedozwolone, art. 415 i nast.) — DR-02 `mod-KC-cywilne-zobowiazania-odpowiedzialnosc.md` |
| Przesłanka | skutek udziału w badaniu; wyłączony naturalny przebieg choroby | działanie lub zaniechanie, szkoda, związek; zasadę odpowiedzialności ustal z KC |
| Kwota | 2000–200 000 zł; śmierć: 20 000–100 000 zł na osobę (art. 45 ust. 1) | pełna szkoda i zadośćuczynienie |
| Termin | rok od dowiedzenia się, najwyżej 3 lata od zdarzenia (art. 46 ust. 3) | przedawnienie z KC; zawieszone na czas postępowania przed Rzecznikiem (art. 48 ust. 3) |
| Czas | decyzja w 3 miesiące od kompletnego wniosku (art. 52 ust. 3) | — |

⚠️ **Kolejność ma znaczenie:** gdy toczy się proces o odszkodowanie albo sprawę prawomocnie osądzono, postępowania o świadczenie nie wszczyna się, a wszczęte
umarza (art. 48 ust. 1). Co do zasady najpierw wniosek do Rzecznika, potem pozew o resztę — ale pilnuj przedawnienia i rocznego terminu.
Odszkodowanie uzyskane wcześniej pomniejsza świadczenie (art. 52 ust. 2), a uzyskane później trzeba zwrócić do Funduszu w 14 dni, do wysokości otrzymanej kwoty (art. 56 ust. 3).

### 7.1 Wniosek do Rzecznika Praw Pacjenta

- Uprawnieni: uczestnik; po śmierci małżonek niepozostający w separacji, krewny pierwszego stopnia, przysposobiony i przysposabiający, osoba we wspólnym pożyciu (art. 44 ust. 2, art. 46 ust. 2).
- Treść: art. 47 ust. 1 pkt 1–10 (dane, przedmiot, relacja, oznaczenie badania, fakty, rachunek).
- Załączniki: dokumentacja albo informacja o jej braku, dowód relacji, potwierdzenie opłaty, oświadczenie o braku procesu, oświadczenie o uzyskanych kwotach (ust. 2).
- Klauzula dosłownie z ustawy: „Jestem świadomy odpowiedzialności karnej za złożenie fałszywego oświadczenia.” (ust. 3).
- Opłata ustawowa 300 zł, waloryzowana corocznie (art. 46 ust. 4–6) — **aktualną kwotę sprawdź na stronie Rzecznika**.
- Braki: wezwanie na 30 dni, rygor pozostawienia bez rozpoznania (ust. 4).
- Forma elektroniczna: podpis zaufany, kwalifikowany albo osobisty (ust. 6).

### 7.2 Wysokość (rozporządzenie Dz.U. 2023 poz. 2343)

Uszkodzenie ciała lub rozstrój zdrowia: suma uszczerbku (do 100 000 zł), uciążliwości leczenia (do 50 000 zł) i pogorszenia jakości życia (do 50 000 zł) — § 2–5.
Śmierć: tabela według wieku zmarłego i uprawnionego — § 6. W piśmie policz każdą część osobno i wskaż dowód.

### 7.3 Odwołanie i sąd

- Odwołanie do Komisji Odwoławczej (art. 53–54); opłata ustawowa 200 zł, waloryzowana; brak opłaty: wezwanie na 14 dni; zwrot opłaty przy uchyleniu decyzji (art. 53 ust. 5).
- UBK nie podaje terminu odwołania — to decyzja administracyjna, więc art. 129 § 2 KPA (14 dni od doręczenia); porównaj z pouczeniem.
- Orzeczenie Komisji ma formę decyzji albo postanowienia (art. 54 ust. 3) → skarga do WSA według PPSA.
- Wypłata w 14 dni od uprawomocnienia się decyzji (art. 56 ust. 1).

## 8. Sponsor i badacz — lista obowiązków

```
□ OC sponsora i badacza najpóźniej w dniu złożenia wniosku (art. 40 ust. 7); suma: do 50 osób 2 000 000 euro, powyżej 50 osób 5 000 000 euro,
  łącznie dla sponsora i wszystkich badaczy (ust. 8–9); wyjątek: badanie o niskim stopniu interwencji (ust. 2)
□ Wpłata na Fundusz przed rozpoczęciem: do 20 osób 2000 euro, 21–50: 4000, 51–100: 8000, powyżej 100: 10 000 euro (art. 42 ust. 6)
□ Kurs euro: średni NBP ogłoszony po raz pierwszy w roku umowy OC (art. 40 ust. 10) albo w roku złożenia wniosku (art. 42 ust. 7)
□ Zwrot wpłaty: przypadki art. 42 ust. 2, przedawnienie 3 lata (ust. 3), wypłata w 30 dni od kompletnego wniosku (ust. 5)
□ Główny badacz: lekarz, lekarz dentysta albo — przy obecności lekarza lub dentysty wśród badaczy — pielęgniarka lub położna z wymaganym wykształceniem (art. 37)
□ Zawiadomienie oddziału NFZ o włączeniu i zakończeniu udziału: po 30 dni (art. 60)
□ Badacz → sponsor: ciężkie zdarzenie niepożądane w 24 godziny (rozp. art. 41)
□ Podejrzewane niespodziewane ciężkie działanie niepożądane: 7 dni przy zgonie lub zagrożeniu życia, 15 dni w pozostałych (rozp. art. 42)
□ Poważne naruszenie: 7 dni od uzyskania wiedzy (rozp. art. 52)
□ Streszczenie wyników: rok od zakończenia badania (rozp. art. 37 ust. 4); archiwum 25 lat (rozp. art. 58)
□ Badanie niekomercyjne: zakaz wykorzystania danych do pozwolenia na dopuszczenie (poza zmianami bezpieczeństwa) i do marketingu;
  czynność sprzeczna z zakazem jest nieważna (UBK art. 6 ust. 1–3; nie dotyczy badań finansowanych w całości ze środków publicznych z art. 5 ust. 2 — art. 6 ust. 4)
```

## 9. Odpowiedzialność karna

| Czyn | Kara |
|---|---|
| art. 77: badanie bez zgody, niedozwolone zachęty, udział osób z art. 4, istotna zmiana bez pozwolenia, naruszenie zakazu z art. 6 ust. 2, badanie bez decyzji lub wbrew jej warunkom, brak zgłoszenia z art. 42 lub 52 rozp. | grzywna, ograniczenie wolności albo pozbawienie wolności do lat 2 |
| art. 78: prowadzenie badania po decyzji o zawieszeniu lub cofnięciu | grzywna |
| art. 79: zgłoszenie z art. 42 lub 52 rozp. po terminie | kara grzywny, tryb KPW (wykroczenie) |

⚠️ Rozróżnij: **brak** zgłoszenia to przestępstwo (art. 77 pkt 7), **spóźnione** zgłoszenie to wykroczenie (art. 79). Kwalifikacja karna i tryb: DR-03.
Kara pieniężna do 50 000 zł za nieudzielenie Rzecznikowi informacji dotyczy sponsora i badacza, nie szpitala (art. 51 ust. 3).

## 10. Dowody i spór

| Teza | Dowód | Typowy zarzut | Odpowiedź |
|---|---|---|---|
| szkoda jest skutkiem udziału | dokumentacja medyczna sprzed i w trakcie badania, zgłoszenia zdarzeń, opinia Zespołu (art. 49) lub biegłego | naturalny przebieg choroby (art. 44 ust. 3) | porównanie stanu wyjściowego, czasu wystąpienia, opisu ryzyk w broszurze badacza |
| wada zgody | formularz, wersja informacji, data, kto rozmawiał | uczestnik podpisał | art. 29 rozp.: rozmowa, czas do namysłu, zrozumiała informacja |
| naruszenie protokołu | protokół, raport monitora, wynik inspekcji | odstępstwo bez wpływu na bezpieczeństwo | poważne naruszenie w rozumieniu art. 52 rozp. |
| odmowa pozwolenia jest wadliwa | sprawozdanie, uchwała etyczna, zdanie odrębne | ocena etyczna nie podlega kontroli | podlega pośrednio, przez środek od decyzji i ponowną ocenę (art. 34 ust. 2) |

Inspekcja (art. 61–76): zawiadomienie, plan, raport, zastrzeżenia i termin usunięcia uchybień — brzmienie i terminy odczytaj z t.j. przed pismem.

## 11. Strategia i odpowiedź

1. Uczestnik: najpierw termin roczny i sprawdzenie, czy nie ma procesu; równolegle żądanie dokumentacji i danych polisy.
2. Bliscy: każdy uprawniony składa własny wniosek; kwota jest na osobę.
3. Sponsor po odmowie: ustal, czy podstawą jest część I, część II czy ocena etyczna; nowy wniosek bywa szybszy niż spór.
4. Badacz: termin 24 godzin i dowód jego dochowania.

Odpowiedź: fakty ustalone → brakujące → tryb → podstawy po odczycie w ELI/EUR-Lex → dowody → ryzyka → strategia → następne czynności → braki, terminy, opłaty.
Eskalacja: WSA/NSA (decyzje), sąd cywilny (szkoda), TSUE — pytanie prejudycjalne o wykładnię rozporządzenia 536/2014 (DR-14).

## 12. Zmiany w czasie

- **[OD 2028-12-24: rozporządzenie (UE) 2026/2648]** — nowe rozporządzenie farmaceutyczne (Dz.U. L 2026/2648 z 3.12.2026; w życie 23.12.2026, stosowane co do zasady od
  24.12.2028). Art. 183 zmienia rozporządzenie 536/2014: m.in. nowy art. 5a (ocena ryzyka GMO), art. 6 ust. 1 (wytwarzanie zdecentralizowane), art. 37 ust. 4 (streszczenie wyników
  badań pediatrycznych w 6 miesięcy). Do dnia stosowania obowiązuje brzmienie dotychczasowe; wyjątki od daty ogólnej — art. 187.
- Badania rozpoczęte przed wejściem ustawy w życie (14.04.2023): Fundusz nie wypłaca świadczeń (art. 89 ust. 2); przepisy przejściowe art. 89–93.

## 13. Quality gate i powiązania

```
□ Każdy przepis UBK odczytany z t.j. w ELI, rozporządzenie z EUR-Lex na dzień zdarzenia
□ Nie pomylono Funduszu Badań Klinicznych z Funduszem Zdarzeń Medycznych
□ Sprawdzono termin roczny i trzyletni oraz art. 48 ust. 1 (proces cywilny)
□ Opłata z bieżącej strony Rzecznika, nie z ustawy
□ Karne: rozróżniono brak zgłoszenia i zgłoszenie spóźnione
```
Powiązania: `mod-rzecznik-praw-pacjenta-RPP.md`, `mod-ustawa-prawa-pacjenta-framework.md`, `mod-PrFarm-szczegolowy.md`, DR-02 (szkoda), DR-03 (karne), DR-05 (KPA, PPSA), DR-11 (RODO), DR-14 (UE).
