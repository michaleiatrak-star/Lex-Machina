# MODUŁ SHARED-ABUSIVE — KLAUZULE ABUZYWNE UE/PL
## Analizator Umów v1 · Silnik Niezależny

> **Wczytaj gdy:** analiza regulaminów, SaaS, marketplace, e-commerce, OWU,
> platform cyfrowych, umów z konsumentami, klauzul B2B data-sharing.
> Może działać NIEZALEŻNIE od głównej analizy — wywołaj bezpośrednio.
> Priorytet: regulaminy + SaaS + marketplace + treść cyfrowa + IoT/Data.

> ⛔ HARD GATE — każdy przepis, numer wpisu UOKiK i sygnatura orzeczenia
> MUSZĄ być zweryfikowane online przed powołaniem.
>
> ```
> Podstawy PL:    isap.sejm.gov.pl → KC → art. 385¹–385³ (aktualne brzmienie)
> Rejestr UOKiK:  rejestr.uokik.gov.pl → wyszukaj frazę klauzuli
>                 ⚠️ od 18.04.2026 wyłącznie baza zanonimizowana/informacyjna
>                 (utracił charakter ustawowy — szczegóły: SKILL.md, Zasada 1-2).
>                 Dla spraw PO 17.04.2016 → tylko decyzje UOKiK poniżej, nie rejestr.
> Decyzje UOKiK:  uokik.gov.pl/decyzje-i-postanowienia
> Dyrektywy UE:   eur-lex.europa.eu (93/13/EWG, 2019/770, 2019/771, 2019/2161)
> Data Act:       eur-lex.europa.eu → 2023/2854 (stosowanie od 12.09.2025)
> DSA/DMA:        eur-lex.europa.eu → 2022/2065, 2022/1925
> Orzecznictwo:   orzeczenia.ms.gov.pl (XVII AmC SOKiK) · sn.pl · curia.europa.eu
> ```

---

## AB.1 METODOLOGIA — FORMAT TABELI WYNIKOWEJ

```
Dla KAŻDEJ klauzuli podejrzanej lub wskazanej generuj:

┌────────────────────────────────────────────────────────────────────┐
│  KLAUZULA: [treść lub opis]                                        │
├───────────────┬────────────────────────────────────────────────────┤
│ ABUZYWNA      │ TAK / NIE / WĄTPLIWA                               │
│ PODSTAWA      │ [przepis: art. 385¹ KC / art. X dyrektywy Y]      │
│ REJESTR UOKIK │ [numer wpisu lub "nie znaleziono — ver. online"]   │
│ ORZECZNICTWO  │ [sygnatura SN/TSUE/SA lub "weryfikuj sn.pl"]       │
│ RYZYKO 0–100  │ [liczba] + poziom: NISKI/ŚREDNI/WYSOKI/KRYTYCZNY   │
│ SKUTEK PRAWNY │ bezskuteczna / nieważna (art. 58 KC) / ryzyko dec. │
│ REKOMENDACJA  │ [gotowe alternatywne brzmienie lub "usuń"]         │
└───────────────┴────────────────────────────────────────────────────┘

SKALA RYZYKA:
  0–25:   NISKI — niestandardowa, ale nie wprost zakazana
  26–50:  ŚREDNI — może być uznana za abuzywną, ryzyko UOKiK
  51–75:  WYSOKI — zbieżna z rejestrem UOKiK lub narusza dyrektywę
  76–100: KRYTYCZNY — nieważna / decyzja UOKiK / wyrok TSUE wprost
```

---

## AB.2 PODSTAWA PL — KC ART. 385¹–385³

> Weryfikuj: ELI (RZĄD 1) → KC Dz.U. 2026 poz. 795 t.j. ze zm.

