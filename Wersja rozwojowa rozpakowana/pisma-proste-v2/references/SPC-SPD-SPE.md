# SPC-SPD-SPE — Klauzula wykonalności / Egzekucja / Wezwanie przedsądowe

*Plik zawiera trzy schematy: SPC (klauzula), SPD (egzekucja), SPE (wezwanie do zapłaty).*
*Ładuj tylko odpowiednią sekcję zgodnie z typem pisma ustalonym w M2-intake.md.*

---

---

# SEKCJA SPC — Wniosek o Nadanie Klauzuli Wykonalności

*Ładuj gdy: użytkownik ma tytuł egzekucyjny (wyrok, nakaz, ugoda, akt notarialny)
i chce uzyskać klauzulę wykonalności, aby przekazać sprawę komornikowi.*

**Wymogi formalne (bramka przed wydaniem):** `JUR:wymogi-formalne-pism`, wiersz „Wniosek o klauzulę wykonalności”. Każdy element z wiersza ma wartość albo `⬛ [UZUPEŁNIJ: …]`; brak wpisz do raportu.

## PODSTAWA PRAWNA — `view JUR:pisma-proste-spc-spd-spe-podstawy` (sekcja „SEKCJA SPC — Wniosek o Nadanie Klauzuli Wykonalności”)

Przepisy, terminy i organy dla tego pisma — w module klucza (pakiet jurysdykcji). Wczytaj go przed redakcją;
brzmienie cytuj z ELI, nie z modułu.


## DANE WYMAGANE

```
□ Typ tytułu egzekucyjnego (wyrok / nakaz zapłaty / akt notarialny / ugoda sądowa)
□ Sygnatura sprawy lub repertorium notarialne
□ Data uprawomocnienia (dla orzeczeń sądowych)
□ Dane wierzyciela (imię i nazwisko / firma, adres, NIP firmy; PESEL lub NIP osoby fizycznej, gdy tytułem jest akt notarialny —
  wniosek jest wtedy pierwszym pismem w sprawie)
□ Dane dłużnika (imię i nazwisko / firma, adres)
□ Sąd, który wydał orzeczenie (właściwy do nadania klauzuli)
```

## SZABLON PISMA SPC

```
[Miejscowość], dnia [DD miesiąc RRRR] r.

[Imię i nazwisko / Nazwa firmy Wierzyciela]
[Adres]
[NIP firmy; przy akcie notarialnym także PESEL osoby fizycznej]

                        [Nazwa Sądu — właściwy do nadania klauzuli]
                        [Wydział]
                        [Adres sądu]

Sygn. akt: [sygnatura sprawy]

            WNIOSEK O NADANIE KLAUZULI WYKONALNOŚCI

Na podstawie art. 781 §1 KPC wnoszę o nadanie klauzuli wykonalności:
[wyrokowi / nakazowi zapłaty / ugodzie sądowej] wydanemu przez [Sąd]
w dniu [data] w sprawie sygn. akt [sygnatura] / [aktowi notarialnemu
sporządzonemu przez notariusza [imię i nazwisko] z dnia [data],
Rep. A nr [repertorium]],

— na rzecz wierzyciela: [imię i nazwisko / firma, adres],
— przeciwko dłużnikowi: [imię i nazwisko / firma, adres].

                       UZASADNIENIE

Wskazany tytuł egzekucyjny [uprawomocnił się / stał się wykonalny]
w dniu [data]. W celu wszczęcia postępowania egzekucyjnego niezbędne
jest uzyskanie tytułu wykonawczego poprzez nadanie klauzuli wykonalności
(art. 776 KPC).

Opłata sądowa w kwocie [kwota wg `JUR:pisma-proste-spc-spd-spe-klauzula-egzekucja`; gdy opłata nie przysługuje — pomiń zdanie] uiszczona — dowód w załączniku.

Załączniki:
1. Oryginał / odpis [tytułu egzekucyjnego].
2. Dowód uiszczenia opłaty sądowej.

                        [Miejscowość], dnia [data]
                        ___________________________
                        [Imię i nazwisko / podpis]
```

## UWAGI SPC

- Sąd właściwy, termin rozpoznania, opłata: → `view JUR:pisma-proste-spc-spd-spe-klauzula-egzekucja` (sekcja „references/SPC-SPD-SPE.md — klauzula wykonalności, wybór komornika, koszty egzekucji, doręczenie wezwania”) (podsekcja „SPC”).

---

---

# SEKCJA SPD — Wniosek o Wszczęcie Postępowania Egzekucyjnego

*Ładuj gdy: użytkownik ma tytuł wykonawczy (tytuł egzekucyjny z klauzulą)
i chce wszcząć egzekucję u komornika. Brak opłaty sądowej — opłaty egzekucyjne
pobiera komornik zgodnie z ustawą o kosztach komorniczych.*

