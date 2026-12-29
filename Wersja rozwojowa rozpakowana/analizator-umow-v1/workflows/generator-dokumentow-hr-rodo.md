# WORKFLOW: Generator Dokumentów HR i RODO
## Analizator Umów v1 · workflows/generator-dokumentow-hr-rodo.md

**Wywołanie:** *„wygeneruj regulamin pracy/wynagradzania"*, *„napisz politykę
prywatności"*, *„przygotuj klauzulę informacyjną RODO"*.

Przed startem: `view references/generator/rdzen-generowania.md`. Essentialia
merytoryczne dla obu ścieżek **już istnieją** w `JUR:umowy-j21-rodo-archiwizacja-regulaminy`
— ten workflow dodaje wyłącznie warstwę procesową generowania (wywiad → szkielet
→ styl → bramka), której moduł J21 (zorientowany na analizę/audyt) nie zawierał.

---

## ŚCIEŻKA A — REGULAMIN PRACY / WYNAGRADZANIA / ZFŚS

`view JUR:umowy-j21-rodo-archiwizacja-regulaminy § J21.4` (regulamin
pracy/wynagradzania) lub `§ J21.5` (ZFŚS).

### KROK 1 — WYWIAD

- liczba zatrudnionych (progi obowiązku regulaminu pracy → `view JUR:umowy-generator-hr-rodo-podstawy` (sekcja „generator-dokumentow-hr-rodo.md — regulamin pracy i obowiązek informacyjny RODO”, Ścieżka A)),
- czy działa zakładowa organizacja związkowa (tryb uzgadniania treści → `view JUR:umowy-generator-hr-rodo-podstawy`, Ścieżka A),
- czy obowiązuje układ zbiorowy pracy pokrywający materię regulaminu (wtedy
  regulamin zbędny w tym zakresie),
- specyfika zakładu: systemy i rozkłady czasu pracy, praca młodocianych, BHP,
  odpowiedzialność porządkowa (art. 108 KP) — dobierz sekcje wg realiów, nie
  wklejaj wzorca uniwersalnego bez dopytania o czas pracy i wynagrodzenie.

### KROK 2 — SZKIELET (wg art. 104¹ KP, katalog otwarty)

→ `view JUR:umowy-generator-hr-rodo-podstawy` (sekcja „generator-dokumentow-hr-rodo.md — regulamin pracy i obowiązek informacyjny RODO”, Ścieżka A — szkielet wg art. 104¹ KP)

Zatrzymaj się po szkielecie (R6).

### KROK 3 — TREŚĆ, STYL, BRAMKA

Stosuj `style-format-generowania.md` — regulamin pracy trafia do pracowników
niebędących prawnikami, uruchom ocenę `mod-shared-legal-design.md`. Bramka
finalizacji jak w `generator-umowy.md` KROK 5, z dodatkowym punktem: „tryb
uzgodnienia z organizacją związkową — zastosowany prawidłowo (uzgodniono /
brak organizacji / brak uzgodnienia w terminie)?”.

## ŚCIEŻKA B — POLITYKA PRYWATNOŚCI / KLAUZULA INFORMACYJNA (art. 13/14 RODO)

`view JUR:umowy-j21-rodo-archiwizacja-regulaminy § J21.2`.

### KROK 1 — WYWIAD

- czy dane pozyskiwane bezpośrednio od osoby (art. 13 RODO) czy z innych źródeł
  (art. 14 RODO — inny termin przekazania informacji → `view JUR:umowy-generator-hr-rodo-podstawy`, Ścieżka B),
- tożsamość administratora + dane kontaktowe, czy powołano IOD,
- **każdy** cel przetwarzania z osobną podstawą prawną (art. 6 ust. 1 RODO) —
  zbierz to jako listę, nie jedno zdanie ogólne; jeśli podstawą jest prawnie
  uzasadniony interes (lit. f) — ustal, jaki konkretnie interes,
  bo musi być opisany, nie tylko przywołany,
- okres przechowywania danych per cel (nie jedna wspólna liczba dla wszystkich
  celów, chyba że faktycznie jest identyczny),
- odbiorcy danych (podmioty przetwarzające, organy, ewentualny transfer poza EOG
  i podstawa transferu),
- prawa osoby, której dane dotyczą (dostęp, sprostowanie, usunięcie, ograniczenie,
  przenoszenie, sprzeciw, skarga do PUODO) — kompletność, nie skrót,
