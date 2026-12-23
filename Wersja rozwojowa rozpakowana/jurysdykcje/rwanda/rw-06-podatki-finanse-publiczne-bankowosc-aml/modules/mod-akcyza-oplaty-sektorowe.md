# RW-06 — Akcyza i opłaty sektorowe: paliwa, pojazdy, import, noclegi, minerały

**Hasła spraw:** akcyza, opłata paliwowa, alkohol, papierosy, piwo

> Stan: 2026-12-23, teksty z Official Gazette (amategeko.gov.rw). Przed powołaniem przepisu w piśmie odczytaj go
> ponownie i sprawdź ustawy zmieniające (`prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md`).
> Cytaty po angielsku; akty uchwalono w kinyarwanda i ta wersja rozstrzyga przy rozbieżności.

## Akty

| Skrót | Akt | Official Gazette | Status i zmiany | Źródło |
|---|---|---|---|---|
| AKC | Law Nº 011/2025 of 27/05/2025 establishing the excise duty | 2025-05-27 | obowiązuje | https://www.amategeko.gov.rw/view/doc/9571/10055 |
| DROGI | Law Nº 013/2025 of 27/05/2025 establishing a levy on petrol, gas oil and motor vehicles for road maintenance | 2025-05-27 | obowiązuje | https://www.amategeko.gov.rw/view/doc/9574/10058 |
| REZERWY | Law Nº 012/2025 of 27/05/2025 establishing a levy on petrol and gas oil for strategic petroleum products reserves | 2025-05-27 | obowiązuje | https://www.amategeko.gov.rw/view/doc/9573/10057 |
| PLASTIK | Law Nº 010/2025 of 27/05/2025 establishing an environmental levy on imported items packaged in plastic materials | 2025-05-27 | obowiązuje od 1.07.2025 | https://www.amategeko.gov.rw/view/doc/9564/10048 |
| TUR | Law Nº 015/2025 of 27/05/2025 establishing a tourism tax on accommodation | 2025-05-27 | obowiązuje od 1.07.2025 | https://www.amategeko.gov.rw/view/doc/9560/10044 |
| MIN | Law Nº 0566/2024 of 26/06/2024 establishing tax on minerals | 2024-07-05 | obowiązuje | https://www.amategeko.gov.rw/view/doc/5889/6159 |
| INFRA | Law Nº 34/2015 of 30/06/2015 establishing the infrastructure development levy on imported goods | 2015-07-01 | obowiązuje; uchylenia w zbiorze nie znaleziono | https://www.amategeko.gov.rw/view/doc/4314/4488 |
| AU | Law Nº 19/2017 of 28/04/2017 establishing the levy on imported goods for financing African Union activities | 2017-05-15 | obowiązuje; uchylenia w zbiorze nie znaleziono | https://www.amategeko.gov.rw/view/doc/4300/4471 |
| REJ | Law Nº 14/2009 of 30/06/2009 determining motor vehicle registration fees | 2009-06-30 | obowiązuje; uchylenia w zbiorze nie znaleziono | https://www.amategeko.gov.rw/view/doc/9386/9860 |

**Akty uchylone, które łatwo pomylić z obowiązującymi:** akcyza z 2023 r., Law nº 050/2023 [AKC art. 18]; opłata drogowa, Law nº 35/2015 [DROGI art. 7]; rezerwy paliw, Law nº 36/2015 [REZERWY art. 6]; minerały, Law nº 55/2013 [MIN art. 14].
Na portalu nadal widać ustawę nr 25/2016, która tylko zmieniała uchyloną ustawę drogową; stawka z niej jest nieaktualna.

## Kiedy użyć

- Import, produkcja lub sprzedaż napojów, alkoholu, tytoniu, paliw, pojazdów, kosmetyków; usługi telefoniczne i finansowe.
- Hotel lub najem krótkoterminowy: podatek turystyczny.
- Wydobycie, zakup i eksport minerałów.
- Wyliczenie wszystkich obciążeń na granicy razem z `mod-clo-eac.md` i `mod-vat.md`.

## Rozstrzygnij po kolei

1. **Czy towar lub usługa jest w załączniku do ustawy akcyzowej?** Opodatkowane są tylko pozycje z listy: importowane, wyprodukowane lub świadczone w Rwandzie [AKC art. 4].
2. **Czy działa zwolnienie?** Lista zwolnień jest krótka [AKC art. 5].
3. **Czy produkt musi mieć banderolę?** Sprawdź listę w dyrektywach Commissioner General [AKC art. 11].
4. **Czy to import?** Dodaj opłaty liczone od wartości celnej: infrastrukturalną, na Unię Afrykańską i od plastiku.
5. **Czy to paliwo?** Akcyza, opłata drogowa i opłata na rezerwy naliczają się osobno.

## Stawki akcyzy

Tabela jest załącznikiem do ustawy (narzędzie pokazuje ją przy ostatnim przepisie; czytaj układ tabeli w PDF).

