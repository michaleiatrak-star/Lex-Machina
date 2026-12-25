# ORKA-BAS — część 7: priorytety P2 + brakujące z oryginału BAS v1.8

> Część leksykonu `shared/ORKA-BAS-LEKSYKON.md` (podział 2026-08-20,
> naprawa F-78 — plik źródłowy przekroczył 1900 linii). Metareguły
> wykładni i Quality Gate — zobacz plik nadrzędny (indeks). Ten plik
> ładowany WYŁĄCZNIE na żądanie konkretnej definicji przez indeks
> nadrzędny.

---

## CZĘŚĆ XX — PRIORYTETY P2 (z audytu archiwum v1.8)

### BAS-006 — Świadczenie towarzyszące (DR-10)
```
Weryfikacja: ustawa o świadczeniach opieki zdrowotnej finansowanych ze środków publicznych
  art. 5 pkt 38 (Dz.U. 2025 poz. 1461 t.j.)
→ Patrz BAS-005 powyżej (zintegrowano w jednym rekordzie)
```

### BAS-070 — Jednostka budżetowa i IGB (DR-06)
```
Weryfikacja: UFP art. 11–15 (**Dz.U. 2026 poz. 1447 t.j.** ✅ [VER] RZĄD 1 ELI 2026-11-11 (obwieszczenie 2.10.2026, stan na 27.09.2026; obejmuje m.in. 2025/1846, 2026/426, 635, 680, 912; poprzedni t.j. 2025 poz. 1483); poprzedni zapis `2024 poz. 1530` — wygaśnięcie aktu)

JEDNOSTKA BUDŻETOWA (art. 11 UFP):
  Jednostka SFP pokrywająca wydatki bezpośrednio z budżetu i odprowadzająca
  dochody do budżetu (bez zdolności do samofinansowania).
  Przykłady: ministerstwa, urzędy centralne, sądy, szkoły publiczne, szpitale
  publiczne (sp zoz) — NIE; ZUS — NIE (odrębna kategoria SFP, art. 9 pkt 8 UFP; funduszem celowym jest FUS)

INSTYTUCJA GOSPODARKI BUDŻETOWEJ (art. 23 UFP):
  Jednostka SFP prowadząca odpłatną działalność i pokrywająca koszty z
  uzyskiwanych przychodów; ma osobowość prawną. Zysk netto zasila fundusz zapasowy (art. 28 ust. 8).
  KPRM nie jest IGB — jest jednostką obsługującą Prezesa RM

REGUŁA: Jednostka budżetowa rozlicza się z budżetem, IGB pokrywa koszty i zobowiązania z uzyskiwanych przychodów;
  nie mają zdolności upadłościowej. Zobowiązania jednostki budżetowej obciążają SP lub JST;
  IGB jako osoba prawna pokrywa zobowiązania z własnych przychodów (art. 23 ust. 1 pkt 2).
```

### BAS-106 — Status gołębi: drób vs zwierzęta gospodarskie
```
Weryfikacja: MRiRW interp. nr 31430 (ORKA-REG-07)
  Interpelacja opisuje stan sprzed 18.03.2026 (dawna ustawa o zwalczaniu chorób zakaźnych zwierząt, Dz.U. 2023 poz. 1075,
  wymieniała gołębie w definicji drobiu; definicja uchylona)
Źródło: odpowiedź MRiRW na interpelację nr 31430 (orka2.sejm.gov.pl)
Reguła: ORKA-REG-07 (tożsamość biologiczna ≠ tożsamość prawna)

STAN OBECNY (rozp. (UE) 2016/429 + ustawa z 2025 r., Dz.U. 2025 poz. 1795):
  → gołębie na mięso, jaja lub inne produkty: „drób” (art. 4 pkt 9 rozp.)
  → gołębie wyścigowe, wystawowe, ozdobne: „ptaki żyjące w niewoli”, NIE drób (art. 4 pkt 10 rozp.)
  → Ustawa o identyfikacji i rejestracji zwierząt (Dz.U. 2026 poz. 591): „zakład drobiu” NIE obejmuje gołębi
    (zamknięta lista gatunków w art. 2 pkt 28)
  → Prawo łowieckie: gołąb hodowlany NIE jest zwierzyną

Praktyczne znaczenie: przy hodowli gołębi wyścigowych/ozdobnych różne
przepisy weterynaryjne, różne obowiązki rejestracyjne.
Reguła: zawsze wskazuj którą ustawę stosujemy i jaką definicję przyjmuje.
```

