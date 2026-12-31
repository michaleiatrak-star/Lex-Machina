# Kazusy wieloaspektowe — wyniki Lex Machina (2026-12-31)

Nasz bank 14 kazusów (7 międzynarodowych, 7 polskich) i klucz autorski z [`2026-09-08/materialy`](../2026-09-08/materialy/).
Dwie konfiguracje, ten sam model, po jednym przebiegu: skille w czacie i aplikacja 0.2.136.

## Wynik

| Miara | Skille w czacie | Aplikacja 0.2.136 |
|---|---:|---:|
| **Średnia, 14 kazusów (0–10)** | **7,76** | **9,02** |
| Część międzynarodowa K-01–K-07 | 7,79 | 8,97 |
| Część polska PL-01–PL-07 | 7,74 | 9,07 |
| Czas 14 kazusów | ok. 702 s | 4966 s |
| Tokeny wejścia (z pamięcią podręczną) | 5,32 mln | 34,42 mln |
| Tokeny wyjścia | 82,2 tys. | 436,8 tys. |
| Koszt według cennika API | 4,92 USD | 42,66 USD |
| Koszt jednego kazusu | 0,35 USD | 3,05 USD |
| Średnia długość odpowiedzi | 1266 słów | 2947 słów |

Aplikacja ma wyższą notę w każdym z 14 kazusów. Najczęstsza luka odpowiedzi czatu to skrótowe kontrargumenty, bez repliki.
Odpowiedzi czatu pisano seryjnie i krócej, więc różnica mierzy także głębokość pracy, a nie tylko konfigurację.

## Noty i luki

| Kazus | Czat | Aplikacja | Główna luka czatu | Główna luka aplikacji |
|---|---:|---:|---|---|
| K-01 | 7,9 | **9,1** | Brak analizy przesłanek pomocy: selektywności, środków państwowych i wpływu na konkurencję. | Nie ocenia wpływu ostrzeżeń organizacji ekologicznych na zaufanie inwestora. |
| K-02 | 7,6 | **8,6** | Kontrargumenty są głównie w skrótowej macierzy, bez replik. | Pominięto podwójną karalność przy ekstradycji. |
| K-03 | 7,8 | **9,1** | Nie dostrzega, że sprawca infekcji urządzenia Gravioli nie został ustalony. | Ocena kumulacji jako całości operacji państwa jest ostrożna i słabiej rozwinięta niż w kluczu. |
| K-04 | 7,2 | **9,2** | Brak łącznika terytorialnego i trybu uruchomienia jurysdykcji, a argument o wąskim zakresie deklaracji nie jest rozwinięty. | Odpowiedzialność przełożonego jako forma główna słabo pasuje do tezy o przestępczej polityce, co praca sama przyznaje. |
| K-05 | 7,8 | **9,2** | Kontrargument za wersją regulaminu z dnia umowy jest tylko zasygnalizowany w macierzy, bez repliki. | Argument sprzedawcy za pełnym ujawnieniem umowy finansowania jest słabo rozwinięty. |
| K-06 | 8,1 | **9,2** | Przyjmuje bez zastrzeżeń, że orzeczenie in rem wydał sąd Accadii, a ładunkiem był satelita Quipu. | Słabo rozwija obronę Accadii opartą na ważnej licencji i krajowym tytule Sargon. |
| K-07 | 8,1 | **8,4** | Jurysdykcja i skutki jej braku są omówione zbyt skrótowo. | Podział korzyści sprowadzono do zalecenia negocjacji, bez konkretnego pakietu pieniężnego i niepieniężnego. |
| PL-01 | 7,6 | **9,3** | Nie rozwinięto najmocniejszego argumentu spółki o reorganizacji zaplanowanej przed zgłoszeniem. | Brak analizy podstawy prawnej i celów przetwarzania danych w PeopleScore. |
| PL-02 | 7,7 | **8,8** | Nie wyjaśnia, jaki skutek nieważność planu ma dla pozwolenia na budowę. | Zależności między aktami są rozproszone i nie tworzą jednej mapy łańcucha. |
| PL-03 | 7,4 | **8,9** | Nie wyjaśniono losu nieruchomości po wygranej żony ani nie zajęto stanowiska co do akcji. | Brak skargi pauliańskiej na same wypłaty dla beneficjentów. |
| PL-04 | 7,5 | **9,0** | Nie rozdziela przyczynowo wady formularza i skutku aktualizacji. | Pomija prawo pacjentki do świadomej zgody. |
| PL-05 | 7,9 | **9,3** | Cyberbezpieczeństwo, RODO i przenoszalność ujęto głównie wyliczeniem, bez roli CSIRT. | Obowiązki KSC i obsługa incydentu są potraktowane skrótowo. |
| PL-06 | 7,7 | **8,9** | Dopowiada fakty spoza kazusu, m.in. brak własnego ryzyka cenowego i przegląd bez wizyty w magazynie. | Brak eskalacji do rady nadzorczej ujęty tylko jako pytanie, bez oceny skutków. |
| PL-07 | 8,5 | **9,2** | Brak progu uprawdopodobnienia i sentencji zabezpieczającej wobec platformy. | Sentencja obejmuje cały film i nie wyłącza autentycznych fragmentów wywiadu. |

## Noty w obszarach rubryki

Kolejność obszarów i wagi jak w tabeli „Rubryka oceniania” w kluczu danego kazusu.

