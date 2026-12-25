# ORKA-BAS — część 6: brakujące priorytety P1 (audyt archiwum v1.8)

> Część leksykonu `shared/ORKA-BAS-LEKSYKON.md` (podział 2026-08-20,
> naprawa F-78 — plik źródłowy przekroczył 1900 linii). Metareguły
> wykładni i Quality Gate — zobacz plik nadrzędny (indeks). Ten plik
> ładowany WYŁĄCZNIE na żądanie konkretnej definicji przez indeks
> nadrzędny.

---

## CZĘŚĆ XIX — BRAKUJĄCE PRIORYTETY P1 (z audytu archiwum v1.8)

### BAS-005 — Świadczenie zdrowotne (DR-10)
```
Weryfikacja: ustawa o świadczeniach opieki zdrowotnej (Dz.U. 2025 poz. 1461 t.j.)
  + ustawa o działalności leczniczej (Dz.U. 2026 poz. 156 t.j.)

DEFINICJA (art. 5 pkt 40 u.ś.o.z.):
  "Działanie służące profilaktyce, zachowaniu, ratowaniu, przywracaniu lub
  poprawie zdrowia oraz inne działanie medyczne wynikające z procesu leczenia
  lub przepisów odrębnych regulujących zasady ich udzielania."

DEFINICJA z u.dz.l. (art. 2 ust. 1 pkt 10):
  "Działania służące zachowaniu, ratowaniu, przywracaniu lub poprawie zdrowia
  oraz inne działania medyczne wynikające z procesu leczenia lub przepisów
  odrębnych regulujących zasady ich wykonywania."

⚠️ RÓŻNICA: u.ś.o.z. obejmuje PROFILAKTYKĘ + "wynikające z przepisów odrębnych"
  u.dz.l. jest węższa — brak profilaktyki w podstawowej formule

ŚWIADCZENIE TOWARZYSZĄCE (art. 5 pkt 38 u.ś.o.z. — BAS-006):
  "zakwaterowanie i adekwatne do stanu zdrowia wyżywienie w szpitalu lub w innym
  zakładzie leczniczym podmiotu leczniczego wykonującego działalność leczniczą
  w rodzaju stacjonarne i całodobowe świadczenia zdrowotne w rozumieniu przepisów
  o działalności leczniczej, usługi transportu oraz transportu sanitarnego, a także
  zakwaterowanie poza zakładem leczniczym podmiotu leczniczego, jeżeli konieczność
  jego zapewnienia wynika z warunków określonych dla danego świadczenia gwarantowanego"
  → NIE jest świadczeniem zdrowotnym — inna kategoria

REGUŁA: Ustalenie czy dana czynność = świadczenie zdrowotne ma znaczenie dla:
  → Odpowiedzialności cywilnej za błąd medyczny
  → Zakresu ubezpieczenia OC podmiotu leczniczego
  → Opodatkowania VAT (zwolnienie tylko dla usług opieki medycznej służących profilaktyce, zachowaniu, ratowaniu,
    przywracaniu i poprawie zdrowia — art. 43 ust. 1 pkt 18–19; samo „inne działanie medyczne” nie wystarcza)
  → Finansowania przez NFZ (podstawą jest umowa ze świadczeniodawcą — art. 132 ust. 1 u.ś.o.z.; nie ma obowiązku jej
    zawarcia)
```

