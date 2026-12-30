---
name: rw-12-sadownictwo-prokuratura-zawody-prawnicze
version: "1.3"
description: "Sądy, prokuratura i zawody prawnicze Rwandy: właściwość sądów, Abunzi, RIB, adwokaci, notariusze, komornicy, arbitraż."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.3 (2026-12-30): Rwanda: klucz pisma-zadania-uboczne (lista żądań w pozwie o zapłatę); korekta: odsetki należą się także bez stopy w umowie (UM art. 144, RCOMA 0148/11/CS); wyszukiwarka adwokatów czytana po nazwisku
  1.2 (2026-12-24): zawody zaufania publicznego, porównanie z polskimi samorządami
  Poprzednio: 1.1 (2026-12-23): sąd według sektora i dystryktu (załączniki ustawy nr 30/2018)
  Poprzednio: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-12 — Sądownictwo, prokuratura i zawody prawnicze

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (10)

| Moduł | Zakres |
|---|---|
| `modules/mod-abunzi.md` | Abunzi: komitety mediacyjne |
| `modules/mod-adwokatura.md` | Adwokatura (Rwanda Bar Association) |
| `modules/mod-arbitraz-kiac.md` | Arbitraż, koncyliacja i Kigali International Arbitration Centre (KIAC) |
| `modules/mod-komornicy.md` | Komornicy (bailiffs) |
| `modules/mod-notariat.md` | Notariat |
| `modules/mod-prokuratura-rib.md` | Prokuratura (NPPA) i Rwanda Investigation Bureau (RIB) |
| `modules/mod-sedziowie-etyka.md` | Sędziowie i personel sądowy: status, etyka, dyscyplina |
| `modules/mod-ustroj-sadow.md` | Ustrój sądów |
| `modules/mod-wlasciwosc-sadow.md` | Właściwość sądów |
| `modules/mod-zawody-zaufania-publicznego.md` | Zawody zaufania publicznego: odpowiedniki polskich samorządów zawodowych |

## Jak pracować

1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-12-sadownictwo-prokuratura-zawody-prawnicze/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
