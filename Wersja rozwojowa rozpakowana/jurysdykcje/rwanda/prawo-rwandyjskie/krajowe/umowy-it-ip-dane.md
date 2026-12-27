# Rwanda — IT, SaaS, prawa autorskie, kod z AI, powierzenie danych, poufność

**Klucze:** `JUR:umowy-j6-it-przepisy`, `JUR:umowy-j9-prawo-autorskie-przepisy`, `JUR:umowy-j9a-kod-ai`, `JUR:umowy-shared-rodo`, `JUR:umowy-j21-rodo-archiwizacja-regulaminy`, `JUR:umowy-zmiany-it-ip`, `JUR:umowy-poufnosc-podstawy`, `JUR:dowody-mp11-rodo-cyber`

> Stan: 2026-12-23, teksty z Official Gazette (amategeko.gov.rw). Przepis przed użyciem odczytaj: `view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md`.
> Skill wykonawczy może wskazać polską nazwę sekcji. Szukaj tu odpowiednika według tematu, a gdy go nie ma, obowiązuje wiersz „brak odpowiednika”.

## Akty

| Skrót | Akt | Official Gazette | Status i zmiany | Źródło |
|---|---|---|---|---|
| IP | Law n° 055/2024 of 20/06/2024 on the protection of intellectual property | 2024-07-31 | obowiązuje od dnia ogłoszenia; bez zmian | https://www.amategeko.gov.rw/view/doc/5923/6202 |
| ICT | Law n° 24/2016 of 18/06/2016 governing information and communication technologies | 2016-06-27 | obowiązuje od dnia ogłoszenia; ustawy zmieniającej nie ma w indeksie portalu; w części karnej i o danych osobowych wyprzedzona przez nowsze ustawy (niżej) | https://www.amategeko.gov.rw/view/doc/4921/5089 |
| DO | Law n° 058/2021 of 13/10/2021 relating to the protection of personal data and privacy | 2021-10-15 | obowiązuje; bez zmian | https://www.amategeko.gov.rw/view/doc/3947/4116 |
| UM | Law n° 45/2011 of 25/11/2011 governing contracts | 2012-01-23 | obowiązuje; w wykazie portalu brak ustaw zmieniających | https://www.amategeko.gov.rw/view/doc/4551/4724 |

## Prawa do utworu i programu

| Zagadnienie | Reguła | Podstawa |
|---|---|---|
| Zamówienie za wynagrodzeniem | prawa majątkowe ma **zamawiający**, chyba że pisemna umowa stanowi inaczej; odwrotnie niż w Polsce | [IP art. 316] |
| Pracownik zatrudniony do twórczości | prawa majątkowe przechodzą na pracodawcę; utwór spoza umowy zostaje przy pracowniku | [IP art. 315] |
| Przeniesienie | na piśmie, podpisy obu stron; prawa, czas, terytorium, kwota i sposób zapłaty | [IP art. 320] |
| Brak terytorium albo prawa w umowie | tylko kraj zawarcia; niewymienione zostają przy autorze | [IP art. 320] |
| Licencja | na piśmie; wyłączna, półwyłączna, niewyłączna; te same elementy | [IP art. 322, 323] |
| Prawa osobiste | niezbywalne, bez limitu czasu | [IP art. 288, 306] |
| Użytkownik programu | kopia potrzebna do użycia i kopia zapasowa | [IP art. 299] |

**Kod z AI.** Ochrona wymaga oryginalności pochodzącej od autora: jego umiejętności, wysiłku i oceny [IP art. 284]. Ustawa nie mówi, co z wytworem samego narzędzia: nieustalone.
W umowie: ujawnienie użycia AI, zapis wkładu człowieka, zakaz wprowadzania poufnych danych do narzędzi, zapewnienie o licencjach składników, odpowiedzialność za roszczenia osób trzecich.

## Umowa IT i SaaS

