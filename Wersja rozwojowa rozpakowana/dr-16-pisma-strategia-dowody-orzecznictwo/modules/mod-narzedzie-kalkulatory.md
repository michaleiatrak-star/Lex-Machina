# Kalkulatory Procesowe — Prawo Polskie v2

**Akt:** KC — t.j. Dz.U. 2026 poz. 795 (przyszłe: 2026/507 [OD 2028-11-01: 2026/507]); sprawdzone z t.j. w ELI 2026-12-18.
**Akt:** KP — t.j. Dz.U. 2026 poz. 1245; sprawdzone z t.j. w ELI 2026-12-18.
**Akt:** KPC — t.j. Dz.U. 2026 poz. 468 (zm. po t.j.: 2026/473 od 2026-07-08; 2026/830 od 2026-07-08; 2026/1003 od 2026-10-28; 2026/1046 od 2026-11-05; 2026/1296 od 2026-11-06; przyszłe: 2026/1608 [OD 2027-01-03: 2026/1608] — art. 477¹⁴; przyszłe ujęte w t.j.: 2026/26 [OD 2027-01-01: 2026/26] — art. 477⁹ § 2¹ i 3¹, 477¹⁴ § 4 (orzeczenia ZUS; przejściowy art. 38 ust. 2 ustawy 2026/26)); sprawdzone z t.j. w ELI 2026-12-18.
**Akt:** UDWP (ustawa o dniach wolnych od pracy) — t.j. Dz.U. 2025 poz. 296; sprawdzone z t.j. w ELI 2026-12-18.
**Akt:** UEP (ustawa o emeryturach pomostowych) — t.j. Dz.U. 2024 poz. 1696; sprawdzone z t.j. w ELI 2026-12-18.

**Stan prawny na dzień:** 2026-12-18 (t.j. i nowelizacje w nagłówku **Akt:**; zmiany późniejsze sprawdź w ELI).

Plik wczytywany **wyłącznie gdy sprawa wymaga obliczeń.**
Zawiera: kalkulator terminów, zachowku, nadgodzin, emerytury.

⛔ Terminy, odsetki, wynagrodzenie, alimenty, opłata sądowa, przedawnienie i zachowek liczy `shared/tools/kalkulatory.py` (opis: `shared/MOD-KALKULATORY.md`): przesuwa koniec terminu z soboty i dnia wolnego według stanu na dany rok (6.01 od 2011, Wigilia od 2025, art. 1a), stopy odsetek bierze z obwieszczeń w M.P. Poniższe karty to ściąga podstaw prawnych; daty i kwoty podawaj z wyniku narzędzia, nie z ręcznego dodawania dni.

---

## KALKULATOR TERMINÓW

Po otrzymaniu daty doręczenia oblicz automatycznie wszystkie krytyczne terminy:

```
DATA DORĘCZENIA: [DD.MM.RRRR]
↓
Oblicz:
  + 7 dni      → sprzeciw od wyroku nakazowego (wykroczenia, art. 94 § 1 KPW w zw. z art. 506 § 1 KPK) ZAWITY
  + 14 dni     → odwołanie od decyzji administracyjnej (art. 129 §2 KPA) ZAWITY
  + 14 dni     → sprzeciw od orzeczenia lekarza orzecznika ZUS ZAWITY
  + 14 dni     → odstąpienie od umowy (internet / poza lokalem, art. 27 uPK)
  + 21 dni     → odwołanie od wypowiedzenia / dyscyplinarki (art. 264 KP) ZAWITY
  + 30 dni     → skarga do WSA (art. 53 §1 PPSA)
  + 1 miesiąc  → odwołanie od decyzji ZUS do sądu (art. 477⁹ §1 KPC)
  + 6 tygodni  → zaskarżenie uchwały wspólnoty mieszkaniowej (art. 25 uWŁ)
  + 6 miesięcy → oświadczenie o przyjęciu / odrzuceniu spadku (art. 1015 KC)

OSTRZEŻENIA:
  Termin < 5 dni:   🚨 PILNE — zostały X dni!
  Termin minął:     ❌ TERMIN UPŁYNĄŁ — sprawdź możliwość przywrócenia (art. 168 KPC / 58 KPA)
```

### Tabela terminów — reference card

| Termin | Czynność | Podstawa | Typ |
|---|---|---|---|
| **7 dni** | Sprzeciw od wyroku nakazowego | art. 94 § 1 KPW w zw. z art. 506 § 1 KPK | ZAWITY |
| **14 dni** | Odwołanie od decyzji adm. | art. 129 §2 KPA | ZAWITY |
| **14 dni** | Sprzeciw od orzeczenia ZUS | art. 14 ust. 2a FUS (do 31.12.2026); od 1.01.2027 — art. 85f ustawy o systemie ubezpieczeń społecznych (ustawa `2026/26`) | ZAWITY |
| **14 dni** | Odstąpienie od umowy (internet) | art. 27 uPK | PREKLUZYJNY |
| **21 dni** | Odwołanie od wypowiedzenia | art. 264 KP | ZAWITY |
| **30 dni** | Skarga do WSA | art. 53 §1 PPSA | ZAWITY |
| **1 miesiąc** | Odwołanie ZUS do sądu | art. 477⁹ KPC | ZAWITY |
| **1 miesiąc** | Termin dyscyplinarki (dla pracodawcy) | art. 52 §2 KP | ZAWITY |
| **6 tygodni** | Zaskarżenie uchwały WM | art. 25 uWŁ | ZAWITY |
| **6 miesięcy** | Przyjęcie / odrzucenie spadku | art. 1015 KC | ZAWITY |
| **3 lata** | Przedawnienie — roszczenia prac. | art. 291 KP | PRZEDAWNIENIE |
| **3 lata** | Przedawnienie — delikt od wiedzy | art. 442¹ §1 KC | PRZEDAWNIENIE |
| **5 lat** | Zachowek — przedawnienie (od ogłoszenia testamentu albo od otwarcia spadku — § 1 / § 2–4) | art. 1007 KC | PRZEDAWNIENIE |
| **6 lat** | Przedawnienie ogólne KC | art. 118 KC | PRZEDAWNIENIE |

