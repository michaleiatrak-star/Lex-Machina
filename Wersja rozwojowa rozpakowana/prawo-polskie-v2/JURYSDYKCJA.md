# JURYSDYKCJA PL — manifest kluczy `JUR:`

Skille wykonawcze opisują metodę; treść prawa krajowego wskazują kluczem `JUR:<klucz>`.
Ten plik mapuje każdy klucz na moduł prawa polskiego. Inna jurysdykcja = inny pakiet
z tym samym zestawem kluczy (`shared/UNIVERSAL-RUNTIME-ADAPTER.md` §1B).

## DOSTAWCA JURYSDYKCJI

Jeden blok na pakiet kraju; aplikacja i audyt czytają go, gdy ta jurysdykcja jest wybrana
(lista „Jurysdykcja” w aplikacji, `LEX_JURISDICTION_PACK`; domyślnie `prawo-polskie-v2`).
Inny kraj ma własny pakiet (nazwa kraju) z analogami wszystkich pól i kluczy — nic z prawa polskiego.
Pola komponentów to identyfikatory dostawców zaimplementowanych w aplikacji: kraj, dla którego
aplikacja nie ma dostawcy danego komponentu, działa w trybie zdegradowanym z nazwanym brakiem —
nigdy z komponentem innego kraju.

| Pole | Wartość | Znaczenie |
|---|---|---|
| `kraj` | `PL` | kod kraju (ISO 3166-1) |
| `nazwa` | `Polska — prawo polskie` | pozycja na liście „Jurysdykcja” |
| `jezyk` | `pl` | język dokumentów, odpowiedzi i słowników |
| `waluta` | `PLN` | kwoty, opłaty, kursy |
| `dziedziny` | `prawo-polskie-v2/ROUTING-MAP.md` | skille dziedzinowe (dr-*) tej jurysdykcji |
| `prefiks-dziedzin` | `dr` | prefiks skilli dziedzinowych (`dr-02-…`); inny kraj: dwuliterowy kod (`de-02-…`) |
| `konektory` | `prawo-polskie-v2/mcp-servers` | serwery MCP (pakiet `dist/lex-mcp.mjs`, instalator) |
| `konektory-serwery` | `isap, eurlex, saos, cbosa, sn, sp, tk, kio, etpcz, krs, wl, ceidg, nbp, eureka, sudop, uodo, umowy, dzu, bzp, knf, uokik, zus, oznaczenie` | konektory widoczne przy tej jurysdykcji |
| `weryfikacja-przepisow` | `pl-eli` | teksty aktów i stan prawny (Sejm ELI, kopia ELI) |
| `hierarchia-zrodel` | `JUR:hierarchia-zrodel` | rzędy źródeł (moduł klucza) |
| `orzecznictwo` | `pl-sady` | SN, sądy powszechne, NSA/WSA, TK, KIO; repertoria sygnatur |
| `rejestry` | `pl-krs-vat-ceidg` | KRS, biała lista VAT, CEIDG, NBP |
| `anonimizacja` | `pl` | imiona, nazwiska i adresy (Morfeusz, Stanza pl), PESEL, NIP, REGON |
| `ocr` | `pl` | język modeli OCR, kwoty w zł |
| `semantyka` | `pl` | reguły routingu i kontroli treści w języku polskim |
| `sady` | `pl` | baza sądów, właściwość, wokandy |
| `model-lokalny` | `bielik` | domyślny model lokalny dla języka jurysdykcji |

## KLUCZE TREŚCI

Moduły leżą w `prawo-polskie-v2/krajowe/` albo w `prawo-polskie-moduly-v1/krajowe/` (druga część pakietu PL od 2026-12-16:
limit 200 plików na skill, T41). Nowe moduły wydzielane z narzędzi wykonawczych — do `prawo-polskie-moduly-v1`.

| Klucz | Moduł | Zakres |
|---|---|---|
| `JUR:terminy-procesowe` | `prawo-polskie-v2/krajowe/shared/terminy.md` | terminy procesowe i materialne wszystkich reżimów (KPC, KPK, KPW, KPA, PPSA, KP, KC i inne), reguły liczenia |
| `JUR:oplaty-sadowe` | `prawo-polskie-v2/krajowe/shared/TABELE-OPLAT.md` | opłaty sądowe i koszty |
| `JUR:hierarchia-zrodel` | `prawo-polskie-v2/krajowe/shared/HIERARCHIA-ZRODEL.md` | rzędy źródeł, kanon weryfikacji przepisów (ELI, ISAP) |
| `JUR:zrodla-aktow` | `prawny-router-v3/references/ZRODLA-AKTOW-FALLBACK.md` | gdzie czytać akt, gdy źródło urzędowe zawodzi |
| `JUR:mapa-dziedzin` | `prawo-polskie-v2/ROUTING-MAP.md` | dziedziny prawa (DR-01…DR-16) i ich skille |
| `JUR:stan-prawny` | `prawo-polskie-v2/krajowe/shared/STAN-PRAWNY-PL.md` | nazwy i źródła stanu prawnego (t.j. jako osobna pozycja Dz.U., nowelizacje, ELI/ISAP), statusy aktu, kontrola w piśmie — parametry TEMPORAL-LAW-CHECK, LEGAL-LIFECYCLE-MANAGEMENT, LEGAL-QUALITY-GATE |
| `JUR:ryzyko-dezaktualizacji` | `prawo-polskie-v2/krajowe/shared/RYZYKO-DEZAKTUALIZACJI.md` | macierz ryzyka dezaktualizacji według dziedzin prawa polskiego |
| `JUR:rejestr-zmian-w-czasie` | `prawo-polskie-v2/krajowe/shared/REJESTR-ZMIAN-W-CZASIE.md` | zmiany z datą przyszłą (generowane z ELI, znikają w dniu wejścia w życie) i przepisy czasowe z okresem obowiązywania — utrzymanie `check_nowelizacje.py --rejestr`, METODYKA-MODULY-DR W-4…W-6 |
| `JUR:kalendarz-wejsc` | `prawo-polskie-v2/krajowe/shared/KALENDARZ-WEJSC-W-ZYCIE.md` | co i kiedy wchodzi w życie: nowe ustawy i poszczególne artykuły z własną datą (generowane z przepisów końcowych aktów w ELI) — utrzymanie `wejscia_w_zycie.py --zapisz`, METODYKA-MODULY-DR W-11 |
| `JUR:kalendarz-wejsc-ue` | `prawo-polskie-v2/krajowe/shared/KALENDARZ-WEJSC-UE.md` | co i kiedy zmienia akty UE powołane w skillach (generowane z EUR-Lex/Cellar) — utrzymanie `wejscia_ue.py --zapisz`, METODYKA-MODULY-DR W-11 |
| `JUR:wartosci-roczne` | `prawo-polskie-v2/krajowe/shared/WARTOSCI-ROCZNE.md` | kwoty, stawki i wskaźniki ogłaszane co miesiąc, kwartał, pół roku albo rok: najnowsze obwieszczenie, jego słowa i termin następnego (generowane z M.P. i Dz.U.) |
| `JUR:korekty-eli` | `prawo-polskie-v2/krajowe/shared/KOREKTY-ELI.md` | błędne powiązania aktów w API ELI (akt zmieniający → akt zmieniany według tekstu Dz.U.) stosowane przy liczeniu nowelizacji po t.j. — `korekty_eli.py`, T53 |
| `JUR:konflikt-dziedzin` | `prawo-polskie-v2/krajowe/shared/KONFLIKT-DZIEDZIN.md` | sprawy wielowątkowe: procedura dominująca i moduły pomocnicze (CROSS-DOMAIN-CONFLICT-ROUTER) |

