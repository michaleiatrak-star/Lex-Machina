# DR-05 — Lokalna Mapa Aktów Prawnych

## Prawo administracyjne i sądownictwo administracyjne

Mapa runtime zawiera wyłącznie bieżące przypisanie **akt → moduł**. Historia zmian, wcześniejsze błędy numerów i zamknięte flagi należą do `audyt-systemu-v4/references/AUDIT-JOURNAL.md` / `CHANGELOG.md`.

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Kodeks postępowania administracyjnego (KPA) | Dz.U. 2025 poz. 1691 t.j. ze zm. | `mod-KPA-current-state-COV.md` + `mod-KPA-postepowanie-administracyjne` + rodzina modułów KPA | 🟢 B+/COV |
| KPA — decyzja administracyjna i odwołanie | jw. | `mod-KPA-decyzja-i-odwolanie` | ✅ aktywny |
| KPA — zawieszenie, dowody i rozprawa administracyjna | jw. | `mod-KPA-mechanizmy-w-toku-sprawy` | ✅ aktywny |
| KPA — tryby nadzwyczajne, bezczynność, przewlekłość i strategia | jw. | `mod-KPA-tryby-nadzwyczajne-i-strategia` | ✅ aktywny |
| Prawo o postępowaniu przed sądami administracyjnymi (PPSA) | Dz.U. 2026 poz. 143 t.j. ze zm. | `mod-KPA-postepowanie-administracyjne` + rodzina modułów PPSA | 🟢 B+/COV |
| PPSA — pozostałe działy / pokrycie przekrojowe | jw. | `mod-PPSA-uzupelnienie-pokrycia-2026` | 🟡 B+ |
| PPSA — terminy, kasacja, koszty i prawo pomocy | jw. | `mod-PPSA-terminy-kasacja-prawo-pomocy` | ✅ aktywny |
| PPSA — posiedzenia sądowe | jw. | `mod-PPSA-posiedzenia-sadowe-rozdzial-7` | ✅ aktywny |
| PPSA — orzeczenia sądowe | jw. | `mod-PPSA-orzeczenia-sadowe-rozdzial-10` | ✅ aktywny |
| Ustawa o postępowaniu egzekucyjnym w administracji (UPEA) | Dz.U. 2026 poz. 1311 t.j. (obwieszczenie z 1.09.2026, ogł. 9.10.2026; obejmuje zm. 2026/516, 739 i 1003; art. 17 § 1a w dwóch brzmieniach — dotychczasowym do 27.10.2026 i nadanym art. 116 ustawy 2026/1003 od 28.10.2026 (odnośniki 13–14 t.j.); brak zmian po t.j. (ELI 2026-10-12, obwieszczenie odczytane)) | `mod-UPEA-egzekucja-administracyjna` | ✅ aktywny |
| Ustawa o dostępie do informacji publicznej (UDIP) | Dz.U. 2022 poz. 902 t.j. ze zm. | `mod-UDIP-dostep-informacji-publicznej` | ✅ aktywny |
| Ustawa o otwartych danych i ponownym wykorzystywaniu informacji sektora publicznego | Dz.U. 2023 poz. 1524 t.j. ze zm. | `mod-UDIP-dostep-informacji-publicznej` | ✅ aktywny |
| Ustawa o cudzoziemcach | Dz.U. 2025 poz. 1079 t.j. ze zm. | `mod-ustawa-cudzoziemcy` | ✅ aktywny; fresh gate |
| Ustawa o warunkach dopuszczalności powierzania pracy cudzoziemcom | Dz.U. 2026 poz. 1603 t.j. (akt pierwotny Dz.U. 2025 poz. 621; ELI 2026-12-16) | `mod-ustawa-cudzoziemcy-zatrudnianie` | ✅ aktywny; fresh gate |
| Ustawa o nabywaniu nieruchomości przez cudzoziemców (zezwolenie MSWiA, promesa, udziały spółki z nieruchomością) | Dz.U. 2017 poz. 2278 t.j.; zm. 2026/1099 (w mocy 19.11.2026) ✅ [VER] ELI 2026-12-31 | `mod-ustawa-nabywanie-nieruchomosci-cudzoziemcy` | ✅ aktywny; kwalifikatory |
| Ustawa o udzielaniu cudzoziemcom ochrony na terytorium RP + rozporządzenia (UE) 2024/1348, 2024/1347, 2024/1351 (stosowane od 12.06.2026) | Dz.U. 2026 poz. 862 t.j.; EUR-Lex | `mod-ustawa-cudzoziemcy` | ✅ aktywny; fresh gate |
| Reżim ochrony czasowej obywateli Ukrainy po zmianach z 2026 r. | ustawy właściwe dla ochrony cudzoziemców i pracy cudzoziemców; temporalność sprawdzana na dzień zdarzenia | `mod-ustawa-cudzoziemcy` + `mod-ustawa-cudzoziemcy-zatrudnianie` | ✅ routing aktualny; fresh gate |
| Ustawa o skardze na naruszenie prawa strony do rozpoznania sprawy bez nieuzasadnionej zwłoki | Dz.U. 2023 poz. 1725 t.j. | `mod-ustawa-skargi-przewleklosc-dostep-sadu` + DR-01 `mod-przewleklosc-current-state-COV.md` | 🟢 B+/COV |
| Ustawa o Rzeczniku Praw Obywatelskich | Dz.U. 2024 poz. 1264 t.j. | `mod-ustawa-RPO` | 🟢 B+/COV |
| Ustawa o Rzeczniku Praw Dziecka | Dz.U. 2023 poz. 292 t.j. | `mod-ustawa-RPD` | 🟢 B+/COV |
| Ustawa o samorządowych kolegiach odwoławczych | Dz.U. 2018 poz. 570 t.j. ze zm. | `mod-ustawa-SKO` | ✅ aktywny |
| Ustawa o kontroli w administracji rządowej | Dz.U. 2026 poz. 158 t.j. | `mod-ustawa-kontrola-administracji` | ✅ aktywny |
| Ustawa o wojewodzie i administracji rządowej w województwie | Dz.U. 2025 poz. 428 t.j. | `mod-ustawa-wojewoda-administracja-rzadowa` + DR-08 `mod-wojewoda-administracja-rzadowa-current-state-COV.md` | 🟢 B+/COV |
| Ustawa o petycjach | Dz.U. 2018 poz. 870 t.j. ze zm. | `mod-ustawa-petycje` | ✅ aktywny |
| KPA art. 156 § 2a + ustawa reprywatyzacyjna | KPA jw. + Dz.U. 2021 poz. 795 t.j. ze zm. | `mod-ustawa-zaskarzanie-decyzji-wlasnosci` | ✅ aktywny |
| Ustawa o zapewnianiu dostępności osobom ze szczególnymi potrzebami | Dz.U. 2024 poz. 1411 t.j. | `mod-ustawa-dostepnosc-niepelnosprawni` | ✅ aktywny |
| Ustawa o ochronie sygnalistów | Dz.U. 2024 poz. 928 ze zm. | `mod-ustawa-sygnalisci` | ✅ aktywny |