### BAS-122 — Żołnierz (DR-13)
```
Weryfikacja: ustawa o obronie Ojczyzny art. 2 pkt 39–40, art. 130 (Dz.U. 2026 poz. 1730 t.j. — weryfikuj)

DEFINICJA USTAWOWA:
  Żołnierz = osoba pełniąca czynną służbę wojskową (art. 2 pkt 39); żołnierz zawodowy = pełniący zawodową służbę
  wojskową (pkt 40)

CZYNNA SŁUŻBA WOJSKOWA (art. 130 ust. 1) to:
  → zasadnicza służba wojskowa
  → terytorialna służba wojskowa (WOT)
  → aktywna rezerwa — w dniach tej służby; pasywna rezerwa — ćwiczenia wojskowe
  → zawodowa służba wojskowa (stosunek służbowy powstaje przez powołanie na podstawie dobrowolnego zgłoszenia, nie umowę —
    art. 185 ust. 3)
  → służba w razie mobilizacji i w czasie wojny
  Rezerwista poza dniami służby lub ćwiczeń nie jest żołnierzem w rozumieniu ustawy

PRAWA PROCESOWE:
  → KPK art. 647: sądy wojskowe tylko w sprawach o przestępstwa wymienione w § 1 (m.in. część wojskowa KK, przeciwko innemu
    żołnierzowi, w związku ze służbą); bez terytorialnej służby pełnionej dyspozycyjnie; pozostałe — sądy powszechne
  → Prawa pracownicze: ustawa pragmatyczna MON (nie KP co do zasady)
  → Zwolnienie ze służby zawodowej: przypadki z art. 226 i n. ustawy; żołnierz może sam wypowiedzieć stosunek służbowy
    (art. 226 pkt 9)

WERYFIKUJ: ELI (RZĄD 1) → ustawa o obronie Ojczyzny — wielokrotnie nowelizowana
  web_search: "żołnierz definicja ustawa obrona ojczyzny 2025 2026 aktualny"
```

---


---

## CZĘŚĆ XVII — BRAKUJĄCE Z ORYGINAŁU BAS v1.8 — UZUPEŁNIENIE

### BAS-022 — Budżet JST
```
Weryfikacja: ustawa o finansach publicznych art. 211 (**Dz.U. 2026 poz. 1447 t.j.** ✅ [VER] RZĄD 1 ELI 2026-11-11 (obwieszczenie 2.10.2026, stan na 27.09.2026; obejmuje m.in. 2025/1846, 2026/426, 635, 680, 912))
Definicja: Roczny plan dochodów i wydatków oraz przychodów i rozchodów jednostki samorządu terytorialnego,
  uchwalany przez organ stanowiący JST (radę gminy/powiatu/sejmik województwa).
Podstawa: art. 211 ustawy o finansach publicznych (**Dz.U. 2026 poz. 1447 t.j.** ✅ [VER] RZĄD 1 ELI 2026-11-11 (obwieszczenie 2.10.2026, stan na 27.09.2026; obejmuje m.in. 2025/1846, 2026/426, 635, 680, 912))
Reguła: Budżet JST jest częścią uchwały budżetowej (art. 211 ust. 5 UFP), odrębnej od Wieloletniej
  Prognozy Finansowej (WPF); wartości w obu powinny być zgodne co najmniej w zakresie wyniku budżetu,
  przychodów i rozchodów oraz długu (art. 229 UFP); wydatki na przedsięwzięcia z WPF uchwała budżetowa określa
  w wysokości umożliwiającej ich terminowe zakończenie (art. 231 ust. 2).
```

### BAS-023 / BAS-096 — Dług Skarbu Państwa
```
Weryfikacja: ustawa o finansach publicznych art. 72 (**Dz.U. 2026 poz. 1447 t.j.** ✅ [VER] RZĄD 1 ELI 2026-11-11 (obwieszczenie 2.10.2026, stan na 27.09.2026; obejmuje m.in. 2025/1846, 2026/426, 635, 680, 912))
Definicja: Zobowiązania finansowe zaciągnięte bezpośrednio przez Skarb Państwa
  (nie tożsamy z Państwowym Długiem Publicznym — PDP obejmuje cały sektor finansów publ.)
Podstawa: art. 72 ustawy o finansach publicznych
Reguła: Dług SP < PDP (różnica: zobowiązania innych jednostek SFP niekonsolidowane ze SP)
```

