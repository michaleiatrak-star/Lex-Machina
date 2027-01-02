# DR-02 — Lokalna Mapa Aktów Prawnych

## Prawo cywilne, rodzinne i gospodarcze

Mapa runtime zawiera wyłącznie bieżące przypisanie **akt / zakres → moduł**. Historia napraw, poprzednie metryki, zamknięte flagi i opisy sesji audytowych pozostają poza runtime.

### Kodeks cywilny i KPC

**KC:** Dz.U. 2026 poz. 795 t.j. ze zm.; ⏳ 2026/507 art. 2 (dodany art. 860 § 3–4 — umowa spółki cywilnej i inne czynności na wzorach w systemie CEIDG) od 1.11.2028 — brzmienie zawarte już w t.j. 2026/795; do tej daty NIE stosować (✅ [VER] RZĄD 1 2026-10-15, ELI)  
**KPC:** Dz.U. 2026 poz. 468 t.j. ze zm.

| Zakres | Moduł / routing | Status runtime |
|---|---|---|
| KC — indeks current-state całego kodeksu; szkoda na osobie: odszkodowanie i zadośćuczynienie za krzywdę | `mod-KC-current-state-COV.md` | 🟢 B+/COV |
| KC — zobowiązania / odpowiedzialność; przedawnienie roszczeń (faktura, cena, należność), odsetki za opóźnienie, odpowiedzialność deliktowa (wyrządzenie szkody, zniszczenie rzeczy, zalanie mieszkania przez sąsiada, odszkodowanie), kara umowna, bezpodstawne wzbogacenie, umowa pożyczki (zwrot pożyczki, pożyczka bez umowy na piśmie, pożyczyłem pieniądze) | `mod-KC-cywilne-zobowiazania-odpowiedzialnosc` | ✅ aktywny; fresh gate |
| KC — konsumenckie; rękojmia i niezgodność towaru z umową (wada, odstąpienie od umowy, samochód używany z cofniętym licznikiem) | `mod-KC-konsumenckie` | ✅ aktywny; fresh gate |
| KC — zlecenie i umowy o świadczenie usług (art. 734–751) | `mod-KC-zlecenie-uslugi` | ✅ aktywny; fresh gate |
| KC — umowy nazwane: sprzedaż między przedsiębiorcami, rękojmia między przedsiębiorcami (kontrahent), dostawa, zamiana, dzierżawa, użyczenie, rachunek bankowy, komis, przewóz, przewoźnik, przesyłka, spedycja, spedytor, ładunek, przechowanie, hotel, rzeczy wniesione, skład, komisant, poręczenie, darowizna, odwołanie darowizny, niewdzięczność, użyczyłem, renta, dożywocie, ugoda | `mod-KC-umowy-nazwane` | ✅ aktywny; fresh gate (dodane 2026-12-19) |
| KC — spadki, część główna | `mod-KC-spadki` | ✅ aktywny |
| KC — zachowek / dział / rozrządzenia | `mod-KC-spadki-zachowek-dzial-rozrzadzenia` | ✅ aktywny |
| KC — długi spadkowe / umowy / transgraniczne | `mod-KC-spadki-dlugi-umowy-transgraniczne` | ✅ aktywny; fresh gate UE |
| KC — ubezpieczenia | `mod-KC-ubezpieczenia` | ✅ aktywny |
| KC — kredyty frankowe (we frankach szwajcarskich, CHF, indeksowane i denominowane) / abuzywność | `mod-KC-kredyty-frankowe` | ✅ aktywny; fresh gate |
| Rzeczy znalezione / zasiedzenie | `mod-rzeczy-znalezione-zasiedzenie` | ✅ aktywny |
| Odpowiedzialność za zwierzę / droga rowerowa | `mod-pies-droga-rowerowa-odpowiedzialnosc.md` | ✅ aktywny; fresh gate |
| KP art. 94³ — mobbing / dyskryminacja (routing przekrojowy) | `mod-KP-art943-mobbing-dyskryminacja` | ✅ aktywny; fresh gate |
| KPC — indeks current-state całego kodeksu | `mod-KPC-current-state-COV.md` | 🟢 B+/COV |
| KPC — art. 162, zastrzeżenie do protokołu | `mod-KPC-art162-zastrzezenie-protokol` | ✅ aktywny; fresh gate |
| KPC — egzekucja / windykacja; dochodzenie należności: nakaz, postępowanie upominawcze i nakazowe, EPU, sprzeciw od nakazu; komornik: skarga na czynności komornika, zajęcie rachunku i wynagrodzenia, licytacja komornicza nieruchomości (egzekucja z nieruchomości, egzekucja z hipoteki po wypowiedzeniu kredytu) (egzekucja z wynagrodzenia za pracę, kwota wolna od zajęcia) | `mod-KPC-egzekucja-windykacja` | ✅ aktywny |
| KPC — prawomocność / granice apelacji | `mod-KPC-prawomocnosc-granice-apelacji` | ✅ aktywny |
| KPC — nieproces, część ogólna | `mod-KPC-nieproces-czesc-ogolna` | ✅ aktywny |
| KPC — uzupełnienie pokrycia | `mod-KPC-uzupelnienie-pokrycia-2026` | 🟡 B+ |
| Pełnomocnicy / aplikanci / skład sądu | `mod-liczba-pelnomocnikow-strona-samodzielna.md` + `mod-sklad-sadu-liczba-sedziow.md` | ✅ aktywny; fresh gate |
| Dobra osobiste (art. 23, 24, 43, 445, 446², 448 KC) — roszczenia, przedawnienie, właściwość, opłata | `mod-KC-dobra-osobiste` | 🟢 B; fresh gate |

