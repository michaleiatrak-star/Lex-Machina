# Moduł [BB] — DPIA / Ocena skutków dla ochrony danych (art. 35–36 RODO)

**Akt:** UODO (ustawa o ochronie danych osobowych) — t.j. Dz.U. 2019 poz. 1781 (zm. po t.j.: 2026/252 od 2026-04-03 — art. 104; 2026/548 od 2026-07-23 — art. 34; 2026/1003 od 2026-10-28 — art. 59a (dodany)).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-11-14 (W-1: terminy, progi i kwoty porównane z t.j.).
**Stan prawny na dzień:** 2026-11-14 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Hasła spraw:** ocena skutków dla ochrony danych, DPIA, monitoring wizyjny, wysokie ryzyko przetwarzania, profilowanie, nowa technologia

> **Dodano:** 2026-07-05 (AUDYT-2026-07-05a) — wypełnienie luki operacyjnej RODO.
> **Wzorzec:** rodo-dpia-pl (bundle ochrona-danych, awesome-matematic-skills-pl).
> **Charakter:** moduł OPERACYJNY (proces + draft), komplementarny do merytorycznych
> mod-RODO-GDPR-2016-679 i mod-RODO-szczegolowy — nie duplikuje ich treści.

**Standard jakości:** stosuj `prawo-polskie-v2/krajowe/shared/MODULE-STANDARD-POLISH-LAW.md` oraz `prawo-polskie-v2/krajowe/shared/POLISH-LAW-COMPLETENESS-MATRIX.md`.
---
WSPÓLNE ZASADY DLA MODUŁU:
- przed cytowaniem przepisu zastosuj `prawo-polskie-v2/krajowe/shared/PRAWO-HARDGATE.md` (RODO → EUR-Lex/CELLAR:
  CELEX 32016R0679; wykaz operacji UODO → uodo.gov.pl; ustawa o ochronie danych → ISAP/ELI);
- ślad weryfikacji wg `shared/WERYFIKACJA-SLAD.md` (gradient: parafraza wytycznych EROD = poziom TREŚĆ);
- moduł składa DRAFT — decyzja administratora i wniosek do UODO należą do człowieka.
---

**Zakres:** czy DPIA (OSOD) jest wymagana, struktura oceny wg art. 35 ust. 7, uprzednie konsultacje z Prezesem UODO (art. 36), rejestr decyzji DPIA. Relacja do FRIA z AI Act → `mod-AI-Act-framework.md`.

## ZASADY ABSOLUTNE

1. DPIA to proces zarządzania ryzykiem dla praw i wolności OSÓB, nie formularz do odhaczenia i nie ocena ryzyka biznesowego administratora.
2. Wynik przesiewu progu podawaj deterministycznie: `WYMAGANA / ZALECANA / NIEWYMAGANA` + uzasadnienie per kryterium. Zakaz "raczej tak".
3. Ryzyko szczątkowe WYSOKIE mimo środków = OBOWIĄZEK uprzednich konsultacji z UODO PRZED rozpoczęciem przetwarzania (art. 36 ust. 1).
4. System AI wysokiego ryzyka: DPIA (RODO) i FRIA (art. 27 AI Act) NIE zastępują się wzajemnie (w FRIA można odesłać do DPIA — art. 27 ust. 4). FRIA dotyczy tylko podmiotów publicznych, prywatnych świadczących usługi publiczne oraz systemów z zał. III pkt 5 lit. b i c; stosowana od 2.12.2027 (art. 113 lit. c).

## KROK 1 — PRÓG: CZY DPIA JEST WYMAGANA (art. 35 ust. 1, 3, 4)

Trzy ścieżki — wystarczy jedna pozytywna. Wyjątek: przetwarzanie na podstawie przepisu prawa (art. 6 ust. 1 lit. c lub e), gdy DPIA wykonano już w ocenie skutków regulacji (art. 35 ust. 10); sprawdź też wykaz operacji zwolnionych, jeśli organ go wydał (ust. 5):

