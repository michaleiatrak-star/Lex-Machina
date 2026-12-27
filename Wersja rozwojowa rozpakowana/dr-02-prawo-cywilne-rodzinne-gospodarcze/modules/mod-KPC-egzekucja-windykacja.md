# mod-KPC-egzekucja-windykacja

**Akt:** KC (Kodeks cywilny) — t.j. Dz.U. 2026 poz. 795 (przyszłe ujęte w t.j.: 2026/507 [OD 2028-11-01: 2026/507] — art. 860 § 3 (dodany), art. 860 § 4 (dodany)).
**Status:** moduł klasy kancelaryjnej — poziom DR-03
**Źródło weryfikacji:** KPC — t.j. Dz.U. 2026 poz. 468 | KSCU — t.j. Dz.U. 2025 poz. 1228 (zm. 2026/473 — art. 35 ust. 2, 36a, 96 ust. 1 pkt 8, w brzmieniu od 2026-07-08; 2026/1003 — art. 3 ust. 2 pkt 9, 32, od 2026-10-28; 2026/346 [OD 2028-09-30: 2026/346] — art. 52 ust. 2, 53 ust. 3: opłaty od wniosków przy wzorcach S24) | Ustawa o kosztach komorniczych (KosztKom, u.k.k.) — Dz.U. 2024 poz. 377 t.j. | Ustawa o komornikach sądowych (KomSad) — Dz.U. 2026 poz. 881 (przyszłe ujęte w t.j.: 2026/26 [OD 2027-01-01: 2026/26] — art. 19 ust. 1 pkt 1, art. 26, art. 97 ust. 2, art. 141, art. 144 ust. 1 pkt 3) t.j. | ✅ ELI 2026-08-25
**Data weryfikacji online:** 2026-06-05
**Zasada:** Każde brzmienie przepisu przed powołaniem → isap.sejm.gov.pl
**⚠️ Nowelizacja KPC:** Dz.U. 2025 poz. 1172 — wejście w życie 01.03.2026; weryfikuj aktualne przepisy.
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-16 (nowelizacje po t.j.; W-1: 2026-11-14; W-1; poprawki: terminy zarzutów i sprzeciwu — art. 480² § 2; EPU — art. 505²⁹ᵃ, 505³⁶; art. 805; opłaty komornicze — u.k.k. t.j. 2024/377 art. 27, 48). **Zmiany KPC po t.j. 2026/468 (ELI 2026-12-16; w mocy, o ile nie oznaczono [OD …]):** 2026/473 — art. 63¹–63², 398² § 2 pkt 4, 460 § 1, 461 § 1¹–1², 2³–2⁴, 465 § 1², 476 § 1 pkt 12–13, 477¹ᶜ–477¹ᵈ, 477⁷ᵇ–477⁷ʲ, 755⁶ (w brzmieniu od 2026-07-08; przejściowy art. 15: sprawy z powództwa PIP wszczęte wcześniej — dotychczasowe); 2026/830 — art. 4¹ zd. 2 (w brzmieniu od 2026-07-08; art. 19: w sprawach w toku do czynności po tej dacie); 2026/1003 — dział IVfa, art. 479⁸⁸ᵃ i n. (od 2026-10-28); 2026/1046 — art. 47 § 2 pkt 1 lit. d, 461 § 1¹, 477⁶ᵃ (w brzmieniu od 2026-11-05; art. 5: sprawy w toku — dotychczasowe); 2026/1296 — art. 17 pkt 4⁶ (od 2026-11-06). **Przyszła:** 2026/1608 [OD 2027-01-03: 2026/1608] — art. 477¹⁴ § 2¹ (nowe brzmienie), § 2²–2³ (dod.) — przejściowy art. 2: sprawy, w których odwołanie wniesiono przed 2027-01-03 — § 2¹ w brzmieniu dotychczasowym, § 2²–2³ nie stosuje się. Brzmienie po zmianie: tekst nowelizacji w ELI.
**Stan prawny na dzień:** 2026-12-16 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

---

## 1. CORE

### Zakres modułu
Windykacja polubowna, postępowanie sądowe o zapłatę (nakazowe, upominawcze, uproszczone, gospodarcze, EPU, zwykłe), klauzula wykonalności, egzekucja komornicza (wynagrodzenie, rachunek bankowy, nieruchomości, ruchomości), obrona dłużnika (skarga na czynności komornika, powództwo opozycyjne, ekscydencyjne), skarga pauliańska w kontekście egzekucji.

### Akty i źródła kontrolne

| Akt | Dz.U. |
|---|---|
| KPC | Dz.U. 2026 poz. 468 t.j. |
| KC | Dz.U. 2026 poz. 795 t.j. ze zm. |
| KSCU | Dz.U. 2025 poz. 1228 t.j. |
| Ustawa o kosztach komorniczych (u.k.k.) | Dz.U. 2024 poz. 377 t.j. |
| Ustawa o komornikach sądowych | Dz.U. 2026 poz. 881 t.j. |