### Rodzina i piecza

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Kodeks rodzinny i opiekuńczy — rozwód, separacja, alimenty, alimenty na dziecko, władza rodzicielska, kontakty z dzieckiem | Dz.U. 2026 poz. 236 t.j. ze zm. | `mod-KRO-rodzinne` | 🟢 B+/COV |
| KRO — zawarcie małżeństwa / bigamia / transgraniczne | jw. + właściwe prawo międzynarodowe | `mod-KRO-zawarcie-malzenstwa-bigamia-transgraniczne` | ✅ aktywny; fresh gate |
| KRO — przysposobienie | jw. + Konwencja haska 1993 | `mod-KRO-przysposobienie-adopcja-miedzynarodowa` | ✅ aktywny |
| KRO — opieka i kuratela | jw. | `mod-KRO-opieka-i-kuratela` | ✅ aktywny |
| Ubezwłasnowolnienie / opieka / kuratela | KC/KRO/KPC jw. | `mod-ubezwlasnowolnienie-opieka-kuratela` | ✅ aktywny |
| OZSS | Dz.U. 2018 poz. 708 t.j. ze zm. | `mod-KRO-rodzinne` | ✅ aktywny |
| Piecza zastępcza | Dz.U. 2026 poz. 980 t.j. ze zm. | `mod-piecza-zastepcza-rodzina-zastepcza` | ✅ aktywny |

