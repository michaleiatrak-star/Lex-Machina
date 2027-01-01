# DR-06 — Lokalna Mapa Aktów Prawnych

## Podatki, finanse publiczne, AML

Mapa runtime zawiera wyłącznie bieżące przypisanie **akt / zakres → moduł**. Historia napraw, poprzednie numery, iteracje pokrycia i fakty negatywne pozostają poza runtime.

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Ordynacja podatkowa (nadpłata, stwierdzenie nadpłaty, zwrot nadpłaty, zaległość podatkowa) | Dz.U. 2026 poz. 622 t.j. ze zm. | `mod-OP-ordynacja-podatkowa` + rodzina modułów OP | 🟢 aktywny; fresh gate |
| OP — pozostałe działy / pokrycie przekrojowe | jw. | `mod-OP-uzupelnienie-pokrycia-2026` | 🟡 B |
| OP — dowody w postępowaniu podatkowym | jw. | `mod-OP-dzial-IV-rozdzial-11-dowody` | ✅ aktywny |
| OP — kontrola podatkowa | jw. | `mod-OP-kontrola-podatkowa-dzial-VI` | ✅ aktywny |
| OP — ulgi w spłacie zobowiązań | jw. | `mod-OP-ulgi-w-splacie-dzial-III-rozdzial-7a` | ✅ aktywny |
| OP — czynności sprawdzające | jw. | `mod-OP-czynnosci-sprawdzajace-dzial-V` | ✅ aktywny |
| Interpretacje podatkowe / MDR / objaśnienia MF | OP jw. + właściwe akty wykonawcze | `mod-interpretacje-definicje-podatkowe` | ✅ aktywny; fresh gate |
| Ustawa o PIT — dochody osób fizycznych, w tym odpłatne zbycie (sprzedaż) mieszkania lub innej nieruchomości | Dz.U. 2026 poz. 592 t.j. ze zm.; m.in. **2026/1287** art. 12 — art. 52zu (podatek od nadzwyczajnych zysków nie jest KUP) od 1.11.2026; **2026/1347** art. 2 — uchylona lit. b w art. 14 ust. 2 pkt 14 od 1.12.2026 ✅ [VER] RZĄD 1 2026-10-20 (ELI DU/2026/1347 i 1348: metadane, `references`, 1347 text.pdf art. 1–6 i 41); **2026/1354** art. 2 — art. 14 ust. 2 pkt 10 lit. a (wynagrodzenie płatnika/inkasenta za terminowe wpłacanie podatków i opłat na rzecz budżetu państwa i JST) od 1.01.2027 ✅ [VER: ELI DU/2026/1354 text.pdf, RZĄD 1, 2026-10-20] | `mod-PIT-podatek-dochodowy-fizyczne` | ✅ aktywny |
| Ustawa o CIT | Dz.U. 2026 poz. 554 t.j. ze zm.: 2026/779 (od 1.07.2026), 2026/912 art. 67 (art. 17 ust. 1 pkt 4g, od 31.07.2026), 2026/846 (od 1.10.2026), 2026/1287 art. 13 (art. 38zb, od 1.11.2026), 2026/1371 (od 5.11.2026); ⏳ 2026/1123 (od 1.01.2028) ✅ [VER] ELI 2026-11-11 | `mod-CIT-podatek-dochodowy-prawne` | ✅ aktywny |
| Ustawa o VAT | **Dz.U. 2026 poz. 1263 t.j.** ✅ [VER] RZĄD 1 2026-10-09 (ELI, obwieszczenie odczytane) — obwieszczenie z 1.09.2026 (ogł. 28.09.2026), stan prawny na 26.08.2026; obejmuje nowelizacje 2025 poz. 894, 896, 1203, 1541, 1811 oraz 2026 poz. 507 i 846. ⛔ 2026/507 art. 6 (art. 96 ust. 3e–3f — spółka cywilna w CEIDG) wchodzi w życie dopiero 1.11.2028 (art. 31 pkt 4; ✅ [VER] RZĄD 1 2026-10-15) — t.j. zawiera już to brzmienie, do tej daty NIE stosować. Po t.j.: Dz.U. 2026 poz. 1270 (od 1.01.2027; art. 1 pkt 13 lit. b od 1.12.2026; dalsze części 1.07.2027, 1.01.2028, 1.07.2028) ✅ [VER] RZĄD 1 2026-10-09. Materia wyjątkowo ruchliwa: brzmienie każdego powoływanego artykułu czytać u źródła | `mod-VAT-podatek-od-towarow-i-uslug` + rodzina modułów VAT | 🟢 aktywny; fresh gate |
| Rozporządzenie MF w sprawie obniżonych stawek VAT (stawki 0%/8%, przepisy epizodyczne dla paliw § 11a–11c) | Dz.U. 2023 poz. 2670 ze zm. — 14 nowelizacji wg ELI (2024/387, 1381, 1399, 1944; 2025/1253; 2026/417, 418, 573, 642, 699, 771, 1095, 1288, 1803); § 11c (2026/1288): 8% dla benzyn, olejów napędowych i biokomponentów od 3.10.2026, przedłużone do 31.01.2027 (ostatnia: **2026/1803**) ✅ [VER: ELI DU/2026/1803 text.pdf, DU/2026/1288 text.pdf, RZĄD 1, 2027-01-01] | `vat-podatek-od-towarow-i-uslug/part-01-core-intake-stawki` (sekcja 3, A2) | ✅ aktywny; ⛔ stawki tylko procedurą z sekcji 3, nigdy z tabeli |
| VAT — import towarów i zwolnienia importowe | jw. + właściwe akty wykonawcze | `mod-VAT-import-towarow-i-zwolnienia-importowe` | ✅ aktywny |
| VAT — WIS | jw. | `mod-VAT-WIS-tryb-i-ochrona` | ✅ aktywny |
| VAT — kursy walut / rachunek VAT / TAX FREE | jw. | `mod-VAT-kursy-walut-rachunek-VAT-tax-free` | ✅ aktywny |
| VAT — rejestracja / zapłata / metoda kasowa / likwidacja | jw. | `mod-VAT-rejestracja-zaplata-metoda-kasowa-likwidacja` | ✅ aktywny |
| VAT — płatnicy / egzekucja / kasy / transakcje trójstronne | jw. | `mod-VAT-platnicy-egzekucja-kasy-trojstronne` | ✅ aktywny |
| VAT — transakcje i fakturowanie | jw. | `mod-VAT-transakcje-fakturowanie` | ✅ aktywny |
| VAT — miejsce świadczenia i zwolnienia | jw. | `mod-VAT-miejsce-swiadczenia-zwolnienia` | ✅ aktywny |
| VAT — obowiązek podatkowy / podstawa / nieruchomości | jw. | `mod-VAT-obowiazek-podstawa-zwolnienia-nieruchomosci` | ✅ aktywny |
| VAT — sankcje / bony / odliczenia | jw. | `mod-VAT-sankcje-bony-odliczenia` | ✅ aktywny |
| VAT — ewidencja / deklaracje / zwrot | aktualne brzmienie VAT i właściwych aktów wykonawczych na dzień obowiązku | `mod-VAT-ewidencja-deklaracje` | ✅ aktywny; temporal gate |
| VAT — klasyfikacja produktów / PKWiU / CN / WIS | jw. + właściwe klasyfikacje i akty UE | `mod-VAT-klasyfikacja-produktow-baza-niejednoznacznosci` | ✅ aktywny; fresh gate |
| VAT / PIT / CIT — użytek mieszany i koszty samochodowe | właściwe bieżące przepisy VAT/PIT/CIT | `mod-odliczenia-uzytek-mieszany-firma-prywatny-KUP` | ✅ aktywny; fresh gate |
| Ustawa o Krajowej Administracji Skarbowej | Dz.U. 2026 poz. 1492 t.j. (obejmuje zm. 2026/1281 art. 9 — kontrola operacyjna: art. 118, 122 ust. 4, 123, w mocy 31.10.2026) | `mod-KAS-kontrola-celno-skarbowa` | ✅ aktywny |
| Kodeks karny skarbowy — routing podatkowo-karny | Dz.U. 2025 poz. 633 t.j. ze zm. | DR-03 `mod-KKS-karny-skarbowy-i-AML.md` | 🟢 B+/COV |
| Ustawa o finansach publicznych | Dz.U. 2026 poz. 1447 t.j. | `mod-UFP-finanse-publiczne-NIK-RIO` | ✅ aktywny; ELI 2026-11-11 |
| Najwyższa Izba Kontroli; regionalne izby obrachunkowe | Dz.U. 2022 poz. 623 t.j. ze zm.; Dz.U. 2025 poz. 7 t.j. | `mod-UFP-finanse-publiczne-NIK-RIO` | ✅ aktywny |
| Prawo przedsiębiorców — limit płatności gotówkowych | Dz.U. 2026 poz. 1484 t.j. ze zm. | `mod-limit-platnosci-gotowkowych` + DR-02 `mod-Prawo-przedsiebiorcow-current-state-COV.md` | 🟢 B+/COV |
| Ustawa AML (beneficjent rzeczywisty, CRBR, Centralny Rejestr Beneficjentów Rzeczywistych) | Dz.U. 2025 poz. 644 t.j. ze zm. | `mod-ustawa-AML-instytucje-obowiazkowe` | ✅ aktywny |
| Ustawa o podatku od czynności cywilnoprawnych (PCC) + ustawa o podatku od spadków i darowizn | SD: Dz.U. 2026 poz. 478 t.j. ze zm.; PCC: Dz.U. 2026 poz. 191 t.j. ze zm.; ⚡ **2026/1354** art. 3 — art. 9 pkt 6: próg zwolnienia sprzedaży rzeczy ruchomych 1000 → 3000 zł od 3.11.2026 (czynności sprzed tej daty — próg 1000 zł, art. 10) ✅ [VER: ELI DU/2026/1354 text.pdf, RZĄD 1, 2026-10-20] | `mod-ustawa-PCC-i-podatek-spadkow-darowizn` | ✅ aktywny |
| Ustawa o podatku akcyzowym | Dz.U. 2026 poz. 412 t.j. ze zm. | `mod-ustawa-akcyzowa-i-clo-UCC` | ✅ aktywny; fresh gate |
| Unijny kodeks celny (UCC) / taryfa celna / krajowe Prawo celne | Dz.U. 2024 poz. 1373 t.j. (Prawo celne); rozporządzenie (UE) nr 952/2013 [OD 2027-09-21: zastępuje je rozp. (UE) 2026/2108, art. 284 i 287] + właściwa nomenklatura CN | `mod-UCC-clo-taryfa-celna` | ✅ aktywny; EUR-Lex fresh gate |
| Kontrola środków pieniężnych / prawo dewizowe / podróżni | rozporządzenie (UE) 2018/1672 + Dz.U. 2024 poz. 1131 t.j. ze zm. + akty właściwe | `mod-clo-podroznych-limity-towary-zabronione` | ✅ aktywny; fresh gate |
| Ustawa o podatkach i opłatach lokalnych — podatek od nieruchomości / opłata miejscowa / opłata uzdrowiskowa / opłata targowa (budynek, budowla, grunt firmy; stawka; deklaracja) | Dz.U. 2025 poz. 707 t.j. ze zm.; ⚡ zm. po t.j.: **Dz.U. 2026 poz. 1354** (ustawa z 18.09.2026, ogł. 19.10.2026; art. 1 — nowy art. 17 u.p.o.l., opłata miejscowa i uzdrowiskowa — od 1.01.2027; art. 3 — PCC art. 9 pkt 6, próg 3000 zł — od 3.11.2026) ✅ [VER: ELI DU/2026/1354 text.pdf, RZĄD 1, 2026-10-20] | `mod-ustawa-podatek-nieruchomosci-i-lokalne` | ✅ aktywny |
| Podatek rolny; podatek leśny | Dz.U. 2025 poz. 1344 t.j. ze zm.; Dz.U. 2025 poz. 176 t.j. | `mod-ustawa-podatek-nieruchomosci-i-lokalne` | 🟡 B |
| Ustawa o opłacie skarbowej | Dz.U. 2026 poz. 1395 t.j. (✅ RZĄD 1 2026-10-31) | `mod-ustawa-oplata-skarbowa` | ✅ aktywny (od 2026-09-16) |
| Ustawa o podatku od wydobycia niektórych kopalin | Dz.U. 2026 poz. 454 t.j. (✅ RZĄD 1 2026-09-16) | `mod-ustawa-podatek-wydobycie-kopalin` | ✅ aktywny (od 2026-09-16) |
| Ustawa o ryczałcie od przychodów ewidencjonowanych | Dz.U. 2025 poz. 843 t.j. ze zm. | `mod-ustawa-ryczalt-przychody` | ✅ aktywny |
| Prawo bankowe; ustawa o Bankowym Funduszu Gwarancyjnym | Dz.U. 2026 poz. 38 t.j. ze zm.; Dz.U. 2026 poz. 620 t.j. ze zm. | `mod-prawo-bankowe-KNF-BFG` | ✅ aktywny |
| Ustawa o nadzorze nad rynkiem finansowym | Dz.U. 2026 poz. 935 t.j. ze zm. | `mod-prawo-bankowe-KNF-BFG` | ✅ aktywny |
| Ustawa o obligacjach | Dz.U. 2025 poz. 1667 t.j. ze zm. | `mod-ustawa-rynek-kapitalowy-fundusze` | ✅ aktywny |
| Fundusze inwestycyjne; obrót instrumentami finansowymi; oferta publiczna | Dz.U. 2026 poz. 1665 t.j.; Dz.U. 2024 poz. 722 t.j. ze zm.; Dz.U. 2025 poz. 592 t.j. ze zm. | `mod-ustawa-rynek-kapitalowy-fundusze` | ✅ aktywny |
| Ustawa o usługach płatniczych | Dz.U. 2026 poz. 623 t.j. ze zm. | `mod-ustawa-uslugi-platnicze` | ✅ aktywny |
| Ustawa o rachunkowości (sprawozdanie finansowe: sporządzenie, podpisanie, odmowa podpisu, zatwierdzenie, złożenie do KRS; księgi rachunkowe, przejście z KPiR na pełne księgi, inwentaryzacja, dowody księgowe, przechowywanie dokumentów, polityka rachunkowości, biuro rachunkowe, kierownik jednostki, badanie przez biegłego rewidenta, przestępstwa art. 77–79) | Dz.U. 2026 poz. 522 t.j. ze zm. | `mod-ustawa-rachunkowosci` | 🟢/🟡 aktywny |
| Biegli rewidenci i nadzór publiczny | Dz.U. 2025 poz. 1891 t.j. ze zm. | `mod-ustawa-biegli-rewidenci-zawod` | ✅ aktywny |
| Doradztwo podatkowe | Dz.U. 2026 poz. 1274 t.j. ze zm. | `mod-ustawa-doradcy-podatkowi-zawod` | ✅ aktywny; fresh gate |
| PKPiR / ewidencje uproszczone | właściwe akty wykonawcze obowiązujące od 2026 r. | `mod-PKPiR-ewidencje-uproszczone` | ✅ aktywny; fresh gate |
| JPK / księgi elektroniczne / e-sprawozdania (JPK_KR_PD, JPK_CIT, JPK_VAT, termin przesłania ksiąg) | właściwe ustawy i akty wykonawcze | `mod-JPK-ksiegi-elektroniczne-e-sprawozdania` | ✅ aktywny; temporal gate |
| Kasy rejestrujące (kasy fiskalne, kasy online, fiskalizacja sprzedaży) | właściwe akty wykonawcze MF | `mod-kasy-rejestrujace-fiskalizacja` | ✅ aktywny; fresh gate |
| Rachunkowość budżetowa JSFP | Dz.U. 2026 poz. 909 t.j. | `mod-rachunkowosc-budzetowa-JSFP` | ✅ aktywny |
| PKWiU / PKOB / CN | aktualne klasyfikacje statystyczne i okresy przejściowe | `mod-PKWiU-klasyfikacje-statystyczne` | ✅ aktywny; temporal gate |
| Podatki sektorowe | akty właściwe dla podatku bankowego, gier, tonażowego, opłaty cukrowej i sprzedaży detalicznej; podatek od nadzwyczajnych zysków ze zbycia paliw ciekłych — Dz.U. 2026 poz. 1287 (w mocy 1.11.2026) | `mod-podatki-sektorowe-bankowy-gry-tonazowy-cukrowy-detaliczny` | ✅ aktywny; fresh gate |
| Regulacja alkoholu i tytoniu | właściwe ustawy sektorowe | `mod-alkohol-tyton-regulacja-sprzedazy` | ✅ aktywny; fresh gate |