### Definicja klauzuli abuzywnej (art. 385¹ §1 KC)
> Art. 385¹–385³ KC stosuje się też do osoby fizycznej zawierającej umowę związaną z jej
> działalnością gospodarczą, gdy z treści umowy wynika brak charakteru zawodowego (art. 385⁵ KC;
> przepisy konsumenckie rozdz. 4, 5a i 5b u.p.k.: art. 7aa). Nie odrzucaj takiej umowy jako „B2B”.
```
Postanowienie umowne nieuzgodnione indywidualnie = ABUZYWNE gdy:
  (1) kształtuje prawa i obowiązki konsumenta SPRZECZNIE Z DOBRYMI OBYCZAJAMI
  AND
  (2) RAŻĄCO NARUSZA interesy konsumenta

WYJĄTKI od oceny abuzywności (art. 385¹ §1 KC):
  → postanowienia określające GŁÓWNE ŚWIADCZENIA stron (cena, wynagrodzenie)
     ... pod warunkiem że zostały sformułowane w sposób JEDNOZNACZNY
     ⚠️ Uwaga: TSUE i SN rozszerzają ocenę na postanowienia dotyczące ceny
     gdy sposób ustalania ceny jest niejasny (klauzule indeksacyjne — linia frankowa)

SZARA LISTA (art. 385³ KC — 23 typy klauzul domniemanie abuzywnych):
  Weryfikuj aktualną listę w ELI (RZĄD 1) → KC → art. 385³

Najczęstsze w SaaS/marketplace/e-commerce:
  pkt 14 → pozbawienie wyłącznie konsumenta prawa rozwiązania, odstąpienia lub wypowiedzenia
  pkt 23 → sąd właściwy dla siedziby przedsiębiorcy (nie konsumenta)
  pkt 2  → wyłączenie lub istotne ograniczenie odpowiedzialności za niewykonanie
  pkt 10 → prawo do jednostronnej zmiany bez ważnego powodu
  pkt 20 → prawo do podwyższenia ceny bez prawa odstąpienia
  pkt 16 → zapłata przez wyłącznie konsumenta sumy na wypadek rezygnacji z umowy
  pkt 17 → rażąco wygórowana kara umowna lub odstępne
  pkt 21 → uzależnienie odpowiedzialności od osób trzecich lub uciążliwych formalności
  pkt 18 → automatyczne przedłużenie umowy na czas oznaczony przy rażąco krótkim terminie na sprzeciw
  
→ Weryfikuj numery pkt. w aktualnym tekście KC!
```

---

## AB.3 DYREKTYWA 93/13/EWG — STANDARD UE

```
Dyrektywa Rady 93/13/EWG z 5 kwietnia 1993 r.
  → eur-lex.europa.eu → CELEX:31993L0013

Aneks 1: wzorcowa lista klauzul potencjalnie abuzywnych (nie wiążąca)
Obowiązek badania z urzędu: sąd MUSI badać abuzywność z urzędu (TSUE C-618/10)

Kluczowe wyroki TSUE — weryfikuj na curia.europa.eu:
  C-618/10 Banco Español:   sąd bada abuzywność z urzędu
  C-26/13 Kásler:            klauzule indeksacyjne mogą dotyczyć świadczeń głównych
  C-260/18 Dziubak:          skutek abuzywności — nieważność umowy frankowej
  C-520/21 Bank M.:          bank bez prawa do wynagrodzenia za kap. po unieważnieniu
  
⚠️ Każda sygnatura: weryfikuj URL w curia.europa.eu przed powołaniem.
```

---

## AB.4 DYREKTYWA OMNIBUS (2019/2161) — NOWE STANDARDY

