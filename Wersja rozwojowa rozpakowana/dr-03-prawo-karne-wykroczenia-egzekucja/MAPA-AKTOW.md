# DR-03 — Lokalna Mapa Aktów Prawnych

## Prawo karne, wykroczenia, egzekucja

Mapa runtime zawiera wyłącznie bieżące przypisanie **akt / zakres → moduł**. Historia napraw, dawne numery, zamknięte flagi i opisy kolejnych sesji audytowych pozostają poza runtime.

### Kodeks karny i framework karny

**Baza KK:** t.j. Dz.U. 2026 poz. 1342 (obwieszczenie Marszałka Sejmu z 2.10.2026, ogł. 16.10.2026; ELI: „obowiązujący”, po t.j.: Dz.U. 2026 poz. 1466 art. 2 od 21.11.2026 — art. 42 § 1b, 1c, 2, art. 84 § 2; 2026/902 i 988 — „akt objęty tekstem jednolitym”; 2025/1818 i 1872 weszły w życie przed obwieszczeniem i są w treści t.j.). Tekst t.j. udostępniony w ELI 2026-10-20 (text.pdf) — brzmienie czytaj z DU/2026/1342. ✅ [VER] RZĄD 1 2026-10-20 (ELI DU/2026/1342 text.pdf odczytany; porównanie artykułów z DU/2025/383: zmienione wyłącznie przepisy objęte 2025/1818, 1872, 2026/902, 988, m.in. art. 42, 43a, 44b, 69, 115 § 26, 177 § 2a, 178–178d, 217a, 222, 223, 231b, 255b, 269b; art. 278–295 bez zmian).
Poprzedni t.j. Dz.U. 2025 poz. 383 (✅ [VER] RZĄD 1 2026-09-10f) miał cztery nowelizacje po t.j. — Dz.U. 2025 poz. 1818, 1872,
2026 poz. 902, 988. Brzmienie każdego powoływanego artykułu KK czytać u źródła.
**Nowelizacje włączone do t.j. 1342 — daty i przepisy przejściowe** ✅ [VER: ELI DU/2025/1818, DU/2025/1872, DU/2026/902, DU/2026/988 text.pdf, RZĄD 1, 2026-10-20]: 1818 — od 2.01.2026 (KK 217a, 222, 223, 231b; KW 51; KPW 90 § 2a, 96 § 1ag; art. 4: dawny 231b § 2 do czynów wcześniejszych); 1872 — od 29.01.2026, PRD art. 60 ust. 5, 135, 135a i u.k.p. art. 102 od 30.03.2026 (KK 42, 43a, 44b, 69 § 4, 115 § 26, 177 § 2a, 178, 178a § 5 uchylony, 178c, 178d; KW 24 § 1a, 38 § 2, 52aa, 86c, 90, 96; KPK 295 § 1a; KPW 45 § 1, 96 § 1e, 98 § 6; u.w.r.n. art. 7 pkt 8; art. 8: upadek zajęć pojazdów 1–1,5‰); 902 — od 21.07.2026 (KK 269b § 1: „art. 267 § 1–3”); 988 — od 23.08.2026 (KK 255b). Szczegóły i intertemporalność: `mod-PRD-nowe-przestepstwa-drogowe-BRD`, `kwalifikator-karnomaterialny/part-04`.  
**Baza KPK:** Dz.U. 2026 poz. 490 t.j. ✅ [VER] RZĄD 1 2026-09-10f — obwieszczenie Marszałka Sejmu z 27.03.2026.
⛔ KROK 2C: **sześć nowelizacji po tekście jednolitym** — Dz.U. 2026 poz. 421, 638, 760, 882, 901, 1600 (od 18.12.2026); zapowiedź: 1657 (od 01.03.2027).
Brzmienie każdego powoływanego artykułu KPK czytać u źródła; tekst jednolity nie oddaje stanu bieżącego.  
**Baza KKW:** Dz.U. 2026 poz. 1307 t.j. ze zm.