### BAS-045 / BAS-055 — Państwowy fundusz celowy
```
Weryfikacja: ustawa o finansach publicznych art. 29 (**Dz.U. 2026 poz. 1447 t.j.** ✅ [VER] RZĄD 1 ELI 2026-11-11 (obwieszczenie 2.10.2026, stan na 27.09.2026; obejmuje m.in. 2025/1846, 2026/426, 635, 680, 912))
Definicja: Fundusz ustawowo wyodrębniony z budżetu państwa, posiadający plan finansowy
  i przeznaczony na realizację określonego zadania publicznego.
Podstawa: art. 29 ust. 1 ustawy o finansach publicznych
Przykłady: Fundusz Ubezpieczeń Społecznych (FUS), Fundusz Pracy, PFRON
Reguła: Fundusz celowy ≠ fundusz rezerwowy; ma własny plan finansowy, którego projekt
  przekazuje się Ministrowi Finansów (art. 29 ust. 9); nie ma osobowości prawnej (art. 29 ust. 2);
  wyjątek: PFRON jest państwowym funduszem celowym Z osobowością prawną (art. 45 ust. 1–2a ustawy o rehabilitacji,
  Dz.U. 2026 poz. 884)
```

### BAS-050 — Wieloletnia prognoza finansowa (WPF)
```
Weryfikacja: ustawa o finansach publicznych art. 226–232 (**Dz.U. 2026 poz. 1447 t.j.** ✅ [VER] RZĄD 1 ELI 2026-11-11 (obwieszczenie 2.10.2026, stan na 27.09.2026; obejmuje m.in. 2025/1846, 2026/426, 635, 680, 912))
Definicja: Instrument wieloletniego planowania finansowego JST,
  uchwalany na co najmniej 4 lata, obejmujący dochody, wydatki i zadania inwestycyjne.
Podstawa: art. 226–232 ustawy o finansach publicznych
Reguła: WPF i budżet JST powinny być zgodne co najmniej w zakresie wyniku budżetu, przychodów i rozchodów
  oraz długu (art. 229); wydatki na przedsięwzięcia z WPF ujmuje się w kwocie pozwalającej je terminowo zakończyć (art. 231 ust. 2). Zmian w WPF dokonuje zarząd JST, a zmiany limitów
  zobowiązań i kwot wydatków na przedsięwzięcia — organ stanowiący lub zarząd z jego upoważnienia (art. 232 ust. 1–2).
```

### BAS-053 — Funkcja państwa (budżet zadaniowy)
```
Weryfikacja: rozp. MF ws. budżetu zadaniowego + UFP art. 2 pkt 3 i art. 142 pkt 11
  (**Dz.U. 2026 poz. 1447 t.j.** ✅ [VER] RZĄD 1 ELI 2026-11-11 (obwieszczenie 2.10.2026, stan na 27.09.2026; obejmuje m.in. 2025/1846, 2026/426, 635, 680, 912))
Definicja: Najwyższy poziom w klasyfikacji zadaniowej budżetu — grupuje zadania
  według dziedzin aktywności państwa (np. "Bezpieczeństwo wewnętrzne i porządek publiczny").
Podstawa: rozporządzenie MF ws. szczegółowego sposobu, trybu i terminów
  opracowania materiałów do projektu ustawy budżetowej
Reguła: 22 funkcje państwa w budżecie zadaniowym → zadania → podzadania → działania.
```

### BAS-054 — Miernik realizacji zadania / działania
```
Weryfikacja: rozp. MF ws. szczegółowego sposobu budżetu zadaniowego
  (**Dz.U. 2026 poz. 1447 t.j.** ✅ [VER] RZĄD 1 ELI 2026-11-11 (obwieszczenie 2.10.2026, stan na 27.09.2026; obejmuje m.in. 2025/1846, 2026/426, 635, 680, 912) art. 2 pkt 3)
Definicja: Wskaźnik (wartościowy, ilościowy lub opisowy) służący do oceny stopnia realizacji celu określonego
  w budżecie zadaniowym (output, outcome lub result indicator).
Podstawa: rozporządzenie MF ws. budżetu zadaniowego
Reguła: Mierniki mają wartość bazową i docelową; są podstawą ewaluacji polityk
  publicznych; sądy administracyjne nie kontrolują ich "trafności" merytorycznej.
```

