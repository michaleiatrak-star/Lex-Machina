---
name: rw-13-sluzby-obrona-policja
version: "1.0"
description: "Służby Rwandy: policja, siły zbrojne, wywiad, broń, prywatna ochrona, zgromadzenia publiczne."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-13 — Służby, obrona, policja i bezpieczeństwo

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (4)

| Moduł | Zakres |
|---|---|
| `modules/mod-bron-ochrona-prywatna.md` | Broń, materiały wybuchowe, prywatna ochrona |
| `modules/mod-obrona-wojsko.md` | Obrona i wojsko |
| `modules/mod-policja.md` | Policja: uprawnienia, zgromadzenia, użycie siły |
| `modules/mod-wywiad-niss.md` | Wywiad i bezpieczeństwo narodowe (NISS) |

## Jak pracować

1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-13-sluzby-obrona-policja/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