| Poz. | Towar lub usługa | Stawka |
|---|---|---|
| 1 | Soki z co najmniej 30% lokalnych surowców | 10% |
| 2–4 | Inne soki, lemoniady i napoje gazowane, syropy i proszki do rozcieńczania | 39% |
| 5 | Piwo z co najmniej 70% lokalnych surowców (bez wody) | 40% |
| 6 | Inne piwa | 65% |
| 7 | Wino z co najmniej 70% lokalnych surowców | 40% |
| 8 | Inne wina | 70% wartości litra, najwyżej 40 000 FRW |
| 9 | Brandy, likiery, whisky z co najmniej 70% lokalnych surowców | 60% |
| 10 | Inne brandy, likiery, whisky | 70% wartości litra, najwyżej 150 000 FRW |
| 11 | Inne napoje fermentowane | 65% |
| 12 | Inne napoje alkoholowe z lokalnych surowców | 30% |
| 13 | Papierosy | 36% ceny detalicznej paczki 20 sztuk plus 230 FRW za paczkę |
| 14 | Cygara i podobne | 160% |
| 15 | E-papieros | 30 000 FRW za sztukę |
| 16 | Wkład z płynem do e-papierosa | 24 400 FRW za sztukę |
| 17 | Benzyna (premium) | 183 FRW za litr |
| 18 | Olej napędowy (gas oil) | 150 FRW za litr |
| 19 | Smary i płyny do pojazdów i maszyn | 37% |
| 20 | Pojazdy poniżej 1500 cc; hybrydy do 3 lat od produkcji | 5% |
| 21 | Pojazdy 1500–2500 cc; hybrydy ponad 3 do 8 lat | 10% |
| 22 | Pojazdy ponad 2500 cc; hybrydy ponad 8 lat | 15% |
| 23 | Słodycze i gumy do żucia | 322 FRW za kg |
| 24 | Czekolada | 1 930 FRW za kg |
| 25 | Kosmetyki i produkty upiększające | 15% |
| 26 | Usługi telefoniczne | 12% w pierwszym roku obowiązywania ustawy, 14% w drugim, 15% od trzeciego |
| 27 | Kwota lub prowizja pobierana od transakcji finansowych | 15% |

Ustawa weszła w życie w dniu publikacji [AKC art. 19]. **Telefonia dziś: 14%** — drugi rok biegnie od 27.05.2026, a stawka 15% zacznie się 27.05.2027.

**Zwolnienia** [AKC art. 5]: towary dla organizacji charytatywnych; pojazdy zmontowane w Rwandzie; jeden pojazd powracającego dyplomaty; jeden pojazd powracającego obywatela według prawa celnego; minibusy i autobusy na co najmniej 14 osób, ciężarówki i pickupy z pojedynczą kabiną do przewozu towarów, chłodnie, pojazdy turystyczne, karetki i pojazdy dla osób z niepełnosprawnościami; produkty na eksport; sprzedaż do sklepów wolnocłowych.

## Obowiązki podatnika akcyzy

| Kwestia | Reguła | Podstawa |
|---|---|---|
| Podstawa: produkt krajowy lub usługa | cena sprzedaży bez VAT; między powiązanymi cena rynkowa | [AKC art. 6] |
| Podstawa: import | według prawa celnego Wspólnoty Wschodnioafrykańskiej | [AKC art. 6] |
| Moment | opuszczenie fabryki, dozór celny albo wykonanie usługi | [AKC art. 7] |
| Okres | miesiąc kalendarzowy | [AKC art. 8] |
| Deklaracja i zapłata | 5 dni po okresie; import razem z cłem | [AKC art. 9] |
| Rejestry producenta | produkcja, sprzedaż, surowce, bieżące operacje; przestój zgłasza się w 10 dni | [AKC art. 10] |
| Rozliczenie banderol | 10 dni po miesiącu użycia | [AKC art. 12] |

- Brak rejestru banderol lub rozliczenia: 1 000 000–2 000 000 FRW [AKC art. 15].
- Przestępstwo (brak lub nadużycie banderoli, sprzedaż bez niej, fałszywe rozliczenie): 6 miesięcy do 1 roku więzienia i 1 000 000–2 000 000 FRW albo jedna z tych kar; podmiot 5 000 000–10 000 000 FRW; recydywa w 2 lata podwaja grzywnę [AKC art. 16].

## Pozostałe opłaty

| Opłata | Stawka i podstawa | Termin i sposób | Podstawa |
|---|---|---|---|
| Drogowa: paliwo | 15% wartości z ubezpieczeniem i frachtem | na granicy | [DROGI art. 2] |
| Drogowa: samochód osobowy, jeep | 50 000 FRW rocznie | do końca roku | [DROGI art. 2] |
| Drogowa: pickup, mikrobus, minibus, autobus | 100 000 FRW rocznie | do końca roku | [DROGI art. 2] |
| Drogowa: ciężarówka, półprzyczepa | 120 000 FRW rocznie | do końca roku | [DROGI art. 2] |
| Drogowa: przyczepa | 150 000 FRW rocznie | do końca roku | [DROGI art. 2] |
| Rezerwy paliw | 50 FRW za litr benzyny lub oleju napędowego | na granicy | [REZERWY art. 2] |
| Plastikowe opakowania | 0,2% wartości celnej towarów z listy | na granicy | [PLASTIK art. 4] |
| Infrastrukturalna | 1,5% wartości celnej | na granicy | [INFRA art. 4] |
| Unia Afrykańska | 0,2% wartości celnej | na granicy | [AU art. 4] |
| Turystyczna | 3% ceny noclegu bez VAT | co miesiąc | [TUR art. 3] |

