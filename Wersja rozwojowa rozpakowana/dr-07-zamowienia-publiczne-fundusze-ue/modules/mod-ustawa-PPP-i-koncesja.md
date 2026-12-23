# mod-ustawa-PPP-i-koncesja

**Akt:** PZP (Prawo zamówień publicznych) — t.j. Dz.U. 2026 poz. 793 (zm. po t.j.: 2026/1347 od 2026-12-01 — art. 214, 364; 2026/1542 [OD 2027-01-01: 2026/1542] — art. 11).
**Akt:** UKonc (ustawa o umowie koncesji na roboty budowlane lub usługi) — t.j. Dz.U. 2025 poz. 1688.
**Akt:** PPP (ustawa o partnerstwie publiczno-prywatnym) — t.j. Dz.U. 2023 poz. 1637 (zm. po t.j.: 2026/426 od 2026-04-14 — art. 7).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-16 (W-1: terminy, progi i kwoty porównane z t.j.).
**Stan prawny na dzień:** 2026-12-16 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Status:** moduł klasy kancelaryjnej — poziom DR-03
**Źródło weryfikacji:** PPP — t.j. Dz.U. 2023 poz. 1637 ze zm. | Koncesja — t.j. Dz.U. 2025 poz. 1688 (ELI 2026-12-03; „PPP 2023 poz. 1688” to ustawa o planowaniu przestrzennym, a koncesja 2023 poz. 140 to wygasły t.j. — poprawione, zgł. #168)
**Data weryfikacji online:** 2026-06-05
**Zasada:** Każde brzmienie przepisu przed powołaniem → isap.sejm.gov.pl

---

## 1. CORE

**PPP:** wspólna realizacja przedsięwzięcia przez podmiot publiczny i partnera prywatnego; finansowanie, budowa, eksploatacja przez partnera; czas trwania umowy odpowiadający zwrotowi nakładów (typowo 15–35 lat).

**Koncesja:** umowa między koncesjodawcą a koncesjonariuszem; wykonanie usług/robót w zamian za prawo do eksploatacji (ryzyko operacyjne po stronie prywatnej). Finansowanie poza bilansem podmiotu publicznego.

**Akty:** PPP — t.j. Dz.U. 2023 poz. 1637 | Koncesja — t.j. Dz.U. 2025 poz. 1688

---

## 2. INTAKE

```
□ PPP czy koncesja — na którym ryzyku opiera się model?
  → Podmiot publiczny ponosi ryzyko ekonomiczne → PPP
  → Koncesjonariusz ponosi ryzyko ekonomiczne → koncesja
□ Podmiot publiczny: JST / administracja rządowa / ZOZ / uczelnia?
□ Czy przeprowadzono analizę efektywności (Value for Money)?
□ Czy potrzebna opinia ministra ds. rozwoju regionalnego (art. 3b, fakultatywna) lub zgoda MF (finansowanie z budżetu państwa ponad 100 mln zł, art. 18)?
□ Jakie procedura wyboru partnera: tryb koncesyjny czy PZP?
```

---

## 3. PROCEDURA

### PPP — zasady absolutne

```
Podmiot publiczny (art. 2 pkt 1 uPPP): jednostka sektora finansów publicznych, podmiot prawa publicznego (lit. b), ich związki
Ocena efektywności: obowiązkowa przed wszczęciem (art. 3a ust. 1)
Ryzyko operacyjne: musi przejść na partnera (warunek PPP = wyłączenie z długu publicznego)
Czas trwania: odpowiadający zwrotowi nakładów partnera
Rejestr umów PPP: ustawa PPP nie przewiduje obowiązkowego wpisu w Ministerstwie Finansów

Procedura wyboru partnera:
  → zasada: Prawo zamówień publicznych (art. 4 ust. 1)
  → umowa spełniająca warunki koncesji (art. 3 ustawy o umowie koncesji): ustawa koncesyjna ALBO PZP (art. 4 ust. 2)
```

### Koncesja — różnica od PZP i PPP

```
KLUCZOWA RÓŻNICA:
  PZP:     Zamawiający płaci wykonawcy → brak ryzyka operacyjnego po stronie wyk.
  Koncesja: Koncesjonariusz otrzymuje prawo eksploatacji → ponosi ryzyko operacyjne
  PPP:      Podział ryzyk i obowiązków między strony; dłuższa umowa; złożona struktura

Zastosowanie: parkingi P&R, autostrady, stadiony, sieci wod-kan z opłatami,
              porty lotnicze, obiekty kulturalne z prawem poboru opłat
```

---

## 4. QUALITY GATE / STRATEGIA / OUTPUT

**Strategia:** Przed PPP/koncesją — analiza VfM i prawna struktury (czy ryzyko operacyjne faktycznie przechodzi). Przy umowie — klauzule o zmianie wynagrodzenia, siła wyższa, rozwiązanie.

**Quality gate:** Analiza VfM przeprowadzona? Podział zadań i ryzyk ustalony? Zgoda MF przy progu 100 mln zł?

**Output:** Kwalifikacja (PPP / koncesja / PZP) → procedura wyboru → umowa → ryzyko.

**Powiązania:** `mod-PZP-zamowienia-publiczne-KIO` | `analizator-umow-v1` | `dr-08` (JST jako strona PPP)

**Źródła:** https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20230001637 (PPP, t.j.) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250001688 (koncesja, t.j.) (KOREKTA 2026-12-16: było WDU20231688 — ustawa planistyczna — i WDU20230000140 — wygasły t.j.)
