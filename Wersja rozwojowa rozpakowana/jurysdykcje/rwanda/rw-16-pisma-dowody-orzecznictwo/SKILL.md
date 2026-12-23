---
name: rw-16-pisma-dowody-orzecznictwo
version: "1.0"
description: "Pisma, dowody i orzecznictwo Rwandy: pozew, terminy, rozprawa, środki zaskarżenia, egzekucja, dowody, sygnatury i Rwanda Law Reports."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-16 — Pisma, dowody, orzecznictwo i egzekucja

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (6)

| Moduł | Zakres |
|---|---|
| `modules/mod-dowody.md` | Dowody |
| `modules/mod-kpc-egzekucja-zabezpieczenie.md` | Procedura cywilna: zabezpieczenie, zajęcie, egzekucja i licytacja |
| `modules/mod-kpc-rozprawa-wyrok.md` | Procedura cywilna: rozprawa, incydenty, wyrok |
| `modules/mod-kpc-srodki-zaskarzenia.md` | Procedura cywilna: środki zaskarżenia i tryby szczególne |
| `modules/mod-kpc-wszczecie-pozew-terminy.md` | Procedura cywilna, handlowa, pracownicza i administracyjna: pozew, doręczenia, rozprawa wstępna, terminy |
| `modules/mod-orzecznictwo-rlr.md` | Orzecznictwo: sygnatury, Rwanda Law Reports, cytowanie |

## Jak pracować

1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-16-pisma-dowody-orzecznictwo/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