### BAS-007 — Gospodarstwo rolne (DR-09/10)
```
Weryfikacja: ustawa o podatku rolnym art. 1 i art. 2 ust. 1 (**Dz.U. 2025 poz. 1344 t.j.** ✅ [VER] RZĄD 1 2026-09-10n — weryfikuj)
  + KC art. 55³ + ustawa o kształtowaniu ustroju rolnego art. 2

DEFINICJA PODATKOWA (art. 2 ust. 1 ustawy o podatku rolnym): obszar gruntów z art. 1
  o łącznej powierzchni przekraczającej 1 ha lub 1 ha przeliczeniowy, stanowiących własność lub
  znajdujących się w posiadaniu osoby fizycznej, osoby prawnej albo jednostki organizacyjnej.
  Grunty z art. 1 (przedmiot opodatkowania):
  "Grunty sklasyfikowane w ewidencji gruntów i budynków jako użytki rolne,
  z wyjątkiem gruntów zajętych na prowadzenie działalności gospodarczej innej
  niż działalność rolnicza."
  → Obejmuje: grunty orne, sady, łąki, pastwiska, grunty rolne zabudowane,
    grunty pod stawami i rowami (nieużytki to odrębna kategoria — art. 1a ust. 3 i art. 7 ust. 1 pkt 10 upol)

DEFINICJA CYWILNA (KC art. 55³):
  "Za gospodarstwo rolne uważa się grunty rolne wraz z gruntami leśnymi, budynkami
  lub ich częściami, urządzeniami i inwentarzem, jeżeli stanowią lub mogą stanowić
  zorganizowaną całość gospodarczą, oraz prawami związanymi z prowadzeniem
  gospodarstwa rolnego."
  → Szersze: obejmuje budynki, urządzenia, inwentarz, prawa

DEFINICJA USTROJU ROLNEGO (art. 2 u.k.u.r.):
  Nieruchomość rolna = nieruchomość rolna w rozumieniu KC (art. 46¹: jest lub MOŻE być wykorzystywana do działalności
  wytwórczej w rolnictwie), z wyłączeniem nieruchomości przeznaczonych w planach zagospodarowania przestrzennego na cele
  inne niż rolne (pkt 1)
  Gospodarstwo rolne = gospodarstwo w rozumieniu KC, w którym nieruchomości rolne mają łącznie co najmniej 1 ha (pkt 2)
  → Maksymalna powierzchnia gospodarstwa rodzinnego: 300 ha UR (art. 5 ust. 1 pkt 2)

⚠️ REGUŁA ORKA-REG-01: Definicja sektorowa — każda z trzech ustaw definiuje
  "gospodarstwo rolne" inaczej! Zawsze wskaż która ustawa ma zastosowanie.
  Podatek rolny ≠ KC ≠ u.k.u.r.

  DOCHÓD Z GOSPODARSTWA ROLNEGO dla pomocy społecznej :
  przyjmuje się, że każdy właściciel nieruchomości rolnej uzyskuje dochód miesięczny
  w wysokości [kwota za 1 ha przel.] niezależnie od sposobu korzystania z niej
  (NSA 4.01.2011, I OSK 1327/10); bez znaczenia, czy i dlaczego gospodarstwo nie jest
  uprawiane ani czy przynosi dochód (NSA 17.11.2011, I OSK 1103/11)
  → Kwota z 1 ha PRZELICZENIOWEGO: weryfikowana co 3 lata, ogłaszana obwieszczeniem ministra właściwego ds. zabezpieczenia
    społecznego w Monitorze Polskim, obowiązuje od 1 stycznia następnego roku (art. 9 ust. 1, 6–8a ustawy o pomocy
    społecznej, Dz.U. 2026 poz. 639)
  → Nie wlicza się dochodu z użytków rolnych poniżej 1 ha przeliczeniowego (art. 8 ust. 4 pkt 6)
```

