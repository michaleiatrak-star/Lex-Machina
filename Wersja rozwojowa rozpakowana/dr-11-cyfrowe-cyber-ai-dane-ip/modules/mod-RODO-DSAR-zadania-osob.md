# Moduł [BC] — DSAR / Żądania podmiotów danych (art. 12, 15–22 RODO)

**Akt:** UODO (ustawa o ochronie danych osobowych) — t.j. Dz.U. 2019 poz. 1781 (zm. po t.j.: 2026/252 od 2026-04-03 — art. 104; 2026/548 od 2026-07-23 — art. 34; 2026/1003 od 2026-10-28 — art. 59a (dodany)).
**Akt:** PrPras (Prawo prasowe) — t.j. Dz.U. 2018 poz. 1914.
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-11-14 (W-1: terminy, progi i kwoty porównane z t.j.).
**Stan prawny na dzień:** 2026-11-14 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Hasła spraw:** żądanie dostępu do danych, kopia danych osobowych, usunięcie danych osobowych, nie usuwa danych, prawo do bycia zapomnianym, sprostowanie danych osobowych, sprzeciw wobec przetwarzania, przenoszenie danych, ograniczenie przetwarzania, DSAR

> **Dodano:** 2026-07-05 (AUDYT-2026-07-05a) — wypełnienie luki operacyjnej RODO.
> **Wzorzec:** rodo-dsar-pl (bundle ochrona-danych, awesome-matematic-skills-pl).
> **Charakter:** moduł OPERACYJNY — obsługa żądania od wpływu do draftu odpowiedzi,
> z deterministycznym liczeniem terminu. Komplementarny do mod-RODO-szczegolowy
> (katalog praw) — tu: procedura i zegar, nie wykład prawa.

**Standard jakości:** stosuj `prawo-polskie-v2/krajowe/shared/MODULE-STANDARD-POLISH-LAW.md` oraz `prawo-polskie-v2/krajowe/shared/POLISH-LAW-COMPLETENESS-MATRIX.md`.
---
WSPÓLNE ZASADY DLA MODUŁU:
- przed cytowaniem przepisu zastosuj `prawo-polskie-v2/krajowe/shared/PRAWO-HARDGATE.md` (RODO → EUR-Lex/CELLAR: CELEX 32016R0679);
- terminy licz wg sekcji "ZEGAR" poniżej + metodologia `prawo-polskie-v2/krajowe/shared/TERM-CALC.md`;
- moduł składa DRAFT odpowiedzi i rejestr — decyzję o realizacji/odmowie, usunięcie/eksport
  danych i wysyłkę wykonuje administrator (akty nieodwracalne = zawsze człowiek).
---

**Zakres:** klasyfikacja żądania (art. 15–22), weryfikacja tożsamości (art. 12 ust. 6), termin miesięczny i przedłużenie (art. 12 ust. 3), bramki odmowy (art. 12 ust. 5, art. 17 ust. 3), draft odpowiedzi, rejestr żądań.

## ZASADY ABSOLUTNE

1. Żądanie podmiotu = ZEGAR + ocena prawna. Najpierw data wpływu i deadline, potem merytoryka.
2. Weryfikacja tożsamości (art. 12 ust. 6) tylko przy UZASADNIONYCH wątpliwościach — przepis nie mówi o zawieszeniu biegu terminu, więc licz miesiąc od otrzymania żądania i pytaj o tożsamość niezwłocznie; nie służy do obstrukcji. Nie dotyczy żądań z art. 22 (ust. 6 wymienia art. 15–21).
3. Co do zasady BEZPŁATNIE (art. 12 ust. 5); opłata/odmowa przy żądaniu ewidentnie bezzasadnym lub nadmiernym, a opłata także za kolejną kopię (art. 15 ust. 3) — ciężar dowodu po administratorze.
4. Każda odmowa: niezwłocznie, najpóźniej w miesiąc od otrzymania żądania; uzasadnienie prawne + pouczenie o skardze do UODO i drodze sądowej (art. 12 ust. 4).
5. Odpowiedź językiem prostym i przejrzystym (art. 12 ust. 1).

## ⏱️ ZEGAR — DETERMINISTYCZNE LICZENIE TERMINU (art. 12 ust. 3)

> Terminu miesięcznego NIE licz "w pamięci" — arytmetyka miesiąca ma pułapki.
> Reguła rozporządzenia (EWG, Euratom) nr 1182/71, art. 3 ust. 2 lit. c:
> termin w miesiącach kończy się w ostatnim miesiącu w dniu o TEJ SAMEJ liczbie
> co dzień startu; jeśli taki dzień nie istnieje — w OSTATNIM dniu tego miesiąca.

```
deadline_1m  = data_wpływu + 1 miesiąc  (wg reguły wyżej)
   wpływ 31.01 → deadline 28.02 (29.02 w roku przestępnym)
   wpływ 15.03 → deadline 15.04
deadline_3m  = data_wpływu + 3 miesiące (przedłużenie: +2 miesiące, art. 12 ust. 3)

⛔ WARUNEK PRZEDŁUŻENIA: tylko z uwagi na skomplikowany charakter żądania lub liczbę żądań;
   o przedłużeniu i jego PRZYCZYNACH poinformuj osobę
   W CIĄGU PIERWSZEGO miesiąca (przed deadline_1m). Po deadline_1m przedłużenie
   nie jest już dostępne.

Do odpowiedzi i rejestru wpisuj obie daty w ISO (YYYY-MM-DD).
Ostatni dzień wolny od pracy → weryfikuj wg prawo-polskie-v2/krajowe/shared/TERM-CALC.md (art. 3 ust. 4
rozp. 1182/71: upływ następnego dnia roboczego).
```