```
Ś-1 WYKAZ UODO (art. 35 ust. 4): sprawdź AKTUALNY komunikat Prezesa UODO
    z wykazem operacji zawsze wymagających DPIA (web_fetch: uodo.gov.pl —
    wykaz był zmieniany; nie cytuj pozycji wykazu z pamięci).
    Operacja na wykazie → WYMAGANA.

Ś-2 KRYTERIA EROD (WP248 rev.01) — reguła: ≥2 kryteria → WYMAGANA, 1 → ZALECANA:
    □ 1. ocena / scoring (w tym profilowanie)
    □ 2. automatyczne decyzje z istotnym skutkiem (art. 22)
    □ 3. systematyczny monitoring
    □ 4. dane szczególne (art. 9) / wysoce osobiste / karne (art. 10)
    □ 5. duża skala
    □ 6. łączenie / zestawianie zbiorów
    □ 7. osoby wymagające szczególnej opieki (dzieci, pracownicy, pacjenci)
    □ 8. nowe technologie (AI, IoT, biometria)
    □ 9. przetwarzanie uniemożliwia realizację prawa / usługi / umowy

Ś-3 PRZYPADKI OBLIGATORYJNE (art. 35 ust. 3):
    a) systematyczna, kompleksowa ocena czynników osobowych (profilowanie)
       jako podstawa decyzji o istotnym skutku,
    b) dane szczególne / karne na dużą skalę,
    c) systematyczny monitoring miejsc publicznych na dużą skalę.
```

## KROK 2 — STRUKTURA OSOD (minimum z art. 35 ust. 7)

Draft musi zawierać CZTERY filary — brak filaru = draft niekompletny (oznacz lukę, nie zgaduj):

| Filar | Treść |
|---|---|
| a) Opis | systematyczny opis operacji i celów (+ prawnie uzasadniony interes, jeśli podstawą art. 6 ust. 1 lit. f) |
| b) Niezbędność i proporcjonalność | minimalizacja, podstawa prawna, ograniczenie celu, retencja, prawa osób, transfery |
| c) Ocena ryzyka | dla praw i wolności osób: scenariusze poufność / integralność / dostępność; prawdopodobieństwo × waga |
| d) Środki | techniczne i organizacyjne + RYZYKO SZCZĄTKOWE po ich zastosowaniu |

Dodatkowo udokumentuj: opinię IOD (art. 35 ust. 2), konsultację z osobami, których dane dotyczą — gdy stosowne (art. 35 ust. 9), oraz przegląd okresowy (art. 35 ust. 11 — DPIA to dokument żywy).

## KROK 3 — UPRZEDNIE KONSULTACJE (art. 36)

```
Ryzyko szczątkowe (filar d) = WYSOKIE?
  TAK → ⛔ NIE ROZPOCZYNAJ przetwarzania. Przygotuj draft wystąpienia do
        Prezesa UODO (zakres informacji: art. 36 ust. 3 lit. a–f).
        Wniosek SKŁADA administrator — nie moduł. Organ: do 8 tygodni od wpływu wniosku,
        przedłużenie o 6 tygodni; bieg można zawiesić (art. 36 ust. 2).
  NIE → udokumentuj decyzję administratora o akceptacji ryzyka + datę przeglądu.
```

## WALIDACJA

```text
□ przesiew progu wykonany (Ś-1 wykaz UODO zweryfikowany online, Ś-2 policzone kryteria, Ś-3)
□ wynik deterministyczny: WYMAGANA / ZALECANA / NIEWYMAGANA + uzasadnienie
□ 4 filary art. 35 ust. 7 obecne albo luki jawnie oznaczone
□ opinia IOD odnotowana (lub odnotowany brak IOD)
□ ryzyko szczątkowe ocenione; WYSOKIE → ścieżka art. 36 uruchomiona
□ kumulacja z FRIA (AI Act) sprawdzona dla systemów AI
□ decyzja i data przeglądu wpisane do rejestru decyzji DPIA
```

## POWIĄZANIA

| Zagadnienie | Moduł |
|---|---|
| Materialne RODO, kary, odszkodowanie art. 82 | `mod-RODO-szczegolowy.md` |
| Postępowanie przed UODO | `mod-UODO-postepowanie-ochrona-danych.md` |
| Rejestr czynności (skąd lista operacji do przesiewu) | `mod-RODO-RCP-DPA-rejestr-powierzenie.md` |
| FRIA / AI wysokiego ryzyka | `mod-AI-Act-framework.md` |
