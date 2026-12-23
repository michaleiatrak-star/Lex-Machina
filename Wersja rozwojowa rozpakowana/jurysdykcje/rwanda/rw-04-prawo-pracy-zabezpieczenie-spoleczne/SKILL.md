---
name: rw-04-prawo-pracy-zabezpieczenie-spoleczne
version: "1.0"
description: "Prawo pracy i zabezpieczenie społeczne Rwandy: umowa o pracę, zwolnienie, spory, RSSB, emerytury, świadczenia macierzyńskie, niepełnosprawność."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-04 — Prawo pracy i zabezpieczenie społeczne

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (6)

| Moduł | Zakres |
|---|---|
| `modules/mod-bhp-praca-dzieci-kary.md` | BHP, praca dzieci, zatrudnianie cudzoziemców, inspekcja i kary |
| `modules/mod-osoby-z-niepelnosprawnosciami.md` | Prawa osób z niepełnosprawnościami i kombatantów z niepełnosprawnością |
| `modules/mod-rozwiazanie-umowy-spory.md` | Rozwiązanie umowy o pracę, odprawy, spory |
| `modules/mod-stosunek-pracy.md` | Stosunek pracy: zawarcie, czas pracy, urlopy, wynagrodzenie |
| `modules/mod-zabezpieczenie-spoleczne-emerytury.md` | Zabezpieczenie społeczne: składki, emerytury, wypadki, oszczędności długoterminowe |
| `modules/mod-zasilek-macierzynski.md` | Świadczenia macierzyńskie |

## Jak pracować

1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-04-prawo-pracy-zabezpieczenie-spoleczne/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