### Spółki, przedsiębiorcy, restrukturyzacja i rejestry

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Kodeks spółek handlowych | Dz.U. 2024 poz. 18 t.j. ze zm. | `mod-KSH-spolki-handlowe` | ✅ aktywny; fresh gate |
| KSH — wrogie przejęcie / obrona | jw. | `mod-KSH-wrogie-przejecie-obrona-bialy-rycerz` | ✅ aktywny |
| KSH — uzupełnienie pokrycia | jw. | `mod-KSH-uzupelnienie-pokrycia-2026` | 🟡 B |
| KSH — organy sp. z o.o. | jw. | `mod-KSH-organy-spolki-zoo` | ✅ aktywny |
| KSH — spółki osobowe / rada nadzorcza | jw. | `mod-KSH-spolki-osobowe-rada-nadzorcza` | ✅ aktywny |
| Prawo przedsiębiorców — current-state | Dz.U. 2026 poz. 1484 t.j. (obejmuje zm. 2025/1795, 2025/1826, 2026/507) | `mod-Prawo-przedsiebiorcow-current-state-COV.md` + `mod-prawo-przedsiebiorcow` | 🟢 B+/COV |
| Prawo przedsiębiorców — kontrola / koncesje + weksle | jw. + akty wekslowe | `mod-wekslowe-kontrola-przedsiebiorcy-koncesje` | ✅ aktywny |
| Ustawa o CEIDG i Punkcie Informacji dla Przedsiębiorcy | Dz.U. 2026 poz. 30 t.j.; zm. po t.j.: 2026/734 (od 20.06.2026), 2026/507 — etapami: 21.04.2026 (art. 1 pkt 2 lit. a, pkt 46, pkt 53 w zakresie art. 64 ust. 2), 14.10.2026 (zasadnicza część), 1.11.2026 (art. 1 pkt 4 lit. a tiret pierwsze, pkt 43 lit. a), ⏳ 1.11.2028 (m.in. publikacja informacji o spółce cywilnej, art. 42a–42b) ✅ [VER] RZĄD 1 2026-10-15 (ELI) | `mod-prawo-przedsiebiorcow` (routing CEIDG) | ✅ aktywny; fresh gate |
| KRS — Krajowy Rejestr Sądowy (wpis, zmiana członka zarządu, wniosek S24, zwrot wniosku przez referendarza) | Dz.U. 2026 poz. 1505 t.j. ze zm. | `mod-ustawa-KRS-rejestr-sadowy` | 🟢 B+/COV |
| UZNK | Dz.U. 2026 poz. 85 t.j. ze zm. | `mod-ustawa-UZNK-nieuczciwa-konkurencja` | ✅ aktywny |
| Prawo upadłościowe | Dz.U. 2026 poz. 913 t.j. ze zm. | `mod-PrUpad-upadlosc-restrukturyzacja` + rodzina PrUp | ✅ aktywny; fresh gate |
| PrUp — Pełny tekst PrUp, wersje czasowe, indeks artykułów i odczyt ELI | Dz.U. 2026 poz. 913 t.j.; 2026/1206: zmiana art. 452 i 456 od 11.01.2027 | `mod-PrUpad-zrodla-i-wersje` | źródło pełne / workflow B; fresh gate |
| PrUp — Zgłoszenia, braki, zwrot, sprawdzanie, lista i sprzeciw | Dz.U. 2026 poz. 913 t.j.; 2026/1206: zmiana art. 452 i 456 od 11.01.2027 | `mod-PrUpad-wierzytelnosci-235-266` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrUp — Fundusze masy, kategorie, zabezpieczenia i plan podziału | Dz.U. 2026 poz. 913 t.j.; 2026/1206: zmiana art. 452 i 456 od 11.01.2027 | `mod-PrUpad-podzial-335-360` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrUp — Czynności syndyka, wynagrodzenie, sprawozdania, plan i sprzedaż | Dz.U. 2026 poz. 913 t.j.; 2026/1206: zmiana art. 452 i 456 od 11.01.2027 | `mod-PrUpad-syndyk-likwidacja` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrUp — Upadłość konsumencka osoby fizycznej (oddłużenie): tryby konsumenckie, wyłączenia części pierwszej i plan spłaty | Dz.U. 2026 poz. 913 t.j.; 2026/1206: zmiana art. 452 i 456 od 11.01.2027 | `mod-PrUpad-konsument-workflow` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrUp — układ w postępowaniu upadłościowym (art. 266a–266f) | jw. | `mod-PrUpad-uklad-likwidacja-zakonczenie` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrUp — postępowanie międzynarodowe, po śmierci dłużnika, deweloper (art. 378–425s) | jw. | `mod-PrUpad-likwidacja-miedzynarodowe-szczegolne` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrUp — postępowania odrębne: banki, SKOK, banki hipoteczne, instytucje EOG, ubezpieczyciele, obligacje, układ konsumencki (art. 426–491, 491²⁵–491³⁸) | jw. | `mod-PrUpad-postepowania-odrebne-426-491-38` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrUp + PrRestr — wspólna nawigacja i status pokrycia (wszystkie moduły A) | PrUp jw. + PrRestr Dz.U. 2026 poz. 533 t.j. ze zm. | `mod-PrUp-PrRestr-uzupelnienie-pokrycia-2026` | ✅ hub nawigacyjny; fresh gate |
| Prawo restrukturyzacyjne — układ | Dz.U. 2026 poz. 533 t.j. ze zm. | `mod-PrRestr-dzial-VI-uklad` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — układ częściowy | jw. | `mod-PrRestr-dzial-VII-uklad-czesciowy` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — nadzorca / zarządca | jw. | `mod-PrRestr-dzial-III-nadzorca-zarzadca` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — uczestnicy / wierzyciele | jw. | `mod-PrRestr-dzial-IV-uczestnicy-wierzyciele` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — pomoc publiczna | jw. | `mod-PrRestr-dzial-V-pomoc-publiczna` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| Pomoc publiczna na ratowanie / restrukturyzację | Dz.U. 2026 poz. 113 t.j. ze zm. | `mod-ustawa-pomoc-ratowanie-restrukturyzacja-przedsiebiorcow` | ✅ aktywny |
| PrUp i PrRestr — zmiany po t.j. (jeszcze nie w życiu) | Dz.U. 2026 poz. 1206 (od 11.01.2027: PrUp art. 452 ust. 1, 456 ust. 1; PrRestr art. 4 ust. 2 pkt 4); Dz.U. 2026 poz. 176 (od 18.02.2027: PrRestr art. 156 ust. 5 pkt 4 uchylony) | `mod-PrUpad-zrodla-i-wersje`, `mod-PrRestr-zrodla-i-wersje` | ⏳ temporal gate: przed datą wejścia stosuj brzmienie z t.j.; ELI 2026-10-07 |
| Doradca restrukturyzacyjny | Dz.U. 2022 poz. 1007 t.j. ze zm. | `mod-ustawa-doradca-restrukturyzacyjny-zawod` | ✅ aktywny |
| Ustawa o zasadach uczestnictwa przedsiębiorców zagranicznych i innych osób zagranicznych w obrocie gospodarczym na terytorium RP (oddziały, przedstawicielstwa) | Dz.U. 2026 poz. 1313 t.j. ✅ [VER: ELI DU/2026/1313 text.pdf, RZĄD 1, 2026-10-20] | `mod-ustawa-przedsiebiorcy-zagraniczni-oddzialy-przedstawicielstwa` | ✅ NOWY 2026-10-20 |

