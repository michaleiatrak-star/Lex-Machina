# mod-VAT-klasyfikacja-produktow-baza-niejednoznacznosci

**Akt:** VAT (ustawa o podatku od towarów i usług) — t.j. Dz.U. 2026 poz. 1263 (zm. po t.j.: 2026/1446 od 2026-11-18 — art. 2, 33, 33a, 33b, 41 (art. 34, 52, 138i od 2026-11-04, art. 7 noweli); 2026/1556 od 2026-12-10 — art. 43; 2026/1270 od 2026-12-01 — art. 41 ust. 14i; 2026/1745 [OD 2026-12-31: 2026/1745] — art. 106nd ust. 2 pkt 8, 106nh ust. 4, 145e ust. 1 (do 2030-06-30); 2026/1270 [OD 2027-01-01: 2026/1270] — art. 12, 13, 14, 15, 15a, 17, 19a, 22, 29a, 33, 33a, 37, 41 ust. 1, 43, 45, 83, 88, 89a, 96, 96b, 99, 103, 105a, 106b, 108c, 109, 111, 112c, 113, 113a, 117, 120, 128 ust. 3, 130 ust. 1, 138k–138za (dodane, rozdział 11 w dziale XII), 145a ust. 10a, 11, 145e, załącznik nr 3, 15, 16–17 (dodane); 2026/1270 [OD 2027-07-01: 2026/1270] — art. 145a ust. 5; 2026/1270 [OD 2028-01-01: 2026/1270] — art. 111b; 2026/1270 [OD 2028-07-01: 2026/1270] — art. 2, 128 ust. 3a, 130 ust. 5; 2026/1509 [OD 2027-01-01: 2026/1509] — art. 2, 7a, 19a, 21, 22a, 28k, 132, 138b, 138e, 145o (dodany); 2026/1509 [OD 2028-07-01: 2026/1509] — art. 13a–13l (rozdz. 3a i 3b uchylone), 97, 100, 109; przyszłe ujęte w t.j.: 2026/507 [OD 2028-11-01: 2026/507] — art. 96 ust. 3e (dodany), art. 96 ust. 3f (dodany), art. 96 ust. 8a część wspólna; 2023/1598 [OD 2027-01-01: 2023/1598] — art. 111 ust. 3a pkt 1).
**Akt:** UKAS (ustawa o Krajowej Administracji Skarbowej) — t.j. Dz.U. 2026 poz. 1492 (zm. po t.j.: 2026/1669 od 2026-12-26 — art. 48, 48b; 2026/1542 [OD 2027-01-01: 2026/1542] — art. 2, 14; 2026/1509 [OD 2029-07-01: 2026/1509] — art. 62, 84; przyszłe ujęte w t.j.: 2026/1098 [OD 2027-01-01: 2026/1098] — art. 35b ust. 6 pkt 5, art. 35b ust. 6 pkt 6–8 (dodane), art. 35ca–35cc (dodane)).
**Akt:** UWT (ustawa o wychowaniu w trzeźwości i przeciwdziałaniu alkoholizmowi) — t.j. Dz.U. 2023 poz. 2151 (zm. po t.j.: 2026/875 [OD 2027-01-01: 2026/875] — art. 18; 2026/1703 [OD 2027-06-01: 2026/1703] — art. 2¹, 9², 9³, 9⁶, 9⁷, 12, 13, 13¹, 13¹ᵃ, 13¹ᵇ, 13², 13³, 14, 14¹, 15, 21, 45², 45⁴, 45⁵, 46 (art. 13 ust. 1d — po upływie 18 mies., art. 13 ust. 1c i 45⁵ pkt 2 — po upływie 24 mies. od ogłoszenia 2026-12-15, art. 9 noweli); 2026/1703 [OD 2028-01-01: 2026/1703] — art. 11¹).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-29 (nowelizacje po t.j. — W-2/W-4–W-6: 2026/1669 w mocy od 2026-12-26; wcześniej 2026-12-22: W-1: terminy, progi i kwoty porównane z t.j. 2026-11-14; W-2/W-4–W-6: nowelizacje po t.j. i ich przepisy przejściowe — 2026-12-16).
**Stan prawny na dzień:** 2026-12-29 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Wersja:** 1.0 | **Dodano:** 2026-07-19
**Rola w systemie:** odpowiedź na pytanie użytkownika o zależność stawki
VAT od klasyfikacji tego SAMEGO fizycznie produktu (przykład: rękawice
nitrylowe robocze vs medyczne) — z budową bazy analogicznych przypadków.

> ⛔ HARDGATE — stawki VAT i przypisania PKWiU/CN bywają zmieniane
> rozporządzeniami i WIS — zweryfikuj AKTUALNY stan na ISAP/w bazie WIS
> (podatki.gov.pl) PRZED zastosowaniem w konkretnej sprawie. Ceny/kody w
> tym module to ilustracja MECHANIZMU, nie gwarancja aktualności.

---

## 0. ⭐ KOREKTA TERMINOLOGICZNA — PKD to NIE jest kod decydujący o stawce VAT