- Forma elektroniczna i podpis: `rw-11-…/modules/mod-ict-transakcje-elektroniczne.md`. Zawarcie wiadomością jest ważne [ICT art. 158].
- Konsument: odstąpienie 7 dni, wykonanie i zwrot 30 dni [ICT art. 167, 169]; zapis sprzeczny z prawami konsumenta jest nieważny [ICT art. 171].
- Poziom usług, odbiór, wsparcie, dostęp do kodu (escrow), eksport danych, wyjście: brak przepisów szczególnych, wszystko opisz w umowie.
- Incydent bezpieczeństwa: obowiązki dostawcy w `rw-11-…/modules/mod-cyberprzestepstwa-ncsa.md`.
- Data Act, NIS2, DSA, CRA i AI Act nie są prawem Rwandy. Mogą dotyczyć strony działającej w UE; wtedy to osobna analiza prawa UE.

## Umowa powierzenia danych

Pisemna umowa administratora z podmiotem przetwarzającym jest obowiązkowa [DO art. 4]. Wpisz: role i rejestracje obu stron w organie nadzoru [DO art. 29]; cel, rodzaje danych, czas; środki dla danych wrażliwych [DO art. 11];
zawiadomienie o naruszeniu w 48 godzin i materiał do raportu w 72 godziny [DO art. 43, 44]; rejestr czynności i dziennik [DO art. 16, 17]; pomoc przy żądaniach osób;
przekazanie i przechowywanie poza Rwandą — każde osobno [DO art. 48–50]; zwrot albo usunięcie. RODO wpisuj tylko obok ustawy rwandyjskiej, gdy strona mu podlega.

Klauzula informacyjna: elementy z [DO art. 42]. Zgoda: uprzedzenie o skutkach i łatwe wycofanie [DO art. 6, 8]; dziecko poniżej 16 lat — osoba z władzą rodzicielską [DO art. 9].

## Poufność

Osobnej ustawowej definicji tajemnicy przedsiębiorstwa w odczytanych modułach nie ustalono; sprawdź własność przemysłową w `rw-11-…/modules/mod-wlasnosc-przemyslowa.md`. Ochronę zapewnia umowa: definicja informacji, wyjątki, czas, zwrot, kara umowna w rozsądnej wysokości,
możliwość zakazu sądowego. Klauzula nie może blokować zgłoszenia nieprawidłowości: `rw-15-…/modules/mod-sygnalisci.md`.

## Sekcje wywoływane przez narzędzia

Nazwy sekcji są stałe we wszystkich krajach, bo wskazują je narzędzia. „NIE DOTYCZY” oznacza, że instytucji nie ma: napisz to i nie szukaj polskiego przepisu. „BRAK opracowania” oznacza, że pakiet nie ma jeszcze tej treści, a nie że instytucji nie ma.

### mod-J6-it-konsorcjum.md — prawo autorskie do programów i umowy IT

Sekcje „Prawa do utworu i programu” oraz „Umowa IT i SaaS” wyżej.

### Korekta umowy IT w interesie zamawiającego

**BRAK opracowania w pakiecie Rwandy.** Napisz to i nie przenoś polskich przepisów; reguły ogólne: „Prawa do utworu i programu” oraz „Umowa IT i SaaS” wyżej.

### J6.1 Podstawy prawne

Ustawa o własności intelektualnej, ustawa ICT, ustawa o danych, ustawa o umowach (tabela „Akty”).

### SD-1 — przeniesienie praw do oprogramowania

Pisemnie, z prawami, czasem, terytorium i zapłatą [IP art. 320]. Przy zamówieniu za wynagrodzeniem prawa ma zamawiający [IP art. 316]; wykonawca musi zastrzec wyjątek na piśmie.

### J9.1 — przeniesienie vs licencja

Przeniesienie [IP art. 320]; licencja [IP art. 322, 323].

### IP-1 — pola eksploatacji

Pojęcia pól eksploatacji nie ma; odpowiednikiem jest wymienienie konkretnych praw majątkowych, a niewymienione zostają przy autorze [IP art. 320]. Nowe pola eksploatacji: NIE DOTYCZY; dla nowych sposobów korzystania zawrzyj nową umowę pisemną.

### IP-2 — prawa zależne

Adaptacja i tłumaczenie są prawami majątkowymi; wymień je w umowie, inaczej zostają przy autorze [IP art. 320].

### IP-3 — autorskie prawa osobiste

Niezbywalne, bez licencji i bez limitu czasu [IP art. 288, 306]. Zobowiązanie do niewykonywania: skuteczność nieustalona.

### IP-4 — wynagrodzenie

Kwota i sposób zapłaty to obowiązkowy element umowy [IP art. 320]. Podwyższenie przez sąd z polskiego prawa: NIE DOTYCZY.