| Zakres | Moduł / routing | Status runtime |
|---|---|---|
| KK — indeks current-state całego kodeksu | `mod-KK-current-state-COV.md` | 🟢 B+/COV |
| KK — moduł główny | `mod-KK-kodeks-karny` | ✅ aktywny |
| KK + KPK — framework ogólny | `mod-KK-KPK-framework-karne` | ✅ aktywny |
| KK + KPK + KKW — framework szczegółowy | `mod-KK-KPK-framework-szczegolowy` | ✅ aktywny |
| Kwalifikacja karnomaterialna | `mod-KK-kwalifikator-karnomaterialny` | ✅ aktywny; fresh gate |
| Czynny żal / samooskarżenie KK-KKS | `mod-czynny-zal-KK-KKS-samooskarzenie` | ✅ aktywny |
| KK art. 10 — nieletni (ustawa o wspieraniu i resocjalizacji nieletnich: demoralizacja, czyn karalny, kurator, młodzieżowy ośrodek wychowawczy, zakład poprawczy) | `mod-KK-art10-odpowiedzialnosc-nieletnich` | ✅ aktywny |
| KK art. 18–22 — formy popełnienia | `mod-KK-art18-22-formy-popelnienia` | ✅ aktywny |
| KK art. 64–65 — recydywa | `mod-KK-art64-recydywa` | ✅ aktywny |
| KK art. 69–84 — zawieszenie / zwolnienie | `mod-KK-art69-84-warunkowe-zawieszenie-zwolnienie` | ✅ aktywny |
| KK art. 101–105 — przedawnienie | `mod-KK-art101-105-przedawnienie-karalnosci` | ✅ aktywny |
| KK art. 127–139 — przeciwko RP | `mod-KK-art127-139-przeciwko-RP` | ✅ aktywny |
| KK art. 148–162 — życie i zdrowie | `mod-KK-art148-162-przeciwko-zyciu-zdrowiu` | ✅ aktywny |
| KK art. 163–172 — bezpieczeństwo powszechne | `mod-KK-art163-172-bezpieczenstwo-powszechne` | ✅ aktywny |
| KK art. 181–188a — środowisko | `mod-KK-art181-188a-przeciwko-srodowisku` | ✅ aktywny |
| KK art. 190a — stalking | `mod-KK-art190a-stalking` + `prawo-polskie-v2/krajowe/shared/STALKING-NEKANIE.md` | ✅ aktywny |
| KK art. 207 — przemoc domowa | `mod-KK-art207-przemoc-domowa` + `mod-KK-przemoc-domowa-szczegolowy` | ✅ aktywny |
| KK art. 212–216 — cześć (pomówienie, zniesławienie, znieważenie, także w internecie; prywatny akt oskarżenia) | `mod-KK-art212-216-przeciwko-czci` | ✅ aktywny |
| KK art. 217a / 222–226 — ochrona funkcjonariusza i osoby interweniującej (także adwokat: Prawo o adwokaturze art. 7 ust. 3, Dz.U. 2026 poz. 1290, od 17.10.2026; radca prawny: art. 12 ust. 1 u.r.p., Dz.U. 2026 poz. 731, od 18.06.2026) | `mod-KK-art222-226-ochrona-funkcjonariusza` | ✅ aktywny |
| KK art. 228–231 — korupcja urzędnicza | `mod-KK-art228-231-korupcja-urzednicza` | ✅ aktywny |
| KK art. 233–244b — wymiar sprawiedliwości | `mod-KK-art233-244b-przeciwko-wymiarowi-sprawiedliwosci` | ✅ aktywny |
| KK art. 250a — korupcja wyborcza | `mod-KK-art250a-korupcja-wyborcza` | ✅ aktywny |
| KK art. 255b — patostreaming | `mod-KK-art255b-patostreaming` | ✅ aktywny; temporal/fresh gate |
| KK art. 263 — broń | `mod-KK-art263-bron-nielegalna` | ✅ aktywny; fresh gate ustaw administracyjnych |
| KK art. 267–269c — cyberprzestępstwa (włamanie na konto, przejęcie konta bankowego, phishing, nieautoryzowana wypłata; art. 287 oszustwo komputerowe) | `mod-KK-art267-269c-cyberprzestepstwa` + `mod-KK-cyberprzestepstwa-szczegolowy` | ✅ aktywny |
| KK art. 270–277d, 310 — fałszerstwa dokumentów, pieniędzy i papierów wartościowych | `mod-KK-art270-310-falszerstwa-dokumentow` | ✅ aktywny |
| KK art. 278–295 — przestępstwa przeciwko mieniu (kradzież, ukradł, kradzież w sklepie, rozbój, przywłaszczenie, oszustwo, oszustwo internetowe (OLX, Allegro, portal ogłoszeniowy), paserstwo; art. 294 kwalifikacje wartościowe, art. 295 naprawienie szkody) | `mod-KK-art278-295-przestepstwa-przeciwko-mieniu` | ✅ NOWY 2026-10-04i; fresh gate (ELI); ⛔ art. 291–293 pokryte TAKŻE przez wiersz paserstwa/prania — wczytaj oba |
| KK art. 291–293, 299 — paserstwo / pranie pieniędzy | `mod-KK-art291-pranie-pieniedzy` | ✅ aktywny; ⛔ art. 291–293 NAKŁADAJĄ SIĘ z wierszem „KK art. 278–295” — pytanie o paserstwo wymaga OBU modułów (ten: pranie pieniędzy i AML; tamten: tryb ścigania, art. 294–295, przedawnienie) |
| KK art. 296 — nadużycie zaufania | `mod-KK-art296-naduzycie-zaufania` | ✅ aktywny |
| KK art. 296a — korupcja prywatna | `mod-KK-art296a-korupcja-sektor-prywatny` | ✅ aktywny |
| KK art. 305 — zmowa przetargowa | `mod-KK-art305-zmowa-przetargowa-karna` | ✅ aktywny |
| Fikcyjna reprezentacja / „słupy” | `mod-KK-slupy-fikcyjna-reprezentacja-spolki` | ✅ aktywny; routing wieloaktowy |
| Podmiana części przy naprawie / oszustwo | `mod-podmiana-czesci-naprawa-oszustwo` | ✅ aktywny |
| Samosąd / lincz / ochrona świadków | `mod-lincz-ochrona-swiadkow-lowcy-pedofili` | ✅ aktywny |
| Tajemnica zawodowa / poufność | `mod-tajemnica-zawodowa-poufnosc` | ✅ aktywny |
| Świadek koronny (ustawa z 25.06.1997, Dz.U. 2016 poz. 1197 t.j.) / „mały świadek koronny” (KK art. 60 § 3–4) | `mod-swiadek-koronny-duzy-maly` | ✅ aktywny; fresh gate |