---

## 2. INTAKE

```
□ Jaki etap: windykacja polubowna / nakaz zapłaty / wyrok / egzekucja?
□ Wartość roszczenia → właściwość sądu (SR ≤ 100 000 zł / SO powyżej —
  ✅ POTWIERDZONE 2026-07-27, FAZA 3E/ZASADA 14, PO KOREKCIE WŁASNEGO
  BŁĘDU: próg podniesiono z 75 000 na 100 000 zł ustawą z 9.03.2023 r.
  o zmianie KPC (art. 17 pkt 4), w życie 1.07.2023 r. — próg 75 000 zł
  jest NIEAKTUALNY od tej daty. Pierwsza próba weryfikacji w tej sesji
  omyłkowo oparła się na źródłach cytujących stan SPRZED reformy —
  skorygowano po głębszym sprawdzeniu chronologii (potwierdzone w 5+
  źródłach z 2023 r.: kancelaria-szip.pl, traple.pl, followlegal.pl,
  prawobiznesu.com, LinkedIn/M.Soszka — wszystkie zgodne co do daty i
  kwoty). WYJĄTKI od tego progu wg art. 17 pkt 4 (t.j. 2026/468, ELI 2026-11-13):
  alimenty, naruszenie posiadania, ustanowienie rozdzielności majątkowej
  między małżonkami, sprawy w EPU — „uzgodnienie treści KW” NIE jest w tym
  katalogu (wcześniejszy wpis błędny). Inne sprawy SO bez względu na wartość:
  art. 17 pkt 1–4⁶, m.in. pkt 4⁶ (roszczenia z rozdz. 4e UŚUDE, w brzmieniu
  od 2026-11-06, 2026/1296))
□ Czy istnieje tytuł wykonawczy (wyrok / nakaz z klauzulą)?
□ Czy dłużnik ma majątek: rachunek bankowy / nieruchomość / wynagrodzenie?
□ Czy roszczenie jest przedawnione?
□ Czy zachodzi ryzyko ucieczki majątku? → zabezpieczenie (art. 730 KPC)
□ Jaki tryb: nakazowy (art. 485 KPC) / upominawczy / EPU / uproszczony / gospodarcze / zwykłe?
□ Czy dłużnik to konsument? → sąd bada przedawnienie z urzędu
```

---

## 3. PROCEDURA

### Ścieżka windykacji — schemat

```
ETAP 1 — POLUBOWNY:
  Wezwanie do zapłaty (pisemne, z terminem — praktyka min. 7–14 dni)
  ↓ brak zapłaty

ETAP 2 — SĄDOWY (uzyskanie tytułu egzekucyjnego):
  Nakaz zapłaty → prawomocny + klauzula wykonalności = tytuł wykonawczy
       LUB Wyrok sądu → prawomocny + klauzula
  ↓

ETAP 3 — EGZEKUCJA KOMORNICZA:
  Wniosek do komornika + tytuł wykonawczy → wybór sposobu egzekucji
```

### Wybór trybu postępowania — schemat decyzyjny

```
CZY masz dokumenty z art. 485 KPC?
  (dok. urzędowy, zaakceptowany rachunek, wezwanie + pisemne uznanie długu, weksel, czek; transakcja
  handlowa: umowa + dowód spełnienia świadczenia + dowód doręczenia faktury — § 2¹)
  TAK → NAKAZOWE (najszybsze zabezpieczenie, ¼ opłaty; nakaz = tytuł zabezpieczenia od razu)
  NIE ↓

CZY obie strony to przedsiębiorcy (B2B)?
  TAK → GOSPODARCZE (art. 458¹ KPC; prekluzja dowodowa, rygory formalne); B2B nie wyklucza EPU ani nakazu
        w postępowaniu upominawczym (art. 458¹ § 2) — sprawdź warunki EPU niżej
  NIE ↓

CZY sprawa o świadczenie i wartość sporu ≤ 20 000 zł (wyłączenia — art. 505¹ § 2)?
  TAK → UPROSZCZONE (zmiana powództwa niedopuszczalna, art. 505⁴ § 1); także tu możliwe EPU
  NIE ↓

CZY roszczenie pieniężne, dłużnik w Polsce, max 3-letnie?
  TAK → EPU (e-sąd Lublin; ¼ opłaty jak w nakazowym; ryzyko: sprzeciw → umorzenie; nowy pozew w 3 miesiące od
        postanowienia o umorzeniu zachowuje skutki pierwszego i zaliczenie opłaty, art. 505³⁷ § 2)
  NIE ↓

→ ZWYKŁE PROCESOWE (fallback)
```

### Tryby — szczegółowe warunki i zaskarżenie