### IP-6 — własność egzemplarza a prawa

Przeniesienie praw wymaga osobnej umowy pisemnej [IP art. 320]; samo wydanie pliku lub nośnika nie wystarcza.

### IP-T2 — czas trwania i wypowiedzenie licencji

Czas jest obowiązkowym elementem [IP art. 323]; ustawowych 5 lat i ustawowego wypowiedzenia NIE MA.

### RO.1 PODSTAWA PRAWNA

[DO art. 2, 3]; RODO tylko obok.

### RO.2 KIEDY WYMAGANA JEST UMOWA POWIERZENIA

Zawsze, gdy podmiot przetwarza w imieniu administratora [DO art. 4].

### RO.4 PUŁAPKI W KLAUZULACH DANYCH

RO-4 dalsze powierzenie: zgoda i te same obowiązki w umowie; brak rejestracji stron [DO art. 29]; przechowywanie za granicą bez podstawy [DO art. 50]; termin naruszenia dłuższy niż 48 godzin [DO art. 43].

### J21.2 POLITYKA PRYWATNOŚCI I KLAUZULE INFORMACYJNE

[DO art. 42].

### J21.3 REJESTRY, UPOWAŻNIENIA, INSPEKTOR, PROCEDURA NARUSZEŃ

Rejestr czynności [DO art. 17], dziennik [DO art. 16], ocena skutków [DO art. 38], inspektor [DO art. 40], naruszenie 48 i 72 godziny [DO art. 43, 44].

### J21.4 REGULAMIN PRACY I WYNAGRADZANIA

`umowy-hr-nieruchomosci.md`, „Ścieżka A”.

### J21.5 REGULAMIN ZFŚS

**NIE DOTYCZY prawa Rwandy.** Obowiązkowego funduszu świadczeń socjalnych nie znaleziono.

### J21.6 INSTRUKCJA KANCELARYJNA / RETENCJA

Dokumenty spółki 10 lat, księgi podatkowe 10 lat: `rw-15-…/modules/mod-obowiazki-compliance-przedsiebiorcy.md`. Inne okresy: ustawa dziedziny.

### J21.7a POLITYKA KORZYSTANIA Z AI W ORGANIZACJI

AI Act: NIE DOTYCZY. Podstawą są dane osobowe, poufność i zakaz decyzji wyłącznie zautomatyzowanej [DO art. 21].

### J21.7b MONITORING PRACOWNIKÓW

Podstawa, cel, informacja i dane wrażliwe według [DO art. 10, 42, 46]; osobnych przepisów o monitoringu w prawie pracy nie ustalono.

### § A–H — klauzule o AI

| Klauzula | Treść dla Rwandy |
|---|---|
| § A narzędzia | lista dozwolonych narzędzi i zgoda na zmianę |
| § B wkład człowieka | zapis decyzji, wersji i zmian; wspiera oryginalność [IP art. 284] |
| § C zapewnienie | utwór pochodzi z wysiłku i oceny człowieka |
| § D skutek nieprawdy | poprawa, obniżenie ceny, odszkodowanie |
| § E prawa do rezultatu | pisemne przeniesienie z elementami [IP art. 320] |
| § F elementy niechronione | umowne prawo używania i poufność zamiast prawa autorskiego |
| § G roszczenia osób trzecich | zwolnienie z odpowiedzialności i współpraca |
| § H dane | zakaz wprowadzania danych osobowych bez podstawy i umowy [DO art. 4] |

### K.1 Dwie odrębne podstawy ochrony

Umowa działa zawsze; ustawowa ochrona tajemnicy: sekcja „Poufność” wyżej (nieustalona).

### K.1a Przesłanki tajemnicy przedsiębiorstwa

**NIE DOTYCZY prawa Rwandy.** Polskich przesłanek nie stosuj. Zdefiniuj informację poufną w umowie i opisz środki ochrony.

### K-8 Tajemnica zawodowa pełnomocnika

Adwokat: `analiza-kwalifikacja.md`, „Tajemnica i rozmowy z pełnomocnikiem”. Radca prawny: NIE DOTYCZY.

### Stopka — podstawa prawna

Tabela „Akty” na początku pliku; w dokumencie podaj tytuł i numer ustawy, nie skrót modułu.
