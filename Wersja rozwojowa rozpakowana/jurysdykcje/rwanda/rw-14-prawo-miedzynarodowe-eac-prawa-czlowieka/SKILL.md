---
name: rw-14-prawo-miedzynarodowe-eac-prawa-czlowieka
version: "1.0"
description: "Prawo międzynarodowe w Rwandzie: umowy międzynarodowe, Wspólnota Wschodnioafrykańska, prawa człowieka, orzeczenia zagraniczne."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-14 — Prawo międzynarodowe, Wspólnota Wschodnioafrykańska, prawa człowieka

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (4)

| Moduł | Zakres |
|---|---|
| `modules/mod-eac.md` | Wspólnota Wschodnioafrykańska (EAC) i wybór posłów do EALA |
| `modules/mod-orzeczenia-zagraniczne-prawo-wlasciwe.md` | Uznanie orzeczeń zagranicznych, dokumenty z zagranicy, prawo właściwe |
| `modules/mod-prawa-czlowieka-nchr.md` | Prawa człowieka i National Commission for Human Rights |
| `modules/mod-umowy-miedzynarodowe-ratyfikacja.md` | Umowy międzynarodowe w porządku krajowym |

## Jak pracować

1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-14-prawo-miedzynarodowe-eac-prawa-czlowieka/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
