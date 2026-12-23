---
name: rw-08-jednostki-zdecentralizowane
version: "1.0"
description: "Jednostki zdecentralizowane Rwandy: dystrykt, miasto Kigali, prowincja, sektor, umuganda, DASSO."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-08 — Jednostki zdecentralizowane i administracja terenowa

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (4)

| Moduł | Zakres |
|---|---|
| `modules/mod-dystrykt.md` | Dystrykt, sektor, komórka, wioska |
| `modules/mod-miasto-kigali.md` | Miasto Kigali |
| `modules/mod-prace-spoleczne-umuganda-dasso-cmentarze.md` | Umuganda, DASSO, cmentarze |
| `modules/mod-prowincja-podzial-terytorialny.md` | Prowincja, gubernator, podział terytorialny |

## Jak pracować

1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-08-jednostki-zdecentralizowane/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
