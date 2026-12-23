---
name: rw-01-ustroj-konstytucyjny-i-zrodla-prawa
version: "1.0"
description: "Prawo konstytucyjne Rwandy: Konstytucja, parlament, wybory, partie, źródła prawa, ogłaszanie aktów i języki urzędowe."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-01 — Ustrój konstytucyjny i źródła prawa

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (5)

| Moduł | Zakres |
|---|---|
| `modules/mod-konstytucja-zasady-organy.md` | Konstytucja: zasady ustroju, Prezydent, Parlament, Rząd |
| `modules/mod-parlament-proces-ustawodawczy.md` | Parlament i proces ustawodawczy, kontrola rządu |
| `modules/mod-symbole-panstwowe-odznaczenia.md` | Symbole państwowe, bohaterowie, odznaczenia |
| `modules/mod-wybory-referendum-partie.md` | Wybory, referendum, organizacje polityczne |
| `modules/mod-zrodla-prawa-oglaszanie-jezyki.md` | Źródła prawa, ogłaszanie, języki, wykładnia |

## Jak pracować

1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-01-ustroj-konstytucyjny-i-zrodla-prawa/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
