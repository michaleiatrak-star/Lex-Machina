# mod-PrNotariat-notariat-rejestry

**Akt:** PrNot (Prawo o notariacie) — t.j. Dz.U. 2026 poz. 614 (zm. po t.j.: 2026/1099 od 2026-11-19 — art. 92a; przyszłe ujęte w t.j.: 2026/176 [OD 2027-02-18: 2026/176] — art. 90a § 1 zdanie pierwsze; 2026/26 [OD 2027-01-01: 2026/26] — art. 16 § 1 pkt 2; ujęte w t.j., w mocy od 2026-12-02: 2025/1669 — art. 37a, 41a).
**Akt:** KPC (Kodeks postępowania cywilnego) — t.j. Dz.U. 2026 poz. 468 (zm. po t.j.: 2026/473 od 2026-07-08 — art. 63¹, 63², 398², 460, 461, 465, 476, 477¹ᶜ–477¹ᵈ (dodane), 477⁷ᵇ–477⁷ʲ (dodane), 755⁶ (dodany); 2026/830 od 2026-07-08 — art. 4¹; 2026/1003 od 2026-10-28 — dział IVfa, art. 479⁸⁸ᵃ–479⁸⁸ʲ; 2026/1046 od 2026-11-05 — art. 47, 461, 477⁶ᵃ (dodany); 2026/1296 od 2026-11-06 — art. 17; 2026/1608 [OD 2027-01-03: 2026/1608] — art. 477¹⁴; przyszłe ujęte w t.j.: 2026/26 [OD 2027-01-01: 2026/26] — art. 477⁹ § 2¹ i 3¹, 477¹⁴ § 4 (orzeczenia ZUS; przejściowy art. 38 ust. 2 ustawy 2026/26)).
**Akt:** KC (Kodeks cywilny) — t.j. Dz.U. 2026 poz. 795 (przyszłe ujęte w t.j.: 2026/507 [OD 2028-11-01: 2026/507] — art. 860 § 3 (dodany), art. 860 § 4 (dodany)).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-16 (W-1: terminy, progi i kwoty porównane z t.j.).
**Stan prawny na dzień:** 2026-12-16 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Status:** moduł klasy kancelaryjnej — poziom DR-03
**Źródło weryfikacji:** Prawo o notariacie — Dz.U. 2026 poz. 614 t.j. ze zm. — weryfikuj aktualny stan w ELI (RZĄD 1)
**Data weryfikacji online:** 2026-06-05
**Zasada:** Każde brzmienie przepisu przed powołaniem → isap.sejm.gov.pl

---

## 1. CORE

### Zakres
Czynności notarialne (akt notarialny, poświadczenie, depozyt notarialny, protokół), odmowa dokonania czynności, odpowiedzialność dyscyplinarna i cywilna notariusza, skarga na notariusza, rejestry (KRS, CEIDG, KW, Centralne Repozytorium Elektronicznych Wypisów Aktów Notarialnych, Rejestr Spadkowy), e-doręczenia notarialne.

### Akty

| Akt | Dz.U. |
|---|---|
| Prawo o notariacie | Dz.U. 2026 poz. 614 t.j. ze zm. — weryfikuj aktualny w ELI (RZĄD 1) |
| KPC | Dz.U. 2026 poz. 468 t.j. — zaskarżenie odmowy czynności |
| KC | Dz.U. 2026 poz. 795 t.j. — forma aktów notarialnych |

---

## 2. INTAKE

```
□ Jaka czynność notarialna: akt notarialny / poświadczenie / depozyt / protokół / pełnomocnictwo?
□ Czy notariusz odmówił czynności? (tryb zaskarżenia!)
□ Czy jest skarga na notariusza (błąd, przewlekłość, nieprawidłowość)?
□ Czy dotyczy odpowiedzialności cywilnej notariusza za szkodę?
□ Data czynności i czy termin na zaskarżenie nie upłynął?
□ Jakie rejestry są zaangażowane (KRS, CEIDG, KW, Repozytorium, Rejestr Spadkowy)?
```

---

## 3. PROCEDURA

### Czynności notarialne — podstawowe typy