**Ważne rozróżnienie na wstępie:** stawka VAT na TOWAR nigdy nie zależy
od kodu **PKD** (Polska Klasyfikacja Działalności — klasyfikuje RODZAJ
DZIAŁALNOŚCI GOSPODARCZEJ podatnika, np. "47.19.Z — pozostała sprzedaż
detaliczna"). PKD to kategoria REJESTROWA/statystyczna dotycząca FIRMY,
nie towaru. Stawkę VAT na KONKRETNY TOWAR determinują:
```
□ CN (Nomenklatura Scalona, Combined Nomenclature) — dla TOWARÓW:
  załączniki nr 3 i 10 do ustawy VAT wskazują towary kodami CN (art. 5a)
□ PKWiU (Polska Klasyfikacja Wyrobów i Usług) — dla USŁUG w tych
  załącznikach i w art. 41 ust. 12f (PKWiU 56 — wyżywienie)
□ STATUS PRAWNY towaru wynikający z ODRĘBNYCH przepisów (np. "wyrób
  medyczny" w rozumieniu rozporządzenia MDR/ustawy o wyrobach
  medycznych) — TEN status, NIE sam kod PKWiU/CN, jest w wielu
  przypadkach OSTATECZNYM przesądzającym czynnikiem
```
Jeśli w pytaniu chodziło o PKD — to prawdopodobnie POMYŁKA terminologiczna
(częsta w praktyce nieprawniczej); mechanizm opisany w tym module
dotyczy PKWiU/CN/statusu prawnego towaru, NIE kodu działalności podatnika.

---

## 1. ⭐⭐ MECHANIZM OGÓLNY — DLACZEGO TEN SAM FIZYCZNY TOWAR MA RÓŻNĄ STAWKĘ

```
KLUCZOWA ZASADA: o stawce VAT decyduje CO DO ZASADY klasyfikacja
PKWiU/CN towaru ORAZ — dla wielu pozycji załącznika nr 3 do ustawy VAT
(stawka 8%) — DODATKOWO status PRAWNY towaru wynikający z przepisów
SPOZA prawa podatkowego (np. czy towar jest "wyrobem medycznym
dopuszczonym do obrotu" wg rozporządzenia MDR)

MECHANIZM "TEGO SAMEGO TOWARU O DWÓCH STAWKACH":
  1. Producent/importer wytwarza IDENTYCZNY fizycznie produkt (np.
     rękawiczkę nitrylową) w DWÓCH liniach dystrybucji
  2. JEDNA linia jest CERTYFIKOWANA jako wyrób medyczny (oznakowanie CE
     zgodne z MDR, deklaracja zgodności, dopuszczenie do obrotu jako
     wyrób medyczny) → kwalifikuje się do poz. 13 załącznika nr 3
     ustawy VAT → STAWKA 8%
  3. DRUGA linia (fizycznie MOŻE być IDENTYCZNA lub niemal identyczna)
     NIE POSIADA takiej certyfikacji, sprzedawana jest jako zwykły
     środek ochrony osobistej/artykuł BHP → klasyfikacja PKWiU 22.19.60
     (CN 4015 19 00, z WYRAŹNYM wyłączeniem zastosowań medycznych w
     opisie pozycji celnej) → STAWKA 23%
  4. ⭐ PUNKT SPORNY: sprzedawca CZĘSTO fizycznie DYSPONUJE TYLKO JEDNĄ
     partią towaru (np. zakupioną jako "wyrób medyczny" ze stawką 8% od
     dostawcy), ale SPRZEDAJE ją odbiorcom, którzy będą jej używać do
     CELÓW INNYCH niż medyczne (np. hurtownia BHP, przemysł spożywczy,
     motoryzacja, kosmetyka) — RODZI TO PYTANIE, którą stawkę
     zastosować PRZY DALSZEJ SPRZEDAŻY

ROZSTRZYGNIĘCIE tego punktu spornego: poz. 13 zał. nr 3 wiąże 8% ze
  STATUSEM towaru (wyrób medyczny, wyposażenie albo wyrób do diagnostyki
  in vitro w rozumieniu rozp. 2017/745 i 2017/746, dopuszczony do obrotu
  w RP), nie z tym, kto kupuje i do czego użyje:
  □ Przeznaczenie medyczne określa PRODUCENT (etykieta, instrukcja,
    deklaracja zgodności), nie nabywca
  □ Rękawice o podwójnym statusie (wyrób medyczny + środek ochrony, także
    „do ogólnych zastosowań”) → 8% (WIS 0115-KDST2-1.440.280.2021.9.MR)
  □ Brak statusu wyrobu medycznego albo wyrób niezgodny z MDR, który nie
    może być w obrocie (WIS w sekcji 2.1) → 23%
  ⚠️ Źródła wtórne z sekcji 5 (bez sygnatur) podają 23% przy sprzedaży do
  celów niemedycznych — przy sprzedaży MIESZANEJ zabezpiecz się własną WIS
```

### ⚠️ Ryzyko podatkowe przy błędnej klasyfikacji

Jeśli podmiot stosuje stawkę 8% dla towaru, który W RZECZYWISTOŚCI nie
spełnia warunków (np. nie jest faktycznie wyrobem medycznym w obrocie,
lub certyfikat okazał się wadliwy — patrz przykład WIS niżej, gdzie
kontrola dokumentacji MDR wykazała "krytyczne niezgodności" mimo
wcześniejszej deklaracji zgodności) — powstaje ZALEGŁOŚĆ PODATKOWA w
wysokości RÓŻNICY między stawką 23% a zastosowaną stawką obniżoną, plus
odsetki za zwłokę.

---

## 2. ⭐⭐⭐ BAZA PRZYPADKÓW — PRODUKTY O NIEJEDNOZNACZNEJ KLASYFIKACJI VAT

### 2.1. Rękawice jednorazowe (nitrylowe/lateksowe/winylowe)

```
STATUS "WYRÓB MEDYCZNY" (rękawice DIAGNOSTYCZNE/chirurgiczne,
  oznakowanie CE wg MDR, wpis do rejestru, dopuszczone do obrotu jako
  wyrób medyczny) → poz. 13 zał. nr 3 ustawy VAT → STAWKA 8%
STATUS "ZWYKŁY ŚRODEK OCHRONY/BHP" (rękawice ROBOCZE, bez certyfikacji
  medycznej) → PKWiU 22.19.60.0, CN 4015 19 00 (WPROST wyłączający
  zastosowania medyczne/chirurgiczne/dentystyczne/weterynaryjne z tej
  pozycji celnej) → STAWKA 23%
⭐ TA SAMA fizycznie rękawica (skład, grubość, właściwości barierowe)
  MOŻE być sprzedawana w OBU kanałach — decyduje STATUS wyrobu i przeznaczenie
  określone przez PRODUCENTA, nie inherentne właściwości fizyczne
DOWÓD PRAKTYCZNY (WIS 0115-KDST2-2.440.170.2021.30.BM): rękawiczki
  nitrylowe sklasyfikowane pod CN dział 40 (nie jako wyrób medyczny) —
  STAWKA 23% — mimo deklarowanego statusu wyrobu medycznego klasy I,
  bo kontrola Prezesa URPL wykazała KRYTYCZNE NIEZGODNOŚCI w
  dokumentacji systemu zarządzania jakością/ryzykiem
REKOMENDACJA: przy zakupie hurtowym rękawic ZAWSZE żądać (a) dowodu
  certyfikacji CE/MDR jeśli sprzedaż ma być ze stawką 8%, (b)
  jednoznacznej informacji o KODZIE CN dostawcy, (c) rozważyć
  wystąpienie o własną WIS przy wątpliwościach — zwłaszcza przy
  sprzedaży MIESZANEJ (część odbiorców medycznych, część nie)
```

### 2.2. Maseczki ochronne/medyczne

```
STATUS "WYRÓB MEDYCZNY" (maseczki chirurgiczne z certyfikacją
  medyczną, dopuszczone do obrotu w RP) → STAWKA 8% (poz. 13 zał. nr 3,
  bez względu na CN)
STATUS "ZWYKŁA MASECZKA OCHRONNA" (bez certyfikacji medycznej, np.
  maseczki tekstylne/higieniczne powszechnego użytku) → STAWKA
  PODSTAWOWA 23%
⚠️ Odnotowany w praktyce PROBLEM z okresu pandemii: część podmiotów
  STOSOWAŁA stawkę obniżoną dla maseczek NIEBĘDĄCYCH faktycznie
  wyrobem medycznym — organy podatkowe kwestionowały to jako ZANIŻENIE
  podatku należnego z odpowiednimi konsekwencjami (dopłata różnicy +
  odsetki)
```

### 2.3. Płyny dezynfekujące

```
STATUS "PRODUKT BIOBÓJCZY zarejestrowany" (wpisany do rejestru
  produktów biobójczych, z odpowiednim pozwoleniem) → 8% TYLKO,
  gdy środek jest bakterio-, grzybo- ORAZ wirusobójczy i ma zastosowanie
  WYŁĄCZNIE w ochronie zdrowia (poz. 15 zał. nr 3; od 1.01.2027 nowe
  brzmienie — także produkty wg rozp. (UE) 528/2012, Dz.U. 2026 poz. 1270)
STATUS "ZWYKŁY KOSMETYK/środek czyszczący" (bez rejestracji jako
  produkt biobójczy — np. zwykły żel do rąk bez odpowiedniego
  pozwolenia) → STAWKA PODSTAWOWA 23%
⭐ TEN SAM skład chemiczny (np. 70% alkoholu) MOŻE trafić do obu
  kategorii — decydują rejestracja ORAZ zastosowanie wyłącznie w ochronie
  zdrowia, nie sam skład
```

### 2.4. Podkłady chłonne/higieniczne jednorazowe

```
STATUS "WYRÓB MEDYCZNY" (przeznaczenie określone przez producenta, zgodny
  z MDR, dopuszczony do obrotu w RP) → 8% (poz. 13 zał. nr 3), także gdy
  kupuje klinika weterynaryjna — decyduje status, nie nabywca (sekcja 1)
BEZ TEGO STATUSU (podkłady do łóżka, maty dla zwierząt) → STAWKA
  PODSTAWOWA 23% (z superchłonnym polimerem: CN 3924 90 00) — NIE 5%
  z poz. 21 zał. nr 10 (CN 9619 — podpaski, pieluchy): Dyrektor KIS zmienił
  taką WIS z 5% na 23% decyzją z 10.02.2022 (0110-KSI1-2.442.12.2021.5.WK),
  a decyzją z 23.06.2025 (0110-KSI1-2.442.2.2025.4.AD) — klasyfikację z CN 48
  na CN 39, stawka nadal 23%
```

### 2.5. Inne kategorie z tym samym mechanizmem — ✅ ZWERYFIKOWANE 2026-08-19
(F-35) — JEDEN uniwersalny mechanizm rozstrzyga wszystkie poniższe

⭐⭐⭐ **KLUCZOWE USTALENIE:** wszystkie 5 kategorii niżej podlegają
DOKŁADNIE tej samej regule z **poz. 13 załącznika nr 3 do ustawy o VAT**
— stawka **8% BEZ WZGLĘDU NA CN**, jeśli przedmiot jest wyrobem medycznym,
jego wyposażeniem, systemem lub zestawem zabiegowym w rozumieniu rozp. (UE)
2017/745 (MDR) albo wyrobem do diagnostyki in vitro lub jego wyposażeniem
w rozumieniu rozp. 2017/746, dopuszczonym do obrotu na terytorium RP. Wyroby
z okresu przejściowego: art. 145c ustawy o VAT w zw. z art. 120 ust. 4 MDR
i art. 110 ust. 4 rozp. 2017/746 (art. 97 MDR to nie przepis przejściowy, lecz
środki organu przy innej niezgodności wyrobu). **PKWiU/CN samo w sobie NIE decyduje** —
decyduje WYŁĄCZNIE status certyfikacyjny/rejestracyjny jako wyrób
medyczny. Ten sam fizyczny przedmiot bez takiej certyfikacji (wersja
przemysłowa/kuchenna/hobbystyczna/"wellness") → **23%**, standardowa
stawka. Potwierdzone: stawkivat.pl (interpretacja MF), ewaflor.pl, kis.gov.pl
(oficjalny dokument KIS o WIS dla wyrobów medycznych), log24.pl, rp.pl.

```
□ Termometry — medyczne (certyfikowane wg MDR, dopuszczone do obrotu) →
  8% | przemysłowe/kuchenne (brak certyfikacji MDR) → 23%
□ Okulary/gogle ochronne — laboratoryjne/medyczne (jeśli certyfikowane
  jako wyrób medyczny — rzadziej niż inne pozycje, zwykle to ŚOI wg
  odrębnego reżimu, nie MDR) → status DO WERYFIKACJI PRZY KONKRETNYM
  PRODUKCIE, nie wszystkie okulary ochronne są "wyrobem medycznym" nawet
  w kontekście medycznym | przemysłowe BHP → 23% zawsze
□ Fartuchy jednorazowe — medyczne/chirurgiczne (certyfikowane MDR) → 8%
  | gastronomiczne/przemysłowe (brak certyfikacji) → 23%
□ Strzykawki/igły — ✅ WPROST POTWIERDZONE (stawkivat.pl, interpretacja
  indywidualna): strzykawki/filtry do strzykawek jako wyrób medyczny wg
  poz. 13 zał. nr 3 (obecna numeracja) → 8% | do zastosowań przemysłowych/
  hobbystycznych (brak certyfikacji medycznej) → 23%
□ Sprzęt do pomiaru ciśnienia/glukometry — medyczne (certyfikowane MDR)
  → 8% | urządzenia "wellness"/fitness (BRAK certyfikacji jako wyrób
  medyczny, mimo mierzenia tych samych parametrów) → 23% — rozróżnienie
  formalne: wyrób medyczny podlega MDR i ma deklarację zgodności/
  oznakowanie CE jako wyrób medyczny, urządzenie "wellness" — nie, mimo
  identycznej funkcji technicznej
```

⭐⭐ **WAŻNA DODATKOWA PUŁAPKA (potwierdzona, rp.pl, stanowisko MF/wiceministra
zdrowia):** przy sprzedaży wyrobu medycznego WRAZ z osprzętem
towarzyszącym (np. tomograf + komputer/monitor/drukarka do jego obsługi)
— **8% obejmuje wyrób medyczny i jego WYPOSAŻENIE w rozumieniu MDR
(przeznaczone przez producenta do używania z wyrobem; poz. 13 zał. nr 3)**;
towarzyszący sprzęt ogólnego użytku, niebędący takim wyposażeniem,
elektroniczny (komputery, monitory) musi być **opodatkowany ODRĘBNIE
stawką 23%**, nawet jeśli jest technicznie niezbędny do działania
urządzenia medycznego i sprzedawany w jednym zestawie — MF stoi na
stanowisku RESTRYKCYJNYM (wbrew wcześniejszemu stanowisku wiceministra
zdrowia o "jednolitym świadczeniu") — **traktować jako sporne, ale
praktyka fiskusa RESTRYKCYJNA jest dominująca i bezpieczniejsza do
przyjęcia przy doradzaniu**.

### 2.6. ⭐⭐⭐ GASTRONOMIA/CATERING — USŁUGA vs TOWAR (dodano 2026-08-12,
na żądanie użytkownika — JEDEN z NAJCZĘŚCIEJ spornych obszarów VAT
w Polsce, dotąd CAŁKOWICIE nieobecny w tej bazie przypadków)

