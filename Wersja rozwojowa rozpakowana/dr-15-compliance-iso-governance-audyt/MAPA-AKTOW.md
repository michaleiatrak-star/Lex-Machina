# DR-15 — Lokalna Mapa Aktów Prawnych

## Compliance, ISO, governance, audyt

Mapa runtime zawiera wyłącznie bieżące przypisanie **akt / norma → moduł**. Historia korekt i zamkniętych flag pozostaje poza runtime.

| Akt / norma | Bieżące źródło | Moduł / routing | Status runtime |
|---|---|---|---|
| Prawo zamówień publicznych — obronność i bezpieczeństwo | Dz.U. 2026 poz. 793 t.j. ze zm. | `mod-PZP-zamowienia-obronne-bezpieczenstwa` | ✅ aktywny; fresh gate |
| Ustawa AML — nadzór finansowy / instytucje obowiązane | Dz.U. 2025 poz. 644 t.j. ze zm. | `mod-AML-nadzor-finansowy-instytucje` | ✅ aktywny; fresh gate |
| Karta Nauczyciela + Prawo o szkolnictwie wyższym — compliance pracodawcy | KN: Dz.U. 2026 poz. 515 t.j. ze zm.; PSWiN: Dz.U. 2026 poz. 1362 t.j. (stan 10.09.2026) | `mod-ustawa-nauczyciele-uczelnie` | ✅ aktywny; fresh gate |
| Ustawa o ochronie sygnalistów | Dz.U. 2024 poz. 928 ze zm. | `mod-ustawa-sygnalisci` | ✅ aktywny |
| Ustawa o ograniczeniu prowadzenia działalności gospodarczej przez osoby pełniące funkcje publiczne | Dz.U. 2026 poz. 1705 t.j. (ELI 2026-12-18) | `mod-ustawa-antykorupcyjna-1997-ograniczenia` | ✅ aktywny; fresh gate |
| ISO 37001 — anti-bribery management | aktualna wersja normy ISO | `mod-ISO-37001-antykorupcja` | ✅ aktywny; norma fresh gate |
| ISO/IEC 27001 — information security management | aktualna wersja normy ISO/IEC | `mod-ISO-27001-bezpieczenstwo-informacji` | ✅ aktywny; norma fresh gate |
| ISO/IEC 42001 — AI management system | aktualna wersja normy ISO/IEC | `mod-ISO-42001-AI-management` | ✅ aktywny; norma fresh gate |
| ISO 37301 — compliance management systems | aktualna wersja normy ISO | `mod-ISO-37301-compliance-management` | ✅ aktywny; norma fresh gate |
| DORA — compliance sektora finansowego | rozporządzenie (UE) 2022/2554 | `mod-DORA-compliance-sektor-finansowy` | ✅ aktywny; EUR-Lex fresh gate |

### Akty spoza map — uzupełnienie (plan P1, ELI 2026-12-02)

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Dostępność produktów i usług (EAA) — obowiązki podmiotów gospodarczych, nadzór rynku | Dz.U. 2024 poz. 731 (akt pierwotny, w życie 28.06.2025) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-dostepnosc-produktow-uslug-EAA` | 🟢 B; okres przejściowy do 28.06.2030 |


## Reguły runtime

- każdy fizyczny moduł DR-15 pozostaje jawnie rejestrowany w tej mapie zgodnie z `check_rejestracja_modulow.py`;
- mapy nie przechowują dawnych numerów, opisów korekt, flag ani historii sesji;
- przy normach ISO/IEC zawsze sprawdź aktualne wydanie/licencjonowane źródło; przy aktach prawnych — właściwy publikator urzędowy;
- status runtime wskazuje routing, nie kompletność treści ani certyfikację zgodności organizacji.

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2027-01-02 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2027-01-02 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/2019/1781 | DU/2026/252 (od 2026-04-03), DU/2026/548 (od 2026-07-23), DU/2026/1003 (od 2026-10-28) | — | 4 |
| DU/2024/731 | — | — | 1 |
| DU/2024/928 | — | — | 4 |
| DU/2024/1822 | DU/2026/516 (od 2026-04-30) | — | 1 |
| DU/2025/644 | DU/2025/1669 (od 2026-06-30), DU/2026/875 (od 2027-01-01), DU/2026/1801 (od 2027-01-01), DU/2026/1206 (od 2027-01-11) | — | 3 |
| DU/2026/20 | DU/2026/252 (od 2026-04-03), DU/2026/815 (od 2026-07-04), DU/2026/1003 (od 2026-10-28), DU/2026/1206 (od 2027-01-11) | — | 4 |
| DU/2026/515 | DU/2026/1744 (od 2027-01-01), DU/2026/1527 (od 2028-01-01) | — | 1 |
| DU/2026/793 | DU/2026/1347 (od 2026-12-01), DU/2026/1542 (od 2027-01-01) | — | 4 |
| DU/2026/935 | DU/2026/1206 (od 2026-09-29), DU/2026/1003 (od 2026-10-28), DU/2026/1098 (od 2027-01-01), DU/2026/1801 (od 2027-10-01) | — | 5 |
| DU/2026/1245 | — | — | 1 |
| DU/2026/1342 | DU/2026/1466 (od 2026-11-21) | — | 4 |
| DU/2026/1362 | DU/2026/1742 (od 2027-01-18), DU/2026/1733 (od 2027-06-19), DU/2026/1752 (od 2027-09-22) | — | 1 |
| DU/2026/1705 | — | — | 2 |
<!-- migawka:koniec -->
