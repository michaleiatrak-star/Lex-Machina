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
| Prawa dziecka: Konwencja o prawach dziecka (+ protokoły: konflikty zbrojne, handel dziećmi; poprawka do art. 43) | Dz.U. 1991 nr 120 poz. 526; Dz.U. 2007 nr 91 poz. 608; Dz.U. 2007 nr 76 poz. 494; Dz.U. 2000 nr 2 poz. 11 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Dyskryminacja rasowa (CERD) | Dz.U. 1969 nr 25 poz. 187 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Dyskryminacja kobiet (CEDAW) + protokół fakultatywny; prawa polityczne kobiet | Dz.U. 1982 nr 10 poz. 71; Dz.U. 2004 nr 248 poz. 2484; Dz.U. 1955 nr 16 poz. 86 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Zakaz tortur: konwencja ONZ + protokół fakultatywny; konwencja europejska + protokoły 1 i 2 | Dz.U. 1989 nr 63 poz. 378; Dz.U. 2007 nr 30 poz. 192; Dz.U. 1995 nr 46 poz. 238; Dz.U. 2000 nr 21 poz. 261 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Protokół fakultatywny do MPPOiP (skarga indywidualna do Komitetu Praw Człowieka) | Dz.U. 1994 nr 23 poz. 80 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Protokoły do EKPC: 1 i 4, 6, 7, 11, 13, 14, 15; osoby uczestniczące w postępowaniu przed ETPC | Dz.U. 1995 nr 36 poz. 175; Dz.U. 2001 nr 23 poz. 266; Dz.U. 2003 nr 42 poz. 364; Dz.U. 1998 nr 147 poz. 962; Dz.U. 2014 poz. 1155; Dz.U. 2010 nr 90 poz. 587; Dz.U. 2021 poz. 1879; Dz.U. 2013 poz. 177 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Europejska Karta Społeczna (1961) | Dz.U. 1999 nr 8 poz. 67 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Karta Narodów Zjednoczonych i Statut MTS | Dz.U. 1947 nr 23 poz. 90 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Rzymski Statut MTK; ludobójstwo | Dz.U. 2003 nr 78 poz. 708; Dz.U. 1952 nr 2 poz. 9 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Konwencje genewskie o ochronie ofiar wojny (1949) | Dz.U. 1956 nr 38 poz. 171 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Przemoc wobec kobiet i przemoc domowa (Stambuł); ochrona dzieci przed wykorzystywaniem seksualnym (Lanzarote) | Dz.U. 2015 poz. 961; Dz.U. 2015 poz. 608 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Niewolnictwo, handel ludźmi, wymuszone zaginięcia | Dz.U. 1931 nr 4 poz. 21; Dz.U. 1963 nr 33 poz. 185; Dz.U. 1952 nr 41 poz. 278; Dz.U. 2025 poz. 457 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Zgoda na małżeństwo i najniższy wiek małżeński | Dz.U. 1965 nr 9 poz. 53 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Ochrona danych: Konwencja 108 + protokół dodatkowy | Dz.U. 2003 nr 3 poz. 25; Dz.U. 2006 nr 3 poz. 15 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Mniejszości narodowe — konwencja ramowa | Dz.U. 2002 nr 22 poz. 209 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Europejska Karta Samorządu Terytorialnego | Dz.U. 1994 nr 124 poz. 607 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Środowisko: dostęp do informacji, udział społeczeństwa, dostęp do sprawiedliwości (Aarhus) | Dz.U. 2003 nr 78 poz. 706 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| MOP: praca przymusowa (nr 29, 105) | Dz.U. 1959 nr 20 poz. 122; Dz.U. 1959 nr 39 poz. 240 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| MOP: wolność związkowa i rokowania zbiorowe (nr 87, 98) | Dz.U. 1958 nr 29 poz. 125; Dz.U. 1958 nr 29 poz. 126 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| MOP: równe wynagrodzenie (nr 100), dyskryminacja (nr 111) | Dz.U. 1955 nr 38 poz. 238; Dz.U. 1961 nr 42 poz. 218 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| MOP: praca dzieci (nr 138, 182) | Dz.U. 1978 nr 12 poz. 53; Dz.U. 2004 nr 139 poz. 1474 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Konwencja haska 1980 — uprowadzenie dziecka | Dz.U. 1995 nr 108 poz. 528 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Konwencja haska 1996 — odpowiedzialność rodzicielska i ochrona dzieci | Dz.U. 2010 nr 172 poz. 1158 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Piecza nad dzieckiem (Luksemburg 1980); wykonywanie praw dzieci; dziecko pozamałżeńskie | Dz.U. 1996 nr 31 poz. 134; Dz.U. 2000 nr 107 poz. 1128; Dz.U. 1999 nr 79 poz. 888 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Przysposobienie: Haga 1993, konwencja europejska 1967 | Dz.U. 2000 nr 39 poz. 448; Dz.U. 1999 nr 99 poz. 1157 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Alimenty: Nowy Jork 1956, Haga 1973 (uznawanie; prawo właściwe) | Dz.U. 1961 nr 17 poz. 87; Dz.U. 2000 nr 2 poz. 13; Dz.U. 2000 nr 39 poz. 444 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Apostille — zniesienie legalizacji dokumentów (Haga 1961) | Dz.U. 2005 nr 112 poz. 938 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Dowody za granicą (Haga 1970); dostęp do wymiaru sprawiedliwości (Haga 1980) | Dz.U. 2000 nr 50 poz. 582; Dz.U. 1995 nr 18 poz. 86 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Wypadki drogowe — prawo właściwe (Haga 1971) | Dz.U. 2003 nr 63 poz. 585 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Sprzedaż międzynarodowa towarów (CISG) | Dz.U. 1997 nr 45 poz. 286 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Arbitraż: Nowy Jork 1958, Genewa 1961 | Dz.U. 1962 nr 9 poz. 41; Dz.U. 1964 nr 40 poz. 270 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Sprawy karne: ekstradycja + protokoły, pomoc prawna, przekazywanie skazanych | Dz.U. 1994 nr 70 poz. 307; Dz.U. 1999 nr 76 poz. 854; Dz.U. 1995 nr 51 poz. 279 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Cyberprzestępczość (Budapeszt) | Dz.U. 2015 poz. 728 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |
| Korupcja: konwencja ONZ, prawnokarna i cywilnoprawna Rady Europy | Dz.U. 2007 nr 84 poz. 563; Dz.U. 2005 nr 29 poz. 249; Dz.U. 2004 nr 244 poz. 2443 | `mod-konwencje-wielostronne` | 🟢 obowiązuje (ELI 2026-12-31); strony i zastrzeżenia fresh gate |

## Reguła użycia

- Prawo UE: przed konkretnym powołaniem sprawdź wersję obowiązującą w EUR-Lex, w tym datę konsolidacji i temporalność.
- Umowy międzynarodowe: osobno sprawdź obowiązywanie wobec Polski, zastrzeżenia, protokoły i ewentualne zawieszenie stosowania.
- BIT/ISDS i mały ruch graniczny są zakresami szczególnie podatnymi na zmianę stanu praktycznego; mapa nie zastępuje bieżącej weryfikacji.
- `B+/COV` nie oznacza `FULL`.

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2027-01-01 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2027-01-01 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/1997/483 | — (+2 ogłoszonych przed 2023 r.) | — | 9 |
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
