# MODUŁ J4 — UMOWY FINANSOWANIA: POŻYCZKA, LEASING, FACTORING
## Analizator Umów v1 · Moduł J4

> Wczytaj dla: pożyczka prywatna, pożyczka konsumencka (ustawa o kredycie
> konsumenckim), leasing operacyjny/finansowy, factoring (pełny/niepełny),
> cesja wierzytelności, finansowanie wierzytelności.

---

> ⛔ HARD GATE — przed podaniem art. KC, stóp odsetek, progów konsumenckich weryfikuj w ELI (RZĄD 1):
> isap.sejm.gov.pl → KC → art. 720–724 (pożyczka), art. 359 §2¹ (odsetki maksymalne — AKTUALNA wartość)
> isap.sejm.gov.pl → ustawa o kredycie konsumenckim (**Dz.U. 2025 poz. 1362 t.j.** ✅ [VER] RZĄD 1 2026-09-10f — obwieszczenie z 26.09.2025, akt bazowy 2011/715, najnowszy t.j., zm. po t.j.: 2026/1206 od 11.01.2027 — tylko definicja instytucji pożyczkowej w art. 5; poprzedni zapis `2023 poz. 1028` to t.j. WYGASŁY)
> isap.sejm.gov.pl → ustawa o leasingu (w KC: art. 709¹–709¹⁸)
> nbp.pl → stopa referencyjna NBP (do obliczenia odsetek ustawowych) — aktualna wartość online.
## J.7 POŻYCZKA (prywatna i konsumencka)

**Podstawa:**
```
isap.sejm.gov.pl → KC → art. 720–724 (pożyczka)
isap.sejm.gov.pl → ustawa o kredycie konsumenckim (jeśli pożyczkodawca = przedsiębiorca,
  pożyczkobiorca = konsument, kwota ≤ 255 550 zł; kredyt na remont domu/lokalu
  niezabezpieczony hipoteką — także powyżej tej kwoty, art. 3 ust. 1a)
```

### Pułapki:

**PO-1 — Brak formy dokumentowej dla pożyczki >1000 zł (MEDIUM RISK)**
```
PRAWO: KC art. 720 §2 → umowa pożyczki > 1000 zł → forma dokumentowa
  (wystarczy e-mail, SMS — ale lepiej pisemna dla celów dowodowych)
SKUTEK BRAKU: Trudności dowodowe — nie nieważność, ale ryzyko sporu o istnienie umowy

POŻYCZKA PIENIĘŻNA DLA OSOBY FIZYCZNEJ POZA JEJ DZIAŁALNOŚCIĄ (także prywatna; art. 720²–720⁵ KC, o ile
przepis szczególny, np. u.k.k., nie stanowi inaczej):
  → pozaodsetkowe koszty: najwyżej 20% kwoty w skali roku i 25% łącznie (art. 720² § 1–2)
  → zabezpieczenie trzeba określić w umowie (sposób, przedmiot i wartość albo suma), inaczej czynność
    zobowiązująca do jego udzielenia jest NIEWAŻNA (art. 720³ § 1–2; nie dotyczy hipoteki i zastawu rejestrowego)
  → przewłaszczenie mieszkania na zabezpieczenie może być nieważne (art. 387¹)
```

**PO-2 — RRSO ukryte w pożyczkach konsumenckich (CRITICAL)**
```
PRAWO: Ustawa o kredycie konsumenckim → RRSO musi być podane przed zawarciem
  → Odstąpienie: 14 dni od zawarcia umowy bez podania przyczyny; przy braku elementów z art. 30
    (w tym RRSO) — 14 dni od ich dostarczenia (art. 53 ust. 1–2); brak RRSO → także sankcja z art. 45
  → Odsetki umowne > maksymalne (KC art. 359 §2¹) → należą się odsetki maksymalne (§2²);
    RRSO obejmuje też koszty pozaodsetkowe i nie porównuje się jej z tym limitem

WERYFIKUJ: ELI (RZĄD 1) → KC art. 359 §2¹ → AKTUALNA maksymalna stopa odsetek
  (zmienia się z stopą referencyjną NBP!)
```