```
⭐⭐ MECHANIZM: TA SAMA fizycznie kanapka SPRZEDANA na miejscu, na
  wynos i W cateringu MOŻE podlegać TRZEM różnym stawkom — DECYDUJE
  NIE sam produkt, LECZ FORMA sprzedaży i TOWARZYSZĄCE jej usługi

⭐⭐⭐ KLUCZOWE KRYTERIUM (TSUE C-703/19, potwierdzone przez polskie
  WSA — "sprawa food court"): DLA kwalifikacji jako "usługa
  restauracyjna/cateringowa" (8%) NIE MA znaczenia SAM SPOSÓB
  przygotowania POSIŁKU (podgrzanie, wymieszanie) — DECYDUJE, CZY
  dostawie ŻYWNOŚCI TOWARZYSZĄ usługi WSPOMAGAJĄCE O CHARAKTERZE
  PRZEWAŻAJĄCYM (obsługa kelnerska, nakrycie stołu, umożliwienie
  NATYCHMIASTOWEJ konsumpcji NA miejscu) — ⭐ PKWiU SAMO w sobie NIE
  ma decydującego ZNACZENIA dla tej kwalifikacji wg TSUE — JEŚLI
  klient DECYDUJE się NIE skorzystać Z oferowanych zasobów
  (stolik/sztućce) i ZABIERA jedzenie NA WYNOS — brak jest USŁUGI
  wspomagającej, NIEZALEŻNIE od TEGO, że przedsiębiorca TE zasoby
  OFERUJE
  → ⭐ C-703/19 pkt 62: SAMO istnienie STOLIKÓW i SZTUĆCÓW w LOKALU NIE
    przesądza o usłudze restauracyjnej — liczy się FAKTYCZNE skorzystanie
    (C-497/21 dotyczy azylu, nie VAT — nie powołuj)
  → W prawie polskim stawka 8% dla PKWiU 56 wynika z art. 41 ust. 12f
    ustawy i obejmuje dostawę towarów ORAZ usługi z tego grupowania

⭐⭐⭐ ORIENTACYJNA MAPA STAWEK (2026, ⚠️ WERYFIKUJ aktualne
  rozporządzenie — temat DYNAMICZNY):
  → 8% — POSIŁKI/dania PRZYGOTOWANE w LOKALU, serwowane NA miejscu
    LUB na WYNOS (Z obsługą, W opakowaniu jednorazowym GORĄCE) —
    PKWiU 56 "usługi związane Z wyżywieniem"
  → 5% — GOTOWE produkty PAKOWANE, przeznaczone DO sprzedaży NA
    wynos I spożycia POZA lokalem, BEZ dodatkowej usługi (np.
    SCHŁODZONE/mrożone dania GOTOWE — TRAKTOWANE jako "DOSTAWA
    towaru")
  → 23% — wyłączenia z art. 41 ust. 12f: NAPOJE niewymienione w zał. nr 3
    lub 10 (kawa, HERBATA, woda butelkowana, napoje GAZOWANE, alkohol),
    towary NIEPRZETWORZONE przez podatnika spoza tych załączników oraz
    posiłki z kawiorem, homarem, ośmiornicą i innymi towarami wyłączonymi
    z poz. 2 i 11 zał. nr 10. NIE 23%: napoje z zał. nr 10 poz. 17 (min. 20%
    soku, część mlecznych i roślinnych) i soki — ⭐ PRAKTYKA (bez podstawy
    wprost w ustawie, zabezpiecz WIS): JEŚLI napój
    STANOWI integralną CZĘŚĆ zestawu (np. śniadaniowego Z kanapką) —
    CAŁY zestaw OPODATKOWANY jest STAWKĄ 8% (NIE rozbija SIĘ
    sztucznie na osobne stawki W ramach jednego, ZŁOŻONEGO
    świadczenia)

⭐⭐⭐ ŚWIEŻY, KONKRETNY PRZYPADEK — "DIETA PUDEŁKOWA" (wyrok NSA z
  12.06.2026, I FSK 1561/25; fragment uzasadnienia cytuje WIS
  0111-KDSB1-1.440.117.2026.7.JJ, EUREKA, 2026-12-23): SPÓR o TO, czy CATERING dietetyczny (gotowe posiłki
  dostarczane CODZIENNIE, dostosowane DO indywidualnego
  zapotrzebowania) to USŁUGA (8%) czy DOSTAWA towaru (5%,
  potencjalnie KORZYSTNIEJSZA dla podatnika) — ⭐⭐ NSA POTWIERDZIŁ:
  8% (PKWiU 56), NIE 5% — WIS powołująca ten wyrok traktuje zestaw nadal
  jako TOWAR sklasyfikowany w PKWiU 56, co stawki nie zmienia — mimo że danie
  JEST już PRAKTYCZNIE gotowe DO spożycia (WYMAGA tylko podgrzania
  LUB wymieszania) — UZASADNIENIE: dostawie TOWARZYSZY usługa
  polegająca NA opracowaniu ZBILANSOWANEJ diety, przygotowaniu
  posiłków NA zamówienie I codziennej DOSTAWIE — TO świadczenie
  KOMPLEKSOWE, charakterystyczne DLA placówek gastronomicznych —
  ⭐ NSA WPROST odrzucił argument, że "rekomendowane WYMIESZANIE czy
  PODGRZANIE" oznacza, iż danie NIE jest jeszcze "GOTOWE" — PRAKTYCZNA
  REKOMENDACJA dla podatników Z branży CATERINGU dietetycznego:
  stosować 8% DO wszystkich świadczeń, ZWERYFIKOWAĆ dotychczasowe
  rozliczenia (JEŚLI stosowano 5% — RYZYKO kontroli), NIE składać
  korekt ZMIERZAJĄCYCH do obniżenia stawki

⭐ ZAPOWIADANA ZMIANA (od 1.07.2026: napoje ENERGETYCZNE i bezalkoholowe
  ODPOWIEDNIKI piw/win/cydrów do stawki 23%) — BRAK jej w poz. 17 zał.
  nr 10 w t.j. Dz.U. 2026 poz. 1263: nadal liczy się skład (min. 20% soku
  → 5%, inaczej 23%)

⭐ NARZĘDZIE OCHRONNE: WIĄŻĄCA INFORMACJA STAWKOWA (WIS) — wiąże organy
  wobec podmiotu, dla którego ją wydano, przez 5 lat (art. 42c ust. 1, 42ha);
  innym daje ochronę tylko w granicach art. 42c ust. 3 —
  REKOMENDOWANE dla kluczowych POZYCJI menu W lokalach o WYSOKIM
  wolumenie sprzedaży

Potwierdzone w 8+ zgodnych, BARDZO aktualnych źródeł 2026 (gopos.pl
[kwiecień 2026], restaumatic.com [luty 2026], infor.pl [lipiec
2026, Z omówieniem WYROKU NSA dot. diety pudełkowej], horecapolska.pl
[czerwiec 2026], podatki.biz [×2, w tym Z omówieniem WYROKU WSA i
TSUE C-703/19], eztax.pl [luty 2026], freenance.io [czerwiec 2026]).
```

