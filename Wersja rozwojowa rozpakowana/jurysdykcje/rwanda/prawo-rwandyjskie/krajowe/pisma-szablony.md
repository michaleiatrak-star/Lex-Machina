# Rwanda — szkielety pism do sądu i wzory urzędowe

**Klucze:** `JUR:pisma-szablony-podstawy`, `JUR:shared-walidacja-wymogi-kpc`, `JUR:wzory-urzedowe`, `JUR:prekluzja-dowodowa`

> Stan: 2026-12-23, teksty z Official Gazette (amategeko.gov.rw). Przepis przed użyciem odczytaj: `view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md`.
> Skill wykonawczy może wskazać polską nazwę sekcji. Szukaj tu odpowiednika według tematu, a gdy go nie ma, obowiązuje wiersz „brak odpowiednika”.

## Akty

| Skrót | Akt | Official Gazette | Status i zmiany | Źródło |
|---|---|---|---|---|
| KPC | Law n° 22/2018 of 29/04/2018 relating to the civil, commercial, labour and administrative procedure | 2018-04-29 | obowiązuje; zmienione: 217, 225, 255, 261, 266 (KPC-2021), 252, 253 (KPC-2023); dodane: 280 bis (KPC-2021), 278 bis, 278 ter (KPC-2023); uchylony: 184 (KPC-2023) | https://www.amategeko.gov.rw/view/doc/4005/4173 |
| DOW | Law n° 062/2024 of 20/06/2024 governing evidence | 2024-06-27 | obowiązuje od ogłoszenia; bez zmian; uchyla ustawę 15/2004 | https://www.amategeko.gov.rw/view/doc/5878/6138 |
| WS | Law n° 30/2018 of 02/06/2018 determining the jurisdiction of courts | 2018-06-02 | obowiązuje; 47 zmieniony przez WS-2024 | https://www.amategeko.gov.rw/view/doc/3999/4177 |

## Szkielet pozwu (SZ1)

Elementy ustawowe [KPC art. 23]; pisz w tej kolejności:

```
[SĄD: pełna nazwa z siedzibą]
POWÓD: [imię i nazwisko / firma, zawód, wiek, numer dowodu / company code, village, cell, sector, district, e-mail, telefon]
  reprezentowany przez: [adwokat, podstawa umocowania]
POZWANY: [te same dane]
PRZEDMIOT: [jednym zdaniem]; WARTOŚĆ: [kwota] FRW
I. DOPUSZCZALNOŚĆ: właściwość; termin; próba polubowna; legitymacja i interes; opłata
II. FAKTY: daty i dowody [Załącznik n]
III. ZAGADNIENIA SPORNE: 1. … 2. …
IV. ŻĄDANIA I UZASADNIENIE: dla każdego: fakty, dowody, podstawa prawna
V. WNIOSKI: 1. … 2. koszty i zwrot opłaty 3. (jeżeli trzeba) natychmiastowa wykonalność
[miejsce, data, podpis albo odcisk palca]
Załączniki: … ; dowód opłaty; pełnomocnictwo; dowód próby polubownej
```

## Odpowiedź na pozew

Zarzuty najpierw: niewłaściwość z podaniem właściwego sądu [KPC art. 93], niedopuszczalność [KPC art. 129], wady formy przed wejściem w spór [KPC art. 96],
zabezpieczenie kosztów od cudzoziemca [KPC art. 91]. Potem stanowisko do każdego zagadnienia, powództwo wzajemne bez opłaty [KPC art. 110], koszty zastępstwa [KPC art. 111].
Termin: data z wezwania, najpóźniej przed rozprawą wstępną; ustawowej liczby dni nie ustalono [KPC art. 8].

## Prekluzja dowodowa

- Po rozprawie wstępnej nie składa się dokumentów ani pism [KPC art. 75]. Wyjątek: nowy, istotny dokument lub fakt.
- Dlatego do pozwu i odpowiedzi dołącz **wszystkie** dowody, listę świadków z powodami [DOW art. 54] i wnioski o nakaz wydania dokumentów [DOW art. 4].
- W apelacji nowe dowody są dozwolone, nowe roszczenia nie [KPC art. 154].

## Walidacja przed złożeniem

| Blok | Sprawdź | Skutek braku |
|---|---|---|
| Sąd | rodzaj, wartość, miejsce [WS art. 13, 27, 31] | odmowa rejestracji [KPC art. 21] |
| Strony | komplet danych [KPC art. 23] | odmowa rejestracji |
| Droga | Abunzi, ustawa, umowa, odwołanie wstępne [KPC art. 21, 178] | odmowa rejestracji |
| Opłata | dowód wpłaty | odmowa rejestracji |
| Termin | przeliczony według `terminy.md` | odmowa rejestracji |
| Język | Ikinyarwanda [KPC art. 69] | pismo niegotowe |
| Żądanie | kompletne; późniejsza zmiana wymaga zgody stron [KPC art. 6] | utrata żądania |
| Dowody | ponumerowane, z opisem, czego dowodzą | prekluzja [KPC art. 75] |
| Podpis | strona, adwokat albo przedstawiciel | odmowa rejestracji |

