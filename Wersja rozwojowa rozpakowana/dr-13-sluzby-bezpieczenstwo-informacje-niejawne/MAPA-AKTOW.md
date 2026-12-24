# DR-13 — Lokalna Mapa Aktów Prawnych

## Służby, bezpieczeństwo, informacje niejawne

Mapa runtime zawiera wyłącznie bieżące przypisanie **akt / zakres → moduł**. Historia korekt numerów, zamknięte flagi i opisy sesji audytowych pozostają poza runtime.

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Ustawa o Policji | Dz.U. 2025 poz. 636 t.j. z późn. zm. (po t.j. (ELI 2026-10-12) 12 zmian, m.in. 2026/646, 2026/815 w mocy 4.07.2026, 2026/1281 w mocy 31.10.2026 — art. 19) | `mod-ustawa-policja` | ✅ aktywny; fresh gate |
| Ustawa o Straży Granicznej | Dz.U. 2026 poz. 367 t.j. z późn. zm. (po t.j. (ELI 2026-10-12): 2026/646, 2026/815 w mocy 4.07.2026, 2026/821, 2026/864, 2026/1123, 2026/1281 w mocy 31.10.2026 — art. 9e) | `mod-ustawa-straz-graniczna` | ✅ aktywny; fresh gate |
| Ustawa o Żandarmerii Wojskowej | Dz.U. 2026 poz. 159 t.j.; po t.j. (ELI 2026-10-12): 2026/815 (w mocy 4.07.2026), 2026/1281 (w mocy 31.10.2026 — art. 31) | `mod-ustawa-zandarmeria-wojskowa` | ✅ aktywny |
| Ustawa o ABW oraz AW | Dz.U. 2026 poz. 937 t.j. ze zm. (⚡ art. 27 — kontrola operacyjna: zm. 2026/1281 art. 5, w mocy 31.10.2026) | `mod-ustawa-ABW-AW-CBA-sluzby-specjalne` | ✅ aktywny; fresh gate |
| Ustawa o CBA | Dz.U. 2025 poz. 712 t.j. ze zm. (⚡ art. 17 — kontrola operacyjna: zm. 2026/1281 art. 6, w mocy 31.10.2026) | `mod-ustawa-ABW-AW-CBA-sluzby-specjalne` | ✅ aktywny |
| Ustawa o SOP | **Dz.U. 2026 poz. 1761 t.j.** (obwieszczenie 19.11.2026, ogł. 22.12.2026, stan na 8.11.2026; [VER] RZĄD 1 2026-12-23 — metadane; treść w ELI 2026-12-23 jeszcze niedostępna, moduły porównano z poprzednim t.j. 2025/34 i zmianami 2025/179–2026/1281; 2026/1123 od 1.01.2028) | `mod-ustawa-ABW-AW-CBA-sluzby-specjalne` | ✅ aktywny |
| Ustawa o działaniach antyterrorystycznych | Dz.U. 2025 poz. 194 t.j.; po t.j.: 2026/815 (od 4.07.2026), 2026/1517 (od 3.12.2026) | `mod-ustawa-ABW-AW-CBA-sluzby-specjalne` | ✅ aktywny; fresh gate |
| Ustawa o SKW oraz SWW | Dz.U. 2026 poz. 157 t.j. ze zm. (⚡ art. 31 — kontrola operacyjna: zm. 2026/1281 art. 7, w mocy 31.10.2026) | `mod-ustawa-SKW-SWW` | ✅ aktywny; fresh gate |
| Kontrola operacyjna — nadzór sądu i prokuratora (Policja, SG, ŻW, ABW, CBA, SKW/SWW, KAS, SOP) | Dz.U. 2026 poz. 1281 (ustawa z 4.09.2026; w mocy 31.10.2026; art. 11 — kontrola zarządzona wcześniej) | `mod-ustawa-sluzby-operacyjne-retencja-danych` | ✅ aktywny; fresh gate |
| Ustawa o ochronie informacji niejawnych | Dz.U. 2025 poz. 1209 t.j. ze zm. | `mod-ustawa-informacje-niejawne` | ✅ aktywny |
| Ustawa o obronie Ojczyzny | Dz.U. 2026 poz. 1730 t.j.; po t.j.: 2026/1733 (od 2.01.2027); ujęte w t.j. jako przyszłe: 2026/26 (od 1.01.2027), 2026/1123 (od 1.01.2028) | `mod-ustawa-obrona-ojczyzny-mobilizacja` | ✅ aktywny; fresh gate |
| Ustawa o ochronie ludności i obronie cywilnej | Dz.U. 2024 poz. 1907 (brak t.j.); zm. (ELI 2026-10-12): 2025/1705, 2026/646, 2026/815 (w mocy 4.07.2026) | `mod-ustawa-zarzadzanie-kryzysowe-obrona-cywilna` | ✅ aktywny; fresh gate |
| Program Ochrony Ludności i Obrony Cywilnej 2025–2026 | M.P. 2025 poz. 541 | `mod-ustawa-zarzadzanie-kryzysowe-obrona-cywilna` | ✅ aktywny; programowy fresh gate |
| KOZZiD — osoby z zaburzeniami psychicznymi stwarzające zagrożenie | Dz.U. 2022 poz. 1689 t.j. ze zm. | `mod-ustawa-szczegolne-srodki-zabezpieczajace` | ✅ aktywny |
| Ustawa o środkach przymusu bezpośredniego i broni palnej | Dz.U. 2026 poz. 244 t.j.; po t.j. (ELI 2026-10-12): 2026/737, 2026/815 (w mocy 4.07.2026) | `mod-ustawa-policja` | ✅ aktywny; fresh gate |
| Prawo komunikacji elektronicznej — retencja danych / działania służb | Dz.U. 2024 poz. 1221 (brak t.j.); zm. (ELI 2026-10-12): 2025/637, 2025/820, 2026/252, 2026/815 (w mocy 4.07.2026), 2026/1296 | `mod-ustawa-sluzby-operacyjne-retencja-danych` + routing DR-11 | ✅ aktywny; fresh gate |
| Ustawa o Państwowej Straży Pożarnej | Dz.U. 2026 poz. 1473 t.j.; ⏳ 2026/1123 art. 5 (art. 105b, 105e) od 1.01.2028 | `mod-ustawa-PSP-OSP-ochrona-przeciwpozarowa` | ✅ aktywny; ELI 2026-11-11 |
| Ustawa o ochronie przeciwpożarowej | Dz.U. 2025 poz. 188 t.j.; po t.j. (ELI 2026-10-12): 2026/815 (w mocy 4.07.2026) | `mod-ustawa-PSP-OSP-ochrona-przeciwpozarowa` | ✅ aktywny |
| Ustawa o ochotniczych strażach pożarnych | Dz.U. 2025 poz. 244 t.j. ze zm. | `mod-ustawa-PSP-OSP-ochrona-przeciwpozarowa` | ✅ aktywny |
| Ustawa o broni i amunicji | Dz.U. 2024 poz. 485 t.j. ze zm. | `mod-BronAmunU-pozwolenia-cofniecie-strzelnice` | ✅ aktywny; temporal/fresh gate |

