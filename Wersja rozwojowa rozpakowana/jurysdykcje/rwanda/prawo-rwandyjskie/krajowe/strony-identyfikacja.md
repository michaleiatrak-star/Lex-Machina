# Rwanda — oznaczenie stron i organów, numery identyfikacyjne, umocowanie

**Klucze:** `JUR:identyfikacja-strony-umowy`, `JUR:nazewnictwo-stron`, `JUR:pisma-w3-podmiot-gate`, `JUR:pre-w2-verification-gate`, `JUR:shared-anomalie-regon`, `JUR:definicje-podmioty-wlasnosc`

> Stan: 2026-12-23, teksty z Official Gazette (amategeko.gov.rw). Przepis przed użyciem odczytaj: `view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md`.
> Skill wykonawczy może wskazać polską nazwę sekcji. Szukaj tu odpowiednika według tematu, a gdy go nie ma, obowiązuje wiersz „brak odpowiednika”.

## Akty

| Skrót | Akt | Official Gazette | Status i zmiany | Źródło |
|---|---|---|---|---|
| KPC | Law n° 22/2018 of 29/04/2018 relating to the civil, commercial, labour and administrative procedure | 2018-04-29 | obowiązuje; zmienione: 217, 225, 255, 261, 266 (KPC-2021), 252, 253 (KPC-2023); dodane: 280 bis (KPC-2021), 278 bis, 278 ter (KPC-2023); uchylony: 184 (KPC-2023) | https://www.amategeko.gov.rw/view/doc/4005/4173 |
| SP | Law n° 007/2021 of 05/02/2021 governing companies | 2021-02-08 | obowiązuje; zmienione przez SP-2023: art. 2, 19, 57, 111, 114–116, 120, 143, 172, 247, 252, 257, 269, 287, 288, 326, 327, 352; dodane: art. 116 bis, 116 ter, 354 bis | https://www.amategeko.gov.rw/view/doc/4925/5095 |
| SP-2023 | Law n° 019/2023 of 30/03/2023 amending Law n° 007/2021 | 2023-03-30 | obowiązuje od dnia ogłoszenia | https://www.amategeko.gov.rw/view/doc/4880/5053 |
| EL | Law n° 029/2023 of 14/06/2023 governing population registration in the national single digital identity system | 2023-06-15 | obowiązuje; stare zasady dowodu tożsamości działają przejściowo | https://www.amategeko.gov.rw/view/doc/9685/10173 |
| PP | Law N° 020/2023 of 31/03/2023 on tax procedures | 2023-03-31 | obowiązuje; w zbiorze nie ma ustawy zmieniającej | https://www.amategeko.gov.rw/view/doc/4322/4492 |
| GR | Law n° 27/2021 of 10/06/2021 governing land | 2021-06-10 | obowiązuje od dnia publikacji; uchyliła Law n° 43/2013 i Law n° 24/2012; zmian na portalu nie ma | https://www.amategeko.gov.rw/view/doc/4563/4738 |

## Co wpisać

| Strona | Dane | Skąd |
|---|---|---|
| Osoba fizyczna | imię i nazwisko, zawód, wiek, numer dowodu albo paszportu, village, cell, sector, district, e-mail, telefon [KPC art. 23] | dokument strony; numer ma być uwierzytelniony, sama karta nie wystarcza [EL art. 17, 21] |
| Spółka | pełna nazwa z „Ltd” albo „Plc”, company code, siedziba w Rwandzie [SP art. 30], reprezentant | certyfikat i pełna informacja o rejestracji od Registrar General (RDB) |
| Spółka zagraniczna | kraj, numer rejestru, przedstawiciel w Rwandzie | odpis z rejestru z legalizacją |
| Organ | nazwa z ustawy, która go utworzyła | moduł dziedziny |
| Grunt | UPI i dane z certyfikatu | rejestr gruntów |

## Numery

| Numer | Co to | Kontrola |
|---|---|---|
| Dowód osobisty | 16 cyfr w obecnych kartach; format nie wynika z odczytanych ustaw | tylko długość i zgodność z dokumentem; sumy kontrolnej nie ustalono |
| Token cyfrowy | zastępuje numer [EL art. 19] | posiadacz decyduje o użyciu |
| Company code i TIN | numer spółki i podatnika; w praktyce ten sam ciąg 9 cyfr | rejestr RDB albo RRA; sumy kontrolnej nie ustalono |
| UPI | prowincja/dystrykt/sektor/komórka/działka | rejestr gruntów |

