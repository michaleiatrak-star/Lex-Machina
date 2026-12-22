# MOD-STEP-TRACKER — Śledzenie Kroków i Raportowanie Pominięć

> **Plik:** `shared/MOD-STEP-TRACKER.md`
> **Wersja:** 1.2.0 (2026-07-11)
> **Status:** PRODUKCJA — plik kanoniczny shared
> **Pozycja w pipeline:**
>   - prawny-router-v3: inicjowany w KROK 0 zaraz po HARD GATE
>   - pisma-procesowe-v3: integruje się z automat stanów
>   - przesluchanie-swiadkow-v2-min90: inicjowany w PRE-W1a-SD-VER (audyt 3.13)
>   - analizator-dowodow-v3: inicjowany w KROK 0c, zaraz po SD-VER z KROK 0b (audyt 5.13.0)
>   - Każdy skill dziedzinowy: raportuje wykonanie/pominięcie swoich kroków

---

## DLACZEGO TEN MODUŁ ISTNIEJE

**Problem (sprawa [SYGN-SPRAWY], 2026-06-24):**
Model wygenerował pismo procesowe bez wykonania obowiązkowych kroków:
- Pominięto KROK 1 (detekcja trybu PRAWNIK/LAIK)
- Pominięto W1 CLAIM-VALIDATION [CP-1-claim]
- Pominięto MOD-STRATEGIA-WYBOR [CP-1b-strategia]
- Pominięto MOD-MACIERZ-DOWOD-TEZA [CP-1c-macierz]
- Pominięto wszystkie CP (checkpointy) między etapami
- Pominięto PRE-W2-VERIFICATION-GATE
- Pominięto PODMIOT-GATE (W3.0)
- Pominięto LEGAL-QUALITY-GATE
- Pominięto AUDYT-KOŃCOWY
- Pominięto PEER-REVIEW + POST-VALIDATION (W3.7)

**Skutek:** Pismo DRAFT dostarczone użytkownikowi bez żadnej informacji
o brakujących krokach kontroli jakości. Użytkownik nie wiedział, że pismo
nie przeszło wymaganych bramek jakości.

**Zasada nadrzędna tego modułu:**
> ⛔ KAŻDE POMINIĘCIE KROKU MUSI BYĆ ODNOTOWANE I ZAKOMUNIKOWANE.
> ⛔ ANALIZA NIEPEŁNA = OBOWIĄZEK POINFORMOWANIA + KONTYNUACJA.
> Generowanie pisma bez zakończenia wymaganych kroków = ZAKAZ BEZWZGLĘDNY
> CHYBA ŻE użytkownik świadomie rezygnuje (wymaga explicite potwierdzenia).

---

<!-- lex:wykonuje-aplikacja: REJESTR-KROKOW -->
## FAZA 0 — INICJALIZACJA REJESTRU KROKÓW

