---
name: rw-10-zdrowie-farmacja-zywnosc-rolnictwo
version: "1.0"
description: "Zdrowie, farmacja, żywność i rolnictwo w Rwandzie: świadczenia, pacjent, leki, zawody medyczne, ubezpieczenie zdrowotne, uprawa i hodowla."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-10 — Zdrowie, farmacja, żywność i rolnictwo

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (7)

| Moduł | Zakres |
|---|---|
| `modules/mod-hodowla-rybolowstwo-weterynaria.md` | Hodowla zwierząt, rybołówstwo i weterynaria |
| `modules/mod-leki-zywnosc-rwanda-fda.md` | Leki, wyroby medyczne, żywność, kosmetyki, tytoń: Rwanda FDA |
| `modules/mod-organy-tkanki-badania-prokreacja.md` | Organy i tkanki, badania na człowieku, prokreacja |
| `modules/mod-rolnictwo.md` | Rolnictwo: nasiona, ochrona odmian, zdrowie roślin, agrochemikalia |
| `modules/mod-swiadczenia-zdrowotne-pacjent.md` | Świadczenia zdrowotne, prawa pacjenta, odpowiedzialność medyczna |
| `modules/mod-ubezpieczenie-zdrowotne.md` | Ubezpieczenie zdrowotne: system społecznościowy, zakładowe, wojskowe, komercyjne |
| `modules/mod-zawody-medyczne.md` | Zawody medyczne: rejestracja, licencja, dyscyplina |

## Jak pracować

1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-10-zdrowie-farmacja-zywnosc-rolnictwo/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