## KROK 1 — KLASYFIKACJA ŻĄDANIA

| Art. | Prawo | Klucz kontrolny |
|---|---|---|
| 15 | Dostęp + kopia | zakres informacji art. 15 ust. 1–2; pierwsza kopia bezpłatna, za kolejne rozsądna opłata (ust. 3); kopia nie może naruszać praw osób trzecich (ust. 4) |
| 16 | Sprostowanie | dane nieprawidłowe / niekompletne |
| 17 | Usunięcie ("bycie zapomnianym") | przesłanki ust. 1 vs WYJĄTKI ust. 3 (obowiązek prawny, zadanie publiczne, zdrowie publiczne, roszczenia, wolność wypowiedzi, archiwum/badania); odbiorców danych powiadom o usunięciu, sprostowaniu i ograniczeniu (art. 19) |
| 18 | Ograniczenie | "zamrożenie" zamiast usunięcia — sprawdź przesłanki ust. 1 lit. a–d |
| 20 | Przenoszenie | TYLKO dane dostarczone przez osobę, podstawa zgoda/umowa + przetwarzanie zautomatyzowane; nie przy zadaniu publicznym (ust. 3); format ustrukturyzowany, powszechny, maszynowy |
| 21 | Sprzeciw | wobec uzasadnionego interesu LUB zadania publicznego (art. 6 ust. 1 lit. e, f) → test ważnych prawnie uzasadnionych podstaw albo podstaw do roszczeń; wobec MARKETINGU → bezwzględny, bez testu |
| 22 | Decyzje zautomatyzowane | prawo, by nie podlegać takiej decyzji (ust. 1); wyjątki: umowa, przepis prawa, wyraźna zgoda (ust. 2) — przy umowie i zgodzie prawo do interwencji człowieka, wyrażenia stanowiska, zakwestionowania (ust. 3) |

Jedno pismo może zawierać KILKA żądań — klasyfikuj i terminuj każde osobno w rejestrze, odpowiadaj łącznie.

## KROK 2 — BRAMKI I PODSTAWY ODMOWY

```
□ art. 12 ust. 5 — ewidentnie bezzasadne / nadmierne (zwł. ustawiczny charakter)?
  → opłata rozsądna ALBO odmowa; udokumentuj ocenę (ciężar dowodu!)
□ wyjątki specyficzne dla prawa (zwł. art. 17 ust. 3, art. 20 ust. 4, art. 15 ust. 4)
□ ograniczenia krajowe (art. 23 RODO): UODO art. 2 (prasa, twórczość, wypowiedź akademicka;
  nie wyłącza art. 17 RODO — odmowa usunięcia tylko z art. 17 ust. 3 lit. a), art. 5
  (administrator z zadaniem publicznym), art. 5a (dane od podmiotu publicznego, który tego zażądał —
  odpowiedz tak, by nie ujawnić przetwarzania), art. 6 + przepisy sektorowe — weryfikuj ISAP/ELI
□ dane osób trzecich w kopii → pseudonimizacja / redakcja przed wydaniem
```

## KROK 3 — DRAFT ODPOWIEDZI + REJESTR ŻĄDAŃ

Draft: potwierdzenie wpływu, rozstrzygnięcie per żądanie, działania podjęte / przyczyny odmowy, pouczenia (art. 12 ust. 4). Rejestr (dowód rozliczalności, art. 5 ust. 2): data wpływu, kanał, typ żądania, tożsamość zweryfikowana (T/N), deadline_1m / deadline_3m, rozstrzygnięcie, data odpowiedzi.

## WALIDACJA

```text
□ data wpływu ustalona; deadline_1m (i ew. deadline_3m) policzone wg reguły 1182/71
□ tożsamość: zweryfikowana / niebudząca wątpliwości / żądanie uzupełnienia wysłane
□ każde żądanie z pisma sklasyfikowane (art. 15–22) osobno
□ bramki odmowy sprawdzone; odmowa → uzasadnienie + pouczenie art. 12 ust. 4
□ przedłużenie → informacja z przyczyną wysłana PRZED deadline_1m
□ dane osób trzecich w kopii zredagowane
□ wpis do rejestru żądań kompletny
□ usunięcie / eksport / wysyłka — pozostawione decyzji człowieka (nie wykonuj)
```

## POWIĄZANIA

| Zagadnienie | Moduł |
|---|---|
| Katalog praw i roszczenie art. 82 | `mod-RODO-szczegolowy.md` |
| Skarga osoby do UODO (druga strona lustra) | `mod-UODO-postepowanie-ochrona-danych.md` |
| Skąd wiadomo, gdzie są dane (RCP) | `mod-RODO-RCP-DPA-rejestr-powierzenie.md` |
| Anonimizacja kopii dokumentów | KROK 0A routera (anonimizer) |
