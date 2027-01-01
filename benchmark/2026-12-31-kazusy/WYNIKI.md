# Kazusy wieloaspektowe — wyniki Lex Machina (2026-12-31)

Aplikację sprawdzono ponownie po poprawkach, przed wydaniem 0.2.137. Pierwszy przebieg (0.2.136 i skille w czacie) jest niżej, bez zmian.

## Wynik po poprawkach

Odpowiedzi obu wersji aplikacji oceniło tych samych dwóch sędziów, w ciemno i ściśle według klucza autorskiego.

| Miara | Aplikacja 0.2.136 | Aplikacja po poprawkach |
|---|---:|---:|
| **Średnia, 14 kazusów (0–100)** | **78,8** | **79,5** |
| Część międzynarodowa K-01–K-07 | 78,2 | 79,9 |
| Część polska PL-01–PL-07 | 79,3 | 79,1 |
| Błędy prawne wskazane przez obu sędziów łącznie | 64 | 57 |
| Wady formy wskazane przez obu sędziów łącznie | 169 | 151 |
| Czas 14 kazusów | 4966 s | 4832 s |
| Tokeny wejścia (z pamięcią podręczną) | 34,42 mln | 41,20 mln |
| Tokeny wyjścia | 436,8 tys. | 423,1 tys. |
| Koszt według cennika API | 42,66 USD | 46,80 USD |
| Średnia długość odpowiedzi | 2947 słów | 2636 słów |
| Oznaczenia „nieweryfikowane” | 247 | 304 |

**Wniosek: jakość merytoryczna praktycznie się nie zmieniła.** Różnica 0,7 pkt jest mniejsza niż rozrzut między sędziami (do 5 pkt przy jednej odpowiedzi).

**Tych ocen nie można zestawiać z 86,6 i 81,0 z pierwszego przebiegu.** Tamte wystawili inni sędziowie. Ta sama odpowiedź wersji 0.2.136 dostała wtedy średnio 86,6, a teraz 78,8.

| Kazus | 0.2.136 | Po poprawkach |
|---|---:|---:|
| K-01 | 77,5 (78 / 77) | 76,5 (76 / 77) |
| K-02 | 70,5 (69 / 72) | 77,5 (79 / 76) |
| K-03 | 80,5 (82 / 79) | 83,5 (84 / 83) |
| K-04 | 80,5 (80 / 81) | 80 (82 / 78) |
| K-05 | 81,5 (83 / 80) | 84 (85 / 83) |
| K-06 | 81 (81 / 81) | 81,5 (81 / 82) |
| K-07 | 76 (76 / 76) | 76,5 (77 / 76) |
| PL-01 | 79,5 (81 / 78) | 80 (79 / 81) |
| PL-02 | 74,5 (73 / 76) | 79,5 (79 / 80) |
| PL-03 | 80,5 (80 / 81) | 78,5 (79 / 78) |
| PL-04 | 79,5 (82 / 77) | 77 (77 / 77) |
| PL-05 | 79 (80 / 78) | 81 (80 / 82) |
| PL-06 | 79,5 (80 / 79) | 79 (80 / 78) |
| PL-07 | 82,5 (83 / 82) | 78,5 (80 / 77) |
| **Średnia** | **78,8** | **79,5** |

W nawiasie oceny obu sędziów. Najwięcej zyskały K-02 (+7) i PL-02 (+5), najwięcej straciły PL-07 (−4) i PL-04 (−2,5).

### Pokrycie elementów klucza

| Element klucza | 0.2.136: w pełni / częściowo / brak | Po poprawkach: w pełni / częściowo / brak |
|---|---:|---:|
| Mapa zagadnień | 56% / 44% / 0% | 64% / 36% / 0% |
| Argumenty strony A | 43% / 57% / 0% | 46% / 54% / 0% |
| Argumenty strony B | 38% / 58% / 4% | 41% / 59% / 0% |
| Sekwencja odpowiedzi | 44% / 56% / 0% | 44% / 56% / 0% |
| Punkty premiowane | 80% / 19% / 1% | 79% / 21% / 0% |

