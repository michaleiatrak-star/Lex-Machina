# DR-08 — Lokalna Mapa Aktów Prawnych — stan bieżący

**Stan operacyjny:** 2026-08-28  
**Zasada:** mapa runtime zawiera wyłącznie aktualny akt, aktualny moduł i bieżący status. Historia weryfikacji i napraw pozostaje w dzienniku audytu/changelogu.

| Akt / zakres | Aktualna podstawa | Moduł wejściowy | Status bieżący |
|---|---|---|---|
| samorząd gminny | Dz.U. 2026 poz. 662 t.j.; po t.j.: 2026/912 art. 65 (art. 10b ust. 1, od 31.07.2026), ⏳ 2026/1273 (od 30.03.2027) ✅ [VER] ELI 2026-11-11 | `mod-JST-ustroj-samorzad-gminny-powiatowy-wojewodztwa.md` | 🟢 B+ / COV |
| samorząd powiatowy | Dz.U. 2025 poz. 1684 t.j.; po t.j.: 2026/252, 2026/912 art. 70 (od 31.07.2026) ✅ [VER] ELI 2026-11-11 | `mod-ustawa-samorzad-powiatowy.md` | 🟢 B+ / COV |
| samorząd województwa | Dz.U. 2026 poz. 720 t.j. | `mod-ustawa-samorzad-wojewodztwa.md` | 🟢 B+ / COV |
| wojewoda i administracja rządowa w województwie | Dz.U. 2025 poz. 428 t.j. | `mod-wojewoda-administracja-rzadowa-current-state-COV.md` | 🟢 B+ / COV |
| nadzór wojewody i RIO nad JST | USG/USP/USW + właściwe przepisy szczególne | `mod-nadzor-wojewody-RIO-legalnosc-uchwal.md` | 🟢 operacyjne |
| skargi na akty prawa miejscowego | PPSA + właściwa ustawa ustrojowa | `mod-skargi-na-prawo-miejscowe-WSA-NSA.md` | 🟢 operacyjne |
| statuty i regulaminy JST | właściwa ustawa ustrojowa + aktualny akt lokalny | `mod-procedury-JST-statuty-regulaminy.md` | 🟢 operacyjne |
| ogłaszanie aktów normatywnych i dzienniki urzędowe | Dz.U. 2019 poz. 1461 t.j.; po t.j.: 2026/912 art. 71 (art. 13 pkt 2a — akty prawa miejscowego związku metropolitalnego, od 31.07.2026) ✅ [VER] ELI 2026-11-11 | `mod-dzienniki-urzedowe-BIP-publikacja.md` | 🟢 operacyjne; fresh gate przed powołaniem |
| kontrola w administracji rządowej | Dz.U. 2026 poz. 158 t.j. | `mod-kontrola-administracji-inspekcje.md` | 🟢 operacyjne; inspekcje sektorowe routowane do lex specialis |
| akty porządkowe | właściwe przepisy USG/USP/USW | `mod-akty-porzadkowe-bezpieczenstwo-lokalne.md` | 🟢 operacyjne |
| lokalne dane publiczne | RODO + UDIP + przepisy lokalne | `mod-lokalne-dane-publiczne-RODO-BIP.md` | 🟢 operacyjne |
| planowanie przestrzenne — MPZP/WZ | Dz.U. 2026 poz. 538 t.j.; po t.j.: 2026/781, 2026/864, 2026/912 art. 73 ✅ [VER] ELI 2026-11-11 | `mod-MPZP-WZ-planowanie-przestrzenne.md` | 🟢 operacyjne |
| lokalne podatki i opłaty | Dz.U. 2025 poz. 707 t.j. + aktualna uchwała lokalna | `mod-lokalne-podatki-oplaty-taryfy.md` | 🟢 operacyjne |
| dochody JST | akt pierwotny Dz.U. 2024 poz. 1572; t.j. Dz.U. 2026 poz. 1252 t.j. ✅ [VER] RZĄD 1 2026-10-09 (ELI, obwieszczenie odczytane) (⛔ obejmuje 2026/875 — w życie 1.01.2027) | `mod-ustawa-dochody-JST.md` | 🟢 operacyjne; fresh gate |
| zarządzanie kryzysowe | Dz.U. 2026 poz. 574 t.j.; po t.j.: 2026/815, 2026/1206 art. 15 (od 11.01.2027) ✅ [VER] 2026-10-09 | `mod-ustawa-zarzadzanie-kryzysowe.md` | 🟢 operacyjne; temporal gate |
| ochrona ludności i obrona cywilna | Dz.U. 2024 poz. 1907 (ustawa, brak t.j.) ze zm. 2026/646, 2026/815; 2025/1705 od 1.01.2027 ✅ [VER] 2026-10-09 | `mod-ustawa-zarzadzanie-kryzysowe.md` | 🟢 operacyjne; stan po wejściu zmian z 2026 r. |
| publiczny transport zbiorowy | Dz.U. 2026 poz. 1231 t.j. | `mod-ustawa-komunalne-wod-kan-transport-czystosc.md` | 🟢 operacyjne |
| referendum lokalne | Dz.U. 2025 poz. 472 t.j. | `mod-ustawa-referendum-lokalne.md` | 🟢 operacyjne |
| związek metropolitalny w województwie pomorskim | Dz.U. 2026 poz. 912 (ustawa, w mocy od 31.07.2026; związek powstaje z dniem wejścia w życie rozporządzenia RM — brak w ELI na 2026-11-11) ✅ [VER] ELI 2026-11-11 | `mod-zwiazki-metropolitalne.md` | 🟢 operacyjne; fresh gate (istnienie związku) |
| związek metropolitalny w województwie śląskim | Dz.U. 2025 poz. 186 t.j.; po t.j.: 2026/912 art. 81 (od 31.07.2026); utworzenie: rozporządzenie RM Dz.U. 2017 poz. 1290 ✅ [VER] ELI 2026-11-11 | `mod-zwiazki-metropolitalne.md` | 🟢 operacyjne |
| pracownicy samorządowi | Dz.U. 2024 poz. 1135 t.j. | `mod-ustawa-pracownicy-samorzadowi.md` | 🟢 operacyjne |
| utrzymanie czystości i porządku w gminach | Dz.U. 2025 poz. 733 t.j.; po t.j.: 2026/912 art. 68 (od 31.07.2026) ✅ [VER] ELI 2026-11-11 | `mod-ustawa-komunalne-wod-kan-transport-czystosc.md` | 🟢 operacyjne |
| zbiorowe zaopatrzenie w wodę i odprowadzanie ścieków | Dz.U. 2024 poz. 757 t.j. (ostatnia znana zmiana: Dz.U. 2026 poz. 605) | `mod-ustawa-komunalne-wod-kan-transport-czystosc.md` | 🟢 operacyjne |
| ochrona zabytków | Dz.U. 2024 poz. 1292 t.j. | `mod-ustawa-zabytki-rewitalizacja.md` | 🟢 operacyjne; fresh gate |
| rewitalizacja | Dz.U. 2024 poz. 278 t.j.; po t.j.: 2026/912 art. 80 (od 31.07.2026) ✅ [VER] ELI 2026-11-11 | `mod-ustawa-zabytki-rewitalizacja.md` | 🟢 operacyjne |
| cmentarze i chowanie zmarłych | Dz.U. 2025 poz. 1590 t.j. | `mod-ustawa-zabytki-rewitalizacja.md` | 🟢 operacyjne |
| drogi publiczne — SPP/ŚSPP | Dz.U. 2025 poz. 889 t.j.; po t.j.: zm. Dz.U. 2026 poz. 815 art. 2 (w mocy 4.07.2026) i Dz.U. 2026 poz. 982 (w mocy 21.09.2026 — brzmienie art. 13/13b/13f czytać u źródła) ✅ [VER] 2026-10-06 ELI | `mod-UDP-strefy-platnego-parkowania.md` | 🟢 operacyjne |