| Tryb | Warunki | Środek dłużnika | Termin | Skutek |
|---|---|---|---|---|
| Nakazowy (art. 485 KPC) | Dokumenty z art. 485 §1–2¹ i wniosek powoda zgłoszony w pozwie (art. 484¹) | **Zarzuty** (art. 493) | **miesiąc** od doręczenia w UE, 3 miesiące poza UE (art. 480² § 2 pkt 3–4) | Sprawa na rozprawę; nakaz nie traci mocy automatycznie |
| Upominawczy | Roszczenie pieniężne, niebudzące wątpliwości | **Sprzeciw** (art. 505) | 2 tygodnie od doręczenia w kraju; miesiąc w innym państwie UE; 3 miesiące poza UE (art. 480² § 2 pkt 1, 2, 4) | Nakaz traci moc w części zaskarżonej (art. 505 § 2); sprawa według przepisów ogólnych (art. 480¹ § 2) |
| EPU | Roszczenie wymagalne w ciągu 3 lat przed wniesieniem pozwu (art. 505²⁹ᵃ), tylko pieniężne i z doręczeniem nakazu w kraju (art. 505²⁸ § 2) | **Sprzeciw** | 2 tygodnie od doręczenia (art. 480² § 2 pkt 1) | Nakaz traci moc; sąd **umarza** postępowanie w tym zakresie (art. 505³⁶) — powód wnosi pozew w zwykłym trybie |

> ⚠️ Terminy ZAWITE — niedotrzymanie = utrata prawa do zaskarżenia. Weryfikuj art. 480¹–505 KPC w ELI (RZĄD 1).

### Elementy wezwania do zapłaty

```
Obligatoryjne:
  1. Oznaczenie wierzyciela i dłużnika (NIP/PESEL)
  2. Precyzyjne roszczenie: kwota główna + odsetki (rodzaj, od kiedy) + podstawa
  3. Termin zapłaty (min. 7 dni — praktyka; brak wymogu ustawowego)
  4. Rachunek bankowy wierzyciela
  5. Informacja o konsekwencjach braku zapłaty
  6. Data i podpis

Forma i doręczenie:
  → Pisemna (zalecana — dowód doręczenia)
  → List polecony za potwierdzeniem odbioru
```

---

## 4. TYTUŁ WYKONAWCZY I KLAUZULA WYKONALNOŚCI

```
Tytuł wykonawczy = tytuł egzekucyjny + klauzula wykonalności (art. 776 KPC)

Wniosek o klauzulę (art. 781 KPC):
  → Tytuł sądowy: sąd I instancji, w którym sprawa się toczyła (§ 1); tytuł NIEsądowy
    (np. akt notarialny z art. 777 KPC) i tytuł sądu administracyjnego: sąd rejonowy
    właściwości ogólnej DŁUŻNIKA (§ 2)
  → Opłata: ⚠️ UZUPEŁNIONE 2026-07-27 (FAZA 3E/ZASADA 14) — poprzednia
    wersja mylnie sugerowała ryczałt 50 zł dla WSZYSTKICH wniosków.
    W RZECZYWISTOŚCI (art. 71 KSCU, potwierdzone w 6+ źródłach):
      • Klauzula na ZWYKŁY WYROK SĄDU / ugodę sądową / nakaz zapłaty
        (najczęstszy przypadek) → WOLNE OD OPŁATY, także w sprawach
        GOSPODARCZYCH (art. 71 pkt 1 nie zna takiego wyjątku); wolna też
        ugoda z mediacji, do której skierował sąd (z umownej — 50 zł)
      • Klauzula dla INNEGO tytułu niż wyrok/ugoda/nakaz, przeciwko
        małżonkowi dłużnika, lub na rzecz/przeciwko innej osobie niż
        wskazana w tytule (np. następca prawny) → 50 zł
      • Odpis orzeczenia ze stwierdzeniem prawomocności/wykonalności → 20 zł
        za każde rozpoczęte 10 stron (art. 77 ust. 1 KSCU)
  → Zażalenie na postanowienie o klauzuli: tydzień (art. 394 § 2); dla dłużnika biegnie od doręczenia zawiadomienia o wszczęciu egzekucji (art. 795 § 2)
    ⛔ ADRESAT — PUŁAPKA: mimo literalnego brzmienia "sąd drugiej instancji"
    w art. 795 §2¹, zażalenie jest w rzeczywistości POZIOME (SN, uchwała
    III CZP 58/20 z 20.08.2021) — rozpoznaje INNY SKŁAD TEGO SAMEGO sądu
    I instancji (rejonowego albo okręgowego), 3 sędziów (art. 767⁴ § 1¹), za
    pośrednictwem sądu, który wydał postanowienie. Klauzulę nadał REFERENDARZ
    (art. 781 § 1¹) → nie zażalenie, lecz SKARGA na jego orzeczenie, też tydzień
    (art. 398²², art. 795 § 3). Pełny
    wzorzec: `prawo-polskie-v2/krajowe/shared/ZAZALENIE-ADRESAT-GATE.md` (dodano 2026-08-20, F-13)

Klauzula na małżonka dłużnika (art. 787 KPC):
  → Wierzyciel wykazuje dokumentem urzędowym lub prywatnym, że wierzytelność powstała z czynności
    prawnej dokonanej ZA ZGODĄ małżonka dłużnika (sama czynność dłużnika nie wystarcza)
  → Odpowiedzialność ograniczona do majątku wspólnego
  → Bez zgody: gdy wierzytelność powstała w związku z prowadzeniem przedsiębiorstwa — klauzula ograniczona
    do przedsiębiorstwa wchodzącego w skład majątku wspólnego (art. 787¹)

Notarialny tytuł egzekucyjny (art. 777 §1 pkt 4–6 KPC; pożyczka dla osoby fizycznej poza działalnością — limit sumy: § 2¹):
  → Dłużnik poddaje się egzekucji wprost w akcie notarialnym
  → Błyskawiczne uzyskanie tytułu bez procesu sądowego
  → Ryzyko: powództwo opozycyjne dłużnika
```

