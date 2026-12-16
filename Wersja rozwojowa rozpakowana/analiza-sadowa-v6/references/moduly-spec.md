# MODUŁY SPECJALISTYCZNE — AGREGAT (fallback awaryjny)

> **Używaj WYŁĄCZNIE gdy brak dostępu do osobnych plików MOD-A.md … MOD-F.md.**
> W normalnym trybie ładuj WYŁĄCZNIE plik pasującego modułu.
> **v6:** Moduły A–F są zintegrowane z modelem czteroprzebiegowym:
> A i D → Przejście III; B → Przejście II; C → Przejście III + Weryfikacja Pierwsza;
> E → Przejście II; F → Przejście IV + Weryfikacja Ostateczna.

---

## MODUŁ A — Błędy pełnomocnika strony przeciwnej
**Uruchom:** ≥2 pisma procesowe jednej strony | Etap: Przejście III V10-2
**v6:** Przed klasyfikacją każdej szkody: weryfikacja W3 z WERYFIKACJA-DOWODOW.md

### 4 kategorie szkód

**KATEGORIA I — Przyznania niekorzystne**
Fragment pisma potwierdzający fakt, którego strona nie musiała przyznawać
i który dostarcza przeciwnikowi gotowego argumentu.
Test: „Czy to zdanie w piśmie PRZECIWNIKA szkodzi mojemu klientowi?"
TAK → przyznanie niekorzystne. Waga: Krytyczna / Wysoka / Średnia / Niska.

**KATEGORIA II — Argumenty o skutku odwrotnym**
Fragment o uzasadnionym celu obronnym, lecz faktycznym efekcie odwrotnym.
Mechanizmy:
A: Wyjaśnienie kontekstu ujawnia niekorzystny fakt chronologiczny
B: Argument osłabiający jedną tezę podważa inną tezę tej samej strony
C: Złożony dowód potwierdza więcej niż zamierzała strona
D: Powołanie przepisu bez jego użycia ujawnia słabość dowodową
   (np. groźba art. 52 KP + brak dyscyplinarki = wątpliwe podstawy)

**KATEGORIA III — Ujawnienie zbędnych faktów**
Fakty wprowadzone do akt niewymagane przez Sąd ani niezbędne do odparcia zarzutu.
Test konieczności: „Czy Sąd tego wymagał? Czy Powód tego żądał?
Czy niezbędne do odparcia konkretnego zarzutu?"
NIE na wszystkie trzy → ujawnienie zbędne.

**KATEGORIA IV — Błędy strategiczne i procesowe**
- Powołanie świadka bez weryfikacji dostępności, potem przyznanie braku adresu
- Informowanie strony o progach właściwości sądu bez potrzeby
- Narracja o faktach spoza przedmiotu sporu → materiał do rozszerzenia powództwa

Format wyników:
```
SZKODA [nr] — [nazwa skrótowa]
KATEGORIA: I / II / III / IV
FRAGMENT: [opis z datą pisma i stroną]
ZAMIERZONY EFEKT: [co chciał osiągnąć pełnomocnik]
RZECZYWISTY EFEKT: [co faktycznie osiągnął]
MOŻLIWE WYKORZYSTANIE: [konkretny argument / roszczenie przeciwnika]
SKALA: Krytyczna / Wysoka / Średnia / Niska
WERYFIKACJA W3: [ ] cytat w pełnym akapicie [ ] brak odwołania [ ] nie ostrożnościowe
```

---

## MODUŁ B — Groźba bezprawna / presja ekonomiczna
**Uruchom:** Porozumienie zawarte pod presją, art. 87 KC | Etap: Przejście II
**Nie każda presja jest groźbą bezprawną.**
→ `view JUR:analiza-sadowa-grozba-bezprawna` (sekcja „MOD-B.md — groźba bezprawna i presja przy zawarciu porozumienia”): art. 87–88 KC (przesłanki, forma i roczny termin uchylenia się), art. 8 KP.