## Weryfikacja w źródle urzędowym — 2026-09-01h

Wszystkie 21 pozycji sprawdzono w żywym rejestrze ELI
(`api.sejm.gov.pl/eli/acts/...`) ✅ [VER: 2026-09-01].

| Co sprawdzono | Wynik |
|---|---|
| Numer istnieje i ma status `obowiązujący` | **21/21** |
| Tytuł aktu odpowiada zakresowi z kolumny „Akt / zakres" (kontrola podmiany, klasa F-149) | **17/17 obwieszczeń** |
| Wskazany t.j. jest NAJNOWSZYM obowiązującym dla swojego aktu | **17/17** |
| Akty z nowelizacjami ogłoszonymi PO dacie t.j. | **nie oznaczane w mapie** — patrz „Gdzie sprawdzić nowelizacje" niżej |

⛔ **Dlaczego mapa tego nie oznacza.** Wersja z 2026-09-01h wpisywała przy każdej
pozycji liczbę nowelizacji po t.j. W ciągu jednego dnia trzy z nich rozjechały
się z rejestrem, bo liczba rośnie z każdą publikacją Dz.U. Druga wersja
(09-01j) usunęła liczby, zostawiając sam znacznik ⚠️ — i to też cofnięto,
z mocniejszego powodu: **znacznik przy jednych pozycjach twierdzi coś o
pozostałych.** Wiersz bez ⚠️ czyta się jako „tu t.j. wystarczy", a to jest
zdanie o stanie rejestru na dzień oznaczania, nie na dzień użycia mapy.
Milczenie mapy jest uczciwsze niż jej nieaktualne zapewnienie.