```
Dyrektywa 2019/2161 z 27.11.2019 r.
  → eur-lex.europa.eu → CELEX:32019L2161
  → Implementacja PL: ustawa z 1.12.2022, wejście w życie 01.01.2023
  → Dz.U. 2022 poz. 2581 (weryfikuj aktualny stan w ELI (RZĄD 1))

NOWE OBOWIĄZKI INFORMACYJNE (klauzule ryzyka):
  □ Obowiązek podania NAJNIŻSZEJ CENY z ostatnich 30 dni przed obniżką
     → podstawa: art. 4 ust. 2 ustawy o informowaniu o cenach towarów i usług (Dz.U. 2023 poz. 168); towar w ofercie
       krócej niż 30 dni i szybko psujący się: art. 4 ust. 3–4; dotyczy też reklamy z ceną (ust. 5)
     → brak informacji = klauzula wprowadzająca w błąd
  □ Zakaz FAŁSZYWYCH OPINII w marketplace: tylko od osób, które produktu używały lub go nabyły
  □ UJAWNIENIE PŁATNEGO PLASOWANIA wyników wyszukiwania
  □ Przejrzystość ALGORYTMÓW cenowych (dynamiczne ceny)
  □ Marketplace: ujawnienie czy sprzedawca jest przedsiębiorcą czy prywatną osobą

SANKCJE (Omnibus — weryfikuj w ustawie o prawach konsumenta, PNPU i ustawie o informowaniu o cenach):
  → Najniższa cena z 30 dni: kara do 20 000 zł, a przy co najmniej 3 naruszeniach w 12 miesięcy do 40 000 zł;
    decyzja wojewódzkiego inspektora Inspekcji Handlowej (art. 6 ustawy o informowaniu o cenach)
  → Kara dla przedsiębiorcy: do 10% obrotu z roku poprzedniego (art. 106 ustawy o ochronie konkurencji i konsumentów; Prezes UOKiK)
  → Naruszenia unijne (CPC): dyrektywa wymaga, by maksymalna grzywna wynosiła CO NAJMNIEJ 4% rocznego obrotu w państwach,
    których dotyczy naruszenie; w Polsce stosuje się pułap 10% z wiersza wyżej
  → Weryfikuj aktualne kwoty: web_search "Omnibus kara UOKiK 2024 2025 ustawa"

KLAUZULE SZCZEGÓLNEGO RYZYKA (Omnibus × KC):
  ⚠️ Brak informacji o najniższej cenie 30-dniowej → naruszenie + ryzyko UOKiK
  ⚠️ "Opinie zweryfikowane" bez systemu weryfikacji → wprowadzanie w błąd
  ⚠️ Automatyczne odnowienie subskrypcji bez przypomnienia — ⚠️
    POPRAWIONE 2026-08-08 (FAZA 3E/ZASADA 14): poprzednia wersja
    BŁĘDNIE cytowała "art. 17a u.p.k." jako podstawę — TEN przepis
    DOTYCZY CAŁKOWICIE INNEJ kwestii (zakaz przyjmowania płatności
    przed upływem terminu odstąpienia przy sprzedaży podczas
    wycieczki/pokazu).

    ✅ ROZSTRZYGNIĘTE 2026-08-09 (na żądanie użytkownika — zbadanie
    otwartej flagi): NIE ISTNIEJE pojedynczy, konkretny przepis
    nakładający OGÓLNY obowiązek przypomnienia przed KAŻDYM
    automatycznym odnowieniem — OBOWIĄZEK wynika z KOMBINACJI trzech
    ODRĘBNYCH mechanizmów, w zależności od TYPU umowy:
    (1) ⭐⭐ PRAKTYKA ADMINISTRACYJNA UOKiK (główna, ogólna podstawa):
        automatyczne przedłużenie BEZ uprzedniego poinformowania
        konsumenta o zbliżającym się końcu umowy KWALIFIKOWANE jest
        jako NIEUCZCIWA PRAKTYKA RYNKOWA naruszająca zbiorowe
        interesy konsumentów — PRECEDENSOWA decyzja Prezesa UOKiK
        (Delegatura Kraków) nr RKR-52/13 z 30.12.2013 r.: "to
        PRZEDSIĘBIORCA powinien sygnalizować konsumentowi upływ
        terminu umowy" — TA decyzja jest WCIĄŻ CYTOWANYM punktem
        odniesienia w praktyce (potwierdzone źródłami z 2017-2026) —
        SKUTEK naruszenia: kara administracyjna UOKiK, NIE
        automatyczna nieważność klauzuli
    (2) OGÓLNA DOKTRYNA KLAUZUL ABUZYWNYCH (art. 385¹ KC) — klauzula
        automatycznego przedłużenia BEZ odpowiedniego uprzedzenia
        MOŻE być RÓWNOLEGLE zakwalifikowana jako niedozwolone
        postanowienie umowne (sprzeczność z dobrymi obyczajami,
        rażące naruszenie interesów konsumenta) — a gdy umowa
        na CZAS OZNACZONY przedłuża się, o ile konsument nie złoży sprzeciwu
        w rażąco krótkim terminie — WPROST art. 385³ pkt 18 KC
    (2a) INFORMACJA PRZED UMOWĄ NA ODLEGŁOŚĆ LUB POZA LOKALEM: art. 12 ust. 1 pkt 16 u.p.k. —
        sposób i przesłanki wypowiedzenia umowy, która ma ulegać automatycznemu przedłużeniu
    (3) ⭐ PRAWO TELEKOMUNIKACYJNE — SPECYFICZNY, WĘŻSZY, ALE
        NAJMOCNIEJSZY reżim DLA USŁUG TELEKOMUNIKACYJNYCH: automatyczne
        przedłużenie jest dopuszczalne, ale abonent może wtedy wypowiedzieć
        umowę W KAŻDYM CZASIE z MIESIĘCZNYM okresem wypowiedzenia, płacąc
        tylko za usługi (art. 302 ust. 1 PKE); dostawca MUSI uprzedzić o tym
        na trwałym nośniku nie później niż 30 dni przed upływem okresu
        umowy (art. 302 ust. 2 PKE, Dz.U. 2024 poz. 1221) — TO SUROWSZY reżim niż ogólna
        zasada UOKiK/KC, ALE OGRANICZONY do sektora TELEKOMUNIKACYJNEGO
    ⭐ WNIOSEK PRAKTYCZNY: PRZY OCENIE konkretnej klauzuli
      subskrypcyjnej — NAJPIERW sprawdź, czy dotyczy USŁUG
      TELEKOMUNIKACYJNYCH (wtedy stosuj SUROWSZY reżim z pkt 3) —
      DLA POZOSTAŁYCH branż (streaming, siłownie, prasa itd.) —
      OPIERAJ SIĘ na KOMBINACJI pkt 1 (ryzyko UOKiK) i pkt 2 (ryzyko
      abuzywności; umowa na czas oznaczony i rażąco krótki termin na
      sprzeciw: art. 385³ pkt 18 KC)

    Potwierdzone w 6+ zgodnych źródłach (poradnikprzedsiebiorcy.pl,
    czasopismo.legeartis.org, um.warszawa.pl [Rząd 1-adjacent —
    miejski portal konsumencki], panwybierak.pl [listopad 2025],
    twojefinanseonline.pl [maj 2026]).
  ⚠️ Brak przejrzystości rankingów w marketplace → art. 6 i art. 7 pkt 11a PNPU
```

