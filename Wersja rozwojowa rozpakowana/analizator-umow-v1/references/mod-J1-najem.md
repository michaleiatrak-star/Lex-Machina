# MODUŁ J1 — NAJEM MIESZKANIOWY I KOMERCYJNY
## Analizator Umów v1 · Moduł J1

> Wczytaj dla: najem mieszkaniowy (lokator–właściciel), najem komercyjny (biuro,
> lokal usługowy, magazyn), najem okazjonalny, instytucjonalny.

---

> ⛔ HARD GATE — przed podaniem art. KC, OPL, terminów wypowiedzenia weryfikuj w ELI (RZĄD 1):
> isap.sejm.gov.pl → KC → art. 659–692 (najem)
> isap.sejm.gov.pl → ustawa z 21.06.2001 r. o ochronie praw lokatorów (OPL) — tekst jedn.
> isap.sejm.gov.pl → ustawa z 21.06.2001 r. o ochronie praw lokatorów (najem instytucjonalny: art. 19f i nast.) — szczegóły JUR:umowy-j1-najem-przepisy
> Orzecznictwo: orzeczenia.ms.gov.pl — nie cytuj z pamięci.
## J.2 NAJEM MIESZKANIOWY

**Podstawa prawna do weryfikacji:**
→ `view JUR:umowy-j1-najem-przepisy` (sekcja „J.2 — podstawa prawna najmu mieszkaniowego”)

### Pułapki dla Najemcy:

**NM-1 — Kaucja bez górnego limitu (HIGH RISK)**
```
→ `view JUR:umowy-j1-najem-przepisy` (sekcja „NM-1 — kaucja (OPL art. 6)”)

REKOMENDACJA:
  „§X. Kaucja w wysokości [X] zł (nie więcej niż limit ustawowy — NM-1 w module)
  zostanie zwrócona w terminie [termin ustawowy — NM-1] od opróżnienia lokalu,
  po potrąceniu jedynie udokumentowanych szkód wykraczających poza normalne
  zużycie odpowiadające sposobowi korzystania z lokalu [podstawa — NM-1 w module].
  Na żądanie Najemcy Wynajmujący przedstawi szczegółowe rozliczenie kaucji."
```

**NM-2 — Wypowiedzenie bez zachowania ustawowych przesłanek (CRITICAL)**
```
→ `view JUR:umowy-j1-najem-przepisy` (sekcja „NM-2 — wypowiedzenie przez wynajmującego (OPL art. 11)”)

REKOMENDACJA DLA NAJEMCY:
  → Nie podpisuj umowy zawierającej szersze podstawy wypowiedzenia niż OPL art. 11
  → Żądaj wskazania konkretnej podstawy przy każdym wypowiedzeniu
```

**NM-3 — Protokół zdawczo-odbiorczy pominięty (MEDIUM RISK)**
```
PROBLEM: Brak szczegółowego protokołu = brak dowodu stanu początkowego
  → Wynajmujący żąda naprawy uszkodzeń sprzed wynajmu
  → Spór o kaucję bez możliwości udowodnienia stanu wyjściowego

REKOMENDACJA:
  „§X. W dniu wydania lokalu Strony sporządzą Protokół Zdawczo-Odbiorczy zawierający:
  (a) dokładny opis stanu technicznego każdego pomieszczenia;
  (b) wykaz wyposażenia z opisem stanu;
  (c) zdjęcia lub nagranie wideo wszystkich pomieszczeń;
  (d) stan liczników mediów.
  Protokół stanowi Załącznik nr [1] i jest jedyną podstawą oceny stanu
  lokalu przy zwrocie kaucji. W razie nieobecności którejś ze Stron
  przy zdaniu lokalu — Strona ta sporządzi protokół jednostronny
  z powiadomieniem drugiej Strony na [7] dni wcześniej."
```

**NM-4 — Najem okazjonalny — pułapki formalne (HIGH RISK)**
```
→ `view JUR:umowy-j1-najem-przepisy` (sekcja „NM-4 — najem okazjonalny (OPL art. 19a–19e)”)

REKOMENDACJA DLA WYNAJMUJĄCEGO:
  → Wszystkie formalności PRZED wydaniem lokalu, nie po
  → Zgłoszenie do US z potwierdzeniem odbioru
  → Aktualizacja lokalu zastępczego jeśli najemca zmienia adres
```

---

## J.3 NAJEM KOMERCYJNY (biuro, lokal, magazyn)

**Podstawa: KC art. 659–692 (brak ochrony OPL w B2B)**

### Pułapki:

**NK-1 — Waloryzacja czynszu w euro lub indeksem bez limitu (HIGH RISK)**
```
PUŁAPKA: Czynsz nominowany w EUR płatny w PLN wg kursu NBP na dzień płatności
  → Kurs EUR/PLN może wzrosnąć 20–30% → realne zwiększenie kosztów
  → Bez limitu waloryzacji = nieograniczone ryzyko walutowe

REKOMENDACJA:
  „§X. Czynsz nominowany w EUR przeliczany będzie na PLN według kursu
  średniego NBP z dnia wystawienia faktury. Całkowita waloryzacja czynszu
  w żadnym roku nie może przekroczyć [HICP UE / CPI GUS + 2]%.
  W przypadku przekroczenia limitu — Najemca ma prawo do renegocjacji czynszu."
```