---

## KALKULATOR ZACHOWKU

```
KROK 1 — SUBSTRAT ZACHOWKU:
  Czysta wartość spadku (aktywa − długi):        [X] zł
  + Darowizny doliczane (z 10 lat przed śmiercią): [Y] zł
  = Substrat zachowku:                            [X + Y] zł

KROK 2 — UDZIAŁ ZACHOWKOWY:
  Uprawniony małoletni lub trwale niezdolny do pracy:  2/3 udziału ustawowego
  Pozostali uprawnieni (pełnoletni, zdolni do pracy):  1/2 udziału ustawowego

KROK 3 — WYLICZENIE:
  Zachowek = substrat × udział zachowkowy × udział w dziedziczeniu ustawowym

PRZYKŁAD:
  Substrat: 300 000 zł | Uprawniony: syn (pełnoletni) | Dziedziczą: 2 dzieci
  Udział ustawowy syna: 1/2 | Udział zachowkowy: 1/2 × 1/2 = 1/4
  Zachowek = 300 000 × 1/4 = 75 000 zł

PRZEDAWNIENIE: 5 lat — wobec spadkobierców od OGŁOSZENIA TESTAMENTU (art. 1007 § 1 KC);
  wobec obdarowanych, zapisobierców windykacyjnych i fundacji rodzinnej — od OTWARCIA SPADKU
  (§ 2–4). ⛔ Poprzednio „od otwarcia testamentu" — takiego punktu startowego ustawa nie zna.
SUBSTRAT: nie dolicza się drobnych darowizn zwyczajowo przyjętych ani darowizn sprzed ponad
  10 lat (wstecz od otwarcia spadku) na rzecz osób NIEBĘDĄCYCH spadkobiercami ani uprawnionymi
  do zachowku (art. 994 § 1 KC); darowizny dla spadkobierców i uprawnionych — dolicza się bez
  względu na datę. ✅ RZĄD 1 2026-09-16f
```

---

## KALKULATOR NADGODZIN

```
KROK 1 — STAWKA GODZINOWA:
  Stawka = wynagrodzenie miesięczne brutto ÷ (wymiar etatu × 4,33 × 8h)

KROK 2 — DOPŁATA:
  Godziny w dzień powszedni (normalne):      +50% stawki godzinowej
  Godziny przekraczające dobowy wymiar:       +50% lub +100% (zależy od normy)
  Godziny w porze nocnej (21:00–7:00):       +100% stawki
  Godziny w niedzielę / święto:              +100% stawki

KROK 3 — KWOTA DO ZAPŁATY:
  Dopłata = liczba nadgodzin × stawka godzinowa × współczynnik (1,5 lub 2,0)

PRZEDAWNIENIE: 3 lata wstecz od daty wytoczenia powództwa (art. 291 KP)
UWAGA: Pracodawca może zastąpić dopłatę czasem wolnym (za zgodą pracownika).
```

---

## KALKULATOR EMERYTURY (uproszczony)

```
SYSTEM NOWY (urodzeni po 31.12.1948, składki po 01.01.1999):
  Emerytura = suma składek na koncie ZUS ÷ dalsze trwanie życia (miesiące, tabela GUS)
  Warunek: osiągnięcie wieku emerytalnego (60 lat kobiety / 65 lat mężczyźni)
  Brak wymogu stażu ubezpieczeniowego — ale składki muszą być na koncie

SYSTEM STARY (urodzeni przed 01.01.1949 lub uprawnienia mieszane):
  Wymagany staż: 20 lat kobiety / 25 lat mężczyźni (składkowe + nieskładkowe)
  Podstawa: 24% kwoty bazowej + 1,3% za każdy rok składkowy + 0,7% nieskładkowy

EMERYTURA POMOSTOWA:
  → praca w szczególnych warunkach lub o szczególnym charakterze
  → minimum 15 lat pracy szczególnej
  → Wykaz prac szczególnych: Ustawa o emeryturach pomostowych Dz.U. 2024 poz. 1696 t.j. ✅ VER: 2026-12-18
    (pierwotnie Dz.U. 2008 nr 237 poz. 1656; aktualny t.j. Dz.U. 2024 poz. 1696 — sprawdzone w ELI 2026-12-18)

UWAGA: Dokładne wyliczenie wymaga danych z konta ZUS (PUE ZUS: pue.zus.pl)
```