### 2.7. ⭐⭐⭐ SUPLEMENTY DIETY — TRZY MOŻLIWE STAWKI, ŚWIEŻA MASOWA
FALA ZMIAN WIS (dodano 2026-08-12, na żądanie użytkownika —
KONTYNUACJA badania podobnych przypadków spornej klasyfikacji)

```
⭐⭐⭐ ISTOTA PROBLEMU: SUPLEMENTY diety MOGĄ być OPODATKOWANE TRZEMA
  różnymi stawkami VAT — 5%, 8% LUB 23% — ZALEŻNIE od KONKRETNEGO
  składu I klasyfikacji CN — TEN SAM rodzaj produktu (np. suplement
  W płynie) MOŻE trafić DO różnych KODÓW w ZALEŻNOŚCI od
  SZCZEGÓŁOWEGO składu

⭐⭐ KLUCZOWY SPÓR KLASYFIKACYJNY — DWA konkurujące KODY CN:
  → CN 2106 ("PRZETWORY spożywcze, gdzie indziej NIEWYMIENIONE ani
    niewłączone") → **8%** VAT (poz. 5 załącznika NR 3 do ustawy o
    VAT) — TA klasyfikacja PRZEWAŻA w WIĘKSZOŚCI wydanych WIS
  → CN 2202 (KLASYFIKOWANY jako "NAPÓJ", GDY udział MASOWY soku
    owocowego/warzywnego/owocowo-warzywnego WYNOSI MNIEJ niż **20%**
    składu SUROWCOWEGO) → **23%** VAT (STAWKA podstawowa, JAK dla
    zwykłego napoju); przy udziale co najmniej 20% → **5%** (poz. 17
    pkt 2 zał. nr 10) — ORGANY CZĘSTO KWESTIONUJĄ obniżoną stawkę
    WŁAŚNIE NA TEJ podstawie, DLA suplementów W FORMIE PŁYNNEJ

⭐⭐⭐ ⚡ BARDZO ŚWIEŻA, MASOWA fala ZMIAN — WYDARZENIE Z 1.07.2026 R.
  (ok. 6 TYGODNI przed tą weryfikacją): DYREKTOR KIS OPUBLIKOWAŁ
  zmianę WCZEŚNIEJ wydanej WIĄŻĄCEJ Informacji STAWKOWEJ (WIS) dla
  KONKRETNEGO suplementu diety — Z **23% NA 8%** — ⭐ PRZYCZYNA:
  publikacja W Dzienniku URZĘDOWYM UE Z **13.02.2026 R.** (C/2026/999)
  NOWYCH not WYJAŚNIAJĄCYCH DO podpozycji CN 2202 99 (wyłączono z niej
  TYLKO płynne przetwory złożone GŁÓWNIE z tłuszczów i olejów działu 15 —
  zwykle CN 2106 lub dział 15; innych suplementów płynnych nota NIE
  dotyczy) — TA
  UNIJNA zmiana INTERPRETACYJNA wywołała KASKADOWY skutek W polskich
  WIS-ach — ⭐⭐ SKALA: DYREKTOR KIS wydał W CIĄGU OSTATNIEGO
  MIESIĄCA PRZED tą zmianą **PONAD 20 DECYZJI** zmieniających WCZEŚNIEJ
  wydane WIS-y DOTYCZĄCE suplementów diety — MASOWA, SYSTEMOWA
  korekta, NIE pojedynczy PRZYPADEK

⭐ PRAKTYCZNA REKOMENDACJA (MDDP): Z UWAGI NA udokumentowaną
  MOŻLIWOŚĆ klasyfikacji TEGO SAMEGO typu produktu DO trzech różnych
  stawek — ZASADNE jest WYSTĄPIENIE Z WŁASNYM wnioskiem O WIS DLA
  KONKRETNEGO produktu, ZAMIAST polegania NA ogólnych regułach LUB
  WIS-ach wydanych DLA INNYCH, choćby PODOBNYCH produktów — ⭐
  WCZEŚNIEJ wydana, POZYTYWNA WIS NIE DAJE gwarancji TRWAŁOŚCI —
  MOŻE zostać ZMIENIONA (JAK w OPISANYM przypadku), SZCZEGÓLNIE PRZY
  zmianach interpretacyjnych NA poziomie UNIJNYM

⭐ POWIĄZANY, ⚠️ NIEPOTWIERDZONY sygnał: JEDNO źródło (eztax.pl,
  luty 2026) WSPOMINA O "PROGNOZOWANYM wzroście stawek VAT DLA
  wyrobów MEDYCZNYCH w 2026 roku (Z 8% DO 10%)" — ⚠️ TO TYLKO
  PROGNOZA/plan Z JEDNEGO źródła, NIE potwierdzona GDZIE INDZIEJ w
  TEJ transzy — TRAKTUJ Z OSTROŻNOŚCIĄ, wymaga DEDYKOWANEJ
  weryfikacji PRZED cytowaniem

Potwierdzone w 5+ zgodnych, BARDZO aktualnych źródeł (inforlex.pl
[×2, JEDNO sprzed 1 TYGODNIA od tej weryfikacji, Z dokładną datą i
numerem publikacji UE], mddp.pl, eztax.pl [luty 2026], freenance.io
[czerwiec 2026]).
```