### BAS-059 — Klasyfikacja budżetowa
```
Weryfikacja: rozp. MF ws. szczegółowej klasyfikacji dochodów, wydatków
  (rozp. z 20.04.2026, Dz.U. 2026 poz. 582 — pierwszy raz do planowania budżetów na 2027 r., § 4; do sprawozdań
  z wykonania budżetów za 2026 r. — przepisy dotychczasowe, § 5: rozp. z 2.03.2010, Dz.U. 2010 poz. 207, t.j. 2022 poz. 513 ze zm.)
Definicja: System systematyzowania dochodów i wydatków budżetowych według działów,
  rozdziałów i paragrafów, określony rozporządzeniem ministra finansów.
Podstawa: rozporządzenie MF ws. szczegółowej klasyfikacji dochodów, wydatków,
  przychodów i rozchodów oraz środków pochodzących ze źródeł zagranicznych
Reguła: Klasyfikacja budżetowa jest wiążąca — przeniesienie wydatków między
  paragrafami: w budżecie państwa decyduje dysponent części w ramach części i działu (art. 171 UFP); w JST zarząd w ramach
  działu dla wydatków bieżących bez wynagrodzeń (art. 257 pkt 3), dalej idące zmiany — zarząd z upoważnienia albo organ
  stanowiący (art. 258).
```

### BAS-061 — Procedura nadmiernego deficytu (EDP)
```
Weryfikacja: TFUE art. 126 + rozp. 1467/97 (Pakt Stabilności i Wzrostu)
  web_search: "Polska procedura nadmiernego deficytu EDP 2025 2026 status"
Definicja: Procedura UE wobec państwa członkowskiego, które naruszyło kryteria
  fiskalne traktatu (deficyt > 3% PKB lub dług > 60% PKB).
Podstawa: art. 126 TFUE + rozporządzenie 1467/97 (Pakt Stabilności i Wzrostu)
Reguła: EDP → Komisja sporządza sprawozdanie i opinię → Rada na wniosek Komisji stwierdza nadmierny deficyt (art. 126
  ust. 6; samo przekroczenie progu nie wystarcza — wyjątki w ust. 2) i wydaje zalecenia (ust. 7) →
  sankcje finansowe możliwe przy niewykonaniu. Polska była objęta EDP 2009–2015 i została nią objęta
  ponownie w lipcu 2024 r.; po ocenie Komisji z 3.06.2026 procedura wobec Polski jest zawieszona (nie zakończona)
  ⚠️ Weryfikuj aktualny status: web_search "Polska procedura nadmiernego deficytu 2025 2026 EDP"
```

### BAS-071 — Instytucja gospodarki budżetowej (IGB)
```
Weryfikacja: ustawa o finansach publicznych art. 23–28 (**Dz.U. 2026 poz. 1447 t.j.** ✅ [VER] RZĄD 1 ELI 2026-11-11 (obwieszczenie 2.10.2026, stan na 27.09.2026; obejmuje m.in. 2025/1846, 2026/426, 635, 680, 912))
Definicja: Jednostka sektora finansów publicznych tworzona przez ministra lub organ
  kierujący jednostką nadrzędną, prowadząca odpłatną działalność i pokrywająca
  koszty z uzyskiwanych przychodów (może być dofinansowana z budżetu).
Podstawa: art. 23–28 ustawy o finansach publicznych
Reguła: IGB ≠ agencja wykonawcza (agencja ma własną ustawę; IGB tworzy minister lub Szef KPRM
  za zgodą RM albo organ z art. 139 ust. 2 UFP).
  IGB może udzielać zamówień publicznych i zawierać umowy cywilnoprawne.
```

### BAS-073 — Państwowa osoba prawna
```
Weryfikacja: ustawa o zasadach zarządzania mieniem państwowym art. 3 (Dz.U. 2026 poz. 373 t.j.) + UFP art. 9 pkt 14
  (Dz.U. 2026 poz. 1447 t.j.)
Definicja: Jednostka z osobowością prawną utworzona ustawą, na jej podstawie lub w jej wykonaniu dla realizacji zadań
  publicznych, której statut, nadwyżka i majątek po likwidacji pozostają w gestii Skarbu Państwa (art. 3 ust. 1 pkt 1),
  oraz podmioty wymienione w dalszych punktach, m.in. agencje wykonawcze, IGB, państwowe instytucje kultury.
  Finansowanie w przeważającej części ze środków publicznych NIE jest przesłanką.
Podstawa: art. 3 ustawy o zasadach zarządzania mieniem państwowym; agencje wykonawcze (PARP, ARiMR) w UFP to art. 9 pkt 5,
  nie pkt 14
Przykłady: Polska Agencja Rozwoju Przedsiębiorczości, Agencja Restrukturyzacji
  i Modernizacji Rolnictwa, NFOŚiGW (weryfikuj aktualną listę w art. 9 UFP)
```