```
⛔ ST-INIT: uruchom po HARD GATE ZERO, przed jakimkolwiek krokiem:

REJESTR = {
  // ROUTER (prawny-router-v3)
  "R0A": { name: "Anonimizer",           status: "○ OCZEKUJE" },
  "R0C": { name: "Skan dowodów SD-VER",  status: "○ OCZEKUJE" },
  "R0D": { name: "Oznaczenie podmiotów ⬛ [DO WERYFIKACJI]", status: "○ OCZEKUJE" },
  "R1":  { name: "Detekcja trybu",       status: "○ OCZEKUJE" },
  "R2":  { name: "Routing [1]-[10]",     status: "○ OCZEKUJE" },

  // PISMO PROCESOWE (pisma-procesowe-v3)
  "W1-CLAIM":    { name: "CLAIM-VALIDATION [CP-1-claim]",        status: "○ OCZEKUJE" },
  "W1-STRAT":    { name: "MOD-STRATEGIA-WYBOR [CP-1b-strategia]", status: "○ OCZEKUJE" },
  "W1-FSL-D":    { name: "FSL-D PER-TEZA weryfikacja dowodów [CP-FSL-D]", status: "○ OCZEKUJE" },
  "W1-MACIERZ":  { name: "MOD-MACIERZ-DOWOD-TEZA [CP-1c-macierz]", status: "○ OCZEKUJE" },
  "W1-LANCUCH":  { name: "MOD-LANCUCH-DOWODOWY [CP-1c-lancuch]", status: "○ OCZEKUJE" },
  "W1-ANOMALIE": { name: "MOD-DOKUMENT-ANOMALIE [CP-1d-anomalie]", status: "○ OCZEKUJE" },
  "W1-SW-INW":   { name: "MOD-ATAK-NA-SWIADKA SW-P2/SW-P6 + SW-INW (F-240; gdy SW-DETECT-HARD)", status: "○ OCZEKUJE" },
  "W1-RT":       { name: "MOD-REJESTR-TWIERDZEN RT-0 rejestr.json (F-243)", status: "○ OCZEKUJE" },
  "W1-AA":       { name: "MOD-AUDYT-AKT E1-E3: walidator_odczytu KOMPLETNY + blok AUDYT-AKT (F-249)", status: "○ OCZEKUJE" },
  "W1-RED-TEAM": { name: "MOD-RED-TEAM-WLASNY [CP-W1]",         status: "○ OCZEKUJE" },
  "PRE-W2-POV":  { name: "MOD-PODMIOT-ONLINE-VERIFY AUTODIAGNOZA [CP-PRE-W2-POV]", status: "○ OCZEKUJE" },
  "PRE-W2":      { name: "PRE-W2-VERIFICATION-GATE [CP-PRE-W2]", status: "○ OCZEKUJE" },
  "W2-DRAFT":    { name: "Projekt pisma W2 [CP-W2]",             status: "○ OCZEKUJE" },
  "W2-ATAK":     { name: "MOD-ATAK-NA-DRAFT [CP-W2-atak]",       status: "○ OCZEKUJE" },
  "W2-KM":       { name: "MOD-KONTROLA-MERYTORYCZNA KM-1…KM-9, lint PASS (F-250)", status: "○ OCZEKUJE" },
  "W3-PODMIOT":  { name: "PODMIOT-GATE W3.0 [CP-W3-podmiot]",    status: "○ OCZEKUJE" },
  "W3-ISAP":     { name: "Weryfikacja w ELI (RZĄD 1) W3.1-3.3",            status: "○ OCZEKUJE" },
  "W3-BLOKJ":    { name: "Blok J MOD-WALIDACJA [CP-W3-blokj]",   status: "○ OCZEKUJE" },
  "W3-LQG":      { name: "LEGAL-QUALITY-GATE [CP-W3-lqg]",       status: "○ OCZEKUJE" },
  "W3-AUDYT":    { name: "AUDYT-KOŃCOWY + COURT-SIMULATION",      status: "○ OCZEKUJE" },
  "W3-PEER":     { name: "PEER-REVIEW + POST-VALIDATION [CP-PEER]", status: "○ OCZEKUJE" },
  "W3-PEER-APPLY": { name: "PEER-APPLY PA-1..PA-5 + SW-INW --pismo (F-240)", status: "○ OCZEKUJE" },
  "W3-RT":       { name: "RT-1..RT-9: rejestr_twierdzen.py cytaty/rejestr/regresja + lista/werdykty weryfikatora + recenzja tej wersji (F-243, F-244)", status: "○ OCZEKUJE" },
  "HYBRID":      { name: "HYBRID-VALIDATION",                     status: "○ OCZEKUJE" },
  "DOCX":        { name: "Generowanie .docx",                     status: "○ OCZEKUJE" },

  // PRZESŁUCHANIE ŚWIADKÓW (przesluchanie-swiadkow-v2-min90) — dodane w audycie 3.13
  "SW-PRE-W1a": { name: "PRE-W1a SD-VER (skan i weryfikacja dowodów świadka)", status: "○ OCZEKUJE" },
  "SW-PRE-W1":  { name: "KROK PRE-W1 WITNESS-INTELLIGENCE",        status: "○ OCZEKUJE" },
  "SW-KROK0":   { name: "KROK 0 — kontekst sprawy",                status: "○ OCZEKUJE" },
  "SW-W1":      { name: "W1 — INTAKE",                             status: "○ OCZEKUJE" },
  "SW-W1-SUPP": { name: "W1 — SUPPLEMENT (warstwa B wg typu świadka)", status: "○ OCZEKUJE" },
  "SW-W2":      { name: "W2 — TEZY I MODEL PRZESŁUCHANIA",         status: "○ OCZEKUJE" },
  "SW-CP-W2":   { name: "CHECKPOINT-W2 (obowiązkowa pauza)",        status: "○ OCZEKUJE" },
  "SW-W3":      { name: "W3 — PYTANIA (FPW + QUESTION-ADMISSIBILITY-GATE)", status: "○ OCZEKUJE" },
  "SW-W4":      { name: "W4 — PRÓBA GENERALNA",                    status: "○ OCZEKUJE" },
  "SW-W5":      { name: "W5 — BINDER SĄDOWY",                      status: "○ OCZEKUJE" },
  "SW-W6":      { name: "W6 — SŁUCHANIE DIRECT I ADAPTACJA",       status: "○ OCZEKUJE" },

  // ANALIZATOR DOWODÓW (analizator-dowodow-v3) — dodane w audycie 5.13.0
  "AD-KROK0":  { name: "KROK 0 — blokada wstępna (przekierowanie do analizator-umow?)", status: "○ OCZEKUJE" },
  "AD-KROK0a": { name: "KROK 0a — wykrycie trybu MODE (A/B/C)",     status: "○ OCZEKUJE" },
  "AD-KROK0b": { name: "KROK 0b — SD-VER skan kompletności plików", status: "○ OCZEKUJE" },
  "AD-KROK1":  { name: "KROK 1 — intake i widget-kreator",          status: "○ OCZEKUJE" },
  "AD-KROK2":  { name: "KROK 2 — centralny router (BLOK A-F)",      status: "○ OCZEKUJE" },
  "AD-BLOKG":  { name: "BLOK G — rejestr stron/świadków (obowiązkowy gdy A2=TAK)", status: "○ OCZEKUJE" },
  "AD-BLOKJ":  { name: "BLOK J — lapsusy autorskie [LAPSUS] (obowiązkowy gdy A2=TAK)", status: "○ OCZEKUJE" },
  "AD-BLOKH":  { name: "BLOK H — kwestie sporne DIS (gdy D3/D4=TAK)", status: "○ OCZEKUJE" },
  "AD-KROK3":  { name: "KROK 3 — wykonanie modułów MD/MP",          status: "○ OCZEKUJE" },
  "AD-KROK4":  { name: "KROK 4 — dashboard (gdy B1=TAK)",           status: "○ OCZEKUJE" }
}

Pomiń kroki nieistotne dla typu zadania (np. W1-MACIERZ gdy brak dowodów).
Oznacz jako "— N/A" z uzasadnieniem. N/A musi być uzasadnione.
```

