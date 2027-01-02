# DR-09 — Lokalna Mapa Aktów Prawnych

## Budownictwo, środowisko, energia, transport

Mapa runtime zawiera wyłącznie bieżące przypisanie **akt / zakres → moduł**. Historia korekt, dawne błędy numerów, zamknięte flagi i opisy sesji audytowych pozostają poza runtime.

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Prawo ochrony środowiska (POŚ) | Dz.U. 2026 poz. 1453 t.j. (ELI 2026-11-11; ⏳ 2026/176 art. 421d od 18.02.2027) | `mod-POS-prawo-ochrony-srodowiska` | ✅ aktywny; fresh gate |
| POŚ / OOŚ / Natura 2000 — workflow szczegółowy | POŚ jw. + UOOŚiS Dz.U. 2026 poz. 670 t.j. ze zm. + ustawa o ochronie przyrody Dz.U. 2026 poz. 1315 t.j. (ogł. 9.10.2026; po t.j.: 2026/1556 od 2026-12-10, 2026/1686 od 2028-01-01) | `mod-POS-prawo-ochrony-srodowiska-szczegoly` | ✅ aktywny; fresh gate |
| Ustawa o zapobieganiu szkodom w środowisku i ich naprawie | Dz.U. 2020 poz. 2187 t.j. ze zm. | `mod-POS-prawo-ochrony-srodowiska` | ✅ aktywny; fresh gate |
| Prawo budowlane | Dz.U. 2026 poz. 524 t.j. ze zm. (po t.j.: 2026/605, 2026/646, **2026/1161** — w mocy 2.10.2026, rozdz. 10a od 2.09.2026) ✅ [VER] RZĄD 1 2026-10-04; ⏳ **2026/1347** art. 3 — nowy art. 9a (art. 9 nie stosuje się do gazociągu bezpośredniego biogazu, biogazu rolniczego lub biometanu) od 17.10.2027 ✅ [VER] RZĄD 1 2026-10-20 (ELI DU/2026/1347 i 1348: metadane, `references`, 1347 text.pdf art. 1–6 i 41) | `mod-PrBud-prawo-budowlane` | ✅ aktywny; temporal gate |
| Prawo budowlane — pozostałe części | Prawo budowlane — Dz.U. 2026 poz. 524 t.j. ze zm. | `mod-PrBud-uzupelnienie-pokrycia-2026` | 🟡 B+ |
| Prawo budowlane — zmiana użytkowania / małe obiekty / ograniczenia | Prawo budowlane — Dz.U. 2026 poz. 524 t.j. ze zm. + właściwe akty wykonawcze | `mod-PrBud-patodeweloperka-uzytkowanie-male-obiekty-ograniczenia` | ✅ aktywny; fresh gate |
| Warunki techniczne budynków (art. 7 ust. 2 pkt 1 PrBud) — reżim przejściowy | ⛔ rozp. MI z 12.04.2002 (Dz.U. 2002 nr 75 poz. 690; t.j. 2022 poz. 1225 ze zm.) — NIE OBOWIĄZUJE od 20.09.2026 (art. 66 ustawy o zapewnianiu dostępności, t.j. Dz.U. 2024 poz. 1411 t.j. — 84 mies. od 20.09.2019); stosowalne przejściowo wyłącznie wg art. 102a–102c PrBud (Dz.U. 2026 poz. 1161; 18 mies. od 20.09.2026); Nowe WT: rozp. MFiG z 20.11.2026 – **Dz.U. 2026 poz. 1579** (ogł. 30.11.2026, w mocy od 1.12.2026; § 358 ust. 2 i 4 od 31.12.2026, § 358 ust. 3 od 31.12.2029 – § 395). Sprawy z wnioskiem/decyzją/zgłoszeniem sprzed 1.12.2026: WT 2002 w brzmieniu z 20.09.2026, chyba że inwestor wnioskuje o nowe WT (§ 394). Nowa numeracja (m.in. ZL § 220, fotowoltaika § 303–310, magazyny energii § 311–319, oszczędność energii § 356–357 i zał. 7, energia słoneczna § 358); budynek użyteczności publicznej – art. 3 pkt 2e PrBud ✅ [VER: ELI DU/2026/1579 + DU/1994/414 art. 3, 2026-12-08] ✅ [VER] RZĄD 1 2026-10-04 | `mod-PrBud-uzupelnienie-pokrycia-2026` § 9a; `mod-PrBud-patodeweloperka-uzytkowanie-male-obiekty-ograniczenia` cz. B; `mod-ochrona-zabytkow-obiekty-uzytecznosci-publicznej` | ⚠️ fresh gate — sprawdzaj publikację nowego rozp. |
| Samorządy zawodowe architektów i inżynierów budownictwa | Dz.U. 2025 poz. 1783 t.j. ze zm. (po t.j.: **2026/1161** — w mocy 2.10.2026; art. 3–4 — sprawy w toku wg przepisów dotychczasowych) ✅ [VER] RZĄD 1 2026-10-04 | `mod-ustawa-architekci-inzynierowie-budownictwa-zawod` | ✅ aktywny; temporal gate |
| Prawo energetyczne / URE / OZE | Dz.U. 2026 poz. 43 t.j. ze zm. ✅ [VER] RZĄD 1 2026-09-16d (było `2025/459` — obwieszczenie MF, podmiana aktu); ustawa o OZE (DU/2015/478): Dz.U. 2026 poz. 68 t.j., zm. po t.j. 2026/516, 900, 912 i **2026/1347** art. 1 — w mocy 1.12.2026; wyjątki (art. 41): art. 1 pkt 48 lit. c–e od 17.10.2026, pkt 19 i pkt 57 lit. e od 19.10.2026, pkt 3 od 17.01.2027, przepisy o aukcjach biometanu od 17.02.2027; Prawo energetyczne po t.j. 2026/43 także 2026/607, 900, **2026/1348** (w mocy 17.10.2026; art. 1 pkt 1, 4–6, 12, pkt 15 lit. a tiret pierwsze, lit. c i d od 31.10.2026; zmiana sprzedawcy w 21 dni do 19.04.2028) i **2026/1347** art. 4 (art. 3 pkt 3a, 7, 9g, 16 od 1.12.2026; art. 7a ust. 5–7, art. 7a¹, art. 23 ust. 2 pkt 18b lit. m, art. 56 od 17.10.2027); kogeneracja (t.j. 2025/602): 2026/1347 art. 5 — uchylenia w art. 2, 11, 14, 94 od 1.12.2026; ✅ [VER] RZĄD 1 2026-10-20 (ELI DU/2026/1347 i 1348: metadane, `references`, 1347 text.pdf art. 1–6 i 41) | `mod-PrEnergetyczne-URE-OZE` | ✅ aktywny; temporal gate |
| Prawo geodezyjne i kartograficzne / wywłaszczenia | Dz.U. 2026 poz. 1389 t.j. (ELI 2026-11-11) | `mod-PrGeodezyjne-kartografia-wywlaszczenia` | ✅ aktywny |
| Ustawa o gospodarce nieruchomościami (UGN) | Dz.U. 2026 poz. 399 t.j. ze zm.: 2026/912 art. 69 (art. 10 ust. 2, od 31.07.2026); 2026/875 (od 1.01.2027) ✅ [VER] ELI 2026-11-11 | `mod-UGN-gospodarka-nieruchomosciami` | 🟢 B+/COV |
| Ustawa o przekształceniu prawa użytkowania wieczystego w prawo własności nieruchomości (29.07.2005) — przekształcenie NA WNIOSEK | **Dz.U. 2024 poz. 900 t.j.** ✅ [VER] RZĄD 1 2026-09-10e — obwieszczenie Marszałka Sejmu z 11.06.2024, akt bazowy Dz.U. 2005 nr 175 poz. 1459, najnowszy z 3 t.j., zero nowelizacji po tekście jednolitym | brak modułu; `mod-UGN-gospodarka-nieruchomosciami` tej ustawy nie omawia, czytaj tekst w ELI DU/2024/900 | 🔴 KATALOGOWANY, bez modułu |
| Ustawa o przekształceniu prawa użytkowania wieczystego gruntów zabudowanych na cele mieszkaniowe w prawo własności (20.07.2018) — przekształcenie Z MOCY PRAWA od 1.01.2019 | **Dz.U. 2025 poz. 6 t.j.** ✅ [VER] RZĄD 1 2026-09-10e — obwieszczenie z 23.12.2024, akt bazowy Dz.U. 2018 poz. 1716, zero nowelizacji po tekście jednolitym | brak modułu; `mod-UGN-gospodarka-nieruchomosciami` tej ustawy nie omawia, czytaj tekst w ELI DU/2025/6 | 🔴 KATALOGOWANY, bez modułu |
| Prawo geologiczne i górnicze | Dz.U. 2026 poz. 69 t.j. ze zm. | `mod-prawo-geologiczne-gornicze` | ✅ aktywny |
| Prawo wodne | Dz.U. 2026 poz. 1335 t.j. (obwieszczenie 17.09.2026, ogł. 14.10.2026; obejmuje 2025/1535, 2026/445, 605, 815, 1033 i 1156 — zmiany z 2026/1156 w tekście jako brzmienie od 1.01.2027); po t.j.: 2026/1632 (w mocy 2026-12-22), **Dz.U. 2026 poz. 1358** (ustawa z 4.09.2026 o zmianie ustawy – Prawo wodne, ogł. 19.10.2026, w mocy 3.11.2026; tekst odczytany ✅ [VER: ELI DU/2026/1358 text.pdf, RZĄD 1, 2026-10-20] — zmienia WYŁĄCZNIE przepisy o kąpieliskach (wdrożenie dyr. 2006/7/WE): art. 16 pkt 15a, 23, 50c (definicje: duża liczba kąpiących się, klasyfikacja wody w kąpielisku, stały zakaz kąpieli), art. 44 ust. 4, art. 45 ust. 2, nowy art. 46a, art. 47 ust. 2 pkt 5, art. 240 ust. 3 pkt 14a, art. 344 ust. 5 pkt 9–10 (sinice, makroalgi), art. 345 ust. 1–2 (harmonogram próbek), art. 346 ust. 1, 6, 7, 9, art. 347 ust. 2a i 3; ⛔ gospodarki ściekowej i opłat nie dotyczy — żaden moduł korpusu nie obejmuje kąpielisk) ✅ [VER] RZĄD 1 2026-10-20 (metadane ELI DU/2026/1358, `Akty zmieniające` DU/2017/1566) | `mod-PrWodne-gospodarka-sciekowa` | ✅ aktywny |
| Ustawa o OOŚ / oceny środowiskowe | Dz.U. 2026 poz. 670 t.j. ze zm. | `mod-ustawa-OOS-oceny-srodowiskowe` | ✅ aktywny |
| Ustawa o elektromobilności i paliwach alternatywnych | **Dz.U. 2026 poz. 1243 t.j.** (obwieszczenie z 1.09.2026, ogłoszone 23.09.2026; poprzedni t.j. 2024/1289 — status ELI „wygaśnięcie aktu”) ✅ [VER] RZĄD 1 2026-10-04 | `mod-ustawa-transport-drogowy-kolejowy-lotniczy-morski` (§ 7 ELEKTROMOBILNOŚĆ) | ✅ aktywny; fresh gate; ✅ VER 2026-09-01 RZĄD 1 (ELI DU/2024/1289: obwieszczenie 19.08.2024, status obowiązujący) — KOREKTA: dawny numer 2024 poz. 1634 należy do rozporządzenia MF ws. zwrotu VAT siłom zbrojnym |
| Ustawa o charakterystyce energetycznej budynków (świadectwa charakterystyki energetycznej) | Dz.U. 2024 poz. 101 t.j. ze zm. — ✅ [VER] RZĄD 1 2026-09-16d (w module) | `mod-ustawa-charakterystyka-energetyczna` | ✅ aktywny |
| Termomodernizacja budynków — premie BGK, deklaracje źródeł ciepła (CEEB) | Dz.U. 2026 poz. 920 t.j.; zm. po t.j.: 2026/1680 od 2026-12-15, 2026/1605 od 2028-01-01 ✅ [VER] ELI 2026-12-08 | `mod-ustawa-termomodernizacja-CEEB` | ✅ NOWY 2026-12-08 (zgł. #172) |
| Ustawa o planowaniu i zagospodarowaniu przestrzennym | Dz.U. 2026 poz. 538 t.j. ze zm.: 2026/781 (od 1.07.2026), 2026/912 art. 73 (od 31.07.2026), 2026/864 (od 1.10.2026) ✅ [VER] ELI 2026-11-11 | `mod-ustawa-planowanie-przestrzenne` | ✅ aktywny |
| Prawo energetyczne — rynek gazu (brak odrębnej ustawy „Prawo gazowe") | Dz.U. 2026 poz. 43 t.j. ze zm. ✅ [VER] RZĄD 1 2026-09-16d (było `2024/1538` — obwieszczenie MSWiA, podmiana aktu) | `mod-ustawa-prawo-gazowe` | ✅ aktywny; fresh gate |
| Transport drogowy / kolejowy / lotniczy / morski | transport drogowy Dz.U. 2025 poz. 1490 t.j.; drogi publiczne Dz.U. 2025 poz. 889 t.j.; specustawa ZRID Dz.U. 2024 poz. 311 t.j.; transport kolejowy Dz.U. 2026 poz. 1324 t.j.; Prawo lotnicze Dz.U. 2026 poz. 1407 t.j.; Kodeks morski Dz.U. 2023 poz. 1309 t.j.; elektromobilność Dz.U. 2026 poz. 1243 t.j. — wszystkie ze zm.; ⛔ po t.j. (✅ [VER] RZĄD 1 2026-10-09 (ELI, daty z przepisów o wejściu w życie)): transport drogowy — Dz.U. 2025 poz. 1676 art. 3 (pkt 2–7 od 17.12.2025, pkt 1 od 3.09.2026), 1795 art. 110–111 (od 18.03.2026), 1843 art. 2 (z mocą od 1.01.2026), Dz.U. 2026 poz. 982, 2026 poz. 875 art. 7 (od 1.01.2027); drogi publiczne — Dz.U. 2026 poz. 815 art. 2 (od 4.07.2026), 982 (w mocy 21.09.2026, cz. 23.07 i 06.08.2026); transport kolejowy — brak zmian po t.j. 2026/1324 (✅ [VER] RZĄD 1 2026-10-15, ELI; t.j. obejmuje 2026/41, 815, 912); Prawo lotnicze — zmiany objęte t.j. 2026 poz. 1407 (2025 poz. 1668; 2026 poz. 176, 607, 864, 1157), po t.j. brak (ELI 2026-10-31); ⏳ art. 209uo ust. 1 i 3 od 1.01.2027, zmiany z 2026 poz. 176 od 18.02.2027; Kodeks morski — Dz.U. 2026 poz. 1004 art. 4 (od 27.08.2026). Brzmienie czytać u źródła | `mod-ustawa-transport-drogowy-kolejowy-lotniczy-morski` | ✅ aktywny; fresh gate |
| Umowa przewozu — Kodeks cywilny (art. 774–793) | Dz.U. 2026 poz. 795 t.j. ✅ [VER: ELI DU/2026/795 text.pdf, art. 774–793, RZĄD 1, 2026-11-09] | `mod-umowa-przewozu-CMR-konwencje-przewozowe` | ✅ NOWY 2026-11-09 |
| Prawo przewozowe (ustawa z 15.11.1984) | **Dz.U. 2024 poz. 1262 t.j.** (akt bazowy DU/1984/272); po t.j.: Dz.U. 2026 poz. 912 art. 64 (w mocy 31.07.2026 — art. 15 ust. 6 i art. 16, przewozy metropolitalne osób) ✅ [VER: ELI DU/1984/272 metadane, DU/2024/1262 text.pdf, DU/2026/912 text.pdf art. 64, RZĄD 1, 2026-11-09] | `mod-umowa-przewozu-CMR-konwencje-przewozowe` | ✅ NOWY 2026-11-09 |
| Konwencja o umowie międzynarodowego przewozu drogowego towarów (CMR), Genewa 19.05.1956 | Dz.U. 1962 nr 49 poz. 238 (DU/1962/238, obowiązujący; sprostowanie przekładu DU/1995/352); Protokół 1978 — Dz.U. 2011 nr 72 poz. 382 (DU/2011/382); Protokół dodatkowy e-CMR 2008 — Dz.U. 2019 poz. 1487 (DU/2019/1487) ✅ [VER: ELI metadane, RZĄD 1, 2026-11-09; teksty w Dz.U. — skany; artykuły z tekstu autentycznego UNTS t. 399 nr 5742] | `mod-umowa-przewozu-CMR-konwencje-przewozowe` | ✅ NOWY 2026-11-09 |
| Konwencja montrealska (28.05.1999) — przewóz lotniczy | Dz.U. 2007 nr 37 poz. 235 (DU/2007/235, obowiązujący od 18.03.2006; sprostowanie DU/2015/104) ✅ [VER: ELI metadane i text.pdf, RZĄD 1, 2026-11-09] | `mod-umowa-przewozu-CMR-konwencje-przewozowe`; administracyjne prawo lotnicze → `mod-ustawa-transport-drogowy-kolejowy-lotniczy-morski` | ✅ NOWY 2026-11-09 |
| System warszawski — Konwencja warszawska 1929, Protokół haski 1955, Konwencja z Guadalajary | Dz.U. 1933 nr 8 poz. 49 (DU/1933/49); Dz.U. 1963 poz. 189 (DU/1963/189); Dz.U. 1965 poz. 167 (DU/1965/167) — obowiązujące ✅ [VER: ELI, RZĄD 1, 2026-11-09] | `mod-umowa-przewozu-CMR-konwencje-przewozowe` | ✅ NOWY 2026-11-09 |
| COTIF (Berno 9.05.1980) z Protokołem wileńskim 1999 (Przepisy CIM — załącznik B) | Dz.U. 1985 poz. 158 (DU/1985/158); Dz.U. 2007 poz. 674 (DU/2007/674, w mocy od 1.07.2006; zm. DU/2011/1073) ✅ [VER: ELI metadane, RZĄD 1, 2026-11-09; tekst CIM w Dz.U. — skan] | `mod-umowa-przewozu-CMR-konwencje-przewozowe` | ✅ NOWY 2026-11-09 |
| Konwencja brukselska o konosamentach (25.08.1924) z Protokołami 1968 i 1979 | Dz.U. 1937 poz. 258 (DU/1937/258); Protokoły: DU/1980/48, DU/1985/26 ✅ [VER: ELI, RZĄD 1, 2026-11-09] | `mod-umowa-przewozu-CMR-konwencje-przewozowe`; Kodeks morski → `mod-ustawa-transport-drogowy-kolejowy-lotniczy-morski` § 8 | ✅ NOWY 2026-11-09 |
| Specustawa drogowa / ZRID | Dz.U. 2024 poz. 311 t.j. ze zm. | `mod-GDDKiA-specustawa-drogowa-ZRID` | ✅ aktywny |
| Kluczowe inwestycje infrastrukturalne (UKII) | Dz.U. 2026 poz. 1709 (akt pierwotny, [OD 2026-12-31]; zmienia PrBud art. 29–62, PrEn art. 7–16, PrGG art. 81; ELI 2026-12-18) | `mod-ustawa-kluczowe-inwestycje-infrastrukturalne` | ✅ aktywny |
| Pomoc poszkodowanym beneficjentom „Czyste Powietrze” (UCzP) | Dz.U. 2026 poz. 1609 (akt pierwotny, w życie 2026-12-18; zmienia PIT art. 21 ust. 1 pkt 161; ELI 2026-12-18) | `mod-ustawa-czyste-powietrze-pomoc-poszkodowanym` | ✅ aktywny |
| Ustawa o odpadach / gospodarka komunalna | Dz.U. 2026 poz. 1328 t.j. (obwieszczenie 1.09.2026, ogł. 14.10.2026; obejmuje 12 ustaw zmieniających, m.in. 2025/1812, 2026/174, 815, 875 — 2026/875 w tekście jako brzmienie od 1.01.2027); po t.j.: 2026/1754 od 2027-01-01, 2026/1605 od 2028-01-01 | `mod-ustawa-odpadach-gospodarka-komunalna` | ✅ aktywny; fresh gate |
| Ustawa o ochronie przyrody — formy ochrony | Dz.U. 2026 poz. 1315 t.j. (ogł. 9.10.2026; po t.j.: 2026/1556 od 2026-12-10, 2026/1686 od 2028-01-01) | `mod-formy-ochrony-przyrody-obszary-chronione` | ✅ aktywny |
| Wycinka / odpady niebezpieczne / remediacja | ustawa o ochronie przyrody Dz.U. 2026 poz. 1315 t.j. + ustawa o odpadach Dz.U. 2026 poz. 1328 t.j. (po t.j.: 2026/1754 od 2027-01-01, 2026/1605 od 2028-01-01) + POŚ Dz.U. 2026 poz. 1453 t.j. (ELI 2026-11-11) | `mod-srodowisko-wycinka-odpady-niebezpieczne-rekultywacja` | ✅ aktywny; fresh gate |
| Inspekcja Ochrony Środowiska | Dz.U. 2024 poz. 425 t.j. ze zm. | `mod-inspekcja-ochrony-srodowiska-GIOS-WIOS` | ✅ aktywny; fresh gate |
| System kaucyjny / opakowania | Dz.U. 2026 poz. 619 t.j. ze zm. | `mod-system-kaucyjny-opakowania` | ✅ aktywny; fresh gate |
| ⛔ **PPWR — rozporządzenie (UE) 2025/40** (opakowania i odpady opakowaniowe; uchyla dyrektywę 94/62/WE) | **CELEX `32025R0040`**, ELI `data.europa.eu/eli/reg/2025/40/oj` ✅ [VER] RZĄD 1 2026-09-13 — EUR-Lex, status **In force**. ⛔ **STOSUJE SIĘ OD 12.08.2026** (art. 67 ust. 5 — od 12.02.2029). Dyrektywa 94/62/WE traci moc od 12.08.2026 z wyjątkiem art. 8 ust. 2 i art. 9 ust. 1-2 | `mod-UE-PPWR-EUDR-rozporzadzenia-srodowiskowe` | ✅ aktywny; ⛔ akt UE **bezpośrednio stosowany** — nie szukać obowiązku w ustawie polskiej |
| ⛔ **EUDR — rozporządzenie (UE) 2023/1115** (produkty niepowodujące wylesiania; uchyla rozp. 995/2010) | **CELEX `32023R1115`**, wersja skonsolidowana `02023R1115-20251226` ✅ [VER] RZĄD 1 2026-09-13. ⛔⛔ **DATA STOSOWANIA PRZESUWANA DWUKROTNIE** — obowiązuje **30.12.2026**, a dla osób fizycznych oraz mikro- i małych przedsiębiorstw ustanowionych do 31.12.2024 — **30.06.2027** (art. 38 ust. 2-3). Powtarzane daty 30.12.2025 / 30.06.2026 są NIEAKTUALNE | `mod-UE-PPWR-EUDR-rozporzadzenia-srodowiskowe` | ✅ aktywny; ⛔ odczyt WERSJI SKONSOLIDOWANEJ, nie tekstu pierwotnego |
| Ustawa o ochronie zabytków + obiekty użyteczności publicznej | Dz.U. 2024 poz. 1292 t.j. ze zm. + Prawo budowlane Dz.U. 2026 poz. 524 t.j. ze zm. + właściwe akty wykonawcze | `mod-ochrona-zabytkow-obiekty-uzytecznosci-publicznej` | ✅ aktywny; fresh gate |
| Prawo łowieckie — moduł ogólny / ochrona przyrody | Dz.U. 2025 poz. 539 t.j. ze zm. | `mod-ustawa-lesna-lowiecka-ochrona-przyrody` | ✅ aktywny |
| Prawo łowieckie — szkody łowieckie | Prawo łowieckie — Dz.U. 2025 poz. 539 t.j. ze zm. | `mod-szkody-lowieckie-szacowanie-odszkodowanie` | ✅ aktywny |
| Prawo łowieckie — obwody / dzierżawa / odszkodowania | Prawo łowieckie — Dz.U. 2025 poz. 539 t.j. ze zm. | `mod-lowieckie-obwody-dzierzawa-odszkodowania` | ✅ aktywny |
| Prawo łowieckie — wykonywanie polowania | Prawo łowieckie — Dz.U. 2025 poz. 539 t.j. ze zm. | `mod-lowieckie-wykonywanie-polowania-uprawnienia` | ✅ aktywny |
| Prawo łowieckie — odpowiedzialność dyscyplinarna PZŁ | Prawo łowieckie — Dz.U. 2025 poz. 539 t.j. ze zm. | `mod-lowieckie-odpowiedzialnosc-dyscyplinarna-PZL` | ✅ aktywny |
| Prawo łowieckie — PZŁ / koła / nadzór ministra | Prawo łowieckie — Dz.U. 2025 poz. 539 t.j. ze zm. | `mod-lowieckie-PZL-kola-nadzor-ministra` | ✅ aktywny |
| Prawo łowieckie — straż łowiecka | Prawo łowieckie — Dz.U. 2025 poz. 539 t.j. ze zm. | `mod-lowieckie-straz-lowiecka-PSL-uprawnienia` | ✅ aktywny |
| Prawo łowieckie — zasady gospodarki / plany | Prawo łowieckie — Dz.U. 2025 poz. 539 t.j. ze zm. | `mod-lowieckie-zasady-gospodarki-lowieckiej-plany` | ✅ aktywny |
| Prawo łowieckie — przepisy ogólne / organy administracji | Prawo łowieckie — Dz.U. 2025 poz. 539 t.j. ze zm. | `mod-lowieckie-przepisy-ogolne-organy-administracji` | ✅ aktywny |
| Prawo łowieckie — działalność gospodarcza / turystyka / obrót | Prawo łowieckie — Dz.U. 2025 poz. 539 t.j. ze zm. | `mod-lowieckie-dzialalnosc-gospodarcza-turystyka-obrot` | ✅ aktywny |
| Prawo łowieckie — przepisy przejściowe / końcowe | Prawo łowieckie — Dz.U. 2025 poz. 539 t.j. ze zm. | `mod-lowieckie-przepisy-przejsciowe-koncowe-derogacja` | ✅ aktywny |
| Kłusownictwo | Prawo łowieckie Dz.U. 2025 poz. 539 t.j. ze zm. + ustawa o rybactwie śródlądowym Dz.U. 2022 poz. 883 t.j. ze zm. | `mod-lowiectwo-klusownictwo` | ✅ aktywny; fresh gate |
| Ustawa o Krajowym Zasobie Nieruchomości | Dz.U. 2026 poz. 1299 t.j. ✅ [VER: ELI DU/2026/1299 text.pdf, RZĄD 1, 2026-10-20] | `mod-ustawa-Krajowy-Zasob-Nieruchomosci` | ✅ NOWY 2026-10-20 |
| Ustawa o obszarach morskich RP i administracji morskiej | Dz.U. 2026 poz. 1305 t.j. ✅ [VER: ELI DU/2026/1305 text.pdf, RZĄD 1, 2026-10-20] | `mod-ustawa-obszary-morskie-administracja-morska` | ✅ NOWY 2026-10-20 |

> ⛔ **Dwie różne ustawy o przekształceniu użytkowania wieczystego — nie mylić.**
> Ustawa z 2005 r. działa **na wniosek** i obejmuje szeroki krąg nieruchomości;
> ustawa z 2018 r. przekształciła **z mocy prawa** grunty zabudowane na cele
> mieszkaniowe z dniem 1.01.2019. Powołanie niewłaściwej z nich jest błędem
> podstawy prawnej, nie nieścisłością nazewniczą. Obie mają odrębne t.j.
> (2024/900 i 2025/6) i odrębne akty bazowe (2005/1459 i 2018/1716).

### Akty spoza map — uzupełnienie (plan P1, ELI 2026-12-02)

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Wsparcie przedsiębiorców energochłonnych (koszty energii) i podwyższony CIT art. 38ae | Dz.U. 2026 poz. 1584 (akt pierwotny, w życie 1.01.2027; wsparcie po decyzji KE) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-wsparcie-energochlonnych-2027` | 🟢 B; fresh gate (decyzja KE, program, nabór) |
| Działalność kosmiczna — zezwolenia, odpowiedzialność, rejestr | Dz.U. 2026 poz. 465 (akt pierwotny, w życie 18.04.2026) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-dzialalnosc-kosmiczna` | 🟢 B |
| Wielkoobszarowe tereny zdegradowane (Zachem, Organika-Azot, Tarnowskie Góry, Boruta, Wistom) | Dz.U. 2023 poz. 1719 (akt pierwotny, bez zmian) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-wielkoobszarowe-tereny-zdegradowane` | 🟢 FULL |
| Homologacja pojazdów i ich wyposażenia, indywidualne dopuszczenie | Dz.U. 2023 poz. 919 (akt pierwotny, w życie 1.07.2023) ✅ [VER] ELI 2026-12-02 | `mod-ustawy-homologacja-pojazdy-silniki` | 🟢 B |
| Homologacja typu UE i nadzór rynku silników maszyn mobilnych nieporuszających się po drogach | Dz.U. 2020 poz. 1339 (akt pierwotny, bez zmian) ✅ [VER] ELI 2026-12-02 | `mod-ustawy-homologacja-pojazdy-silniki` | 🟢 B |
| Rejestracja pojazdów (samochód, motocykl, przyczepa): przerejestrowanie, tablice, dowód rejestracyjny, czasowa rejestracja, wyrejestrowanie, zawiadomienie o zbyciu, kara za brak rejestracji; profesjonalna rejestracja (tablice profesjonalne, jazdy testowe) | PRD art. 71–79, 80s–80zf, 140ma–140n: Dz.U. 2024 poz. 1251 t.j. ze zm. (2025/1734, 2026/1646); rozp. Dz.U. 2024 poz. 1709 ze zm.; Dz.U. 2023 poz. 2616 t.j. ze zm. (2026/1128) ✅ [VER] ELI 2026-12-22 | `mod-PRD-rejestracja-pojazdow` | 🟢 B |
| Przepisy wprowadzające ustawę - Kodeks morski | Dz.U. 2001 poz. 1546 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR09` | B; intertemporalne |


## Reguły runtime

- każdy fizyczny moduł DR-09 pozostaje jawnie rejestrowany w tej mapie zgodnie z `check_rejestracja_modulow.py`;
- mapy nie przechowują dawnych błędów numerów, opisów napraw, zamkniętych flag ani narracji kolejnych sesji;
- przepisy wykonawcze, projekty, harmonogramy wejścia w życie i dynamiczne akty środowiskowe/energetyczne wymagają fresh lub temporal gate;
- status runtime wskazuje routing, nie `FULL` artykuł-po-artykule.

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2027-01-02 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2027-01-02 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/2001/1546 | — | — | 1 |
| DU/2019/72 | DU/2026/1726 (od 2027-06-01) | — | 1 |
| DU/2020/1339 | — | — | 1 |
| DU/2020/2187 | — | — | 4 |
| DU/2023/87 | — | — | 1 |
| DU/2023/919 | — | — | 1 |
| DU/2023/1309 | DU/2026/1004 (od 2026-08-27) | — | 3 |
| DU/2023/1719 | — | — | 1 |
| DU/2023/1939 | DU/2026/1004 (od 2026-08-27) | — | 1 |
| DU/2023/2616 | DU/2026/1128 (od 2026-08-26) | — | 1 |
| DU/2024/101 | — | — | 1 |
| DU/2024/311 | — | — | 4 |
| DU/2024/425 | DU/2025/1863 (od 2026-01-13), DU/2026/1157 (od 2026-09-16), DU/2026/1632 (od 2026-12-22) | — | 6 |
| DU/2024/573 | DU/2026/1754 (od 2027-01-05), DU/2026/176 (od 2027-02-18), DU/2026/1605 (od 2028-01-01) | — | 1 |
| DU/2024/746 | — | — | 1 |
| DU/2024/1251 | DU/2025/820 (od 2025-07-25), DU/2025/1006 (od 2025-08-09), DU/2025/1872 (od 2026-01-29), DU/2025/1676 (od 2026-03-03), DU/2026/180 (od 2026-05-18), DU/2025/1734 (od 2026-06-10), DU/2025/1843 (od 2026-06-24), DU/2026/982 (od 2026-09-21), DU/2026/1466 (od 2026-11-21), DU/2026/1646 (od 2026-12-23), DU/2026/875 (od 2027-01-01), DU/2026/1073 (od 2027-05-11) | — | 2 |
| DU/2024/1262 | DU/2026/912 (od 2026-07-31) | — | 1 |
| DU/2024/1292 | DU/2025/1168 (od 2026-02-26), DU/2026/483 (od 2026-04-16), DU/2025/1673 (od 2026-06-03), DU/2024/1907 (od 2027-01-01), DU/2026/875 (od 2027-01-01), DU/2026/1799 (od 2028-01-01) | — | 4 |
| DU/2024/1411 | — | — | 5 |
| DU/2024/1709 | DU/2025/939 (od 2025-07-30), DU/2026/891 (od 2026-07-04), DU/2026/1582 (od 2027-01-18) | — | 1 |
| DU/2025/539 | DU/2025/1795 (od 2026-03-18) | — | 16 |
| DU/2025/553 | — | — | 1 |
| DU/2025/733 | DU/2026/912 (od 2026-07-31) | — | 3 |
| DU/2025/798 | DU/2026/1123 (od 2028-01-01) | — | 1 |
| DU/2025/889 | DU/2026/815 (od 2026-07-04), DU/2026/982 (od 2026-09-21) | — | 2 |
| DU/2025/1490 | DU/2025/1843 (od 2026-01-01), DU/2025/1676 (od 2026-03-03), DU/2025/1795 (od 2026-03-18), DU/2026/982 (od 2026-08-06), DU/2026/875 (od 2027-01-01) | — | 1 |
| DU/2025/1691 | — | — | 18 |
| DU/2025/1783 | DU/2026/1161 (od 2026-10-02) | — | 2 |
| DU/2025/1795 | — | — | 4 |
| DU/2026/43 | DU/2026/516 (od 2026-04-30), DU/2026/607 (od 2026-05-21), DU/2026/900 (od 2026-07-21), DU/2026/1348 (od 2026-10-17), DU/2026/1347 (od 2026-12-01), DU/2026/1780 (od 2026-12-29), DU/2026/1709 (od 2026-12-31), DU/2026/1785 (od 2027-01-20) | — | 5 |
| DU/2026/68 | DU/2026/516 (od 2026-04-30), DU/2026/900 (od 2026-07-21), DU/2026/912 (od 2026-07-31), DU/2026/1347 (od 2026-12-01) | — | 4 |
| DU/2026/69 | DU/2026/1709 (od 2026-12-31) | — | 2 |
| DU/2026/399 | DU/2026/912 (od 2026-07-31), DU/2026/875 (od 2027-01-01), DU/2026/1542 (od 2027-01-01) | — | 7 |
| DU/2026/465 | — | — | 1 |
| DU/2026/524 | DU/2026/605 (od 2026-05-21), DU/2026/646 (od 2026-05-29), DU/2026/1161 (od 2026-10-02), DU/2026/1347 (od 2026-10-17), DU/2026/1709 (od 2026-12-31) | — | 19 |
| DU/2026/538 | DU/2026/781 (od 2026-07-01), DU/2026/912 (od 2026-07-31), DU/2026/864 (od 2026-10-01) | — | 12 |
| DU/2026/558 | — | — | 1 |
| DU/2026/619 | DU/2026/1754 (od 2027-01-01), DU/2026/1605 (od 2028-01-01) | — | 2 |
| DU/2026/663 | — | — | 9 |
| DU/2026/670 | DU/2026/1097 (od 2026-09-02), DU/2026/1157 (od 2026-09-16), DU/2026/875 (od 2027-01-01) | — | 9 |
| DU/2026/795 | — | — | 10 |
| DU/2026/807 | — | — | 1 |
| DU/2026/920 | DU/2026/1680 (od 2026-12-15), DU/2026/1605 (od 2028-01-01) | — | 1 |
| DU/2026/925 | DU/2026/1006 (od 2026-08-11) | — | 1 |
| DU/2026/1243 | — | — | 1 |
| DU/2026/1299 | DU/2026/1542 (od 2027-01-01) | — | 1 |
| DU/2026/1305 | — | — | 1 |
| DU/2026/1315 | DU/2026/1556 (od 2026-12-10), DU/2026/1686 (od 2028-01-01) | — | 18 |
| DU/2026/1324 | DU/2026/1604 (od 2027-01-01) | — | 2 |
| DU/2026/1328 | DU/2026/1754 (od 2027-01-01), DU/2026/1605 (od 2028-01-01) | — | 5 |
| DU/2026/1335 | DU/2026/1358 (od 2026-11-03), DU/2026/1632 (od 2026-12-22) | — | 6 |
| DU/2026/1342 | DU/2026/1466 (od 2026-11-21) | — | 11 |
| DU/2026/1389 | — | — | 8 |
| DU/2026/1407 | — | — | 4 |
| DU/2026/1453 | DU/2026/1632 (od 2026-12-22), DU/2026/1604 (od 2027-01-01), DU/2026/1797 (od 2027-01-13) | — | 9 |
| DU/2026/1557 | — | — | 1 |
| DU/2026/1579 | — | — | 1 |
| DU/2026/1584 | — | — | 1 |
| DU/2026/1609 | — | — | 1 |
| DU/2026/1709 | — | — | 1 |
<!-- migawka:koniec -->
