---
name: rw-02-prawo-cywilne-rodzinne-gospodarcze
version: "1.0"
description: "Prawo cywilne, rodzinne i gospodarcze Rwandy: umowy, osoby i rodzina, spadki, spółki, niewypłacalność, zabezpieczenia, konkurencja i konsument."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-02 — Prawo cywilne, rodzinne i gospodarcze

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (13)

| Moduł | Zakres |
|---|---|
| `modules/mod-instrumenty-platnicze-leasing.md` | Czek, weksel, leasing finansowy, kwity składowe, giełda towarowa |
| `modules/mod-inwestycje-strefy-ekonomiczne-turystyka.md` | Inwestycje, strefy ekonomiczne, turystyka, gry hazardowe, rzemiosło |
| `modules/mod-konkurencja-ochrona-konsumenta.md` | Konkurencja i ochrona konsumenta |
| `modules/mod-ochrona-dziecka.md` | Ochrona dziecka |
| `modules/mod-odpowiedzialnosc-wypadki-odszkodowania.md` | Odpowiedzialność, wypadki, odszkodowania |
| `modules/mod-organizacje-pozarzadowe-wyznaniowe.md` | Organizacje pozarządowe i wyznaniowe, zbiórki |
| `modules/mod-osoby-i-rodzina.md` | Osoby, małżeństwo, pokrewieństwo, przysposobienie, opieka |
| `modules/mod-partnerstwa-spoldzielnie-fundacje-trusty.md` | Partnerstwa, spółdzielnie, fundacje, trusty |
| `modules/mod-spolki.md` | Spółki handlowe |
| `modules/mod-spoldzielnie-czlonek-organy.md` | Spółdzielnia: prawa członka, walne, kontrola, kary |
| `modules/mod-umowy.md` | Umowy: zawarcie, ważność, wykonanie, naruszenie, środki |
| `modules/mod-upadlosc-restrukturyzacja.md` | Niewypłacalność, restrukturyzacja, likwidacja, upadłość konsumencka |
| `modules/mod-ustroje-majatkowe-darowizny-spadki.md` | Ustroje majątkowe, darowizny, spadki |
| `modules/mod-zabezpieczenia-hipoteka-zastaw.md` | Zabezpieczenia: hipoteka i zabezpieczenia na rzeczach ruchomych |

## Jak pracować

1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-02-prawo-cywilne-rodzinne-gospodarcze/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