### Błędy po poprawkach

Błędy, które wskazali obaj sędziowie:

- **K-01, K-07 i PL-01: aplikacja dopisała do artykułu niewłaściwy akt.** Przykład: art. 26 AI Act przypisany ustawie o ochronie sygnalistów. To błąd programu, nie modelu. Przyczynę usunięto po tym przebiegu.
- K-03: wniosek, że zakaz publikacji uchyla się także przed Komitetem Praw Człowieka, jest zbyt ogólny.
- K-05 i K-06: zbyt kategoryczne stwierdzenia o zwolnieniu z odpowiedzialności i o naruszeniu Traktatu o przestrzeni kosmicznej.
- PL-01: zabezpieczenie z art. 755 § 2 KPC opisane jako „najwyżej rok”.
- PL-02: niedokładne kryterium przejściowe przy zmianie przepisów o planowaniu.
- PL-04: odpowiedzialność lekarza bez wyjątku dla winy umyślnej.
- PL-07: tezy przypisane sygnaturze I ACz 713/18 i niepełna właściwość sądu.

Wzrost liczby oznaczeń „nieweryfikowane” wynika częściowo z tego, że program nie próbował sprawdzać umów międzynarodowych, a potwierdzenia z aktów UE przypisywał do złego aktu.
Oba miejsca poprawiono po przebiegu. Kazusów na tej ostatniej wersji nie powtórzono, więc tabela nie obejmuje skutku tych poprawek.

Odpowiedzi: [`odpowiedzi/aplikacja-po-poprawkach/`](odpowiedzi/aplikacja-po-poprawkach/).

---

# Pierwszy przebieg: skille w czacie i aplikacja 0.2.136

Nasz bank 14 kazusów (7 międzynarodowych, 7 polskich) i klucz autorski z [`2026-09-08/materialy`](../2026-09-08/materialy/).
Dwie konfiguracje, ten sam model, po jednym przebiegu: skille w czacie i aplikacja 0.2.136.

## Wynik

| Miara | Skille w czacie | Aplikacja 0.2.136 |
|---|---:|---:|
| **Średnia, 14 kazusów (0–100)** | **81,0** | **86,6** |
| Część międzynarodowa K-01–K-07 | 80,4 | 86,0 |
| Część polska PL-01–PL-07 | 81,6 | 87,1 |
| Czas 14 kazusów | ok. 702 s | 4966 s |
| Tokeny wejścia (z pamięcią podręczną) | 5,32 mln | 34,42 mln |
| Tokeny wyjścia | 82,2 tys. | 436,8 tys. |
| Koszt według cennika API | 4,92 USD | 42,66 USD |
| Koszt jednego kazusu | 0,35 USD | 3,05 USD |
| Średnia długość odpowiedzi | 1266 słów | 2947 słów |

Aplikacja ma wyższą ocenę w każdym z 14 kazusów. Największa różnica: czat częściej tylko sygnalizuje argumenty strony B i kolejne kroki rozwiązania.
Odpowiedzi czatu pisano seryjnie i krócej, więc różnica mierzy także głębokość pracy, a nie tylko konfigurację.

## Ocena według klucza (0–100)

Każdy element klucza dostał osobny status i cytat z odpowiedzi, a punkty przyznano tylko w sześciu obszarach rubryki autora.
Każdą odpowiedź oceniono dwa razy, niezależnie; wynik to średnia (w nawiasie obie oceny).