**PO-3 — SANKCJA KREDYTU DARMOWEGO (SKD, art. 45 u.k.k.) — CRITICAL**
```
Jeśli analizowana umowa to kredyt/pożyczka konsumencka (pożyczkodawca =
przedsiębiorca, pożyczkobiorca = konsument, kwota ≤ 255 550 zł albo wyższa przy
kredycie remontowym bez hipoteki, art. 3 ust. 1a) — sprawdź
OBOWIĄZKOWO katalog naruszeń z art. 30 ust. 1 pkt 1–8, 10, 11, 14–17,
art. 29 ust. 1, art. 31–33, art. 33a, art. 36a–36c u.k.k. Naruszenie
którejkolwiek z tych pozycji = przesłanka do sankcji z art. 45 u.k.k.
(zwrot kredytu bez odsetek i innych kosztów) — NIEZALEŻNIE od tego, czy
klient pyta o "SKD" wprost.

PEŁNA MERYTORYKA (checklist naruszeń, spór o termin art. 45 ust. 5,
orzecznictwo TSUE/SN, procedura): NIE duplikuj tutaj — wczytaj
`view dr-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-ustawa-kredyt-konsumencki-SKD.md`

Jeśli klient chce dochodzić SKD (nie tylko analizować/negocjować umowę)
→ przekieruj do generatora pism: pisma-proste-v2 → schemat SPM
(oświadczenie) lub pisma-procesowe-v3 (pozew, po odmowie banku).

PUŁAPKA: "Opłata administracyjna" + "opłata przygotowawcza" + prowizja = ukryte RRSO
  → UOKiK ściga praktyki obchodzenia limitu odsetek przez opłaty para-odsetkowe
  → Sprawdź: decyzje Prezesa UOKiK (uokik.gov.pl; art. 23a–23b ustawy o ochronie konkurencji i konsumentów);
    rejestr klauzul (rejestr.uokik.gov.pl) ma od 18.04.2026 znaczenie tylko historyczne
```

**PO-4 — Brak terminu zwrotu (MEDIUM RISK)**
```
PRAWO: KC art. 723 → brak terminu → pożyczkobiorca zwraca pożyczkę w ciągu 6 tygodni
  po wypowiedzeniu przez pożyczkodawcę
PUŁAPKA: Strony "zapominają" wpisać termin → pożyczkodawca może wypowiedzieć w każdej chwili

REKOMENDACJA:
  → Zawsze wskazuj konkretny termin zwrotu lub harmonogram spłat
  → Określ co dzieje się przy opóźnieniu (odsetki? kara? wypowiedzenie?)
```

---

## J.8 LEASING

**Podstawa: KC art. 709¹–709¹⁸**
```
isap.sejm.gov.pl → KC → art. 709¹ i kolejne
Dodatkowe: ustawa o podatku dochodowym (leasing operacyjny vs finansowy — skutki podatkowe)
```

### Pułapki:

**LE-1 — Odpowiedzialność za wady przedmiotu leasingu (HIGH RISK)**
```
PRAWO: KC art. 709⁸ (wady) i 709⁵ (utrata rzeczy)
  → Wada → uprawnienia wobec zbywcy przechodzą na korzystającego (poza odstąpieniem — tego żąda
    od finansującego, § 4); finansujący odpowiada tylko za wady powstałe z przyczyn leżących po
    jego stronie, a postanowienia mniej korzystne dla korzystającego są nieważne (§ 1)
  → Utrata bez winy finansującego → umowa wygasa; finansujący może żądać niezapłaconych rat
    pomniejszonych o korzyści z wcześniejszej zapłaty i z ubezpieczenia, a także naprawienia szkody (art. 709⁵ § 1 i 3)
  → Zwłoka z ratą → wypowiedzenie dopiero po bezskutecznym upływie dodatkowego terminu wyznaczonego w formie
    dokumentowej; postanowienia mniej korzystne dla korzystającego są nieważne (art. 709¹³ § 2)

PUŁAPKA: "W przypadku kradzieży lub zniszczenia korzystający pozostaje zobowiązany
  do zapłaty wszystkich rat wynikających z harmonogramu"
  → art. 709⁵ § 3 KC: raty należą się po pomniejszeniu o korzyści finansującego z wcześniejszej
    zapłaty i wygaśnięcia umowy oraz z ubezpieczenia — klauzulę bez tego pomniejszenia kwestionuj

REKOMENDACJA:
  → Ubezpieczenie GAP (Guaranteed Asset Protection) = zalecane przy leasingu pojazdów (nie wynika z ustawy, lecz z umowy)
  → Ubezpieczenie All Risk z cesją na finansującego — weryfikuj OC/AC i sum ubezpieczenia
  → Upewnij się, że ubezpieczenie pokrywa 100% wartości pozostałych rat
```