### BAS-011 — Cel mieszkaniowy (DR-06)
```
Weryfikacja: PIT art. 21 ust. 1 pkt 131 i ust. 25 (Dz.U. 2026 poz. 592 t.j. — POPRAWIONE 2026-08-08, było przestarzałe "2024 poz. 226")
  + interpretacja ogólna MF nr DD2.8202.4.2020 z 13.10.2021
  + NSA II FSK 1324/20 (12.05.2023) + interpretacje KIS 2024–2025

STATUS: BRAK JEDNEJ DEFINICJI LEGALNEJ — pojęcie ocenne + katalog zamknięty

ZWOLNIENIE (art. 21 ust. 1 pkt 131 PIT):
  Wolny od podatku dochód ze sprzedaży nieruchomości (art. 30e PIT)
  — w części odpowiadającej udziałowi wydatków w przychodzie — gdy przychód wydatkowano od dnia sprzedaży do 3 LAT od końca
  roku sprzedaży (sprzedaż po 5 latach od końca roku nabycia w ogóle nie jest źródłem przychodu — art. 10 ust. 1 pkt 8;
  przy spadku 5 lat liczy się od nabycia lub wybudowania przez spadkodawcę — ust. 5) na
  "WŁASNE CELE MIESZKANIOWE" z zamkniętego katalogu art. 21 ust. 25

ZAMKNIĘTY KATALOG (art. 21 ust. 25 PIT) — wydatki uprawniające:
  → Nabycie lokalu/budynku mieszkalnego lub udziału (własność trzeba nabyć przed upływem tych 3 lat — ust. 25a; sama
    zapłata deweloperowi nie wystarcza)
  → Nabycie gruntu pod budowę budynku mieszkalnego
  → Budowa, rozbudowa, nadbudowa, przebudowa, REMONT własnego lokalu/budynku
  → Spłata kredytu + odsetki (zaciągniętego przed sprzedażą, w banku/SKOK)
  OBEJMUJE wg interpretacji ogólnej DD2.8202.4.2020: zakup i montaż kuchenki, płyty, piekarnika,
  zmywarki, pralki, lodówki, okapu, oświetlenia sufitowego i ściennego, szafki z umywalką,
  mebli w zabudowie kuchennej i mebli trwale związanych z lokalem na indywidualne zlecenie
  NIE OBEJMUJE: małe AGD (np. ekspres, toster, mikrofalówka), lampy wolnostojące

"WŁASNE" — sporna wykładnia:
  MF + KIS (tradycyjnie): cel musi dotyczyć osobistego zamieszkania podatnika
  → Zakup lokalu dla teściowej → NIE kwalifikuje (brak "własnego" celu)
  → Zakup kolejnego mieszkania na wynajem: SPORNE (rozbieżne interpretacje KIS)

  Interpretacja ogólna MF DD2.8202.4.2020 (13.10.2021):
  Dotyczy wydatków na remont i wykończenie (AGD, oświetlenie, meble w zabudowie), nie spłaty kredytu

  NSA II FSK 1324/20 (12.05.2023):
  Ulga mieszkaniowa = prawo majątkowe → podlega dziedziczeniu;
  spadkobierca wydatkuje środki w terminie na WŁASNE cele mieszkaniowe

REGUŁA: Zawsze sprawdź aktualną linię KIS przez:
  web_search "własne cele mieszkaniowe interpretacja KIS 2025 2026 wynajem"
  interpretacje.podatki.gov.pl → symbol 0114 lub 0112
```

