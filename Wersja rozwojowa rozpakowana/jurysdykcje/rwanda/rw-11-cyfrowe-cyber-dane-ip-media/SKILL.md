---
name: rw-11-cyfrowe-cyber-dane-ip-media
version: "1.0"
description: "Prawo cyfrowe Rwandy: dane osobowe, cyberprzestępstwa, łączność i podpis elektroniczny, własność intelektualna, media, aktywa wirtualne."
dependencies:
  requires:
    - shared
    - prawo-rwandyjskie
changelog: |
  Wersja bieżąca: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# RW-11 — Prawo cyfrowe, cyberbezpieczeństwo, dane, własność intelektualna, media

## Zakaz cytowania z pamięci

Przed każdym powołaniem przepisu, terminu, kwoty, kary albo sygnatury odczytaj tekst w źródle urzędowym w tej samej odpowiedzi:
`view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md` (portal amategeko.gov.rw, ustawy zmieniające, wersja językowa). Moduł wskazuje przepis i drogę;
o treści rozstrzyga odczyt. Bez odczytu oznacz „niezweryfikowane” i nie podawaj brzmienia.

Przed wysłaniem odpowiedzi: `view shared/SELF-CHECK-ANTY-FASADA.md`.

## Moduły (7)

| Moduł | Zakres |
|---|---|
| `modules/mod-aktywa-wirtualne.md` | Aktywa wirtualne |
| `modules/mod-cyberprzestepstwa-ncsa.md` | Cyberprzestępstwa i National Cyber Security Authority |
| `modules/mod-dane-osobowe.md` | Ochrona danych osobowych i prywatności |
| `modules/mod-ict-transakcje-elektroniczne.md` | ICT: łączność, podpis i umowa elektroniczna, handel w sieci, domeny, poczta |
| `modules/mod-media.md` | Media, dziennikarze, sprostowanie i nadawanie |
| `modules/mod-prawo-autorskie.md` | Prawo autorskie i prawa pokrewne |
| `modules/mod-wlasnosc-przemyslowa.md` | Własność przemysłowa: patenty, znaki towarowe, wzory, oznaczenia geograficzne |

## Jak pracować

1. Wybierz moduł z tabeli; akt bez modułu znajdź w `rw-11-cyfrowe-cyber-dane-ip-media/MAPA-AKTOW.md` i odczytaj z portalu.
2. Sprawdź ustawy zmieniające w sekcji „Akty” modułu: portal nie ma tekstów jednolitych.
3. Ustal datę zdarzenia i przepisy przejściowe, jeżeli akt jest z lat 2024–2026.
4. Droga sądowa i terminy: `rw-12-sadownictwo-prokuratura-zawody-prawnicze`, `rw-16-pisma-dowody-orzecznictwo`.
5. Pismo albo umowa: narzędzie wykonawcze systemu, z parametrami krajowymi z `prawo-rwandyjskie/JURYSDYKCJA.md`.

## Powiązania

- Wchodzi z: `prawo-rwandyjskie` → `ROUTING-MAP.md` → ten skill.
- Zastrzeżenie na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`.
