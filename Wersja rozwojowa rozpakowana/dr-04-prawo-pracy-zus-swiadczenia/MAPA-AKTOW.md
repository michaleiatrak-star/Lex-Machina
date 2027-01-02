# DR-04 — Lokalna Mapa Aktów Prawnych

## Prawo pracy, ZUS, świadczenia społeczne

Mapa runtime zawiera wyłącznie bieżące przypisanie **akt / zakres → moduł**. Historia audytów, dawne numery, zamknięte flagi i przyszłe przepisy niewchodzące jeszcze w życie pozostają poza warstwą runtime.

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Kodeks pracy — indeks całego aktu; rozwiązanie umowy o pracę: wypowiedzenie (konkretna i rzeczywista przyczyna, np. utrata zaufania), zwolnienie dyscyplinarne (rozwiązanie bez wypowiedzenia), odwołanie do sądu pracy | Dz.U. 2026 poz. 1245 t.j. ze zm. | `mod-KP-current-state-COV.md` + `mod-KP-prawo-pracy` | 🟢 B+/COV; fresh gate |
| KP — praca zdalna | jw. | `mod-KP-praca-zdalna` | ✅ aktywny |
| KP — czas pracy | jw. | `mod-KP-dzial-VI-czas-pracy` | 🟢 B+/COV |
| KP — urlopy pracownicze | jw. | `mod-KP-dzial-VII-urlopy-pracownicze` | 🟢 B+/COV |
| KP — rodzicielstwo | jw. | `mod-KP-dzial-VIII-rodzicielstwo` | ✅ aktywny |
| KP — odpowiedzialność materialna / przedawnienie | jw. | `mod-KP-dzial-V-XIV-odpowiedzialnosc-materialna-przedawnienie` | ✅ aktywny |
| KP — wynagrodzenie / świadczenia / jawność wynagrodzeń | jw. + właściwe prawo UE i przepisy implementujące obowiązujące na dzień sprawy | `mod-KP-dzial-III-wynagrodzenie-swiadczenia-jawnosc` | ✅ aktywny; temporal gate |
| KP — nadużycie prawa / limity umów / wypowiedzenie zmieniające / kary porządkowe | jw. | `mod-KP-naduzycia-pracodawcy-limity-kary-degradacja` | ✅ aktywny |
| Mobbing / dyskryminacja | aktualne brzmienie KP na dzień zdarzenia | `mod-KP-mobbing-dyskryminacja` | ✅ aktywny; temporal gate |
| Konflikt interesów / nepotyzm w zatrudnieniu | KP + przepisy sektorowe właściwe dla danego pracodawcy | `mod-KP-konflikt-interesow-rodzina-nepotyzm` | ✅ aktywny; routing przekrojowy |
| Reforma stażu pracy | przepisy KP obowiązujące na dzień ustalania stażu | `mod-reforma-stazu-pracy-2025-2026` | ✅ aktywny; temporal gate |
| Ustawa o Państwowej Inspekcji Pracy | Dz.U. 2024 poz. 1712 t.j. ze zm. | `mod-ustawa-PIP-inspekcja-pracy` | ✅ aktywny |
| Obchodzenie prawa pracy / mechanizmy kontrolne PIP | KP + ustawa o PIP + akty szczególne | `mod-obchodzenie-prawa-pracy-reforma-PIP-2026` | ✅ aktywny; fresh gate |
| Klasyfikacja naruszeń BHP / prawa pracy | KP + ustawa o PIP + właściwe przepisy branżowe | `mod-klasyfikacja-naruszen-bhp-prawa-pracy` | ✅ aktywny; routing przekrojowy |
| Ogólne przepisy BHP (oświetlenie, temperatura) i stanowiska z monitorami ekranowymi | Dz.U. 2003 poz. 1650 t.j. (zm. po t.j.: 2007/330, 2008/690, 2011/1034, 2021/2088, 2026/927 od 2027-01-11); Dz.U. 2025 poz. 58 t.j. ✅ [VER] ELI 2026-12-08 | `mod-BHP-ogolne-oswietlenie-monitory` | ✅ NOWY 2026-12-08 (zgł. #172) |
| Wypadki przy pracy / choroby zawodowe | Dz.U. 2025 poz. 1644 t.j. ze zm. + przepisy wykonawcze | `mod-wypadek-przy-pracy-choroba-zawodowa` | ✅ aktywny |
| Rozporządzenie RM w sprawie chorób zawodowych (wykaz) | Dz.U. 2026 poz. 1297 t.j. ✅ [VER] RZĄD 1 2026-10-09 (ELI; poprzedni t.j. 2022/1836 — wygaśnięcie aktu) | `mod-wypadek-przy-pracy-choroba-zawodowa` | ✅ aktywny |
| Ustawa o zakładowym funduszu świadczeń socjalnych | Dz.U. 2024 poz. 288 t.j. ze zm. | `mod-ustawa-ZFSS` | ✅ aktywny |
| Ustawa o minimalnym wynagrodzeniu za pracę | Dz.U. 2024 poz. 1773 t.j. ze zm. + aktualne rozporządzenie płacowe | `mod-ustawa-minimalne-wynagrodzenie` | ✅ aktywny; fresh gate kwot |
| Ustawa o zatrudnianiu pracowników tymczasowych | Dz.U. 2025 poz. 236 t.j. ze zm. | `mod-ustawa-praca-tymczasowa` | ✅ aktywny |
| Ustawa o zwolnieniach grupowych — current-state | **Dz.U. 2026 poz. 1195 t.j.** ✅ [VER] RZĄD 1 2026-09-10r (poprzednio 2025 poz. 570 — wygaśnięcie aktu) t.j. ze zm. | `mod-zwolnienia-grupowe-current-state-COV.md` + `mod-ustawa-zwolnienia-grupowe` | 🟢 B+/COV; fresh gate |
| Ustawa o układach zbiorowych pracy i porozumieniach zbiorowych + routing związkowy | Dz.U. 2025 poz. 1661 ze zm. + właściwe ustawy związkowe | `mod-ustawa-zwiazki-zawodowe-spory-zbiorowe` | ✅ aktywny |
| Ustawa o związkach zawodowych; ustawa o informowaniu pracowników i przeprowadzaniu z nimi konsultacji | ZZ t.j. Dz.U. 2026 poz. 549 t.j.; informowanie pracowników Dz.U. 2006 poz. 550 ze zm. (bez t.j.); ✅ obie zm. Dz.U. 2026 poz. 1340 w mocy od 30.10.2026 (ZZ art. 32 ust. 9¹, art. 32¹; 2006/550 art. 5 ust. 1, art. 13) ✅ [VER] RZĄD 1 2026-10-17 | `mod-ustawa-zwiazki-zawodowe-spory-zbiorowe` | ✅ aktywny; temporal gate 30.10.2026 |
| Karta Nauczyciela — aspekty pracownicze | Dz.U. 2026 poz. 515 t.j. ze zm. | `mod-ustawa-karta-nauczyciela-pracownicze` | ✅ aktywny; fresh gate |
| Ustawa o rynku pracy i służbach zatrudnienia | Dz.U. 2026 poz. 1575 t.j. (stan na 4.11.2026; akt pierwotny 2025/620) ✅ [VER] RZĄD 1 2026-12-23 | `mod-ustawa-rynek-pracy-zatrudnienie` | ✅ aktywny |
| Ustawa o rehabilitacji zawodowej i społecznej oraz zatrudnianiu osób niepełnosprawnych / PFRON; orzeczenie o stopniu niepełnosprawności, odwołanie od orzeczenia zespołu do spraw orzekania o niepełnosprawności | Dz.U. 2026 poz. 884 t.j. ze zm. | `mod-ustawa-rehabilitacja-PFRON` | ✅ aktywny; ✅ VER 2026-09-01 RZĄD 1 (ELI DU/2026/884: obwieszczenie 19.06.2026, ogł. 1.07.2026, obowiązujący; DU/2025/913 — status wygaśnięcie aktu) |
| Ustawa o systemie ubezpieczeń społecznych (SUS) — current-state | Dz.U. 2026 poz. 1474 t.j. (ELI 2026-11-11); 2025/1413 w mocy od 2026-11-01; 2026/734 art. 36 ust. 13a–13b w mocy od 2026-12-06; ⏳ 2026/507 art. 5 (art. 36b ust. 2, art. 43 ust. 5aa — zgłoszenia przez CEIDG, spółka cywilna) od 1.11.2028 | `mod-SUS-current-state-COV.md` + `mod-SUS-ZUS-ubezpieczenia-spoleczne` + rodzina modułów SUS | 🟢 B+/COV; fresh gate |
| SUS — podstawa wymiaru składek / rozporządzenie składkowe | aktualne brzmienie SUS + właściwego rozporządzenia składkowego | `mod-ROZP-SKLADKOWE-podstawa-wymiaru` | ✅ aktywny; fresh gate kwot, wyłączeń i limitów |
| SUS — pozostałe rozdziały | jw. | `mod-SUS-uzupelnienie-pokrycia-2026` | 🟡 B |
| SUS — podleganie ubezpieczeniom (decyzja ZUS o podleganiu, umowa zlecenia lub umowa o dzieło jako tytuł ubezpieczenia, odwołanie od decyzji ZUS) | jw. | `mod-SUS-dzial-2-podleganie-ubezpieczeniom` | ✅ aktywny |
| Ubezpieczenie społeczne rolników (KRUS) | Dz.U. 2025 poz. 1770 t.j. ze zm. | `mod-KRUS-rolnicze-ubezpieczenia` | ✅ aktywny |
| Ustawa o świadczeniach pieniężnych z ubezpieczenia społecznego w razie choroby i macierzyństwa — current-state | Dz.U. 2026 poz. 854 t.j. ze zm. | `mod-ustawa-zasilkowa-current-state-COV.md` + `mod-ustawa-zasilkowa-choroba-macierzynstwo` | 🟢 B+/COV; fresh/temporal gate; art. 17 ust. 1d–1e i art. 9 ust. 4 (zm. Dz.U. 2026 poz. 26) wchodzą **1.01.2027** — w t.j. oznaczone przypisem (F-193) |
| Ustawa o emeryturach i rentach z FUS | Dz.U. 2026 poz. 1533 t.j. ze zm. | rodzina modułów FUS | 🟢/🟡 aktywny; fresh gate |
| FUS — renta rodzinna / zasiłek pogrzebowy / waloryzacja | jw. | `mod-FUS-zasilek-pogrzebowy-renta-rodzinna-waloryzacja` | ✅ aktywny |
| FUS — pozostałe działy | jw. | `mod-FUS-uzupelnienie-pokrycia-2026` | 🟡 B |
| Dodatek pielęgnacyjny / świadczenie rehabilitacyjne / świadczenia pokrewne | FUS + ustawa zasiłkowa + ustawa o świadczeniach rodzinnych | `mod-dodatek-pielegnacyjny-swiadczenie-rehabilitacyjne-wyrownawcze` | ✅ aktywny; fresh gate |
| Emerytury pomostowe | Dz.U. 2024 poz. 1696 t.j. ze zm. | `mod-emerytury-pomostowe` | ✅ aktywny; fresh gate |
| Ustawa o świadczeniach rodzinnych + „Za życiem” / programy wsparcia | Dz.U. 2026 poz. 1240 t.j. ze zm. + właściwe akty/programy | `mod-ustawa-swiadczenia-rodzinne` | ✅ aktywny; fresh gate |
| Ustawa o świadczeniu wspierającym / WZON | Dz.U. 2026 poz. 873 t.j. (akt pierwotny: Dz.U. 2023 poz. 1429) | `mod-ustawa-swiadczenie-wspierajace-WZON` | ✅ aktywny |
| Ustawa „Aktywny Rodzic” | Dz.U. 2026 poz. 532 t.j. (akt pierwotny: Dz.U. 2024 poz. 858) | `mod-ustawa-aktywny-rodzic` | ✅ aktywny |
| Ustawa o pomocy społecznej | Dz.U. 2026 poz. 639 t.j. ze zm. | `mod-ustawa-pomoc-spoleczna` | ✅ aktywny; fresh gate kwot |
| Ustawa o ochronie konkurencji i konsumentów — routing pracowniczo-konsumencki | Dz.U. 2025 poz. 1714 t.j. ze zm. | `mod-ustawa-ochrona-konkurencji-konsumentow-UOKiK` | ✅ aktywny / cross-domain |
| Umowa RP–Ukraina o zabezpieczeniu społecznym (Kijów 18.05.2012) + porozumienie administracyjne | Dz.U. 2013 poz. 1373 (w mocy od 1.01.2014) ✅ [VER] RZĄD 1 2026-10-04i; porozumienie administracyjne Dz.U. 2013 poz. 1375; oświadczenie rządowe Dz.U. 2013 poz. 1374; ustawa ratyfikacyjna Dz.U. 2012 poz. 1378 | `mod-umowa-PL-UA-zabezpieczenie-spoleczne` | ✅ NOWY 2026-10-04i (F-231); treść Umowy odczytana ze skanu ELI, porozumienie administracyjne nieodczytane — fresh gate |
| Umowa RP–Japonia o zabezpieczeniu społecznym (Tokio 15.04.2026) | ustawa ratyfikacyjna **Dz.U. 2026 poz. 1326** (ogł. 13.10.2026, w mocy 28.10.2026) ✅ [VER: ELI DU/2026/1326 text.pdf, RZĄD 1, 2026-10-20]; tekst Umowy — druk sejmowy nr 2810 (X kadencja) ✅ [VER: druk sejmowy nr 2810, tekst Umowy, RZĄD 1, 2026-10-20]; ⛔ Umowa nieogłoszona w Dz.U. i nieobowiązująca — wchodzi w życie 1. dnia 3. miesiąca po otrzymaniu późniejszej noty (art. 31) | `mod-umowa-PL-Japonia-zabezpieczenie-spoleczne` | ✅ NOWY 2026-10-20; temporal gate — przed zastosowaniem sprawdź w ELI ogłoszenie Umowy i oświadczenie rządowe |
| Koordynacja zabezpieczenia społecznego w UE — rozp. (WE) 883/2004 i 987/2009, zm. (UE) 2026/2359 | EUR-Lex, wersje skonsolidowane na 1.11.2026; [OD 2028-11-02: 2026/2359] | `mod-UE-koordynacja-zabezpieczenia-883-2004-987-2009` | ✅ aktywny; decyzje Komisji Administracyjnej i TSUE — fresh gate |
| KPA — sprawy administracyjne świadczeń | Dz.U. 2025 poz. 1691 t.j. ze zm. | DR-05 `mod-KPA-current-state-COV.md` + `mod-KPA-postepowanie-administracyjne` | 🔗 routing DR-05 |

### Akty spoza map — uzupełnienie (plan P1, ELI 2026-12-02)

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Uczestnictwo pracowników w spółce po transgranicznym przekształceniu, połączeniu lub podziale | Dz.U. 2023 poz. 1784 (akt pierwotny, w życie 15.09.2023) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-uczestnictwo-pracownikow-spolka-transgraniczna` | 🟢 B; fresh gate |
| Umorzenie należności ZUS powstałych przed 1.01.1999 | Dz.U. 2026 poz. 1476 (akt pierwotny, w życie 2027-05-01; zawiadomienia i oświadczenia od 2026-11-24) ✅ [VER] ELI 2027-01-02 | `mod-SUS-umorzenie-naleznosci-sprzed-1999` | 🟢 B; fresh gate (bieg 30 dni) |
| Asystencja osobista osób z niepełnosprawnościami | Dz.U. 2026 poz. 1556 (akt pierwotny, w życie 10.12.2026, etapy z art. 133) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-asystencja-osobista` | 🟢 B; fresh gate (etapy wejścia w życie) |
| Osoby starsze, koordynacja opieki długoterminowej, bon senioralny | Dz.U. 2026 poz. 986 (akt pierwotny, w życie 7.08.2026); program: Dz.U. 2026 poz. 1277 ✅ [VER] ELI 2026-12-02 | `mod-ustawa-osoby-starsze-opieka-dlugoterminowa-bon-senioralny` | 🟢 B; fresh gate (kryterium dochodowe — M.P.) |
| Kasy zapomogowo-pożyczkowe (KZP) | Dz.U. 2021 poz. 1666 (akt pierwotny, bez zmian) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-kasy-zapomogowo-pozyczkowe` | 🟢 B |
| Sądy pracy i ubezpieczeń społecznych — ustawa z 1985 r. (historyczna) | Dz.U. 1985 poz. 85 (akt pierwotny; 8 nowelizacji do 2003 r.) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-sady-pracy-1985-historyczna` | 🟡 historyczna; wykładnia odesłań |
| Ustawa o pomocy państwa w wychowywaniu dzieci (800 plus) | Dz.U. 2026 poz. 508 t.j. ✅ [VER] ELI 2026-12-19 | `mod-ustawa-swiadczenie-wychowawcze-800plus` | ✅ aktywny; kwalifikatory |
| Ustawa o pomocy osobom uprawnionym do alimentów (fundusz alimentacyjny) | Dz.U. 2026 poz. 79 t.j. ✅ [VER] ELI 2026-12-19 | `mod-ustawa-fundusz-alimentacyjny` | ✅ aktywny; kwalifikatory |
| Ustawa o rodzicielskim świadczeniu uzupełniającym | Dz.U. 2025 poz. 1577 t.j. (zm. po t.j.: 2026/1542 [OD 2027-01-01]) ✅ [VER] ELI 2026-12-19 | `mod-ustawa-rodzicielskie-swiadczenie-uzupelniajace` | ✅ aktywny; kwalifikatory |
| Ustawa o rencie socjalnej | Dz.U. 2026 poz. 377 t.j. ✅ [VER] ELI 2026-12-19 | `mod-ustawa-renta-socjalna` | ✅ aktywny; kwalifikatory |
| Ustawa o Karcie Dużej Rodziny | Dz.U. 2024 poz. 1512 t.j. ✅ [VER] ELI 2026-12-19 | `mod-ustawa-karta-duzej-rodziny` | ✅ aktywny; kwalifikatory |
| Ustawa o emeryturach i rentach z FUS — renta z tytułu niezdolności do pracy, lekarz orzecznik, komisja lekarska, sprzeciw, staż rentowy (art. 12-14, 57-62) | Dz.U. 2026 poz. 1533 t.j. ✅ [VER] ELI 2026-12-19 | `mod-ustawa-FUS-renta-niezdolnosc-do-pracy` | A; renta, niezdolność do pracy, komisja lekarska, sprzeciw |
| Przepisy wprowadzające Kodeks pracy | Dz.U. 1974 poz. 142 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR04` | B; intertemporalne |


## Reguły runtime

- każdy fizyczny moduł DR-04 pozostaje jawnie rejestrowany w tej mapie zgodnie z `check_rejestracja_modulow.py`;
- stan temporalny KP i innych ustaw ustala się na dzień zdarzenia; nieobowiązujące brzmienie nie może być aktywowane w runtime;
- kwoty świadczeń, płace minimalne, składki, limity, okresy i terminy wymagają fresh gate do ELI/ISAP i właściwych obwieszczeń/rozporządzeń;
- `COV` oznacza udokumentowaną strukturę i routing, nie `FULL` artykuł-po-artykule.

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2027-01-02 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2027-01-02 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/1974/142 | — (+10 ogłoszonych przed 2023 r.) | — | 1 |
| DU/1985/85 | — (+8 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2003/1650 | DU/2007/330 (od 2007-06-20), DU/2008/690 (od 2008-07-09), DU/2011/1034 (od 2011-09-06), DU/2021/2088 (od 2021-11-20), DU/2026/927 (od 2027-01-11) | — | 1 |
| DU/2021/1666 | — | — | 1 |
| DU/2023/1784 | — | — | 1 |
| DU/2024/288 | DU/2026/25 (od 2026-01-27), DU/2026/1123 (od 2028-01-01) | — | 1 |
| DU/2024/1135 | — | — | 1 |
| DU/2024/1512 | — | — | 1 |
| DU/2024/1696 | — | — | 1 |
| DU/2024/1712 | DU/2025/321 (od 2025-03-15), DU/2025/368 (od 2025-04-09), DU/2025/620 (od 2025-06-01), DU/2025/769 (od 2026-01-01), DU/2026/160 (od 2026-02-27), DU/2026/473 (od 2026-07-08) | — | 1 |
| DU/2024/1773 | — | — | 2 |
| DU/2025/58 | — | — | 1 |
| DU/2025/236 | — | — | 1 |
| DU/2025/316 | — | — | 1 |
| DU/2025/1459 | DU/2026/160 (od 2026-02-27), DU/2026/26 (od 2027-01-01) | — | 1 |
| DU/2025/1577 | DU/2026/1542 (od 2027-01-01) | — | 1 |
| DU/2025/1644 | DU/2026/26 (od 2027-01-01), DU/2026/1752 (od 2027-09-22) | — | 4 |
| DU/2025/1661 | — | — | 1 |
| DU/2025/1691 | — | — | 3 |
| DU/2025/1714 | DU/2026/1296 (od 2026-11-06) | — | 1 |
| DU/2025/1770 | — | — | 1 |
| DU/2026/79 | — | — | 1 |
| DU/2026/143 | DU/2026/846 (od 2026-06-26) | — | 2 |
| DU/2026/377 | — | — | 1 |
| DU/2026/437 | — | — | 1 |
| DU/2026/468 | DU/2026/473 (od 2026-07-08), DU/2026/830 (od 2026-07-08), DU/2026/1003 (od 2026-10-28), DU/2026/1046 (od 2026-11-05), DU/2026/1296 (od 2026-11-06), DU/2026/1608 (od 2027-01-03) | — | 3 |
| DU/2026/508 | — | — | 1 |
| DU/2026/515 | DU/2026/1744 (od 2027-01-01), DU/2026/1527 (od 2028-01-01) | — | 1 |
| DU/2026/532 | DU/2026/1123 (od 2028-01-01) | — | 1 |
| DU/2026/549 | DU/2026/1340 (od 2026-10-30) | — | 1 |
| DU/2026/590 | — | — | 1 |
| DU/2026/639 | DU/2026/974 (od 2026-08-05), DU/2026/986 (od 2026-08-07) | — | 1 |
| DU/2026/795 | — | — | 1 |
| DU/2026/854 | DU/2026/1752 (od 2027-09-22), DU/2026/1123 (od 2028-01-01) | — | 8 |
| DU/2026/873 | — | — | 1 |
| DU/2026/884 | DU/2026/1556 (od 2026-12-10), DU/2026/1102 (od 2029-01-01) | — | 2 |
| DU/2026/986 | — | — | 1 |
| DU/2026/1195 | — | — | 2 |
| DU/2026/1240 | DU/2026/1542 (od 2027-12-31) | — | 1 |
| DU/2026/1244 | DU/2026/1353 (od 2027-09-27) | — | 1 |
| DU/2026/1245 | — | — | 27 |
| DU/2026/1277 | — | — | 1 |
| DU/2026/1362 | DU/2026/1742 (od 2027-01-18), DU/2026/1733 (od 2027-06-19), DU/2026/1752 (od 2027-09-22) | — | 1 |
| DU/2026/1474 | DU/2026/1556 (od 2026-12-10), DU/2026/1752 (od 2027-09-22), DU/2026/1713 (od 2027-12-17), DU/2026/1605 (od 2028-01-01) | — | 14 |
| DU/2026/1476 | — | — | 1 |
| DU/2026/1484 | DU/2026/1542 (od 2027-01-01) | — | 1 |
| DU/2026/1533 | DU/2026/1713 (od 2027-09-17) | — | 11 |
| DU/2026/1556 | — | — | 1 |
| DU/2026/1575 | DU/2026/1605 (od 2028-01-01), DU/2026/1728 (od 2028-01-01) | — | 1 |
| DU/2026/1603 | — | — | 1 |
<!-- migawka:koniec -->
