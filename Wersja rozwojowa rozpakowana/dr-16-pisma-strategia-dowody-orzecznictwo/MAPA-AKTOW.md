# DR-16 — Lokalna Mapa Aktów Prawnych

## Pisma, strategia, dowody, orzecznictwo

Mapa runtime zawiera wyłącznie bieżące przypisanie **akt / narzędzie → moduł**. Historia korekt, projektów audytowych i zamkniętych flag pozostaje poza runtime.

| Akt / narzędzie | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| KPC — przesłuchanie świadków | Dz.U. 2026 poz. 468 t.j. ze zm. | `prawo-polskie-v2/krajowe/shared/PRZESLUCHANIE-SWIADKOW-KPC.md` | ✅ aktywny; fresh gate; kanoniczna lokalizacja |
| KPC — e-doręczenia / portal sądowy | jw. | `mod-KPC-e-doreczenia-portal-sadowy` | ✅ aktywny; fresh gate |
| KPC — procedury UE / TSUE / ETPC | KPC jw. + właściwe akty UE i EKPC | `mod-KPC-procedury-UE-TSUE-ETPC` | ✅ aktywny; fresh gate |
| KPC — arbitraż sportowy i dyscyplinarny | KPC jw., część V + akty szczególne | `mod-KPC-arbitraz-sportowy-dyscyplinarny` | ✅ aktywny |
| KPC — wzory pism procesowych | KPC jw. | `mod-KPC-wzory-pism-procesowych` | ✅ aktywny; fresh gate |
| KPC — odtworzenie zaginionych / zniszczonych akt | KPC jw. | `mod-KPC-odtworzenie-akt-zaginionych-zniszczonych` | ✅ aktywny |
| Prawo prasowe / media | Dz.U. 2018 poz. 1914 t.j. ze zm. | `mod-ustawa-prawo-prasowe-media` | ✅ aktywny; fresh gate |
| Konstytucja — prawa i wolności procesowe | Konstytucja RP, Dz.U. 1997 nr 78 poz. 483 ze zm. | `mod-Konstytucja-prawa-i-wolnosci-procesowe` | ✅ aktywny |
| Archiwa i dokumentacja | Dz.U. 2026 poz. 1519 t.j. ze zm. | `mod-ustawa-archiwa-dokumentacja` | ✅ aktywny |
| Obywatelstwo polskie | Dz.U. 2025 poz. 1611 t.j. ze zm. | `mod-ustawa-obywatelstwo-paszporty-ewidencja` | ✅ aktywny |
| Dokumenty paszportowe | Dz.U. 2026 poz. 196 t.j. ze zm. | `mod-ustawa-obywatelstwo-paszporty-ewidencja` | ✅ aktywny |
| Ewidencja ludności | Dz.U. 2026 poz. 384 t.j. ze zm. | `mod-ustawa-obywatelstwo-paszporty-ewidencja` | ✅ aktywny |
| Kontroler kompletności prawa | narzędzie metodyczne | `mod-narzedzie-kontroler-kompletnosci` | ✅ aktywny |
| Kalkulatory procesowe | narzędzie metodyczne | `mod-narzedzie-kalkulatory` | ✅ aktywny |

## Reguły runtime

- każdy fizyczny moduł DR-16 pozostaje jawnie rejestrowany w tej mapie zgodnie z `check_rejestracja_modulow.py`; zakres przeniesiony do `shared` nie pozostawia lokalnej kopii `mod-*`;
- mapy nie przechowują historii napraw numerów, wyników dawnych projektów katalogowania ani zamkniętych flag;
- przy KPC, procedurach UE i danych rejestrowych obowiązuje fresh gate do właściwego publikatora przed użyciem konkretnej jednostki, terminu lub wymogu;
- narzędzia metodyczne nie są źródłami prawa.

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2026-12-25 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2026-12-25 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/1997/483 | — (+2 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2018/1914 | — | — | 1 |
| DU/2019/2393 | — | — | 1 |
| DU/2022/902 | DU/2025/1844 (od 2026-07-01) | — | 1 |
| DU/2022/1258 | — | — | 1 |
| DU/2022/1722 | DU/2024/96 (od 2024-01-26), DU/2024/1222 (od 2024-11-10), DU/2026/1003 (od 2026-10-28), DU/2026/1296 (od 2026-11-06) | — | 1 |
| DU/2023/616 | DU/2026/875 (od 2027-01-01) | — | 1 |
| DU/2024/334 | DU/2024/1907 (od 2025-01-01), DU/2025/526 (od 2025-05-07), DU/2025/820 (od 2025-07-25), DU/2025/1609 (od 2025-12-09), DU/2025/1172 (od 2026-03-01), DU/2025/1178 (od 2026-03-01), DU/2026/370 (od 2026-04-03), DU/2026/1621 (od 2026-12-19), DU/2026/26 (od 2027-01-01), DU/2026/1123 (od 2028-01-01) | — | 1 |
| DU/2024/1696 | — | — | 1 |
| DU/2025/296 | — | — | 1 |
| DU/2025/1611 | — | — | 1 |
| DU/2025/1753 | DU/2026/1206 (od 2027-01-11) | — | 1 |
| DU/2026/3 | DU/2026/507 (od 2026-10-14), DU/2026/1600 (od 2026-12-18) | — | 1 |
| DU/2026/95 | DU/2026/615 (od 2026-05-22) | — | 1 |
| DU/2026/196 | DU/2026/1733 (od 2027-06-19) | — | 1 |
| DU/2026/384 | DU/2026/1206 (od 2027-01-11), DU/2026/1656 (od 2027-01-12), DU/2026/1733 (od 2027-06-19) | — | 1 |
| DU/2026/393 | — | — | 1 |
| DU/2026/468 | DU/2026/473 (od 2026-07-08), DU/2026/830 (od 2026-07-08), DU/2026/1003 (od 2026-10-28), DU/2026/1046 (od 2026-11-05), DU/2026/1296 (od 2026-11-06), DU/2026/1608 (od 2027-01-03) | — | 6 |
| DU/2026/795 | — | — | 1 |
| DU/2026/1245 | — | — | 1 |
| DU/2026/1519 | — | — | 1 |
<!-- migawka:koniec -->