---

## 5. ZABEZPIECZENIE ROSZCZENIA (art. 730 KPC)

```
Kiedy: w każdym czasie — przed wszczęciem lub w toku postępowania

Warunki łączne:
  □ Uprawdopodobnienie roszczenia (nie pełny dowód — tylko uwiarygodnienie)
  □ Interes prawny w udzieleniu zabezpieczenia (transakcja handlowa do 75 000 zł, należność nieuregulowana co najmniej
    3 miesiące po terminie płatności — uważa się za uprawdopodobniony, art. 730¹ § 2¹)

Formy zabezpieczenia roszczeń pieniężnych:
  → Zajęcie rachunku bankowego
  → Hipoteka przymusowa na nieruchomości (art. 747 pkt 2); zakaz zbywania lub obciążania — tylko gdy nieruchomość
    nie ma KW albo KW zaginęła lub uległa zniszczeniu (pkt 3)
  → Zajęcie wynagrodzenia za pracę
  → Zajęcie ruchomości, innej wierzytelności lub prawa majątkowego (pkt 1); zakaz zbywania spółdzielczego własnościowego
    prawa do lokalu (pkt 5); zarząd przymusowy nad przedsiębiorstwem lub gospodarstwem rolnym (pkt 6)

Termin na wniesienie pozwu, gdy zabezpieczenia udzielono przed wszczęciem sprawy: wyznacza sąd, najwyżej 2 tygodnie
(art. 733 § 1 KPC) — może być krótszy, sprawdź postanowienie
  → Po upływie: zabezpieczenie upada

⚠️ PO WYGRANEJ zabezpieczenie też upada (art. 754¹ KPC): po 2 MIESIĄCACH od uprawomocnienia się
orzeczenia uwzględniającego roszczenie, chyba że uprawniony wniósł o czynności egzekucyjne (§ 1);
przy zajęciu i zarządzie przymusowym (art. 747 pkt 1 i 6), gdy w ciągu MIESIĄCA nie wniósł
o dalsze czynności egzekucyjne (§ 2)

⚠️ Weryfikuj art. 730–757 KPC w ELI (RZĄD 1).
```

### Nakaz zapłaty jako tytuł zabezpieczenia a wstrzymanie jego wykonania (art. 492 KPC)

Brzmienie: ✅ [VER: ELI DU/2026/468 (KPC t.j.), art. 492 i 820 — odczyt 2026-10-31, RZĄD 1]

| Jednostka | Treść | Skutek |
|---|---|---|
| art. 492 § 1 | nakaz zapłaty **z chwilą wydania** stanowi **tytuł zabezpieczenia**, wykonalny bez klauzuli | zabezpieczenie (np. zajęcie rachunku) bez odrębnego postanowienia |
| art. 492 § 2 | powód wskazuje sposób zabezpieczenia; **sąd na wniosek pozwanego może ograniczyć zabezpieczenie**; art. 742 odpowiednio | ochrona pozwanego przed nadmiernym zabezpieczeniem |
| art. 492 § 3 | nakaz z **weksla lub czeku** staje się **natychmiast wykonalny** po upływie terminu do zaspokojenia; po wniesieniu zarzutów sąd **na wniosek pozwanego może wstrzymać wykonanie nakazu** | dotyczy wykonalności (egzekucji) z § 3 |
| art. 820 § 2 | na wniosek dłużnika postępowanie **egzekucyjne** ulega zawieszeniu, jeżeli sąd wstrzymał wykonanie tytułu | wstrzymanie działa w egzekucji |

⛔ **Pytanie „czy wstrzymanie wykonania nakazu wekslowego blokuje zabezpieczenie na podstawie nakazu?”**
→ **Konkluzja domyślna: NIE.** Wstrzymanie z § 3 odnosi się do natychmiastowej wykonalności (egzekucji), a § 1 jest
odrębnym skutkiem — nakaz pozostaje tytułem zabezpieczenia. Ochroną pozwanego przed zabezpieczeniem jest **wniosek
o ograniczenie zabezpieczenia (art. 492 § 2)** oraz art. 742, a nie samo wstrzymanie wykonania. [wniosek z wykładni
systemowej § 1–3 i art. 820 § 2; orzecznictwo do sprawdzenia narzędziami — nie podawaj sygnatur z pamięci]
→ Odpowiedz wprost „nie” z tą podstawą; dopiero potem zastrzeżenie: jeżeli postanowienie o wstrzymaniu wyraźnie
obejmuje też zabezpieczenie, rozstrzyga jego treść.