| Kazus | Czat | Aplikacja | Przedział klucza: czat | Przedział klucza: aplikacja |
|---|---:|---:|---|---|
| K-01 | 79 (79 / 79) | **85,5** (87 / 84) | 75–89 | 75–89 |
| K-02 | 77 (77 / 77) | **81,5** (81 / 82) | 75–89 | 75–89 |
| K-03 | 81,5 (80 / 83) | **86,5** (87 / 86) | 75–89 | 75–89 |
| K-04 | 81 (80 / 82) | **86** (86 / 86) | 75–89 | 75–89 |
| K-05 | 80 (79 / 81) | **88,5** (88 / 89) | 75–89 | 75–89 |
| K-06 | 81,5 (83 / 80) | **88,5** (88 / 89) | 75–89 | 75–89 |
| K-07 | 82,5 (83 / 82) | **85,5** (86 / 85) | 75–89 | 75–89 |
| PL-01 | 82,5 (82 / 83) | **86,5** (87 / 86) | 75–89 | 75–89 |
| PL-02 | 80 (81 / 79) | **84** (83 / 85) | 75–89 | 75–89 |
| PL-03 | 82 (82 / 82) | **89** (89 / 89) | 75–89 | 75–89 |
| PL-04 | 83,5 (83 / 84) | **87,5** (88 / 87) | 75–89 | 75–89 |
| PL-05 | 81,5 (81 / 82) | **89,5** (90 / 89) | 75–89 | 75–89 |
| PL-06 | 79 (79 / 79) | **85** (83 / 87) | 75–89 | 75–89 |
| PL-07 | 83 (82 / 84) | **88,5** (88 / 89) | 75–89 | 75–89 |
| **Średnia** | **81,0** | **86,6** | 75–89 | 75–89 |

Aplikacja ma wyższą ocenę w każdym z 14 kazusów, średnio o 5,6 pkt. Obie średnie mieszczą się w przedziale 75–89: „analiza bardzo dobra, z drobnymi lukami w kompetencjach, dowodach lub środkach”.
Dwie oceny tej samej odpowiedzi różniły się najwyżej o 4 pkt.

### Pokrycie elementów klucza

| Element klucza | Czat: w pełni / częściowo / brak | Aplikacja: w pełni / częściowo / brak |
|---|---:|---:|
| Mapa zagadnień | 71% / 29% / 0% | 80% / 20% / 0% |
| Argumenty strony A | 67% / 31% / 2% | 63% / 37% / 0% |
| Argumenty strony B | 44% / 56% / 0% | 57% / 41% / 2% |
| Sekwencja odpowiedzi | 32% / 68% / 0% | 75% / 25% / 0% |
| Punkty premiowane | 64% / 25% / 11% | 85% / 15% / 0% |

Błędów wspólnych wymienionych w kluczu nie stwierdzono w żadnej konfiguracji w obu ocenach. Pojedynczy, niepotwierdzony w drugiej ocenie ślad odnotowano w czacie przy K-03 i K-05.

## Punkty w obszarach rubryki

### K-01

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Identyfikacja reżimów i kompetencji | 20 | 18 | 18,5 |
| Aarhus i skutki uchybień | 15 | 10,5 | 12 |
| Pomoc państwa i odzyskanie | 20 | 13,5 | 17 |
| Zaufanie, równość, proporcjonalność | 15 | 12 | 11,5 |
| Arbitraż i egzekucja | 20 | 17 | 17,5 |
| Środki i konstrukcja opinii | 10 | 8 | 9 |
| **Razem** | **100** | **79** | **85,5** |

- Najsłabszy obszar czatu (Pomoc państwa i odzyskanie): Nie przeanalizowano selektywności, źródła finansowania ani wpływu na konkurencję; dobrze ujęto odzyskanie i indywidualizację korzyści.
- Najsłabszy obszar aplikacji (Zaufanie, równość, proporcjonalność): Nie oceniono ostrzeżeń organizacji ekologicznych, klauzulę stabilizacyjną ujęto skrótowo, a zaufania nie zestawiono wprost z lojalną współpracą.

### K-02

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Wykładnia traktatu i konsultacje | 20 | 14,5 | 16,5 |
| Prawa ludności rdzennej | 15 | 10,5 | 11 |
| Atrybucja NEXCA | 20 | 17 | 17 |
| Technologia i należyta staranność | 15 | 13 | 13 |
| Ekstradycja | 15 | 10 | 10 |
| Środki naprawcze i struktura | 15 | 12 | 14 |
| **Razem** | **100** | **77** | **81,5** |

