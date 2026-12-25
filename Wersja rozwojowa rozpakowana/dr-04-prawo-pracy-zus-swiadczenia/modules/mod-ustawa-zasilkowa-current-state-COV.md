---
module: ustawa-zasilkowa-current-state-COV
version: "1.0"
verified_on: "2026-08-28"
coverage: "B+/COV — kompletna mapa 13 rozdziałów ustawy zasiłkowej"
source_policy: "RZĄD 1 ELI"
---

# Ustawa zasiłkowa — current-state COV

**Akt:** KP — t.j. Dz.U. 2026 poz. 1245 (stan 2026-08-27; zm. 2026/1046 od 2026-11-05 — art. 18³ᵃ, 18³ᵈ, 18³ᵉ, 18³ᶠ (dodany), 18³ᵍ (dodany), 94, 94³, 94³ᵃ (dodany), 104¹: mobbing i równe traktowanie, oba brzmienia w t.j. z odnośnikami).
**Akt:** SUS (ustawa o systemie ubezpieczeń społecznych) — t.j. Dz.U. 2026 poz. 1474 (stan 2026-10-04; zm. 2025/1413 od 2026-11-01 — art. 45, 50; 2026/1556 od 2026-12-10 — art. 4 pkt 2 lit. zf, art. 6 ust. 4d, art. 13 pkt 2b–2c (dod.: asystenci osobiści świadczący asystencję na podstawie kontraktu); 2026/507 [OD 2028-11-01: 2026/507] — art. 36b, 43; 2026/1605 [OD 2028-01-01: 2026/1605] — art. 36d ust. 2 pkt 4 (uchyl.), ust. 3; przejściowy art. 23; 2026/1713 [OD 2027-12-17: 2026/1713] — art. 24 ust. 6a, art. 50 ust. 3 pkt 8a (dod.), ust. 18a (dod.); 2026/1752 [OD 2027-09-22: 2026/1752] — art. 4 pkt 2 lit. pa, art. 6 ust. 1 pkt 19, art. 9 ust. 6, art. 11, art. 13 pkt 13 i 15a, art. 16 ust. 8, art. 18 ust. 5b, 15 i 17 (dod.), art. 36 ust. 2a (doktoranci); przyszłe ujęte w t.j.: 2026/26 [OD 2027-01-01: 2026/26] — art. 68 ust. 1 i 2, 73 ust. 3, 77 ust. 5 (uchylony), 85a ust. 1, 85c–85j (tryb orzekania i sprzeciwu; sprawy w toku: art. 38 ustawy 2026/26)).
**Akt:** UZas (ustawa zasiłkowa) — t.j. Dz.U. 2026 poz. 854 (zm. 2026/441 od 2026-07-01 — art. 1, 2, 61b, 69; 2026/1123 [OD 2028-01-01: 2026/1123] — art. 32; 2026/1752 [OD 2027-09-22: 2026/1752] — art. 49 ust. 1 pkt 5 (dod.), art. 50 ust. 3 (dod.) (doktoranci); przyszłe ujęte w t.j.: 2026/26 [OD 2027-01-01: 2026/26] — art. 9 ust. 4 (dodany), 17 ust. 1d i 1e (dodane), 18 ust. 3, 18 ust. 4–6 (uchylone), 23 ust. 6, 59 ust. 4a (dodany)).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-22 (nowelizacje po t.j.; W-1: 2026-11-14; W-1: terminy, progi i kwoty porównane z t.j.).
**Stan prawny na dzień:** 2026-12-22 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

## 1. Baza

Ustawa z 25 czerwca 1999 r. o świadczeniach pieniężnych z ubezpieczenia
społecznego w razie choroby i macierzyństwa.

**Aktualny t.j.: Dz.U. 2026 poz. 854**, obwieszczenie z 19.06.2026,
stan prawny tekstu jednolitego na 17.06.2026.

- https://eli.gov.pl/eli/DU/2026/854/ogl

## 2. Mapa całej struktury

| Rozdział | Zakres | Routing |
|---|---|---|
| 1 — Przepisy ogólne | art. 1–3 | `mod-ustawa-zasilkowa-choroba-macierzynstwo.md` |
| 2 — Zasiłek chorobowy | od art. 4 | jw. |
| 3 — Świadczenie rehabilitacyjne | od art. 18 | jw. + moduły świadczeń pokrewnych |
| 4 — Zasiłek wyrównawczy | od art. 23 | jw. |
| 5 — uchylony | brak aktywnej treści materialnej | jawnie oznaczony w tym indeksie |
| 6 — Zasiłek macierzyński | od art. 29 | moduł główny + aktualny Kodeks pracy |
| 7 — Zasiłek opiekuńczy | od art. 32 | moduł główny |
| 8 — Podstawa wymiaru zasiłków pracowników | od art. 36 | moduł główny |
| 9 — Podstawa wymiaru zasiłków niepracowników | od art. 48 | moduł główny + SUS |
| 10 — Dokumentowanie prawa i kontrola orzekania | od art. 53 | moduł główny + aktualne reguły kontroli |
| 11 — Ustalanie prawa i wypłata | od art. 61 | moduł główny + routing ZUS/KPC |
| 12 — Zmiany w przepisach obowiązujących | art. 71–80 pominięte | zakres historyczno-techniczny |
| 13 — Przepisy przejściowe i końcowe | od art. 81 | ten indeks + temporal gate |

## 3. Szczególna temporalność 2026

Tekst jednolity integruje zmiany wcześniejsze, ale samo istnienie t.j. nie
usuwa potrzeby badania przepisów przejściowych. Obwieszczenie przywołuje
m.in. różne daty wejścia zmian wynikających z ustaw 2025/1083, 2026/26
i 2026/441. Dla świadczenia ustal:
- datę powstania niezdolności / zdarzenia;
- okres ubezpieczenia;
- datę urodzenia/przyjęcia dziecka, gdy dotyczy;
- moment wszczęcia postępowania i przepisy przejściowe.

## 4. COV vs FULL

`B+/COV` = pełna aktualna struktura 13 rozdziałów jest jawnie zmapowana
do realnej treści i fresh gate. Nie oznacza to kompletnego komentarza do
każdego ustępu, wyjątku, wzoru dokumentu ani stanu historycznego.

## 5. F-108

F-108/30: **B+/COV**. `FULL`: nieprzyznany.