## Gdzie sprawdzić nowelizacje po tekście jednolitym

Mapa podaje, KTÓRY akt jest podstawą. Czy sam tekst jednolity wystarczy,
rozstrzyga się w źródle, w momencie użycia:

| Co | Gdzie |
|---|---|
| lista nowelizacji dla konkretnego t.j. | `api.sejm.gov.pl/eli/acts/DU/{rok}/{poz}/references` → sekcja **„Nowelizacje po tekście jednolitym"** |
| kontrola uzupełniająca (sekcja bywa niepełna) | akty zmieniające aktu bazowego z datą promulgacji późniejszą niż data t.j. — ustalenie F-155 |
| pełna procedura | `prawo-polskie-v2/krajowe/shared/PRAWO-HARDGATE.md` → KROK 2C |
| bramka, która zatrzyma zamiatanie | `audyt-systemu-v4/scripts/check_wyjatek_gate_eli.py` (F-153) |
| bieżąca lista takich pozycji w całym repozytorium | `audyt-systemu-v4/scripts/check_nowelizacje_po_tj.py` (T24) |

## Fresh gate

Przed podaniem konkretnego artykułu, terminu, kwoty, kompetencji albo skutku prawnego sprawdź aktualny tekst w ELI/ISAP oraz — gdy sprawa tego wymaga — aktualny akt prawa miejscowego. `MAPA-AKTOW.md` nie przechowuje historii audytu ani przyszłych zmian jako prawa obowiązującego.

⛔ Akt prawa miejscowego (uchwała rady gminy, MPZP, taryfa) NIE ma numeru Dz.U.
i nie ma go w tej mapie z założenia. Ścieżka odczytu: `prawo-polskie-v2/krajowe/shared/PRAWO-HARDGATE.md`
→ ŚCIEŻKA B-L, publikator `dziennikiurzedowe.gov.pl`.