Drzewo decyzyjne:
```
KROK 1: Czy działanie stanowiło groźbę wypowiedzenia zgodną z prawem?
  TAK → groźba zgodna z prawem → nie art. 87 KC
        Badaj: zgodność z art. 8 KP i rażąca niekorzystność
  NIE → groźba bezprawna → art. 87 KC, możliwe uchylenie oświadczenia woli
  WĄTPLIWE → Filtr #8 obowiązkowy

KROK 2: Odstęp czasowy między groźbą a podpisaniem?
  Dni → podejrzana presja czasowa
  Tygodnie → trudniej wykazać bezpośredni związek

KROK 3: Dostęp do pomocy prawnej przed podpisaniem?
  NIE → wzmacnia argument o przymusie
  TAK lub rezygnacja z własnej woli → osłabia argument

KROK 4: Zapisy porozumienia — rażąco niekorzystne?
  TAK → argument z art. 8 KP
  NIE → trudno kwestionować
```

Prawidłowe sformułowanie przy wątpliwych podstawach:
NIE: „Porozumienie nieważne — bezprawna groźba."
TAK: „Porozumienie podpisane w warunkach presji ekonomiczno-prawnej, co winno być
     uwzględnione przy ocenie zgodności z zasadami współżycia społecznego (art. 8 KP)
     oraz dobrowolności oświadczenia woli pracownika."

---

## MODUŁ C — Nagrania celowo przygotowane
**Uruchom:** Dowód z nagrania audio/video | Etap: Przejście III + Weryfikacja Pierwsza W1

Zasada podstawowa:
- Nagrania spontaniczne (bez wiedzy o sporze) → wyższy walor dowodowy
- Nagrania celowe (przygotowane z myślą o sporze) → niższy walor; ryzyko kierowania rozmowy

Checklist oceny nagrania (Weryfikacja Pierwsza W1 dla nagrań):
```
[ ] Czy nagrano całość spotkania czy tylko fragment?
[ ] Czy rozmowa prowadzona naturalnie czy kierowana przez nagrywającego?
[ ] Czy nagrana strona wiedziała o nagraniu?
    NIE → zbadaj ryzyko art. 267 KK (znamiona, w tym brak uprawnienia do informacji):
          → `view JUR:analiza-sadowa-tajemnica-komunikowania` (sekcja „MOD-C.md, MOD-E.md — nagrania i konto e-mail: tajemnica komunikowania się”)
[ ] Czy nagranie zawiera pauzy, cięcia, anomalie brzmieniowe?
[ ] Czy długość nagrania odpowiada deklarowanemu czasowi spotkania?
[ ] Czy wnioskować o biegłego z zakresu fonoskopii?
```

Szczególny przypadek — przyznanie celu nagrania:
Gdy strona przyznaje, że nagrała „wyłącznie w celu zapewnienia sobie dowodu":
→ degraduje walor z „odzwierciedlenia rzeczywistości" do „celowo przygotowanego narzędzia"
→ sugeruje, że strona spodziewała się sporu przed spotkaniem
→ sprzeczność z twierdzeniem o przyjaznym rozstaniu (V10-5)

Spór co do autentyczności: biegły fonoskopijny obligatoryjny.

---

## MODUŁ D — Podwójna kwalifikacja prawna tej samej kwoty
**Uruchom:** Ta sama kwota = dwie wykluczające się kwalifikacje | Etap: Przejście II

Zasada podstawowa: jedna kwota nie może mieć jednocześnie dwóch wykluczających się kwalifikacji.

Przykład wykluczenia:
```
KWALIFIKACJA A: nienależne pobranie / przywłaszczenie (kradzież / przywłaszczenie / oszustwo — KK)
→ środki należą do pokrzywdzonego, sprawca nie ma tytułu prawnego

KWALIFIKACJA B: zaliczka pracownicza podlegająca potrąceniu (KP)
→ środki należą do pracodawcy, pracownik ma obowiązek zwrotu z wynagrodzenia

Te kwalifikacje się WYKLUCZAJĄ.
```
Przepisy obu kwalifikacji → `view JUR:analiza-sadowa-podwojna-kwalifikacja` (sekcja „MOD-D.md — przywłaszczenie a zaliczka pracownicza; potrącenia z wynagrodzenia”).

Konsekwencja procesowa:
Jeśli strona wystawiła pokwitowanie zaliczki i żądała potrącenia z wynagrodzenia —
uznała transakcję za zgodną z prawem. Nie może jednocześnie twierdzić, że było to przestępstwo.
Wykrycie podwójnej kwalifikacji dowodzi instrumentalnego traktowania przepisów
i podważa wiarygodność całej narracji (V10-5).