---

## 6. POSTĘPOWANIE EGZEKUCYJNE

### Wszczęcie egzekucji

```
Wniosek do komornika (art. 797 KPC):
  □ Pisemny + tytuł wykonawczy (oryginał)
  □ Świadczenie, które ma być spełnione (art. 797 § 1); sposób egzekucji można wskazać, a bez wskazania dopuszczalne są
    wszystkie Z WYJĄTKIEM NIERUCHOMOŚCI — tę trzeba objąć wyraźnym wnioskiem (art. 799 § 1)
  □ Gdy z treści tytułu wynika upływ przedawnienia — dokument o przerwaniu jego biegu, inaczej odmowa wszczęcia
    bez wezwania do braków (art. 797 § 1¹, art. 804 § 2)
  □ Dane identyfikacyjne dłużnika (PESEL / KRS / NIP)

Wybór komornika (art. 10 u.k.s.):
  → Zasada rewiru: komornik właściwy wg miejsca zamieszkania/siedziby dłużnika
  → Wierzyciel może wybrać innego komornika, ale tylko z obszaru tej samej apelacji (pisemne oświadczenie
    o wyborze wraz z wnioskiem, ust. 3); wybrany przy zaległościach lub limitach wpływu odmawia (ust. 4)
  → WYJĄTKI (ust. 1 pkt 1–5): egzekucja z nieruchomości i sprawy z odpowiednim stosowaniem tych przepisów, wydanie
    i wprowadzenie w posiadanie nieruchomości, opróżnienie pomieszczeń → wyłącznie komornik właściwy wg KPC

Zawiadomienie dłużnika (art. 805 KPC):
  → Przy pierwszej czynności egzekucyjnej komornik doręcza zawiadomienie o
    wszczęciu egzekucji (treść tytułu, sposób egzekucji, pouczenia, odpis tytułu)
  → Od doręczenia tego zawiadomienia biegnie miesiąc na zapłatę z niższą opłatą
    3% (art. 27 ust. 2 u.k.k.) i termin dłużnika na zażalenie na klauzulę (art. 795 § 2)
```

### Sposoby egzekucji — szczegóły

```
Z RACHUNKU BANKOWEGO (art. 889–902 KPC):
  → Zawiadomienie banku → natychmiastowe zajęcie środków
  → Kwota wolna: 75% minimalnego wynagrodzenia za pracę w każdym miesiącu kalendarzowym, łącznie dla wszystkich rachunków
    oszczędnościowych, ROR i lokat jednej osoby fizycznej (art. 54 Prawa bankowego, t.j. 2026/38); nie obejmuje
    rachunku firmowego; świadczenia wyłączone od zajęcia — art. 890 § 1¹, art. 833 § 6 KPC

Z WYNAGRODZENIA ZA PRACĘ (art. 880–888 KPC):
  → Zawiadomienie pracodawcy
  → Limity zajęcia:
    Max ½ wynagrodzenia (pozostałe należności)
    Max 3/5 wynagrodzenia (alimenty)
  → Kwota wolna = minimalne wynagrodzenie za pracę netto (art. 87¹ § 1 pkt 1 KP; niepełny etat — proporcjonalnie, § 2);
    NIE dotyczy egzekucji alimentów — tam tylko granica 3/5

Z RUCHOMOŚCI (art. 844–879 KPC):
  → Zajęcie przez komornika, opis i szacowanie, sprzedaż
  → Dłużnik nie wybiera przedmiotu zajęcia: może żądać zawieszenia egzekucji z pozostałej części majątku, gdy jedna część
    oczywiście wystarcza (art. 799 § 2); ma wskazać rzeczy, do których prawa mają osoby trzecie (art. 847 § 2)

Z NIERUCHOMOŚCI (art. 921–1013 KPC):
  → Najdłuższa forma egzekucji
  → Wpis w KW o wszczęciu → opis i oszacowanie (rzeczoznawca)
  → Tryb sprzedaży (art. 952 w brzmieniu od 5.12.2025, Dz.U. 2025 poz. 1518): ZASADA —
    licytacja ELEKTRONICZNA; licytacja publiczna tylko gdy wierzyciel zażąda przed
    uprawomocnieniem się opisu i oszacowania (§ 2); egzekucje wszczęte przed 5.12.2025 —
    przepisy dotychczasowe (art. 2 tej ustawy); art. 986² uchylony
  → Licytacja I: cena wywołania = ¾ sumy oszacowania (art. 965)
  → Licytacja II: cena wywołania = ⅔ sumy oszacowania (art. 983)
  → Podział sumy: kolejność z art. 1025 KPC — weryfikuj w ELI (RZĄD 1)

Z WIERZYTELNOŚCI (art. 895–912 KPC):
  → Zajęcie wierzytelności u dłużnika dłużnika
  → Zakaz spełniania świadczenia bezpośrednio przez dłużnika
```