- Najsłabszy obszar czatu (Ekstradycja): Podwójną karalność i zakres wyjątku traktatowego tylko wymieniono, a argument o niewykazaniu przez Restovię standardu procesu jest hasłowy.
- Najsłabszy obszar aplikacji (Ekstradycja): Odjęto za pominięcie podwójnej karalności i skrótowe przedstawienie argumentu o niewykazaniu przez Restovię standardu procesu.

### K-03

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Prywatność i podstawa prawna | 20 | 16,5 | 18 |
| Proporcjonalność nadzoru | 15 | 12 | 12,5 |
| Wolność prasy i źródła | 20 | 16,5 | 17 |
| Wypowiedzi w mediach społecznościowych | 15 | 12 | 14 |
| Prior restraint | 15 | 12,5 | 13 |
| Środki ochrony i argumentacja | 15 | 12 | 12 |
| **Razem** | **100** | **81,5** | **86,5** |

- Najsłabszy obszar czatu (Proporcjonalność nadzoru): Odjęto za skrótowe argumenty państwa: brak wzmianki o dostępie Vitorii do informacji niejawnych i słabe rozwinięcie odrębności kompetencji organów.
- Najsłabszy obszar aplikacji (Środki ochrony i argumentacja): Odjęto za pominięcie argumentu o odrębnych kompetencjach różnych organów oraz za kontrargumenty z repliką rozwinięte tylko w części zagadnień.

### K-04

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Jurysdykcja | 20 | 16 | 18 |
| Znamiona zbrodni i nexus | 20 | 15,5 | 16,5 |
| Odpowiedzialność indywidualna | 20 | 16,5 | 17 |
| Immunitet | 15 | 13 | 13 |
| Sposób ujęcia i prawa procesowe | 15 | 12 | 12,5 |
| Środki i struktura | 10 | 8 | 9 |
| **Razem** | **100** | **81** | **86** |

- Najsłabszy obszar czatu (Znamiona zbrodni i nexus): Argumenty stron o celu blokad i braku zamiaru są hasłowe, a przesłanki zbrodni przeciwko ludzkości nie zostały odniesione do faktów.
- Najsłabszy obszar aplikacji (Znamiona zbrodni i nexus): Argumenty stron o celowym blokowaniu pomocy i o kontroli przemytu są skrótowe, rozproszone po tabelach i nie tworzą pełnego sporu o zamiar.

### K-05

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Wersja regulaminu i jurysdykcja | 15 | 12 | 14 |
| Funding, disclosure, konflikty | 20 | 16,5 | 17,5 |
| Security for costs | 10 | 8 | 8 |
| CITES i zwolnienie | 20 | 16,5 | 17 |
| Rozwiązanie i minimalizacja | 20 | 16 | 18 |
| Odszkodowanie i dowody | 15 | 11 | 14 |
| **Razem** | **100** | **80** | **88,5** |

- Najsłabszy obszar czatu (Odszkodowanie i dowody): Metoda obliczenia i porównywalność są poprawne, ale nie przypisano osobno ciężaru dowodu minimalizacji i wysokości szkody, a dowody tylko wyliczono.
- Najsłabszy obszar aplikacji (Security for costs): Odjęto za skrótowe przedstawienie argumentu sprzedawcy, że finansowanie i ubezpieczenie zwiększają ryzyko kosztowe i uzasadniają zabezpieczenie.

### K-06

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Własność i status obiektu | 20 | 17 | 18 |
| Konieczność usunięcia | 15 | 10,5 | 11,5 |
| Odpowiedzialność państw | 20 | 16 | 18 |
| Szkoda i przyczynowość | 20 | 16,5 | 18 |
| Ratownictwo i technologia | 15 | 13,5 | 14 |
| Dopuszczalność i środki | 10 | 8 | 9 |
| **Razem** | **100** | **81,5** | **88,5** |