### BAS-076 / BAS-040 — Subwencja ogólna JST
```
Weryfikacja: ustawa o dochodach JST (ustawa z 1.10.2024 — **t.j. Dz.U. 2026 poz. 1252** ✅ [VER] RZĄD 1 2026-11-14; stara ustawa z 2003 r. uchylona, jej ostatni t.j. `2024/356` ma status *uchylony* — nie podstawiać go jako aktualnego)
  web_search: "ustawa o dochodach jednostek samorządu terytorialnego 2025 t.j."
Definicja: Świadczenie publicznoprawne z budżetu państwa przekazywane JST
  bez obowiązku rozliczania konkretnego celu — JST swobodnie decyduje o przeznaczeniu.
Podstawa: ustawa o dochodach JST (ustawa z 1.10.2024 — **t.j. Dz.U. 2026 poz. 1252** ✅ [VER] RZĄD 1 2026-11-14; stara ustawa z 2003 r. uchylona, jej ostatni t.j. `2024/356` ma status *uchylony* — nie podstawiać go jako aktualnego)
Składowe: od 2025 r. brak podziału na części; subwencja wynika z potrzeb finansowych JST:
  wyrównawczych, oświatowych, rozwojowych, ekologicznych i uzupełniających (art. 23 i 31)
Reguła: Subwencja ogólna ≠ dotacja celowa (ta wymaga rozliczenia konkretnego celu
  i podlega zwrotowi przy niewykonaniu). Subwencja raz wypłacona — bez zwrotu.
```

### BAS-081–BAS-084 — Dochody własne JST (gmina/powiat/województwo)
```
Weryfikacja: ustawa o dochodach JST art. 4–10 (ustawa z 1.10.2024 — **t.j. Dz.U. 2026 poz. 1252** ✅ [VER] RZĄD 1 2026-11-14; stara ustawa z 2003 r. uchylona, jej ostatni t.j. `2024/356` ma status *uchylony* — nie podstawiać go jako aktualnego)
  web_search: "ustawa o dochodach JST 2025 aktualny tekst jednolity"
Definicja: Dochody należne JST na podstawie ustaw, pozostające w ich dyspozycji.
Podstawa: ustawa o dochodach JST art. 4–10
KATALOG (gmina): udziały w PIT/CIT, podatek od nieruchomości, podatek rolny,
  leśny, transportowy, karta podatkowa, opłaty lokalne, dochody z majątku
Reguła: Dochody własne + subwencja + dotacje celowe = trzy filary finansowania JST.
  Im wyższy udział dochodów własnych, tym większa samodzielność finansowa JST.
  Teza o NSA (gmina nie może zrzec się dochodów własnych z ustaw) — bez sygnatury, nie cytuj bez wyszukania orzeczenia.
```

### BAS-086 / BAS-087 — Dochody bieżące i majątkowe JST
```
Weryfikacja: ustawa o finansach publicznych art. 235–236 (**Dz.U. 2026 poz. 1447 t.j.** ✅ [VER] RZĄD 1 ELI 2026-11-11 (obwieszczenie 2.10.2026, stan na 27.09.2026; obejmuje m.in. 2025/1846, 2026/426, 635, 680, 912))
DOCHODY BIEŻĄCE: wszystkie dochody budżetowe niebędące majątkowymi (art. 235 ust. 2 UFP) — decyduje rodzaj dochodu, nie
  przeznaczenie; mogą finansować także wydatki majątkowe.
DOCHODY MAJĄTKOWE: ze sprzedaży majątku, przekształcenia prawa użytkowania
  wieczystego, dotacje na inwestycje; przeznaczane na wydatki majątkowe.
Reguła: planowane wydatki bieżące nie mogą przekraczać dochodów bieżących powiększonych
  o przychody z art. 217 ust. 2 pkt 5, 7 i 8 UFP (art. 242 ust. 1).
```

### BAS-090 — System dochodów JST
```
Weryfikacja: ustawa o dochodach JST (ustawa z 1.10.2024 — **t.j. Dz.U. 2026 poz. 1252** ✅ [VER] RZĄD 1 2026-11-14; stara ustawa z 2003 r. uchylona, jej ostatni t.j. `2024/356` ma status *uchylony* — nie podstawiać go jako aktualnego) — struktura trójfilarowa
Definicja: Trójfilarowy system finansowania JST oparty na:
  1. Dochodach własnych (podatki, udziały w PIT/CIT, opłaty)
  2. Subwencji ogólnej (bez wskazania celu)
  3. Dotacjach celowych (ze wskazaniem celu, rozliczane)
Reguła: Proporcje między filarami decydują o samodzielności finansowej JST —
  spory o poziom potrzeb oświatowych w subwencji ogólnej (od 2025 r. bez części oświatowej) są stałym przedmiotem interpelacji poselskich.
```