---

## 3. CHECKLIST PRAKTYCZNY — WERYFIKACJA STAWKI DLA PRODUKTU O NIEJEDNOZNACZNEJ KLASYFIKACJI

```
□ Czy produkt POSIADA certyfikat CE zgodny z rozporządzeniem MDR (2017/745)
  lub inny dokument potwierdzający status wyrobu medycznego — sprawdź
  DATĘ i CZY certyfikat jest nadal WAŻNY (kontrole GIS/URPL mogą
  wykazać niezgodności PODWAŻAJĄCE wcześniej wydany certyfikat)
□ Czy PRODUCENT przeznaczył towar do użycia MEDYCZNEGO (etykieta,
  instrukcja, deklaracja zgodności) i czy sprzedajesz go z tym statusem —
  deklaracja nabywcy sama nie zmienia stawki
□ Czy dostawca (przy zakupie) wskazał JEDNOZNACZNY kod PKWiU/CN na
  fakturze — jeśli NIE, rozważ wystąpienie o WŁASNĄ Wiążącą Informację
  Stawkową (WIS) do Dyrektora KIS
□ Czy w asortymencie są wersje ze statusem wyrobu medycznego i bez niego
  — jeśli TAK, WDROŻ procedurę rozróżniania KAŻDEJ partii (indeks,
  dokumentacja), nie stosuj jednej stawki "hurtowo" dla całego asortymentu
□ Czy klasyfikacja PKWiU/CN nie ULEGŁA zmianie (nowa matryca stawek,
  aktualizacja klasyfikacji GUS) — sprawdź AKTUALNY stan przed
  zastosowaniem historycznej interpretacji
```