- czy stosowany jest model warstwowy (krótka klauzula w formularzu + pełna
  polityka prywatności) — jeśli tak, wygeneruj **oba** dokumenty spójne ze sobą,
  nie tylko jeden.

### KROK 2 — SZKIELET (art. 13 ust. 1–2 RODO)

→ `view JUR:umowy-generator-hr-rodo-podstawy` (sekcja „generator-dokumentow-hr-rodo.md — regulamin pracy i obowiązek informacyjny RODO”, Ścieżka B — szkielet art. 13 ust. 1–2 RODO)

### KROK 3 — TREŚĆ, STYL, BRAMKA

Język **prosty i zrozumiały** — to wymóg ustawowy (art. 12 RODO), nie tylko
dobra praktyka; uruchom `mod-shared-legal-design.md` i traktuj wynik < 30/50
jako niespełnienie wymogu przejrzystości, nie tylko estetyczny mankament.
Sprawdź spójność z rejestrem czynności przetwarzania (RCP), jeśli klient go
posiada (`JUR:umowy-j21-rodo-archiwizacja-regulaminy § J21.3`) — cele i podstawy w
polityce muszą pokrywać się z RCP, rozbieżność = flaga do wyjaśnienia przed
finalizacją.

Bramka finalizacji jak w `generator-umowy.md` KROK 5, z dodatkowym punktem:
„każdy cel przetwarzania ma podstawę prawną i okres retencji — brak ⬛?”.

## ŚCIEŻKA C — POLITYKA AI (dokument wewnętrzny, art. 4/50 AI Act)

`view references/generator/doktryna-uzupelnienie.md § D.4` — essentialia pełne.
Nie mylić z `mod-shared-ai-act.md` (klauzule AI Act **w umowach** z dostawcą/
wdrażającym system AI) — Polityka AI jest dokumentem wewnętrznym pracodawcy.

### KROK 1 — WYWIAD

- jakie narzędzia AI są już używane w organizacji (w tym nieformalnie —
  „shadow AI") — zbierz realną listę, nie tylko oficjalnie zatwierdzone;
- czy firma jest dostawcą czy wyłącznie wdrażającym systemy AI (różny zakres
  obowiązków AI Act — zweryfikuj online przy konkretnej sprawie, R1);
- jakie kategorie danych są zakazane do wprowadzania do narzędzi AI (dane
  osobowe klientów, tajemnica przedsiębiorstwa, dane objęte NDA z klientami);
- czy Polityka AI ma być dokumentem odrębnym czy częścią regulaminu pracy
  (obie praktyki występują — ustal wprost z klientem, nie zakładaj);
- sektor działalności — sektory regulowane (finanse, ochrona zdrowia) mogą
  mieć dodatkowe wymogi poza AI Act — zasygnalizuj, nie pomijaj.

### KROK 2 — SZKIELET

```
1. Cel i zakres polityki (kogo obejmuje, jakie narzędzia)
2. Rejestr dozwolonych narzędzi AI
3. Zakazane kategorie danych wprowadzanych do narzędzi AI
4. Zasady weryfikacji wyników generowanych przez AI przed wykorzystaniem
5. Obowiązek oznaczania treści wygenerowanych/zmodyfikowanych przez AI
6. Plan podnoszenia kompetencji AI (AI literacy) — poziomy wg roli
7. Procedura zgłaszania incydentów/nieprawidłowości
8. Sankcje za naruszenie polityki
9. Przegląd i aktualizacja polityki (częstotliwość, wyzwalacze aktualizacji)
```

### KROK 3 — TREŚĆ, STYL, BRAMKA

`style-format-generowania.md` — dokument trafia do wszystkich pracowników,
uruchom ocenę czytelności. Bramka finalizacji jak wyżej, z dodatkowym
punktem: „polityka rozróżnia dostawcę i wdrażającego tam, gdzie to wpływa na
zakres obowiązków — potwierdzone?".

**Wszystkie ścieżki:** przed wydaniem WF-GATE z wierszy WF-3 i WF-6 (`view JUR:wymogi-formalne-dokumentow`): katalog
elementów, uzgodnienie lub konsultacja, termin wejścia w życie.

### Disclaimer (wszystkie ścieżki)

> *Dokument ma charakter roboczy i wymaga weryfikacji przez prawnika/IOD przed
> wdrożeniem, w szczególności co do zgodności z aktualnym stanem faktycznym
> przetwarzania danych / organizacji pracy u danego pracodawcy.*
