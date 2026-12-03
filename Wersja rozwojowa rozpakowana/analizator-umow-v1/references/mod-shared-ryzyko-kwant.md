# MODUŁ SHARED-RYZYKO — KWANTYFIKACJA EKSPOZYCJI FINANSOWEJ
## Analizator Umów v1 · Moduł Współdzielony

> **Wczytaj gdy:** analiza klauzul zakończona (Moduł B/C), użytkownik pyta
> o ryzyko finansowe, potrzebny raport dla zarządu, decyzja o podpisaniu
> wymaga oceny wartości ryzyka. Stosuj zawsze przy umowach >100 000 PLN.

> ⛔ HARD GATE — kary umowne, stopy odsetek, limity z KC zawsze weryfikuj
> w ELI (RZĄD 1) przed podaniem kwot. Weryfikacja: ELI (RZĄD 1) → KC → art. 484
> (ISAP wyłącznie jako adres dla człowieka — kanon E-1…E-5, `JUR:hierarchia-zrodel`).

> **v1.18 — źródła metodologiczne (zastępuje wcześniejszą heurystykę
> „Likely × 2" bez podstawy):**
> - **Three-point estimating / PERT** (Program Evaluation and Review
>   Technique) — standard szacowania ryzyka w warunkach niepewności, gdy nie
>   dysponujesz jawnymi prawdopodobieństwami dla każdego scenariusza.
>   Formuła: `E = (O + 4M + P) / 6`, gdzie O = optimistic (najlepszy
>   przypadek), M = most likely, P = pessimistic (worst case). Waga 4 dla
>   „most likely" odzwierciedla rozkład beta, standardowy w estymacji
>   trzypunktowej projektowej i ryzyka.
> - **Litigation/Contract Risk Analysis (decision tree, probability-
>   weighted expected value)** — Marc B. Victor (twórca Litigation Risk
>   Analysis, lata 70.); Marjorie Corman Aaron, *Risk & Rigor: A Lawyer's
>   Guide to Decision Trees for Assessing Cases and Advising Clients* (ABA,
>   2019); Aaron, M.C. & Hoffer, D.P., „Using Decision Trees As Tools for
>   Settlement", *Alternatives to the High Cost of Litigation* 14. Metoda:
>   gdy DYSPONUJESZ jawnymi prawdopodobieństwami zdarzeń (np. szacowane %
>   prawdopodobieństwa naruszenia, wygranej w sporze) — licz wartość
>   oczekiwaną jako sumę (wynik × prawdopodobieństwo) dla każdej gałęzi
>   drzewa decyzyjnego, nie uproszczony PERT. PERT stosuj jako **fallback**,
>   gdy jawnych prawdopodobieństw nie da się sensownie oszacować.

---

## RK.1 METODOLOGIA KWANTYFIKACJI

```
DLA KAŻDEJ KLAUZULI RYZYKA — wybierz metodę wg dostępności danych:

ŚCIEŻKA A — ZNANE/SZACOWALNE PRAWDOPODOBIEŃSTWA (preferowana, decision tree):
  Gdy można sensownie oszacować % prawdopodobieństwa wystąpienia zdarzenia
  (np. z historii kontrahenta, branży, częstości sporów tego typu):

  Wartość oczekiwana = Σ (wynik_i × prawdopodobieństwo_i) dla wszystkich i

  Przykład:
    Zdarzenie: opóźnienie >30 dni. Szacowane prawdopodobieństwo: 20%.
    Konsekwencja: kara 0,5%/dzień × 60 dni = 30% wartości umowy.
    Wartość oczekiwana tej gałęzi = 30% × 20% = 6% wartości umowy.
  Zawsze pokaż założone prawdopodobieństwo jawnie — jeśli jest szacunkiem
  eksperckim (Twoim), oznacz to wprost („szacunek: 20%, do weryfikacji z
  klientem/historią kontrahenta"), nie podawaj jako pewnik.

ŚCIEŻKA B — BRAK DANYCH DO OSZACOWANIA PRAWDOPODOBIEŃSTWA (fallback, PERT):
  Trzy scenariusze, wagowana średnia wg formuły PERT:

  SCENARIUSZ O — OPTYMISTYCZNY (najlepszy możliwy):
    → Brak naruszenia lub naruszenie minimalne

  SCENARIUSZ M — MOST LIKELY (typowe opóźnienie/naruszenie w branży):
    → Realne opóźnienie: 30–60 dni (budownictwo), 7–14 dni (IT), 1–5 dni (dostawy)
    → Typowe naruszenie: jednorazowe, nieistotne

  SCENARIUSZ P — PESSIMISTIC / WORST CASE (najgorszy możliwy):
    → Maksymalna liczba dni/naruszeń × maksymalna stawka
    → Nieograniczona odpowiedzialność → szacuj jako X × wartość umowy

  WARTOŚĆ OCZEKIWANA (PERT): E = (O + 4×M + P) / 6

FORMAT OBLICZENIA:
  Wartość umowy: [kwota] PLN
  Kara: [stawka]% dziennie / jednorazowa
  [Ścieżka A] Zdarzenie: [opis] | P(zdarzenia): [X%] | Wynik: [kwota] PLN
              | Wartość oczekiwana: [kwota × %] = [kwota] PLN
  [Ścieżka B] O: [kwota] | M: [kwota] | P: [kwota]
              | E = (O + 4M + P)/6 = [kwota] PLN

Wybór ścieżki uzasadnij jednym zdaniem w raporcie — nie mieszaj obu metod
dla tej samej klauzuli w jednym raporcie (spójność metodologiczna).
```

---

## RK.2 TABELA EKSPOZYCJI FINANSOWEJ

Sporządź dla całej umowy:

```
┌─────────────────────────────────────────────────────────────────────────┐
│ TABELA EKSPOZYCJI FINANSOWEJ                                            │
│ Dokument: [nazwa] | Wartość umowy: [X] PLN                              │
├──────────────┬──────────┬──────────┬──────────┬──────────┬─────────────┤
│ Klauzula §   │ Ryzyko   │ Worst    │ Wartość  │ Metoda   │ Podstawa    │
│              │ (M/S/N)  │ Case PLN │ oczek.(E)│ (A/B)*   │ prawna      │
├──────────────┼──────────┼──────────┼──────────┼──────────┼─────────────┤
│ §X kara dz.  │ M        │ [kwota]  │ [kwota]  │ [A/B]    │ art. 484 KC │
│ §Y odp.nier. │ S        │ [kwota]  │ [kwota]  │ [A/B]    │ art. 471 KC │
│ §Z poufność  │ N        │ [kwota]  │ [kwota]  │ [A/B]    │ art. 483 KC │
├──────────────┼──────────┼──────────┼──────────┼──────────┼─────────────┤
│ SUMA ŁĄCZNA  │          │ [kwota]  │ [kwota]  │          │             │
│ % wartości   │          │ [X%]     │ [Y%]     │          │             │
└──────────────┴──────────┴──────────┴──────────┴──────────┴─────────────┘
* Metoda A = decision tree z jawnym prawdopodobieństwem; B = PERT (fallback) — patrz RK.1

WNIOSKI:
  → Łączna ekspozycja Worst Case: [kwota] PLN ([X%] wartości umowy)
  → Łączna wartość oczekiwana (E): [kwota] PLN ([Y%] wartości umowy)
  → Klauzula o najwyższym ryzyku: §[X] (łącznie do [kwota] PLN)
  → Rekomendacja priorytetowa: zmiana §[X] + §[Y] eliminuje [Z%] ryzyka
```

---

## RK.2a EFEKTYWNA EKSPOZYCJA — POLICZ, ZANIM OCENISZ (R-EKS, dodane 2026-09-26, F-202)

> ⛔ **Obowiązkowe** w triage (Krok 2a) i w pełnej analizie (sekcja 6 raportu), gdy
> umowa zawiera limit odpowiedzialności, karę umowną, odszkodowanie ryczałtowe,
> indemnifikację lub automatyczne przedłużenie — **niezależnie od wartości umowy**.
> Model językowy źle liczy „w głowie”, a etykieta klauzuli („cap 12 mies.”) nie jest
> ekspozycją. Werdykt i flagi kalibrujesz do **policzonych kwot**, nie do etykiet.

**Zasady rachunku**
0. ⛔ **Arytmetykę wykonuje narzędzie, nie model** (F-215, od 1.44): gdy host ma wykonanie
   kodu, zapisz liczby wyekstrahowane z umowy (każda z polem `zrodlo` = §/ust.) do JSON i uruchom
   `python analizator-umow-v1/scripts/kontrakt_rachunek.py ekspozycja --json dane.json` (schemat: docstring i
   `analizator-umow-v1/scripts/test_kontrakt_rachunek.py`, przypadek `TM04`). Linię `R-EKS:` bierzesz z pola
   `linia_R_EKS` wyniku. Pojedyncze działanie: `kontrakt_rachunek.py oblicz "190*2*160"`.
   Liczba bez źródła → narzędzie zwraca `BRAK_ZRODLA` (egzekwuje WD-2). Bez wykonania kodu —
   rachunek ręczny jak niżej, z adnotacją `[rachunek ręczny — niezweryfikowany narzędziem]`.
   Uzasadnienie pomiarowe: pilot benchmarku `commercial-legal-pl` — reguła „policz” nie naprawia
   arytmetyki mniejszych modeli (3 zmyślenia rachunkowe → FAIL). Kwalifikacja prawna nadal osobno (pkt 3).
1. **Liczby wyłącznie z tekstu umowy** (WD-2, `shared/MOD-WEJSCIE-DOKUMENTU.md`):
   każda liczba z lokalizacją (§/ust.). Brak liczby → `[BRAK DANYCH]`, nigdy szacunek
   podstawiony jako fakt. Kwota słownie ≠ cyfrą → oba zapisy i rozbieżność.
2. **Pokaż działanie**, nie tylko wynik — tak, żeby czytelnik przeliczył je sam.
3. **Kwalifikacja prawna jest osobnym krokiem.** Czy dane wyłączenie lub limit jest
   skuteczny, rozstrzyga `mod-shared-ius-cogens.md` (IC) po odczycie przepisu w ELI —
   rachunek liczy ekspozycję **według brzmienia umowy** i osobno oznacza pozycje,
   których skuteczność zależy od IC.

**Cztery rachunki**

```
E1 · EFEKTYWNA EKSPOZYCJA (nie nominalny limit)
     limit ogólny (cap)                                   = [kwota | BRAK DANYCH]  (§)
   + kary umowne WYŁĄCZONE z limitu lub poza nim          = [suma]                 (§)
   + indemnifikacje / odszkodowania bez limitu            = [NIEOGRANICZONE | kwota](§)
   + pozycje wyłączone z limitu (np. poufność, IP, dane)  = [lista + kwoty]        (§)
   ─────────────────────────────────────────────────────────────────────────────
   = EKSPOZYCJA EFEKTYWNA  [kwota | NIEOGRANICZONA]  →  × [n] wartości umowy

E2 · KUMULACJA KAR
     dla każdej kary: stawka × jednostka × maks. liczba jednostek (albo „bez sufitu”)
     czy kary się sumują (ta sama okoliczność / różne tytuły)?  TAK / NIE / BRAK POSTANOWIENIA
     czy jest sufit łączny?                                      [kwota | BRAK]
     scenariusz referencyjny: opóźnienie [d] dni → kara = [działanie] = [kwota]

E3 · ASYMETRIA LICZBOWO
     strona A: limit [x], kary [y]  |  strona B: limit [x'], kary [y']
     różnica: [x−x'] / krotność [x/x']      — nigdy samo słowo „asymetryczne”

E4 · DATY GRANICZNE
     okres wypowiedzenia / okno na wypowiedzenie przed przedłużeniem → [data]
     automatyczne przedłużenie + zmiana ceny → [data] i [nowa kwota]
     termin płatności → [dni]  |  kamienie milowe → [daty]
```

**Kalibracja flag (reguła, nie liczba z pamięci):** flagę przypisujesz do wyniku E1–E4.
Przykład wzorcowy: nominalny limit „12 miesięcy wynagrodzenia” przy karach poza limitem
przekraczających ten limit **nie jest** sygnałem 🟢 — ekspozycja efektywna jest wyższa od
nominalnej i to ona decyduje o kategorii. Progi procentowe z RK.3 są orientacyjne i nie
zastępują rachunku.

**Wyjście (do raportu i do notatki triage):**
```
R-EKS: E1 = [kwota|NIEOGR.] ([n]× wartości) · E2 = [kwota / bez sufitu] · E3 = [krotność]
       · E4 = [najbliższa data graniczna]   Pozycje zależne od IC: [§…]   Brak danych: [§…]
```

---

## RK.3 KALKULATOR TYPOWYCH KAR UMOWNYCH

```
KARY DZIENNE (weryfikuj zawsze w aktualnej umowie):
  Formuła: Wartość umowy × stawka% × liczba dni = ekspozycja

  BENCHMARKI RYNKOWE (dla orientacji — nie zastępują analizy konkretnej umowy):
  Opóźnienie dostawy B2B:           0,1–0,3% dziennie
  Opóźnienie w IT/software:         0,05–0,2% dziennie
  Opóźnienie budowlane:             0,05–0,1% dziennie (+ miarkowanie SN)
  Naruszenie poufności:             jednorazowe 10–50 000 PLN lub % przychodu
  Naruszenie zakazu konkurencji:    3–12 × miesięczne wynagrodzenie/fee

  LIMITY KARY UMOWNEJ (weryfikuj: ELI (RZĄD 1) → KC → art. 484):
  KC nie ustala maksimum → strony mogą ustalić dowolną stawkę
  MIARKOWANIE (art. 484 §2 KC): sąd może obniżyć gdy:
    (a) zobowiązanie wykonane w znacznej części LUB
    (b) kara rażąco wygórowana
  → Kara >30% wartości umowy → wysokie ryzyko miarkowania przez sąd
  → PRAKTYKA SN: kary dzienne kumulowane bez limitu → miarkowanie niemal pewne
```

---

## RK.4 NIEOGRANICZONA ODPOWIEDZIALNOŚĆ — SZACOWANIE

```
PROBLEM: Umowa nie zawiera limitu odpowiedzialności (cap liability).
→ Odpowiedzialność = rzeczywista szkoda + utracone korzyści (art. 361 §2 KC)
  Weryfikuj: ELI (RZĄD 1) → KC → art. 361

SZACOWANIE WORST CASE dla nieograniczonej odpowiedzialności:

METODOLOGIA:
  Krok 1: Jaka jest maksymalna szkoda jaką klient może wyrządzić?
    → Wartość projektu dla końcowego odbiorcy (jeśli wykonawca opóźni projekt)
    → Strata przychodów klienta za czas przestoju
    → Koszty zastępczego wykonawcy (marża rynkowa: 20–40% wyżej)
  
  Krok 2: Jaka jest maksymalna szkoda klienta z umowy?
    → Wartość umowy × (1 + marża zysku = oczekiwany zysk utracony)
  
  Proxy gdy brak danych (Ścieżka B / PERT — patrz RK.1):
    → O (optymistyczny): wartość umowy brutto
    → M (most likely): 2–3 × wartość umowy
    → P (pesymistyczny): 5–10 × wartość umowy (dla projektów krytycznych)
    → E = (O + 4M + P) / 6

REKOMENDACJA LIMITU (cap liability):
  Standard rynkowy B2B: cap = wartość umowy lub 12 × miesięczne wynagrodzenie
  Minimalny akceptowalny: cap = 150% wartości umowy
  
  BRZMIENIE:
  "§X. Łączna odpowiedzialność [Strony A] z tytułu niewykonania lub 
   nienależytego wykonania Umowy, niezależnie od podstawy prawnej,
   jest ograniczona do [kwoty/wartości umowy/12-krotności wynagrodzenia
   miesięcznego], z wyłączeniem szkód wyrządzonych umyślnie."
  
  Weryfikuj dopuszczalność ograniczenia: KC art. 473 §2 — wyłączenie
  odpowiedzialności za szkodę umyślną jest zawsze bezskuteczne.
```

---

## RK.5 ANALIZA KLAUZULI ODSETEK

```
ODSETKI USTAWOWE (weryfikuj ZAWSZE aktualne stawki w NBP/ISAP):
  Podstawa: KC art. 359 — weryfikuj: ELI (RZĄD 1)
  Stawka ustawowa = stopa referencyjna NBP + 3,5 pp
  Stawka ustawowa za opóźnienie = stopa referencyjna NBP + 5,5 pp
  Odsetki maksymalne — DWA odrębne limity (KC t.j. Dz.U. 2026 poz. 795, ELI 2026-12-03):
    • kapitałowe z czynności prawnej: 2 × odsetki ustawowe (art. 359 § 2^1)
    • za opóźnienie: 2 × odsetki ustawowe za opóźnienie (art. 481 § 2^1)
  (wcześniej jedna stawka „2× za opóźnienie” — zgł. #168)
  
  ⚠ STAWKA NBP ZMIENIA SIĘ — zawsze sprawdzaj aktualne dane:
  web_search "stopa referencyjna NBP [bieżący miesiąc rok]"
  
  Odsetki w transakcjach handlowych (B2B):
  Ustawa o przeciwdziałaniu nadmiernym opóźnieniom w transakcjach handlowych
  Weryfikuj: ELI (RZĄD 1) → t.j. Dz.U. 2023 poz. 1790

KALKULATOR ODSETEK:
  Kwota zaległa: [X] PLN
  Okres opóźnienia: [N] dni
  Stawka: [%] rocznie
  Odsetki = [X] × ([%]/365) × [N] = [kwota] PLN

FORMAT ALERTU:
  "Termin płatności: [X] dni. Przy opóźnieniu [30/60/90] dni od kwoty
   [X] PLN, przy aktualnej stawce ustawowej za opóźnienie [%] p.a.:
   Odsetki ≈ [kwota] PLN. Zalecamy zmianę na [Y] dni."
```

---

## RK.6 RAPORT RYZYKA FINANSOWEGO (EXECUTIVE SUMMARY)

Format dla zarządu lub klienta nierozumiejącego terminologii prawniczej:

```
PODSUMOWANIE RYZYKA FINANSOWEGO
Umowa: [typ i strony]
Wartość umowy: [X] PLN

📊 EKSPOZYCJA ŁĄCZNA:
  Scenariusz typowy: [kwota] PLN ([Y%] wartości umowy)
  Scenariusz najgorszy: [kwota] PLN ([Z%] wartości umowy)

🔴 NAJPOWAŻNIEJSZE RYZYKA:
  1. §[X] — [opis] → potencjalna strata do [kwota] PLN
     Co zmienić: [jedna zdanie]
  2. §[Y] — [opis] → potencjalna strata do [kwota] PLN
     Co zmienić: [jedna zdanie]

🟡 RYZYKA ŚREDNIE:
  [lista z kwotami]

✅ CO DZIAŁA NA NASZĄ KORZYŚĆ:
  [lista korzystnych klauzul z szacunkiem wartości ochrony]

💡 REKOMENDACJA:
  [Podpisać / Podpisać z zastrzeżeniami / Nie podpisywać]
  Priorytet zmian: zmiana §[X] eliminuje [W%] całkowitego ryzyka finansowego.
```

---

*← Powrót do routingu: `view JUR:umowy-j0-routing`*
*Powiązane: Moduł D.2 (scoring balansu), Moduł F (raport końcowy)*
*Weryfikacja przepisów: ELI (RZĄD 1) → KC art. 361, 471, 484*
*Stawki NBP: web_search "stopa referencyjna NBP [rok]"*
