# Akcyza — część 2: olej opałowy vs napędowy, automaty do papierosów, opłata paliwowa/emisyjna

**Akt:** VAT (ustawa o podatku od towarów i usług) — t.j. Dz.U. 2026 poz. 1263 (zm. po t.j.: 2026/1446 od 2026-11-18 — art. 2, 33, 33a, 33b, 41 (art. 34, 52, 138i od 2026-11-04, art. 7 noweli); 2026/1556 od 2026-12-10 — art. 43; 2026/1270 od 2026-12-01 — art. 41 ust. 14i; 2026/1745 [OD 2026-12-31: 2026/1745] — art. 106nd ust. 2 pkt 8, 106nh ust. 4, 145e ust. 1 (do 2030-06-30); 2026/1270 [OD 2027-01-01: 2026/1270] — art. 12, 13, 14, 15, 15a, 17, 19a, 22, 29a, 33, 33a, 37, 41 ust. 1, 43, 45, 83, 88, 89a, 96, 96b, 99, 103, 105a, 106b, 108c, 109, 111, 112c, 113, 113a, 117, 120, 128 ust. 3, 130 ust. 1, 138k–138za (dodane, rozdział 11 w dziale XII), 145a ust. 10a, 11, 145e, załącznik nr 3, 15, 16–17 (dodane); 2026/1270 [OD 2027-07-01: 2026/1270] — art. 145a ust. 5; 2026/1270 [OD 2028-01-01: 2026/1270] — art. 111b; 2026/1270 [OD 2028-07-01: 2026/1270] — art. 2, 128 ust. 3a, 130 ust. 5; 2026/1509 [OD 2027-01-01: 2026/1509] — art. 2, 7a, 19a, 21, 22a, 28k, 132, 138b, 138e, 145o (dodany); 2026/1509 [OD 2028-07-01: 2026/1509] — art. 13a–13l (rozdz. 3a i 3b uchylone), 97, 100, 109; przyszłe ujęte w t.j.: 2026/507 [OD 2028-11-01: 2026/507] — art. 96 ust. 3e (dodany), art. 96 ust. 3f (dodany), art. 96 ust. 8a część wspólna; 2023/1598 [OD 2027-01-01: 2023/1598] — art. 111 ust. 3a pkt 1).
**Akt:** Akcyza (UPA, ustawa o podatku akcyzowym) — t.j. Dz.U. 2026 poz. 412 (zm. po t.j.: 2026/414 od 2026-03-29 — art. 164c (dodany; upoważnienie do 2026-06-30); 2026/846 od 2026-10-01 — art. 82 ust. 6a–6b, 107 ust. 5d–5e; 2026/1398 od 2026-11-07, stosowana od 2027-02-08 (art. 2 ust. 1) — art. 2, 99b ust. 4a, 99ca, 99cb, 122, 129, 137, 138 (uchylone), 123, 125, 126, 131, 132, 137a–137b (dodane) [OD 2027-02-08: 2026/1398]; 2026/1398 [OD 2027-01-01: 2026/1398] — art. 99b ust. 4; 2026/1540 [OD 2027-01-01: 2026/1540] — art. 93–97: stawki na alkohol; 2026/1206 [OD 2027-01-11: 2026/1206] — art. 67, 69).
**Akt:** UTyt (ustawa o ochronie zdrowia przed następstwami używania tytoniu) — t.j. Dz.U. 2026 poz. 1214.
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-22 (W-1: terminy, progi i kwoty porównane z t.j. 2026-11-14; W-2/W-4–W-6: nowelizacje po t.j. i ich przepisy przejściowe — 2026-12-16).

> Część modułu `mod-ustawa-akcyzowa-i-clo-UCC.md` (podział 2026-08-20,
> naprawa F-78, priorytet 5). Akty prawne — zobacz plik nadrzędny
> (indeks). Ten plik ładowany WYŁĄCZNIE na żądanie konkretnego
> zagadnienia przez indeks nadrzędny.

---