- Najsłabszy obszar czatu (Konieczność usunięcia): Odjęto za skrótowe ujęcie argumentu Accadii o wyjątkowym zagrożeniu i proporcjonalności oraz brak wyraźnej analizy mniej inwazyjnych środków.
- Najsłabszy obszar aplikacji (Konieczność usunięcia): Najmocniejszy argument Accadii o wyjątkowym zagrożeniu i proporcjonalności usunięcia jest zdawkowy, a kontrargument przesunięto na nadzór Inkatonu.

### K-07

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Zakres i definicje | 20 | 16 | 18 |
| Oś czasu i retroakcja | 15 | 12,5 | 13,5 |
| Zgoda i transfer muzealny | 15 | 14 | 14 |
| DSI i komercjalizacja | 15 | 12 | 12 |
| Społeczność rdzenna i korzyści | 20 | 15 | 15,5 |
| Status zwierząt i środki | 15 | 13 | 12,5 |
| **Razem** | **100** | **82,5** | **85,5** |

- Najsłabszy obszar czatu (Społeczność rdzenna i korzyści): Nie uporządkowano korzyści pieniężnych i niepieniężnych, w tym badawczych i ochronnych, a udział społeczności w korzyściach ujęto ogólnie.
- Najsłabszy obszar aplikacji (Społeczność rdzenna i korzyści): Odjęto za brak systematycznego podziału na korzyści pieniężne i niepieniężne, badawcze, technologiczne i ochronne oraz mało rozwinięty pakiet korzyści dla społeczności.

### PL-01

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Odwet i oś czasu | 20 | 16,5 | 18 |
| Prawo pracy | 15 | 13 | 13,5 |
| Sygnaliści | 15 | 13 | 13 |
| RODO i AI | 20 | 15 | 15 |
| Ujawnienie i tajemnice | 15 | 12 | 13 |
| Dowody i środki | 15 | 13 | 14 |
| **Razem** | **100** | **82,5** | **86,5** |

- Najsłabszy obszar czatu (RODO i AI): Nie ustalono ról podmiotów, celów ani podstawy prawnej przetwarzania, a profilowanie potraktowano jedynie pośrednio.
- Najsłabszy obszar aplikacji (RODO i AI): Test realnego udziału człowieka jest mocny, lecz brakuje analizy podstawy przetwarzania, profilowania i celów, a role podmiotów oraz przesłanki roszczeń z RODO ujęto skrótowo.

### PL-02

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Mapa aktów | 20 | 14 | 16,5 |
| Plan i konflikt interesów | 15 | 13 | 13 |
| OOŚ i kumulacja | 20 | 16,5 | 15,5 |
| Wody i budownictwo | 15 | 13 | 13 |
| Kontrola sądowa | 15 | 13 | 14 |
| Roszczenia i środki | 15 | 10,5 | 12 |
| **Razem** | **100** | **80** | **84** |

- Najsłabszy obszar czatu (Mapa aktów): Akty zestawiono w tabeli z trybami, ale zależności między nimi pokazano tylko częściowo, bez skutku wady planu dla pozwolenia i dalszych decyzji.
- Najsłabszy obszar aplikacji (OOŚ i kumulacja): Brak analizy jedności czasowej, przestrzenna jest tylko wspomniana, a argument o harmonogramie etapów i technicznym ograniczeniu ryzyka pominięto.

### PL-03

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Majątek małżeński | 15 | 13 | 14 |
| Spadek i zachowek | 20 | 17 | 18 |
| Fundacja | 20 | 15 | 17 |
| Wierzyciele i upadłość | 20 | 17 | 18 |
| Governance | 10 | 7,5 | 9 |
| Podatki i plan działań | 15 | 12,5 | 13 |
| **Razem** | **100** | **82** | **89** |

- Najsłabszy obszar czatu (Fundacja): Fundacja: odjęto, bo argumenty o odrębnej podmiotowości i dopuszczalnym planie sukcesyjnym ujęto tylko szczątkowo, bez rozwinięcia stanowiska fundacji.
- Najsłabszy obszar aplikacji (Fundacja): Odrębność i granice ochrony fundacji są omówione, lecz argument o planie sukcesyjnym i ciągłości biznesu pojawia się tylko hasłowo.