### Akty spoza map — uzupełnienie (plan P1, ELI 2026-12-02)

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Przepisy wprowadzające ustawę o Straży Marszałkowskiej | Dz.U. 2018 poz. 730 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR13` | B; intertemporalne |
| Przepisy wprowadzające ustawę o Służbie Kontrwywiadu Wojskowego oraz Służbie Wywiadu Wojskowego | Dz.U. 2006 poz. 711 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR13` | B; intertemporalne |


## Reguły runtime

- każdy fizyczny moduł DR-13 pozostaje jawnie rejestrowany w tej mapie zgodnie z `check_rejestracja_modulow.py`;
- mapy nie przechowują dawnych numerów, opisów napraw, zamkniętych WARN/F-N ani historii sesji;
- przy służbach mundurowych, obronności, broni i retencji danych zawsze sprawdzaj nowelizacje po t.j. przed użyciem konkretnej jednostki;
- status runtime wskazuje aktywne routowanie, a nie kompletność artykuł-po-artykule.

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2026-12-23 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2026-12-23 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/2006/711 | — (+4 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2018/730 | — (+4 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2022/1689 | DU/2026/1713 (od 2026-12-31) | — | 1 |
| DU/2024/485 | DU/2025/1795 (od 2026-03-18), DU/2026/1646 (od 2026-12-23), DU/2026/187 (od 2028-05-19) | — | 1 |
| DU/2024/1907 | DU/2026/646 (od 2026-05-29), DU/2026/815 (od 2026-07-04), DU/2025/1705 (od 2027-01-01) | — | 2 |
| DU/2025/34 | DU/2025/179 (od 2025-02-27), DU/2024/1871 (od 2025-03-19), DU/2025/1366 (od 2025-07-01), DU/2025/1823 (od 2025-07-01), DU/2025/718 (od 2026-01-01), DU/2026/646 (od 2026-06-01), DU/2026/821 (od 2026-06-23), DU/2026/815 (od 2026-07-04), DU/2026/1281 (od 2026-10-31), DU/2026/1123 (od 2028-01-01) | nowszy t.j.: DU/2026/1761 | 4 |
| DU/2025/188 | DU/2026/815 (od 2026-07-04) | — | 1 |
| DU/2025/194 | DU/2026/815 (od 2026-07-04), DU/2026/1517 (od 2026-12-03) | — | 1 |
| DU/2025/244 | DU/2025/900 (od 2026-04-08), DU/2026/426 (od 2026-04-14), DU/2026/180 (od 2026-05-18), DU/2026/1159 (od 2026-09-16) | — | 1 |
| DU/2025/636 | DU/2025/1366 (od 2025-07-01), DU/2025/718 (od 2026-01-01), DU/2026/421 (od 2026-04-14), DU/2026/646 (od 2026-06-01), DU/2026/760 (od 2026-06-12), DU/2026/821 (od 2026-06-23), DU/2026/815 (od 2026-07-04), DU/2026/1004 (od 2026-08-27), DU/2026/864 (od 2026-10-01), DU/2026/1281 (od 2026-10-31), DU/2026/1123 (od 2028-01-01), DU/2026/187 (od 2028-05-19) | — | 7 |
| DU/2025/712 | DU/2025/718 (od 2026-01-01), DU/2026/1281 (od 2026-10-31), DU/2026/1123 (od 2028-01-01) | — | 7 |
| DU/2025/1079 | DU/2025/1794 (od 2026-01-01), DU/2026/203 (od 2026-03-05), DU/2026/1646 (od 2026-12-23) | — | 1 |
| DU/2025/1209 | — | — | 7 |
| DU/2025/1691 | — | — | 7 |
| DU/2026/110 | DU/2026/421 (od 2026-04-14), DU/2026/187 (od 2028-05-19) | — | 1 |
| DU/2026/157 | DU/2026/1281 (od 2026-10-31) | — | 6 |
| DU/2026/159 | DU/2026/815 (od 2026-07-04), DU/2026/1281 (od 2026-10-31) | — | 3 |
| DU/2026/244 | DU/2026/737 (od 2026-06-23), DU/2026/815 (od 2026-07-04) | — | 2 |
| DU/2026/367 | DU/2026/646 (od 2026-06-01), DU/2026/821 (od 2026-06-23), DU/2026/815 (od 2026-07-04), DU/2026/864 (od 2026-10-01), DU/2026/1281 (od 2026-10-31), DU/2026/1646 (od 2026-12-23), DU/2026/1123 (od 2028-01-01) | — | 3 |
| DU/2026/490 | DU/2026/421 (od 2026-04-14), DU/2026/638 (od 2026-05-28), DU/2026/760 (od 2026-06-12), DU/2026/882 (od 2026-07-16), DU/2026/901 (od 2026-07-21), DU/2026/1600 (od 2026-12-18), DU/2026/1657 (od 2027-03-01) | — | 8 |
| DU/2026/574 | DU/2026/815 (od 2026-07-04), DU/2026/1206 (od 2027-01-11) | — | 3 |
| DU/2026/862 | — | — | 1 |
| DU/2026/937 | DU/2026/1003 (od 2026-10-28), DU/2026/1281 (od 2026-10-31), DU/2026/1123 (od 2028-01-01) | — | 8 |
| DU/2026/1342 | DU/2026/1466 (od 2026-11-21) | — | 4 |
| DU/2026/1473 | — | — | 3 |
| DU/2026/1579 | — | — | 1 |
| DU/2026/1730 | DU/2026/1733 (od 2027-01-02) | — | 3 |
<!-- migawka:koniec -->