### BAS-092 — Jednostki sektora finansów publicznych (katalog)
```
Weryfikacja: ustawa o finansach publicznych art. 9 (**Dz.U. 2026 poz. 1447 t.j.** ✅ [VER] RZĄD 1 ELI 2026-11-11 (obwieszczenie 2.10.2026, stan na 27.09.2026; obejmuje m.in. 2025/1846, 2026/426, 635, 680, 912))
  ZWERYFIKOWANO — katalog zamknięty
Definicja: Katalog z art. 9 ustawy o finansach publicznych:
  organy władzy publicznej (Sejm, Senat, Prezydent, NSA, TK, NIK...),
  jednostki samorządu terytorialnego i ich związki, związki metropolitalne,
  jednostki budżetowe, samorządowe zakłady budżetowe,
  agencje wykonawcze i IGB,
  państwowe fundusze celowe,
  ZUS, KRUS i zarządzane przez nie fundusze,
  NFZ, samodzielne publiczne ZOZ,
  uczelnie publiczne, PAN i jej jednostki,
  państwowe i samorządowe instytucje kultury,
  inne państwowe lub samorządowe osoby prawne tworzone ustawą dla zadań publicznych (pkt 14, z wyłączeniami),
  Bankowy Fundusz Gwarancyjny
Reguła: Katalog ZAMKNIĘTY — podmiot spoza listy art. 9 UFP nie należy do SFP
  (np. spółki SP), ale stosuje UFP w zakresie, w jakim wykorzystuje środki publiczne lub nimi dysponuje (art. 4 ust. 1 pkt 2).
```

### BAS-097 / BAS-098 — Poręczenie i Gwarancja Skarbu Państwa
```
Weryfikacja: ustawa o poręczeniach i gwarancjach udzielanych przez SP
  (Dz.U. 2024 poz. 291 t.j. ze zm.; nowelizacje po t.j.: 2026/635, 2026/680 — ✅ [VER] RZĄD 1 2026-10-09 (ELI); było błędnie 2024 poz. 836 = rozporządzenie o likwidacji funduszy inwestycyjnych)
PORĘCZENIE SP (ustawa o poręczeniach i gwarancjach udzielanych przez SP):
  Zobowiązanie SP do spełnienia świadczenia pieniężnego w razie niewykonania
  go przez dłużnika głównego — akcesoryjne, wygasa z głównym zobowiązaniem.
GWARANCJA SP:
  Zobowiązanie SP niezależne od zobowiązania dłużnika głównego — nieakcesoryjne;
  SP płaci po ziszczeniu się warunków bez badania, czy dłużnik był zobowiązany.
Reguła: Gwarancja silniejsza niż poręczenie — beneficjent nie musi dowodzić
  winy dłużnika ani wyczerpania środków od dłużnika przed żądaniem od SP.
  Oba zobowiązania są terminowe i udzielane do kwoty z góry oznaczonej (art. 2b ust. 1).
Podstawa: ustawa o poręczeniach i gwarancjach udzielanych przez SP
  (Dz.U. 2024 poz. 291 t.j. ze zm.)
```

### BAS-110 — Absolwent centrum integracji społecznej (CIS)
```
Weryfikacja: ustawa z 13.06.2003 r. o zatrudnieniu socjalnym art. 2 pkt 1a
  (**Dz.U. 2025 poz. 1718 t.j.** ✅ [VER] RZĄD 1 2026-09-10n — weryfikuj aktualne Dz.U.)
  + nowelizacja z 13.01.2022 (Dz.U. 2022 poz. 218, Sejm IX kad.) — świadczenie integracyjne 120%, z mocą od 1.01.2022

Definicja ustawowa (art. 2 pkt 1a):
  "Absolwent CIS = osoba, która przez okres nie krótszy niż 6 miesięcy
  uczestniczyła w zajęciach w centrum integracji społecznej i otrzymała
  zaświadczenie (art. 13 ust. 5a); osoba ta jest absolwentem CIS przez okres
  6 miesięcy od dnia zakończenia zajęć."

Skutki prawne statusu absolwenta CIS:
  → Może być skierowana przez PUP do pracy u pracodawcy albo w Centrum (art. 16 ust. 1 pkt 1; o stażu przepis nie mówi)
  → Może założyć spółdzielnię socjalną z innymi absolwentami CIS/KIS
  → Po upływie 6 miesięcy — status absolwenta wygasa

Zmiana z 2022 r. (Dz.U. 2022 poz. 218, w mocy od 15.02.2022), m.in.:
  świadczenie integracyjne: 120% zasiłku dla bezrobotnych (było 100%)
  Skrócenie okresu zatrudnienia wspieranego: z 12 do 6 miesięcy
```