```
AKT NOTARIALNY:
  Wymagany przy: zbyciu nieruchomości, ustanowieniu hipoteki, umowie spółki z o.o.
  i S.A. (zmiana umowy), testamencie notarialnym, pełnomocnictwie do czynności
  wymagającej formy aktu, darowizna nieruchomości, małżeńska umowa majątkowa
  Forma: obligatoryjna pod rygorem nieważności (ad solemnitatem) lub dla celów
         dowodowych — weryfikuj podstawę przy każdej czynności w KC/KSH

POŚWIADCZENIE:
  Podpisów: weryfikacja tożsamości i własnoręczności podpisu
  Odpisów: zgodność kopii z oryginałem
  Daty dokumentu (data pewna — art. 81 KC)
  Pozostawania osoby przy życiu

DEPOZYT NOTARIALNY (art. 108 PrNot — weryfikuj w ELI (RZĄD 1)):
  Złożenie pieniędzy lub papierów wartościowych na przechowanie
  Znaczenie przy transakcjach nieruchomości (bezpieczna płatność)
  Protokół: dokumentuje złożenie i warunki wydania

NOTARIALNY TYTUŁ EGZEKUCYJNY (art. 777 §1 pkt 4–6 KPC):
  Dłużnik poddaje się egzekucji wprost w akcie notarialnym
  Umożliwia egzekucję bez procesu sądowego po nadaniu klauzuli
  Ryzyko: powództwo opozycyjne dłużnika (art. 840 KPC)
```

### Odmowa czynności notarialnej

```
Podstawa: notariusz odmawia gdy czynność byłaby sprzeczna z prawem (art. 81 PrNot)
Uzasadnienie odmowy: na pisemne żądanie zgłoszone w terminie tygodnia od odmowy (art. 82 PrNot)
Zaskarżenie (art. 83 PrNot):
  → ZAŻALENIE do sądu OKRĘGOWEGO właściwego dla siedziby kancelarii, za pośrednictwem
    notariusza, który odmówił (§ 1)
  → Termin: tydzień od doręczenia uzasadnienia, a gdy go nie żądano — od dowiedzenia się
    o odmowie (§ 1)
  → Notariusz ustosunkowuje się w tydzień (§ 1a); sąd orzeka na rozprawie, odpowiednio
    przepisy o postępowaniu nieprocesowym (§ 1b)
  → Opłata: 100 zł (art. 25 ust. 1a KSCU)
```

### Odpowiedzialność notariusza

```
CYWILNA (art. 49 PrNot):
  Za szkodę wyrządzoną przy wykonywaniu czynności notarialnych
  Ubezpieczenie OC notariusza: obowiązkowe
  Roszczenie: pozew do sądu cywilnego + ewentualnie do ubezpieczyciela
  Przedawnienie: 3 lata od dowiedzenia się (albo gdy przy należytej staranności można się było
  dowiedzieć) o szkodzie i osobie zobowiązanej, najwyżej 10 lat od zdarzenia; szkoda z przestępstwa —
  20 lat od jego popełnienia (art. 442¹ § 1–2 KC)

DYSCYPLINARNA:
  Organy: sąd dyscyplinarny izby notarialnej, w II instancji Wyższy Sąd Dyscyplinarny (art. 53 PrNot)
Kary (art. 51 § 1 PrNot): upomnienie, nagana, kara pieniężna, pozbawienie prawa prowadzenia kancelarii
Skarga: do rady izby notarialnej

ZAWODOWA:
  Nadzór: Minister Sprawiedliwości, m.in. przez prezesów sądów apelacyjnych (art. 42 § 1 PrNot),
oraz rada izby notarialnej (art. 44 § 1 PrNot)
  Wizytacja każdej kancelarii co najmniej raz na 4 lata (art. 44 § 2 PrNot)
```

---

## 4. REPOZYTORIUM WYPISÓW I REJESTR SPADKOWY

```
Centralne Repozytorium Elektronicznych Wypisów Aktów Notarialnych (art. 92a PrNot):
  prowadzi Krajowa Rada Notarialna; elektroniczne wypisy i wyciągi z aktów, a od 2026-11-19 także
  inne elektroniczne dokumenty (2026/1099); dostęp:
  notariusze, sądy i uprawnione organy państwowe
Rejestr Spadkowy (art. 95h–95ha PrNot): wpis aktu poświadczenia dziedziczenia niezwłocznie
  po jego sporządzeniu; obejmuje też postanowienia o stwierdzeniu nabycia spadku
```

---

## 5. DOWODY, STRATEGIA, QUALITY GATE, OUTPUT