### Konsument, nieruchomości, spółdzielczość i instrumenty

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Prawa konsumenta | Dz.U. 2026 poz. 1244 t.j. ze zm. | `mod-ustawa-prawa-konsumenta` | 🟢 B+/COV |
| UOKiK | Dz.U. 2025 poz. 1714 t.j. ze zm. (m.in. 2026/1296 art. 6 — Prezes UOKiK organem DSA, art. 29 ust. 2b, od 6.11.2026) | `mod-ustawa-UOKIK-antymonopolowe` | 🟢 B+/COV |
| Kredyt konsumencki / SKD | Dz.U. 2025 poz. 1362 t.j. ze zm. | `mod-ustawa-kredyt-konsumencki-SKD` | ✅ aktywny; fresh gate |
| Parabanki / lombardy / lichwa | KC/KK + ustawa lombardowa Dz.U. 2024 poz. 1111 t.j. ze zm. + akty szczególne | `mod-parabanki-chwilowki-lombardy-lichwa.md` | ✅ aktywny; fresh gate |
| Reklama wobec nieletnich | UPNPR Dz.U. 2023 poz. 845 t.j. + ustawa o radiofonii i telewizji Dz.U. 2022 poz. 1722 t.j. ze zm. | `mod-reklama-wobec-nieletnich` | ✅ aktywny; fresh gate |
| Ochrona praw lokatorów | Dz.U. 2023 poz. 725 t.j. ze zm. | `mod-ustawa-ochrona-praw-lokatorow-najem-eksmisja` | 🟢 B+/COV |
| Kaucja przy najmie lokalu | ustawa o ochronie praw lokatorów — aktualne brzmienie na dzień sprawy | `mod-kaucja-najem-lokalu` | ✅ aktywny; fresh gate |
| Ustawa deweloperska / ochrona nabywcy | Dz.U. 2026 poz. 880 t.j.; po t.j.: 2026/1077 art. 1 (art. 19b ust. 1, 2a–2b — dane w formie dokumentu elektronicznego, od 11.11.2026) ✅ [VER] ELI 2026-11-11 | `mod-ustawa-deweloperska` | ✅ aktywny; fresh gate |
| Własność lokali — wspólnota mieszkaniowa, uchwała wspólnoty, zaskarżenie uchwały, zarząd, zaliczki na koszty | Dz.U. 2026 poz. 232 t.j. ze zm. | `mod-ustawa-spoldzielnie-wlasnosc-lokali` | 🟢 B+/COV |
| Księgi wieczyste i hipoteka (wpis, odmowa wpisu, skarga na orzeczenie referendarza, niezgodność treści księgi z rzeczywistym stanem prawnym, zakup mieszkania — sprawdzenie księgi) | Dz.U. 2026 poz. 1066 t.j. ze zm. | `mod-KW-ksiega-wieczysta-zakup-nieruchomosci` | 🟢 B+/COV |
| Prawo spółdzielcze | Dz.U. 2026 poz. 521 t.j. ze zm. | `mod-prawo-spoldzielcze` | 🟢 B+/COV |
| Spółdzielnie mieszkaniowe | Dz.U. 2026 poz. 889 t.j. ze zm. | `mod-ustawa-spoldzielnie-mieszkaniowe` | 🟢 B+/COV |
| Fundacje / stowarzyszenia | właściwe aktualne ustawy | `mod-ustawa-fundacje-stowarzyszenia` | 🟢 B+/COV; fresh gate |
| Fundacja rodzinna | Dz.U. 2023 poz. 326 ze zm. | `mod-ustawa-fundacja-rodzinna` | 🟢 B+/COV |
| Prawo wekslowe + Prawo czekowe | Dz.U. 2022 poz. 282 t.j. + Dz.U. 2016 poz. 462 t.j. | `mod-prawo-wekslowe-czekowe` | 🟢 B+/COV |
| Timeshare + zastaw rejestrowy | ustawa o timeshare: Dz.U. 2011 nr 230 poz. 1370 ze zm.; zastaw: Dz.U. 2018 poz. 2017 t.j. ze zm. | `mod-ustawa-timeshare-zastaw-rejestrowy` + `mod-ustawa-zastaw-rejestrowy` | ✅ aktywny / B+/COV |
| Ubezpieczenia obowiązkowe / UFG / PBUK — OC sprawcy, odszkodowanie i zadośćuczynienie z OC, wypadek drogowy | Dz.U. 2026 poz. 783 t.j. ze zm. | `mod-ustawa-ubezpieczenia-obowiazkowe-UFG-PBUK` | 🟢 B+/COV |
| Monopole państwowe | Konstytucja + właściwe ustawy sektorowe, w tym hazard/poczta | `mod-ustawa-monopole-panstwowe` | ✅ aktywny; temporal gate |
| Transakcje handlowe / opóźnienia | Dz.U. 2023 poz. 1790 t.j. ze zm. | `mod-transakcje-handlowe-opoznienia` | 🟢 B+/COV |
| Cudzoziemcy — routing gospodarczy/cywilny | Dz.U. 2025 poz. 1079 t.j. ze zm. | `mod-ustawa-cudzoziemcy` | 🔗 routing DR-05 |
| Ustawa frankowa 2026 — procedura | Dz.U. 2026 poz. 985 | `mod-ustawa-frankowa-2026-procedura.md` | ✅ aktywny; fresh gate |
| Kredyt hipoteczny (konsument, pośrednicy kredytu hipotecznego) | Dz.U. 2025 poz. 720 t.j. (zm. 2026/1206 [OD 2027-01-11: 2026/1206]) ✅ [VER] ELI 2026-12-24 | `mod-ustawa-kredyt-hipoteczny` | 🟢 B; fresh gate |
| Kształtowanie ustroju rolnego (obrót nieruchomościami rolnymi, KOWR) | Dz.U. 2026 poz. 941 t.j. ✅ [VER] ELI 2026-12-24 | `mod-ustawa-ksztaltowanie-ustroju-rolnego` | 🟢 B; fresh gate |