## Wzory urzędowe

- Wzory będące załącznikami aktów (pracy, celne, imigracyjne, gruntowe, wykonawcze) są w Official Gazette: otwórz akt w module dziedziny i przepisz wzór z załącznika.
- Formularze elektroniczne: sprawy sądowe — system IECMS (iecms.gov.rw); podatki — RRA (etax.rra.gov.rw); spółki — Rwanda Development Board; usługi państwa — irembo.gov.rw. Wypełnia je użytkownik w portalu; aplikacja przygotowuje dane do wpisania.
- Wzoru nie odtwarzaj z pamięci. Brak pliku → napisz, który urząd go wydaje, i daj zestaw danych.

## Sekcje wywoływane przez narzędzia

Nazwy sekcji są stałe we wszystkich krajach, bo wskazują je narzędzia. „NIE DOTYCZY” oznacza, że instytucji nie ma: napisz to i nie szukaj polskiego przepisu.

### SZ1 — Pozew cywilny

Szkielet wyżej. **Opłata:** stała, `oplaty.md`; zwolnienie: `pisma-wnioski.md`. **Właściwość rzeczowa i miejscowa:** Primary Court do 20 000 000 FRW, handlowe do 5 000 000 FRW [WS art. 27]; pozostałe Intermediate Court [WS art. 31] albo Commercial Court; miejsce pozwanego [WS art. 13].

### SZ2 — Apelacja cywilna

**Termin:** 1 miesiąc od wiedzy o ogłoszeniu [KPC art. 148]; **do:** sądu odwoławczego wprost [KPC art. 149]; **treść** [KPC art. 150]. Wniosku o uzasadnienie nie składa się. Opłata według sądu: `oplaty.md`.

### SZ3 — Odpowiedź na pozew / pismo przygotowawcze

Sekcja „Odpowiedź na pozew” wyżej. Po rozprawie wstępnej pism się nie składa [KPC art. 75]. Zarządzenie o wymianie pism przygotowawczych w polskim kształcie: NIE DOTYCZY.

### SZ4 — Zażalenie

**NIE DOTYCZY prawa Rwandy.** Nie ma jednego środka o tej nazwie. Dla każdej decyzji osobny adresat i termin (od 24 godzin do 5 dni): `pisma-srodki-zaskarzenia.md`, tabela „Dobór środka”.

### SZ5 — Sprzeciw od nakazu zapłaty

**NIE DOTYCZY prawa Rwandy.** Nakazu zapłaty nie ma. Od wyroku zaocznego służy sprzeciw w 15 dni [KPC art. 142]; na drobne roszczenie odpowiada się w 15 dni [KPC art. 206].

### SZ6 — Pozew pracowniczy / odwołanie do sądu pracy

Najpierw przedstawiciele pracowników i inspektor pracy, protokół braku ugody, potem Intermediate Court. Termin 2 lata. Zwolnienia z opłaty dla pracownika nie znaleziono. Pełny tryb i kwoty: `rw-04-…/modules/mod-rozwiazanie-umowy-spory.md`. Polski termin 21 dni: NIE DOTYCZY.

### SZ7 — Zawiadomienie o przestępstwie

Adresat: Rwanda Investigation Bureau albo prokuratura. Treść: kto, co, kiedy, gdzie, szkoda, świadkowie, dowody, wniosek o zabezpieczenie. Zażalenie na odmowę wszczęcia do sądu: NIE DOTYCZY; po umorzeniu przez śledczego idzie się do prokuratury, a po bezczynności lub zamknięciu sprawy można samemu oskarżyć: `rw-03-…/modules/mod-kpk-rozprawa-srodki-zaskarzenia.md`.

### SZ8 — Wniosek nieprocesowy

Odrębnego trybu nieprocesowego nie ma. Odpowiednik: wniosek ex parte [KPC art. 189] i wspólny wniosek stron [KPC art. 195]; stan cywilny i rodzina: Primary Court [WS art. 27].

### Blok A — wymogi proceduralne

Tabela „Walidacja przed złożeniem” wyżej, wiersze Sąd, Strony, Droga, Opłata, Termin, Język, Podpis. Braków się nie uzupełnia na wezwanie jak w Polsce: registrar odmawia rejestracji [KPC art. 21], odwołanie w 5 dni [KPC art. 22].

### Blok D — prekluzja

Sekcja „Prekluzja dowodowa” wyżej [KPC art. 75].

### Blok F — wniosek o dowód ze świadka

Osoba, adres, fakt i krótkie powody [DOW art. 54]; próg 50 000 FRW [DOW art. 52].

### W1–W7 — wymogi formalne pism

Każde pismo i pozew: [KPC art. 23]. Skarga na decyzję, zawiadomienie i wezwanie: `pisma-administracja.md`, „SZ7” wyżej, `pisma-wezwania-ugoda.md`.