**Wymogi formalne (bramka przed wydaniem):** `JUR:wymogi-formalne-pism`, wiersz „Wniosek o wszczęcie egzekucji”. Każdy element z wiersza ma wartość albo `⬛ [UZUPEŁNIJ: …]`; brak wpisz do raportu.

## PODSTAWA PRAWNA — `view JUR:pisma-proste-spc-spd-spe-podstawy` (sekcja „SEKCJA SPD — Wniosek o Wszczęcie Postępowania Egzekucyjnego”)

Przepisy, terminy i organy dla tego pisma — w module klucza (pakiet jurysdykcji). Wczytaj go przed redakcją;
brzmienie cytuj z ELI, nie z modułu.


## DANE WYMAGANE

```
□ Dane wierzyciela (imię i nazwisko / firma, adres, PESEL/NIP, tel./e-mail)
□ Dane dłużnika (imię i nazwisko / firma, adres, PESEL/NIP — o ile znane)
□ Tytuł wykonawczy (sygnatura + data klauzuli)
□ Kwota do wyegzekwowania (należność główna + odsetki do dnia złożenia +
  koszty zasądzone w tytule)
□ Sposób egzekucji (z rachunku bankowego / wynagrodzenia / ruchomości /
  nieruchomości / wierzytelności)
□ Dane komornika (wybór komornika przez wierzyciela — zasady i wyjątki:
  `JUR:pisma-proste-spc-spd-spe-klauzula-egzekucja`, podsekcja „SPD”)
□ Znane rachunki bankowe lub pracodawca dłużnika (opcjonalnie)
```

## SZABLON PISMA SPD

```
[Miejscowość], dnia [DD miesiąc RRRR] r.

[Imię i nazwisko / Nazwa firmy Wierzyciela]
[Adres]
[PESEL: XXXXXXXXXXX / NIP: XXX-XXX-XX-XX]
[tel.: XXXXXXXXX / e-mail: XXXXXXXXX]

                        Komornik Sądowy przy Sądzie Rejonowym
                        [imię i nazwisko komornika]
                        [Adres kancelarii komorniczej]

            WNIOSEK O WSZCZĘCIE POSTĘPOWANIA EGZEKUCYJNEGO

Na podstawie art. 797 KPC wnoszę o wszczęcie postępowania egzekucyjnego
przeciwko dłużnikowi:

[Imię i nazwisko / Nazwa firmy Dłużnika]
[Adres dłużnika]
[PESEL: XXXXXXXXXXX / NIP: XXX-XXX-XX-XX]

na podstawie tytułu wykonawczego: [opis tytułu — sąd, data, sygnatura,
data klauzuli wykonalności],

w celu wyegzekwowania należności:
- należność główna:          [kwota] zł
- odsetki [ustawowe/umowne] od dnia [data] do dnia zapłaty
- koszty procesu:            [kwota] zł
- koszty klauzuli:           [kwota] zł
                      ─────────────────
ŁĄCZNIE:                     [kwota] zł (plus dalsze odsetki)

                        SPOSOBY EGZEKUCJI

Na podstawie art. 799 KPC wnoszę o prowadzenie egzekucji z:
□ rachunku bankowego dłużnika [bank: __________ / numer rachunku: __________]
□ wynagrodzenia za pracę (pracodawca: __________)
□ wierzytelności i innych praw majątkowych
□ ruchomości dłużnika
□ nieruchomości (adres: __________) — [tylko dla dużych kwot]

[Opcjonalnie: wniosek o zwrócenie się do ZUS, US, banków o informacje o majątku
dłużnika / o poszukiwanie majątku — podstawa: `JUR:pisma-proste-spc-spd-spe-klauzula-egzekucja`,
podsekcja „SPD”]

W załączeniu przekazuję tytuł wykonawczy.

Załączniki:
1. Tytuł wykonawczy (oryginał).
2. [Dowód zaliczki — jeśli komornik wymaga]

                        [Miejscowość], dnia [data]
                        ___________________________
                        [Imię i nazwisko / podpis]
```

## UWAGI SPD

- Wybór komornika, zaliczki i opłaty komornicze: → `view JUR:pisma-proste-spc-spd-spe-klauzula-egzekucja` (sekcja „references/SPC-SPD-SPE.md — klauzula wykonalności, wybór komornika, koszty egzekucji, doręczenie wezwania”) (podsekcja „SPD”).
- Warto dołączyć do wniosku znane informacje o majątku dłużnika (rachunki, pracodawca) —
  przyspiesza egzekucję.

---

---

# SEKCJA SPE — Wezwanie Przedsądowe do Zapłaty