### Akty spoza map — uzupełnienie (plan P1, ELI 2026-12-02)

| Akt / zakres | Bieżąca podstawa | Moduł / routing | Status runtime |
|---|---|---|---|
| Anty-SLAPP — ochrona uczestników debaty publicznej w postępowaniu cywilnym | Dz.U. 2026 poz. 830 (akt pierwotny, w życie 8.07.2026) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-anty-SLAPP-debata-publiczna` | 🟢 B; fresh gate |
| Ogólne bezpieczeństwo produktów (GPSR) — nadzór, kontrola IH, kary | Dz.U. 2025 poz. 1826 (akt pierwotny, w życie 3.01.2026; uchyliła ustawę z 2003 r.) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-ogolne-bezpieczenstwo-produktow` | 🟢 B; fresh gate |
| Renta z UFG po wyczerpaniu sumy gwarancyjnej (umowy OC sprzed 2006 r.) | Dz.U. 2019 poz. 1631 (akt pierwotny, bez zmian) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-renta-UFG-wyczerpanie-sumy-gwarancyjnej` | 🟢 FULL |
| Zwrot korzyści uzyskanych niesłusznie kosztem Skarbu Państwa (1990) — historyczna | Dz.U. 1990 poz. 255 (akt pierwotny; zm. 1991/331, 1993/67 i 1993/647 — termin z art. 2 ust. 1 skreślony od 1.01.1994, powództwo bez terminu) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-zwrot-korzysci-Skarb-Panstwa-1990` | 🟡 rzadko stosowana |
| Podmioty obsługujące kredyty i nabywcy kredytów (NPL) | Dz.U. 2025 poz. 146 (akt pierwotny, w życie 19.02.2025) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-podmioty-obslugujace-kredyty-nabywcy` | 🟢 B; fresh gate |
| OIPE / PEPP — ogólnoeuropejski indywidualny produkt emerytalny | Dz.U. 2023 poz. 1843 (akt pierwotny); zm. 2026/1206 [OD 2027-01-11: 2026/1206] (art. 39 — art. 9) ✅ [VER] ELI 2026-12-02 | `mod-ustawa-OIPE-PEPP` | 🟢 B; fresh gate |
| Ustawa o rozpatrywaniu reklamacji przez podmioty rynku finansowego, o Rzeczniku Finansowym i o Funduszu Edukacji Finansowej | Dz.U. 2026 poz. 823 t.j. (zm. po t.j.: 2026/1098 [OD 2027-01-01], 2026/1206 [OD 2027-01-11]) ✅ [VER] ELI 2026-12-19 | `mod-ustawa-reklamacje-rynek-finansowy-rzecznik-finansowy` | ✅ aktywny; kwalifikatory |
| Ustawa o rodzinnych ogrodach działkowych | Dz.U. 2021 poz. 1073 t.j. ✅ [VER] ELI 2026-12-19 | `mod-ustawa-rodzinne-ogrody-dzialkowe` | ✅ aktywny; kwalifikatory |
| Przepisy wprowadzające ustawę - Prawo przedsiębiorców oraz inne ustawy dotyczące działalności gospodarczej | Dz.U. 2018 poz. 650 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR02` | B; intertemporalne |
| Przepisy wprowadzające ustawę o zasadach zarządzania mieniem państwowym | Dz.U. 2016 poz. 2260 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR02` | B; intertemporalne |
| Przepisy wprowadzające ustawę o działalności pożytku publicznego i o wolontariacie | Dz.U. 2003 poz. 874 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR02` | B; intertemporalne |
| Przepisy wprowadzające ustawę o Krajowym Rejestrze Sądowym | Dz.U. 1997 poz. 770 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR02` | B; intertemporalne |
| Przepisy wprowadzające Kodeks postępowania cywilnego | Dz.U. 1964 poz. 297 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR02` | B; intertemporalne |
| Przepisy wprowadzające kodeks cywilny | Dz.U. 1964 poz. 94 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR02` | B; intertemporalne |
| Przepisy wprowadzające kodeks rodzinny i opiekuńczy | Dz.U. 1964 poz. 60 (akt pierwotny; przepisy intertemporalne) ✅ [VER] ELI 2026-12-02 | `mod-przepisy-wprowadzajace-DR02` | B; intertemporalne |


## Reguły runtime

- każdy fizyczny moduł DR-02 pozostaje jawnie rejestrowany w tej mapie zgodnie z `check_rejestracja_modulow.py`;
- mapy nie przechowują dawnych metryk, opisów napraw, `NOWY/ZAMKNIĘTE/NAPRAWIONE`, raportów pokrycia ani historii sesji;
- przy KSH, restrukturyzacji, konsumentach, instrumentach finansowych i regulacjach dynamicznych obowiązuje fresh/temporal gate;
- `COV` oznacza aktualną strukturę/routing, nie `FULL` artykuł-po-artykule.


## Pełne korpusy i procedury niewypłacalności

| Zakres | Podstawa | Moduł | Status |
|---|---|---|---|
| PrRestr — Prawo restrukturyzacyjne — pełny korpus i sposób użycia | Dz.U. 2026 poz. 533 t.j.; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-zrodla-i-wersje` | pełne źródło / procedura tematyczna; fresh gate |
| PrRestr — Restrukturyzacja — kwalifikacja sprawy, plan i test zaspokojenia | Dz.U. 2026 poz. 533 t.j.; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-wejscie-plan-test` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — Postępowanie o zatwierdzenie układu — pełny przebieg | Dz.U. 2026 poz. 533 t.j.; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-pzu` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — Przyspieszone postępowanie układowe i postępowanie układowe | Dz.U. 2026 poz. 533 t.j.; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-ppu-pu` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — Sanacja — zarząd, działania sanacyjne i układ | Dz.U. 2026 poz. 533 t.j.; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-sanacja` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — Restrukturyzacja — procedura wspólna, zakończenie i upadłość | Dz.U. 2026 poz. 533 t.j.; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-procedura-zakonczenie` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — Restrukturyzacja — transgraniczne, odrębne, karne i przejściowe | Dz.U. 2026 poz. 533 t.j.; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-odrebne-miedzynarodowe` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrUp — Upadłość — przesłanki, wniosek, zabezpieczenie i pre-pack | Dz.U. 2026 poz. 913 t.j.; metryka i kontrola nowelizacji w korpusie | `mod-PrUpad-wniosek-ogloszenie` | ✅ A / COV-ART (każdy aktywny art. 1–56h omówiony); fresh gate |
| PrUp — Upadłość — masa, umowy, bezskuteczność i procesy | Dz.U. 2026 poz. 913 t.j.; metryka i kontrola nowelizacji w korpusie | `mod-PrUpad-skutki-masa-bezskutecznosc` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrUp — Upadłość — organy, wierzyciele i wspólna procedura | Dz.U. 2026 poz. 913 t.j.; metryka i kontrola nowelizacji w korpusie | `mod-PrUpad-organy-procedura` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrUp — Upadłość — zakończenie, oddłużenie przedsiębiorcy, zakaz i przepisy końcowe | Dz.U. 2026 poz. 913 t.j.; metryka i kontrola nowelizacji w korpusie | `mod-PrUpad-zakonczenie-zakaz-karne` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |

