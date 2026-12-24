---
name: rw-06-podatki-finanse-publiczne-bankowosc-aml
version: "1.2"
description: "Podatki i finanse Rwandy: dochodowy, VAT, akcyza, procedura podatkowa, finanse publiczne, banki, ubezpieczenia, rynek kapitałowy, AML."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.2 (2026-12-24): hasła spraw celnych
  Poprzednio: 1.1 (2026-12-23): EACCMA według wydania 2018, taryfa CET 2025, EAC Gazette, interpretacje RRA
  Poprzednio: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-06 — Podatki, finanse publiczne, bankowość, rynek finansowy, AML

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (12)

| Moduł | Zakres |
|---|---|
| `modules/mod-akcyza-oplaty-sektorowe.md` | Akcyza i opłaty sektorowe: paliwa, pojazdy, import, noclegi, minerały |
| `modules/mod-aml-cft.md` | Pranie pieniędzy, finansowanie terroryzmu i FIC |
| `modules/mod-bank-narodowy-banki.md` | Bank centralny, banki, gwarancje depozytów i dewizy |
| `modules/mod-clo-eac.md` | Cło i prawo celne Wspólnoty Wschodnioafrykańskiej (EAC) |
| `modules/mod-finanse-publiczne.md` | Finanse publiczne: budżet, wydatki, dług, odpowiedzialność |
| `modules/mod-mikrofinanse-platnosci-kredyt.md` | Mikrofinanse, tontines, usługi płatnicze i informacja kredytowa |
| `modules/mod-podatek-dochodowy.md` | Podatek dochodowy: osoby fizyczne, osoby prawne, podatek u źródła |
| `modules/mod-podatki-lokalne.md` | Podatki i opłaty lokalne: nieruchomości, trading licence, najem |
| `modules/mod-procedura-podatkowa.md` | Procedura podatkowa: kontrola, odwołanie, sąd, odsetki i kary |
| `modules/mod-rynek-kapitalowy.md` | Rynek kapitałowy, fundusze i depozyt papierów |
| `modules/mod-ubezpieczenia.md` | Ubezpieczenia: umowa, szkoda i nadzór |
| `modules/mod-vat.md` | Podatek od wartości dodanej (VAT) |

## Jak pracować

1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-06-podatki-finanse-publiczne-bankowosc-aml/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