---

## AB.5 DSA — DIGITAL SERVICES ACT (2022/2065)

```
Rozporządzenie (UE) 2022/2065 z 19.10.2022
  → eur-lex.europa.eu → CELEX:32022R2065
  → Pełne stosowanie od 17.02.2024
  → Organ: Prezes UKE (koordynator), Prezes UOKiK (m.in. platformy B2C, interesy konsumentów)
    i Przewodniczący KRRiT (ustawa z 4.09.2026, Dz.U. poz. 1296) + Komisja Europejska (VLOP/VLOSE)

DOTYCZY REGULAMINÓW I UMÓW:
  PLATFORMY POŚREDNIE (hosting, marketplace, sieci społecznościowe):
  □ Warunki korzystania MUSZĄ być jasne i zrozumiałe (art. 14 ust. 1 DSA); wyjaśnienie zrozumiałe dla małoletnich — gdy
    usługa jest skierowana przede wszystkim do nich lub korzystają z niej głównie oni (ust. 3)
  □ OBOWIĄZEK UZASADNIENIA moderacji treści — klauzule "według uznania" → ryzyko
  □ System skarg i środków odwoławczych (art. 17–20 DSA) → brak = naruszenie
  □ Przejrzystość reklam: zakaz targetowania na nieletnych, zakaz profilowania danych wrażliwych

KLAUZULE RYZYKA W REGULAMINACH (DSA):
  ⚠️ "Możemy usunąć konto/treść bez podania przyczyn" (art. 17 DSA — MUSI być uzasadnienie)
  ⚠️ Brak mechanizmu odwołania od decyzji moderacyjnej → naruszenie art. 20 DSA
  ⚠️ Reklama targetowana bez ujawnienia sponsora → naruszenie art. 26 DSA
  ⚠️ Brak systemu raportowania nielegalnych treści → naruszenie art. 16 DSA
  WYJĄTEK: art. 20, 26 i 28 DSA nie dotyczą platform mikro- i małych przedsiębiorstw (art. 19);
  art. 14, 16 i 17 stosuje się także do nich
  ⚠️ Klauzule "warunki mogą ulec zmianie bez powiadomienia" dla platform → DSA wymaga powiadomienia

VLOP/VLOSE (platformy bardzo duże — >45 mln użytkowników UE):
  → Dodatkowe obowiązki: ocena ryzyk systemowych, audyt zewnętrzny
  → Ryzyko kary: do 6% globalnego obrotu
```