### Koszty egzekucji (u.k.k. — Dz.U. 2024 poz. 377)

> ⚠️ Weryfikuj aktualne stawki w u.k.k. w ELI (RZĄD 1).

```
Opłata egzekucyjna (od dłużnika):
  → 10% wyegzekwowanego świadczenia (art. 27 ust. 1 u.k.k., t.j. Dz.U. 2024 poz. 377)
  → 3%, gdy dłużnik wpłaci komornikowi w miesiąc od doręczenia zawiadomienia o wszczęciu egzekucji (art. 27 ust. 2)
  → Granice: opłaty stosunkowe w sprawie łącznie nie niższe niż 150 zł i nie wyższe niż 50 000 zł (art. 25 ust. 1); opłata
    minimalna zależnie od sposobu zaspokojenia 150 / 200 / 300 zł (art. 28)
  → Umorzenie na wniosek wierzyciela albo z powodu jego bezczynności (art. 824 § 1 pkt 4 KPC): co do zasady 5% pozostałego
    świadczenia OD WIERZYCIELA (wyjątki — art. 29)

Wniosek o obniżenie opłaty (art. 48 u.k.k.):
  → Termin: 7 dni od doręczenia postanowienia o pobraniu lub ustaleniu opłaty (art. 48 ust. 2)
  → Przesłanki: szczególne okoliczności dotyczące nakładu pracy komornika lub sytuacji majątkowej i dochodów dłużnika
  → Obniżona opłata: nie mniej niż ⅓ należnej i nie mniej niż 200 zł (art. 48 ust. 5); wniosek wolny od opłaty sądowej (ust. 4)
```

---

## 7. OBRONA DŁUŻNIKA

### Skarga na czynności komornika (art. 767 KPC)

```
Uprawniony: strona lub inna osoba, której prawa naruszono bądź zagrożono (§ 2)
Przedmiot: czynność komornika naruszająca przepisy postępowania
           ALBO zaniechanie dokonania czynności

Termin (§ 4): tydzień od dokonania czynności (obecny albo zawiadomiony o jej
        terminie); inaczej od zawiadomienia o dokonaniu, a bez zawiadomienia
        od powzięcia wiadomości
        Zaniechanie: tydzień od dnia, w którym skarżący dowiedział się,
        że czynność miała być dokonana
        (KOREKTA 2026-12-23: było „zaniechanie: brak terminu zawitego”;
        t.j. 2026/468, art. 767 § 4)
Wnosi się do komornika, który dokonał czynności lub jej zaniechał (§ 5)

Sąd: SR właściwy ze względu na siedzibę kancelarii komornika (§ 1)
Opłata: 50 zł (weryfikuj aktualny art. 25 KSCU)

⚠️ Skarga NIE wstrzymuje egzekucji ani zaskarżonej czynności (art. 767² § 2) — dołącz wniosek o zawieszenie (art. 821 § 1)
⚠️ Skarga NIE służy do kwestionowania zasadności egzekucji
   ani treści wyroku → do tego: powództwo opozycyjne
```

### Powództwo opozycyjne (art. 840 KPC)

```
Podstawy (art. 840 §1):
  → Pkt 1: przeczenie zdarzeniom, na których oparto klauzulę — zwłaszcza istnieniu obowiązku z tytułu NIEBĘDĄCEGO
    orzeczeniem sądu (np. aktu notarialnego) albo przejściu obowiązku
  → Pkt 3: małżonek dłużnika z klauzuli z art. 787 — świadczenie się nie należy
  → Pkt 2: zdarzenie po powstaniu tytułu (przy orzeczeniu sądu — także po zamknięciu rozprawy):
    - spłata (całkowita lub częściowa)
    - przedawnienie egzekwowanego roszczenia
    - potrącenie wierzytelności wzajemnej
    - zwolnienie z długu
    - niemożliwość świadczenia
  Uchylenie tytułu albo utrata jego mocy → nie powództwo, lecz umorzenie egzekucji (art. 824 § 1 pkt 5)

Sąd właściwy: rzeczowo SR / SO, miejscowo sąd, w którego okręgu prowadzi się egzekucję (art. 843 § 1);
  przed wszczęciem egzekucji — właściwość ogólna (§ 2); pozwanym jest wierzyciel
Wszystkie zarzuty możliwe do zgłoszenia podaj JUŻ W POZWIE — inaczej utrata (art. 843 § 3)
Wstrzymanie egzekucji: w pozwie wniosek o zabezpieczenie przez zawieszenie postępowania egzekucyjnego
  (art. 755 § 1 pkt 3); art. 820 § 2 dotyczy zawieszenia przez komornika, gdy sąd już wstrzymał wykonanie tytułu

Czego NIE można: ponownie badać orzeczenia sądu co do meritum (tytuł inny niż orzeczenie — można, pkt 1)
```