### BAS-109 — Względy techniczne — podatek od nieruchomości
```
Weryfikacja: upol art. 1a ust. 1 pkt 3 i ust. 2a (t.j. Dz.U. 2025 poz. 707; Dz.U. 2024 poz. 1757 to ustawa zmieniająca — reforma 2025)
  + NSA orzecznictwo + interpretacje ministra finansów

STATUS: BRAK DEFINICJI LEGALNEJ — pojęcie ocenne, rozbieżne orzecznictwo

KONTEKST: Art. 1a ust. 1 pkt 3 upol (brzmienie do 31.12.2015; „względy techniczne” usunęła ustawa z 25.06.2015,
  Dz.U. 2015 poz. 1045, nie reforma 2025):
  Grunty, budynki i budowle związane z prowadzeniem działalności gospodarczej (w posiadaniu przedsiębiorcy)
  podlegają wyższej stawce podatku; samo posiadanie przez przedsiębiorcę nie wystarcza (wyrok TK z 24.02.2021, SK 39/19).
  WYJĄTEK: obiekty, które ze "względów technicznych" nie mogą być zajęte na DG.

"WZGLĘDY TECHNICZNE" — rozbieżne stanowiska:
  NSA (linia 2015–2020): stan fizyczny obiektu musi uniemożliwiać prowadzenie DG
  → Sam brak decyzji administracyjnej, brak pracowników, sezonowość ≠ "względy techniczne"
  → Wymagany: zły stan techniczny lub przeznaczenie uniemożliwiające DG obiektywnie

  NSA (linia alternatywna): "względy techniczne" = szeroko: wszelkie powody
  faktyczne (nie prawne) uniemożliwiające prowadzenie działalności
  → W tym: brak możliwości technicznych dostosowania do DG

⚠️ UWAGA KLUCZOWA — REFORMA UPOL OD 01.01.2025:
  Ustawa Dz.U. 2024 poz. 1757 wprowadza NOWE DEFINICJE budynku i budowli
  BEZPOŚREDNIO w upol — nie przez odesłanie do PrBud (wyrok TK SK 14/21)
  → "Względy techniczne" NIE występują w t.j. upol (Dz.U. 2025 poz. 707); do działalności
    gospodarczej nie zalicza się obiektów trwale wyłączonych z użytkowania ostateczną decyzją
    nadzoru budowlanego lub górniczego (art. 1a ust. 2a pkt 3) — powyższe linie NSA
    dotyczą dawnego brzmienia
  → ZAWSZE weryfikuj przez: ELI (RZĄD 1) → upol aktualne brzmienie 2025/2026
  web_search: "względy techniczne podatek od nieruchomości upol 2025 NSA definicja"
```

### BAS-111 — Strona postępowania w sprawach WZ (DR-05/09)
```
Weryfikacja: UPZP art. 64 + KPA art. 28 + NSA linia orzecznicza 2019–2025

STATUS: BRAK JEDNEJ DEFINICJI LEGALNEJ — wyłącznie orzecznicza

OGÓLNA DEFINICJA STRONY (KPA art. 28):
  "Stroną jest każdy, czyjego interesu prawnego lub obowiązku dotyczy
  postępowanie albo kto żąda czynności organu ze względu na swój interes
  prawny lub obowiązek."
  → "Interes prawny" ≠ interes faktyczny/ekonomiczny — musi wynikać z prawa

STRONA W POSTĘPOWANIU WZ (sporna wykładnia NSA):
  Wnioskodawca = zawsze strona
  → [OD 2027-01-01: 2026/781] decyzję WZ wydaje się tylko wnioskodawcy z prawem do dysponowania
    nieruchomością na cele budowlane; do wniosku oświadczenie pod rygorem odpowiedzialności karnej
    (art. 63 ust. 1a–1d UPZP); sprawy wszczęte i niezakończone wcześniej — art. 63 dotychczasowy
    (art. 12 ustawy Dz.U. 2026 poz. 781)

  Właściciel nieruchomości sąsiedniej:
  → NSA linia dominująca: właściciel działki SĄSIEDNIEJ = strona TYLKO gdy
    decyzja WZ może realnie naruszać jego interes prawny (nie sam fakt sąsiedztwa)
  → NSA alternatywna: właściciel w obszarze analizowanym = automatycznie strona

  Właściciel działki w OBSZARZE ANALIZOWANYM:
  → NSA II OSK 1163/07: zakres obszaru analizowanego = wyznacznik kręgu stron
    ⚠️ tezy o kręgu stron nie znaleziono poza modułem 2026-12-23 (CBOSA
    niedostępna; źródła wiążą wyrok z dostępem do drogi) — sprawdź przed powołaniem
  → Organ musi powiadomić właścicieli w obszarze analizowanym

  (II OSK 2857/21 usunięto 2026-12-23: wyrok dotyczy legalizacji samowoli
  budowlanej, art. 49f PrBud, nie kręgu stron w sprawie WZ)

SKUTEK PROCESOWY BŁĘDU:
  Pominięcie strony = podstawa WZNOWIENIA postępowania (KPA art. 145 §1 pkt 4 —
  strona bez własnej winy nie brała udziału), nie nieważności (KOREKTA 2026-12-16:
  było „nieważność, art. 156 §1 pkt 2”; art. 156 §1 pkt 4 dotyczy decyzji skierowanej
  do osoby niebędącej stroną; KPA t.j. Dz.U. 2025 poz. 1691)
  Właściciel pominięty = prawo do wznowienia postępowania (termin: 1 miesiąc
  od dnia dowiedzenia się o decyzji), tylko na żądanie strony (art. 147); po 5 latach od doręczenia lub ogłoszenia
  decyzji nie można jej uchylić (art. 146 §1)

REGUŁA: W każdej sprawie WZ ustal OBSZAR ANALIZOWANY przez organ —
  wszyscy właściciele działek w tym obszarze = potencjalne strony
```