### Kodeks postępowania karnego

| Zakres | Moduł / routing | Status runtime |
|---|---|---|
| KPK — indeks current-state całego kodeksu | `mod-KPK-current-state-COV.md` | 🟢 B+/COV |
| Tryby ścigania | `mod-KPK-tryby-scigania` | ✅ aktywny |
| Dobrowolne poddanie się karze / konsensualne zakończenie | `mod-dobrowolne-poddanie-sie-karze-KPK` | ✅ aktywny |
| Mediacja karna | `mod-KPK-mediacja-sprawiedliwosc-naprawcza` | ✅ aktywny |
| Środki zapobiegawcze / tymczasowe aresztowanie | `mod-KPK-srodki-zapobiegawcze-tymczasowe-aresztowanie` | ✅ aktywny |
| Poręczenie majątkowe | `mod-poreczenie-majatkowe-kaucja-karna` | ✅ aktywny |
| Podstawy procesowe / dowody biegłych / odwoławcze / postępowania szczególne | `mod-KPK-podstawy-odwolawcze-przeslanki-zarzuty-biegli` | ✅ aktywny; fresh gate |
| Współpraca międzynarodowa karna / ENA / ekstradycja / EPPO | `mod-KPK-wspolpraca-miedzynarodowa-karna` | ✅ aktywny; fresh gate |
| Zażalenie na odmowę wszczęcia i umorzenie / subsydiarny akt oskarżenia / wyrok nakazowy / odszkodowanie za niesłuszne skazanie i areszt | `mod-KPK-zazalenie-umorzenie-subsydiarny-nakazowe-odszkodowanie` | ✅ aktywny; fresh gate |

