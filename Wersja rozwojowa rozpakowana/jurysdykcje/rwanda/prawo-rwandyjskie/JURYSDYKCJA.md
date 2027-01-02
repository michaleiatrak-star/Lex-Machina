# JURYSDYKCJA RW — manifest kluczy `JUR:`

Skille wykonawcze opisują metodę; prawo krajowe wskazują kluczem `JUR:<klucz>`. Ten plik przypisuje kluczom moduły prawa Rwandy.
Nazwy kluczy są te same co w pakiecie polskim (`prawo-polskie-v2/JURYSDYKCJA.md`), treść — wyłącznie rwandyjska.
Pakiet łączy role `prawo-polskie-v2` (fasada, manifest) i `prawo-polskie-moduly-v1` (moduły `krajowe/`) w jednym katalogu, dopóki nie przekroczy 200 plików.

## DOSTAWCA JURYSDYKCJI

| Pole | Wartość | Znaczenie |
|---|---|---|
| `kraj` | `RW` | kod kraju (ISO 3166-1) |
| `nazwa` | `Rwanda — prawo rwandyjskie` | pozycja na liście „Jurysdykcja” |
| `jezyk` | `en` | język dokumentów; urzędowe: kinyarwanda, angielski, francuski |
| `waluta` | `RWF` | kwoty i opłaty (w aktach: FRW) |
| `dziedziny` | `prawo-rwandyjskie/ROUTING-MAP.md` | skille dziedzinowe (rw-*) |
| `prefiks-dziedzin` | `rw` | prefiks skilli dziedzinowych (`rw-02-…`) |
| `siatka-dziedzin` | `dr` | numery dziedzin te same co w pakiecie polskim: aplikacja używa też polskich słów i reguł routingu |
| `siatka-inaczej` | `09: MPZP, miejscowy plan, plan miejscowy, warunki zabudowy, renta planistyczna, odszkodowanie planistyczne, uchwała krajobrazowa, droga powiatowa, droga gminna; 12: egzekucja komornicza` | tematy, które w Rwandzie należą do innej dziedziny niż w Polsce |
| `weryfikacja-przepisow` | `rw-amategeko` | teksty Official Gazette z portalu amategeko.gov.rw |
| `hierarchia-zrodel` | `JUR:hierarchia-zrodel` | kolejność źródeł (moduł klucza) |
| `orzecznictwo` | `rw-amategeko` | orzeczenia i Rwanda Law Reports z tego samego portalu |
| `anonimizacja` | `rw-nazwiska` | nazwiska rwandyjskie, numer dowodu, TIN, telefon, działka (UPI), data urodzenia |
| `ocr` | `rw-skany` | skany aktów i interpretacji czytane przy otwarciu; gubi akcenty francuskie, wynik porównaj z oryginałem |
| `semantyka` | `rw-moduly` | routing do dziedzin rw-* i przepisy dla pytań po polsku, według modułów pakietu |
| `sady` | `rw-ustawa-30-2018` | sądy według sektora i dystryktu, załączniki I–II ustawy nr 30/2018 |

Pakiet nie ma własnych konektorów MCP ani dostawcy rejestrów: aplikacja zgłasza ich
brak i nie używa w zamian polskich. Dane spółki: `krajowe/portale.md`, „Czego szukać u organu”.

## KLUCZE TREŚCI