**Dowody:** akt notarialny (oryginalny lub odpis) + dowód odmowy czynności + korespondencja z kancelarią + OC notariusza + dokumentacja szkody.

**Strategia:** Odmowa czynności — zażalenie w tydzień do SO, przez notariusza. Szkoda — pozew + zawiadomienie do ubezpieczyciela OC. Przy podejrzeniu nieprawidłowości — skarga do rady izby notarialnej równolegle z roszczeniem cywilnym.

**Quality gate:** Forma czynności prawidłowa (ad solemnitatem)? Termin zażalenia na odmowę (tydzień)? Aktualny PrNot z ISAP?

**Output:** Kwalifikacja czynności → forma → odmowa / nieprawidłowość → tryb zaskarżenia → odpowiedzialność → rekomendacja.

**Powiązania:** `dr-02` → `mod-KPC-egzekucja-windykacja` (NTE) | `dr-02` → `mod-KC-spadki` (testament) | `pisma-procesowe-v3`

**Źródła:** https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000614 | https://krn.org.pl

---

## ANEKS — ZARZUTY, KONTRARGUMENTY, STRATEGIA

### Zarzuty typowe

Rozważ przy każdej sprawie notarialnej / rejestrowej:
- naruszenie właściwości organu/notariusza
- naruszenie prawa do udziału w sprawie
- brak podstawy prawnej czynności
- błędna wykładnia przepisu
- dowolna ocena dowodów lub dokumentów
- brak uzasadnienia odmowy lub postanowienia
- nieproporcjonalność środka do celu
- nierówne traktowanie
- naruszenie zaufania do organu / notariusza
- naruszenie terminów
- brak rozpoznania istoty sprawy

### Kontrargumenty organu / strony przeciwnej

Przewiduj:
- formalny brak legitymacji do zaskarżenia
- spóźnienie środka zaskarżenia
- brak interesu prawnego
- domniemanie prawidłowości dokumentu urzędowego (aktu notarialnego)
- uznaniowość notariusza przy odmowie
- tajemnica notarialna / tajemnica ustawowo chroniona
- brak szkody albo związku przyczynowego
- nieadekwatność żądanego środka

### Strategia — 7 priorytetów

1. Zabezpiecz termin i dowód doręczenia odmowy / orzeczenia.
2. Uzyskaj akta i pełną podstawę rozstrzygnięcia (art. 82 PrNot — żądanie uzasadnienia odmowy).
3. Oddziel zarzuty formalne od materialnych — formalne mają pierwszeństwo.
4. Wskaż fakty decydujące, nie wszystkie fakty.
5. Buduj żądanie główne i ewentualne.
6. Wariant parallel: zaskarżenie czynności → skarga dyscyplinarna → roszczenie cywilne z OC.
7. Oceń co jest korzystniejsze: uchylenie / stwierdzenie nieważności / odszkodowanie.

### Kwalifikacja rodzaju sprawy

```
Sprawa CYWILNA:
  → Zakwestionowanie ważności czynności z aktu notarialnego: o prawa majątkowe do SR, a powyżej
    100 000 zł wartości przedmiotu sporu do SO (art. 16 i 17 pkt 4 KPC)
  → Odpowiedzialność odszkodowawcza notariusza (pozew cywilny)

Sprawa ADMINISTRACYJNA / REJESTROWA:
  → Zaskarżenie odmowy dokonania czynności (zażalenie do SO, art. 83 PrNot)
  → Wpisy i odmowy wpisów: KRS — sąd rejestrowy; księgi wieczyste — SR prowadzący księgi (art. 23
    UKWH); CEIDG prowadzi minister właściwy do spraw gospodarki, nie sąd — wykreślenie z urzędu
    decyzją administracyjną (art. 29 ust. 1 ustawy o CEIDG, Dz.U. 2026 poz. 30)

Sprawa DYSCYPLINARNA:
  → Skarga na notariusza do rady izby notarialnej / sąd dyscyplinarny izby
  → Nadzór: Minister Sprawiedliwości (przez prezesów SA) i rada izby

Sprawa KARNA:
  → Notariusz jako funkcjonariusz publiczny (art. 115 §13 KK)
  → Poświadczenie nieprawdy (art. 271 KK) — fałsz intelektualny w dokumencie urzędowym
  → Zawiadomienie do prokuratury
```