---

> ⭐⭐⭐ **BAZA WERYFIKACJI STAWEK — ŹRÓDŁO KANONICZNE (dodane
> 2026-08-12):** pełna, czteropoziomowa procedura ustalania stawki
> (POZIOM A: ISAP — art. 41, 146x, zał. 3 i 10, art. 83 + rozporządzenie
> Dz.U. 2023 poz. 2670 ze zmianami; POZIOM B: ISZTAR4 dla kodów CN z
> funkcją DATY SYMULACJI oraz PKWiU 2015 dla usług; POZIOM C: EUREKA;
> POZIOM D: WIS) znajduje się w **`mod-VAT-podatek-od-towarow-i-uslug.md`,
> sekcja 3**. NIE DUPLIKUJ jej tutaj — ten moduł dostarcza KONKRETNE
> przypadki sporne w obrębie tej procedury, nie zastępuje jej.

## 3a. ⭐ PUBLICZNA BAZA WIS — SYSTEM EUREKA (dodano 2026-08-12, na
żądanie użytkownika — konkretny adres bazy, dotąd tylko ogólnie
wspominanej jako "narzędzie ochronne" bez wskazania URL)

```
⭐⭐ ADRES: **https://eureka.mf.gov.pl/** — oficjalny SYSTEM
  Ministerstwa FINANSÓW i Krajowej Informacji SKARBOWEJ

⭐ DOSTĘPNOŚĆ: PUBLICZNA, BEZPŁATNA, BEZ konieczności ZAKŁADANIA
  konta/loginu/hasła — DOSTĘPNA dla KAŻDEGO, NIE tylko pracowników
  administracji SKARBOWEJ

⭐⭐ ZAWARTOŚĆ: WIĄŻĄCE informacje STAWKOWE (WIS) i AKCYZOWE (WIA),
  interpretacje INDYWIDUALNE i OGÓLNE, objaśnienia PODATKOWE,
  broszury INFORMACYJNE, pisma/materiały MF i KAS, ODPOWIEDZI na
  interpelacje, WYBRANE orzeczenia sądów ADMINISTRACYJNYCH z zakresu
  spraw PODATKOWYCH — system ZASTĄPIŁ wcześniejsze, ODRĘBNE
  wyszukiwarki (SIP, WIA, WIS)

⭐ MOŻLIWOŚCI wyszukiwania: PO przepisie, SYGNATURZE, KODZIE PKWiU,
  Nomenklaturze SCALONEJ (CN), RODZAJU wyrobu AKCYZOWEGO,
  klasyfikacji PKOB, DACIE rejestracji, AUTORZE, słowie KLUCZOWYM,
  kategorii

⚠️ ZASTRZEŻENIE Z PRAKTYKI: DOŚWIADCZENI doradcy PODATKOWI
  zgłaszali (w OKRESIE wdrożenia) zastrzeżenia DO EFEKTYWNOŚCI
  samej WYSZUKIWARKI — wyszukiwanie PO frazach/słowach KLUCZOWYCH
  NIE zawsze przynosi OCZEKIWANE wyniki — TRAKTUJ jako
  UZUPEŁNIAJĄCE, NIE jedyne źródło WERYFIKACJI

Potwierdzone w 6+ zgodnych źródeł (prawo.pl [×2], infor.pl,
puesc.gov.pl [Rząd 1], kancelaria-szip.pl, kpmg.com [z potwierdzeniem
statusu systemu Eureka jako OFICJALNEGO publikatora interpretacji
samorządowych organów podatkowych]).
```