### Akty spoza map — uzupełnienie (plan P1, ELI 2026-12-02)

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Eurodac — udział RP (rozporządzenie 2024/1358) | Dz.U. 2026 poz. 760 (akt pierwotny, w życie 12.06.2026) ✅ [VER] ELI 2026-12-02 | `mod-ustawy-Eurodac-EES-systemy-UE-granica` | 🟢 B |
| System Wjazdu/Wyjazdu (EES) — udział RP | Dz.U. 2024 poz. 1688 (akt pierwotny, w życie z dniem z decyzji KE; zm. 2025/1794 art. 9) ✅ [VER] ELI 2026-12-02 | `mod-ustawy-Eurodac-EES-systemy-UE-granica` | 🟢 B; fresh gate (data uruchomienia) |
| Ustawa o Karcie Polaka | Dz.U. 2026 poz. 76 t.j. ✅ [VER] ELI 2026-12-19 | `mod-ustawa-karta-polaka` | ✅ aktywny; kwalifikatory |
| Przepisy wprowadzające ustawę - Prawo o ustroju sądów administracyjnych i ustawę - Prawo o postępowaniu przed sądami administracyjnymi | Dz.U. 2002 poz. 1271 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR05` | B; intertemporalne |
| Przepisy wprowadzające ustawy reformujące funkcjonowanie gospodarki i administracji publicznej | Dz.U. 1996 poz. 497 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR05` | B; intertemporalne |


## Reguły runtime

- mapa nie przechowuje informacji typu `NAPRAWIONE`, `ZAMKNIĘTE`, `NOWY`, dawnych numerów ani opisów sesji audytowych;
- każdy fizyczny moduł DR-05 pozostaje jawnie rejestrowany w tej mapie zgodnie z `check_rejestracja_modulow.py`;
- przy cudzoziemcach, ochronie czasowej i aktach często nowelizowanych obowiązuje fresh gate do ELI/ISAP przed użyciem konkretnego przepisu, terminu lub statusu temporalnego;
- status `COV` oznacza udokumentowaną mapę struktury i routingu, nie kompletność artykuł-po-artykule (`FULL`).

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2026-12-31 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2026-12-31 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/1996/497 | — (+2 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2002/1271 | — (+13 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2017/2278 | DU/2026/1099 (od 2026-11-19), DU/2026/1542 (od 2027-12-31) | — | 1 |
| DU/2018/570 | — | — | 1 |
| DU/2018/870 | — | — | 1 |
| DU/2022/902 | DU/2025/1844 (od 2026-07-01) | — | 1 |
| DU/2023/292 | — | — | 1 |
| DU/2023/1725 | — | — | 1 |
| DU/2024/928 | — | — | 1 |
| DU/2024/1264 | — | — | 1 |
| DU/2024/1411 | — | — | 1 |
| DU/2024/1688 | DU/2025/1794 (od 2025-12-18) | — | 1 |
| DU/2025/428 | — | — | 1 |
| DU/2025/621 | akt bazowy — t.j. DU/2026/1603 | — | 2 |
| DU/2025/1079 | DU/2025/1794 (od 2026-01-01), DU/2026/203 (od 2026-03-05), DU/2026/1646 (od 2026-12-23) | — | 1 |
| DU/2025/1158 | — | — | 1 |
| DU/2025/1691 | — | — | 28 |
| DU/2026/76 | — | — | 1 |
| DU/2026/90 | — | — | 1 |
| DU/2026/143 | DU/2026/846 (od 2026-06-26) | — | 25 |
| DU/2026/158 | — | — | 1 |
| DU/2026/760 | — | — | 1 |
| DU/2026/862 | — | — | 1 |
| DU/2026/1311 | — | — | 3 |
| DU/2026/1603 | — | — | 2 |
<!-- migawka:koniec -->
