---
name: rw-09-ziemia-budownictwo-srodowisko-energia-transport
version: "1.0"
description: "Ziemia, budownictwo, środowisko, energia, górnictwo i transport w Rwandzie: tytuł do gruntu, wywłaszczenie, pozwolenia, ruch drogowy, lotnictwo."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-09 — Ziemia, budownictwo, środowisko, energia, górnictwo, transport

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (10)

| Moduł | Zakres |
|---|---|
| `modules/mod-budownictwo-planowanie-mieszkalnictwo.md` | Budownictwo, planowanie przestrzenne, mieszkalnictwo |
| `modules/mod-energia-paliwa.md` | Energia elektryczna, paliwa, ropa i gaz |
| `modules/mod-gornictwo.md` | Górnictwo i kamieniołomy |
| `modules/mod-lotnictwo-kosmos.md` | Lotnictwo cywilne, drony i przestrzeń kosmiczna |
| `modules/mod-przyroda-lasy-woda.md` | Przyroda, lasy, woda, klęski żywiołowe |
| `modules/mod-ruch-drogowy.md` | Ruch drogowy |
| `modules/mod-srodowisko.md` | Środowisko |
| `modules/mod-transport-ladowy-wodny.md` | Transport lądowy i wodny, drogi |
| `modules/mod-wywlaszczenie-wycena.md` | Wywłaszczenie i wycena nieruchomości |
| `modules/mod-ziemia.md` | Grunty |

## Jak pracować

1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-09-ziemia-budownictwo-srodowisko-energia-transport/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