- Opłatę drogową od pojazdu deklaruje się i płaci do 31 grudnia [DROGI art. 3]. Zwolnione są pojazdy rządu, dyplomatów i organizacji międzynarodowych z umową [DROGI art. 5].
- **Opłata rejestracyjna pojazdu** jest jednorazowa i płatna przy odprawie; po zapłacie wydaje się dowód rejestracyjny i tablice. Wysokość zależy od pojemności silnika i wynika z rozporządzenia ministra [REJ art. 2]. Nieustalone: aktualne kwoty; rozporządzenia w zbiorze nie znaleziono.
- **Lista towarów w plastiku** jest w załączniku: woda, soki, napoje energetyczne i gazowane, masło orzechowe, miód, kosmetyki do ciała, materace, odzież, obuwie, mydła, papier toaletowy [PLASTIK art. 8]. Minister może ją zmienić [PLASTIK art. 3].
- **Zwolnienia z opłaty infrastrukturalnej** to m.in. towary spełniające reguły pochodzenia Wspólnoty Wschodnioafrykańskiej, leki, sprzęt medyczny z listy, chemikalia, maszyny dla energetyki, wody i projektów z certyfikatem inwestycyjnym [INFRA art. 5].
- **Podatek turystyczny:** obiekt musi się zarejestrować, pobrać podatek i go odprowadzić [TUR art. 4]. Powstaje w chwili otrzymania zapłaty [TUR art. 5]; termin zapłaty to 15 dni po miesiącu [TUR art. 6]. W reszcie stosuje się ustawę o procedurze podatkowej [TUR art. 7].

## Podatek od minerałów

| Kategoria | Royalty | Podatek eksportowy (surowe) |
|---|---|---|
| Metale podstawowe (cyna, tantal, wolfram i inne) | 3% wartości norm | 2% |
| Kamienie szlachetne | 2% wartości brutto | 3% |
| Platynowce | 2% wartości norm | 2% |
| Pierwiastki ziem rzadkich | 2% wartości norm | 1% |
| Minerały energetyczne (lit, kobalt, mangan, grafit) | 3% wartości norm | 2% |
| Złoto | 0,5% wartości norm | 0,5% |

Royalty: [MIN art. 4]. Podatek eksportowy dolicza się do niego przy wywozie w stanie surowym [MIN art. 5].

- „Norm value” to wartość na rynku międzynarodowym z dnia certyfikatu sprzedaży, bez zatwierdzonych kosztów przetworzenia [MIN art. 2].
- Royalty potrąca i odprowadza krajowy zakład przetwórczy lub eksporter; górnik będący eksporterem płaci oba [MIN art. 6].
- Podatek eksportowy płaci się przed wywozem, potrącone royalty w 15 dni po miesiącu [MIN art. 10].
- Podatek od minerałów nie jest kosztem ani zaliczką w podatku dochodowym [MIN art. 6].
- Zwolnione: próbki do badań oraz przetworzone i reeksportowane minerały inne niż złoto (przy eksporcie) [MIN art. 7].
- Sprzedaż powiązanemu poniżej ceny rynkowej: organ przyjmie wartość międzynarodową [MIN art. 11].

Koncesje i licencje górnicze: dziedzina `rw-09-ziemia-budownictwo-srodowisko-energia-transport`.

## Pułapki

- Od maja 2025 r. opłata drogowa to procent wartości paliwa [DROGI art. 2]. Stare źródła podają 115 FRW za litr.
- Termin akcyzy to 5 dni [AKC art. 9]. W VAT jest 15 dni.
- Kobalt i mangan ustawa wymienia zarówno w metalach podstawowych, jak i w minerałach energetycznych [MIN art. 2]. Stawki są te same, ale w certyfikacie trzeba wskazać jedną kategorię.
- Próg „co najmniej 70%” w piwie i alkoholu nie obejmuje wody, a „co najmniej 30%” w sokach obejmuje wodę.
- Numer ustawy o minerałach zapisano w dzienniku jako „0566/2024”.

## Akty wykonawcze

Banderole: Directives of the Commissioner General nº 001/2026 of 23/02/2026 (lista produktów, wzór, wydawanie, płatność), strona RRA „Laws, Policies and Rulings”; treści nie analizowano.
Nieustalone: dyrektywy Commissioner General o rejestrach akcyzowych oraz rozporządzenie o wzorcu wartości minerałów; w zbiorze ich nie znaleziono.

## Powiązania

- `mod-clo-eac.md`, `mod-vat.md`, `mod-procedura-podatkowa.md` (kary, odwołania).
- Podatek od gier jest teraz w ustawie dochodowej: `mod-podatek-dochodowy.md`.
