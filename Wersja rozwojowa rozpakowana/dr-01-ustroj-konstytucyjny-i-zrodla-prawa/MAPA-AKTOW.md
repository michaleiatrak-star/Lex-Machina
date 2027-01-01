# DR-01 — Lokalna Mapa Aktów Prawnych

## Ustrój Konstytucyjny i Źródła Prawa

Mapa runtime pokazuje wyłącznie bieżący stan akt → moduł. Historia napraw, wcześniejsze numery i sesje weryfikacyjne pozostają poza tym plikiem.

| Akt / zakres | Dz.U. / źródło bieżące | Moduł | Status bieżący |
|---|---|---|---|
| Konstytucja RP z 2 kwietnia 1997 r. | Dz.U. 1997 nr 78 poz. 483 ze zm. | `mod-Konstytucja-TK-skarga-konstytucyjna` | 🟢 B+/COV |
| Organizacja i tryb postępowania przed Trybunałem Konstytucyjnym | Dz.U. 2019 poz. 2393 t.j. | `mod-TK-organizacja-postepowanie-current-state-COV` | 🟢 B+/COV |
| Prawo o ustroju sądów powszechnych | Dz.U. 2024 poz. 334 t.j. ze zm. | `mod-USP-ustroj-sadow-powszechnych` | 🟢 B+/COV |
| Ustawa o Sądzie Najwyższym | Dz.U. 2024 poz. 622 t.j. ze zm. | `mod-ustawa-SN-sad-najwyzszy` | 🟢 B+/COV; temporal gate |
| Prawo o ustroju sądów administracyjnych | Dz.U. 2024 poz. 1267 t.j. | `mod-PUSA-current-state-COV` | 🟢 B+/COV |
| Skarga na naruszenie prawa strony do rozpoznania sprawy bez nieuzasadnionej zwłoki | Dz.U. 2023 poz. 1725 t.j. | `mod-przewleklosc-current-state-COV` | 🟢 B+/COV |
| Ustawa o Krajowej Radzie Sądownictwa | Dz.U. 2024 poz. 1186 t.j. | `mod-KRS-current-state-COV` | 🟢 B+/COV |
| Ustrój władzy — KRS / Rada Ministrów / Prezydent / odpowiedzialność konstytucyjna (moduł przekrojowy) | Konstytucja + właściwe bieżące ustawy ustrojowe | `mod-ustawa-KRS-i-ustroj-wladzy` | ✅ aktywny; każdy akt fresh gate |
| Ustawa o Radzie Ministrów | Dz.U. 2025 poz. 780 t.j. ze zm. | `mod-Rada-Ministrow-current-state-COV` | 🟢 B+/COV |
| Wykonywanie mandatu posła i senatora | Dz.U. 2026 poz. 1282 t.j. | `mod-mandat-posla-senatora-current-state-COV` | 🟢 B+/COV |
| Partie polityczne | Dz.U. 2023 poz. 1215 t.j. | `mod-partie-polityczne-current-state-COV` | 🟢 B+/COV |
| Referendum ogólnokrajowe | Dz.U. 2025 poz. 300 t.j. | `mod-ustawa-partie-polityczne-referendum` | 🟢 operacyjny |
| Zasady techniki prawodawczej | Dz.U. 2026 poz. 300 t.j. | `mod-ZTP-przepisy-przejsciowe-doktryna` | 🟢 operacyjny |
| Specustawy / lex specialis — graf zależności | zakres doktrynalny + aktualne akty szczególne | `mod-specustawy-lex-specialis-graf-zaleznosci` | 🟢 operacyjny; akt szczególny zawsze fresh gate |
| Stany nadzwyczajne i sytuacje kryzysowe | rodzina aktualnych ustaw ustrojowych i kryzysowych | `mod-stany-nadzwyczajne-sytuacje-kryzysowe` | 🟢 operacyjny; każdy akt i temporalność fresh gate |

## Reguła użycia

- Konstytucja nie ma tekstu jednolitego; korzystaj z publikacji pierwotnej z uwzględnieniem zmian.
- Dla ustaw ustrojowych i proceduralnych przed konkretnym powołaniem wykonaj fresh gate do ELI/ISAP.
- Stan temporalny każdej jednostki ustala się na dzień sprawy; przed powołaniem wykonaj fresh gate.
- `B+/COV` nie oznacza `FULL`.

### Akty spoza map — uzupełnienie (plan P1, ELI 2026-12-02)

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Przepisy wprowadzające ustawę o organizacji i trybie postępowania przed Trybunałem Konstytucyjnym oraz ustawę o statusie sędziów Trybunału Konstytucyjnego | Dz.U. 2016 poz. 2074 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR01` | B; intertemporalne |
| Przepisy wprowadzające ustawę - Kodeks wyborczy | Dz.U. 2011 poz. 113 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR01` | B; intertemporalne |
| Przepisy wprowadzające ustawę o orderach i odznaczeniach, uchylające przepisy o tytułach honorowych oraz zmieniające niektóre ustawy | Dz.U. 1992 poz. 451 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR01` | B; intertemporalne |

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2027-01-01 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2027-01-01 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/1992/451 | — (+2 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2011/113 | — (+5 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2016/2074 | — (+1 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2017/1928 | — | — | 1 |
| DU/2018/1422 | DU/2026/26 (od 2027-01-01) | — | 1 |
| DU/2018/2120 | — | — | 1 |
| DU/2019/2393 | — | — | 2 |
| DU/2023/1215 | — | — | 2 |
| DU/2023/1725 | — | — | 1 |
| DU/2024/334 | DU/2024/1907 (od 2025-01-01), DU/2025/526 (od 2025-05-07), DU/2025/820 (od 2025-07-25), DU/2025/1609 (od 2025-12-09), DU/2025/1172 (od 2026-03-01), DU/2025/1178 (od 2026-03-01), DU/2026/370 (od 2026-04-03), DU/2026/1621 (od 2026-12-19), DU/2026/26 (od 2027-01-01), DU/2026/1123 (od 2028-01-01) | — | 1 |
| DU/2024/622 | DU/2026/26 (od 2027-01-01), DU/2026/1123 (od 2028-01-01) | — | 1 |
| DU/2024/1186 | — | — | 2 |
| DU/2024/1267 | — | — | 1 |
| DU/2025/112 | — | — | 1 |
| DU/2025/300 | — | — | 1 |
| DU/2025/472 | DU/2026/1791 (od 2027-01-13) | — | 1 |
| DU/2025/780 | DU/2026/160 (od 2026-02-27) | — | 2 |
| DU/2026/300 | — | — | 2 |
| DU/2026/574 | DU/2026/815 (od 2026-07-04), DU/2026/1206 (od 2027-01-11) | — | 1 |
| DU/2026/1261 | — | — | 1 |
| DU/2026/1282 | — | — | 2 |
| DU/2026/1342 | DU/2026/1466 (od 2026-11-21) | — | 1 |
| DU/2026/1543 | — | — | 1 |
<!-- migawka:koniec -->