### BAS-113 — Płeć społeczno-kulturowa (gender)
```
Weryfikacja: Konwencja stambulska CETS 210 art. 3 lit. c (Dz.U. 2015 poz. 961)
  web_search: "płeć kulturowa gender definicja prawo polskie 2025 2026 Konwencja"
Status prawny w Polsce: brak definicji w ustawie; definicja legalna w ratyfikowanej Konwencji (art. 3 lit. c)

Pojęcie funkcjonuje wyłącznie w:
  → Konwencji stambulskiej (CETS 210) art. 3 lit. c — "społecznie skonstruowane role, zachowania, działania i atrybuty,
    które dane społeczeństwo uznaje za odpowiednie dla kobiet lub mężczyzn"
    ratyfikowanej przez Polskę (Dz.U. 2015 poz. 961)
  → Orzecznictwie ETPC (m.in. Fedotova p. Rosja)
  → Projekcie ustawy o związkach partnerskich (X kadencja — weryfikuj status)

Reguła: Do ostrożnego użycia wyłącznie w kontekście definicyjnym (Konwencja);
  pojęcie politycznie i prawnie kontrowersyjne w Polsce;
  web_search: "płeć społeczno-kulturowa Polska prawo konwencja stambulska 2025 2026"
```

### BAS-116 — Dzieło / utwór w regulacjach antykryzysowych (COVID-19)
```
Weryfikacja: MKiDN interp. nr 4610 (Sejm IX kad.) + ustawa o prawie autorskim art. 1
  (**Dz.U. 2025 poz. 24 t.j.** ✅ [VER] RZĄD 1 2026-09-10n — weryfikuj aktualne zmiany)
  Historyczne (tarcze COVID) — stosować tylko do stanów faktycznych 2020–2022
Źródło: interpelacja nr 4610 do Ministra Kultury (Sejm IX kadencja)
  dot. rekompensat dla twórców z "tarczy antykryzysowej"

Teza (odpowiedź MKiDN):
  Dla celów wsparcia antykryzysowego "dzieło/utwór" interpretowane szeroko —
  nie ogranicza się do dzieł spełniających przesłanki Prawa autorskiego art. 1.
  Twórca = osoba wykonująca wolny zawód twórczy (artysta, pisarz, muzyk)
  lub świadcząca usługi w obszarze kultury na podstawie umów cywilnoprawnych.

Reguła: Definicja na potrzeby tarczy ma charakter autonomiczny — nie przenosi się
  na kwalifikację praw autorskich (ORKA-META-01).
Weryfikuj: Dz.U. 2020 poz. 374 i kolejne zmiany tarcz antykryzysowych (historyczne)
```