### Powództwo ekscydencyjne (art. 841 KPC)

```
Uprawniony: osoba trzecia, której prawa naruszono przez egzekucję
Cel: wyłączenie spod egzekucji składnika majątku
Termin: 1 miesiąc od dowiedzenia się o naruszeniu prawa (ZAWITY)
Sąd: SR / SO wg wartości sporu, w okręgu prowadzenia egzekucji (art. 843 § 1); wszystkie zarzuty w pozwie (§ 3)
Pozwany: wierzyciel, a gdy dłużnik zaprzecza prawu powoda — także dłużnik (§ 2)
Egzekucja administracyjna: najpierw odmowa wyłączenia przez organ, potem pozew w 14 dni (art. 842)
```

---

## 8. UGODA I MEDIACJA

```
Mediacja (art. 183¹ i n. KPC):
  → Możliwa przed wszczęciem i w toku postępowania sądowego
  → Ugoda przed mediatorem: po zatwierdzeniu ma moc ugody sądowej; zatwierdzona
    przez nadanie klauzuli wykonalności = tytuł WYKONAWCZY (art. 183¹⁴ § 2, 183¹⁵ § 1 KPC)
  → Ugoda sądowa = tytuł egzekucyjny (art. 777 § 1 pkt 1 KPC); do egzekucji
    potrzebna klauzula wykonalności (art. 776 KPC)
  → Od 1.03.2026 (2025/1172): sprawy z umów o roboty budowlane (art. 458² § 1 pkt 5) —
    sąd OBOWIĄZKOWO kieruje do mediacji przed posiedzeniem przygotowawczym/pierwszą
    rozprawą (art. 458³ᵃ; nie w postępowaniu upominawczym/EPU/nakazowym przed sprzeciwem/
    zarzutami; tylko sprawy wszczęte po 1.03.2026 — art. 14 ust. 7); nieuzasadniona odmowa
    mediacji — art. 103 § 3 pkt 1¹ (koszty; w sprawach wszczętych przed 1.03.2026 art. 103
    w dawnym brzmieniu — art. 14 ust. 6)
(KOREKTA 2026-12-16: było „Ugoda przed mediatorem = tytuł egzekucyjny po zatwierdzeniu
 (art. 777 §1 pkt 4)”; „Ugoda sądowa = tytuł egzekucyjny bez klauzuli (art. 777 §1 pkt 3)”;
 t.j. KPC 2026/468)
  → Ugoda pozasądowa = zwykła umowa — NIE jest tytułem egzekucyjnym
```

---

## 9. KOSZTY SĄDOWE (KSCU — t.j. Dz.U. 2025 poz. 1228; poprzedni t.j. 2024/959 nieaktualny)

> ⚠️ Weryfikuj aktualne stawki w KSCU w ELI (RZĄD 1).

| Tryb | Opłata |
|---|---|
| Tryb upominawczy / zwykły / gospodarczy / uproszczony | do 20 000 zł — opłata stała 30–1000 zł według progów (art. 13 ust. 1); ponad 20 000 zł — 5%, nie więcej niż 100 000 zł (art. 13 ust. 2, od 23.09.2025); konsument, czynności bankowe ponad 20 000 zł — 1000 zł (art. 13a) |
| Tryb nakazowy | ¼ opłaty jak wyżej (art. 19 ust. 2 pkt 1); zarzuty pozwanego — ¾, konsument najwyżej 750 zł (ust. 4) |
| EPU | ¼ opłaty jak wyżej (art. 19 ust. 2 pkt 2) |
| Klauzula wykonalności | orzeczenie sądu, ugoda sądowa, nakaz zapłaty — bez opłaty; przypadki z art. 71 — 50 zł (zob. sekcja 4) |
| Skarga na komornika | 50 zł |

---

## 10. DOWODY

| Teza | Dowód | Źródło | Siła | Luka | Działanie |
|---|---|---|---|---|---|
| Istnienie długu | Umowa, faktura, wyciąg bankowy | strony | wysoka | brak umowy pisemnej | zeznania + e-maile |
| Doręczenie wezwania | Potwierdzenie odbioru, zwrotka | poczta | wysoka | odmowa odbioru | awizo = doręczenie |
| Brak zapłaty | Wyciąg bankowy / oświadczenie | bank | wysoka | wpłata gotówkowa | świadkowie |
| Majątek dłużnika | KRS, KW, ZUS, US | rejestry | wysoka | ukryty majątek | skarga pauliańska |
| Spłata (obrona) | Potwierdzenie przelewu | bank | wysoka | — | zarzut potrącenia |

---

## 11. STRATEGIA

### Perspektywa wierzyciela