### Kodeks karny wykonawczy

| Zakres | Moduł / routing | Status runtime |
|---|---|---|
| KKW — indeks current-state całego kodeksu | `mod-KKW-current-state-COV.md` | 🟢 B+/COV |
| KKW — moduł główny; wykonanie kary: dozór elektroniczny (SDE), przerwa w karze, odroczenie wykonania kary, warunkowe przedterminowe zwolnienie | `mod-KKW-kodeks-karny-wykonawczy` | ✅ aktywny |
| KKW — pokrycie pozostałych części | `mod-KKW-uzupelnienie-pokrycia-2026` | 🟡 B/B+ |

### Wykroczenia i KPW

**Baza KW:** Dz.U. 2026 poz. 1372 t.j. (obwieszczenie 2.10.2026, ogł. 21.10.2026, stan 23.09.2026; ujmuje 2025 poz. 1676, 1814, 1818, 1872; zastąpił 2025/734)  
**Baza KPW:** Dz.U. 2026 poz. 1336 t.j. (stan prawny na 27.09.2026, obejmuje nowele 2025/1178, 1661, 1814, 1818, 1872 i 2026/473; brak zmian po t.j. — ELI 2026-10-17)

| Zakres | Moduł / routing | Status runtime |
|---|---|---|
| KW — indeks current-state całego kodeksu | `mod-KW-current-state-COV.md` | 🟢 B+/COV |
| KW — moduł główny | `mod-KW-kodeks-wykroczen` | ✅ aktywny |
| KW — część ogólna | `mod-KW-art1-48-czesc-ogolna` | ✅ aktywny |
| KW art. 49–64 — porządek publiczny | `mod-KW-art49-64-porzadek-publiczny` | ✅ aktywny |
| KW art. 65–69 — instytucje państwowe, samorządowe i społeczne | `mod-KW-art65-69-instytucje` | 🟢 B+/COV zakresu |
| KW art. 70–118 — bezpieczeństwo / osoba / zdrowie | `mod-KW-art70-118-bezpieczenstwo-osoba-zdrowie` | ✅ aktywny |
| KW art. 119–131 — mienie; kradzież lub przywłaszczenie do 800 zł (wykroczenie), ukradł, kradzież w sklepie | `mod-KW-art119-131-przeciwko-mieniu` | ✅ aktywny |
| KW art. 132–166 — pozostałe rozdziały | `mod-KW-art132-166-pozostale-rozdzialy` | ✅ aktywny |
| KPW — indeks wszystkich 12 działów | `mod-KPW-kodeks-postepowania-w-sprawach-o-wykroczenia.md` | 🟢 B+/COV |
| KW + KPW — framework szczegółowy | `mod-KW-KPW-framework-szczegolowy` | ✅ aktywny |
| Grzywny / mandaty / KPA / UPEA / KPW; mandat karny (np. za przekroczenie prędkości), odmowa przyjęcia mandatu | `mod-grzywny-mandaty-szczegolowe` | ✅ aktywny; fresh gate kwot i terminów |

