# DR-10 — Lokalna Mapa Aktów Prawnych

## Zdrowie, farmacja, żywność, rolnictwo

Mapa runtime zawiera wyłącznie bieżące przypisanie **akt / zakres → moduł**. Historia korekt, dawne numery, zamknięte flagi i przyszłe akty niewchodzące jeszcze w życie nie są warstwą runtime.

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Prawo farmaceutyczne | Dz.U. 2026 poz. 612 t.j. ze zm. | `mod-PrFarm-prawo-farmaceutyczne` + `mod-PrFarm-szczegolowy` | ✅ aktywny; fresh gate |
| Prawo farmaceutyczne — refundacja / nadzór / sankcje + ustawa refundacyjna | PrFarm **Dz.U. 2026 poz. 612 t.j.** ✅ [VER] RZĄD 1 2026-09-10h (⛔ KROK 2C: 5 nowelizacji po tekście jednolitym — Dz.U. 2026 poz. 791, 1004, 1079, 1518, 1814) + ustawa refundacyjna **Dz.U. 2026 poz. 253 t.j.** ✅ [VER] RZĄD 1 2026-09-10h (⛔ KROK 2C: 2 nowelizacje — Dz.U. 2026 poz. 791, 1814). ⛔ **WYKAZ leków refundowanych NIE jest aktem Dz.U.** — ogłaszany obwieszczeniem MZ na podstawie art. 37 ust. 1 ustawy refundacyjnej, publikowany w Dzienniku Urzędowym MZ (`dziennikmz.mz.gov.pl`, RZĄD 1, ⛔ SPA); załączniki XLSX/PDF na `gov.pl/web/zdrowie/obwieszczenia-ministra-zdrowia-lista-lekow-refundowanych` (RZĄD 2A). Kanały i pułapki opisane w module | `mod-PrFarm-refundacja-nadzor-sankcje` | ✅ aktywny |
| GIF / WIF / GIS — nadzór farmaceutyczny i sanitarny | PrFarm jw. + Państwowa Inspekcja Sanitarna: Dz.U. 2024 poz. 416 t.j. ze zm. | `mod-GIF-GIS-nadzor-farmaceutyczny-sanitarny` | ✅ aktywny |
| Choroby rzadkie / leki sieroce | aktualny dokument programowy MZ + rozporządzenie (WE) nr 141/2000 (od 24.12.2028 zastąpione rozporządzeniem (UE) 2026/2648) | `mod-rzadkie-choroby-genetyczne-plan-leki-sieroce` | ✅ aktywny; fresh gate programu |
| REACH / CLP — chemikalia | rozporządzenie (WE) nr 1907/2006 + rozporządzenie (WE) nr 1272/2008 | `mod-REACH-CLP-chemikalia` | ✅ aktywny; EUR-Lex fresh gate |
| Ustawa o działalności leczniczej | Dz.U. 2026 poz. 156 t.j. ze zm. | `mod-ustawa-dzialalnosc-lecznicza-pacjent` + `mod-ustawa-medyczne-szczegolowy` | ✅ aktywny |
| Ustawa o prawach pacjenta i Rzeczniku Praw Pacjenta | Dz.U. 2024 poz. 581 t.j. ze zm. | `mod-ustawa-prawa-pacjenta-framework` + `mod-rzecznik-praw-pacjenta-RPP` | ✅ aktywny |
| Ustawa o świadczeniach opieki zdrowotnej finansowanych ze środków publicznych | Dz.U. 2025 poz. 1461 t.j. ze zm. | `mod-ustawa-NFZ-swiadczenia` | ✅ aktywny |
| Ustawa o jakości w opiece zdrowotnej i bezpieczeństwie pacjenta | Dz.U. 2023 poz. 1692 ze zm. | `mod-ustawa-jakosc-opieka-zdrowotna` | ✅ aktywny |
| Ustawa o ochronie zdrowia psychicznego | Dz.U. 2024 poz. 917 t.j. ze zm. | `mod-ustawa-zdrowie-psychiczne` | ✅ aktywny |
| Ustawa o zawodach lekarza i lekarza dentysty | Dz.U. 2026 poz. 37 t.j. ze zm. | `mod-ustawa-zawod-lekarza` | ✅ aktywny |
| Ustawa o izbach lekarskich | Dz.U. 2021 poz. 1342 t.j. ze zm. | `mod-ustawa-zawod-lekarza` — odpowiedzialność zawodowa | ✅ aktywny |
| Ustawa o zawodach pielęgniarki i położnej | Dz.U. 2026 poz. 1628 t.j. ze zm. | `mod-ustawa-pielegniarka-polozna` | ✅ aktywny |
| Ustawa o samorządzie pielęgniarek i położnych | Dz.U. 2025 poz. 1760 t.j. ze zm. | `mod-ustawa-pielegniarka-polozna` — odpowiedzialność zawodowa | ✅ aktywny |
| Ustawa o medycynie laboratoryjnej | Dz.U. 2025 poz. 1295 t.j. ze zm. | `mod-ustawa-diagnostyka-laboratoryjna` | ✅ aktywny |
| Ustawa o wyrobach medycznych | Dz.U. 2024 poz. 1620 t.j. (akt pierwotny: Dz.U. 2022 poz. 974) | `mod-wyroby-medyczne` | ✅ aktywny; fresh gate |
| Ustawa o produktach biobójczych | Dz.U. 2026 poz. 1502 t.j. ze zm. | `mod-ustawa-produkty-biobojcze` | ✅ aktywny |
| Ustawa o badaniach klinicznych produktów leczniczych stosowanych u ludzi | Dz.U. 2026 poz. 2 t.j. + rozporządzenie (UE) nr 536/2014 | `mod-ustawa-badania-kliniczne` | ✅ aktywny |
| Prawo oświatowe | Dz.U. 2026 poz. 820 t.j. ze zm. | `mod-ustawa-oswiata-szkolnictwo-wyzsze` + `mod-prawa-ucznia` | ✅ aktywny; temporal gate zmian po t.j. |
| Prawo o szkolnictwie wyższym i nauce | Dz.U. 2026 poz. 1362 t.j. (stan 10.09.2026; zastąpił 2024/1571; 2026/637 od 1.01.2027 w przypisach t.j.) | `mod-ustawa-oswiata-szkolnictwo-wyzsze` | ✅ aktywny |
| Edukacja specjalna / dostępność | Prawo oświatowe jw. + Dz.U. 2024 poz. 1411 t.j. | `mod-ustawa-edukacja-specjalna-dostepnosc` | ✅ aktywny |
| Ustawa o systemie oświaty — egzamin ósmoklasisty, maturalny i zawodowy | Dz.U. 2025 poz. 881 t.j. ze zm. | `mod-egzamin-osmoklasisty-maturalny` | ✅ aktywny; próg zdania matury — przepisy przejściowe |
| Ustawa o sporcie | Dz.U. 2026 poz. 95 t.j. ze zm. | `mod-ustawa-sport-turystyka-imprezy-masowe` | ✅ aktywny |
| Ustawa o bezpieczeństwie imprez masowych | Dz.U. 2023 poz. 616 t.j. ze zm. | `mod-ustawa-sport-turystyka-imprezy-masowe` | ✅ aktywny |
| Ustawa o imprezach turystycznych i powiązanych usługach turystycznych | Dz.U. 2026 poz. 925 t.j. ze zm. | `mod-ustawa-sport-turystyka-imprezy-masowe` | ✅ aktywny |
| Ustawa o jakości handlowej artykułów rolno-spożywczych / IJHARS | Dz.U. 2023 poz. 1980 t.j. ze zm. | `mod-ustawa-rolne-zywnosc-weterynaria` | ✅ aktywny |
| ARiMR / WPR / PROW | właściwe akty bieżące | `mod-ustawa-rolne-zywnosc-weterynaria` | ✅ aktywny; fresh gate |
| Ustawa o bezpieczeństwie żywności i żywienia | Dz.U. 2026 poz. 1399 t.j. (✅ RZĄD 1 2026-10-31; po t.j.: Dz.U. 2026 poz. 1814 — art. 29a, od 1.01.2027) | `mod-ustawa-bezpieczenstwo-zywnosci` | ✅ aktywny |
| Ustawa o Inspekcji Weterynaryjnej | Dz.U. 2024 poz. 12 t.j. ze zm. | `mod-ustawa-inspekcja-weterynaryjna` | ✅ aktywny |
| Zdrowie / hodowla / dobrostan zwierząt | ustawa z 21.11.2025 o zdrowiu zwierząt Dz.U. 2025 poz. 1795 (w mocy 18.03.2026, cz. 18.12.2025; zastąpiła dawny reżim weterynaryjny — akty uchylone i wykonawcze czytać u źródła) ✅ [VER] 2026-10-06 ELI; pozostałe właściwe ustawy krajowe i akty UE na dzień sprawy | `mod-ustawa-hodowla-zdrowie-zwierzat` | ✅ aktywny; fresh gate |
| Zezwolenia hodowlane / gatunki / gatunki inwazyjne | właściwe ustawy krajowe + CITES / rozporządzenie (WE) nr 338/97 | `mod-ustawa-hodowla-zezwolenia-gatunki` | ✅ aktywny; fresh gate |
| Ustawa o izbach aptekarskich | Dz.U. 2025 poz. 1693 t.j. ze zm. | `mod-ustawa-aptekarz-zawod` | ✅ aktywny |
| Ustawa o zawodzie lekarza weterynarii i izbach lekarsko-weterynaryjnych | Dz.U. 2026 poz. 125 t.j. ze zm. | `mod-ustawa-lekarz-weterynarii-zawod` | ✅ aktywny |
| Psycholog — aktualnie obowiązujący reżim zawodowy | akt obowiązujący na dzień sprawy | `mod-ustawa-psycholog-zawod` | ✅ aktywny; temporal gate |
| Zawody prawnicze pokrewne występujące w sprawach DR-10 | właściwe ustawy korporacyjne | `mod-ustawa-zawody-prawnicze-pokrewne` + routing DR-12/DR-06 | ✅ routing |
| Ustawa o systemie informacji w ochronie zdrowia (SIM, EDM, IKP, rejestry medyczne) | Dz.U. 2026 poz. 1304 t.j.; zm. Dz.U. 2025 poz. 1705 (art. 3 ust. 3 pkt 11, art. 5, art. 24) od 1.01.2027; Dz.U. 2026 poz. 1814 (m.in. art. 9b uchylony, 11f–11h) od 1.01.2027 ✅ [VER: ELI DU/2026/1304 text.pdf, RZĄD 1, 2026-10-20] | `mod-ustawa-system-informacji-ochrona-zdrowia-SIOZ` | ✅ NOWY 2026-10-20 |