1. Wybierz optymalny tryb postępowania (schemat decyzyjny powyżej).
2. Sprawdź majątek dłużnika przed wniesieniem pozwu (KRS, KW, adresy).
3. Rozważ zabezpieczenie jeśli ryzyko ucieczki majątku.
4. Złóż wniosek egzekucyjny jednocześnie z kilkoma sposobami egzekucji.
5. Przy braku majątku → rozważ skargę pauliańską (art. 527 KC), a gdy dłużnikiem jest sp. z o.o. i egzekucja bezskuteczna — odpowiedzialność członków zarządu (art. 299 KSH); spółka osobowa — klauzula przeciwko wspólnikowi (art. 778¹ KPC).

### Pozwany z nakazem zapłaty w postępowaniu upominawczym (sprzeciw)

Termin, tryb i wyjątki dla EPU → `view JUR:pisma-proste-spa-sprzeciw`. W treści sprzeciwu:

1. Zakres zaskarżenia i zarzuty (art. 480³ § 2 KPC); data doręczenia i zachowanie terminu.
2. Powód-przedsiębiorca przeciwko konsumentowi: ma powołać wszystkie twierdzenia i dowody w pozwie (art. 458¹⁵ § 1 KPC), a spóźnione podlegają pominięciu, chyba że uprawdopodobni, że nie mógł ich powołać wcześniej albo że potrzeba wynikła później (§ 4). Pozwany konsument wnosi o pominięcie takich dowodów, zwłaszcza gdy przy pozwie brakuje umowy, wykazu wierzytelności albo dowodu wymagalności.
3. Przedawnienie: daty końca każdego terminu, który wchodzi w grę (także krótszego, z uzasadnieniem kwalifikacji umowy), osobno dla każdej raty; początek biegu (art. 120 § 1 KC). Wobec konsumenta skutek wynika z ustawy (art. 117 § 2¹ KC): napisz, że sąd uwzględnia go bez zarzutu.
4. Przed zarzutem o próbie polubownej sprawdź art. 458¹⁶ KPC (koszty przy zaniechaniu próby przez przedsiębiorcę).
5. Na wniosek strony sąd stwierdza postanowieniem utratę mocy nakazu (art. 505 § 3 KPC); sama utrata mocy następuje z ustawy (§ 2). Wystarczy wniosek, bez osobnego wywodu.
6. Powód z przelewu: wierzytelność stwierdzona pismem wymaga przelewu stwierdzonego pismem (art. 511 KC); niepodpisany wyciąg albo brak wykazu tego nie dowodzi.
7. Rat, których klient nie zapłacił, nie wyróżniaj osobnym punktem pisma: chronią je zarzuty obejmujące całość, a słabość opisz tylko w części roboczej.
8. Strona bez pełnomocnika: żądanie rozprawy także w jej nieobecności (art. 209 KPC).

### Perspektywa dłużnika

1. Sprawdź przedawnienie roszczenia stwierdzonego tytułem (co do zasady 6 lat, świadczenia okresowe należne w przyszłości 3 lata — art. 125 KC). Zarzut zgłoszony komornikowi nie kończy egzekucji: potrzebne powództwo opozycyjne (art. 840 § 1 pkt 2 KPC). Wyjątek: gdy przedawnienie wynika z treści tytułu, a wierzyciel nie dołączył dokumentu o przerwaniu biegu, komornik odmawia wszczęcia (art. 804 § 2, art. 797 § 1¹).
2. Zapłać komornikowi w ciągu miesiąca od doręczenia zawiadomienia → niższa opłata komornicza (3% zamiast 10%).
3. Kwestionuj podstawy tytułu → powództwo opozycyjne (nie skarga na komornika).
4. Gdy egzekucja z jednej części majątku (np. z wynagrodzenia) oczywiście wystarcza — wniosek o zawieszenie egzekucji z pozostałej, np. z nieruchomości (art. 799 § 2 KPC).

---

## 12. QUALITY GATE

- [ ] Termin przedawnienia roszczenia sprawdzony?
- [ ] Właściwy tryb postępowania dobrany (nakazowy / upominawczy / EPU / zwykłe)?
- [ ] Opłaty sądowe obliczone (KSCU zweryfikowane w ISAP)?
- [ ] Dłużnik ma majątek — zidentyfikowany przed wszczęciem?
- [ ] Zabezpieczenie roszczeń rozważone?
- [ ] Nowelizacja KPC z 01.03.2026 uwzględniona?

---

## 13. OUTPUT

1. Stan faktyczny; 2. Kwalifikacja trybu; 3. Stan prawny (Dz.U. z ISAP); 4. Terminy (przedawnienie, termin do wniesienia środka); 5. Matryca dowodowa; 6. Analiza ryzyk; 7. Strategia; 8. Koszty (sądowe + komornicze); 9. Rekomendacja; 10. Kontrola ISAP/temporalności.

---

## ŹRÓDŁA ONLINE

- KPC: https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000468
- KSCU: https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250001228
- u.k.k.: https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240000377
- Ustawa o komornikach: https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000881
- EPU (e-sąd): https://www.e-sad.gov.pl
- Licytacje komornicze: https://licytacje.komornik.pl
- NBP (stopa referencyjna): https://nbp.pl