### BAS-119 — Przedsiębiorca (DR-02)
```
Weryfikacja: Prawo przedsiębiorców art. 4 (Dz.U. 2026 poz. 1484 t.j.)

DEFINICJA USTAWOWA (art. 4 PrPrzedsięb):
  "Przedsiębiorcą jest osoba fizyczna, osoba prawna lub jednostka organizacyjna
  niebędąca osobą prawną, której odrębna ustawa przyznaje zdolność prawną,
  wykonująca działalność gospodarczą."
  → Sp. cywilna: NIE jest przedsiębiorcą — każdy ze wspólników osobno!

DZIAŁALNOŚĆ GOSPODARCZA (art. 3 PrPrzedsięb):
  "Zorganizowana działalność zarobkowa, wykonywana we własnym imieniu i w sposób
  ciągły."
  3 CECHY ŁĄCZNIE: zorganizowanie + zarobkowość + ciągłość

MAŁE PROGI (art. 5 PrPrzedsięb — działalność nierejestrowana):
  Osoba fizyczna nieprowadząca DG rejestrowanej, gdy przychód należny nie przekracza
  w żadnym kwartale 225 % minimalnego wynagrodzenia i w ostatnich 60 miesiącach nie wykonywała
  działalności gospodarczej → NIE jest przedsiębiorcą w rozumieniu ustawy

REGUŁA ORKA-REG-01: Definicja "przedsiębiorcy" różni się w:
  → Prawo przedsiębiorców: jak wyżej
  → KC art. 43¹: osoba fizyczna, osoba prawna i jednostka organizacyjna z art. 33¹ § 1,
    "prowadząca we własnym imieniu działalność gospodarczą lub zawodową"
  → RODO art. 4 pkt 18: osoba fizyczna lub prawna prowadząca działalność gospodarczą, niezależnie od formy prawnej, w tym
    spółki osobowe; "administrator" ≠ "przedsiębiorca"
  → KPC: brak własnej definicji; sprawy gospodarcze określa art. 458² (stosunki cywilne między przedsiębiorcami w zakresie
    ich działalności gospodarczej)
  ZAWSZE stosuj definicję z właściwego aktu!
```

### BAS-120 — Powierzenie cudzoziemcowi nielegalnego wykonywania pracy
```
⚠️ Pełna treść tego rekordu: → patrz CZĘŚĆ XVII, BAS-120, w pliku
  `prawo-polskie-v2/krajowe/shared/orka-bas-leksykon/czesc-07-priorytety-P2-bas-v18.md`
  (ustawa z 15.06.2012 r. — Dz.U. 2025 poz. 1567 t.j., ELI 2026-10-09; wersja zweryfikowana,
  bez błędnego odesłania do uchylonej ustawy o promocji zatrudnienia)
```

---

