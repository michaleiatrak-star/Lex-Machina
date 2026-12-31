# DR-14 — Lokalna Mapa Aktów Prawnych

## Prawo UE, Międzynarodowe, Prawa Człowieka

Mapa runtime pokazuje wyłącznie bieżący stan akt → moduł. Historia weryfikacji i napraw pozostaje poza tym plikiem.

| Akt / zakres | Źródło bieżące | Moduł | Status bieżący |
|---|---|---|---|
| TUE + TFUE — prawo pierwotne UE | EUR-Lex, wersje skonsolidowane 15.03.2025 | `mod-TFUE-TUE-prawo-pierwotne-UE` | 🟢 B+/COV; fresh gate do EUR-Lex |
| Karta Praw Podstawowych UE | EUR-Lex | `mod-KPP-karta-praw-podstawowych-UE` | 🟢 operacyjny |
| Europejska Konwencja Praw Człowieka | Dz.U. 1993 nr 61 poz. 284 ze zm. + źródła Rady Europy | `mod-EKPC-ETPC-prawa-czlowieka` | 🟢 operacyjny; termin i dopuszczalność zawsze fresh gate |
| Bruksela Ia 1215/2012 | EUR-Lex | `mod-KPC-egzekucja-transgraniczna-UE` | 🟢 operacyjny |
| KPC — egzekucja transgraniczna | Dz.U. 2026 poz. 468 t.j. | `mod-KPC-egzekucja-transgraniczna-UE` | 🟢 operacyjny |
| Rzym I 593/2008 + Rzym II 864/2007 | EUR-Lex | `mod-PMPP-prawo-prywatne-miedzynarodowe` | 🟢 operacyjny |
| Prawo prywatne międzynarodowe | Dz.U. 2023 poz. 503 t.j. | `mod-PMPP-prawo-prywatne-miedzynarodowe` | 🟢 operacyjny |
| Rozporządzenie spadkowe 650/2012 | EUR-Lex | `mod-PMPP-prawo-prywatne-miedzynarodowe` | 🟢 operacyjny |
| Bruksela IIb 2019/1111 | EUR-Lex | `mod-KPC-egzekucja-transgraniczna-UE` | 🟢 operacyjny |
| Konwencja haska 1980 — uprowadzenie dziecka | HCCH | `mod-PMPP-prawo-prywatne-miedzynarodowe` | 🟢 operacyjny |
| Konwencja haska 2007 — alimenty transgraniczne | HCCH | `mod-PMPP-prawo-prywatne-miedzynarodowe` | 🟢 operacyjny |
| MPPOiP | Dz.U. 1977 nr 38 poz. 167 | `mod-ONZ-pakty-prawa-czlowieka` | 🟢 operacyjny |
| MPPGSiK | Dz.U. 1977 nr 38 poz. 169 | `mod-ONZ-pakty-prawa-czlowieka` | 🟢 operacyjny |
| CRPD | Dz.U. 2012 poz. 1169 | `mod-ONZ-pakty-prawa-czlowieka` | 🟢 operacyjny |
| Traktat Waszyngtoński (NATO) | Dz.U. 2000 poz. 970 ✅ [VER] RZĄD 1 2026-10-09 (ELI, obwieszczenie odczytane) | `mod-NATO-umowy-miedzynarodowe` | 🟢 operacyjny |
| SOFA NATO | Dz.U. 2000 nr 21 poz. 257 | `mod-NATO-umowy-miedzynarodowe` | 🟢 operacyjny |
| Zasady pobytu wojsk obcych na terytorium RP | Dz.U. 2024 poz. 1770 t.j. | `mod-NATO-umowy-miedzynarodowe` | 🟢 operacyjny |
| Rejestr źródeł prawa i lifecycle | moduł metodyczny | `mod-rejestr-zrodla-prawa-lifecycle` | 🟢 operacyjny |
| Mały ruch graniczny — rama UE 1931/2006 + 1342/2011 | EUR-Lex | `mod-maly-ruch-graniczny` | 🟢 operacyjny; stan praktyczny fresh gate |
| MRG Polska–Ukraina | Dz.U. 2009 nr 103 poz. 858 | `mod-maly-ruch-graniczny` | 🟢 akt zmapowany; zastosowanie praktyczne fresh gate |
| MRG Polska–Ukraina — Drugi protokół (art. 4 pobyt do 90 dni, art. 9/9a opłaty, Załączniki 1 i 4) | Dz.U. 2016 poz. 664 | `mod-maly-ruch-graniczny` | 🟢 treść odczytana ze skanu 2026-10-04i; fresh gate |
| MRG Polska–Rosja / obwód kaliningradzki | Dz.U. 2012 poz. 814 | `mod-maly-ruch-graniczny` | 🟡 status wykonywania wymaga fresh gate |
| MRG Polska–Białoruś | dokumentacja ratyfikacyjna / urzędowa | `mod-maly-ruch-graniczny` | 🟡 status wejścia w życie i praktyki wymaga fresh gate |
| Kontrola niektórych inwestycji (FDI screening) | Dz.U. 2026 poz. 47 t.j.; po t.j. (ELI 2026-10-12): 2026/815 (w mocy 4.07.2026) | `mod-inwestycje-transgraniczne-FDI-BIT` | 🟢 operacyjny |
| BIT/ISDS, w tym intra-UE | traktaty, EUR-Lex, orzecznictwo TSUE | `mod-inwestycje-transgraniczne-FDI-BIT` | 🟡 status konkretnego BIT zawsze fresh gate |
| Konwencja wiedeńska o prawie traktatów (KWPT) | Dz.U. 1990 nr 74 poz. 439 | `mod-rejestr-zrodla-prawa-lifecycle` + `shared/MIEDZYNARODOWE-GATES.md` (MG-1, MG-2) | 🟢 akt zmapowany; ELI ma tylko stronę tytułową, tekst w bazie traktatowej MSZ |
| Konwencja wiedeńska o stosunkach dyplomatycznych | Dz.U. 1965 nr 37 poz. 232 | `mod-konwencje-wiedenskie-dyplomatyczne-konsularne` | 🟢 B+/COV |
| Konwencja wiedeńska o stosunkach konsularnych | Dz.U. 1982 nr 13 poz. 98 | `mod-konwencje-wiedenskie-dyplomatyczne-konsularne` | 🟢 B+/COV |
| Konwencja dotycząca statusu uchodźców | Dz.U. 1991 nr 119 poz. 515 | `mod-konwencja-genewska-uchodzcy-1951-protokol-1967` | 🟢 B+/COV |
| Protokół dotyczący statusu uchodźców | Dz.U. 1991 nr 119 poz. 517 | `mod-konwencja-genewska-uchodzcy-1951-protokol-1967` | 🟢 B+/COV |