**LE-2 — Opcja wykupu — pułapka podatkowa (MEDIUM RISK)**
```
PRAWO (ustawa o CIT art. 17a–17l, Dz.U. 2026 poz. 554; gdy stroną jest podatnik PIT — sprawdź odpowiedniki w ustawie o PIT):
  → Leasing operacyjny: czas oznaczony co najmniej 40% normatywnego okresu amortyzacji (ruchomości) albo 5 lat
    (nieruchomości) oraz suma opłat netto co najmniej równa wartości początkowej (art. 17b ust. 1 pkt 1 i 3)
  → Umowa niespełniająca warunku sumy opłat lub na czas nieoznaczony → opodatkowanie jak najem (art. 17l)

PUŁAPKA: Zbyt NISKA cena wykupu → gdy jest niższa od hipotetycznej wartości netto, przychód finansującego
  określa się według wartości rynkowej (art. 17c pkt 1) — finansujący może przerzucać ten koszt w umowie

PUŁAPKA 2: Wykup przed upływem podstawowego okresu umowy → skutki z art. 17c dotyczą wykupu PO tym okresie
REKOMENDACJA: Przed podpisaniem — konsultacja podatkowa, nie tylko prawna
```

**LE-3 — Subleasingowanie bez zgody (MEDIUM RISK)**
```
PRAWO: KC art. 709¹² → bez zgody finansującego korzystający nie może oddać rzeczy do używania
  osobie trzeciej; naruszenie → wypowiedzenie ze skutkiem natychmiastowym (§ 2)
PUŁAPKA: Kary w umowach leasingowych za udostępnienie pojazdu pracownikowi niebędącemu
  wskazanym kierowcą → sprawdź zapisy OWU leasingodawcy
```

---

---
## J.13 FACTORING

**Podstawa: KC art. 509–518 (przelew wierzytelności) + umowa nienazwana**

### Pułapki:

**FA-1 — Factoring z regresem a ryzyko złych wierzytelności (HIGH RISK)**
```
DWIE FORMY FACTORINGU:
  Bez regresu: faktor kupuje wierzytelność i przejmuje ryzyko nieściągalności
  Z regresem: faktor kupuje wierzytelność, ale przy braku zapłaty → zwrot do faktoranta

PUŁAPKA: "Factoring z regresem" nazywany "factoringiem" bez precyzowania type
  → Faktorant myśli, że pozbywa się ryzyka → faktycznie nie

REKOMENDACJA:
  → Wprost wskazuj typ w umowie: "factoring bez regresu" lub "factoring z regresem"
  → Przy factoringu bez regresu: wyższy koszt = cena za ryzyko po stronie faktora
```

**FA-2 — Cesja wierzytelności zablokowana przez klienta (HIGH RISK)**
```
PUŁAPKA: Umowa z klientem zawiera zakaz cesji wierzytelności
  → Faktorant chce skorzystać z faktoringu → nie może bez zgody dłużnika
  → Potencjalnie naruszenie umowy z klientem jeśli cesja mimo zakazu
  → Wyjątek: dłużnik – duży przedsiębiorca, wierzyciel – MŚP: zakaz staje się bezskuteczny, gdy
    zapłata nie nastąpiła w terminie (art. 9a ustawy z 8.03.2013, Dz.U. 2023 poz. 1790); wyjątek NIE działa,
    gdy dłużnikiem jest podmiot publiczny (ust. 2)
  → Zakaz a nabywca: gdy wierzytelność stwierdzono pismem, zakaz działa wobec faktora tylko przy wzmiance o nim
    w tym piśmie albo gdy faktor o nim wiedział (art. 514 KC)

REKOMENDACJA:
  → Sprawdzaj umowy z klientami przed podpisaniem umowy factoringowej
  → W nowych kontraktach: unikaj klauzul zakazujących cesji (Pułapka G.2 nr 6)
```

---

---
*← Powrót do routingu: `view prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J0-routing.md`*