Weryfikacja przy potrąceniu:
Sprawdź: czy po potrąceniu kwoty pracownikowi pozostała kwota wolna od potrąceń i czy zachowano granice potrąceń
→ `view JUR:analiza-sadowa-podwojna-kwalifikacja` (sekcja „MOD-D.md — przywłaszczenie a zaliczka pracownicza; potrącenia z wynagrodzenia”).

---

## MODUŁ E — Konto e-mail pracownika / tajemnica korespondencji
**Uruchom:** Spór o dostęp do konta e-mail / zmiana hasła | Etap: Przejście II

Kluczowe pytanie: domena pracodawcy czy zewnętrzna?

| Typ konta | Status prawny |
|-----------|--------------|
| @spółka.pl (domena pracodawcy) | Poczta służbowa — dostęp pracodawcy w granicach monitoringu poczty (cel, tajemnica korespondencji) |
| @gmail.com, @wp.pl (domena zewnętrzna) | Konto należy do dostawcy — zmiana hasła może naruszać art. 49 Konstytucji RP, art. 267 KK |

Podstawy (art. 49 Konstytucji RP, art. 267 KK, art. 22³ KP) → `view JUR:analiza-sadowa-tajemnica-komunikowania` (sekcja „MOD-C.md, MOD-E.md — nagrania i konto e-mail: tajemnica komunikowania się”).

Nawet jeśli zewnętrzne konto ma w adresie nazwę firmy (np. konto@zewnetrzna-poczta.example)
— jest to konto zewnętrzne, nie firmowe.

Weryfikacja adresu w pismach procesowych:
Sprawdź: czy adres e-mail w piśmie procesowym jest opisany prawidłowo.
@gmail.com ≠ @firma.pl — to różne domeny o różnym statusie prawnym.

Powiązanie z Modułem A:
Weryfikacja błędu pełnomocnika: czy pełnomocnik pracodawcy myli domeny lub przypisuje
pracodawcy uprawnienia do konta zewnętrznego? → Kategoria IV Modułu A.

---

## MODUŁ F — Szkoda wyrządzona klientowi przez własnego pełnomocnika
**Uruchom:** Audyt własnych pism | Etap: Przejście IV + Weryfikacja Ostateczna O2
**Cel:** Ochrona klienta i naprawcza strategia procesowa — nie krytyka adwokata.

Checklist audytu (każdy punkt weryfikuj protokołem O2 — pełne przeczytanie pisma):
```
[ ] Czy pismo zawiera twierdzenie, które strona nie musiała ujawniać?
    → Kategoria I (przyznanie niekorzystne)

[ ] Czy powołano przepis bez jego faktycznego zastosowania?
    → Sygnał słabości dowodowej (np. groźba art. 52 KP bez dyscyplinarki)

[ ] Czy pismo odpowiada na zarzuty, które nie zostały jeszcze postawione?
    → Kategoria III (ujawnienie zbędnych faktów)

[ ] Czy złożono wniosek dowodowy bez weryfikacji dostępności świadka/dokumentu?
    → Kategoria IV (błąd strategiczny)

[ ] Czy narracja pisma atakuje osobę zamiast argumentować prawnie?
    → Ryzyko odbioru przez Sąd jako zastępowanie argumentów emocjami

[ ] Czy pismo zawiera sprzeczność z wcześniejszym pismem tej samej strony?
    → V10-4 (cross-pleading-consistency)

[ ] Czy pełnomocnik ujawnił informację o progach właściwości sądu?
    → Kategoria IV (dostarcza strategii stronie przeciwnej)
```

Format raportu audytu:
```
AUDYT PISM PROCESOWYCH — [strona / pełnomocnik]
Data audytu: [DD.MM.RRRR]

SZKODA [nr]:
  KATEGORIA: I / II / III / IV
  DOKUMENT: [pismo z datą]
  FRAGMENT: [opis problematycznej treści]
  RYZYKO: [co może zrobić strona przeciwna]
  REKOMENDACJA: [jak zneutralizować w kolejnym piśmie]
  PILNOŚĆ: NATYCHMIASTOWA / WYSOKA / STANDARDOWA
  WERYFIKACJA O2: [ ] pismo przeczytane w całości [ ] kontekst potwierdzony

PODSUMOWANIE AUDYTU:
  Krytyczne: [n] | Wysokie: [n] | Standardowe: [n]
  Rekomendowana akcja: [co zrobić w pierwszej kolejności]
```