---

## AB.6 DMA — DIGITAL MARKETS ACT (2022/1925)

```
Rozporządzenie (UE) 2022/1925 z 14.09.2022
  → eur-lex.europa.eu → CELEX:32022R1925
  → Stosowanie od 02.05.2023; pierwsi wyznaczeni gatekeeperzy — obowiązki od marca 2024

KLAUZULE KONTRAKTOWE RYZYKA (kto zawiera umowę z gatekeeperem):
  □ Klauzule MFN (Most Favoured Nation) / parytet cenowy — ZAKAZANE (art. 5(3) DMA)
  → "Nie możesz oferować niższej ceny na innych platformach"
  ⚠️ RYZYKO: 100/100 dla gatekeeperów (DMA wiąże tylko wyznaczonych); u pozostałych oceń
     art. 6–8 ustawy o ochronie konkurencji i konsumentów

  □ Self-preferencing: gatekeeper nie może faworyzować własnych usług
  □ Bundling: zakaz wiązania produktów/usług (art. 5(8) DMA)
  □ Interoperacyjność: użytkownik ma prawo instalować inne aplikacje/usługi

KLAUZULE DO SPRAWDZENIA W UMOWACH Z PLATFORMAMI:
  ⚠️ "Obowiązujesz się oferować nas cenę nie niższą niż u innych dostawców" → DMA zakazane
  ⚠️ "Używasz wyłącznie naszych usług płatniczych" → art. 5(7) DMA
  ⚠️ "Zakaz pobierania własnych danych po zakończeniu umowy" → art. 6(9) DMA (użytkownik końcowy), art. 6(10) (użytkownik biznesowy)

Gatekeeperzy wyznaczeni (weryfikuj aktualną listę):
  → web_search: "DMA gatekeeper designated companies 2025 2026 list"
```

---

## AB.7 DATA ACT (2023/2854) — STOSOWANIE OD 12.09.2025

> Data Act (Rozp. UE 2023/2854) wszedł w życie 11 stycznia 2024 r.,
> natomiast jego stosowanie rozpoczęło się 12 września 2025 r.