### Akty spoza map — uzupełnienie (plan P1, ELI 2026-12-02)

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Przepisy wprowadzające ustawy reformujące administrację publiczną | Dz.U. 1998 poz. 872 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR08` | B; intertemporalne |
| Przepisy wprowadzające ustawę o samorządzie terytorialnym i ustawę o pracownikach samorządowych | Dz.U. 1990 poz. 191 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR08` | B; intertemporalne |

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2027-01-01 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2027-01-01 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/1990/191 | — (+14 ogłoszonych przed 2023 r.) | — | 1 |
| DU/1998/872 | DU/2024/1572 (od 2024-10-25) (+14 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2019/1461 | DU/2026/912 (od 2026-07-31) | — | 8 |
| DU/2019/1781 | DU/2026/252 (od 2026-04-03), DU/2026/548 (od 2026-07-23), DU/2026/1003 (od 2026-10-28) | — | 1 |
| DU/2022/902 | DU/2025/1844 (od 2026-07-01) | — | 8 |
| DU/2024/278 | DU/2026/912 (od 2026-07-31) | — | 1 |
| DU/2024/757 | DU/2026/605 (od 2026-05-21) | — | 3 |
| DU/2024/1135 | — | — | 1 |
| DU/2024/1194 | DU/2026/252 (od 2026-04-03) | — | 1 |
| DU/2024/1292 | DU/2025/1168 (od 2026-02-26), DU/2026/483 (od 2026-04-16), DU/2025/1673 (od 2026-06-03), DU/2024/1907 (od 2027-01-01), DU/2026/875 (od 2027-01-01), DU/2026/1799 (od 2028-01-01) | — | 1 |
| DU/2024/1638 | DU/2025/702 (od 2025-06-14), DU/2025/1260 (od 2025-10-07), DU/2026/246 (od 2026-03-17) | — | 1 |
| DU/2024/1907 | DU/2026/646 (od 2026-05-29), DU/2026/815 (od 2026-07-04), DU/2025/1705 (od 2027-01-01) | — | 3 |
| DU/2025/7 | — | — | 7 |
| DU/2025/112 | — | — | 1 |
| DU/2025/176 | — | — | 1 |
| DU/2025/186 | DU/2026/912 (od 2026-07-31) | — | 1 |
| DU/2025/428 | — | — | 12 |
| DU/2025/472 | DU/2026/1791 (od 2027-01-13) | — | 1 |
| DU/2025/707 | DU/2026/1354 (od 2027-01-01), DU/2026/1542 (od 2027-12-31) | — | 2 |
| DU/2025/733 | DU/2026/912 (od 2026-07-31) | — | 2 |
| DU/2025/889 | DU/2026/815 (od 2026-07-04), DU/2026/982 (od 2026-09-21) | — | 1 |
| DU/2025/1344 | DU/2026/875 (od 2027-01-01) | — | 1 |
| DU/2025/1590 | — | — | 1 |
| DU/2025/1684 | DU/2026/252 (od 2026-04-03), DU/2026/912 (od 2026-07-31) | — | 7 |
| DU/2025/1691 | — | — | 7 |
| DU/2026/143 | DU/2026/846 (od 2026-06-26) | — | 5 |
| DU/2026/158 | — | — | 2 |
| DU/2026/538 | DU/2026/781 (od 2026-07-01), DU/2026/912 (od 2026-07-31), DU/2026/864 (od 2026-10-01) | — | 3 |
| DU/2026/574 | DU/2026/815 (od 2026-07-04), DU/2026/1206 (od 2027-01-11) | — | 3 |
| DU/2026/662 | DU/2026/912 (od 2026-07-31), DU/2026/1273 (od 2027-03-30) | — | 10 |
| DU/2026/720 | — | — | 8 |
| DU/2026/1231 | — | — | 1 |
| DU/2026/1252 | — | — | 3 |
| DU/2026/1311 | — | — | 1 |
| DU/2026/1372 | DU/2026/1775 (od 2027-01-07) | — | 1 |
| DU/2026/1447 | DU/2026/1556 (od 2026-12-10), DU/2026/1590 (od 2027-01-01) | — | 1 |
| DU/2026/1484 | DU/2026/1542 (od 2027-01-01) | — | 1 |
<!-- migawka:koniec -->