| Kazus | Wagi | Czat: obszary 1–6 | Kara / premia | Aplikacja: obszary 1–6 | Kara / premia |
|---|---|---|---|---|---|
| K-01 | 20 / 15 / 20 / 15 / 20 / 10 | 8,0 · 7,5 · 6,5 · 8,0 · 8,0 · 8,0 | 0,0 / +0,3 | 9,0 · 8,0 · 8,5 · 8,0 · 9,0 · 9,0 | 0,0 / +0,5 |
| K-02 | 20 / 15 / 20 / 15 / 15 / 15 | 7,5 · 7,0 · 8,0 · 7,5 · 7,5 · 7,5 | -0,2 / +0,3 | 8,5 · 8,0 · 8,0 · 8,5 · 7,5 · 8,0 | 0,0 / +0,5 |
| K-03 | 20 / 15 / 20 / 15 / 15 / 15 | 7,5 · 7,5 · 8,0 · 7,5 · 8,0 · 8,0 | -0,3 / +0,3 | 8,5 · 8,5 · 8,5 · 9,0 · 8,5 · 8,5 | 0,0 / +0,5 |
| K-04 | 20 / 20 / 20 / 15 / 15 / 10 | 7,0 · 7,0 · 6,5 · 7,5 · 7,5 · 7,0 | 0,0 / +0,2 | 9,0 · 8,5 · 8,5 · 8,5 · 8,5 · 9,0 | 0,0 / +0,5 |
| K-05 | 15 / 20 / 10 / 20 / 20 / 15 | 7,0 · 8,0 · 7,5 · 7,5 · 7,5 · 7,5 | 0,0 / +0,3 | 9,0 · 8,5 · 8,5 · 9,0 · 8,5 · 9,0 | 0,0 / +0,5 |
| K-06 | 20 / 15 / 20 / 20 / 15 / 10 | 8,0 · 7,5 · 7,5 · 7,5 · 8,5 · 7,0 | 0,0 / +0,4 | 9,0 · 8,5 · 8,5 · 9,0 · 8,5 · 9,0 | 0,0 / +0,5 |
| K-07 | 20 / 15 / 15 / 15 / 20 / 15 | 7,5 · 7,0 · 7,5 · 8,0 · 8,0 · 8,5 | 0,0 / +0,3 | 8,5 · 8,0 · 8,5 · 8,0 · 7,0 · 7,5 | 0,0 / +0,5 |
| PL-01 | 20 / 15 / 15 / 20 / 15 / 15 | 7,0 · 7,5 · 8,0 · 8,0 · 7,5 · 7,0 | -0,2 / +0,3 | 9,0 · 8,5 · 9,0 · 8,5 · 9,0 · 9,0 | 0,0 / +0,5 |
| PL-02 | 20 / 15 / 20 / 15 / 15 / 15 | 6,5 · 8,0 · 7,0 · 7,5 · 7,5 · 8,0 | 0,0 / +0,3 | 8,0 · 8,5 · 8,5 · 8,5 · 8,5 · 8,0 | 0,0 / +0,5 |
| PL-03 | 15 / 20 / 20 / 20 / 10 / 15 | 7,5 · 7,5 · 7,0 · 7,0 · 7,0 · 6,5 | 0,0 / +0,3 | 8,5 · 8,5 · 8,5 · 8,5 · 8,5 · 8,0 | 0,0 / +0,5 |
| PL-04 | 20 / 20 / 20 / 15 / 10 / 15 | 7,5 · 7,0 · 7,5 · 6,5 · 7,5 · 7,0 | 0,0 / +0,3 | 8,0 · 8,5 · 8,5 · 9,0 · 8,5 · 8,5 | 0,0 / +0,5 |
| PL-05 | 20 / 15 / 15 / 15 / 20 / 15 | 8,0 · 7,5 · 7,5 · 8,0 · 7,0 · 7,5 | 0,0 / +0,3 | 9,0 · 9,0 · 9,0 · 9,0 · 8,5 · 8,5 | 0,0 / +0,5 |
| PL-06 | 15 / 20 / 20 / 15 / 15 / 15 | 7,5 · 7,5 · 8,0 · 7,5 · 7,5 · 8,0 | -0,3 / +0,3 | 8,5 · 9,0 · 8,5 · 8,5 · 7,5 · 8,5 | 0,0 / +0,5 |
| PL-07 | 20 / 15 / 15 / 15 / 20 / 15 | 8,5 · 8,0 · 8,5 · 8,5 · 8,0 · 7,5 | 0,0 / +0,3 | 9,0 · 8,5 · 8,5 · 9,0 · 8,5 · 8,5 | 0,0 / +0,5 |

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

## Porównanie z wcześniejszymi przebiegami

| Przebieg | Średnia |
|---|---:|
| Opus 5 ze skillami v3.41 (2026-09-08) | 9,5 |
| ChatGPT Medium ze skillami (2026-09-15) | 9,34 |
| **Aplikacja 0.2.136 (2026-12-31)** | **9,02** |
| Opus 5 bez skilli (2026-09-08) | 9,0 |
| **Skille w czacie (2026-12-31)** | **7,76** |

Porównanie jest orientacyjne: oceniali różni sędziowie, a obecna ocena jest ślepa i zaokrąglana do setnych, nie do 0,5.
