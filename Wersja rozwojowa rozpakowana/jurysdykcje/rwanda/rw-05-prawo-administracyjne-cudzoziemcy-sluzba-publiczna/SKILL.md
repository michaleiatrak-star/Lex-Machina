---
name: rw-05-prawo-administracyjne-cudzoziemcy-sluzba-publiczna
version: "1.0"
description: "Prawo administracyjne Rwandy: odwołanie i skarga na decyzję, imigracja, obywatelstwo, uchodźcy, służba publiczna, dostęp do informacji, edukacja."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-05 — Prawo administracyjne, cudzoziemcy, służba publiczna

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (8)

| Moduł | Zakres |
|---|---|
| `modules/mod-dostep-do-informacji-publicznej.md` | Dostęp do informacji publicznej |
| `modules/mod-edukacja-nauka-kultura-sport.md` | Edukacja, nauka, dziedzictwo kulturowe, sport, statystyka |
| `modules/mod-ewidencja-ludnosci-tozsamosc.md` | Ewidencja ludności i cyfrowa tożsamość |
| `modules/mod-imigracja-emigracja.md` | Imigracja i emigracja |
| `modules/mod-instytucje-publiczne-prywatyzacja.md` | Instytucje publiczne, spółki państwowe, prywatyzacja, zbywanie majątku państwa |
| `modules/mod-obywatelstwo-uchodzcy.md` | Obywatelstwo, uchodźcy, bezpaństwowcy |
| `modules/mod-postepowanie-przed-administracja-skarga.md` | Decyzja administracyjna: odwołanie i skarga do sądu |
| `modules/mod-sluzba-publiczna.md` | Służba publiczna: zatrudnienie, dyscyplina, odwołania, odejście |

## Jak pracować

1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-05-prawo-administracyjne-cudzoziemcy-sluzba-publiczna/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
