# mod-ustawa-sygnalisci — Ochrona Sygnalistów [PERSPEKTYWA PROCESOWA]

**Akt:** USygn (ustawa o ochronie sygnalistów) — Dz.U. 2024 poz. 928 (akt pierwotny, bez t.j.; bez zmian w ELI na 2026-11-14).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-11-14 (W-1: terminy i progi porównane z t.j.).
**Stan prawny na dzień:** 2026-11-14 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Zakres modułu:** SYGNALISTA jako podmiot chroniący swoje prawa — zgłoszenie, kanały, ochrona przed odwetem, roszczenia, pisma procesowe.
**Wersja kanoniczna dla compliance pracodawcy / CMS / ISO 37301:** `dr-15` → `mod-ustawa-sygnalisci.md`
**Świadome utrzymanie dwóch wersji:** TAK — zakresy się nie pokrywają; tu perspektywa procesowo-pracownicza, w DR-15 perspektywa compliance pracodawcy.

**Status:** moduł klasy kancelaryjnej
**Źródło weryfikacji:** Ustawa o ochronie sygnalistów — Dz.U. 2024 poz. 928 (w życie: 25.09.2024)
**Data weryfikacji online:** 2026-06-05
**Zasada:** Każde brzmienie przepisu przed powołaniem → isap.sejm.gov.pl

---

## ⚡ ALERT — NOWA USTAWA OD 25.09.2024

```
Ustawa z 14.06.2024 r. o ochronie sygnalistów (Dz.U. 2024 poz. 928)
  → Implementacja Dyrektywy UE 2019/1937
  → W życie: 25.09.2024; zgłoszenia zewnętrzne (rozdział 4) — 25.12.2024 (art. 64). Podmioty
    50–249 osób nie mają odrębnego, późniejszego terminu
  → Nie zastąpiła przepisów odrębnych o szczególnym trybie zgłoszeń — działają obok (art. 10)
```

---

## 1. CORE

### Zakres tego modułu (DR-05)
Ochrona sygnalisty zgłaszającego naruszenia: dobór kanału zgłoszenia (wewnętrzny / zewnętrzny / publiczny), prawa sygnalisty wobec organu i pracodawcy, ochrona przed działaniami odwetowymi (roszczenia, domniemanie), ścieżka procesowa gdy doszło do odwetu, pisma: zgłoszenie zewnętrzne do RPO lub właściwego organu publicznego, pozew o odszkodowanie, zawiadomienie o przestępstwie.

### Akty

| Akt | Dz.U. |
|---|---|
| Ustawa o ochronie sygnalistów | Dz.U. 2024 poz. 928 |
| Dyrektywa UE 2019/1937 | wdrożona tą ustawą; nie stosuje się wprost do pracodawcy prywatnego — służy wykładni prounijnej |

---

## 2. INTAKE

```
□ Jaki rodzaj naruszenia: korupcja / prawo podatkowe / ochrona środowiska /
  zamówienia publiczne / ochrona konsumentów / usługi finansowe / AML / inne?
  ⚠️ POPRAWKA KRYTYCZNA 2026-07-27 (FAZA 3E/ZASADA 14, ta sama poprawka
  co w dr-15-compliance-iso-governance-audyt/modules/mod-ustawa-sygnalisci.md): PRAWO PRACY, WŁĄCZNIE Z BHP,
  ZOSTAŁO WPROST USUNIĘTE Z ZAMKNIĘTEGO KATALOGU na etapie senackim,
  mimo że pierwotny projekt MRPiPS je zawierał (potwierdzone: inforlex.pl,
  forbes.pl, sygnalista24.info). W TYM MODULE (perspektywa pracownicza)
  to ZNACZY: pracownik zgłaszający WYŁĄCZNIE naruszenie prawa pracy/BHP
  (bez elementu z innej dziedziny katalogu, np. korupcji) NIE korzysta
  z trybu/ochrony TEJ ustawy — ma inną, wcześniejszą podstawę ochrony
  przed odwetem (art. 18³ᵉ KP), oraz zwykłą skargę
  pracowniczą do PIP (NIE tryb "sygnalisty")
□ Czy naruszenie mieści się w zakresie dyrektywy/ustawy (katalog art. 3 —
  BEZ prawa pracy/BHP, patrz wyżej)?
□ Czy informacja nie jest wyłączona z ustawy (art. 5: informacje niejawne, tajemnica zawodów medycznych
  i prawniczych, narada sędziowska, tajemnica postępowania przygotowawczego, zamówienia obronne)?
□ Który kanał zgłoszenia wybrać: wewnętrzny (pracodawca) / zewnętrzny (organ) / jawny?
□ Czy nastąpiły już działania odwetowe (zwolnienie, pominięcie awansu, szykana)?
□ Jaki status prawny sygnalisty: pracownik / zleceniobiorca / samozatrudniony / b. pracownik?
□ Czy sygnalista chce ujawnić tożsamość czy działać anonimowo?
□ Czy zachodzi ryzyko przedawnienia roszczenia pracowniczego?
```