**NK-2 — Klauzula break option tylko dla Wynajmującego (CRITICAL)**
```
PROBLEM: Długoterminowa umowa (5+ lat), prawo wcześniejszego wyjścia tylko po jednej stronie
  → Najemca "przyspawany" na 5 lat; Wynajmujący może wyjść za 6 miesięcy
  → Dotyczy zwłaszcza relokacji firmy lub zmiany właściciela nieruchomości

REKOMENDACJA:
  „§X. Każda ze Stron może rozwiązać Umowę przed upływem okresu jej trwania
  (break option) po upływie [2] lat od daty wejścia w posiadanie, z zachowaniem
  [6]-miesięcznego okresu wypowiedzenia, pod warunkiem pisemnego powiadomienia.
  Skorzystanie przez Wynajmującego z break option uprawnia Najemcę do odszkodowania
  równego [3-krotności] miesięcznego czynszu za koszty relokacji."
```

**NK-3 — Fit-out / nakłady na lokal bez prawa do zwrotu (HIGH RISK)**
```
PROBLEM: Najemca wydaje 200 000 zł na adaptację lokalu
  Wynajmujący może wypowiedzieć umowę po 2 latach → nakłady przepadają
  lub: Wynajmujący żąda "przywrócenia stanu pierwotnego" = dodatkowy koszt

REKOMENDACJA:
  „§X. Nakłady Najemcy na adaptację lokalu (fit-out) przekraczające łącznie
  [X] zł netto zostaną Najemcy zwrócone proporcjonalnie:
  - rozwiązanie przez Wynajmującego → zwrot 100% niezamortyzowanych nakładów;
  - rozwiązanie przez Najemcę → zwrot 50% niezamortyzowanych nakładów;
  Amortyzacja = [5] lat od daty wykonania. Wynajmujący nie może żądać
  przywrócenia stanu pierwotnego jeśli Najemca wyda pisemną zgodę na adaptację."
```

**NK-4 — Umowa w interesie Wynajmującego: lista ochrony**
```
NK-1…NK-3 pisane są z pozycji Najemcy. Gdy klientem jest Wynajmujący, sprawdź:
□ Wypowiedzenie przez Wynajmującego: zamknięta lista konkretnych wypadków, a w niej także
  powtarzające się opóźnienia w zapłacie (choćby spłacone), zaprzestanie działalności w lokalu,
  podnajem bez zgody, brak zabezpieczenia lub ubezpieczenia, sprzedaż nieruchomości
□ Skutek wypowiedzenia z winy Najemcy: naprawienie szkody za okres do ponownego wynajęcia
  (z limitem miesięcy), niezależnie od kary za niewydanie lokalu
□ Niewydanie lokalu w terminie: kara dzienna w wysokości, która przewyższa dzienny czynsz,
  z limitem łącznym i prawem do odszkodowania ponad karę
  → policz w notatce: czynsz brutto z opłatami za miesiąc ÷ 30; kara niższa od tej liczby = błąd do poprawienia
□ Drobna zaległość nie jest wypadkiem wypowiedzenia ze skutkiem natychmiastowym: próg i uprzedzenie co najmniej
  takie, jak w przepisie o zwłoce (NK-4 w module przepisów); łagodniejsze wypadki tylko z okresem wypowiedzenia
□ Usunięcie nakładów i rzeczy po zakończeniu najmu: termin, zasady wejścia do lokalu (zgłoszenie, obecność
  Wynajmującego), odpłatność za ten czas i skutek przekroczenia terminu
□ Szybkie odzyskanie lokalu i zapłaty: akt notarialny o poddaniu się egzekucji co do zapłaty
  (kwota z zapasem na opłaty, kary i szkodę) i co do wydania lokalu
□ Kaucja: termin uzupełnienia po potrąceniu; zgoda małżonka Najemcy, gdy ma być egzekucja z majątku wspólnego
□ Kaucja nadąża za czynszem: po waloryzacji Najemca uzupełnia ją do wielokrotności bieżącego czynszu brutto
□ Wypadek zależny od samej woli klienta (uchwała jego własnych wspólników, „własne potrzeby”) jest najłatwiejszy
  do podważenia: oprzyj go na sprawdzalnym zdarzeniu (np. pozwolenie na przebudowę, umowa sprzedaży, zgłoszona działalność),
  daj dłuższy okres wypowiedzenia i wskaż go w notatce jako najsłabszy punkt
□ Wypadki po stronie Najemcy tak samo zamknięte: „inna ważna przyczyna” albo „zbędność lokalu” dają mu wyjście
  w każdej chwili. Gdy klient zgadza się na wcześniejsze wyjście, nazwij zdarzenie, wymagaj dokumentu i okresu wypowiedzenia
□ Świadectwo charakterystyki energetycznej: przekazanie najemcy zapisz w umowie lub protokole i wpisz na listę
  „Przed podpisaniem” (wyjątki i podstawa w module przepisów)
□ Kara za niewydanie obok wynagrodzenia za korzystanie: podaj w notatce ich łączną kwotę za dzień i łączny limit kary
□ Uprawnień Najemcy, o które klient nie prosił (np. obniżki czynszu przy sile wyższej), nie dodawaj: wymień je w notatce
□ Roszczeń klienta sam nie ograniczaj: kary za niewydanie i wynagrodzenia za korzystanie z lokalu nie wyłączaj
  wzajemnie, a szkody nie ucinaj na dniu, w którym Najemca mógłby wypowiedzieć. Ryzyko obniżenia przez sąd opisz w notatce
Podstawy: `view JUR:umowy-j1-najem-przepisy` (sekcja „NK-4 — ochrona wynajmującego w najmie komercyjnym (KC, KPC, KRO)”)
```

---

---
*← Powrót do routingu: `view JUR:umowy-j0-routing`*