### ⭐⭐⭐ OLEJ OPAŁOWY vs NAPĘDOWY — RÓŻNICA STAWEK I MECHANIZM
PRZECIWDZIAŁANIA OSZUSTWOM (dodano 2026-08-11, na żądanie
użytkownika — kontynuacja badania pełnego pokrycia akcyzy)

```
⭐⭐ ISTOTA PROBLEMU: olej opałowy (do ogrzewania) i olej napędowy (do
  napędu pojazdów) są CHEMICZNIE BARDZO ZBLIŻONE — olej opałowy
  MOŻNA technicznie wlać wprost do baku pojazdu — ALE opodatkowane
  są RADYKALNIE różnymi stawkami akcyzy, WŁAŚNIE ZE WZGLĘDU na
  PRZEZNACZENIE (cel opałowy = preferencyjna, niska stawka; cel
  napędowy = pełna, wysoka stawka) — TA różnica jest GŁÓWNYM
  MOTOREM oszustw akcyzowych w tym obszarze

⭐ RZĄD WIELKOŚCI RÓŻNICY (art. 89 ust. 1, t.j. Dz.U. 2026 poz. 412; ⚠️ przed cytowaniem
  sprawdź zmiany po t.j. i obniżki czasowe):
  → Olej napędowy (cel napędowy): 1160 zł/1000 l akcyzy (3.10–31.12.2026: 880 zł — Dz.U. 2026 poz. 1289),
    do tego OPŁATA PALIWOWA
  → Olej napędowy PRZEZNACZONY do celów OPAŁOWYCH (zabarwiony na CZERWONO i oznaczony
    znacznikiem): 232 zł/1000 l; tak samo oleje opałowe destylujące w ≥ 30% przy 350°C LUB o gęstości
    < 890 kg/m³; pozostałe oleje opałowe (niebarwione): 69 zł/1000 kg
  → sama akcyza jest 5 RAZY NIŻSZA — STĄD silna pokusa nadużycia

⭐⭐ MECHANIZM ZNAKOWANIA I BARWIENIA (art. 90 ustawy akcyzowej) —
  GŁÓWNE narzędzie zapobiegawcze:
  → OBOWIĄZKOWI: podmioty prowadzące składy podatkowe, importerzy,
    podmioty dokonujące nabycia wewnątrzwspólnotowego,
    przedstawiciele podatkowi
  → CO PODLEGA znakowaniu/barwieniu: (1) oleje opałowe określonych
    kodów CN/gęstości, (2) oleje napędowe PRZEZNACZONE na cele
    opałowe, (3) oleje napędowe używane do CELÓW ŻEGLUGI (w tym
    rejsów rybackich)
  → ZNACZNIK CHEMICZNY: obecnie ACCUTRACE™ PLUS (zawiera
    butoksybenzen) — od rozporządzenia MF z 28.11.2022, zastąpił
    wcześniejszy znacznik Solvent Yellow 124 (okres przejściowy
    zakończył się 18.01.2024) — WYKRYWALNY specjalnymi testami
    laboratoryjnymi
  → WIZUALNIE: barwienie oleju opałowego na CZERWONO (Solvent Red 19), a oleju do celów
    ŻEGLUGI na NIEBIESKO (Solvent Blue 35) — § 2 ust. 2 rozporządzenia (Dz.U. 2022 poz. 2633)

⭐⭐ DRUGI FILAR — OŚWIADCZENIE W ZGŁOSZENIU SENT (art. 89 ust. 5–5d):
  → preferencyjna stawka zależy łącznie od tego, że: (1) nabywca jest pośredniczącym albo
    zużywającym podmiotem olejowym, (2) sprzedawca dokonał zgłoszenia w systemie monitorowania
    (ustawa z 9.03.2017), (3) nabywca oświadczył, że zużyje albo sprzeda wyrób do celów
    opałowych — treść oświadczenia podaje ustawa, (4) nabywca uzupełnił zgłoszenie o to
    oświadczenie
  → zamiast (3)–(4): oświadczenie w okresowej umowie sprzedawcy z nabywcą (ust. 5e–5f; nie dla osób
    fizycznych nieprowadzących działalności) — warunki: faktura na każdą sprzedaż,
    potwierdzenie ilości przez nabywcę i zgłoszenie danych umowy do rejestru SENT PRZED pierwszą
    sprzedażą (ust. 5e pkt 3); sprzedawca będący pośredniczącym podmiotem olejowym przesyła też do rejestru miesięczne
    zestawienie do 25. dnia następnego miesiąca (ust. 5g)
  → drobna sprzedaż detaliczna (opakowania do 30 kg / 30 l, jednorazowo do 100 kg / 100 l):
    rejestr nabywców (art. 138ta) i faktura z klauzulą o przeznaczeniu (ust. 5a)
  → dawny model „papierowe oświadczenie + miesięczne zestawienie do urzędu” (inny niż zestawienie z ust. 5g) stosuj tylko do zdarzeń
    sprzed zmiany przepisów — ustal brzmienie na datę sprzedaży

⭐⭐⭐ SANKCJE — DWUTOROWE, RÓŻNI ADRESACI (KLUCZOWE rozróżnienie):

  (A) SANKCYJNA STAWKA AKCYZY (odpowiedzialność PODATKOWA,
      NIEZALEŻNIE od winy):
      → **1822,00 zł/1000 litrów**, a gdy gęstość w 15°C jest równa lub wyższa od 890 kg/m³ —
        **2047,00 zł/1000 kilogramów** (art. 89 ust. 4 pkt 1) — TA sankcyjna stawka jest
        WYŻSZA nawet niż zwykła, PEŁNA stawka na olej napędowy!
      → ZASTOSOWANIE (art. 89 ust. 4 pkt 1 i ust. 16): (a) użycie do napędu silników, (b) użycie oleju wadliwie
        oznaczonego lub zabarwionego, (c) posiadanie w zbiorniku podłączonym do odmierzacza paliw albo sprzedaż
        z niego, (d) niespełnienie warunków z ust. 5–5f lub ust. 10 pkt 3 — już SAMO uchybienie formalne
      → OBRONA przy (d), gdy olej zużyto do celów OPAŁOWYCH (ust. 20) — TYLKO przy nieuzupełnieniu zgłoszenia
        (ust. 5 pkt 4, ust. 5c pkt 4, ust. 5d) albo naruszeniu ust. 5a, 5e, 5f i ust. 10 pkt 3; ⛔ nie przy braku
        zgłoszenia przez sprzedawcę ani gdy nabywca nie jest podmiotem olejowym: podmiot, który zapłacił — wniosek
        o ZWROT w rok od końca roku, w którym upłynął termin płatności; brak deklaracji ze stawką
        sankcyjną — postępowania się nie wszczyna, a wszczęte UMARZA
      → Spóźnione uzupełnienie zgłoszenia SENT przez nabywcę, lecz przed terminem z art. 11 ust. 1 ustawy
        z 9.03.2017: zobowiązanie nie powstaje (ust. 17; przy WNT — zachowana stawka, ust. 18)

  (B) ODPOWIEDZIALNOŚĆ KARNA SKARBOWA (**art. 73a KKS** — zmiana przeznaczenia wyrobu; dla
      NABYWCY, GDY sprzedawca dopełnił WSZYSTKICH formalności):
      → KARA: grzywna DO 720 STAWEK DZIENNYCH, ALBO pozbawienie
        wolności DO 2 LAT, ALBO OBIE kary ŁĄCZNIE
      → ⭐⭐ KLUCZOWE ROZRÓŻNIENIE ADRESATA: jeśli SPRZEDAWCA
        prawidłowo uzyskał oświadczenie (dopełnił formalności), a
        TO NABYWCA następnie użył oleju niezgodnie z deklarowanym
        przeznaczeniem — ODPOWIEDZIALNOŚĆ KARNA spada na NABYWCĘ,
        NIE na sprzedawcę
      → Podatek: obciążenie sprzedawcy, który NIEŚWIADOMIE przyjął oświadczenie z nieprawdziwymi danymi,
        TK uznał za niekonstytucyjne (SK 14/12, 12.02.2015; dotyczy § 6 ust. 5 rozporządzenia z 22.03.2002 —
        przy obecnym art. 89 ust. 16 argument, nie skutek wprost)

⭐ ORZECZNICTWO — ZNAKOWANIE JAKO WARUNEK PODSTAWOWY, NIE POMOCNICZY:
  WSA Szczecin (I SA/Sz 348/21, 17.06.2021): uchybienie WYMOGOM
  znakowania/barwienia PRZED nadaniem przeznaczenia STWARZA RYZYKO
  wykorzystania oleju do INNYCH celów — BŁĘDNY jest pogląd, że
  znakowanie ma jedynie POMOCNICZY charakter, a "faktyczne
  wykorzystanie" (np. rzeczywiste zużycie do żeglugi) TŁUMACZY
  uchybienia formalne — ⭐ HIERARCHIA warunków: znakowanie/barwienie
  = warunek PODSTAWOWY (musi być spełniony NAJPIERW); zabezpieczenie
  akcyzowe, ewidencja, dokument dostawy = warunki POMOCNICZE
  (formalne), NASTĘPUJĄCE PO warunku podstawowym
  → NSA 20.03.2025, I FSK 1934/21: skarga kasacyjna od tego wyroku ODDALONA
    (tak samo I FSK 618/22) [pełny tekst: anylawyer.com, 2026-12-23]
  → ⚠️ ODMIENNIE TSUE 13.03.2025, C-137/23 (art. 15 ust. 1 lit. f dyrektywy
    2003/96 — handlowa żegluga ŚRÓDLĄDOWA): nie wolno odmówić zwolnienia
    z powodu wadliwego oznakowania, gdy USTALONO użycie oleju do żeglugi
    i BRAK przesłanek oszustwa, nadużycia lub unikania opodatkowania.
    Oba wyroki NSA nie odnoszą się do C-137/23 (oceniały art. 14 ust. 1
    lit. c) — w obronie podatnika powołaj wyrok TSUE

⭐ TRYBUNAŁ KONSTYTUCYJNY — DAWNE WYMOGI FORMALNE:
  P 24/12 (11.02.2014): stawka z art. 89 ust. 4 pkt 1 za brak terminowego MIESIĘCZNEGO ZESTAWIENIA
  oświadczeń (dawny ust. 14) zgodna z wywodzonym z art. 2 Konstytucji zakazem nadmiernej ingerencji;
  P 94/08 (7.09.2010): stawka jak dla oleju napędowego przy braku oświadczenia zgodna z art. 2,
  a przepis rozporządzenia z 2002 r. także z art. 217 w zw. z art. 84.
  WYJĄTEK: SK 14/12 (wyżej) — nieświadomie przyjęte fałszywe oświadczenie.
  Ust. 14 jest dziś uchylony; obecnie działa ust. 20 (zwrot, umorzenie)

Potwierdzone w 6+ zgodnych źródłach (infor.pl [×3, w tym
bezpośrednio wyjaśnienia MF], rp.pl/PRO, isp-modzelewski.pl [z
cytowanym wyrokiem WSA], trybunal.gov.pl [Rząd 1, komunikat
prasowy], poradypodatkowe.pl, dziewonska-architekt.pl).
```