### KKS, narkomania i inne akty karne

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Kodeks karny skarbowy (fikcyjne faktury, puste faktury, uszczuplenie VAT, czynny żal, nieprowadzenie ksiąg, nierzetelne księgi — art. 60–61) | Dz.U. 2025 poz. 633 t.j. ze zm. | `mod-KKS-karny-skarbowy-i-AML` | 🟢 B+/COV |
| Fundusz Pomocy Pokrzywdzonym oraz Pomocy Postpenitencjarnej („Fundusz Sprawiedliwości”) + państwowa kompensata | KKW art. 43 — t.j. Dz.U. 2026 poz. 1307 t.j. ✅ [VER] RZĄD 1 2026-10-09 (ELI, obwieszczenie odczytane) (obejmuje 2025/1423 — art. 43 bez zmian); rozp. MS z 13.09.2017 w sprawie Funduszu — t.j. Dz.U. 2025 poz. 1298 t.j. (brak aktów zmieniających po t.j.); ustawa z 7.07.2005 o państwowej kompensacie — t.j. Dz.U. 2016 poz. 325 t.j. (brak aktów zmieniających po t.j.) ✅ [VER] RZĄD 1 2026-10-04 (ELI `/references` DU/1997/557, DU/2017/1760, DU/2005/1415) | `mod-ustawa-fundusz-pomocy-pokrzywdzonym` | ✅ aktywny; fresh gate aktu wykonawczego |
| Opłaty w sprawach karnych (ustawa z 23.06.1973) | Dz.U. 2023 poz. 123 t.j. (obejmuje zmiany do Dz.U. 2022 poz. 2600; brak aktów zmieniających po t.j.) ✅ [VER] RZĄD 1 2026-10-04 (ELI `/references` DU/1973/152) | `mod-ustawa-oplaty-w-sprawach-karnych` | 🟢 B+/COV |
| Taryfikator mandatów — rozp. PRM z 24.11.2003 w sprawie wysokości grzywien nakładanych w drodze mandatów karnych za wybrane rodzaje wykroczeń | t.j. Dz.U. 2013 poz. 1624 t.j. ze zm. (ostatnia zmiana Dz.U. 2023 poz. 1256; tabela B — Dz.U. 2021 poz. 2484) ✅ [VER] RZĄD 1 2026-10-04 (ELI `/references` DU/2003/2023). ⛔ NIE Dz.U. 2026 poz. 724 (punkty karne) | `mod-grzywny-mandaty-szczegolowe`, `mod-KW-KPW-framework-szczegolowy` | ✅ aktywny; kwoty z odczytu ELI 2026-10-04 |
| AML — routing do KKS / DR-06 | Dz.U. 2025 poz. 644 t.j. ze zm. | `mod-KKS-karny-skarbowy-i-AML` + DR-06 | ✅ aktywny |
| Ustawa o przeciwdziałaniu narkomanii — indeks current-state; posiadanie narkotyków (marihuana, amfetamina, kokaina, mefedron), udzielanie, handel | Dz.U. 2023 poz. 1939 t.j. ze zm., w tym obowiązująca zmiana Dz.U. 2026 poz. 1004 | `mod-narkomania-current-state-COV.md` + `mod-ustawa-narkomania` | 🟢 B+/COV |
| Przymusowe leczenie odwykowe / leczenie uzależnień | właściwe akty alkoholowe i narkotykowe | `mod-przymusowe-leczenie-odwykowe` | ✅ aktywny; fresh gate |
| Odpowiedzialność podmiotów zbiorowych | Dz.U. 2024 poz. 1822 t.j. ze zm. | `mod-ustawa-odpowiedzialnosc-podmiotow-zbiorowych` | ✅ aktywny |
| Nielegalny pobór mediów — kwalifikacja karna / cywilna / sektorowa | właściwe bieżące przepisy KK, Prawa energetycznego i ustaw sektorowych | `mod-nielegalny-pobor-mediow` | ✅ aktywny; fresh gate |
| Komornicy sądowi — routing wykonawczy | aktualna ustawa o komornikach sądowych | DR-12 `mod-ustawa-komornicy-sadowi-zawod` | 🔗 routing DR-12 |
| Krajowy Rejestr Karny (zaświadczenie o niekaralności) | Dz.U. 2024 poz. 276 t.j. (zm. po t.j.: 2026/252 od 2026-04-03, 2026/421 od 2026-04-14, 2026/760 od 2026-06-12, 2025/1235 od 2026-07-12) ✅ [VER] ELI 2026-12-24 | `mod-ustawa-KRK-rejestr-karny` | 🟢 B; fresh gate |