| Klucz | Moduł | Zakres |
|---|---|---|
| `JUR:terminy-procesowe` | `prawo-rwandyjskie/krajowe/terminy.md` | terminy procesowe i reguły liczenia |
| `JUR:oplaty-sadowe` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:hierarchia-zrodel` | `prawo-rwandyjskie/krajowe/hierarchia-zrodel.md` | kolejność aktów, język rozstrzygający, wykładnia autentyczna |
| `JUR:zrodla-aktow` | `prawo-rwandyjskie/krajowe/portale.md` | urzędy, regulatorzy, rejestry i strony |
| `JUR:mapa-dziedzin` | `prawo-rwandyjskie/ROUTING-MAP.md` | dziedziny RW-01…RW-16, tematy, moduły |
| `JUR:stan-prawny` | `prawo-rwandyjskie/krajowe/stan-prawny.md` | wejście w życie, zmiany, przepisy przejściowe, kontrola na datę |
| `JUR:ryzyko-dezaktualizacji` | `prawo-rwandyjskie/krajowe/umowy-zmiany-prawa.md` | zmiany prawa ważne dla umów, horyzont regulacyjny, ESG i antykorupcja |
| `JUR:rejestr-zmian-w-czasie` | `prawo-rwandyjskie/krajowe/stan-prawny.md` | wejście w życie, zmiany, przepisy przejściowe, kontrola na datę |
| `JUR:konflikt-dziedzin` | `prawo-rwandyjskie/krajowe/konflikt-dziedzin.md` | sprawy wielowątkowe: procedura i moduły pomocnicze |
| `JUR:umowy-j7-pzp` | `rw-07-zamowienia-publiczne-ppp/modules/mod-zamowienia-odwolania-umowa-wykluczenie.md` | umowa w zamówieniu publicznym |
| `JUR:prawa-obywatelskie-srodki-karne` | `prawo-rwandyjskie/krajowe/zawiadomienia-krzyzowe.md` | kogo jeszcze zawiadomić przy jednym zdarzeniu |
| `JUR:isap-metryki-aktow` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:legal-registry` | `prawo-rwandyjskie/INDEKS-AKTOW.md` | wykaz wszystkich aktów portalu |
| `JUR:definicje-interes-wlasny-wylaczenia` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:umowy-j5-umowy-wykonawcze` | `prawo-rwandyjskie/krajowe/umowy-nazwane.md` | umowy nazwane i wykonawcze bez kodeksu cywilnego |
| `JUR:definicje-odpowiedzialnosc-szkoda` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:leksykon-karne` | `prawo-rwandyjskie/krajowe/analiza-kwalifikacja.md` | kwalifikacja czynu, zbieg podstaw, groźba, nękanie, tajemnica zawodowa |
| `JUR:umowy-fa-founders-dokumenty-zalozycielskie` | `prawo-rwandyjskie/krajowe/umowy-korporacyjne-finansowanie.md` | spółka, founders, M&A, pożyczka, kredyt i zabezpieczenia |
| `JUR:umowy-j2-nieruchomosci` | `prawo-rwandyjskie/krajowe/umowy-hr-nieruchomosci.md` | umowa o pracę, zakaz konkurencji, dokumenty HR, najem i sprzedaż nieruchomości |
| `JUR:niewidomy-prawa-prawne` | `rw-04-prawo-pracy-zabezpieczenie-spoleczne/modules/mod-osoby-z-niepelnosprawnosciami.md` | prawa osób z niepełnosprawnościami |
| `JUR:umowy-j8-b2c` | `prawo-rwandyjskie/krajowe/umowy-konsument-regulamin.md` | umowy z konsumentem, regulaminy, klauzule niekorzystne, reklamacja i odstąpienie |
| `JUR:umowy-umowy-o-prace` | `prawo-rwandyjskie/krajowe/umowy-hr-nieruchomosci.md` | umowa o pracę, zakaz konkurencji, dokumenty HR, najem i sprzedaż nieruchomości |
| `JUR:umowy-shared-rodo` | `prawo-rwandyjskie/krajowe/umowy-it-ip-dane.md` | IT, SaaS, prawa autorskie, kod z AI, powierzenie danych, poufność |
| `JUR:umowy-j0-routing` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:definicje-podmioty-wlasnosc` | `prawo-rwandyjskie/krajowe/strony-identyfikacja.md` | oznaczenie stron i organów, numery identyfikacyjne, umocowanie |
| `JUR:niepelnosprawnosc-intelektualna-gluchota` | `rw-04-prawo-pracy-zabezpieczenie-spoleczne/modules/mod-osoby-z-niepelnosprawnosciami.md` | prawa osób z niepełnosprawnościami |
| `JUR:interpretacje-urzedowe` | `prawo-rwandyjskie/krajowe/pisma-administracja.md` | mapa pism do organów, skarga do organu danych, interpretacje urzędowe |
| `JUR:dowody-md3b-walidacja-prawna` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:przesluchanie-prawo-hardgate-witness` | `prawo-rwandyjskie/krajowe/przesluchanie.md` | świadek i strona przed sądem: zakazy, pytania, odmowa, kontrprzesłuchanie |
| `JUR:umowy-zakaz-konkurencji` | `prawo-rwandyjskie/krajowe/umowy-hr-nieruchomosci.md` | umowa o pracę, zakaz konkurencji, dokumenty HR, najem i sprzedaż nieruchomości |
| `JUR:pisma-w3-podmiot-gate` | `prawo-rwandyjskie/krajowe/strony-identyfikacja.md` | oznaczenie stron i organów, numery identyfikacyjne, umocowanie |
| `JUR:pisma-proste-spb-zarzuty` | `prawo-rwandyjskie/krajowe/pisma-srodki-zaskarzenia.md` | sprzeciw, apelacja, adresat środka, odwołanie od decyzji sekretarza |
| `JUR:dowody-mp10-koszty` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:definicje-praca` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:pisma-proste-sph-inne` | `prawo-rwandyjskie/krajowe/pisma-wnioski.md` | wnioski w toku sprawy: odpis, termin, akta, zwolnienie z opłaty, pełnomocnik |
| `JUR:pisma-proste-spl-skarga-komornik` | `prawo-rwandyjskie/krajowe/pisma-egzekucja.md` | klauzula wykonalności, wniosek o egzekucję, skarga na komornika |
| `JUR:pisma-proste-spa-sprzeciw` | `prawo-rwandyjskie/krajowe/pisma-srodki-zaskarzenia.md` | sprzeciw, apelacja, adresat środka, odwołanie od decyzji sekretarza |
| `JUR:pisma-proste-spp-zgloszenie-pelnomocnika` | `prawo-rwandyjskie/krajowe/pisma-wnioski.md` | wnioski w toku sprawy: odpis, termin, akta, zwolnienie z opłaty, pełnomocnik |
| `JUR:router-pokrycie-dziedzinowe` | `prawo-rwandyjskie/ROUTING-MAP.md` | dziedziny RW-01…RW-16, tematy, moduły |
| `JUR:pisma-proste-m6-oplaty` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:prawo-hardgate-blokada` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:zazalenie-adresat-gate` | `prawo-rwandyjskie/krajowe/pisma-srodki-zaskarzenia.md` | sprzeciw, apelacja, adresat środka, odwołanie od decyzji sekretarza |
| `JUR:definicje-administracyjne` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:pisma-oplaty` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:umowy-shared-fm-hardship` | `prawo-rwandyjskie/krajowe/umowy-wykonanie-odpowiedzialnosc.md` | terminy, kara, odsetki, odszkodowanie, siła wyższa, wykładnia |
| `JUR:dowody-mp11-rodo-cyber` | `prawo-rwandyjskie/krajowe/umowy-it-ip-dane.md` | IT, SaaS, prawa autorskie, kod z AI, powierzenie danych, poufność |
| `JUR:dowody-mx-dziedziny` | `prawo-rwandyjskie/ROUTING-MAP.md` | dziedziny RW-01…RW-16, tematy, moduły |
| `JUR:umowy-j10-ubezpieczenia` | `prawo-rwandyjskie/krajowe/umowy-nazwane.md` | umowy nazwane i wykonawcze bez kodeksu cywilnego |
| `JUR:umowy-ma-transakcje` | `prawo-rwandyjskie/krajowe/umowy-korporacyjne-finansowanie.md` | spółka, founders, M&A, pożyczka, kredyt i zabezpieczenia |
| `JUR:zawiadomienia-krzyzowe` | `prawo-rwandyjskie/krajowe/zawiadomienia-krzyzowe.md` | kogo jeszcze zawiadomić przy jednym zdarzeniu |
| `JUR:osoba-niewidoma-prawa-sad` | `prawo-rwandyjskie/krajowe/przesluchanie.md` | świadek i strona przed sądem: zakazy, pytania, odmowa, kontrprzesłuchanie |
| `JUR:agent-weryfikator-isap` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:definicje-procedura` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:definicje-podatkowe` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:umowy-shared-orzecznictwo-umow` | `prawo-rwandyjskie/krajowe/orzecznictwo.md` | szukanie, weryfikacja i hierarchia orzeczeń |
| `JUR:dowody-mp12-terminy` | `prawo-rwandyjskie/krajowe/terminy.md` | terminy procesowe i reguły liczenia |
| `JUR:pisma-pracodawca-rzeczywisty` | `prawo-rwandyjskie/krajowe/umowy-hr-nieruchomosci.md` | umowa o pracę, zakaz konkurencji, dokumenty HR, najem i sprzedaż nieruchomości |
| `JUR:definicje-budowlane-drogowe` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:umowy-shared-abusive-clauses` | `prawo-rwandyjskie/krajowe/umowy-konsument-regulamin.md` | umowy z konsumentem, regulaminy, klauzule niekorzystne, reklamacja i odstąpienie |
| `JUR:umowy-b2b-podwykonawcze` | `prawo-rwandyjskie/krajowe/umowy-nazwane.md` | umowy nazwane i wykonawcze bez kodeksu cywilnego |
| `JUR:pisma-proste-spf-spg` | `prawo-rwandyjskie/krajowe/pisma-wnioski.md` | wnioski w toku sprawy: odpis, termin, akta, zwolnienie z opłaty, pełnomocnik |
| `JUR:pisma-proste-spn-podstawy` | `prawo-rwandyjskie/krajowe/pisma-wezwania-ugoda.md` | wezwanie do zapłaty, ugoda, wypowiedzenie umowy |
| `JUR:pisma-proste-spo-podstawy` | `prawo-rwandyjskie/krajowe/umowy-konsument-regulamin.md` | umowy z konsumentem, regulaminy, klauzule niekorzystne, reklamacja i odstąpienie |
| `JUR:pisma-proste-spk-podstawy` | `prawo-rwandyjskie/krajowe/pisma-administracja.md` | mapa pism do organów, skarga do organu danych, interpretacje urzędowe |
| `JUR:pisma-proste-spc-spd-spe-podstawy` | `prawo-rwandyjskie/krajowe/pisma-egzekucja.md` | klauzula wykonalności, wniosek o egzekucję, skarga na komornika |
| `JUR:pisma-proste-spl-gip-podstawy` | `prawo-rwandyjskie/krajowe/pisma-administracja.md` | mapa pism do organów, skarga do organu danych, interpretacje urzędowe |
| `JUR:pisma-proste-spm-podatkowa-podstawy` | `prawo-rwandyjskie/krajowe/pisma-administracja.md` | mapa pism do organów, skarga do organu danych, interpretacje urzędowe |
| `JUR:pisma-proste-spe-ostateczne-podstawy` | `prawo-rwandyjskie/krajowe/pisma-wezwania-ugoda.md` | wezwanie do zapłaty, ugoda, wypowiedzenie umowy |
| `JUR:pisma-proste-spi-podstawy` | `prawo-rwandyjskie/krajowe/pisma-wezwania-ugoda.md` | wezwanie do zapłaty, ugoda, wypowiedzenie umowy |
| `JUR:umowy-essentialia-regulaminy-i-korporacyjne` | `prawo-rwandyjskie/krajowe/umowy-konsument-regulamin.md` | umowy z konsumentem, regulaminy, klauzule niekorzystne, reklamacja i odstąpienie |
| `JUR:umowy-atak-na-regulamin-podstawy` | `prawo-rwandyjskie/krajowe/umowy-konsument-regulamin.md` | umowy z konsumentem, regulaminy, klauzule niekorzystne, reklamacja i odstąpienie |
| `JUR:pisma-prawo` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:pre-w2-verification-gate` | `prawo-rwandyjskie/krajowe/strony-identyfikacja.md` | oznaczenie stron i organów, numery identyfikacyjne, umocowanie |
| `JUR:tryby-procesowe` | `prawo-rwandyjskie/krajowe/pisma-wnioski.md` | wnioski w toku sprawy: odpis, termin, akta, zwolnienie z opłaty, pełnomocnik |
| `JUR:definicje-cywilne-wykladnia` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:identyfikacja-strony-umowy` | `prawo-rwandyjskie/krajowe/strony-identyfikacja.md` | oznaczenie stron i organów, numery identyfikacyjne, umocowanie |
| `JUR:stalking-nekanie` | `prawo-rwandyjskie/krajowe/analiza-kwalifikacja.md` | kwalifikacja czynu, zbieg podstaw, groźba, nękanie, tajemnica zawodowa |
| `JUR:umowy-j21-rodo-archiwizacja-regulaminy` | `prawo-rwandyjskie/krajowe/umowy-it-ip-dane.md` | IT, SaaS, prawa autorskie, kod z AI, powierzenie danych, poufność |
| `JUR:umowy-j4-finansowanie` | `prawo-rwandyjskie/krajowe/umowy-korporacyjne-finansowanie.md` | spółka, founders, M&A, pożyczka, kredyt i zabezpieczenia |
| `JUR:umowy-j9a-kod-ai` | `prawo-rwandyjskie/krajowe/umowy-it-ip-dane.md` | IT, SaaS, prawa autorskie, kod z AI, powierzenie danych, poufność |
| `JUR:umowy-slownik-pojec` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:format-cytowania` | `prawo-rwandyjskie/krajowe/format-cytowania.md` | zapis ustaw, orzeczeń, kwot i nazw organów |
| `JUR:oplaty-cywilne-rodzinne-pracownicze` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:oplaty-zwolnienia-zwrot-alimenty` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:oplaty-koszty-zastepstwa-taksy` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:oplaty-wartosci-powtarzalne` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:oplaty-sprawy-karne` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:oplaty-administracyjne-wieczystoksiegowe-kio` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:oplaty-komornicze-skarbowe-notarialne` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:wymogi-formalne-dokumentow` | `prawo-rwandyjskie/krajowe/umowy.md` | forma, elementy, umocowanie: kontrola przed redakcją |
| `JUR:wymogi-formalne-pism` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:braki-formalne` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:wlasciwosc-sadow` | `rw-12-sadownictwo-prokuratura-zawody-prawnicze/modules/mod-wlasciwosc-sadow.md` | właściwość rzeczowa, miejscowa i instancyjna |
| `JUR:sygnatury-repertoria` | `prawo-rwandyjskie/krajowe/orzecznictwo.md` | szukanie, weryfikacja i hierarchia orzeczeń |
| `JUR:orzecznictwo-hierarchia` | `prawo-rwandyjskie/krajowe/orzecznictwo.md` | szukanie, weryfikacja i hierarchia orzeczeń |
| `JUR:portale-branzowe` | `prawo-rwandyjskie/krajowe/portale.md` | urzędy, regulatorzy, rejestry i strony |
| `JUR:nazewnictwo-stron` | `prawo-rwandyjskie/krajowe/strony-identyfikacja.md` | oznaczenie stron i organów, numery identyfikacyjne, umocowanie |
| `JUR:przesluchanie-swiadkow-procedura` | `prawo-rwandyjskie/krajowe/przesluchanie.md` | świadek i strona przed sądem: zakazy, pytania, odmowa, kontrprzesłuchanie |
| `JUR:prekluzja-dowodowa` | `prawo-rwandyjskie/krajowe/pisma-szablony.md` | szkielety pism do sądu i wzory urzędowe |
| `JUR:liczenie-terminow` | `prawo-rwandyjskie/krajowe/terminy.md` | terminy procesowe i reguły liczenia |
| `JUR:samorzady-zawodowe-dokumenty` | `prawo-rwandyjskie/krajowe/zawiadomienia-krzyzowe.md` | kogo jeszcze zawiadomić przy jednym zdarzeniu |
| `JUR:standard-modulu-prawa-krajowego` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:kompletnosc-prawa-krajowego` | `prawo-rwandyjskie/INDEKS-AKTOW.md` | wykaz wszystkich aktów portalu |
| `JUR:weryfikacja-przepisow-kanon` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:weryfikacja-orzeczen-kanon` | `prawo-rwandyjskie/krajowe/orzecznictwo.md` | szukanie, weryfikacja i hierarchia orzeczeń |
| `JUR:analiza-koszty-terminy` | `prawo-rwandyjskie/krajowe/terminy.md` | terminy procesowe i reguły liczenia |
| `JUR:dowody-md1-moc-dokumentow` | `prawo-rwandyjskie/krajowe/dowody-moc-i-ocena.md` | moc dokumentu, forma, ciężar dowodu, atak na dowód, nagrania |
| `JUR:dowody-md3a-forma-dokumentu` | `prawo-rwandyjskie/krajowe/dowody-moc-i-ocena.md` | moc dokumentu, forma, ciężar dowodu, atak na dowód, nagrania |
| `JUR:dowody-mp5-instrumenty-ataku` | `prawo-rwandyjskie/krajowe/dowody-moc-i-ocena.md` | moc dokumentu, forma, ciężar dowodu, atak na dowód, nagrania |
| `JUR:dowody-lapsus-przepisy` | `prawo-rwandyjskie/krajowe/dowody-moc-i-ocena.md` | moc dokumentu, forma, ciężar dowodu, atak na dowód, nagrania |
| `JUR:analiza-sadowa-grozba-bezprawna` | `prawo-rwandyjskie/krajowe/analiza-kwalifikacja.md` | kwalifikacja czynu, zbieg podstaw, groźba, nękanie, tajemnica zawodowa |
| `JUR:analiza-sadowa-tajemnica-komunikowania` | `prawo-rwandyjskie/krajowe/analiza-kwalifikacja.md` | kwalifikacja czynu, zbieg podstaw, groźba, nękanie, tajemnica zawodowa |
| `JUR:analiza-sadowa-podwojna-kwalifikacja` | `prawo-rwandyjskie/krajowe/analiza-kwalifikacja.md` | kwalifikacja czynu, zbieg podstaw, groźba, nękanie, tajemnica zawodowa |
| `JUR:analiza-sadowa-ciezar-dowodu` | `prawo-rwandyjskie/krajowe/dowody-moc-i-ocena.md` | moc dokumentu, forma, ciężar dowodu, atak na dowód, nagrania |
| `JUR:pisma-szablony-podstawy` | `prawo-rwandyjskie/krajowe/pisma-szablony.md` | szkielety pism do sądu i wzory urzędowe |
| `JUR:pisma-admin-mapa-pism` | `prawo-rwandyjskie/krajowe/pisma-administracja.md` | mapa pism do organów, skarga do organu danych, interpretacje urzędowe |
| `JUR:analizator-przepisow-vacatio-legis` | `prawo-rwandyjskie/krajowe/stan-prawny.md` | wejście w życie, zmiany, przepisy przejściowe, kontrola na datę |
| `JUR:przesluchanie-zakazy-dowodowe` | `prawo-rwandyjskie/krajowe/przesluchanie.md` | świadek i strona przed sądem: zakazy, pytania, odmowa, kontrprzesłuchanie |
| `JUR:przesluchanie-kontrprzesluchanie-podstawy` | `prawo-rwandyjskie/krajowe/przesluchanie.md` | świadek i strona przed sądem: zakazy, pytania, odmowa, kontrprzesłuchanie |
| `JUR:przewodnik-walidacja-pisma` | `prawo-rwandyjskie/krajowe/pisma-wezwania-ugoda.md` | wezwanie do zapłaty, ugoda, wypowiedzenie umowy |
| `JUR:pisma-proste-spc-spd-spe-klauzula-egzekucja` | `prawo-rwandyjskie/krajowe/pisma-egzekucja.md` | klauzula wykonalności, wniosek o egzekucję, skarga na komornika |
| `JUR:pisma-proste-spi-oplata-koszty` | `prawo-rwandyjskie/krajowe/pisma-wezwania-ugoda.md` | wezwanie do zapłaty, ugoda, wypowiedzenie umowy |
| `JUR:pisma-proste-spk-oplata-terminy` | `prawo-rwandyjskie/krajowe/pisma-administracja.md` | mapa pism do organów, skarga do organu danych, interpretacje urzędowe |
| `JUR:pisma-proste-spl-gip-tryb` | `prawo-rwandyjskie/krajowe/pisma-administracja.md` | mapa pism do organów, skarga do organu danych, interpretacje urzędowe |
| `JUR:pisma-proste-spm-podatkowa-tryb` | `prawo-rwandyjskie/krajowe/pisma-administracja.md` | mapa pism do organów, skarga do organu danych, interpretacje urzędowe |
| `JUR:umowy-j1-najem-przepisy` | `prawo-rwandyjskie/krajowe/umowy-hr-nieruchomosci.md` | umowa o pracę, zakaz konkurencji, dokumenty HR, najem i sprzedaż nieruchomości |
| `JUR:umowy-j22-kc-umowy-nazwane` | `prawo-rwandyjskie/krajowe/umowy-nazwane.md` | umowy nazwane i wykonawcze bez kodeksu cywilnego |
| `JUR:umowy-j9-prawo-autorskie-przepisy` | `prawo-rwandyjskie/krajowe/umowy-it-ip-dane.md` | IT, SaaS, prawa autorskie, kod z AI, powierzenie danych, poufność |
| `JUR:umowy-j6-it-przepisy` | `prawo-rwandyjskie/krajowe/umowy-it-ip-dane.md` | IT, SaaS, prawa autorskie, kod z AI, powierzenie danych, poufność |
| `JUR:umowy-j3-agencja-franczyza` | `prawo-rwandyjskie/krajowe/umowy-nazwane.md` | umowy nazwane i wykonawcze bez kodeksu cywilnego |
| `JUR:umowy-economic-kary-odsetki` | `prawo-rwandyjskie/krajowe/umowy-wykonanie-odpowiedzialnosc.md` | terminy, kara, odsetki, odszkodowanie, siła wyższa, wykładnia |
| `JUR:umowy-boilerplate-doreczenia-cesja` | `prawo-rwandyjskie/krajowe/umowy-klauzule.md` | granice swobody, klauzule stałe, kontrola braków |
| `JUR:umowy-doktryna-wizerunek-regulamin` | `prawo-rwandyjskie/krajowe/umowy-klauzule.md` | granice swobody, klauzule stałe, kontrola braków |
| `JUR:umowy-esg-antykorupcja` | `prawo-rwandyjskie/krajowe/umowy-zmiany-prawa.md` | zmiany prawa ważne dla umów, horyzont regulacyjny, ESG i antykorupcja |
| `JUR:umowy-ius-cogens-katalog` | `prawo-rwandyjskie/krajowe/umowy-klauzule.md` | granice swobody, klauzule stałe, kontrola braków |
| `JUR:umowy-lifecycle-kc` | `prawo-rwandyjskie/krajowe/umowy-wykonanie-odpowiedzialnosc.md` | terminy, kara, odsetki, odszkodowanie, siła wyższa, wykładnia |
| `JUR:umowy-legal-design-wymogi` | `prawo-rwandyjskie/krajowe/umowy-klauzule.md` | granice swobody, klauzule stałe, kontrola braków |
| `JUR:umowy-missing-clause-podstawy` | `prawo-rwandyjskie/krajowe/umowy-klauzule.md` | granice swobody, klauzule stałe, kontrola braków |
| `JUR:umowy-ryzyko-kwant-kc-odsetki` | `prawo-rwandyjskie/krajowe/umowy-wykonanie-odpowiedzialnosc.md` | terminy, kara, odsetki, odszkodowanie, siła wyższa, wykładnia |
| `JUR:umowy-wykladnia-podstawy` | `prawo-rwandyjskie/krajowe/umowy-wykonanie-odpowiedzialnosc.md` | terminy, kara, odsetki, odszkodowanie, siła wyższa, wykładnia |
| `JUR:umowy-poufnosc-podstawy` | `prawo-rwandyjskie/krajowe/umowy-it-ip-dane.md` | IT, SaaS, prawa autorskie, kod z AI, powierzenie danych, poufność |
| `JUR:umowy-aktualnosc` | `prawo-rwandyjskie/krajowe/umowy-zmiany-prawa.md` | zmiany prawa ważne dla umów, horyzont regulacyjny, ESG i antykorupcja |
| `JUR:umowy-zmiany-praca` | `prawo-rwandyjskie/krajowe/umowy-hr-nieruchomosci.md` | umowa o pracę, zakaz konkurencji, dokumenty HR, najem i sprzedaż nieruchomości |
| `JUR:umowy-zmiany-b2b` | `prawo-rwandyjskie/krajowe/umowy-zmiany-prawa.md` | zmiany prawa ważne dla umów, horyzont regulacyjny, ESG i antykorupcja |
| `JUR:umowy-zmiany-b2c-nieruchomosci` | `prawo-rwandyjskie/krajowe/umowy-konsument-regulamin.md` | umowy z konsumentem, regulaminy, klauzule niekorzystne, reklamacja i odstąpienie |
| `JUR:umowy-zmiany-it-ip` | `prawo-rwandyjskie/krajowe/umowy-it-ip-dane.md` | IT, SaaS, prawa autorskie, kod z AI, powierzenie danych, poufność |
| `JUR:umowy-generator-hr-rodo-podstawy` | `prawo-rwandyjskie/krajowe/umowy-hr-nieruchomosci.md` | umowa o pracę, zakaz konkurencji, dokumenty HR, najem i sprzedaż nieruchomości |
| `JUR:umowy-generator-korporacyjne-podstawy` | `prawo-rwandyjskie/krajowe/umowy-korporacyjne-finansowanie.md` | spółka, founders, M&A, pożyczka, kredyt i zabezpieczenia |
| `JUR:shared-portale-normy-dr02` | `prawo-rwandyjskie/krajowe/portale.md` | urzędy, regulatorzy, rejestry i strony |
| `JUR:shared-portale-normy-dr05-dr09` | `prawo-rwandyjskie/krajowe/portale.md` | urzędy, regulatorzy, rejestry i strony |
| `JUR:shared-portale-normy-dr10-dr16` | `prawo-rwandyjskie/krajowe/portale.md` | urzędy, regulatorzy, rejestry i strony |
| `JUR:shared-status-aktow` | `prawo-rwandyjskie/krajowe/stan-prawny.md` | ustalenie stanu prawnego na datę |
| `JUR:shared-walidacja-wymogi-kpc` | `prawo-rwandyjskie/krajowe/pisma-szablony.md` | szkielety pism do sądu i wzory urzędowe |
| `JUR:shared-negacja-podstawy` | `prawo-rwandyjskie/krajowe/dowody-moc-i-ocena.md` | moc dokumentu, forma, ciężar dowodu, atak na dowód, nagrania |
| `JUR:shared-atak-dowod-podstawy` | `prawo-rwandyjskie/krajowe/dowody-moc-i-ocena.md` | moc dokumentu, forma, ciężar dowodu, atak na dowód, nagrania |
| `JUR:shared-graf-przypisanie` | `prawo-rwandyjskie/krajowe/dowody-moc-i-ocena.md` | moc dokumentu, forma, ciężar dowodu, atak na dowód, nagrania |
| `JUR:leksykon-praktyka-prawnicza` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:leksykon-cywilne-niepelnosprawnosc` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:leksykon-praca-admin-drogowe` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:leksykon-finanse-nieruchomosci-energetyczne` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:leksykon-kandydaci-prawa-obywatelskie-sporne` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:leksykon-priorytety-p1` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:leksykon-priorytety-p2-bas-v18` | `prawo-rwandyjskie/krajowe/definicje.md` | pojęcia prawa Rwandy i mylące odpowiedniki |
| `JUR:shared-kalkulatory-podstawy` | `prawo-rwandyjskie/krajowe/kalkulatory.md` | obliczenia: terminy, odsetki, opłaty, odprawy, koszty odzyskiwania |
| `JUR:pisma-proste-m3-odsetki` | `prawo-rwandyjskie/krajowe/umowy-wykonanie-odpowiedzialnosc.md` | terminy, kara, odsetki, odszkodowanie, siła wyższa, wykładnia |
| `JUR:pisma-proste-spe-ostateczne-rekompensata` | `prawo-rwandyjskie/krajowe/pisma-wezwania-ugoda.md` | wezwanie do zapłaty, ugoda, wypowiedzenie umowy |
| `JUR:pisma-proste-spj-interpretacja-zus` | `prawo-rwandyjskie/krajowe/pisma-administracja.md` | mapa pism do organów, skarga do organu danych, interpretacje urzędowe |
| `JUR:audyt-interpretacje-gip` | `prawo-rwandyjskie/krajowe/pisma-administracja.md` | mapa pism do organów, skarga do organu danych, interpretacje urzędowe |
| `JUR:wzory-urzedowe` | `prawo-rwandyjskie/krajowe/pisma-szablony.md` | szkielety pism do sądu i wzory urzędowe |
| `JUR:shared-anomalie-regon` | `prawo-rwandyjskie/krajowe/strony-identyfikacja.md` | oznaczenie stron i organów, numery identyfikacyjne, umocowanie |
| `JUR:pisma-proste-spr-podstawy` | `prawo-rwandyjskie/krajowe/umowy-konsument-regulamin.md` | umowy z konsumentem, regulaminy, klauzule niekorzystne, reklamacja i odstąpienie |
| `JUR:pisma-proste-spm-skd-podstawy` | `prawo-rwandyjskie/krajowe/umowy-konsument-regulamin.md` | umowy z konsumentem, regulaminy, klauzule niekorzystne, reklamacja i odstąpienie |
| `JUR:umowy-regulatory-horizon-status` | `prawo-rwandyjskie/krajowe/umowy-zmiany-prawa.md` | zmiany prawa ważne dla umów, horyzont regulacyjny, ESG i antykorupcja |
| `JUR:polish-law-completeness-matrix` | `prawo-rwandyjskie/INDEKS-AKTOW.md` | wykaz wszystkich aktów portalu |
| `JUR:router-routing-bj-bw` | `prawo-rwandyjskie/ROUTING-MAP.md` | temat → ustawa → moduł, organy i zawody |
| `JUR:orka-bas-viii-x-kadencja` | `rw-01-ustroj-konstytucyjny-i-zrodla-prawa/modules/mod-parlament-proces-ustawodawczy.md` | Parlament i proces ustawodawczy |
| `JUR:kwalifikator-karny` | `rw-03-prawo-karne-postepowanie-wykonanie-kar/modules/mod-KK-kwalifikator-karnomaterialny.md` | kwalifikator karnomaterialny: drzewa decyzyjne, kary, linia obrony, test P1–P5 |
| `JUR:pisma-zadania-uboczne` | `prawo-rwandyjskie/krajowe/pisma-zadania-uboczne.md` | odsetki, koszty i wnioski w pozwie o zapłatę; lista do ET-2K |
| `JUR:kontroler-kompletnosci` | `prawo-rwandyjskie/krajowe/kontroler-kompletnosci.md` | kontrola kompletności odpowiedzi z prawa Rwandy |

## Klucze bez odpowiednika

`korekty-eli` — dotyczy wyłącznie błędów polskiego API ELI. Napisz, że zakresu brakuje; nie sięgaj do modułu polskiego.

Klucz o polskiej nazwie instytucji (np. `pisma-proste-spm-skd-podstawy`) prowadzi do rwandyjskiego modułu, który podaje najbliższy
odpowiednik albo mówi wprost, że go nie ma.