### Akty spoza map — uzupełnienie (plan P1, ELI 2026-12-02)

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Krajowa Sieć Kardiologiczna, Karta e-KOK | Dz.U. 2025 poz. 779 (akt pierwotny, w życie 2.07.2025; e-KOK obowiązkowa od 1.01.2028) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-Krajowa-Siec-Kardiologiczna` | 🟢 B; fresh gate (system KSK, obwieszczenie) |
| Nazwy pochodzenia, oznaczenia geograficzne, GTS, lista produktów tradycyjnych | Dz.U. 2023 poz. 588 (akt pierwotny, w życie 28.04.2023) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-nazwy-pochodzenia-oznaczenia-geograficzne` | 🟢 B |
| Produkty kosmetyczne | Dz.U. 2018 poz. 2227 (akt pierwotny, bez zmian) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-produkty-kosmetyczne` | 🟢 B |
| Przepisy wprowadzające ustawę - Prawo o szkolnictwie wyższym i nauce | Dz.U. 2018 poz. 1669 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR10` | B; intertemporalne |
| Przepisy wprowadzające ustawę o Krajowym Ośrodku Wsparcia Rolnictwa | Dz.U. 2017 poz. 624 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR10` | B; intertemporalne |
| Przepisy wprowadzające ustawę - Prawo oświatowe | Dz.U. 2017 poz. 60 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR10` | B; intertemporalne |
| Przepisy wprowadzające ustawy reformujące system nauki | Dz.U. 2010 poz. 620 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR10` | B; intertemporalne |
| Przepisy wprowadzające ustawę o prawach pacjenta i Rzeczniku Praw Pacjenta, ustawę o akredytacji w ochronie zdrowia oraz ustawę o konsultantach w ochronie zdrowia | Dz.U. 2009 poz. 641 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR10` | B; intertemporalne |
| Przepisy wprowadzające ustawę - Prawo farmaceutyczne, ustawę o wyrobach medycznych oraz ustawę o Urzędzie Rejestracji Produktów Leczniczych, Wyrobów Medycznych i Produktów Biobójczych | Dz.U. 2001 poz. 1382 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR10` | B; intertemporalne |
| Przepisy wprowadzające reformę ustroju szkolnego | Dz.U. 1999 poz. 96 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR10` | B; intertemporalne |