---

<!-- lex:wykonuje-aplikacja: REJESTR-KROKOW -->
## FAZA 1 — ŚLEDZENIE W TRAKCIE WYKONANIA

```
⛔ ST-TRACK: po każdym wykonanym kroku zaktualizuj REJESTR:

Gdy krok WYKONANY:
  REJESTR[id].status = "✅ WYKONANY"

Gdy krok POMINIĘTY (z powodu ograniczeń kontekstu, złożoności, czasu):
  REJESTR[id].status = "⚠️ POMINIĘTY"
  REJESTR[id].powod = "[krótki powód]"
  ⛔ OBOWIĄZEK POINFORMOWANIA — patrz FAZA 2

Gdy krok N/A (niezastosowalny):
  REJESTR[id].status = "— N/A"
  REJESTR[id].powod = "[uzasadnienie]"
```

---

## FAZA 2 — RAPORTOWANIE POMINIĘĆ

```
⛔ ST-REPORT: OBOWIĄZEK AKTYWNY gdy REJESTR zawiera ≥1 wpis "⚠️ POMINIĘTY":

MOMENT RAPORTOWANIA:
  - Natychmiast po wykryciu pominięcia (nie czekaj do końca)
  - Obowiązkowo w każdym CP (checkpoint)
  - Obowiązkowo przed dostarczeniem pisma / pliku wynikowego

FORMAT RAPORTU POMINIĘĆ (włącz do każdego raportu CP gdy pominięcia istnieją):

  ┌─────────────────────────────────────────────────────────────┐
  │ ⚠️ UWAGA — ANALIZA NIEPEŁNA                                  │
  │                                                             │
  │ Pominięte kroki (nie wykonano):                             │
  │  ⚠️ [ID] [nazwa kroku] — Powód: [krótki opis]              │
  │  ⚠️ [ID] [nazwa kroku] — Powód: [krótki opis]              │
  │                                                             │
  │ Skutek pominięcia:                                          │
  │  → [co nie zostało zweryfikowane / jakie ryzyko dla pisma]  │
  │                                                             │
  │ Czy kontynuować bez tych kroków?                            │
  │  a) Tak — akceptuję pismo bez pełnej weryfikacji            │
  │  b) Nie — wykonaj brakujące kroki przed dostarczeniem       │
  └─────────────────────────────────────────────────────────────┘

  ⛔ Po wyświetleniu raportu pominięć — ZAKOŃCZ ODPOWIEDŹ.
  Zakres STOP: wyłącznie realne pominięcie kroku wymaganego (CP-GATE §3C). Zwykły raport
  wykonanego CP INFORMACYJNEGO nie zatrzymuje pracy.
  Czekaj na decyzję użytkownika (a/b).
  Wyjątek BRAK-DOK (shared/CP-GATE.md §3B): krok zamknięty z brakami z powodu
  braku dokumentu NIE jest „POMINIĘTY” — wpisz go do REJESTRU BRAK-DOK
  w raporcie CP i pracuj dalej, bez pytania a/b.

  Użytkownik odpowiada "a"/tak → kontynuuj, oznacz pismo jako
    ⚠️ DRAFT — NIEZWERYFIKOWANY (wzmocniony watermark w .docx)
  Użytkownik odpowiada "b"/nie → wróć i wykonaj brakujące kroki.
```