```
Rozporządzenie (UE) 2023/2854 z 13.12.2023
  → eur-lex.europa.eu → CELEX:32023R2854
  → Stosowanie od: 12.09.2025, także do umów zawartych wcześniej; data umowy ma znaczenie
    tylko dla rozdziału IV (art. 50)
  → Rozdział IV (nieuczciwe postanowienia B2B): umowy po 12.09.2025 lub od 12.09.2027

KLUCZOWE ZAKAZY KONTRAKTOWE (art. 13 Data Act — postanowienia B2B narzucone jednostronnie):
  NIEWIĄŻĄCE, gdy nieuczciwe (rażąco odbiegają od dobrej praktyki handlowej, ust. 3), w szczególności (ust. 4):
  □ Wyłączają/ograniczają odpowiedzialność za winę umyślną lub rażące niedbalstwo
  □ Wyłączają środki ochrony prawnej przy niewykonaniu zobowiązań
  □ Dają stronie narzucającej wyłączne prawo oceny zgodności danych z umową lub wykładni umowy
  Domniemanie nieuczciwości: ust. 5 lit. a–g (np. brak kopii własnych danych, brak rozwiązania umowy w rozsądnym terminie).
  Ciężar wykazania, że postanowienie nie było narzucone — na proponującym (ust. 6).
  (KOREKTA 2026-12-17: było „art. 34–36”; EUR-Lex 32023R2854)

OBOWIĄZKI DOSTAWCÓW USŁUG CHMUROWYCH (rozdział VI):
  □ Zapewnienie prawa do przenoszenia danych i usług (cloud switching)
  □ Zakaz klauzul vendor lock-in: nie można kontraktowo utrudniać zmiany dostawcy
  □ Zmiana dostawcy: art. 23–31 (umowa: art. 25; opłaty: art. 29); interoperacyjność: art. 33–36
  □ Obowiązek udostępnienia danych na żądanie użytkownika (IoT, urządzenia skomunikowane)

KLAUZULE RYZYKA DATA ACT (najczęstsze w SaaS/cloud/IoT):
  ⚠️ "Dane wytworzone przez urządzenie/usługę są własnością wyłącznie dostawcy" → art. 4 Data Act
  ⚠️ "Zakaz przenoszenia danych do innego dostawcy" lub opłaty transferowe zaporowe → art. 23 i 25 (umowa o zmianie dostawcy), opłaty: art. 29
     (do 12.01.2027 najwyżej koszty zmiany, od 12.01.2027 zakaz wszelkich opłat za zmianę)
  ⚠️ "Dostawca może zmienić format danych bez powiadomienia" → naruszenie interoperacyjności
  ⚠️ Brak klauzuli exit/switching w umowie chmurowej → niezgodność od 12.09.2025
  ⚠️ IoT: brak dostępu użytkownika do danych z własnego urządzenia → art. 4–5 Data Act
  ⚠️ Klauzule poufności blokujące dostęp do danych generowanych przez użytkownika → art. 4 ust. 6–8 (tajemnica przedsiębiorstwa: środki ochrony, wstrzymanie lub odmowa tylko z uzasadnieniem i zawiadomieniem organu)
    (KOREKTA 2026-12-17: było „art. 34” — art. 34 dotyczy interoperacyjności przy równoczesnym korzystaniu z usług przetwarzania danych; EUR-Lex 32023R2854)

ORGAN NADZORU PL:
  → Prezes UKE — ustawa o sprawiedliwym dostępie do danych i ich wykorzystywaniu (wdraża Data Act):
    Sejm uchwalił 19.11.2026, Senat bez poprawek 8.12.2026 (doniesienia prasowe, np. prawo.pl);
    stan na 2026-12-17: brak pozycji w ELI/ISAP. ⚠️ Przed powołaniem sprawdź publikację w Dz.U.,
    numer pozycji i datę wejścia w życie (isap_lookup); do tego czasu organ podawaj jako „wskazany w uchwalonej ustawie”.

NOTA (art. 50 Data Act): rozporządzenie stosuje się od 12.09.2025; art. 3 ust. 1 — do produktów wprowadzonych po 12.09.2026.
Rozdział IV (nieuczciwe warunki umowne B2B) — do umów zawartych po 12.09.2025; do umów zawartych do 12.09.2025 włącznie
od 12.09.2027, gdy zawarte na czas nieokreślony albo wygasają co najmniej 10 lat po 11.01.2024.
```

---

## AB.8 DYREKTYWA O TREŚCI CYFROWEJ (2019/770) I TOWAROWA (2019/771)

```
Dyrektywa 2019/770 (treść cyfrowa i usługi cyfrowe) + 2019/771 (towary):
  → Implementacja PL: ustawa z 4.11.2022, wejście w życie 01.01.2023
  → Dz.U. 2022 poz. 2337 (weryfikuj: ELI (RZĄD 1))

KLAUZULE RYZYKA (treść cyfrowa / SaaS B2C):
  ⚠️ Brak informacji o aktualizacjach oprogramowania i ich czasie trwania
  ⚠️ Prawo do zmiany treści cyfrowej bez uzasadnionego powodu → sprzeczna z art. 43p ust. 1 u.p.k. (nieważna — art. 7)
  ⚠️ Brak prawa do zakończenia subskrypcji w każdym czasie (usługi ciągłe)
  ⚠️ Wyłączenie prawa do niezgodności treści cyfrowej z umową (art. 43h–43q u.p.k.)
  ⚠️ Umowy na dane osobowe jako "wynagrodzenie": klauzule ograniczające prawa RODO
```