## 4. INTEGRACJA Z SYSTEMEM

- **`mod-PKWiU-klasyfikacje-statystyczne.md`** (DR-06) — ogólne ramy
  klasyfikacji PKWiU/CN/PKOB/KŚT — TEN moduł dostarcza KONKRETNE,
  praktyczne przypadki niejednoznaczności w obrębie tych klasyfikacji.
- **`mod-VAT-podatek-od-towarow-i-uslug.md`** (DR-06) — WIS (Wiążąca
  Informacja Stawkowa) jako narzędzie ROZSTRZYGANIA wątpliwości opisanych
  w tym module — sprawdź procedurę wnioskowania.
- **DR-10 (Zdrowie, Farmacja)** — `mod-wyroby-medyczne.md` — status
  prawny "wyrobu medycznego" wg rozporządzenia MDR/ustawy o wyrobach
  medycznych, który JEST przesłanką materialną dla stawki 8% opisanej
  w tym module — sprawdź tam pełną definicję i procedurę certyfikacji.

---

## 5. LITERATURA I ŹRÓDŁA (zweryfikowane online 2026-07-19)

- sip.lex.pl (WIS 0115-KDST2-2.440.170.2021.30.BM) — rękawiczki
  nitrylowe, klasyfikacja CN dział 40, kontrola Prezesa URPL wykazująca
  niezgodności dokumentacji MDR mimo wcześniejszej deklaracji zgodności.
  wyrobmedyczny.info — potwierdzenie mechanizmu ogólnego (stawka zależy
  od przypisania do grupowania PKWiU).
- e-prawnik.pl (2×) — interpretacje podatkowe dot. rękawic diagnostycznych
  sprzedawanych do celów innych niż medyczne (8% vs 23% w zależności od
  odbiorcy), rękawic lateksowych/winylowych.
- infor.pl (2×) — maseczki/rękawiczki/płyny dezynfekujące w okresie
  pandemii, ryzyko zaniżenia podatku przy niewłaściwym zastosowaniu
  stawki obniżonej, wymóg opinii klasyfikacyjnej GUS.
- serwiszoz.pl — rękawice i podkłady chłonne jako przykład "tego samego
  wyrobu medycznego, różnego VAT" w zależności od faktycznego zastosowania.
- przetargi.wody.gov.pl — konkretny przykład kodu CN 4015 19 00 z
  wyraźnym wyłączeniem zastosowań medycznych z tej pozycji celnej.