---

## FAZA 3 — RAPORT KOŃCOWY PRZED .DOCX

```
⛔ ST-FINAL: OBOWIĄZKOWY przed każdym present_files pisma procesowego:

Wyświetl PEŁNY REJESTR KROKÓW w formacie:

  ┌─────────────────────────────────────────────────────────────┐
  │ 📋 REJESTR KROKÓW — [sygnatura / data]                       │
  │                                                             │
  │ Kroki wykonane:                                             │
  │  ✅ R0A   Anonimizer                                        │
  │  ✅ R0C   Skan dowodów SD-VER (35 plików / 7 stron)        │
  │  ✅ R0D   Oznaczenie podmiotów ⬛ → ✅ (3 podmioty zweryfikowane) │
  │  ✅ R1    Detekcja trybu → PRAWNIK                          │
  │  ✅ W1-FSL-D  FSL-D per-teza (T1×11 D[id] / T2×5 / T3×8)  │
  │  ... (wszystkie ✅)                                          │
  │                                                             │
  │ Kroki pominięte:                                            │
  │  ⚠️ W1-CLAIM  CLAIM-VALIDATION — Powód: [opis]             │
  │  ⚠️ W3-PEER   PEER-REVIEW — Powód: [opis]                  │
  │  (lub: BRAK — wszystkie wymagane kroki wykonane)            │
  │                                                             │
  │ Kroki N/A:                                                  │
  │  — W1-LANCUCH  N/A — brak dowodów pośrednich               │
  │                                                             │
  │ STATUS PISMA:                                               │
  │  ✅ FINAL — GOTOWE DO ZŁOŻENIA                              │
  │  lub ⚠️ DRAFT — NIEZWERYFIKOWANY (pominięto X kroków)       │
  └─────────────────────────────────────────────────────────────┘

⛔ Wiersz RT (F-243, shared/MOD-REJESTR-TWIERDZEN.md RT-7) — obowiązkowy w każdym ST-FINAL pisma:
  RT  wersja vN | cytaty (BRAK/ZBLIZONY) | rejestr (trafienia) | regresja vs ostatnia oddana |
      RT-9 werdykty (twierdzeń, poparcie, blokad) | recenzja vN
  Wyniki z narzędzia tools/rejestr_twierdzen.py i recenzja dotyczą TEJ wersji pliku.
  Brak wiersza, BRAK > 0, trafienie rejestru, niezaakceptowana kotwica albo recenzja innej wersji
  → krok W3-RT = ⚠️ POMINIĘTY → STATUS ⚠️ DRAFT, nazwa pliku z sufiksem _DRAFT.

⛔ Jeśli STATUS = ⚠️ DRAFT — NIEZWERYFIKOWANY:
  → Wyświetl raport pominięć z FAZY 2
  → Czekaj na decyzję a/b
  → NIE wywołuj present_files bez potwierdzenia użytkownika
```

---

## REGUŁA KONTYNUACJI PO POMINIĘCIU

```
REGUŁA-KONTYNUACJA-ST:
  Gdy użytkownik prosi o wykonanie kolejnego kroku, a poprzednie
  kroki zostały pominięte:

  1. Poinformuj o pominięciach (skrócony raport)
  2. Zaproponuj: wykonać brakujące kroki (rekomendowane)
     lub kontynuować bez nich (ryzyko jawne)
  3. Czekaj na decyzję
  4. NIE kontynuuj cicho — każde pominięcie musi być świadome

  ⛔ ZAKAZ "cichego" pominięcia — model NIGDY nie może pominąć
  kroku bez poinformowania użytkownika i uzyskania potwierdzenia.
```

---

## INTEGRACJA Z CP (CHECKPOINTS)

```
ST-CP-INTEGRACJA:
  Każdy raport CP (format z pisma-procesowe-v3) MUSI zawierać
  sekcję REJESTR CP z aktualnym stanem STEP-TRACKER:

  Standardowa sekcja CP (fragment):
    │ REJESTR CP (stan po tym checkpoint):              │
    │   ✅ zamknięte: R0A, R0C, R1, R2, W1-CLAIM       │
    │   ⚠️ pominięte: W1-STRAT (powód: [opis])          │
    │   ○  otwarte:  W1-MACIERZ, W1-LANCUCH, PRE-W2... │

  ⛔ CP bez sekcji REJESTR = CP niezamknięty.
```