---

## AB.9 TRYB NIEZALEŻNEGO SKANOWANIA

```
WYWOŁANIE NIEZALEŻNE (bez pełnej analizy umowy):
  Użytkownik: "sprawdź klauzule abuzywne w tym regulaminie/umowie"
  → Pomiń Fazę 0 i routing → uruchom BEZPOŚREDNIO ten moduł

SEKWENCJA SKANOWANIA:
  1. Zidentyfikuj typ dokumentu: regulamin / OWU / SaaS / marketplace / B2C / B2B-data
  2. Wybierz właściwe podstawy z AB.2–AB.8 odpowiednie dla typu
  3. Przeskanuj każdą klauzulę pod kątem listy wzorców ryzyka
  4. Dla każdej podejrzanej → generuj tabelę z AB.1
  5. Podsumowanie: łączna tabela + TOP 3 ryzyki + rekomendacje

TRIGGERY AUTOMATYCZNE (skanuj zawsze gdy wykryto):
  "według uznania" / "według naszej decyzji" → AB.3 + AB.5
  "możemy zmienić regulamin / cenę" → AB.2 (art. 385³ pkt 10) + AB.4
  "nie odpowiadamy za" + ograniczenie odpowiedzialności → AB.2 (pkt 2)
  "dane urządzenia / dane generowane" → AB.7 (Data Act)
  "sąd właściwy: [miasto siedziby firmy]" → AB.2 (pkt 23)
  "zakaz transferu do konkurencji" → AB.6 (DMA pkt 3)
  "automatyczne odnowienie" → AB.2 (art. 385³ pkt 18) + AB.4
  "opinie zweryfikowane" → AB.4 (Omnibus)
  "wyłączny dostawca danych" → AB.7 (Data Act art. 4–5)

WERYFIKACJA ONLINE — OBOWIĄZKOWA PRZY KAŻDYM WYNIKU:
  → uokik.gov.pl: decyzje Prezesa UOKiK o tej lub podobnej klauzuli (art. 23a–23d ustawy o ochronie konkurencji i konsumentów)
  → rejestr.uokik.gov.pl: pomocniczo, jako analogia (materiał historyczny; zakaz cytowania numeru z pamięci)
  → eur-lex.europa.eu: weryfikuj przywołany artykuł dyrektywy
  → curia.europa.eu: weryfikuj sygnatury TSUE przed powołaniem
  → sn.pl + orzeczenia.ms.gov.pl: weryfikuj krajowe orzeczenia
```

---

## AB.10 ŹRÓDŁA ONLINE

```
isap.sejm.gov.pl → KC → art. 385¹–385³ + ustawa o prawach konsumenta
rejestr.uokik.gov.pl       → dawny rejestr klauzul niedozwolonych (PL) — od 18.04.2026 tylko historyczny
uokik.gov.pl/decyzje       → decyzje administracyjne UOKiK
eur-lex.europa.eu          → dyrektywy 93/13, 2019/770, 2019/771, 2019/2161, 2022/2065, 2022/1925, 2023/2854
curia.europa.eu            → orzeczenia TSUE (weryfikuj sygnatury)
orzeczenia.ms.gov.pl       → XVII AmC SOKiK (specjalistyczny sąd ochrony konsumentów)
sn.pl                      → uchwały i wyroki SN dot. klauzul abuzywnych

web_search wygeneruj:
  "klauzule abuzywne SaaS marketplace [rok] UOKiK"
  "Data Act klauzule kontraktowe 2025 2026 ryzyko"
  "DSA DMA regulamin klauzule abuzywne 2024 2025"
```

---

*prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-shared-abusive-clauses.md · Analizator Umów v1 · Wczytaj: view prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-shared-abusive-clauses.md*
*Podstawy: KC art. 385¹–385³ (isap) · 93/13/EWG · Omnibus 2019/2161 · DSA 2022/2065 · DMA 2022/1925 · Data Act 2023/2854 · Dir. 2019/770*
*Weryfikuj zawsze przed użyciem: ELI (RZĄD 1) · uokik.gov.pl (decyzje) · eur-lex.europa.eu · curia.europa.eu*