### Akty spoza map — uzupełnienie (plan P1, ELI 2026-12-02)

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Osobiste konta inwestycyjne (OKI) i podatek od wartości aktywów | Dz.U. 2026 poz. 1098 (akt pierwotny, w życie 1.01.2027); rozporządzenia Dz.U. 2026 poz. 1569, 1578 ✅ [VER] ELI 2026-12-02 | `mod-ustawa-OKI-osobiste-konta-inwestycyjne` | 🟢 B; fresh gate (stawka z M.P.) |
| System Informacji Finansowej (SInF) — centralny rejestr rachunków | Dz.U. 2023 poz. 180 (akt pierwotny); zm. 2026/1206 [OD 2027-01-11: 2026/1206] (art. 37) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-System-Informacji-Finansowej-SInF` | 🟢 B |
| Opodatkowanie wyrównawcze grup (Filar II: IIR, QDMTT, UTPR) | Dz.U. 2024 poz. 1685 (akt pierwotny, w życie 1.01.2025; zm. 2026/347 art. 4) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-podatek-wyrownawczy-Filar-2` | 🟢 B/COV; rachunek z przepisu |
| Przepisy wprowadzające ustawę o Krajowej Administracji Skarbowej | Dz.U. 2016 poz. 1948 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR06` | B; intertemporalne |
| Przepisy wprowadzające ustawę o finansach publicznych | Dz.U. 2009 poz. 1241 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR06` | B; intertemporalne |
| Przepisy wprowadzające ustawę - Prawo celne | Dz.U. 2004 poz. 623 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR06` | B; intertemporalne |


## Reguły runtime

- mapa nie przechowuje historycznych iteracji audytu, dawnych błędów, wet, projektów ani innych faktów negatywnych; takie informacje należą do dziennika audytowego i monitoringu temporalnego;
- każdy fizyczny moduł DR-06 pozostaje jawnie rejestrowany w tej mapie zgodnie z `check_rejestracja_modulow.py`;
- kwoty, stawki, progi, formularze, klasyfikacje, terminy i przepisy z odroczonym wejściem w życie zawsze wymagają fresh gate do ELI/ISAP, MF albo EUR-Lex;
- `COV` oznacza bieżącą mapę struktury/routingu, nie `FULL` artykuł-po-artykule.

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2027-01-01 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2027-01-01 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/2004/623 | — (+1 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2009/1241 | — (+14 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2016/1948 | — (+6 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2022/623 | DU/2026/26 (od 2027-01-01) | — | 1 |
| DU/2023/180 | DU/2026/1206 (od 2027-01-11) | — | 1 |
| DU/2023/623 | DU/2025/1658 (od 2027-01-01), DU/2026/1206 (od 2027-01-11) | — | 1 |
| DU/2023/2151 | DU/2026/875 (od 2027-01-01), DU/2026/1703 (od 2027-06-01) | — | 10 |
| DU/2023/2774 | — | — | 1 |
| DU/2024/722 | DU/2024/1863 (od 2025-01-01), DU/2025/146 (od 2025-02-19), DU/2025/820 (od 2025-07-25), DU/2025/923 (od 2025-07-25), DU/2025/1069 (od 2025-08-07), DU/2025/1014 (od 2025-08-12), DU/2025/1216 (od 2025-09-18), DU/2025/1556 (od 2025-11-29), DU/2026/340 (od 2026-03-31), DU/2026/484 (od 2026-04-23), DU/2026/644 (od 2026-05-29), DU/2026/1206 (od 2026-09-29), DU/2026/846 (od 2026-10-01), DU/2026/1098 (od 2027-01-01), DU/2026/1074 (od 2027-02-11), DU/2026/176 (od 2027-02-18) | — | 1 |
| DU/2024/1131 | DU/2026/1206 (od 2027-01-11) | — | 1 |
| DU/2024/1373 | — | — | 2 |
| DU/2024/1685 | DU/2026/347 (od 2026-03-18) | — | 1 |
| DU/2025/7 | — | — | 1 |
| DU/2025/592 | DU/2026/644 (od 2026-05-29), DU/2026/1034 (od 2026-08-18), DU/2026/1206 (od 2027-01-11), DU/2026/1074 (od 2027-02-11), DU/2026/176 (od 2027-02-18) | — | 1 |
| DU/2025/595 | DU/2026/1040 (od 2027-01-01), DU/2026/1206 (od 2027-01-11), DU/2026/176 (od 2027-02-18) | — | 1 |
| DU/2025/633 | DU/2026/347 (od 2026-03-18), DU/2026/421 (od 2026-04-14), DU/2026/901 (od 2026-07-21), DU/2026/846 (od 2026-10-01), DU/2026/1509 (od 2029-07-01) | — | 4 |
| DU/2025/644 | DU/2025/1669 (od 2026-06-30), DU/2026/875 (od 2027-01-01), DU/2026/1801 (od 2027-01-01), DU/2026/1206 (od 2027-01-11) | — | 11 |
| DU/2025/707 | DU/2026/1354 (od 2027-01-01), DU/2026/1542 (od 2027-12-31) | — | 1 |
| DU/2025/769 | — | — | 1 |
| DU/2025/843 | DU/2026/779 (od 2026-06-16), DU/2026/1098 (od 2027-01-01), DU/2026/1541 (od 2027-01-01), DU/2026/1585 (od 2027-01-01) | — | 1 |
| DU/2025/1344 | DU/2026/875 (od 2027-01-01) | — | 1 |
| DU/2025/1484 | — | — | 1 |
| DU/2025/1667 | — | — | 1 |
| DU/2025/1691 | — | — | 1 |
| DU/2025/1891 | DU/2026/640 (od 2026-05-28), DU/2026/1790 (od 2027-01-01), DU/2026/1206 (od 2027-01-11), DU/2026/644 (od 2030-01-10) | — | 1 |
| DU/2026/38 | DU/2026/331 (od 2026-03-28), DU/2026/340 (od 2026-03-31), DU/2026/1206 (od 2026-09-29), DU/2026/846 (od 2026-10-01), DU/2026/1669 (od 2026-12-26), DU/2026/1604 (od 2027-01-01), DU/2026/176 (od 2027-02-18), DU/2026/644 (od 2030-01-10) | — | 1 |
| DU/2026/143 | DU/2026/846 (od 2026-06-26) | — | 3 |
| DU/2026/191 | DU/2026/1354 (od 2026-11-03) | — | 6 |
| DU/2026/412 | DU/2026/414 (od 2026-03-29), DU/2026/846 (od 2026-10-01), DU/2026/1398 (od 2026-11-07), DU/2026/1540 (od 2027-01-01), DU/2026/1206 (od 2027-01-11) | — | 28 |
| DU/2026/454 | — | — | 1 |
| DU/2026/478 | DU/2026/775 (od 2026-06-16) | — | 1 |
| DU/2026/522 | DU/2026/640 (od 2026-05-28), DU/2026/644 (od 2026-05-29), DU/2026/1790 (od 2027-01-01), DU/2026/1206 (od 2027-01-11) | — | 15 |
| DU/2026/554 | DU/2026/779 (od 2026-07-01), DU/2026/912 (od 2026-07-31), DU/2026/846 (od 2026-10-01), DU/2026/1287 (od 2026-11-01), DU/2026/1371 (od 2026-11-05), DU/2026/1542 (od 2027-01-01), DU/2026/1541 (od 2027-01-01), DU/2026/1584 (od 2027-01-01), DU/2026/1585 (od 2027-01-01), DU/2026/1586 (od 2027-01-01), DU/2026/1762 (od 2027-01-01), DU/2026/1123 (od 2028-01-01) | — | 25 |
| DU/2026/592 | DU/2026/779 (od 2026-07-01), DU/2026/1079 (od 2026-09-10), DU/2026/846 (od 2026-10-01), DU/2026/1287 (od 2026-11-01), DU/2026/1371 (od 2026-11-05), DU/2026/1347 (od 2026-12-01), DU/2026/1556 (od 2026-12-10), DU/2026/1609 (od 2026-12-18), DU/2026/1098 (od 2027-01-01), DU/2026/1354 (od 2027-01-01), DU/2026/1542 (od 2027-01-01), DU/2026/1541 (od 2027-01-01), DU/2026/1585 (od 2027-01-01), DU/2026/1586 (od 2027-01-01), DU/2026/1733 (od 2027-06-19), DU/2026/1123 (od 2028-01-01) | — | 25 |
| DU/2026/620 | DU/2026/1206 (od 2026-09-29), DU/2026/644 (od 2030-01-10) | — | 1 |
| DU/2026/622 | DU/2026/1154 (od 2026-09-16), DU/2026/825 (od 2026-09-24), DU/2026/846 (od 2026-10-01), DU/2026/875 (od 2027-01-01), DU/2026/1098 (od 2027-01-01), DU/2026/1542 (od 2027-01-01), DU/2026/1801 (od 2027-01-01), DU/2026/1206 (od 2027-01-11) | — | 35 |
| DU/2026/623 | DU/2026/875 (od 2027-01-01), DU/2026/1206 (od 2027-01-11), DU/2026/1074 (od 2027-02-11) | — | 1 |
| DU/2026/935 | DU/2026/1206 (od 2026-09-29), DU/2026/1003 (od 2026-10-28), DU/2026/1098 (od 2027-01-01), DU/2026/1801 (od 2027-10-01) | — | 1 |
| DU/2026/1098 | — | — | 1 |
| DU/2026/1214 | — | — | 11 |
| DU/2026/1263 | DU/2026/1446 (od 2026-11-18), DU/2026/1556 (od 2026-12-10), DU/2026/1745 (od 2026-12-31), DU/2026/1270 (od 2027-01-01), DU/2026/1509 (od 2027-01-01) | — | 44 |
| DU/2026/1274 | — | — | 1 |
| DU/2026/1395 | DU/2026/1556 (od 2026-12-10), DU/2026/1775 (od 2027-01-07) | — | 1 |
| DU/2026/1447 | DU/2026/1556 (od 2026-12-10), DU/2026/1590 (od 2027-01-01) | — | 2 |
| DU/2026/1484 | DU/2026/1542 (od 2027-01-01) | — | 1 |
| DU/2026/1492 | DU/2026/1669 (od 2026-12-26), DU/2026/1542 (od 2027-01-01), DU/2026/1509 (od 2029-07-01) | — | 27 |
| DU/2026/1569 | — | — | 1 |
| DU/2026/1665 | — | — | 1 |
<!-- migawka:koniec -->