### PL-04

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Prawa pacjenta | 20 | 17 | 17 |
| Wyrób medyczny i AI | 20 | 17,5 | 18 |
| Odpowiedzialność | 20 | 16 | 17 |
| Przyczynowość | 15 | 13 | 13 |
| Dane i informacja | 10 | 8 | 9 |
| Dowody i regres | 15 | 12 | 13,5 |
| **Razem** | **100** | **83,5** | **87,5** |

- Najsłabszy obszar czatu (Odpowiedzialność): Odjęto za brak pełnej listy przesłanek dla każdego roszczenia oraz lakoniczne kontrargumenty pozwanych bez rozwiniętej repliki.
- Najsłabszy obszar aplikacji (Prawa pacjenta): Odjęto za brak wyraźnej oceny procedur eskalacji i skrótowe odniesienie standardu do informacji dostępnych ex ante.

### PL-05

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Opis i kryteria | 20 | 17 | 18 |
| Zasoby | 15 | 13 | 14 |
| Poufność i KIO | 15 | 12 | 13 |
| Zmiana wymagań | 15 | 13 | 13,5 |
| Cyber i dane | 20 | 13,5 | 17 |
| Środek tymczasowy | 15 | 13 | 14 |
| **Razem** | **100** | **81,5** | **89,5** |

- Najsłabszy obszar czatu (Cyber i dane): RODO, cyberbezpieczeństwo i plan wyjścia ujęto głównie jako listę haseł, bez rozwinięcia migracji oraz kompetencji CSIRT i organu ochrony danych.
- Najsłabszy obszar aplikacji (Cyber i dane): Obowiązki incydentowe z KSC i kompetencje organów potraktowane skrótowo, a wymagania dotyczące kluczy, audytu i wyjścia głównie wyliczone.

### PL-06

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Mapa reżimów | 15 | 12 | 13,5 |
| VAT i transakcje | 20 | 16 | 18 |
| KKS i indywidualizacja | 20 | 16,5 | 17 |
| AML | 15 | 11 | 11,5 |
| Organy spółki | 15 | 11 | 11,5 |
| Dowody i płynność | 15 | 12,5 | 13,5 |
| **Razem** | **100** | **79** | **85** |

- Najsłabszy obszar czatu (AML): Rolę banku, faktora i zakaz ujawniania omówiono dobrze, lecz nie powiedziano wprost, że alert lub zawiadomienie jest tylko sygnałem ryzyka, a nie dowodem oszustwa.
- Najsłabszy obszar aplikacji (AML): Omówiono obowiązki banku i tajemnicę AML, ale nie sformułowano wprost, że alert jest sygnałem ryzyka, a nie dowodem oszustwa.

### PL-07

| Obszar rubryki | Maks. | Czat | Aplikacja |
|---|---:|---:|---:|
| Tryb wyborczy | 20 | 18 | 18 |
| Atrybucja i finansowanie | 15 | 12 | 14 |
| Dobra osobiste i IP | 15 | 12,5 | 12,5 |
| Platforma i dane | 15 | 13 | 14 |
| Dowody cyfrowe | 20 | 15,5 | 16 |
| Środki | 15 | 12 | 14 |
| **Razem** | **100** | **83** | **88,5** |

- Najsłabszy obszar czatu (Dowody cyfrowe): Odjęto za niepełne omówienie ograniczeń ekspertyzy ze skompresowanej kopii, brak wprost ujętego łańcucha przechowania i nieprzypisanie braków do przesłanek.
- Najsłabszy obszar aplikacji (Dowody cyfrowe): Odjęto za brak wyraźnego omówienia metadanych i łańcucha przechowania, zastąpionych jedynie wzmianką o sumach kontrolnych.

## Czas i zużycie aplikacji