<!-- migawka:start -->
## Migawka stanu prawnego

**Zamknięcie stanu:** 2027-01-02 — teksty jednolite i nowelizacje po nich według ELI na ten dzień (`audyt-systemu-v4/scripts/migawka_stanu.py --zamknij`, METODYKA-MODULY-DR W-8). Następne sprawdzenie bada akty ogłoszone od 2027-01-02 włącznie (`--od-migawki`). „Otwarte” = nowelizacja nieodnotowana w nagłówku co najmniej jednego modułu — do wdrożenia (W-2…W-6), nie stan pozytywny.

| Akt — t.j. albo akt pierwotny (ELI) | Nowelizacje po t.j. / po ogłoszeniu znane w migawce | Otwarte w modułach | Moduły |
|---|---|---|---|
| DU/1964/60 | — (+1 ogłoszonych przed 2023 r.) | — | 1 |
| DU/1964/94 | — (+9 ogłoszonych przed 2023 r.) | — | 1 |
| DU/1964/297 | — (+5 ogłoszonych przed 2023 r.) | — | 1 |
| DU/1990/255 | — (+6 ogłoszonych przed 2023 r.) | — | 1 |
| DU/1997/770 | — (+33 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2003/874 | — (+7 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2016/462 | — | — | 2 |
| DU/2016/2260 | — (+3 ogłoszonych przed 2023 r.) | — | 1 |
| DU/2018/650 | — | — | 1 |
| DU/2018/1914 | — | — | 1 |
| DU/2018/2017 | DU/2026/1073 (od 2027-05-11), DU/2025/1792 (od 2027-06-17) | — | 2 |
| DU/2019/1631 | — | — | 1 |
| DU/2019/1781 | DU/2026/252 (od 2026-04-03), DU/2026/548 (od 2026-07-23), DU/2026/1003 (od 2026-10-28) | — | 1 |
| DU/2019/2310 | DU/2021/433 (od 2021-03-13), DU/2021/2065 (od 2021-12-02), DU/2022/2372 (od 2022-12-06), DU/2026/133 (od 2026-02-19) | — | 1 |
| DU/2021/1073 | — | — | 1 |
| DU/2022/282 | — | — | 2 |
| DU/2022/1007 | — | — | 1 |
| DU/2022/1722 | DU/2024/96 (od 2024-01-26), DU/2024/1222 (od 2024-11-10), DU/2026/1003 (od 2026-10-28), DU/2026/1296 (od 2026-11-06) | — | 1 |
| DU/2022/2025 | DU/2026/340 (od 2026-03-31), DU/2026/1098 (od 2027-01-01) | — | 1 |
| DU/2023/166 | DU/2026/316 (od 2026-03-27) | — | 1 |
| DU/2023/326 | DU/2023/825 (od 2023-05-22) | — | 1 |
| DU/2023/501 | DU/2026/184 (od 2026-05-19) | — | 1 |
| DU/2023/503 | — | — | 1 |
| DU/2023/725 | — | — | 2 |
| DU/2023/845 | DU/2026/1353 (od 2027-09-27) | — | 1 |
| DU/2023/1790 | — | — | 1 |
| DU/2023/1843 | DU/2026/1206 (od 2027-01-11) | — | 1 |
| DU/2024/18 | DU/2024/96 (od 2024-01-26), DU/2026/1440 (od 2026-12-03), DU/2026/176 (od 2027-02-18), DU/2026/187 (od 2028-05-19), DU/2026/644 (od 2030-01-10) | — | 5 |
| DU/2024/377 | — | — | 1 |
| DU/2024/499 | DU/2025/1172 (od 2026-03-01), DU/2026/370 (od 2026-04-03), DU/2026/731 (od 2026-06-18), DU/2026/846 (od 2026-10-01) | — | 1 |
| DU/2024/1111 | DU/2026/875 (od 2027-01-01), DU/2026/1206 (od 2027-01-11) | — | 1 |
| DU/2024/1199 | — | — | 1 |
| DU/2024/1262 | DU/2026/912 (od 2026-07-31) | — | 1 |
| DU/2024/1385 | DU/2026/635 (od 2026-05-27), DU/2026/1206 (od 2027-01-11) | — | 1 |
| DU/2024/1464 | — | — | 1 |
| DU/2024/1564 | DU/2025/1172 (od 2026-03-01), DU/2026/370 (od 2026-04-03), DU/2026/846 (od 2026-10-01), DU/2026/1290 (od 2026-10-17) | — | 1 |
| DU/2025/146 | — | — | 1 |
| DU/2025/592 | DU/2026/644 (od 2026-05-29), DU/2026/1034 (od 2026-08-18), DU/2026/1206 (od 2027-01-11), DU/2026/1074 (od 2027-02-11), DU/2026/176 (od 2027-02-18) | — | 1 |
| DU/2025/595 | DU/2026/1040 (od 2027-01-01), DU/2026/1206 (od 2027-01-11), DU/2026/176 (od 2027-02-18) | — | 1 |
| DU/2025/621 | akt bazowy — t.j. DU/2026/1603 | — | 1 |
| DU/2025/720 | DU/2026/1206 (od 2027-01-11) | — | 1 |
| DU/2025/1079 | DU/2025/1794 (od 2026-01-01), DU/2026/203 (od 2026-03-05), DU/2026/1646 (od 2026-12-23) | — | 1 |
| DU/2025/1228 | DU/2026/473 (od 2026-07-08), DU/2026/1003 (od 2026-10-28), DU/2026/346 (od 2028-09-30) | — | 4 |
| DU/2025/1362 | DU/2026/1206 (od 2027-01-11) | — | 4 |
| DU/2025/1584 | DU/2025/1792 (od 2027-06-17) | — | 1 |
| DU/2025/1714 | DU/2026/1296 (od 2026-11-06) | — | 2 |
| DU/2025/1826 | — | — | 1 |
| DU/2026/85 | — | — | 1 |
| DU/2026/104 | DU/2026/436 (od 2026-05-01) | — | 1 |
| DU/2026/113 | — | — | 1 |
| DU/2026/232 | DU/2026/1775 (od 2028-01-01) | — | 1 |
| DU/2026/236 | — | — | 13 |
| DU/2026/384 | DU/2026/1206 (od 2027-01-11), DU/2026/1656 (od 2027-01-12), DU/2026/1733 (od 2027-06-19) | — | 1 |
| DU/2026/393 | — | — | 1 |
| DU/2026/399 | DU/2026/912 (od 2026-07-31), DU/2026/875 (od 2027-01-01), DU/2026/1542 (od 2027-01-01) | — | 1 |
| DU/2026/468 | DU/2026/473 (od 2026-07-08), DU/2026/830 (od 2026-07-08), DU/2026/1003 (od 2026-10-28), DU/2026/1046 (od 2026-11-05), DU/2026/1296 (od 2026-11-06), DU/2026/1608 (od 2027-01-03) | — | 25 |
| DU/2026/490 | DU/2026/421 (od 2026-04-14), DU/2026/638 (od 2026-05-28), DU/2026/760 (od 2026-06-12), DU/2026/882 (od 2026-07-16), DU/2026/901 (od 2026-07-21), DU/2026/1600 (od 2026-12-18), DU/2026/1657 (od 2027-03-01) | — | 2 |
| DU/2026/521 | — | — | 1 |
| DU/2026/533 | DU/2026/1206 (od 2027-01-11), DU/2026/1605 (od 2028-01-01) | — | 16 |
| DU/2026/558 | — | — | 1 |
| DU/2026/783 | — | — | 2 |
| DU/2026/795 | — | — | 32 |
| DU/2026/823 | DU/2026/1098 (od 2027-01-01), DU/2026/1206 (od 2027-01-11) | — | 1 |
| DU/2026/830 | — | — | 1 |
| DU/2026/880 | DU/2026/1077 (od 2026-11-11) | — | 2 |
| DU/2026/881 | — | — | 1 |
| DU/2026/889 | — | — | 1 |
| DU/2026/913 | DU/2026/1206 (od 2027-01-11) | — | 16 |
| DU/2026/941 | — | — | 1 |
| DU/2026/980 | — | — | 1 |
| DU/2026/985 | — | — | 1 |
| DU/2026/1066 | — | — | 1 |
| DU/2026/1208 | — | — | 1 |
| DU/2026/1244 | DU/2026/1353 (od 2027-09-27) | — | 2 |
| DU/2026/1245 | — | — | 1 |
| DU/2026/1313 | — | — | 1 |
| DU/2026/1342 | DU/2026/1466 (od 2026-11-21) | — | 3 |
| DU/2026/1372 | DU/2026/1775 (od 2027-01-07) | — | 1 |
| DU/2026/1407 | — | — | 1 |
| DU/2026/1433 | DU/2025/1531 (od 2025-11-08), DU/2026/1514 (od 2026-11-18), DU/2026/1542 (od 2027-01-01) | — | 1 |
| DU/2026/1484 | DU/2026/1542 (od 2027-01-01) | — | 3 |
| DU/2026/1505 | — | — | 1 |
| DU/2026/1512 | DU/2026/1662 (od 2027-01-01) | — | 1 |
| DU/2026/1603 | — | — | 1 |
| DU/2026/1662 | — | — | 1 |
| DU/2026/1772 | — | — | 1 |
<!-- migawka:koniec -->