### Ruch drogowy i bezpieczeństwo ruchu

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Prawo o ruchu drogowym / kierujący pojazdami / punkty karne | PRD: Dz.U. 2024 poz. 1251 t.j.; ⛔ KROK 2C nowelizacje po t.j. (✅ [VER] RZĄD 1 2026-10-09 (ELI, daty z przepisów o wejściu w życie); uzupełnione o 2025 poz. 820 art. 4 od 25.07.2025, 1006 art. 2 od 9.08.2025, 1872 art. 4 od 29.01.2026 / pkt 1, 3, 4 od 30.03.2026; ⏳ 2026 poz. 1073 art. 2 od 11.05.2027): Dz.U. 2025 poz. 1676 (03.03.2026, cz. 17.12.2025 i 03.06.2026), 1734 (10.06.2026), 1843 (24.06.2026), Dz.U. 2026 poz. 180 (18.05.2026), 982 (21.09.2026, cz. 23.07 i 06.08.2026), 1466 art. 1 (21.11.2026), 1646 art. 4 (23.12.2026); zapowiedziane: Dz.U. 2026 poz. 875 (01.01.2027). u.k.p.: Dz.U. 2025 poz. 1226 t.j.; po t.j.: Dz.U. 2025 poz. 1676, 1872 art. 6 (od 30.03.2026), Dz.U. 2026 poz. 180, 982, 1466 art. 3 (21.11.2026); ⏳ 2026 poz. 187 art. 140 (od 19.05.2028). Brzmienie każdego powoływanego art. czytać u źródła (ELI) ✅ [VER] 2026-10-06 (ELI `/references` DU/1997/602, DU/2011/151) | `mod-PRD-prawo-jazdy-punkty-karne` | ✅ aktywny; fresh gate |
| Nowe przestępstwa drogowe / BRD — nietrzeźwy lub pijany kierowca, jazda po alkoholu (promile, stan nietrzeźwości), prowadzenie samochodu lub pojazdu, wypadek drogowy, potrącenie, zakaz prowadzenia | właściwe obowiązujące nowelizacje KK/KW/PRD | `mod-PRD-nowe-przestepstwa-drogowe-BRD` | ✅ aktywny; temporal gate |
| Modyfikacje / przeróbki pojazdów | PRD jw. + akty homologacyjne / tachografowe | `mod-przerobki-modyfikacje-pojazdow` | ✅ aktywny; fresh gate |