---

## 3. PROCEDURA

### Kanały zgłoszenia (ścieżka sygnalisty)

```
WEWNĘTRZNY (do pracodawcy):
  → Procedurę wewnętrzną musi mieć podmiot, na rzecz którego 1 stycznia lub 1 lipca pracuje zarobkowo ≥ 50 osób
    (etaty i osoby na innej podstawie; art. 23 ust. 1–2); bez progu: usługi finansowe, AML, bezpieczeństwo
    transportu, ochrona środowiska w zakresie aktów UE z załącznika do dyrektywy (ust. 3); nie dotyczy
    jednostek gmin i powiatów poniżej 10 000 mieszkańców (ust. 5)
  → Termin: 7 dni na potwierdzenie przyjęcia + 3 miesiące na informację
    o podjętych działaniach (weryfikuj w ustawie — ISAP)
  → Zgłoszenia przyjmują i weryfikują wyłącznie osoby z PISEMNYM upoważnieniem podmiotu prawnego, zobowiązane
    do tajemnicy także po ustaniu zatrudnienia (art. 27 ust. 2)
  → Kandydat dostaje informację o procedurze wraz z rozpoczęciem rekrutacji lub negocjacji przed umową (art. 24 ust. 6)
  → Sygnalista NIE ma obowiązku korzystania z kanału wewnętrznego

ZEWNĘTRZNY (do organów publicznych, ZALEŻNIE OD DZIEDZINY naruszenia):
  → RPO (bip.brpo.gov.pl) — przyjmuje zgłoszenia z dziedzin art. 3 ust. 1 pkt 1–16, wstępnie weryfikuje i
    przekazuje organowi właściwemu (art. 31 ust. 1 pkt 2); sam rozpatruje tylko pkt 17 (konstytucyjne
    wolności i prawa), gdy żaden inny organ nie jest właściwy (pkt 3)
  → ⚠️ PIP — NIE dla prawa pracy/BHP jako takiego w TRYBIE SYGNALISTY
    (patrz poprawka wyżej) — właściwa tylko dla ODWETU związanego z
    zatrudnieniem (mobbing/degradacja za zgłoszenie INNEJ dziedziny)
  → UOKiK — ochrona konsumentów / nieuczciwa konkurencja (TYLKO interes
    zbiorowy/publiczny, nie spory indywidualne)
  → KNF — sektor finansowy, w tym AML
  → inne organy branżowe (UODO, GIOŚ i in.) — weryfikuj właściwość wg
    dziedziny z katalogu art. 3

KANAŁ JAWNY (ujawnienie publiczne):
  → Ochrona przysługuje (art. 51), gdy sygnalista dokonał zgłoszenia wewnętrznego, a potem
    zewnętrznego, albo od razu zewnętrznego, a w terminie nie podjęto działań następczych ani nie
    przekazano informacji zwrotnej; ujawnienie od razu — tylko w wypadkach z art. 51 ust. 2
  → Informacja przekazana bezpośrednio do PRASY (gdy stosuje się Prawo prasowe) nie jest objęta
    ochroną z art. 51 i 52 (art. 53)
```

### Ochrona sygnalisty — zakres

```
ZAKAZ DZIAŁAŃ ODWETOWYCH (art. 11–12 ustawy):
  → Zakaz zwolnienia, degradacji, pominięcia awansu
  → Zakaz szykanowania, izolacji, mobbingu
  → Warunek ochrony (art. 6): uzasadnione podstawy, by sądzić, że informacja jest prawdziwa i dotyczy naruszenia prawa
  → DOMNIEMANIE (art. 12 ust. 3; poza stosunkiem pracy odpowiednio — art. 13 ust. 1): działanie po zgłoszeniu = działanie odwetowe (ciężar obalenia na pracodawcy)

OCHRONA TOŻSAMOŚCI (art. 8):
  → Dane sygnalisty: objęte ochroną — nie ujawnia się bez zgody
  → Wyjątek: konieczny i proporcjonalny obowiązek prawny w postępowaniu wyjaśniającym organu, przygotowawczym
    lub sądowym, z uprzednim powiadomieniem sygnalisty (art. 8 ust. 2–3)

ODPOWIEDZIALNOŚĆ KARNA (grzywna, ograniczenie albo pozbawienie wolności):
  → Utrudnianie lub uniemożliwianie zgłoszenia: do roku; z przemocą, groźbą bezprawną lub podstępem — do 3 lat (art. 54)
  → Odwet wobec sygnalisty, osoby pomagającej lub powiązanej: do 2 lat; uporczywie — do 3 lat (art. 55)
  → Ujawnienie tożsamości tych osób wbrew ustawie: do roku (art. 56)

OCHRONA MAJĄTKOWA SYGNALISTY (przy działaniach odwetowych):
  → Odszkodowanie nie niższe niż JEDNO przeciętne miesięczne wynagrodzenie w gospodarce narodowej
    z poprzedniego roku LUB zadośćuczynienie (art. 14)
  → Przywrócenie do pracy — na zasadach Kodeksu pracy

RYZYKO SYGNALISTY: świadome zgłoszenie nieprawdy → odszkodowanie lub zadośćuczynienie dla poszkodowanego
  (art. 15); wiedza, że do naruszenia nie doszło → grzywna, ograniczenie wolności albo pozbawienie wolności do 2 lat (art. 57)
```

