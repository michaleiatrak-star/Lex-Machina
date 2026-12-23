# JURYSDYKCJA RW — manifest kluczy `JUR:`

Skille wykonawcze opisują metodę; prawo krajowe wskazują kluczem `JUR:<klucz>`. Ten plik przypisuje kluczom moduły prawa Rwandy.
Nazwy kluczy są te same co w pakiecie polskim (`prawo-polskie-v2/JURYSDYKCJA.md`), treść — wyłącznie rwandyjska.

## DOSTAWCA JURYSDYKCJI

| Pole | Wartość | Znaczenie |
|---|---|---|
| `kraj` | `RW` | kod kraju (ISO 3166-1) |
| `nazwa` | `Rwanda — prawo rwandyjskie` | pozycja na liście „Jurysdykcja” |
| `jezyk` | `en` | język dokumentów; urzędowe: kinyarwanda, angielski, francuski |
| `waluta` | `RWF` | kwoty i opłaty (w aktach: FRW) |
| `dziedziny` | `prawo-rwandyjskie/ROUTING-MAP.md` | skille dziedzinowe (rw-*) |
| `prefiks-dziedzin` | `rw` | prefiks skilli dziedzinowych (`rw-02-…`) |
| `weryfikacja-przepisow` | `rw-amategeko` | teksty Official Gazette z portalu amategeko.gov.rw |
| `hierarchia-zrodel` | `JUR:hierarchia-zrodel` | kolejność źródeł (moduł klucza) |
| `orzecznictwo` | `rw-amategeko` | orzeczenia i Rwanda Law Reports z tego samego portalu |

Pakiet nie ma własnych konektorów MCP ani dostawców rejestrów, anonimizacji, OCR, semantyki i bazy sądów: aplikacja zgłasza ich
brak i nie używa w zamian polskich.

## KLUCZE TREŚCI