### Akty spoza map — uzupełnienie (plan P1, ELI 2026-12-02)

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Ustawa o ochronie i pomocy dla pokrzywdzonego i świadka | Dz.U. 2026 poz. 1306 t.j. ✅ [VER] ELI 2026-12-19 | `mod-ustawa-ochrona-pokrzywdzonego-swiadka` | ✅ aktywny; kwalifikatory |
| Przepisy wprowadzające Kodeks postępowania w sprawach o wykroczenia | Dz.U. 2001 poz. 1149 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR03` | B; intertemporalne |
| Przepisy wprowadzające Kodeks karny skarbowy | Dz.U. 1999 poz. 931 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR03` | B; intertemporalne |
| Przepisy wprowadzające Kodeks postępowania karnego | Dz.U. 1997 poz. 556 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR03` | B; intertemporalne |
| Przepisy wprowadzające Kodeks karny | Dz.U. 1997 poz. 554 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR03` | B; intertemporalne |
| przepisy wprowadzające Kodeks wykroczeń | Dz.U. 1971 poz. 115 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR03` | B; intertemporalne |


## Reguły runtime

- każdy fizyczny moduł DR-03 pozostaje jawnie rejestrowany w tej mapie zgodnie z `check_rejestracja_modulow.py`;
- mapy nie przechowują dawnych błędów, wpisów `NAPRAWIONE/ZAMKNIĘTE/NOWY`, opisów sesji ani projektów niewchodzących jeszcze w życie;
- znamiona, sankcje, tryb ścigania, terminy, kwoty, środki zapobiegawcze i przepisy intertemporalne zawsze wymagają fresh gate do ELI/ISAP przed użyciem;
- `COV` oznacza aktualną strukturę/routing, nie `FULL` artykuł-po-artykule.

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2026-12-29 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2026-12-29 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/1971/115 | — (+21 ogłoszonych przed 2023 r.) | — | 1 |
| DU/1997/554 | — (+27 ogłoszonych przed 2023 r.) | — | 1 |
| DU/1997/556 | — (+7 ogłoszonych przed 2023 r.) | — | 1 |
| DU/1999/931 | — (+6 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2001/1149 | — (+2 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2016/325 | — | — | 1 |
| DU/2016/1197 | — | — | 1 |
| DU/2023/123 | — | — | 2 |
| DU/2023/1331 | DU/2026/1746 (od 2026-12-26) | — | 1 |
| DU/2023/1939 | DU/2026/1004 (od 2026-08-27) | — | 2 |
| DU/2023/2151 | DU/2026/875 (od 2027-01-01), DU/2026/1703 (od 2027-06-01) | — | 1 |
| DU/2024/276 | DU/2026/252 (od 2026-04-03), DU/2026/421 (od 2026-04-14), DU/2026/760 (od 2026-06-12), DU/2025/1235 (od 2026-07-12) | — | 1 |
| DU/2024/1251 | DU/2025/820 (od 2025-07-25), DU/2025/1006 (od 2025-08-09), DU/2025/1872 (od 2026-01-29), DU/2025/1676 (od 2026-03-03), DU/2026/180 (od 2026-05-18), DU/2025/1734 (od 2026-06-10), DU/2025/1843 (od 2026-06-24), DU/2026/982 (od 2026-09-21), DU/2026/1466 (od 2026-11-21), DU/2026/1646 (od 2026-12-23), DU/2026/875 (od 2027-01-01), DU/2026/1073 (od 2027-05-11) | — | 1 |
| DU/2024/1822 | DU/2026/516 (od 2026-04-30) | — | 1 |
| DU/2025/566 | DU/2026/1206 (od 2027-01-11) | — | 1 |
| DU/2025/633 | DU/2026/347 (od 2026-03-18), DU/2026/421 (od 2026-04-14), DU/2026/901 (od 2026-07-21), DU/2026/846 (od 2026-10-01), DU/2026/1509 (od 2029-07-01) | — | 16 |
| DU/2025/636 | DU/2025/1366 (od 2025-07-01), DU/2025/718 (od 2026-01-01), DU/2026/421 (od 2026-04-14), DU/2026/646 (od 2026-06-01), DU/2026/760 (od 2026-06-12), DU/2026/821 (od 2026-06-23), DU/2026/815 (od 2026-07-04), DU/2026/1004 (od 2026-08-27), DU/2026/864 (od 2026-10-01), DU/2026/1281 (od 2026-10-31), DU/2026/1123 (od 2028-01-01), DU/2026/187 (od 2028-05-19) | — | 1 |
| DU/2025/889 | DU/2026/815 (od 2026-07-04), DU/2026/982 (od 2026-09-21) | — | 1 |
| DU/2025/1226 | DU/2025/1676 (od 2026-03-03), DU/2026/180 (od 2026-05-18), DU/2025/1872 (od 2026-06-30), DU/2026/982 (od 2026-08-06), DU/2026/1466 (od 2026-11-21), DU/2026/187 (od 2028-05-19) | — | 1 |
| DU/2025/1298 | — | — | 1 |
| DU/2025/1691 | — | — | 1 |
| DU/2026/110 | DU/2026/421 (od 2026-04-14), DU/2026/187 (od 2028-05-19) | — | 1 |
| DU/2026/163 | — | — | 1 |
| DU/2026/490 | DU/2026/421 (od 2026-04-14), DU/2026/638 (od 2026-05-28), DU/2026/760 (od 2026-06-12), DU/2026/882 (od 2026-07-16), DU/2026/901 (od 2026-07-21), DU/2026/1600 (od 2026-12-18), DU/2026/1657 (od 2027-03-01) | — | 42 |
| DU/2026/1245 | — | — | 1 |
| DU/2026/1306 | — | — | 2 |
| DU/2026/1307 | DU/2026/1592 (od 2027-06-03) | — | 12 |
| DU/2026/1311 | — | — | 1 |
| DU/2026/1336 | — | — | 16 |
| DU/2026/1342 | DU/2026/1466 (od 2026-11-21) | — | 76 |
| DU/2026/1372 | DU/2026/1775 (od 2027-01-07) | — | 23 |
<!-- migawka:koniec -->