---

## 4. DOWODY

| Teza | Dowód | Źródło | Siła | Luka | Działanie |
|---|---|---|---|---|---|
| Złożenie zgłoszenia | Potwierdzenie przyjęcia / UPO | organ/pracodawca | wysoka | — | zachowaj kopię ze znacznikiem czasu |
| Działanie odwetowe po zgłoszeniu | Data zgłoszenia vs data działania odwetowego | korespondencja | wysoka | związek przyczynowy | dokumentuj chronologię |
| Naruszenie prawa (treść zgłoszenia) | Dokumenty, e-maile, screenshoty | wnioskodawca | wysoka | brak dostępu | wnioskuj o zabezpieczenie |
| Uzasadnione podstawy, by uznać informację za prawdziwą (art. 6) | Okoliczności powzięcia wiedzy, źródła informacji | pośredni | średnia | subiektywne | zeznania świadków |

---

## 5. STRATEGIA

### Dla sygnalisty

1. Zbierz dowody naruszenia ZANIM złożysz zgłoszenie — po zgłoszeniu dostęp może być utrudniony.
2. Zachowaj potwierdzenie złożenia z datą.
3. Dokumentuj każde działanie pracodawcy po zgłoszeniu — domniemanie odwetu działa na korzyść.
4. Kanał zewnętrzny to RPO albo organ publiczny właściwy w dziedzinie z art. 3 (art. 2 pkt 6 i 17);
   daje ochronę bez wcześniejszego zgłoszenia wewnętrznego. ⛔ Zgłoszenie do PIP naruszenia samego prawa pracy
   lub BHP NIE jest zgłoszeniem w rozumieniu ustawy — art. 3 ust. 1 nie wymienia tej dziedziny.
5. Pozew o odszkodowanie → `pisma-procesowe-v3` (pismo złożone, wątek pracowniczy + ustawa).

---

## 6. QUALITY GATE / OUTPUT

**Quality gate:** Naruszenie w zakresie ustawy? Właściwy kanał wybrany? Uzasadnione podstawy co do prawdziwości informacji (art. 6)? Aktualna ustawa z ISAP? Termin nie upłynął?

**Output:** 1. Kwalifikacja (zakres naruszenia / kanał); 2. Procedura zgłoszenia; 3. Ochrona sygnalisty; 4. Działania odwetowe (dowody i roszczenia); 5. Rekomendacja + ewentualne pisma.

**Powiązania:**
- `dr-04` → `mod-KP-prawo-pracy` — zwolnienie, roszczenia pracownicze
- `dr-04` → `mod-ustawa-PIP-inspekcja-pracy` — skarga pracownicza i kontrola przestrzegania prawa pracy, także po odwecie; PIP nie jest kanałem zewnętrznym dla naruszeń prawa pracy
- `dr-04` → `mod-KP-naduzycia-pracodawcy-limity-kary-degradacja` (dodane
  2026-07-17) — GDY odwet wobec sygnalisty przybiera formę DEGRADACJI:
  ten moduł (DR-05) dostarcza domniemanie odwetu, tamten (DR-04) dostarcza
  analizę formalnej poprawności samego trybu degradacji (wypowiedzenie
  zmieniające art. 42 KP vs próba zamaskowania kary porządkowej poza
  zamkniętym katalogiem art. 108 KP) — stosuj oba łącznie
- `pisma-procesowe-v3` — pozew o odszkodowanie za odwet, zawiadomienie do RPO
- `dr-04-prawo-pracy-zus-swiadczenia/modules/mod-klasyfikacja-naruszen-bhp-prawa-pracy.md` — GDZIE ZGŁOSIĆ
  naruszenie BHP/prawa pracy, skoro NIE w trybie sygnalisty (dodano 2026-07-27)
- `dr-15` → `mod-ustawa-sygnalisci.md` — perspektywa compliance pracodawcy / CMS / ISO 37301

**Źródła:**
- https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240000928
- https://bip.brpo.gov.pl (zgłoszenia sygnalistów)
- https://pip.gov.pl