## Reguła użycia

- Prawo UE: przed konkretnym powołaniem sprawdź wersję obowiązującą w EUR-Lex, w tym datę konsolidacji i temporalność.
- Umowy międzynarodowe: osobno sprawdź obowiązywanie wobec Polski, zastrzeżenia, protokoły i ewentualne zawieszenie stosowania.
- BIT/ISDS i mały ruch graniczny są zakresami szczególnie podatnymi na zmianę stanu praktycznego; mapa nie zastępuje bieżącej weryfikacji.
- `B+/COV` nie oznacza `FULL`.

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2026-12-25 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2026-12-25 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/1997/483 | — (+2 ogłoszonych przed 2023 r.) | — | 8 |
| DU/2019/1461 | DU/2026/912 (od 2026-07-31) | — | 1 |
| DU/2020/127 | — | — | 5 |
| DU/2023/503 | — | — | 3 |
| DU/2024/1770 | — | — | 1 |
| DU/2025/1079 | DU/2025/1794 (od 2026-01-01), DU/2026/203 (od 2026-03-05), DU/2026/1646 (od 2026-12-23) | — | 3 |
| DU/2025/1714 | DU/2026/1296 (od 2026-11-06) | — | 1 |
| DU/2026/47 | DU/2026/815 (od 2026-07-04) | — | 1 |
| DU/2026/468 | DU/2026/473 (od 2026-07-08), DU/2026/830 (od 2026-07-08), DU/2026/1003 (od 2026-10-28), DU/2026/1046 (od 2026-11-05), DU/2026/1296 (od 2026-11-06), DU/2026/1608 (od 2027-01-03) | — | 5 |
| DU/2026/862 | — | — | 2 |
| DU/2026/1730 | DU/2026/1733 (od 2027-01-02) | — | 1 |
<!-- migawka:koniec -->