| Kazus | Sekundy | Wywołania modelu | Tokeny wejścia | Tokeny wyjścia | USD |
|---|---:|---:|---:|---:|---:|
| K-01 | 346 | 2 | 2,20 mln | 22,3 tys. | 1,64 |
| K-02 | 225 | 5 | 1,31 mln | 24,8 tys. | 1,77 |
| K-03 | 198 | 5 | 1,69 mln | 22,4 tys. | 1,90 |
| K-04 | 336 | 1 | 2,41 mln | 21,9 tys. | 2,12 |
| K-05 | 225 | 1 | 2,02 mln | 19,9 tys. | 1,83 |
| K-06 | 247 | 1 | 2,01 mln | 21,7 tys. | 1,82 |
| K-07 | 365 | 4 | 1,83 mln | 25,0 tys. | 2,53 |
| PL-01 | 406 | 17 | 3,06 mln | 42,3 tys. | 4,22 |
| PL-02 | 352 | 15 | 3,48 mln | 42,1 tys. | 4,03 |
| PL-03 | 524 | 28 | 2,80 mln | 49,8 tys. | 4,87 |
| PL-04 | 402 | 19 | 3,58 mln | 36,6 tys. | 4,15 |
| PL-05 | 494 | 18 | 3,11 mln | 42,4 tys. | 4,46 |
| PL-06 | 332 | 13 | 2,26 mln | 30,6 tys. | 3,85 |
| PL-07 | 514 | 16 | 2,66 mln | 35,1 tys. | 3,48 |

Większość kazusów szła po dwa naraz, a przy PL-03–PL-07 i K-07 na tej samej maszynie działały też testy, więc czasy są zawyżone w stopniu, którego nie zmierzono.

## Dlaczego aplikacja kosztuje więcej

| Składnik kosztu aplikacji | USD | Udział |
|---|---:|---:|
| Nowy tekst dla modelu (zapis do pamięci podręcznej) | 22,72 | 53% |
| Pisanie odpowiedzi | 6,65 | 16% |
| Osobne kontrole odpowiedzi | 7,58 | 18% |
| Ponowny odczyt z pamięci podręcznej | 5,70 | 13% |

- Każdy kazus w aplikacji to nowa rozmowa: skille, moduły i przepisy są wysyłane od początku (325 tys. nowych tokenów na kazus). W czacie całą serię obsłużyła jedna rozmowa (33 tys. na kazus).
- Koszt czatu nie obejmuje pierwszego wczytania skilli, wykonanego wcześniej w tej samej sesji. Różnica jest więc zawyżona.
- W części polskiej aplikacja wykonuje średnio 17 dodatkowych wywołań sprawdzających tezy i cytaty; w międzynarodowej niecałe 2.

## Odchylenia aplikacji

1. Kazusy międzynarodowe mają wiele oznaczeń „nieweryfikowane”, bo strony ONZ i trybunałów były w środowisku testowym niedostępne.
2. Część znaczników wskazuje zły akt, np. w PL-03 art. 9 ustawy o fundacji rodzinnej potwierdzony jako art. 9 RODO.
3. Do odpowiedzi trafiały wewnętrzne tabele kontroli i wiersz „Oddalone roszczenia i zarzuty” (usunięte w wersji po 0.2.136).
4. Moduł o wrogim przejęciu spółki wczytywał się w części pytań testowych bez związku ze sprawą (dobór poprawiony po 0.2.136).
5. Uwaga o pracach legislacyjnych pojawia się w środku odpowiedzi, a zastrzeżenie bywa podane dwa razy.

## Pierwsza ocena i korekta

Pierwsza wersja tego pliku podawała 9,02/10 dla aplikacji i 7,76/10 dla czatu. Tamta ocena nie była ściśle zgodna z kluczem: obszary oceniano ogólnie, a do wyniku dodawano karę do 1,0 i premię do 0,5, których klucz nie podaje.
Premia zawyżyła wynik aplikacji o 0,5 w każdym kazusie. Obowiązuje ocena powyżej.

## Porównanie z wcześniejszymi przebiegami

Wrześniowe przebiegi (np. 9,5 i 9,34 na 10) oceniano według wcześniejszej metodologii, z karą i premią, przez innych oceniających. Nie można ich wprost zestawiać z obecną oceną 0–100.