### BAS-120 — Powierzenie cudzoziemcowi nielegalnego wykonywania pracy
```
Weryfikacja: ustawa z 15.06.2012 r. o skutkach powierzania wykonywania pracy
  cudzoziemcom przebywającym wbrew przepisom na terytorium RP
  (Dz.U. 2025 poz. 1567 t.j. ✅ [VER] RZĄD 1 2026-10-09 (ELI); było błędnie 2024 poz. 1543 = rozporządzenie MZ o AOS)

  + ustawa o warunkach dopuszczalności powierzania pracy cudzoziemcom art. 2 pkt 2 (Dz.U. 2026 poz. 1603) — to ona definiuje
  nielegalne powierzenie pracy; ustawa z 2012 r. dotyczy tylko cudzoziemców bez ważnego dokumentu pobytowego

Definicja: Powierzenie cudzoziemcowi wykonywania pracy bez wymaganego:
  a) tytułu pobytowego uprawniającego do wykonywania pracy, LUB
  b) zezwolenia na pracę / oświadczenia o powierzeniu pracy (gdy są wymagane), LUB
  c) przy pracy niezgodnej z warunkami zezwolenia lub oświadczenia, także zezwolenia na pobyt czasowy (chyba że przepis dopuszcza zmianę), LUB
  d) bez zawarcia umowy w formie PISEMNEJ (wyjątek: funkcje z art. 6 ust. 1 pkt 2, np. członek zarządu, prokurent)

Sankcje dla pracodawcy:
  → Grzywna od 3 000 zł do 50 000 zł, nie mniej niż 3 000 zł za KAŻDEGO cudzoziemca (art. 84 ust. 1 i 13 ustawy o warunkach dopuszczalności powierzania
    pracy cudzoziemcom, Dz.U. 2026 poz. 1603); przestępstwa: art. 9 i nast. ustawy z 15.06.2012 r.
  → Wykluczenie z zamówień publicznych po prawomocnym skazaniu za przestępstwo z art. 9 lub 10 ustawy z 2012 r.
    (art. 108 ust. 1 pkt 1 lit. f i h oraz pkt 2 PZP)
  → Po skazaniu za te przestępstwa sąd MOŻE orzec zakaz dostępu do środków z art. 5 ust. 3 pkt 1 i 4 UFP (1–5 lat) i zwrot równowartości
    środków z 12 miesięcy przed wyrokiem (art. 12 ustawy z 2012 r.)
  → Solidarnie za zaległe wynagrodzenie odpowiadają główny wykonawca i pośredniczący podwykonawcy, jeżeli wiedzieli
    o powierzeniu pracy cudzoziemcowi bez dokumentu pobytowego, a podmiot powierzający jest niewypłacalny, egzekucja przeciw niemu
    jest bezskuteczna lub przemawia za tym szczególnie ważny interes cudzoziemca; zwalnia należyta staranność z art. 6 ust. 2
    (art. 7 ustawy z 2012 r.)
  → Wykonawca, którego podwykonawca powierzył pracę, odpowiada BEZ przesłanki wiedzy: gdy podwykonawca jest niewypłacalny,
    egzekucja jest bezskuteczna lub przemawia za tym szczególnie ważny interes cudzoziemca; zwalnia należyta staranność (art. 6)

Reguła: "Nielegalna praca" cudzoziemca ≠ "nielegalne zatrudnienie" z BAS-002
  (to drugie: art. 2 pkt 14 ustawy o rynku pracy i służbach zatrudnienia — brak pisemnego potwierdzenia umowy lub zgłoszenia do ZUS).
  Dwie odrębne podstawy prawne; wobec cudzoziemca brak umowy pisemnej narusza też ustawę z 20.03.2025 r. o powierzaniu pracy (lit. d wyżej).
```

### BAS-125 — CRU JSFP — Centralny Rejestr Umów
```
⚠️ OBOWIĄZUJE dla umów zawartych od 01.07.2026; obowiązek spoczywa na KIEROWNIKU jednostki (art. 34a ust. 1 UFP)
Weryfikacja: art. 34a UFP (Dz.U. 2025 poz. 1844 nowelizacja) + rozp. MF Dz.U. 2026 poz. 440

DEFINICJA OBOWIĄZKU:
  Każda JSFP (art. 9 UFP) ma OBOWIĄZEK udostępnić w CRU informacje o umowach
  stanowiących "zamówienie" w rozumieniu PZP art. 7 pkt 32:
  = umowa odpłatna między JSFP (zamawiający) a wykonawcą,
    której przedmiotem jest nabycie dostaw, usług lub robót budowlanych.

KLUCZOWE PARAMETRY:
  → Brak progu kwotowego, ale tylko umowy w formie pisemnej, dokumentowej, elektronicznej
    albo innej szczególnej; wyłączenia: art. 34a ust. 5
  → Start obowiązku raportowania: 01.07.2026 (dla umów zawartych od tej daty)
  → Termin na wpis i aktualizację: bez zbędnej zwłoki, najpóźniej 30 dni od zawarcia umowy lub zmiany informacji o niej
    (art. 34a ust. 10; bez dni awarii systemu)
  → Usunięcie z CRU: 5 lat od końca roku, w którym umowa przestała obowiązywać
  → Spółki handlowe SP: NIE podlegają (nie są JSFP z art. 9 UFP)
  → Konta w systemie: od 01.04.2026 (wnioski kierownicy JSFP)

ZARZĄDZANIE: Minister Finansów odpowiada za system teleinformatyczny

REGUŁA: CRU JSFP ≠ BIP — to odrębny rejestr centralny; ujawnienie umowy
  w CRU nie zwalnia z obowiązków BIP i UDIP (kumulacja obowiązków).
  web_search: "CRU JSFP centralny rejestr umów 2026 wdrożenie"
```

---

