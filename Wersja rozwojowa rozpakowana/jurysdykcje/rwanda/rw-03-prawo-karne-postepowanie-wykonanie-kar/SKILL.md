---
name: rw-03-prawo-karne-postepowanie-wykonanie-kar
version: "1.1"
description: "Prawo karne Rwandy: przestępstwa i kary, postępowanie karne, areszt, korupcja, ludobójstwo, handel ludźmi, narkotyki, wykonanie kar, ekstradycja."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.1 (2026-12-24): kwalifikator karnomaterialny (indeks i 8 części, bloki jak w polskim) pod `JUR:kwalifikator-karny`
  Poprzednio: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-03 — Prawo karne, postępowanie karne i wykonanie kar

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (12)

| Moduł | Zakres |
|---|---|
| `modules/mod-KK-kwalifikator-karnomaterialny.md` | Kwalifikacja czynu krok po kroku: drzewa, kary, linia obrony; części w `modules/kwalifikator-karnomaterialny/` |
| `modules/mod-ekstradycja-pomoc-prawna.md` | Ekstradycja, pomoc prawna i przekazanie spraw |
| `modules/mod-kk-czesc-ogolna.md` | Prawo karne: część ogólna, kary, przedawnienie, recydywa |
| `modules/mod-kk-mienie-dokumenty-porzadek.md` | Przestępstwa przeciwko mieniu, dokumentom, wymiarowi sprawiedliwości i państwu |
| `modules/mod-kk-przeciwko-osobie.md` | Przestępstwa przeciwko życiu, zdrowiu, wolności, czci i seksualności |
| `modules/mod-korupcja-mienie-z-przestepstwa.md` | Korupcja i odzyskiwanie mienia pochodzącego z przestępstwa |
| `modules/mod-kpk-dochodzenie-zatrzymanie-areszt.md` | Postępowanie karne: dochodzenie, zatrzymanie, areszt tymczasowy |
| `modules/mod-kpk-rozprawa-srodki-zaskarzenia.md` | Postępowanie karne: rozprawa, wyrok, środki zaskarżenia |
| `modules/mod-ludobojstwo-ideologia-przemoc-plec.md` | Ideologia ludobójstwa, upamiętnienie i przemoc ze względu na płeć |
| `modules/mod-narkotyki.md` | Narkotyki, substancje psychotropowe i prekursory |
| `modules/mod-sluzba-wiezienna-wykonanie-kar.md` | Służba więzienna, prawa osadzonych, zwolnienie i zatarcie skazania |
| `modules/mod-terroryzm-handel-ludzmi.md` | Terroryzm i handel ludźmi |

## Jak pracować

0. Pytanie o czyn, zarzut albo karę: najpierw kwalifikator (`JUR:kwalifikator-karny`), potem właściwa jego część i test P1–P5.
1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-03-prawo-karne-postepowanie-wykonanie-kar/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