*Ładuj gdy: użytkownik chce wysłać wezwanie do zapłaty przed wniesieniem pozwu.
Brak opłaty sądowej. Dokument nie jest pismem procesowym — jest prywatnym
wezwaniem dłużnika.*

**Wymogi formalne (bramka przed wydaniem):** `JUR:wymogi-formalne-pism`, wiersz „Wezwanie do zapłaty”. Każdy element z wiersza ma wartość albo `⬛ [UZUPEŁNIJ: …]`; brak wpisz do raportu.

## PODSTAWA PRAWNA — `view JUR:pisma-proste-spc-spd-spe-podstawy` (sekcja „SEKCJA SPE — Wezwanie Przedsądowe do Zapłaty”)

Przepisy, terminy i organy dla tego pisma — w module klucza (pakiet jurysdykcji). Wczytaj go przed redakcją;
brzmienie cytuj z ELI, nie z modułu.


## DANE WYMAGANE

```
□ Dane wierzyciela (imię i nazwisko / firma, adres, NIP firmy)
□ Dane dłużnika (imię i nazwisko / firma, adres)
□ Podstawa zobowiązania (umowa, delikt, bezpodstawne wzbogacenie — data i opis)
□ Kwota należności głównej
□ Data, od której naliczane są odsetki
□ Termin do zapłaty (standardowo 7 lub 14 dni od doręczenia)
□ Numer rachunku bankowego do zapłaty (sprawdź cyfry kontrolne; przy błędzie pole do uzupełnienia,
  a w części roboczej informacja, że podany numer jest nieprawidłowy)
□ Co dłużnik odpowiedział dotychczas: uznanie długu i każdy powód zwłoki (np. „zapłacimy, gdy wpłyną
  środki od odbiorcy”, reklamacja, potrącenie)
□ Forma doręczenia (list polecony za potwierdzeniem odbioru — zalecana)
```

## SZABLON PISMA SPE

```
[Miejscowość], dnia [DD miesiąc RRRR] r.

[Imię i nazwisko / Nazwa firmy Wierzyciela]
[Adres]
[firma: NIP: XXX-XXX-XX-XX]

[Imię i nazwisko / Nazwa firmy Dłużnika]
[Adres]

            WEZWANIE DO ZAPŁATY

Niniejszym wzywam Pana/Panią/[nazwę firmy] do zapłaty kwoty:

[kwota słownie] ([kwota liczbowo] zł)

wraz z odsetkami [ustawowymi za opóźnienie / umownymi w wysokości ___%]
naliczanymi od dnia [data] do dnia zapłaty,

— w terminie [7 / 14] dni od dnia doręczenia niniejszego wezwania —

na rachunek bankowy:
[numer rachunku]
[nazwa banku]
z dopiskiem: „[opis tytułu zapłaty]"

                       PODSTAWA ROSZCZENIA

Powyższa należność wynika z [opisu stosunku prawnego: umowy z dnia [data] /
świadczenia nienależnego / szkody wyrządzonej w dniu [data] / innej podstawy].

[Opis zdarzenia: co, kiedy, ile — bez zbędnych emocji, rzeczowo.]

[Gdy dłużnik podał powód zwłoki lub odmowy: przytocz go i odpowiedz na niego wprost, osobno na każdy
powód. Uznanie długu przytocz dosłownie, z datą.]

Wobec braku zapłaty w wyznaczonym terminie zostanie skierowane
powództwo do właściwego sądu, co wiązać się będzie z koniecznością
poniesienia przez Pana/Panią/[firmę] kosztów postępowania sądowego
i egzekucyjnego.

                        [Miejscowość], dnia [data]
                        ___________________________
                        [Imię i nazwisko / podpis]
```

## UWAGI SPE

- Wezwanie wysyłaj **listem poleconym za potwierdzeniem odbioru** — dowód doręczenia może
  być potrzebny w procesie.
- Odsetki (konsument / B2B), doręczenie przez komornika: → `view JUR:pisma-proste-spc-spd-spe-klauzula-egzekucja` (sekcja „references/SPC-SPD-SPE.md — klauzula wykonalności, wybór komornika, koszty egzekucji, doręczenie wezwania”) (podsekcja „SPE”).
- Zachowaj kopię wezwania i potwierdzenie nadania — sąd może wymagać wykazania
  próby polubownego rozwiązania sporu (`JUR:pisma-proste-spc-spd-spe-podstawy`).

---

# SEKCJA SPE-OSTATECZNE — przekierowanie

Jeżeli użytkownik chce wysłać wezwanie ostateczne, po bezskutecznym wcześniejszym wezwaniu albo bezpośrednio przed pozwem, nie używaj zwykłego wariantu SPE. Wczytaj `references/SPE-ostateczne.md`.