---

### ⭐ AUTOMATY DO SAMODZIELNEGO WYTWARZANIA PAPIEROSÓW — HISTORYCZNA
LUKA PRAWNA, ZAMKNIĘTA REFORMĄ 2015 R. (dodano 2026-08-11, na
żądanie użytkownika — case study ilustrujący WZORZEC "znajdź lukę →
zamknij lukę", przydatny do rozpoznawania PODOBNYCH schematów)

```
⚠️ TEN TEMAT jest GŁÓWNIE HISTORYCZNY — LUKA ZAMKNIĘTA od
  1.01.2015 R. — opisany TU jako WZORZEC rozumowania, PRZYDATNY przy
  ocenie PODOBNYCH, NOWYCH prób obejścia (np. potencjalnie
  analogiczne schematy wobec NOWSZYCH kategorii akcyzowych opisanych
  wyżej — wyroby nikotynowe/nowatorskie)

⭐ SCHEMAT (jak działał, przed 2015 r.): sklepy sprzedawały LUŹNY
  tytoń (czasem CELOWO "mokry", wymagający suszenia) ORAZ
  UDOSTĘPNIAŁY automaty do samodzielnego nabijania gilz — z
  ZAŁOŻENIEM prawnym, że TO KLIENT (nie sklep) "produkuje" papierosy
  NA WŁASNY UŻYTEK, dzierżawiąc maszynę na czas czynności — SKUTEK:
  opłacano NISKĄ stawkę na tytoń do palenia/susz, ZAMIAST znacznie
  WYŻSZEJ stawki na gotowe papierosy

⭐ WYKORZYSTANA LUKA PRAWNA: ustawa akcyzowa (przed 2015 r.) NIE
  ZAWIERAŁA legalnej definicji "suchego tytoniu" — SĄDY, stosując
  ZASADĘ PIERWSZEŃSTWA wykładni JĘZYKOWEJ (szczególnie WAŻNEJ przy
  przepisach o charakterze fiskalnym — NIE WOLNO obciążać obywateli
  na podstawie DOMNIEMANYCH intencji ustawodawcy, gdy BRAK
  jednoznacznej definicji ustawowej), WIELOKROTNIE przyznawały
  RACJĘ przedsiębiorcom wykorzystującym TĘ lukę — MIMO że organy
  podatkowe (Izba Celna) KONSEKWENTNIE się z tym NIE ZGADZAŁY i
  REKWIROWAŁY automaty

⭐ STANOWISKO MF (przed reformą): udostępnianie maszyn klientowi w
  punkcie sprzedaży detalicznej NALEŻY UZNAĆ za "OBEJŚCIE
  przepisów" poprzez "FIKCYJNE uczynienie przedmiotem sprzedaży
  tytoniu... W SYTUACJI GDY faktycznie DOKONYWANA jest produkcja i
  sprzedaż papierosów" — argumentacja SUBSTANCE-OVER-FORM,
  NIESKUTECZNA jednak DOPÓKI brakowało wyraźnej podstawy ustawowej

⭐⭐ REFORMA — ZAMKNIĘCIE LUKI OD 1.01.2015 R. (DWA jednoczesne
  mechanizmy):
  1) NOWA DEFINICJA "produkcji": ZA produkcję papierosów NIE UZNAJE
     SIĘ WYŁĄCZNIE wytwarzania RĘCZNIE, "domowym sposobem", w
     GOSPODARSTWACH DOMOWYCH (art. 99 ust. 1b) — wytwarzanie PRZY UŻYCIU MASZYNY, także przez
     konsumenta i także w domu, JEST produkcją papierosów (art. 99 ust. 1a), PODLEGAJĄCĄ akcyzie
     NA ZASADACH OGÓLNYCH
  2) LEGALNE wytwarzanie PRZY UŻYCIU maszyn TYLKO w punktach
     ZAREJESTROWANYCH jako "SKŁAD PODATKOWY", z PODANYM imieniem i
     nazwiskiem/nazwą podmiotu PROWADZĄCEGO — ⭐ TEN SAM mechanizm
     („skład podatkowy” jako WARUNEK legalności) POWTÓRZONY później
     w REFORMIE wyrobów nikotynowych z 2025-2027 (patrz sekcja
     "WYROBY NIKOTYNOWE" w pliku `part-01-weglowe-nikotynowe.md`) —
     SPÓJNY, POWTARZALNY wzorzec legislacyjny w tej
     dziedzinie prawa

⭐ SANKCJE za NIELEGALNE (POZA składem podatkowym) użycie maszyn (stan obecny):
  → grzywna do 720 stawek dziennych albo pozbawienie wolności, albo obie kary; wypadek mniejszej wagi —
    wykroczenie skarbowe (art. 69a KKS); przepadek przedmiotów możliwy (art. 30 § 2 KKS)
  → akcyza wg art. 99 ust. 9 pkt 2 (za cenę maksymalną: TRZYKROTNOŚĆ średniej ważonej ceny detalicznej)
  → podatnikiem jest każdy uczestnik produkcji, odpowiedzialność SOLIDARNA (art. 13 ust. 1a–1b)

⭐ DODATKOWA, RÓWNOLEGŁA korekta definicyjna: "susz tytoniowy"
  przedefiniowano jako obejmujący tytoń "BEZ WZGLĘDU NA WILGOTNOŚĆ"
  — TO SPECYFICZNIE zamknęło "lukę mokrego tytoniu" wykorzystywaną
  przez firmę opisaną w prasie ("Tanie Papierosy") — argument, że
  "mokry" tytoń formalnie NIE MIEŚCIŁ SIĘ w definicji suszu, PRZESTAŁ
  DZIAŁAĆ

⭐ WNIOSEK METODOLOGICZNY (przydatny przy ocenie NOWYCH schematów):
  ten epizod POKAZUJE typowy CYKL: (1) przedsiębiorca znajduje LUKĘ
  w BRAKU definicji legalnej, (2) sądy STOSUJĄ wykładnię językową
  NA KORZYŚĆ podatnika (zasada in dubio pro tributario przy braku
  jasnej podstawy), (3) organ podatkowy PRZEGRYWA w sądach, MIMO
  merytorycznej racji co do CELU regulacji, (4) USTAWODAWCA
  ZAMYKA lukę PRZEZ nowelizację wprowadzającą PRECYZYJNĄ definicję —
  TEN SAM wzorzec MOŻE się powtórzyć przy NOWYCH kategoriach
  produktów (np. nowe formy dostarczania nikotyny, o CZYM świadczy
  ROZBUDOWANA definicja "wyrobów nowatorskich" w reformie 2025-2027,
  patrz wyżej — PRAWDOPODOBNIE ŚWIADOME zapobieganie POWTÓRZENIU się
  TEGO scenariusza)

Potwierdzone w 5+ zgodnych źródłach, w większości HISTORYCZNYCH z
okresu 2013-2015 (pch24.pl, rp.pl, ksiegowego.pl [z cytowanym
pismem MF i numerem interpelacji poselskiej SPS-023-26404/14],
prawo.pl, bankier.pl [z cytowaną opinią kancelarii Accace Poland]).
```

---

### ⭐⭐ OPŁATA PALIWOWA I OPŁATA EMISYJNA — ODRĘBNE DANINY, NIE
AKCYZA (dodano 2026-08-11, na żądanie użytkownika — dopełnienie
tematu akcyzy paliwowej)

```
⚠️ KLUCZOWE ROZRÓŻNIENIE POJĘCIOWE: OBOK samej akcyzy, na paliwa
  silnikowe (i gaz) NAKŁADANE SĄ RÓWNIEŻ DWIE ODRĘBNE, DODATKOWE
  daniny — CZĘSTO MYLONE Z SAMĄ AKCYZĄ w potocznych zestawieniach
  "akcyza + opłata paliwowa" (jak we WCZEŚNIEJSZEJ notatce w tym
  module dot. oleju napędowego, sekcja wyżej) — WARTO rozróżniać je
  PRECYZYJNIE

⭐⭐ OPŁATA PALIWOWA (ustawa o autostradach płatnych oraz KFD):
  → PODSTAWA UWZGLĘDNIENIA: powstaje RÓWNOCZEŚNIE z obowiązkiem
    akcyzowym — TEN SAM moment (produkcja, WNT, import paliw/gazu,
    a TAKŻE inne czynności prowadzące do naliczenia akcyzy, np.
    przekroczenie dopuszczalnych norm UBYTKÓW)
  → PODMIOT ZOBOWIĄZANY (art. 37j ust. 1): producent, importer, dokonujący WNT (także uprawniony
    odbiorca) i każdy inny podatnik akcyzy od tych paliw — ⭐ opłata NIE PRZECHODZI
    formalnie na KOLEJNYCH uczestników łańcucha dostaw (analogicznie
    do konstrukcji NCW — Narodowego Celu Wskaźnikowego — i rezerw
    obowiązkowych)
  → STAWKI NA 2026 R. (obwieszczenie Ministra Infrastruktury z
    4.12.2025, M.P. poz. 1238, WALORYZOWANE corocznie wg wskaźnika CPI — art. 37m
    ust. 2 ustawy o autostradach płatnych): **210,29 zł/1000 l**
    benzyn silnikowych (+8,09 zł r/r), **453,52 zł/1000 l** olejów
    napędowych (+17,45 zł r/r), **256,75 zł/1000 kg** gazów (+9,88
    zł r/r)
  → STAWKI OD 1.01.2027 (obwieszczenie z 5.11.2026, M.P. poz. 1132): **216,39 zł/1000 l** benzyn,
    **466,68 zł/1000 l** olejów napędowych, **264,20 zł/1000 kg** gazów
  → MECHANIZM WALORYZACJI: stawki ROSNĄ CO ROKU AUTOMATYCZNIE, wg
    wskaźnika wzrostu cen towarów/usług konsumpcyjnych za PIERWSZE
    TRZY KWARTAŁY roku poprzedniego — NIE wymaga NOWEJ ustawy, TYLKO
    obwieszczenia

⭐ OPŁATA EMISYJNA (odrębna, TRZECIA danina — od 1.01.2019):
  → STAWKA (art. 321f Prawa ochrony środowiska, t.j. Dz.U. 2026 poz. 1453): **80 zł/1000 l**
    benzyn silnikowych i olejów napędowych; GAZ nie podlega tej opłacie (art. 321a ust. 3)
  → OBOWIĄZEK: producent, importer, dokonujący WNT i inny podatnik akcyzy od tych paliw (art. 321c);
    informacja i wpłata do 25. dnia następnego miesiąca, przy imporcie — w terminie dla
    należności celnych (art. 321h ust. 1)

⭐ PRAKTYCZNA KONSEKWENCJA dla obliczeń: PEŁNY, ŁĄCZNY koszt
  fiskalny litra paliwa = AKCYZA + OPŁATA PALIWOWA + OPŁATA
  EMISYJNA (+ VAT na całość) — TRZY ODRĘBNE, SUMUJĄCE SIĘ elementy,
  NIE tylko sama akcyza — PRZY cytowaniu "łącznego obciążenia
  paliwa" ZAWSZE PRECYZUJ, KTÓRE elementy są uwzględnione

⭐ ⚡ AKTUALNY STATUS PAKIETU "CENY PALIWA NIŻEJ" (CPN) — sprawdzony w ELI 2026-12-23:
  → VAT: 8% na benzyny, oleje napędowe i biokomponenty stanowiące samoistne paliwa od 3.10.2026 do
    31.12.2026 (§ 11c rozporządzenia o obniżonych stawkach, dodany Dz.U. 2026 poz. 1288); wcześniejsze
    okresy nie są ciągłe (np. § 11b: 17–31.08.2026) — ustal stawkę na datę WYKONANIA dostawy (art. 41 ust. 14a VAT)
  → AKCYZA: upoważnienie z art. 164c wygasło 30.06.2026, ale od 3.10.2026 do 31.12.2026 stawki są znów
    obniżone na nowej podstawie (art. 11 ustawy Dz.U. 2026 poz. 1287; § 1 rozp. Dz.U. 2026 poz. 1289): benzyny
    1239 zł/1000 l, oleje napędowe i biokomponenty stanowiące samoistne paliwa 880 zł/1000 l; poza okresami
    obniżek — stawki z art. 89 ust. 1
  → Od 1.01.2027 — sprawdź w ELI, czy ogłoszono kolejne przedłużenie

Potwierdzone w 6+ zgodnych źródłach, w tym e-petrol.pl [×2, portal
branżowy z aktualnymi notowaniami], forsal.pl [marzec 2026, z
dosłownym cytatem obwieszczenia MI], podatki.biz [czerwiec 2026].
```

---