### Pełna mapa modułów prawa polskiego (E1b, 2026-11-06)

Wygenerowana z `audyt-systemu-v4/scripts/mapa_jurysdykcji.py` (klasa MODUŁ PL) i uzupełniona o moduły procedury i kosztów z klasy MIESZANY. Adres, nie przeniesienie: moduł zostaje tam, gdzie jest, do etapu E3.

| Klucz | Moduł | Zakres |
|---|---|---|
| `JUR:umowy-j7-pzp` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J7-pzp.md` | typy umów, akty i przepisy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:prawa-obywatelskie-srodki-karne` | `prawo-polskie-v2/krajowe/shared/mod-prawa-obywatelskie-srodki-karne.md` | akty i przepisy, zawody; pakiet PL (dziś shared/router) |
| `JUR:isap-metryki-aktow` | `prawo-polskie-v2/krajowe/shared/ISAP-METRYKI-AKTOW.md` | akty i przepisy, źródła i bazy; pakiet PL (dziś shared/router) |
| `JUR:legal-registry` | `prawo-polskie-v2/krajowe/shared/LEGAL-REGISTRY.md` | źródła i bazy, akty i przepisy; pakiet PL (dziś shared/router) |
| `JUR:leksykon-priorytety-p1` | `prawo-polskie-v2/krajowe/shared/orka-bas-leksykon/czesc-06-priorytety-P1.md` | akty i przepisy, sądy i procedura; pakiet PL (dziś shared/router) |
| `JUR:definicje-interes-wlasny-wylaczenia` | `prawo-polskie-v2/krajowe/shared/definicje/DEF-INTERES-WLASNY-WYLACZENIA.md` | akty i przepisy, sądy i procedura; pakiet PL (dziś shared/router) |
| `JUR:leksykon-praca-admin-drogowe` | `prawo-polskie-v2/krajowe/shared/orka-bas-leksykon/czesc-01-praca-admin-drogowe.md` | akty i przepisy, sądy i procedura; pakiet PL (dziś shared/router) |
| `JUR:leksykon-kandydaci-prawa-obywatelskie-sporne` | `prawo-polskie-v2/krajowe/shared/orka-bas-leksykon/czesc-05-kandydaci-prawa-obywatelskie-sporne.md` | akty i przepisy, waluta; pakiet PL (dziś shared/router) |
| `JUR:leksykon-praktyka-prawnicza` | `prawo-polskie-v2/krajowe/shared/orka-bas-leksykon/czesc-08-praktyka-prawnicza.md` | akty i przepisy, wymogi pism; pakiet PL (dziś shared/router) |
| `JUR:leksykon-cywilne-niepelnosprawnosc` | `prawo-polskie-v2/krajowe/shared/orka-bas-leksykon/czesc-03-cywilne-niepelnosprawnosc.md` | akty i przepisy, wymogi pism; pakiet PL (dziś shared/router) |
| `JUR:umowy-j5-umowy-wykonawcze` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J5-umowy-wykonawcze.md` | źródła i bazy, typy umów; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:definicje-odpowiedzialnosc-szkoda` | `prawo-polskie-v2/krajowe/shared/definicje/DEF-ODPOWIEDZIALNOSC-SZKODA.md` | akty i przepisy, sygnatury; pakiet PL (dziś shared/router) |
| `JUR:leksykon-karne` | `prawo-polskie-v2/krajowe/shared/orka-bas-leksykon/czesc-04-karne.md` | akty i przepisy, źródła i bazy; pakiet PL (dziś shared/router) |
| `JUR:umowy-fa-founders-dokumenty-zalozycielskie` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-FA-founders-dokumenty-zalozycielskie.md` | akty i przepisy, identyfikatory; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:umowy-j2-nieruchomosci` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J2-nieruchomosci.md` | typy umów, akty i przepisy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:niewidomy-prawa-prawne` | `prawo-polskie-v2/krajowe/shared/mod-niewidomy-prawa-prawne.md` | akty i przepisy, organy; pakiet PL (dziś shared/router) |
| `JUR:umowy-j8-b2c` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J8-b2c.md` | akty i przepisy, typy umów; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:pisma-proste-spj-interpretacja-zus` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/SPJ-interpretacja-zus.md` | organy, opłaty; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:umowy-umowy-o-prace` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/umowy-o-prace.md` | akty i przepisy, źródła i bazy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:umowy-shared-rodo` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-shared-rodo.md` | akty i przepisy, organy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:leksykon-priorytety-p2-bas-v18` | `prawo-polskie-v2/krajowe/shared/orka-bas-leksykon/czesc-07-priorytety-P2-bas-v18.md` | akty i przepisy, organy; pakiet PL (dziś shared/router) |
| `JUR:umowy-j0-routing` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J0-routing.md` | typy umów, identyfikatory; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:definicje-podmioty-wlasnosc` | `prawo-polskie-v2/krajowe/shared/definicje/DEF-PODMIOTY-WLASNOSC.md` | akty i przepisy, źródła i bazy; pakiet PL (dziś shared/router) |
| `JUR:niepelnosprawnosc-intelektualna-gluchota` | `prawo-polskie-v2/krajowe/shared/mod-niepelnosprawnosc-intelektualna-gluchota.md` | akty i przepisy, organy; pakiet PL (dziś shared/router) |
| `JUR:interpretacje-urzedowe` | `prawo-polskie-v2/krajowe/shared/INTERPRETACJE-URZEDOWE.md` | organy, zawody; pakiet PL (dziś shared/router) |
| `JUR:dowody-md3b-walidacja-prawna` | `prawo-polskie-moduly-v1/krajowe/analizator-dowodow-v3/modules/MD3b-walidacja-prawna.md` | akty i przepisy, źródła i bazy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:router-routing-bj-bw` | `prawny-router-v3/references/ROUTING-BJ-BW.md` | organy, zawody; pakiet PL (dziś shared/router) |
| `JUR:przesluchanie-prawo-hardgate-witness` | `prawo-polskie-moduly-v1/krajowe/przesluchanie-swiadkow-v2-min90/references/PRAWO-HARDGATE-WITNESS.md` | akty i przepisy, źródła i bazy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:leksykon-finanse-nieruchomosci-energetyczne` | `prawo-polskie-v2/krajowe/shared/orka-bas-leksykon/czesc-02-finanse-nieruchomosci-energetyczne.md` | akty i przepisy, źródła i bazy; pakiet PL (dziś shared/router) |
| `JUR:umowy-zakaz-konkurencji` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/zakaz-konkurencji.md` | akty i przepisy, typy umów; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:pisma-w3-podmiot-gate` | `prawo-polskie-moduly-v1/krajowe/pisma-procesowe-v3/references/W3-PODMIOT-GATE.md` | identyfikatory, sądy i procedura; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:pisma-proste-spb-zarzuty` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/SPB-zarzuty.md` | akty i przepisy, opłaty; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:orka-bas-viii-x-kadencja` | `prawo-polskie-v2/krajowe/shared/ORKA-BAS-VIII-X-KADENCJA.md` | akty i przepisy, organy; pakiet PL (dziś shared/router) |
| `JUR:dowody-mp10-koszty` | `prawo-polskie-moduly-v1/krajowe/analizator-dowodow-v3/modules/MP10-koszty.md` | opłaty, akty i przepisy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:definicje-praca` | `prawo-polskie-v2/krajowe/shared/definicje/DEF-PRACA.md` | akty i przepisy, źródła i bazy; pakiet PL (dziś shared/router) |
| `JUR:pisma-proste-sph-inne` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/SPH-inne.md` | akty i przepisy, wymogi pism; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:pisma-proste-spl-skarga-komornik` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/SPL-skarga-komornik.md` | zawody, akty i przepisy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:pisma-proste-spa-sprzeciw` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/SPA-sprzeciw.md` | wymogi pism, akty i przepisy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:pisma-proste-spp-zgloszenie-pelnomocnika` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/SPH-inne.md` | wymogi pism, akty i przepisy; pakiet PL (sekcja SPP na końcu pliku) |
| `JUR:router-pokrycie-dziedzinowe` | `prawny-router-v3/references/pokrycie-dziedzinowe.md` | typy umów, organy; pakiet PL (dziś shared/router) |
| `JUR:pisma-proste-m6-oplaty` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/M6-oplaty.md` | opłaty, akty i przepisy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:prawo-hardgate-blokada` | `prawo-polskie-v2/krajowe/shared/PRAWO-HARDGATE-BLOKADA.md` | źródła i bazy, akty i przepisy; pakiet PL (dziś shared/router) |
| `JUR:zazalenie-adresat-gate` | `prawo-polskie-v2/krajowe/shared/ZAZALENIE-ADRESAT-GATE.md` | wymogi pism, akty i przepisy; pakiet PL (dziś shared/router) |
| `JUR:polish-law-completeness-matrix` | `prawo-polskie-v2/krajowe/shared/POLISH-LAW-COMPLETENESS-MATRIX.md` | źródła i bazy, sądy i procedura; pakiet PL (dziś shared/router) |
| `JUR:definicje-administracyjne` | `prawo-polskie-v2/krajowe/shared/definicje/DEF-ADMINISTRACYJNE.md` | akty i przepisy, źródła i bazy; pakiet PL (dziś shared/router) |
| `JUR:pisma-oplaty` | `prawo-polskie-moduly-v1/krajowe/pisma-procesowe-v3/modules/MOD-OPLATY.md` | akty i przepisy, opłaty; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:umowy-shared-fm-hardship` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-shared-fm-hardship.md` | akty i przepisy, źródła i bazy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:dowody-mp11-rodo-cyber` | `prawo-polskie-moduly-v1/krajowe/analizator-dowodow-v3/modules/MP11-rodo-cyber.md` | akty i przepisy, organy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:dowody-mx-dziedziny` | `prawo-polskie-moduly-v1/krajowe/analizator-dowodow-v3/modules/MX-dziedziny.md` | akty i przepisy, organy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:umowy-j10-ubezpieczenia` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J10-ubezpieczenia.md` | akty i przepisy, typy umów; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:umowy-ma-transakcje` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-MA-transakcje.md` | akty i przepisy, źródła i bazy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:zawiadomienia-krzyzowe` | `prawo-polskie-v2/krajowe/shared/ZAWIADOMIENIA-KRZYZOWE.md` | organy, akty i przepisy; pakiet PL (dziś shared/router) |
| `JUR:osoba-niewidoma-prawa-sad` | `prawo-polskie-v2/krajowe/shared/mod-osoba-niewidoma-prawa-sad.md` | akty i przepisy, źródła i bazy; pakiet PL (dziś shared/router) |
| `JUR:agent-weryfikator-isap` | `shared/agents/weryfikator-isap.md` | źródła i bazy, waluta; pakiet PL (dziś shared/router) |
| `JUR:definicje-procedura` | `prawo-polskie-v2/krajowe/shared/definicje/DEF-PROCEDURA.md` | akty i przepisy, wymogi pism; pakiet PL (dziś shared/router) |
| `JUR:definicje-podatkowe` | `prawo-polskie-v2/krajowe/shared/definicje/DEF-PODATKOWE.md` | akty i przepisy, źródła i bazy; pakiet PL (dziś shared/router) |
| `JUR:umowy-shared-orzecznictwo-umow` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-shared-orzecznictwo-umow.md` | źródła i bazy, akty i przepisy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:dowody-mp12-terminy` | `prawo-polskie-moduly-v1/krajowe/analizator-dowodow-v3/modules/MP12-terminy.md` | akty i przepisy, wymogi pism; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:pisma-pracodawca-rzeczywisty` | `prawo-polskie-moduly-v1/krajowe/pisma-procesowe-v3/modules/MOD-PRACODAWCA-RZECZYWISTY.md` | identyfikatory, akty i przepisy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:definicje-budowlane-drogowe` | `prawo-polskie-v2/krajowe/shared/definicje/DEF-BUDOWLANE-DROGOWE.md` | akty i przepisy, źródła i bazy; pakiet PL (dziś shared/router) |
| `JUR:umowy-shared-abusive-clauses` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-shared-abusive-clauses.md` | organy, akty i przepisy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:umowy-b2b-podwykonawcze` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/b2b-podwykonawcze.md` | akty i przepisy, typy umów; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:pisma-proste-spf-spg` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/SPF-SPG.md` | akty i przepisy, opłaty; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:pisma-proste-spn-podstawy` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/PODSTAWY-PISM-PROSTYCH.md` | akty i przepisy, terminy wypowiedzenia umów (KC, u.o.p.l., ustawy szczególne); sekcja „SPN — podstawy i terminy wypowiedzenia umów (prawo polskie)”; E4: wydzielone z `pisma-proste-v2/references/SPN-wypowiedzenie.md` (2026-12-16) |
| `JUR:pisma-proste-spo-podstawy` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/PODSTAWY-PISM-PROSTYCH.md` | akty i przepisy, terminy i organy pisma; sekcja „SPO — Reklamacja: niezgodność z umową, rękojmia, gwarancja, odpowiedź na reklamację — podstawa prawna (prawo polskie)”; E4: wydzielone z `pisma-proste-v2/references/SPO-reklamacja.md` (2026-12-16) |
| `JUR:pisma-proste-spk-podstawy` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/PODSTAWY-PISM-PROSTYCH.md` | akty i przepisy, terminy i organy pisma; sekcja „SPK — Skarga do Prezesa UODO — podstawa prawna (prawo polskie)”; E4: wydzielone z `pisma-proste-v2/references/SPK-skarga-do-UODO.md` (2026-12-16) |
| `JUR:pisma-proste-spc-spd-spe-podstawy` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/PODSTAWY-PISM-PROSTYCH.md` | akty i przepisy, terminy i organy pisma; sekcja „SPC-SPD-SPE — Klauzula wykonalności / Egzekucja / Wezwanie przedsądowe — podstawa prawna (prawo polskie)”; E4: wydzielone z `pisma-proste-v2/references/SPC-SPD-SPE.md` (2026-12-16) |
| `JUR:pisma-proste-spm-skd-podstawy` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/PODSTAWY-PISM-PROSTYCH.md` | akty i przepisy, terminy i organy pisma; sekcja „SPM — Oświadczenie o Skorzystaniu z Sankcji Kredytu Darmowego (SKD) — podstawa prawna (prawo polskie)”; E4: wydzielone z `pisma-proste-v2/references/SPM-skd-oswiadczenie.md` (2026-12-16) |
| `JUR:pisma-proste-spl-gip-podstawy` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/PODSTAWY-PISM-PROSTYCH.md` | akty i przepisy, terminy i organy pisma; sekcja „SPL — Wniosek o Interpretację Indywidualną GIP — podstawa prawna (prawo polskie)”; E4: wydzielone z `pisma-proste-v2/references/SPL-interpretacja-GIP.md` (2026-12-16) |
| `JUR:pisma-proste-spr-podstawy` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/PODSTAWY-PISM-PROSTYCH.md` | akty i przepisy, terminy i organy pisma; sekcja „SPR — Odstąpienie od umowy („zerwanie umowy”) — podstawa prawna (prawo polskie)”; E4: wydzielone z `pisma-proste-v2/references/SPR-odstapienie.md` (2026-12-16) |
| `JUR:pisma-proste-spm-podatkowa-podstawy` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/PODSTAWY-PISM-PROSTYCH.md` | akty i przepisy, terminy i organy pisma; sekcja „SPM — Wniosek o Interpretację Indywidualną Podatkową (KIS) — podstawa prawna (prawo polskie)”; E4: wydzielone z `pisma-proste-v2/references/SPM-interpretacja-podatkowa.md` (2026-12-16) |
| `JUR:pisma-proste-spe-ostateczne-podstawy` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/PODSTAWY-PISM-PROSTYCH.md` | akty i przepisy, terminy i organy pisma; sekcja „SPE-OSTATECZNE — Ostateczne Wezwanie Przedsądowe do Zapłaty — podstawa prawna (prawo polskie)”; E4: wydzielone z `pisma-proste-v2/references/SPE-ostateczne.md` (2026-12-16) |
| `JUR:pisma-proste-spi-podstawy` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/PODSTAWY-PISM-PROSTYCH.md` | akty i przepisy, terminy i organy pisma; sekcja „SPI — Odpowiedź na Zawezwanie do Próby Ugodowej — podstawa prawna (prawo polskie)”; E4: wydzielone z `pisma-proste-v2/references/SPI-zawezwanie.md` (2026-12-16) |
| `JUR:umowy-essentialia-regulaminy-i-korporacyjne` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/generator/essentialia-regulaminy-i-korporacyjne.md` | akty i przepisy, identyfikatory; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:pisma-prawo` | `prawo-polskie-moduly-v1/krajowe/pisma-procesowe-v3/modules/MOD-PRAWO.md` | akty i przepisy, wymogi pism; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:pre-w2-verification-gate` | `prawo-polskie-v2/krajowe/shared/PRE-W2-VERIFICATION-GATE.md` | identyfikatory, sądy i procedura; pakiet PL (dziś shared/router) |
| `JUR:tryby-procesowe` | `prawo-polskie-v2/krajowe/shared/TRYBY-PROCESOWE.md` | wymogi pism, opłaty; pakiet PL (dziś shared/router) |
| `JUR:definicje-cywilne-wykladnia` | `prawo-polskie-v2/krajowe/shared/definicje/DEF-CYWILNE-WYKLADNIA.md` | typy umów, akty i przepisy; pakiet PL (dziś shared/router) |
| `JUR:identyfikacja-strony-umowy` | `prawo-polskie-v2/krajowe/shared/MOD-IDENTYFIKACJA-STRONY-UMOWY.md` | identyfikatory, akty i przepisy; pakiet PL (dziś shared/router) |
| `JUR:stalking-nekanie` | `prawo-polskie-v2/krajowe/shared/STALKING-NEKANIE.md` | wymogi pism, akty i przepisy; pakiet PL (dziś shared/router) |
| `JUR:umowy-j21-rodo-archiwizacja-regulaminy` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J21-rodo-archiwizacja-regulaminy.md` | akty i przepisy, organy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:umowy-j4-finansowanie` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J4-finansowanie.md` | źródła i bazy, akty i przepisy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:umowy-j9a-kod-ai` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J9a-kod-ai.md` | akty i przepisy, orzecznictwo UE; pakiet PL |
| `JUR:umowy-slownik-pojec` | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/slownik-pojec.md` | typy umów, akty i przepisy; pakiet PL |
| `JUR:format-cytowania` | `prawo-polskie-v2/krajowe/shared/FORMAT-CYTOWANIA.md` | akty i przepisy, źródła i bazy; pakiet PL (dziś shared/router) |
| `JUR:oplaty-cywilne-rodzinne-pracownicze` | `prawo-polskie-v2/krajowe/shared/oplaty/01-KSCU-cywilne-rodzinne-pracownicze.md` | waluta, akty i przepisy; pakiet PL (dziś shared/router) |
| `JUR:oplaty-zwolnienia-zwrot-alimenty` | `prawo-polskie-v2/krajowe/shared/oplaty/02-zwolnienia-zwrot-alimenty.md` | akty i przepisy, opłaty; pakiet PL (dziś shared/router) |
| `JUR:oplaty-koszty-zastepstwa-taksy` | `prawo-polskie-v2/krajowe/shared/oplaty/03-koszty-zastepstwa-taksy.md` | waluta, opłaty; pakiet PL (dziś shared/router) |
| `JUR:oplaty-wartosci-powtarzalne` | `prawo-polskie-v2/krajowe/shared/oplaty/04-wartosci-powtarzalne-kotwice.md` | akty i przepisy, waluta; pakiet PL (dziś shared/router) |
| `JUR:oplaty-sprawy-karne` | `prawo-polskie-v2/krajowe/shared/oplaty/05-sprawy-karne.md` | akty i przepisy, waluta; pakiet PL (dziś shared/router) |
| `JUR:oplaty-administracyjne-wieczystoksiegowe-kio` | `prawo-polskie-v2/krajowe/shared/oplaty/06-administracyjne-wieczystoksiegowe-KIO.md` | waluta, opłaty; pakiet PL (dziś shared/router) |
| `JUR:oplaty-komornicze-skarbowe-notarialne` | `prawo-polskie-v2/krajowe/shared/oplaty/07-komornicze-skarbowe-notarialne.md` | waluta, opłaty; pakiet PL (dziś shared/router) |
| `JUR:wymogi-formalne-dokumentow` | `prawo-polskie-moduly-v1/krajowe/shared/WYMOGI-DOKUMENTOW.md` | forma, elementy, umocowanie, wprowadzenie: umowy, regulaminy, spółki, pełnomocnictwa, testament, praca, RODO |
| `JUR:wymogi-formalne-pism` | `prawo-polskie-v2/krajowe/shared/FORMAL-CHECK.md` | wymogi pism, opłaty; pakiet PL (dziś shared/router) |
| `JUR:braki-formalne` | `prawo-polskie-v2/krajowe/shared/BRAKI-FORMALNE.md` | procedura i koszty; pakiet PL (dziś shared/router) |
| `JUR:wlasciwosc-sadow` | `prawo-polskie-v2/krajowe/shared/WLASCIWOSC-GATE.md` | sądy i procedura, akty i przepisy; pakiet PL (dziś shared/router) |
| `JUR:sygnatury-repertoria` | `prawo-polskie-v2/krajowe/shared/SYGNATURY.md` | źródła i bazy, sądy i procedura; pakiet PL (dziś shared/router) |
| `JUR:orzecznictwo-hierarchia` | `prawo-polskie-v2/krajowe/shared/ORZECZENIA-HIERARCHIA.md` | sądy i procedura, źródła i bazy; pakiet PL (dziś shared/router) |
| `JUR:portale-branzowe` | `prawo-polskie-v2/krajowe/shared/PORTALE-BRANZOWE-RZAD-2B.md` | organy, opłaty; pakiet PL (dziś shared/router) |
| `JUR:nazewnictwo-stron` | `prawo-polskie-v2/krajowe/shared/NAZEWNICTWO-STRON.md` | akty i przepisy, sądy i procedura; pakiet PL (dziś shared/router) |
| `JUR:przesluchanie-swiadkow-procedura` | `prawo-polskie-v2/krajowe/shared/PRZESLUCHANIE-SWIADKOW-KPC.md` | akty i przepisy; pakiet PL (dziś shared/router) |
| `JUR:prekluzja-dowodowa` | `prawo-polskie-v2/krajowe/shared/PREKLUZJA-DOWODOWA.md` | procedura i koszty; pakiet PL (dziś shared/router) |
| `JUR:liczenie-terminow` | `prawo-polskie-v2/krajowe/shared/TERM-CALC.md` | wymogi pism, sądy i procedura; pakiet PL (dziś shared/router) |
| `JUR:samorzady-zawodowe-dokumenty` | `prawo-polskie-v2/krajowe/shared/SAMORZADY-ZAWODOWE-DOKUMENTY.md` | zawody, akty i przepisy; pakiet PL (dziś shared/router) |
| `JUR:standard-modulu-prawa-krajowego` | `prawo-polskie-v2/krajowe/shared/MODULE-STANDARD-POLISH-LAW.md` | źródła i bazy, akty i przepisy; pakiet PL (dziś shared/router) |
| `JUR:kompletnosc-prawa-krajowego` | `prawo-polskie-v2/krajowe/shared/POLISH-LAW-FINAL-COMPLETENESS-GATE.md` | źródła i bazy, sądy i procedura; pakiet PL (dziś shared/router) |
| `JUR:weryfikacja-przepisow-kanon` | `prawo-polskie-v2/krajowe/shared/PRAWO-HARDGATE.md` | źródła i bazy, akty i przepisy; pakiet PL (dziś shared/router) |
| `JUR:weryfikacja-orzeczen-kanon` | `prawo-polskie-v2/krajowe/shared/PRAWO-HARDGATE-ORZECZENIA.md` | sądy i procedura, źródła i bazy; pakiet PL (dziś shared/router) |
| `JUR:analiza-koszty-terminy` | `prawo-polskie-moduly-v1/krajowe/analiza-sadowa-v6/references/koszty-terminy.md` | waluta, akty i przepisy; E3: przenieść do pakietu PL (dziś w skillu wykonawczym) |
| `JUR:dowody-md1-moc-dokumentow` | `prawo-polskie-moduly-v1/krajowe/analizator-dowodow-v3/PRAWO-PL.md` | akty i przepisy (odpis poświadczony, ciężar dowodu, fałszywe zeznania); E4: wydzielone z `analizator-dowodow-v3/modules/MD1-klasyfikacja.md` (2026-12-16), sekcja „modules/MD1-klasyfikacja.md — moc dowodowa dokumentów i ciężar dowodu” |
| `JUR:dowody-md3a-forma-dokumentu` | `prawo-polskie-moduly-v1/krajowe/analizator-dowodow-v3/PRAWO-PL.md` | akty i przepisy (forma dokumentu w KPC); E4: wydzielone z `analizator-dowodow-v3/modules/MD3a-walidacja-formalna.md` (2026-12-16), sekcja „modules/MD3a-walidacja-formalna.md — forma dokumentu w postępowaniu cywilnym” |
| `JUR:dowody-mp5-instrumenty-ataku` | `prawo-polskie-moduly-v1/krajowe/analizator-dowodow-v3/PRAWO-PL.md` | akty i przepisy, terminy (pominięcie/oddalenie dowodu, prekluzja KPC/KPK); E4: wydzielone z `analizator-dowodow-v3/modules/MP5-atak.md` (2026-12-16), sekcja „modules/MP5-atak.md — podstawy wektorów AD i instrumentów procesowych” |
| `JUR:dowody-lapsus-przepisy` | `prawo-polskie-moduly-v1/krajowe/analizator-dowodow-v3/PRAWO-PL.md` | akty i przepisy, progi (przepisy w przykładach lapsusów); E4: wydzielone z `analizator-dowodow-v3/modules/MOD-LAPSUS-AUDYT.md` (2026-12-16), sekcja „modules/MOD-LAPSUS-AUDYT.md — przepisy w przykładach lapsusów” |
| `JUR:analiza-sadowa-grozba-bezprawna` | `prawo-polskie-moduly-v1/krajowe/analiza-sadowa-v6/PRAWO-PL.md` | akty i przepisy, terminy; E4: wydzielone z `analiza-sadowa-v6/references/MOD-B.md` i `references/moduly-spec.md` (2026-12-16); sekcja „MOD-B.md — groźba bezprawna i presja przy zawarciu porozumienia” |
| `JUR:analiza-sadowa-tajemnica-komunikowania` | `prawo-polskie-moduly-v1/krajowe/analiza-sadowa-v6/PRAWO-PL.md` | akty i przepisy; E4: wydzielone z `analiza-sadowa-v6/references/MOD-C.md`, `references/MOD-E.md` i `references/moduly-spec.md` (2026-12-16); sekcja „MOD-C.md, MOD-E.md — nagrania i konto e-mail: tajemnica komunikowania się” |
| `JUR:analiza-sadowa-podwojna-kwalifikacja` | `prawo-polskie-moduly-v1/krajowe/analiza-sadowa-v6/PRAWO-PL.md` | akty i przepisy, kwoty i progi; E4: wydzielone z `analiza-sadowa-v6/references/MOD-D.md` i `references/moduly-spec.md` (2026-12-16); sekcja „MOD-D.md — przywłaszczenie a zaliczka pracownicza; potrącenia z wynagrodzenia” |
| `JUR:analiza-sadowa-ciezar-dowodu` | `prawo-polskie-moduly-v1/krajowe/analiza-sadowa-v6/PRAWO-PL.md` | akty i przepisy, sądy i procedura; E4: wydzielone z `analiza-sadowa-v6/references/PRZEBIEG-3-predykcja.md` (2026-12-16); sekcja „PRZEBIEG-3-predykcja.md — in dubio pro reo i ciężar dowodu” |
| `JUR:pisma-szablony-podstawy` | `prawo-polskie-moduly-v1/krajowe/pisma-procesowe-v3/SZABLONY-PODSTAWY.md` | akty i przepisy, właściwość sądów, terminy, opłaty; E4: wydzielone z `pisma-procesowe-v3/modules/MOD-SZABLONY.md` oraz `references/engines/pleading-engine-v8.md`, `prosecution-complaint-engine-v8.md` (2026-12-16) |
| `JUR:pisma-admin-mapa-pism` | `prawo-polskie-moduly-v1/krajowe/pisma-procesowe-v3/PRAWO-PL.md` | akty i przepisy, terminy, organy; E4: wydzielone z `pisma-procesowe-v3/modules/MOD-ADMIN.md` (2026-12-16); sekcja „modules/MOD-ADMIN.md — mapa pism administracyjnych (KPA, PPSA): podstawy, terminy, adresat” |
| `JUR:pisma-zadania-uboczne` | `prawo-polskie-moduly-v1/krajowe/pisma-procesowe-v3/ZADANIA-UBOCZNE.md` | akty i przepisy, kwoty (odsetki, rekompensata), wnioski w pozwie o zapłatę; lista do ET-2K z `pisma-procesowe-v3/modules/MOD-ELIMINACJA-TEZ.md`; dodane 2026-12-26 |
| `JUR:analizator-przepisow-vacatio-legis` | `prawo-polskie-moduly-v1/krajowe/analizator-przepisow-v2/PRAWO-PL.md` | akty i przepisy, terminy wejścia w życie (u.o.a.n.), przykład nowelizacji wieloetapowej KPC; E4: wydzielone z `analizator-przepisow-v2/references/MOD-VACATIO-LEGIS.md` (2026-12-16); sekcja „MOD-VACATIO-LEGIS.md — wejście w życie aktów normatywnych i przykład nowelizacji wieloetapowej” |
| `JUR:przesluchanie-zakazy-dowodowe` | `prawo-polskie-moduly-v1/krajowe/przesluchanie-swiadkow-v2-min90/PRAWO-PL.md` | akty i przepisy, sądy i procedura (zakazy dowodowe KPC/KPK/KPW/KPA); E4: wydzielone z `przesluchanie-swiadkow-v2-min90/references/QUESTION-ADMISSIBILITY-GATE.md` (2026-12-16); sekcja „QUESTION-ADMISSIBILITY-GATE.md — zakazy dowodowe i pytania do świadka (KPC, KPK, KPW, KPA)” |
| `JUR:przesluchanie-kontrprzesluchanie-podstawy` | `prawo-polskie-moduly-v1/krajowe/przesluchanie-swiadkow-v2-min90/PRAWO-PL.md` | akty i przepisy, sądy i procedura (konfrontacja, odczytanie protokołów, zakres pytań); E4: wydzielone z `przesluchanie-swiadkow-v2-min90/references/CROSS-EXAMINATION-GATE.md` (2026-12-16); sekcja „CROSS-EXAMINATION-GATE.md — podstawy procesowe kontrprzesłuchania (KPC, KPK)” |
| `JUR:przewodnik-walidacja-pisma` | `prawo-polskie-moduly-v1/krajowe/przewodnik-prawny-v2/PRAWO-PL.md` | akty i przepisy, terminy, progi, właściwość sądów; E4: wydzielone z `przewodnik-prawny-v2/references/KROK-F.md` (2026-12-16); sekcja „KROK-F.md — walidacja pisma: przykład wyniku F.2 i właściwość rzeczowa F.4” |
| `JUR:pisma-proste-m3-odsetki` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/PRAWO-PL.md` | odsetki ustawowe, ustawowe za opóźnienie, w transakcjach handlowych; sekcja „references/M3-weryfikacja.md — odsetki ustawowe”; E4: wydzielone z `pisma-proste-v2/references/M3-weryfikacja.md` (2026-12-16) |
| `JUR:pisma-proste-spc-spd-spe-klauzula-egzekucja` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/PRAWO-PL.md` | sądy i terminy (klauzula), opłaty, zawody (komornik); sekcja „references/SPC-SPD-SPE.md — klauzula wykonalności, wybór komornika, koszty egzekucji, doręczenie wezwania”; E4: wydzielone z `pisma-proste-v2/references/SPC-SPD-SPE.md` (2026-12-16) |
| `JUR:pisma-proste-spe-ostateczne-rekompensata` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/PRAWO-PL.md` | akty i przepisy, kwoty (rekompensata); sekcja „references/SPE-ostateczne.md — rekompensata za koszty odzyskiwania, BIG, doręczenie”; E4: wydzielone z `pisma-proste-v2/references/SPE-ostateczne.md` (2026-12-16) |
| `JUR:pisma-proste-spi-oplata-koszty` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/PRAWO-PL.md` | opłaty, akty i przepisy; sekcja „references/SPI-zawezwanie.md — opłata od zawezwania i koszty niestawiennictwa”; E4: wydzielone z `pisma-proste-v2/references/SPI-zawezwanie.md` (2026-12-16) |
| `JUR:pisma-proste-spk-oplata-terminy` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/PRAWO-PL.md` | terminy, opłaty, organy; sekcja „references/SPK-skarga-do-UODO.md — termin administratora, opłata, zaskarżenie”; E4: wydzielone z `pisma-proste-v2/references/SPK-skarga-do-UODO.md` (2026-12-16) |
| `JUR:pisma-proste-spl-gip-tryb` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/PRAWO-PL.md` | organy, opłaty, terminy; sekcja „references/SPL-interpretacja-GIP.md — interpretacja GIP i decyzja stwierdzająca stosunek pracy”; E4: wydzielone z `pisma-proste-v2/references/SPL-interpretacja-GIP.md` (2026-12-16) |
| `JUR:pisma-proste-spm-podatkowa-tryb` | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/PRAWO-PL.md` | organy, opłaty, terminy; sekcja „references/SPM-interpretacja-podatkowa.md — tryb interpretacji indywidualnej (Ordynacja podatkowa)”; E4: wydzielone z `pisma-proste-v2/references/SPM-interpretacja-podatkowa.md` (2026-12-16) |
| `JUR:umowy-j1-najem-przepisy` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/mod-J1-najem-przepisy.md` | akty i przepisy, terminy, kwoty; E4: wydzielone z `analizator-umow-v1/references/mod-J1-najem.md` (2026-12-16) |
| `JUR:umowy-j22-kc-umowy-nazwane` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/mod-J22-kc-umowy-nazwane.md` | akty i przepisy (KC t.j. Dz.U. 2026 poz. 795), formy, przepisy bezwzględne, terminy i przedawnienie: sprzedaż B2B, dostawa, dzierżawa, użyczenie, komis, przewóz, spedycja, przechowanie, skład, poręczenie, darowizna, renta, dożywocie; pełne kwalifikatory w DR-02 `mod-KC-umowy-nazwane` (dodane 2026-12-19) |
| `JUR:wzory-urzedowe` | `prawo-polskie-moduly-v1/krajowe/wzory-urzedowe/WZORY-URZEDOWE.md` | wzory urzędowe: rejestry z proweniencją (Dz.U./ELI, urzędy), hierarchia źródeł, kontrola zmian przed użyciem; indeksy dziedzin `dr-XX/WZORY-URZEDOWE.md` (dodane 2026-12-19) |
| `JUR:umowy-j9-prawo-autorskie-przepisy` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/mod-J9-ip-prawa-autorskie-przepisy.md` | akty i przepisy, terminy; E4: wydzielone z `analizator-umow-v1/references/mod-J9-ip-prawa-autorskie.md` (2026-12-16) |
| `JUR:umowy-j6-it-przepisy` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/PRAWO-PL-A.md` | akty i przepisy; E4: wydzielone z `analizator-umow-v1/references/mod-J6-it-konsorcjum.md` (2026-12-16), sekcja „mod-J6-it-konsorcjum.md — prawo autorskie do programów i umowy IT” |
| `JUR:umowy-j3-agencja-franczyza` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/PRAWO-PL-A.md` | akty i przepisy, terminy, typy umów; E4: wydzielone z `analizator-umow-v1/references/mod-J3-dystrybucja.md` (2026-12-16), sekcja „mod-J3-dystrybucja.md — franczyza i umowa agencyjna” |
| `JUR:umowy-economic-kary-odsetki` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/PRAWO-PL-A.md` | akty i przepisy, odsetki; E4: wydzielone z `analizator-umow-v1/references/mod-shared-economic.md` (2026-12-16), sekcja „mod-shared-economic.md — kara umowna, odsetki, wyłączenie odpowiedzialności” |
| `JUR:umowy-boilerplate-doreczenia-cesja` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/PRAWO-PL-A.md` | akty i przepisy; E4: wydzielone z `analizator-umow-v1/references/generator/boilerplate-strukturalne.md` (2026-12-16), sekcja „boilerplate-strukturalne.md — doręczenia oświadczeń i cesja” |
| `JUR:umowy-doktryna-wizerunek-regulamin` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/PRAWO-PL-A.md` | akty i przepisy; E4: wydzielone z `analizator-umow-v1/references/generator/doktryna-uzupelnienie.md` (2026-12-16), sekcja „doktryna-uzupelnienie.md — wizerunek, regulamin usług elektronicznych” |
| `JUR:umowy-esg-antykorupcja` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/PRAWO-PL-A.md` | akty i przepisy; E4: wydzielone z `analizator-umow-v1/references/mod-shared-esg.md` (2026-12-16), sekcja „mod-shared-esg.md — antykorupcja i transpozycja ESG w Polsce” |
| `JUR:umowy-ius-cogens-katalog` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/mod-shared-ius-cogens-katalog.md` | akty i przepisy (KC, PrAut, u.p.n.o.t.h., RODO), terminy zapłaty B2B; E4: wydzielone z `analizator-umow-v1/references/mod-shared-ius-cogens.md` (2026-12-16) |
| `JUR:umowy-lifecycle-kc` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/PRAWO-PL-B.md` | akty i przepisy (KC), obliczanie terminów, przedawnienie, kara umowna, odstąpienie; E4: wydzielone z `analizator-umow-v1/references/mod-shared-lifecycle.md` (2026-12-16); sekcja „mod-shared-lifecycle.md — terminy, przedawnienie, kara umowna, odstąpienie i waloryzacja (KC)” |
| `JUR:umowy-legal-design-wymogi` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/PRAWO-PL-B.md` | akty i przepisy (KC, dyr. 93/13, DSA, RODO), wymogi czytelności; E4: wydzielone z `analizator-umow-v1/references/mod-shared-legal-design.md` (2026-12-16); sekcja „mod-shared-legal-design.md — wymogi prawne dotyczące czytelności (LD.3)” |
| `JUR:umowy-missing-clause-podstawy` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/PRAWO-PL-B.md` | akty i przepisy (u.p.k., KP), terminy; E4: wydzielone z `analizator-umow-v1/references/mod-shared-missing-clause.md` (2026-12-16); sekcja „mod-shared-missing-clause.md — podstawy klauzul obowiązkowych (B2C, umowa o pracę)” |
| `JUR:umowy-ryzyko-kwant-kc-odsetki` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/PRAWO-PL-B.md` | akty i przepisy (KC, u.p.n.o.t.h.), stopy odsetek; E4: wydzielone z `analizator-umow-v1/references/mod-shared-ryzyko-kwant.md` (2026-12-16); sekcja „mod-shared-ryzyko-kwant.md — kara umowna, zakres odszkodowania, odsetki (KC)” |
| `JUR:umowy-wykladnia-podstawy` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/PRAWO-PL-B.md` | akty i przepisy (KC art. 65, 385 § 2); E4: wydzielone z `analizator-umow-v1/references/mod-shared-wykladnia.md` (2026-12-16); sekcja „mod-shared-wykladnia.md — podstawa prawna wykładni umów (art. 65 i 385 § 2 KC)” |
| `JUR:umowy-poufnosc-podstawy` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/poufnosc-nda-podstawy.md` | akty i przepisy (KC, u.z.n.k., u.r.p., p.o.a.), tajemnica zawodowa; E4: wydzielone z `analizator-umow-v1/references/poufnosc-nda.md` (2026-12-16) |
| `JUR:umowy-regulatory-horizon-status` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/mod-shared-regulatory-horizon-status.md` | akty UE i PL (AI Act, Data Act, KSC/NIS2, DORA, CRA, eIDAS, DSA/DMA, CSDDD), stany prawne i terminy stosowania; E4: wydzielone z `analizator-umow-v1/references/mod-shared-regulatory-horizon.md` (2026-12-16) |
| `JUR:umowy-aktualnosc` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/mod-aktualnosc-rejestr.md` | reguły aktualności (rejestr → t.j., wartości bieżące, korekta przesłanek, projekty, orzeczenia), terminologia stara → obecna, indeks zmian 2023–2026 wg typu umowy; dodane 2026-12-20 |
| `JUR:umowy-zmiany-praca` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/rejestr-zmian-praca.md` | rejestr zmian 2023–2026: KP, zlecenie, PIP, mobbing, staż, płaca minimalna 2026–2027; ELI 2026-12-20 |
| `JUR:umowy-zmiany-b2b` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/rejestr-zmian-b2b.md` | rejestr zmian 2023–2026: KC (leasing, art. 647¹, art. 385⁵), terminy zapłaty, odsetki, KSeF, biała lista, KSH, restrukturyzacja; ELI 2026-12-20 |
| `JUR:umowy-zmiany-b2c-nieruchomosci` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/rejestr-zmian-b2c-nieruchomosci.md` | rejestr zmian 2023–2026: u.p.k., kredyt konsumencki i hipoteczny, WIBOR→POLSTR, deweloperska, najem, planowanie, budowlane; ELI 2026-12-20 |
| `JUR:umowy-zmiany-it-ip` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/rejestr-zmian-it-ip.md` | rejestr zmian 2023–2026: DSA, prawo autorskie DSM/TDM, PKE, EAA, e-Doręczenia, treści cyfrowe, DGA, Data Act (projekt), KSC, ustawa o AI; ELI 2026-12-20 |
| `JUR:umowy-generator-hr-rodo-podstawy` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/PRAWO-PL-B.md` | akty i przepisy (KP, RODO), progi, terminy, wymogi formalne dokumentów; E4: wydzielone z `analizator-umow-v1/workflows/generator-dokumentow-hr-rodo.md` (2026-12-16); sekcja „generator-dokumentow-hr-rodo.md — regulamin pracy i obowiązek informacyjny RODO” |
| `JUR:umowy-generator-korporacyjne-podstawy` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/PRAWO-PL-B.md` | akty i przepisy (KC, KSH), forma pełnomocnictwa; E4: wydzielone z `analizator-umow-v1/workflows/generator-dokumentow-korporacyjnych.md` (2026-12-16); sekcja „generator-dokumentow-korporacyjnych.md — pełnomocnictwo i zgromadzenie wspólników” |
| `JUR:umowy-atak-na-regulamin-podstawy` | `prawo-polskie-moduly-v1/krajowe/analizator-umow-v1/atak-na-regulamin-podstawy.md` | akty i przepisy (KC, prawa konsumenta, UOKiK, usługi elektroniczne, DSA, RODO) według obszarów kontroli regulaminu |
| `JUR:shared-portale-normy-dr02` | `prawo-polskie-moduly-v1/krajowe/shared/PRAWO-PL-ZRODLA.md` | akty i przepisy, kwoty, opłaty, terminy (KSH, KSCU, u.p.c.c. — spółka z o.o.); E4: wydzielone z `shared/portale-branzowe-rzad-2b/czesc-01-niepelnosprawni-dr02-dr04.md` (2026-12-16); sekcja „czesc-01-niepelnosprawni-dr02-dr04.md — założenie spółki z o.o.: kapitał, opłata KRS, PCC, termin zgłoszenia” |
| `JUR:shared-portale-normy-dr05-dr09` | `prawo-polskie-moduly-v1/krajowe/shared/PRAWO-PL-ZRODLA.md` | akty i przepisy, terminy (Pzp art. 138, Prawo budowlane art. 30 ust. 5); E4: wydzielone z `shared/portale-branzowe-rzad-2b/czesc-02-dr05-dr09.md` (2026-12-16); sekcja „czesc-02-dr05-dr09.md — Pzp: termin składania ofert; Prawo budowlane: termin sprzeciwu od zgłoszenia” |
| `JUR:shared-portale-normy-dr10-dr16` | `prawo-polskie-moduly-v1/krajowe/shared/PRAWO-PL-ZRODLA.md` | akty i przepisy (u.o.d.o. art. 2, RODO art. 85); E4: wydzielone z `shared/portale-branzowe-rzad-2b/czesc-03-dr10-dr16.md` (2026-12-16); sekcja „czesc-03-dr10-dr16.md — RODO a działalność dziennikarska (wyłączenia z u.o.d.o.)” |
| `JUR:shared-status-aktow` | `prawo-polskie-moduly-v1/krajowe/shared/PRAWO-PL-WALIDACJA.md` | akty i przepisy, terminy (odesłanie), forma oświadczeń; E4: wydzielone z `shared/LEGAL-STATUS-LOCK.md` (2026-12-16); sekcja „shared/LEGAL-STATUS-LOCK.md — status prawny aktów” |
| `JUR:shared-walidacja-wymogi-kpc` | `prawo-polskie-moduly-v1/krajowe/shared/PRAWO-PL-WALIDACJA.md` | wymogi pism, sądy i procedura, prekluzja; E4: wydzielone z `shared/MOD-WALIDACJA_v2.md` (2026-12-16); sekcja „shared/MOD-WALIDACJA_v2.md — podstawy KPC wymogów formalnych (bloki A, D, F)” |
| `JUR:audyt-interpretacje-gip` | `prawo-polskie-moduly-v1/krajowe/audyt-systemu-v4/PRAWO-PL.md` | akty i przepisy, opłaty, terminy (art. 14b ustawy o PIP — interpretacje indywidualne GIP); E4: wydzielone z `audyt-systemu-v4/references/PORTALE-ORZECZNICZE-API.md` (2026-12-16); sekcja „PORTALE-ORZECZNICZE-API.md — interpretacje indywidualne GIP (art. 14b ustawy o PIP)” |
| `JUR:shared-negacja-podstawy` | `prawo-polskie-moduly-v1/krajowe/shared/PRAWO-PL-DOWODY.md` | akty i przepisy (ciężar dowodu, odwrócony ciężar, przyznanie, odmowa przedstawienia dokumentu), terminy prekluzji; E4: wydzielone z `shared/MOD-NEGACJA-DOWODOW.md` (2026-12-16), sekcja „MOD-NEGACJA-DOWODOW.md — ciężar dowodu, odwrócony ciężar, przyznanie, prekluzja” |
| `JUR:shared-atak-dowod-podstawy` | `prawo-polskie-moduly-v1/krajowe/shared/PRAWO-PL-DOWODY.md` | akty i przepisy (zakazy i ograniczenia dowodowe KPC/KPK/KK/RODO, tajemnice zawodowe, KPA); E4: wydzielone z `shared/MOD-ATAK-NA-DOWOD.md` (2026-12-16), sekcja „MOD-ATAK-NA-DOWOD.md — zakazy dowodowe, łańcuch przechowywania, specyfika KPK i KPA” |
| `JUR:shared-graf-przypisanie` | `prawo-polskie-moduly-v1/krajowe/shared/PRAWO-PL-DOWODY.md` | akty i przepisy (KC art. 6, 361, 362, 441; KK art. 2; KPK art. 5; KPC art. 231–232); E4: wydzielone z `shared/MOD-GRAF-PRZYCZYNOWY.md` (2026-12-16), sekcja „MOD-GRAF-PRZYCZYNOWY.md — przypisanie prawne skutku i standard dowodu” |
| `JUR:shared-kalkulatory-podstawy` | `prawo-polskie-moduly-v1/krajowe/shared/PRAWO-PL-DOWODY.md` | akty i przepisy, terminy, odsetki, opłaty, dni wolne; E4: wydzielone z `shared/MOD-KALKULATORY.md` (2026-12-16), sekcja „MOD-KALKULATORY.md — podstawy prawne rodzajów obliczeń” |
| `JUR:shared-anomalie-regon` | `prawo-polskie-moduly-v1/krajowe/shared/PRAWO-PL-DOWODY.md` | rejestry (format numeru REGON); E4: wydzielone z `shared/MOD-DOKUMENT-ANOMALIE_v1.1.0.md` (2026-12-16), sekcja „MOD-DOKUMENT-ANOMALIE_v1.1.0.md — format numeru REGON” |
| `JUR:kwalifikator-karny` | `dr-03-prawo-karne-wykroczenia-egzekucja/modules/mod-KK-kwalifikator-karnomaterialny.md` | kwalifikacja karnomaterialna czynu: znamiona, zbieg, wyłączenia |
| `JUR:kontroler-kompletnosci` | `dr-16-pisma-strategia-dowody-orzecznictwo/modules/mod-narzedzie-kontroler-kompletnosci.md` | kontrola kompletności odpowiedzi z prawa krajowego |

Zasady:
- Jeden klucz = jeden moduł. Klucz nie zmienia znaczenia; zmienia się tylko moduł, na który wskazuje.
- Klucz bez wiersza albo moduł, którego nie ma → `⛔ TRYB ZDEGRADOWANY — klucz jurysdykcji nierozwiązany`.
- Przeniesienie treści prawa polskiego ze skilla wykonawczego do modułu jest dopuszczalne
  tylko, gdy każdy przeniesiony wiersz ma odpowiednik w module (test równoważności
  `audyt-systemu-v4/scripts/check_jurysdykcja.py`, T50).