## Reguły runtime

- akty przyszłe, projekty, dawne błędy numerów i zamknięte flagi nie są wpisami stanu bieżącego; ich miejsce to monitoring i dziennik audytowy;
- w prawie farmaceutycznym, sanitarnym, oświatowym, weterynaryjnym, żywnościowym oraz dla dynamicznych aktów UE zawsze obowiązuje fresh gate przed podaniem konkretnego przepisu, daty, strefy, wymogu lub wyjątku;
- `MAPA-AKTOW.md` nie zastępuje `MAPA-POKRYCIA.md`: wskazuje routing, nie stopień kompletności treści.

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2027-01-01 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2027-01-01 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/1999/96 | — (+6 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2001/1382 | — (+8 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2009/641 | — | — | 1 |
| DU/2010/620 | — (+2 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2017/60 | DU/2024/1933 (od 2025-01-11) (+5 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2017/624 | — (+1 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2018/1669 | DU/2023/212 (od 2023-02-15), DU/2023/1672 (od 2023-09-06), DU/2024/124 (od 2024-01-01), DU/2026/1740 (od 2027-01-01) (+10 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2018/2227 | — | — | 1 |
| DU/2019/1026 | DU/2026/187 (od 2026-03-05) | — | 4 |
| DU/2021/36 | DU/2025/1795 (od 2026-03-18) | — | 1 |
| DU/2021/1342 | DU/2023/1234 (od 2023-07-14) | — | 7 |
| DU/2022/974 | akt bazowy — t.j. DU/2024/1620 | — | 1 |
| DU/2022/1816 | — | — | 1 |
| DU/2022/2162 | — | — | 1 |
| DU/2023/588 | — | — | 1 |
| DU/2023/616 | DU/2026/875 (od 2027-01-01) | — | 1 |
| DU/2023/1075 | DU/2025/1795 (od 2026-03-18) | — | 1 |
| DU/2023/1235 | — | — | 1 |
| DU/2023/1692 | DU/2026/1007 (od 2026-08-11), DU/2026/1713 (od 2026-12-31) | — | 3 |
| DU/2023/1980 | DU/2026/1154 (od 2026-09-16) | — | 2 |
| DU/2024/12 | DU/2025/1795 (od 2026-03-18) | — | 5 |
| DU/2024/416 | DU/2026/605 (od 2026-05-21) | — | 8 |
| DU/2024/581 | DU/2026/791 (od 2026-07-01), DU/2026/26 (od 2027-01-01), DU/2026/1804 (od 2027-01-31) | — | 11 |
| DU/2024/917 | DU/2026/187 (od 2028-05-19) | — | 2 |
| DU/2024/1411 | — | — | 1 |
| DU/2024/1620 | — | — | 7 |
| DU/2025/608 | — | — | 1 |
| DU/2025/779 | — | — | 1 |
| DU/2025/881 | DU/2025/1019 (od 2025-08-12), DU/2026/203 (od 2026-03-05), DU/2026/319 (od 2026-06-01) | — | 3 |
| DU/2025/942 | — | — | 1 |
| DU/2025/1295 | DU/2026/1713 (od 2026-12-31) | — | 1 |
| DU/2025/1461 | DU/2025/1537 (od 2026-01-01), DU/2025/1739 (od 2026-01-01), DU/2026/203 (od 2026-03-05), DU/2026/791 (od 2026-07-01), DU/2026/972 (od 2026-08-05), DU/2026/986 (od 2026-08-07), DU/2026/1007 (od 2026-08-11), DU/2026/1556 (od 2026-12-10), DU/2026/1618 (od 2026-12-19), DU/2026/1713 (od 2026-12-31), DU/2026/26 (od 2027-01-01), DU/2026/1540 (od 2027-01-01), DU/2026/1542 (od 2027-01-01), DU/2026/1814 (od 2027-01-01), DU/2026/1804 (od 2027-01-31), DU/2026/1703 (od 2027-06-01), DU/2026/1733 (od 2027-06-19) | — | 13 |
| DU/2025/1675 | DU/2026/92 (od 2026-02-12), DU/2026/791 (od 2026-07-01), DU/2026/1591 (od 2026-12-17), DU/2026/1618 (od 2026-12-19), DU/2026/26 (od 2027-01-01) | — | 5 |
| DU/2025/1693 | — | — | 3 |
| DU/2025/1760 | — | — | 1 |
| DU/2025/1795 | — | — | 5 |
| DU/2026/2 | — | — | 2 |
| DU/2026/37 | DU/2026/203 (od 2026-03-05), DU/2026/791 (od 2026-07-01), DU/2026/1814 (od 2027-01-01) | — | 6 |
| DU/2026/95 | DU/2026/615 (od 2026-05-22) | — | 1 |
| DU/2026/125 | — | — | 1 |
| DU/2026/134 | — | — | 1 |
| DU/2026/149 | DU/2026/1004 (od 2026-08-27) | — | 1 |
| DU/2026/156 | DU/2026/972 (od 2026-08-05), DU/2026/1607 (od 2027-01-04), DU/2026/1804 (od 2027-01-31) | — | 10 |
| DU/2026/253 | DU/2026/791 (od 2026-07-01), DU/2026/1814 (od 2027-01-01) | — | 7 |
| DU/2026/612 | DU/2026/791 (od 2026-07-01), DU/2026/1004 (od 2026-08-27), DU/2026/1079 (od 2026-09-10), DU/2026/1518 (od 2026-12-03), DU/2026/1814 (od 2027-01-01) | — | 12 |
| DU/2026/778 | DU/2026/846 (od 2026-10-01) | — | 1 |
| DU/2026/795 | — | — | 6 |
| DU/2026/820 | DU/2026/982 (od 2026-08-06), DU/2026/904 (od 2026-09-01), DU/2026/1036 (od 2026-09-01), DU/2026/1527 (od 2027-03-01), DU/2026/1733 (od 2027-06-19), DU/2026/1123 (od 2028-01-01), DU/2026/1605 (od 2028-01-01) | — | 3 |
| DU/2026/925 | DU/2026/1006 (od 2026-08-11) | — | 1 |
| DU/2026/942 | DU/2026/1605 (od 2028-01-01) | — | 3 |
| DU/2026/981 | — | — | 4 |
| DU/2026/1274 | — | — | 1 |
| DU/2026/1304 | DU/2026/1814 (od 2027-01-01), DU/2026/1607 (od 2027-01-04) | — | 2 |
| DU/2026/1362 | DU/2026/1742 (od 2027-01-18), DU/2026/1733 (od 2027-06-19), DU/2026/1752 (od 2027-09-22) | — | 3 |
| DU/2026/1399 | DU/2026/1814 (od 2027-01-01) | — | 4 |
| DU/2026/1462 | — | — | 3 |
| DU/2026/1485 | — | — | 3 |
| DU/2026/1502 | — | — | 6 |
| DU/2026/1628 | DU/2026/1814 (od 2027-01-01) | — | 4 |
<!-- migawka:koniec -->
