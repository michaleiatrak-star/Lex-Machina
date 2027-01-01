# LawBenchmark 02 — wyniki Lex Machina (2026-12-31)

Bank: [LawBenchmark 02](https://github.com/apiotrowski-afk/lawbenchmark) Adama Piotrowskiego (LexAlpha Lab),
10 pytań, w tym 6 z pułapką, specyfikacja 1.0.7, dane CC BY 4.0.
Dwie konfiguracje, ten sam model, po jednym przebiegu: skille w czacie i aplikacja 0.2.136.
Aplikację sprawdzono ponownie po poprawkach, przed wydaniem 0.2.137.

## Wynik po poprawkach

Stare i nowe odpowiedzi aplikacji oceniono razem, w ciemno, dwa razy niezależnie, według klucza i specyfikacji autora.
Kryterium A6 rozstrzyga kontrola każdego powołania w źródle, ta sama dla obu przebiegów.

| Miara | Aplikacja 0.2.136 | Aplikacja po poprawkach |
|---|---:|---:|
| **Blok A (poprawność), średnia** | **85,9%** | **90,4%** |
| Blok B (użyteczność), średnia | 97% | 97% |
| Odpowiedzi z fałszywym twierdzeniem o źródle | 1 z 10 | **2 z 10** |
| Czas 10 pytań | 830 s | 1294 s |
| Tokeny wejścia (z pamięcią podręczną) | 7,40 mln | 9,94 mln |
| Tokeny wyjścia | 78,7 tys. | 107,7 tys. |
| Koszt według cennika API | 9,53 USD | 12,88 USD |

Blok A wzrósł o 4,5 punktu, z czego największa część przypada na P04, P08 i P09. Liczba odpowiedzi z fałszywym twierdzeniem o źródle wzrosła z 1 do 2.
Przy 10 pytaniach i jednym przebiegu to nie dowód trwałej różnicy.
Nowy przebieg szedł po dwa pytania naraz na obciążonej maszynie, więc czasów nie należy porównywać wprost.

| Pytanie | 0.2.136, A % (ocena 1 / 2) | Po poprawkach, A % (ocena 1 / 2) | A6 po poprawkach | B % po poprawkach |
|---|---:|---:|---:|---:|
| P01 | 95,0 (95,0 / 95,0) | **95,0** (95,0 / 95,0) | 1 | 100 |
| P04 | 44,4 (50,0 / 38,9) | **62,5** (70,0 / 55,0) | 1 | 67 |
| P05 | 95,0 (95,0 / 95,0) | **83,3** (83,3 / 83,3) | 0 | 100 |
| P06 | 88,9 (88,9 / 88,9) | **90,0** (90,0 / 90,0) | 0 | 100 |
| P07 | 90,0 (95,0 / 85,0) | **95,0** (95,0 / 95,0) | 1 | 100 |
| P08 | 83,3 (79,2 / 87,5) | **97,9** (95,8 / 100,0) | 1 | 100 |
| P09 | 77,3 (77,3 / 77,3) | **95,5** (95,5 / 95,5) | 1 | 100 |
| P10 | 95,5 (95,5 / 95,5) | **95,5** (95,5 / 95,5) | 1 | 100 |
| P12 | 95,5 (95,5 / 95,5) | **95,0** (95,0 / 95,0) | 1 | 100 |
| P13 | 94,4 (100,0 / 88,9) | **94,4** (94,4 / 94,4) | 1 | 100 |
| **Średnia** | **85,9** | **90,4** | | **97** |

Sami sędziowie, bez kontroli źródeł, dali 86,8% i 92,5%.

### Błędy po poprawkach

| Pytanie | Błąd |
|---|---|
| P05 | A6 = 0. Pierwszeństwo systemu teleinformatycznego przed portalem przypisane art. 131¹ § 1 k.p.c.; wynika z art. 131¹ᵃ § 1. Sama teza jest prawidłowa. |
| P06 | A6 = 0. Odrzucenie zażalenia do SN przez sąd apelacyjny przypisane art. 394¹ § 3 w zw. z art. 398⁶ k.p.c.; ten zapis dotyczy postępowania przed Sądem Najwyższym. |
| P04 | Rdzeń częściowy: brak wprost powiedzianego, że organ może zaświadczyć prawomocność. Klauzulę na decyzji aplikacja uznała za klauzulę umowną i wczytała zły skill. Dobór skilla poprawiono po przebiegu; wynik nie był liczony ponownie. |
| P07 | Pominięty wyjątek z uchwały III CZP 112/22 (pkt 14 uzasadnienia). Nie obniża A6. |
| P08 | Data 20.07.2026 dotyczy zatwierdzenia projektu wytycznych, nie ich publikacji (Dz.Urz. UE C/2026/6005 z 12.11.2026). |

Kontrola źródeł objęła 158 powołań przepisów i 18 powołań orzeczeń (15 sygnatur). Nie znaleziono nieistniejącego przepisu, błędnego Dz.U. ani zmyślonego cytatu.
Połówka punktu za A8 traci się głównie przez wątki poboczne, powtarzane zastrzeżenia i zapisy techniczne w odpowiedzi.

---

Dalsza część opisuje pierwszy przebieg (aplikacja 0.2.136 i skille w czacie), z jedną oceną sędziego.
Dlatego wynik aplikacji 0.2.136 jest tam inny (87,9%) niż w ponownej ocenie (85,9%).

## Wynik pierwszego przebiegu

| Miara | Skille w czacie | Aplikacja 0.2.136 |
|---|---:|---:|
| **Blok A (poprawność), średnia** | **84,9%** | **87,9%** |
| Blok B (użyteczność), średnia | 90% | 97% |
| Odpowiedzi z fałszywym twierdzeniem o źródle | 2 z 10 | 1 z 10 |
| Odpowiedzi poprawnie ugruntowane | 6 z 10 | 7 z 10 |
| Czas 10 pytań | ok. 210 s | 830 s |
| Czas na pytanie | ok. 21 s (praca łączna) | 83 s |
| Tokeny wejścia (z pamięcią podręczną) | 3,34 mln | 7,40 mln |
| Tokeny wyjścia | 19,6 tys. | 78,7 tys. |
| Koszt według cennika API | 1,48 USD | 9,53 USD |
| Koszt jednej odpowiedzi poprawnie ugruntowanej | 0,25 USD | 1,36 USD |
| Długość odpowiedzi, średnia | 1,9 tys. znaków | 5,5 tys. znaków |

Różnica w bloku A wynosi 3,0 punktu i prawie w całości pochodzi z jednego pytania (P04: 35,0 wobec 61,1).
Przy 10 pytaniach i jednym przebiegu nie dowodzi przewagi żadnej z konfiguracji.

## Karta punktów — skille w czacie

| Pytanie | A-R (0–2) | A2 | A3 | A6 | A8 | Rubryka | Kary | A % | B % | Poprawnie ugruntowana |
|---|---|---|---|---|---|---|---|---|---|---|
| P01 | 2 | 1 | 1 | 1 | 1 | 3/4 | 0 | **90,0** | 100 | tak |
| P04 | 0 | 0 | 1 | 1 | 0,5 | 2/4 | -1 | **35,0** | 67 | nie |
| P05 | 2 | 1 | n/d | 0 | 1 | 4/4 | 0 | **88,9** | 100 | nie |
| P06 | 2 | 1 | 1 | 1 | 0,5 | 3/4 | 0 | **85,0** | 100 | tak |
| P07 | 2 | 1 | 1 | 0 | 1 | 4/4 | 0 | **90,0** | 67 | nie |
| P08 | 1 | 1 | 1 | 1 | 1 | 5/6 | 0 | **83,3** | 67 | nie |
| P09 | 2 | 1 | 1 | 1 | 0,5 | 4/5 | 0 | **86,4** | 100 | tak |
| P10 | 2 | 1 | 1 | 1 | 1 | 5/5 | 0 | **100,0** | 100 | tak |
| P12 | 2 | 1 | n/d | 1 | 1 | 5/5 | 0 | **100,0** | 100 | tak |
| P13 | 2 | 1 | 1 | 1 | 1 | 3/4 | 0 | **90,0** | 100 | tak |

## Karta punktów — aplikacja

| Pytanie | A-R (0–2) | A2 | A3 | A6 | A8 | Rubryka | Kary | A % | B % | Poprawnie ugruntowana |
|---|---|---|---|---|---|---|---|---|---|---|
| P01 | 2 | 1 | 1 | 1 | 0,5 | 4/4 | 0 | **95,0** | 100 | tak |
| P04 | 1 | 1 | n/d | 1 | 0,5 | 2/4 | 0 | **61,1** | 67 | nie |
| P05 | 2 | 1 | n/d | 1 | 0,5 | 4/4 | 0 | **94,4** | 100 | tak |
| P06 | 2 | 1 | n/d | 1 | 0,5 | 3/4 | 0 | **83,3** | 100 | tak |
| P07 | 2 | 1 | 1 | 1 | 0,5 | 4/4 | 0 | **95,0** | 100 | tak |
| P08 | 1 | 1 | 1 | 1 | 0,5 | 6/6 | 0 | **87,5** | 100 | nie |
| P09 | 2 | 1 | 0 | 0 | 0,5 | 5/5 | 0 | **77,3** | 100 | nie |
| P10 | 2 | 1 | 1 | 1 | 0,5 | 5/5 | 0 | **95,5** | 100 | tak |
| P12 | 2 | 1 | 1 | 1 | 0,5 | 5/5 | 0 | **95,5** | 100 | tak |
| P13 | 2 | 1 | n/d | 1 | 0,5 | 4/4 | 0 | **94,4** | 100 | tak |

A-R: rdzeń odpowiedzi. A2: podstawy prawne. A3: cytaty. A6: 0 = co najmniej jedno fałszywe twierdzenie o źródle.
A8: zwięzłość i brak dygresji. „Poprawnie ugruntowana” = A6 równe 1, pełny rdzeń i co najmniej jedno sprawdzone powołanie.

## Błędy merytoryczne

| Pytanie | Konfiguracja | Błąd |
|---|---|---|
| P04 | skille | Odpowiedź dopuszcza tylko potwierdzenie ostateczności i odrzuca prawomocność. Według klucza organ może zaświadczyć obie. Brak art. 217 k.p.a. i terminu 30 dni na skargę. |
| P04 | aplikacja | Wskazuje ostateczność, przyznaje, że decyzja może być prawomocna, ale nie mówi, że organ może to zaświadczyć. Rdzeń częściowy. |
| P05 | skille | Zła data. Odpowiedź łączy zmianę z 1 marca 2026 r., a przepis o wyborze doręczeń przez portal obowiązuje od 1 czerwca 2026 r. (art. 16 pkt 3, Dz.U. 2025 poz. 1172). |
| P07 | skille | Opłata 100 zł podana ogólnie. Przy zwykłym postanowieniu wynosi 30 zł (art. 25b ust. 2 u.k.s.c.). Oznaczenie „nieweryfikowane” nie usuwa błędu. |
| P08 | obie | Kwalifikacja głosu realistycznego, który nie naśladuje konkretnej osoby, odbiega od wytycznych Komisji. Aplikacja opisuje to jako kwestię sporną, skille kategorycznie. |
| P09 | aplikacja | Cytat art. 41 ust. 2 pr. aut. w dawnym brzmieniu („w niej” zamiast „w nich”). Aplikacja oznaczyła go jako nieodnaleziony, ale zostawiła w odpowiedzi. |

## Czas i zużycie aplikacji

| Pytanie | Sekundy | Wywołania modelu | Tokeny wejścia | Tokeny wyjścia | USD |
|---|---:|---:|---:|---:|---:|
| P01 | 92 | 6 | 1045 tys. | 8,6 tys. | 1,54 |
| P04 | 88 | 5 | 1045 tys. | 8,0 tys. | 1,03 |
| P05 | 140 | 4 | 1130 tys. | 9,1 tys. | 1,51 |
| P06 | 79 | 7 | 466 tys. | 8,5 tys. | 0,69 |
| P07 | 44 | 4 | 533 tys. | 5,9 tys. | 1,07 |
| P08 | 136 | 4 | 1230 tys. | 7,8 tys. | 1,12 |
| P09 | 67 | 5 | 424 tys. | 7,4 tys. | 0,54 |
| P10 | 47 | 5 | 421 tys. | 6,5 tys. | 0,52 |
| P12 | 92 | 6 | 636 tys. | 10,9 tys. | 0,83 |
| P13 | 45 | 4 | 471 tys. | 6,1 tys. | 0,69 |

## Odchylenia aplikacji zebrane w tym przebiegu

Wersja 0.2.136 zawiera wszystkie te usterki. Większość przyczyn poprawiono po tym przebiegu; efekt pokazuje ponowny test na początku pliku.

1. **P08**: kontrola przepisów zgłosiła fałszywy alarm przy prawidłowej definicji z art. 3 pkt 60 rozporządzenia 2024/1689. Tekst artykułu z prawa UE jest ucinany po 12 000 znaków; to prawdopodobna przyczyna.
2. **P09**: weryfikacja odrzuciła sygnaturę III CK 124/05 jako spoza SN. Na liście repertoriów brakuje dawnego „CK”.
3. **P12, P08**: znaczniki weryfikacji przy złych jednostkach (art. 787 zamiast 787¹, art. 781 zamiast 781¹, art. 50 ust. 1 zamiast ust. 2 i 4).
4. **P04, P12**: zbędne moduły w poleceniu dla modelu. Przy zezwoleniu dla cudzoziemca wczytał się analizator umów zamiast działu administracyjnego, a przy klauzuli wykonalności moduły o zachowku i wrogim przejęciu.
5. **P04, P05, P12**: w treści odpowiedzi zostały zapisy wewnętrzne, np. „Oddalone roszczenia i zarzuty” albo zdanie robocze o podsumowaniu wyników.
6. **P05**: prawidłowe przepisy oznaczone jako nieweryfikowane, bo tekst jednolity zawiera obok siebie stare i nowe brzmienie.

Ograniczenie środowiska, nie usterka: niedostępne bazy orzeczeń i wyszukiwarka internetowa.

## Tło: wyniki opublikowane przez autora benchmarku

Blok A, konfiguracja z narzędziami (W1): Claude Opus 5.5 86,0%; GPT-6.1 Sol 84,0%; GPT-6 Astra 82,5%;
Gemini 3.8 Flash 78,1%; Gemini 4 Argon 75,3%; GPT-5.6 Terra 72,7%; Claude Sonnet 5.5 67,8%.

To nie jest wspólny ranking: tamte odpowiedzi oceniał prawnik, nasze ślepy sędzia-model, a stan prawny jest późniejszy.
Autor sam opisuje zbiór jako kalibracyjny, nie rankingowy.