Długości numerów i budowa UPI to wskazówka robocza niepotwierdzona w ustawie. Niezgodność oznacz jako „do sprawdzenia”, nie jako fałszerstwo. PESEL, NIP, REGON i KRS nie istnieją w Rwandzie.

## Bramka podmiotu przed pismem

1. Czy strona istnieje i nie jest wykreślona? 2. Czy to ona zaciągnęła zobowiązanie, a nie dyrektor, oddział albo spółka siostrzana? 3. Kto podpisał: zasady [SP art. 47]; kontrahenta w dobrej wierze chroni [SP art. 28].
4. Czy adres do doręczeń jest siedzibą [SP art. 31]? 5. Czy organ jest właściwy i czy pozywa się go we właściwym sądzie? 6. Czy nie trzeba dodać małżonka lub współuprawnionego do gruntu [GR art. 22]?
Brak potwierdzenia w rejestrze: wpisz dane z dokumentu i oznacz je jako niesprawdzone.

## Nazwy ról

| Postępowanie | Role |
|---|---|
| Cywilne, handlowe, praca | claimant (powód), defendant (pozwany) |
| Apelacja | appellant, respondent |
| Karne | prosecution, accused; wcześniej suspect; civil party |
| Administracyjne | applicant albo claimant i organ |
| Egzekucja | creditor, debtor, bailiff |
| Arbitraż | claimant, respondent |

Po polsku używaj polskich odpowiedników i nie mieszaj ról między instancjami. Pismo do sądu jest w Ikinyarwanda [KPC art. 69].

## Sekcje wywoływane przez narzędzia

Nazwy sekcji są stałe we wszystkich krajach, bo wskazują je narzędzia. „NIE DOTYCZY” oznacza, że instytucji nie ma: napisz to i nie szukaj polskiego przepisu.

### EL-PODMIOT — elementy identyfikacyjne podmiotu

Tabela „Co wpisać” wyżej.

### EL-OSOBA — elementy identyfikacyjne osoby fizycznej

Tabela „Co wpisać” wyżej.

### ISU-PESEL — weryfikacja numeru osoby

**NIE DOTYCZY prawa Rwandy.** Numer PESEL nie istnieje. Numer rwandyjski: tylko długość i zgodność z dokumentem; algorytmu kontrolnego nie ustalono.

### ISU-1b — weryfikacja rejestrowa

**NIE DOTYCZY prawa Rwandy.** Schemat danych KRS nie działa. Rejestr spółek prowadzi Rwanda Development Board; wynik sprawdza użytkownik w portalu.

### ISU-1 do ISU-5 — procedura

Metoda bez zmian: zinwentaryzuj elementy, zważ, opisz niezgodność, rozstrzygnij, zapisz formułę. Podstawy: błędna nazwa spółki w dokumencie obciąża podpisującego [SP art. 45]; przeciw kontrahentowi w dobrej wierze spółka nie powoła wad wewnętrznych [SP art. 28].

### MOD-DOKUMENT-ANOMALIE_v1.1.0.md — format numeru REGON

**NIE DOTYCZY prawa Rwandy.** REGON nie istnieje. Sprawdź company code albo TIN w rejestrze.

### T1 — Postępowanie cywilne

claimant, defendant; w apelacji appellant, respondent.

### T2 — Postępowanie nieprocesowe

applicant (ex parte).

### T3 — Postępowanie karne

suspect, accused, prosecution, civil party, victim.

### T4 — Wykroczenia

Jak T3; osobnego oskarżyciela od wykroczeń nie ustalono.

### T5 — Postępowanie administracyjne

applicant i organ (authority).

### T6 — Sądowa kontrola administracji

claimant i organ jako defendant.

### T7 — Postępowanie pracownicze

employee, employer; w sądzie claimant, defendant.

### T8 — Postępowanie egzekucyjne

creditor, debtor, bailiff.

### T9 — Postępowanie zabezpieczające

applicant, respondent.

### T10 — Sprawy rodzinne

claimant, defendant; wspólny wniosek: applicants.
