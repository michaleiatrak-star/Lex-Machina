# Rwanda — obliczenia: terminy, odsetki, opłaty, odprawy, koszty odzyskiwania

**Klucze:** `JUR:shared-kalkulatory-podstawy`, `JUR:pisma-proste-m3-odsetki`, `JUR:pisma-proste-spe-ostateczne-rekompensata`, `JUR:umowy-economic-kary-odsetki`, `JUR:umowy-ryzyko-kwant-kc-odsetki`

> Stan: 2026-12-23, teksty z Official Gazette (amategeko.gov.rw). Przepis przed użyciem odczytaj: `view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md`.
> Skill wykonawczy może wskazać polską nazwę sekcji. Szukaj tu odpowiednika według tematu, a gdy go nie ma, obowiązuje wiersz „brak odpowiednika”.

## Akty

| Skrót | Akt | Official Gazette | Status i zmiany | Źródło |
|---|---|---|---|---|
| UM | Law n° 45/2011 of 25/11/2011 governing contracts | 2012-01-23 | obowiązuje; w wykazie portalu brak ustaw zmieniających | https://www.amategeko.gov.rw/view/doc/4551/4724 |
| KPC | Law n° 22/2018 of 29/04/2018 relating to the civil, commercial, labour and administrative procedure | 2018-04-29 | obowiązuje; zmienione: 217, 225, 255, 261, 266 (KPC-2021), 252, 253 (KPC-2023); dodane: 280 bis (KPC-2021), 278 bis, 278 ter (KPC-2023); uchylony: 184 (KPC-2023) | https://www.amategeko.gov.rw/view/doc/4005/4173 |
| PP | Law n° 66/2018 of 30/08/2018 regulating labour in Rwanda | 2018-09-06 | obowiązuje; przepisy o rozwiązaniu umowy bez zmian poza dodanym art. 24 bis | https://www.amategeko.gov.rw/view/doc/4554/4725 |
| CEL | Law N° 72/2008 of 31/12/2008 determining the entry into force of the East African Community Customs Management Act | dziennik specjalny z 26.06.2009 (portal podaje 2008-06-26) | obowiązuje; załącznikiem jest tekst EACCMA | https://www.amategeko.gov.rw/view/doc/4321/4495 |

## Podstawy obliczeń

| Obliczenie | Reguła | Czego nie robić |
|---|---|---|
| Termin cywilny w dniach | tylko dni robocze; dzień zdarzenia nie liczy się [KPC art. 275, 276] | nie licz kalendarzowo jak w Polsce |
| Termin w miesiącach | do dnia poprzedzającego odpowiadającą datę [KPC art. 277] | nie dodawaj 30 dni |
| Termin karny i z aktu organu | dni kalendarzowe, `terminy.md` | nie pomijaj weekendów w środku |
| Święta | wykaz w `terminy.md`; sprawdź rok i święta ruchome, także ogłaszane dodatkowo | nie używaj polskich świąt |
| Odsetki umowne | kwota × stopa × dni / 365, gdy umowa nie wskazuje innej bazy; od wymagalności [UM art. 144] | gdy umowa milczy: wiersz niżej |
| Odsetki bez stopy w umowie | należą się [UM art. 144], ustawa nie podaje stopy; sąd przyjął stopę National Bank of Rwanda od dnia wezwania (RCOMA 0148/11/CS, `pisma-zadania-uboczne.md`) | nie wpisuj stóp NBP; stopy BNR nie nazywaj ustawową i podaj jej źródło oraz datę |
| Rekompensata za odzyskiwanie | brak odpowiednika 40, 70, 100 euro | dochodź kosztów z umowy albo jako szkody [UM art. 138, 142] |
| Kara umowna | według umowy; sąd ocenia rozsądność | nie zakładaj pełnej kwoty, `umowy-klauzule.md` |
| Opłata sądowa | stała według sądu, `oplaty.md` | nie licz 5% wartości |
| Świadczenia po zwolnieniu | wielokrotność średniej płacy z 12 miesięcy: 2–7 zależnie od stażu [PP art. 31] | nie mieszaj z odszkodowaniem 3–6 miesięcy [PP art. 30] |
| Podatek i VAT | `rw-06-…` | stawki odczytaj w dniu użycia |
| Cło | wartość celna × stawka z taryfy EAC, potem podatki krajowe, `rw-06-…/modules/mod-clo-eac.md` | nie używaj taryfy UE |
| Waluta | FRW bez groszy; kurs BNR z dnia właściwego dla przepisu (w aplikacji `country_exchange_rate`) | nie używaj kursów NBP |

## Zapis wyniku

Podaj dane wejściowe, wzór, wynik zaokrąglony do 1 FRW, podstawę i datę. Gdy brakuje stopy, daty lub kwoty, wypisz brak zamiast założenia.

## Ryzyko umowy w liczbach

Oceniaj: kwota główna, maksymalna kara, odsetki za opóźnienie według umowy, koszty sporu i egzekucji, prawdopodobieństwo jako przedział. Szkoda nieprzewidywalna nie wchodzi do odszkodowania [UM art. 140–142].

## Sekcje wywoływane przez narzędzia

Nazwy sekcji są stałe we wszystkich krajach, bo wskazują je narzędzia. „NIE DOTYCZY” oznacza, że instytucji nie ma: napisz to i nie szukaj polskiego przepisu.

### MOD-KALKULATORY.md — podstawy prawne rodzajów obliczeń

Tabela „Podstawy obliczeń” wyżej.

### Kwoty ogłaszane okresowo

Komunikaty ZUS, GUS i Monitor Polski: NIE DOTYCZY. Składki i świadczenia (RSSB), progi podatkowe i kwoty minimalne odczytaj z aktu rwandyjskiego w dniu użycia, `rw-04-…` i `rw-06-…`; bez odczytu nie podawaj kwoty.

### Dni wolne

Soboty, niedziele i święta państwowe Rwandy. Wykaz świąt jest w rozporządzeniu i bywa uzupełniany; sprawdź rok w `terminy.md` i na portalu. Polskie święta: NIE DOTYCZY.