| Klucz | Moduł | Zakres |
|---|---|---|
| `JUR:terminy-procesowe` | `prawo-rwandyjskie/krajowe/terminy.md` | terminy procesowe i reguły liczenia |
| `JUR:oplaty-sadowe` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:hierarchia-zrodel` | `prawo-rwandyjskie/krajowe/hierarchia-zrodel.md` | kolejność aktów, język rozstrzygający, wykładnia autentyczna |
| `JUR:zrodla-aktow` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:mapa-dziedzin` | `prawo-rwandyjskie/ROUTING-MAP.md` | dziedziny RW-01…RW-16, tematy, moduły |
| `JUR:stan-prawny` | `prawo-rwandyjskie/krajowe/stan-prawny.md` | wejście w życie, zmiany, przepisy przejściowe, kontrola na datę |
| `JUR:ryzyko-dezaktualizacji` | `prawo-rwandyjskie/krajowe/stan-prawny.md` | wejście w życie, zmiany, przepisy przejściowe, kontrola na datę |
| `JUR:rejestr-zmian-w-czasie` | `prawo-rwandyjskie/krajowe/stan-prawny.md` | wejście w życie, zmiany, przepisy przejściowe, kontrola na datę |
| `JUR:konflikt-dziedzin` | `prawo-rwandyjskie/krajowe/konflikt-dziedzin.md` | sprawy wielowątkowe: procedura i moduły pomocnicze |
| `JUR:umowy-j7-pzp` | `rw-07-zamowienia-publiczne-ppp/modules/mod-zamowienia-odwolania-umowa-wykluczenie.md` | umowa w zamówieniu publicznym |
| `JUR:prawa-obywatelskie-srodki-karne` | `rw-14-prawo-miedzynarodowe-eac-prawa-czlowieka/modules/mod-prawa-czlowieka-nchr.md` | prawa człowieka, środki ochrony |
| `JUR:isap-metryki-aktow` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:legal-registry` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:definicje-interes-wlasny-wylaczenia` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-kpc-rozprawa-wyrok.md` | rozprawa, incydenty, wyłączenie sędziego |
| `JUR:umowy-j5-umowy-wykonawcze` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:definicje-odpowiedzialnosc-szkoda` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-odpowiedzialnosc-wypadki-odszkodowania.md` | szkoda i odszkodowanie |
| `JUR:leksykon-karne` | `rw-03-prawo-karne-postepowanie-wykonanie-kar/modules/mod-kk-czesc-ogolna.md` | zasady odpowiedzialności karnej, zbieg |
| `JUR:umowy-fa-founders-dokumenty-zalozycielskie` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-spolki.md` | spółki: organy, udziały, transakcje |
| `JUR:umowy-j2-nieruchomosci` | `rw-09-ziemia-budownictwo-srodowisko-energia-transport/modules/mod-ziemia.md` | prawa do gruntu, obrót, rejestracja |
| `JUR:niewidomy-prawa-prawne` | `rw-04-prawo-pracy-zabezpieczenie-spoleczne/modules/mod-osoby-z-niepelnosprawnosciami.md` | prawa osób z niepełnosprawnościami |
| `JUR:umowy-j8-b2c` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-konkurencja-ochrona-konsumenta.md` | konsument, klauzule nieuczciwe |
| `JUR:umowy-umowy-o-prace` | `rw-04-prawo-pracy-zabezpieczenie-spoleczne/modules/mod-stosunek-pracy.md` | umowa o pracę, warunki, zakaz konkurencji |
| `JUR:umowy-shared-rodo` | `rw-11-cyfrowe-cyber-dane-ip-media/modules/mod-dane-osobowe.md` | dane osobowe i prywatność |
| `JUR:umowy-j0-routing` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:definicje-podmioty-wlasnosc` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-spolki.md` | spółki: organy, udziały, transakcje |
| `JUR:niepelnosprawnosc-intelektualna-gluchota` | `rw-04-prawo-pracy-zabezpieczenie-spoleczne/modules/mod-osoby-z-niepelnosprawnosciami.md` | prawa osób z niepełnosprawnościami |
| `JUR:interpretacje-urzedowe` | `rw-06-podatki-finanse-publiczne-bankowosc-aml/modules/mod-procedura-podatkowa.md` | procedura podatkowa, interpretacje, odwołanie |
| `JUR:dowody-md3b-walidacja-prawna` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:przesluchanie-prawo-hardgate-witness` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:umowy-zakaz-konkurencji` | `rw-04-prawo-pracy-zabezpieczenie-spoleczne/modules/mod-stosunek-pracy.md` | umowa o pracę, warunki, zakaz konkurencji |
| `JUR:pisma-w3-podmiot-gate` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:pisma-proste-spb-zarzuty` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-kpc-srodki-zaskarzenia.md` | środki zaskarżenia |
| `JUR:dowody-mp10-koszty` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:definicje-praca` | `rw-04-prawo-pracy-zabezpieczenie-spoleczne/modules/mod-stosunek-pracy.md` | umowa o pracę, warunki, zakaz konkurencji |
| `JUR:pisma-proste-sph-inne` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:pisma-proste-spl-skarga-komornik` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-kpc-egzekucja-zabezpieczenie.md` | egzekucja, zajęcie, zabezpieczenie |
| `JUR:pisma-proste-spa-sprzeciw` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-kpc-srodki-zaskarzenia.md` | środki zaskarżenia |
| `JUR:pisma-proste-spp-zgloszenie-pelnomocnika` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:router-pokrycie-dziedzinowe` | `prawo-rwandyjskie/ROUTING-MAP.md` | dziedziny RW-01…RW-16, tematy, moduły |
| `JUR:pisma-proste-m6-oplaty` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:prawo-hardgate-blokada` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:zazalenie-adresat-gate` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-kpc-srodki-zaskarzenia.md` | środki zaskarżenia |
| `JUR:definicje-administracyjne` | `rw-05-prawo-administracyjne-cudzoziemcy-sluzba-publiczna/modules/mod-postepowanie-przed-administracja-skarga.md` | odwołanie i skarga na decyzję |
| `JUR:pisma-oplaty` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:umowy-shared-fm-hardship` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-umowy.md` | zawarcie, wykładnia, wykonanie, naruszenie umowy, środki |
| `JUR:dowody-mp11-rodo-cyber` | `rw-11-cyfrowe-cyber-dane-ip-media/modules/mod-dane-osobowe.md` | dane osobowe i prywatność |
| `JUR:dowody-mx-dziedziny` | `prawo-rwandyjskie/ROUTING-MAP.md` | dziedziny RW-01…RW-16, tematy, moduły |
| `JUR:umowy-j10-ubezpieczenia` | `rw-06-podatki-finanse-publiczne-bankowosc-aml/modules/mod-ubezpieczenia.md` | działalność ubezpieczeniowa |
| `JUR:umowy-ma-transakcje` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-spolki.md` | spółki: organy, udziały, transakcje |
| `JUR:zawiadomienia-krzyzowe` | `rw-15-compliance-governance-audyt/modules/mod-obowiazki-compliance-przedsiebiorcy.md` | obowiązki i zawiadomienia przedsiębiorcy |
| `JUR:osoba-niewidoma-prawa-sad` | `rw-04-prawo-pracy-zabezpieczenie-spoleczne/modules/mod-osoby-z-niepelnosprawnosciami.md` | prawa osób z niepełnosprawnościami |
| `JUR:agent-weryfikator-isap` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:definicje-procedura` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-kpc-wszczecie-pozew-terminy.md` | pozew, doręczenia, konferencja wstępna |
| `JUR:definicje-podatkowe` | `rw-06-podatki-finanse-publiczne-bankowosc-aml/modules/mod-procedura-podatkowa.md` | procedura podatkowa, interpretacje, odwołanie |
| `JUR:umowy-shared-orzecznictwo-umow` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-orzecznictwo-rlr.md` | sądy, sygnatury, waga orzeczeń, weryfikacja |
| `JUR:dowody-mp12-terminy` | `prawo-rwandyjskie/krajowe/terminy.md` | terminy procesowe i reguły liczenia |
| `JUR:pisma-pracodawca-rzeczywisty` | `rw-04-prawo-pracy-zabezpieczenie-spoleczne/modules/mod-stosunek-pracy.md` | umowa o pracę, warunki, zakaz konkurencji |
| `JUR:definicje-budowlane-drogowe` | `rw-09-ziemia-budownictwo-srodowisko-energia-transport/modules/mod-budownictwo-planowanie-mieszkalnictwo.md` | budowa i planowanie |
| `JUR:umowy-shared-abusive-clauses` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-konkurencja-ochrona-konsumenta.md` | konsument, klauzule nieuczciwe |
| `JUR:umowy-b2b-podwykonawcze` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:pisma-proste-spf-spg` | `rw-05-prawo-administracyjne-cudzoziemcy-sluzba-publiczna/modules/mod-dostep-do-informacji-publicznej.md` | wniosek o informację |
| `JUR:pisma-proste-spn-podstawy` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:pisma-proste-spo-podstawy` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:pisma-proste-spk-podstawy` | `rw-05-prawo-administracyjne-cudzoziemcy-sluzba-publiczna/modules/mod-postepowanie-przed-administracja-skarga.md` | odwołanie i skarga na decyzję |
| `JUR:pisma-proste-spc-spd-spe-podstawy` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:pisma-proste-spl-gip-podstawy` | `rw-04-prawo-pracy-zabezpieczenie-spoleczne/modules/mod-bhp-praca-dzieci-kary.md` | inspekcja pracy |
| `JUR:pisma-proste-spm-podatkowa-podstawy` | `rw-06-podatki-finanse-publiczne-bankowosc-aml/modules/mod-procedura-podatkowa.md` | procedura podatkowa, interpretacje, odwołanie |
| `JUR:pisma-proste-spe-ostateczne-podstawy` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:pisma-proste-spi-podstawy` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:umowy-essentialia-regulaminy-i-korporacyjne` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-spolki.md` | spółki: organy, udziały, transakcje |
| `JUR:pisma-prawo` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:pre-w2-verification-gate` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:tryby-procesowe` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:definicje-cywilne-wykladnia` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-umowy.md` | zawarcie, wykładnia, wykonanie, naruszenie umowy, środki |
| `JUR:identyfikacja-strony-umowy` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:stalking-nekanie` | `rw-03-prawo-karne-postepowanie-wykonanie-kar/modules/mod-kk-przeciwko-osobie.md` | groźby, nękanie, przestępstwa przeciwko osobie |
| `JUR:umowy-j21-rodo-archiwizacja-regulaminy` | `rw-11-cyfrowe-cyber-dane-ip-media/modules/mod-dane-osobowe.md` | dane osobowe i prywatność |
| `JUR:umowy-j4-finansowanie` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-zabezpieczenia-hipoteka-zastaw.md` | hipoteka, zastaw, finansowanie |
| `JUR:umowy-j9a-kod-ai` | `rw-11-cyfrowe-cyber-dane-ip-media/modules/mod-prawo-autorskie.md` | prawa autorskie i pokrewne |
| `JUR:umowy-slownik-pojec` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:format-cytowania` | `prawo-rwandyjskie/krajowe/format-cytowania.md` | zapis ustaw, orzeczeń, kwot i nazw organów |
| `JUR:oplaty-cywilne-rodzinne-pracownicze` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:oplaty-zwolnienia-zwrot-alimenty` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:oplaty-koszty-zastepstwa-taksy` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:oplaty-wartosci-powtarzalne` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:oplaty-sprawy-karne` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:oplaty-administracyjne-wieczystoksiegowe-kio` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:oplaty-komornicze-skarbowe-notarialne` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:wymogi-formalne-pism` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:braki-formalne` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:wlasciwosc-sadow` | `rw-12-sadownictwo-prokuratura-zawody-prawnicze/modules/mod-wlasciwosc-sadow.md` | właściwość rzeczowa, miejscowa i instancyjna |
| `JUR:sygnatury-repertoria` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-orzecznictwo-rlr.md` | sądy, sygnatury, waga orzeczeń, weryfikacja |
| `JUR:orzecznictwo-hierarchia` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-orzecznictwo-rlr.md` | sądy, sygnatury, waga orzeczeń, weryfikacja |
| `JUR:portale-branzowe` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:nazewnictwo-stron` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:przesluchanie-swiadkow-procedura` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-dowody.md` | dopuszczalność, ciężar i moc dowodów, świadkowie |
| `JUR:prekluzja-dowodowa` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-dowody.md` | dopuszczalność, ciężar i moc dowodów, świadkowie |
| `JUR:liczenie-terminow` | `prawo-rwandyjskie/krajowe/terminy.md` | terminy procesowe i reguły liczenia |
| `JUR:samorzady-zawodowe-dokumenty` | `rw-12-sadownictwo-prokuratura-zawody-prawnicze/modules/mod-adwokatura.md` | adwokaci: uprawnienia, tajemnica, wynagrodzenie |
| `JUR:standard-modulu-prawa-krajowego` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:kompletnosc-prawa-krajowego` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:weryfikacja-przepisow-kanon` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:weryfikacja-orzeczen-kanon` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-orzecznictwo-rlr.md` | sądy, sygnatury, waga orzeczeń, weryfikacja |
| `JUR:analiza-koszty-terminy` | `prawo-rwandyjskie/krajowe/terminy.md` | terminy procesowe i reguły liczenia |
| `JUR:dowody-md1-moc-dokumentow` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-dowody.md` | dopuszczalność, ciężar i moc dowodów, świadkowie |
| `JUR:dowody-md3a-forma-dokumentu` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-dowody.md` | dopuszczalność, ciężar i moc dowodów, świadkowie |
| `JUR:dowody-mp5-instrumenty-ataku` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-dowody.md` | dopuszczalność, ciężar i moc dowodów, świadkowie |
| `JUR:dowody-lapsus-przepisy` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-dowody.md` | dopuszczalność, ciężar i moc dowodów, świadkowie |
| `JUR:analiza-sadowa-grozba-bezprawna` | `rw-03-prawo-karne-postepowanie-wykonanie-kar/modules/mod-kk-przeciwko-osobie.md` | groźby, nękanie, przestępstwa przeciwko osobie |
| `JUR:analiza-sadowa-tajemnica-komunikowania` | `rw-12-sadownictwo-prokuratura-zawody-prawnicze/modules/mod-adwokatura.md` | adwokaci: uprawnienia, tajemnica, wynagrodzenie |
| `JUR:analiza-sadowa-podwojna-kwalifikacja` | `rw-03-prawo-karne-postepowanie-wykonanie-kar/modules/mod-kk-czesc-ogolna.md` | zasady odpowiedzialności karnej, zbieg |
| `JUR:analiza-sadowa-ciezar-dowodu` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-dowody.md` | dopuszczalność, ciężar i moc dowodów, świadkowie |
| `JUR:pisma-szablony-podstawy` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:pisma-admin-mapa-pism` | `rw-05-prawo-administracyjne-cudzoziemcy-sluzba-publiczna/modules/mod-postepowanie-przed-administracja-skarga.md` | odwołanie i skarga na decyzję |
| `JUR:analizator-przepisow-vacatio-legis` | `prawo-rwandyjskie/krajowe/stan-prawny.md` | wejście w życie, zmiany, przepisy przejściowe, kontrola na datę |
| `JUR:przesluchanie-zakazy-dowodowe` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-dowody.md` | dopuszczalność, ciężar i moc dowodów, świadkowie |
| `JUR:przesluchanie-kontrprzesluchanie-podstawy` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-dowody.md` | dopuszczalność, ciężar i moc dowodów, świadkowie |
| `JUR:przewodnik-walidacja-pisma` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:pisma-proste-spc-spd-spe-klauzula-egzekucja` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-kpc-egzekucja-zabezpieczenie.md` | egzekucja, zajęcie, zabezpieczenie |
| `JUR:pisma-proste-spi-oplata-koszty` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:pisma-proste-spk-oplata-terminy` | `prawo-rwandyjskie/krajowe/oplaty.md` | opłaty sądowe, koszty, zwolnienia |
| `JUR:pisma-proste-spl-gip-tryb` | `rw-04-prawo-pracy-zabezpieczenie-spoleczne/modules/mod-bhp-praca-dzieci-kary.md` | inspekcja pracy |
| `JUR:pisma-proste-spm-podatkowa-tryb` | `rw-06-podatki-finanse-publiczne-bankowosc-aml/modules/mod-procedura-podatkowa.md` | procedura podatkowa, interpretacje, odwołanie |
| `JUR:umowy-j1-najem-przepisy` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:umowy-j22-kc-umowy-nazwane` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:umowy-j9-prawo-autorskie-przepisy` | `rw-11-cyfrowe-cyber-dane-ip-media/modules/mod-prawo-autorskie.md` | prawa autorskie i pokrewne |
| `JUR:umowy-j6-it-przepisy` | `rw-11-cyfrowe-cyber-dane-ip-media/modules/mod-ict-transakcje-elektroniczne.md` | łączność i transakcje elektroniczne |
| `JUR:umowy-j3-agencja-franczyza` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:umowy-economic-kary-odsetki` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:umowy-boilerplate-doreczenia-cesja` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:umowy-doktryna-wizerunek-regulamin` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:umowy-esg-antykorupcja` | `rw-03-prawo-karne-postepowanie-wykonanie-kar/modules/mod-korupcja-mienie-z-przestepstwa.md` | korupcja |
| `JUR:umowy-ius-cogens-katalog` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:umowy-lifecycle-kc` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-umowy.md` | zawarcie, wykładnia, wykonanie, naruszenie umowy, środki |
| `JUR:umowy-legal-design-wymogi` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:umowy-missing-clause-podstawy` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:umowy-ryzyko-kwant-kc-odsetki` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:umowy-wykladnia-podstawy` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-umowy.md` | zawarcie, wykładnia, wykonanie, naruszenie umowy, środki |
| `JUR:umowy-poufnosc-podstawy` | `prawo-rwandyjskie/krajowe/umowy.md` | typy umów, forma, przepisy bezwzględne, klauzule, kary umowne |
| `JUR:umowy-aktualnosc` | `prawo-rwandyjskie/krajowe/stan-prawny.md` | wejście w życie, zmiany, przepisy przejściowe, kontrola na datę |
| `JUR:umowy-zmiany-praca` | `rw-04-prawo-pracy-zabezpieczenie-spoleczne/modules/mod-stosunek-pracy.md` | umowa o pracę, warunki, zakaz konkurencji |
| `JUR:umowy-zmiany-b2b` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-umowy.md` | zawarcie, wykładnia, wykonanie, naruszenie umowy, środki |
| `JUR:umowy-zmiany-b2c-nieruchomosci` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-konkurencja-ochrona-konsumenta.md` | konsument, klauzule nieuczciwe |
| `JUR:umowy-zmiany-it-ip` | `rw-11-cyfrowe-cyber-dane-ip-media/modules/mod-prawo-autorskie.md` | prawa autorskie i pokrewne |
| `JUR:umowy-generator-hr-rodo-podstawy` | `rw-04-prawo-pracy-zabezpieczenie-spoleczne/modules/mod-stosunek-pracy.md` | umowa o pracę, warunki, zakaz konkurencji |
| `JUR:umowy-generator-korporacyjne-podstawy` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-spolki.md` | spółki: organy, udziały, transakcje |
| `JUR:shared-portale-normy-dr02` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:shared-portale-normy-dr05-dr09` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:shared-portale-normy-dr10-dr16` | `prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` | skąd i jak czytać przepisy Rwandy, zapis wyniku |
| `JUR:shared-status-aktow` | `prawo-rwandyjskie/krajowe/stan-prawny.md` | wejście w życie, zmiany, przepisy przejściowe, kontrola na datę |
| `JUR:shared-walidacja-wymogi-kpc` | `prawo-rwandyjskie/krajowe/pisma.md` | wymogi pisma, braki, nazwy stron, tryby, kontrola przed wysłaniem |
| `JUR:shared-negacja-podstawy` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-dowody.md` | dopuszczalność, ciężar i moc dowodów, świadkowie |
| `JUR:shared-atak-dowod-podstawy` | `rw-16-pisma-dowody-orzecznictwo/modules/mod-dowody.md` | dopuszczalność, ciężar i moc dowodów, świadkowie |
| `JUR:shared-graf-przypisanie` | `rw-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-odpowiedzialnosc-wypadki-odszkodowania.md` | szkoda i odszkodowanie |

## Klucze bez odpowiednika

Dotyczą instytucji wyłącznie polskich albo treści, której pakiet nie ma. Napisz, że zakresu brakuje; nie sięgaj do modułu polskiego.

`korekty-eli`, `leksykon-priorytety-p1`, `leksykon-praca-admin-drogowe`, `leksykon-kandydaci-prawa-obywatelskie-sporne`, `leksykon-praktyka-prawnicza`, `leksykon-cywilne-niepelnosprawnosc`, `pisma-proste-spj-interpretacja-zus`, `leksykon-priorytety-p2-bas-v18`, `router-routing-bj-bw`, `leksykon-finanse-nieruchomosci-energetyczne`, `orka-bas-viii-x-kadencja`, `polish-law-completeness-matrix`, `pisma-proste-spm-skd-podstawy`, `pisma-proste-spr-podstawy`, `pisma-proste-m3-odsetki`, `pisma-proste-spe-ostateczne-rekompensata`, `wzory-urzedowe`, `umowy-regulatory-horizon-status`, `audyt-interpretacje-gip`, `shared-kalkulatory-podstawy`, `shared-anomalie-regon`.
