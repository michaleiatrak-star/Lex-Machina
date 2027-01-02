# VAT — część 6: grupa złożona — CESOP, wyroby medyczne, centralizacja JST, rolnik ryczałtowy

**Akt:** VAT (ustawa o podatku od towarów i usług) — t.j. Dz.U. 2026 poz. 1263 (zm. po t.j.: 2026/1446 od 2026-11-18 — art. 2, 33, 33a, 33b, 41 (art. 34, 52, 138i od 2026-11-04, art. 7 noweli); 2026/1556 od 2026-12-10 — art. 43; 2026/1270 od 2026-12-01 — art. 41 ust. 14i; 2026/1745 od 2026-12-31 — art. 106nd ust. 2 pkt 8, 106nh ust. 4, 145e ust. 1 (do 2030-06-30); 2026/1270 od 2027-01-01 — art. 12, 13, 14, 15, 15a, 17, 19a, 22, 29a, 33, 33a, 37, 41 ust. 1, 43, 45, 83, 88, 89a, 96, 96b, 99, 103, 105a, 106b, 108c, 109, 111, 112c, 113, 113a, 117, 120, 128 ust. 3, 130 ust. 1, 138k–138za (dodane, rozdział 11 w dziale XII), 145a ust. 10a, 11, 145e, załącznik nr 3, 15, 16–17 (dodane); 2026/1270 [OD 2027-07-01: 2026/1270] — art. 145a ust. 5; 2026/1270 [OD 2028-01-01: 2026/1270] — art. 111b; 2026/1270 [OD 2028-07-01: 2026/1270] — art. 2, 128 ust. 3a, 130 ust. 5; 2026/1509 od 2027-01-01 — art. 2, 7a, 19a, 21, 22a, 28k, 132, 138b, 138e, 145o (dodany); 2026/1509 [OD 2028-07-01: 2026/1509] — art. 13a–13l (rozdz. 3a i 3b uchylone), 97, 100, 109; przyszłe ujęte w t.j.: 2026/507 [OD 2028-11-01: 2026/507] — art. 96 ust. 3e (dodany), art. 96 ust. 3f (dodany), art. 96 ust. 8a część wspólna; 2023/1598 od 2027-01-01 — art. 111 ust. 3a pkt 1).
**Akt:** UKAS (ustawa o Krajowej Administracji Skarbowej) — t.j. Dz.U. 2026 poz. 1492 (zm. po t.j.: 2026/1669 od 2026-12-26 — art. 48, 48b; 2026/1542 od 2027-01-01 — art. 2, 14; 2026/1509 [OD 2029-07-01: 2026/1509] — art. 62, 84; przyszłe ujęte w t.j.: 2026/1098 od 2027-01-01 — art. 35b ust. 6 pkt 5, art. 35b ust. 6 pkt 6–8 (dodane), art. 35ca–35cc (dodane)).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-29 (nowelizacje po t.j. — W-2/W-4–W-6: 2026/1669 w mocy od 2026-12-26; wcześniej 2026-12-22: W-1: terminy, progi i kwoty porównane z t.j. 2026-11-14; W-2/W-4–W-6: nowelizacje po t.j. i ich przepisy przejściowe — 2026-12-16).

> Część modułu `mod-VAT-podatek-od-towarow-i-uslug.md` (podział
> 2026-08-20, naprawa F-78, priorytet 3). Alerty legislacyjne [PKWiU
> 2025, KSeF obowiązkowy], CORE i INTAKE — zobacz plik nadrzędny
> (indeks). Ten plik ładowany WYŁĄCZNIE na żądanie konkretnego
> zagadnienia przez indeks nadrzędny.

---

## 7. GRUPA ZŁOŻONA — CESOP, PROCEDURY SZCZEGÓLNE, CENTRALIZACJA
JST (ETAP 2c, 2026-08-13, na żądanie użytkownika)

### 7.1. Art. 110a–110e — CESOP (raportowanie płatności transgranicznych)

```
GENEZA: implementacja unijnego PAKIETU CESOP (Central Electronic
  System of Payment information) — CZĘŚĆ szerszego pakietu VAT
  e-commerce, OBOWIĄZUJE OD 1.01.2024 r. CEL: uszczelnienie VAT W
  handlu transgranicznym B2C przez KRZYŻOWĄ analizę danych O
  płatnościach zbieranych OD dostawców usług PŁATNICZYCH w CAŁEJ UE.

DEFINICJE (art. 110a) — KLUCZOWE pojęcia: AKCEPTANT (odbiorca
  płatności w rozumieniu ustawy O usługach płatniczych), BIC, DOSTAWCA
  usług płatniczych (odesłanie DO art. 4 ust. 2 pkt 1-6 i 9 ustawy O
  usługach płatniczych — a WIĘC KATALOG szerszy niż WYŁĄCZNIE banki:
  obejmuje TAKŻE instytucje płatnicze, instytucje PIENIĄDZA
  elektronicznego i SKOK, ale NIE małe instytucje płatnicze ani biura
  usług płatniczych — to pkt 11 i 10, poza odesłaniem), IBAN.

⭐⭐⭐ PRÓG OBOWIĄZKOWEGO RAPORTOWANIA (art. 110b): raportowanie CESOP
  jest OBLIGATORYJNE, jeśli dostawca usług PŁATNICZYCH przeprowadzi
  W danym PAŃSTWIE członkowskim WIĘCEJ niż 25 PŁATNOŚCI transgranicznych
  W trakcie KWARTAŁU wobec TEGO SAMEGO odbiorcy (akceptanta). Płatność
  TRANSGRANICZNA = płatnik ZNAJDUJE SIĘ w jednym państwie członkowskim,
  a ODBIORCA płatności — w INNYM państwie członkowskim LUB w państwie
  TRZECIM (ust. 2). Dostawca PŁATNIKA nie prowadzi ewidencji, gdy choć
  jeden dostawca odbiorcy znajduje się w państwie członkowskim, ale
  wlicza te płatności do progu (ust. 5).

OBOWIĄZKI DOSTAWCY USŁUG PŁATNICZYCH:
  □ prowadzenie EWIDENCJI odbiorców płatności ORAZ płatności
    transgranicznych (art. 110b ust. 1), Z określonym ZAKRESEM danych
    (m.in. IBAN/BIC odbiorcy, KWOTY, daty, informacja O ewentualnych
    zwrotach, PAŃSTWO pochodzenia/przeznaczenia płatności — art. 110c)
  □ RAPORTOWANIE kwartalne W formacie XML — termin DO KOŃCA miesiąca
    NASTĘPUJĄCEGO po ZAKOŃCZENIU kwartału
  □ PRZECHOWYWANIE ewidencji W postaci ELEKTRONICZNEJ przez OKRES 3
    LAT od zakończenia ROKU podatkowego, w KTÓRYM nastąpiła PŁATNOŚĆ
    (art. 110d)
  □ UDOSTĘPNIANIE ewidencji NA zasadach art. 24b ust. 1 rozp. RADY
    (UE) 904/2010 — CZYLI Szefowi KAS (art. 110e), KTÓRY następnie
    PRZEKAZUJE dane DO unijnego systemu CENTRALNEGO CESOP

⭐ ADRESAT OBOWIĄZKU (właściwość PAŃSTWA): ewidencja UDOSTĘPNIANA jest
  państwu członkowskiemu POCHODZENIA dostawcy usług płatniczych, a GDY
  świadczy on usługi W innym państwie członkowskim — państwu
  PRZYJMUJĄCEMU (art. 110e pkt 1); Szefowi KAS — GDY państwem
  pochodzenia LUB przyjmującym jest Polska (art. 110e pkt 2).

⭐⭐ ZNACZENIE PRAKTYCZNE: CESOP dotyczy WPROST dostawców usług
  płatniczych (BANKI, instytucje płatnicze), NIE samych SPRZEDAWCÓW
  towarów/usług — ALE POŚREDNIO wpływa NA sytuację sprzedawców
  e-commerce, GDYŻ organy PODATKOWE zyskują NARZĘDZIE do WYKRYWANIA
  niezgłoszonej sprzedaży TRANSGRANICZNEJ (porównanie DANYCH z CESOP
  Z deklaracjami VAT/OSS sprzedawcy) — PRZY doradztwie DLA klientów
  prowadzących sprzedaż TRANSGRANICZNĄ B2C, WARTO uwzględnić TEN
  mechanizm jako CZYNNIK zwiększający RYZYKO wykrycia nieprawidłowości.
```

### 7.2. Dział XIII rozdz. 1b — wyroby medyczne (art. 145c–145d)

```
⛔⛔ PRZEPIS OBOWIĄZUJĄCY, NIE HISTORYCZNY: art. 145c i 145d pozwalają
  STOSOWAĆ obniżoną STAWKĘ 8% dla wyrobów MEDYCZNYCH Z poz. 13
  załącznika NR 3 W BRZMIENIU sprzed ustawy Z 7.04.2022 r., JEŻELI
  zgodnie Z art. 120 ust. 4 MDR albo art. 110 ust. 4 IVDR zostały
  wprowadzone DO obrotu i są W dalszym ciągu udostępniane NA rynku
  LUB wprowadzane do używania. Data 27.05.2025 r. NIE wynika Z ustawy,
  a obecne brzmienie OBU przepisów UE nie zawiera daty KOŃCOWEJ.

GENEZA: ustawa Z 7.04.2022 r. o WYROBACH medycznych ZASTĄPIŁA ustawę Z
  2010 r., IMPLEMENTUJĄC unijne rozporządzenia MDR (2017/745) i IVDR
  (2017/746) — ABY UMOŻLIWIĆ podmiotom PŁYNNE przejście, wprowadzono
  OKRES przejściowy, W KTÓRYM wyroby DOPUSZCZONE do obrotu WEDŁUG
  STAREJ ustawy MOGĄ nadal KORZYSTAĆ z obniżonej stawki 8% (poz. 13
  załącznika NR 3 do ustawy O VAT W BRZMIENIU sprzed zmiany) — art.
  145c dotyczy DOSTAWY takich wyrobów, art. 145d — USŁUG napraw i
  konserwacji.

⚠️ ZNACZENIE PRAKTYCZNE DZIŚ: przy KAŻDYM wyrobie medycznym sprawdź
  DWIE ścieżki stawki 8%: (1) poz. 13 załącznika NR 3 W aktualnym
  brzmieniu (wyroby wg MDR/IVDR i ustawy Z 2022 r.), (2) art. 145c —
  wyroby wprowadzone DO obrotu wg DAWNYCH przepisów, NADAL legalnie
  udostępniane LUB wprowadzane do używania. Art. 145d obejmuje stawką
  8% usługi napraw i konserwacji wyrobów Z art. 145c.
```

### 7.3. Centralizacja rozliczeń VAT jednostek samorządu terytorialnego

```
⚠️ WAŻNE ZASTRZEŻENIE STRUKTURALNE: centralizacja VAT JST NIE jest
  regulowana W SAMEJ ustawie o VAT, LECZ W ODRĘBNEJ ustawie z
  5.09.2016 r. O szczególnych zasadach ROZLICZEŃ podatku od TOWARÓW i
  usług ORAZ dokonywania zwrotu ŚRODKÓW publicznych przeznaczonych NA
  realizację projektów FINANSOWANYCH z udziałem środków POCHODZĄCYCH
  z budżetu UE — TZW. "ustawa CENTRALIZACYJNA" (t.j. Dz.U. 2018 poz. 280). TEMAT był
  wcześniej BŁĘDNIE traktowany jako "luka W ustawie o VAT" — W
  RZECZYWISTOŚCI to ODRĘBNY akt, jedynie ŚCIŚLE powiązany Z VAT
  tematycznie.

GENEZA: wyrok TSUE z 29.09.2015 r. w sprawie C-276/14 (Gmina Wrocław)
  — Trybunał STWIERDZIŁ, że jednostki BUDŻETOWE gminy NIE MOGĄ być
  uznane ZA odrębnych od GMINY podatników VAT, GDYŻ nie SPEŁNIAJĄ
  kryterium SAMODZIELNOŚCI (brak WŁASNEGO majątku, brak PONOSZENIA
  ryzyka gospodarczego). NASTĘPNIE NSA w uchwale Z 26.10.2015 r. (sygn.
  I FPS 4/15) ROZSZERZYŁ tę zasadę NA samorządowe ZAKŁADY budżetowe
  (mimo WIĘKSZEGO stopnia SAMODZIELNOŚCI niż jednostki budżetowe).

SKUTEK: OBOWIĄZKOWA centralizacja rozliczeń VAT OD 1.01.2017 r. —
  JST (gmina, powiat, WOJEWÓDZTWO) WRAZ ze WSZYSTKIMI swoimi
  jednostkami ORGANIZACYJNYMI staje SIĘ JEDNYM podatnikiem VAT, ZAMIAST
  odrębnej REJESTRACJI każdej jednostki Z osobna.

JEDNOSTKI ORGANIZACYJNE OBJĘTE CENTRALIZACJĄ:
  □ urząd GMINY, starostwo POWIATOWE, urząd MARSZAŁKOWSKI
  □ utworzone PRZEZ JST (lub ZWIĄZKI JST) samorządowe JEDNOSTKI
    budżetowe
  □ utworzone PRZEZ JST (lub ZWIĄZKI JST) samorządowe ZAKŁADY
    budżetowe
  ⚠️ ustawa centralizacyjna mówi TYLKO o JST i jednostkach utworzonych
  przez JST (art. 2 pkt 1, art. 3); związków MIĘDZYGMINNYCH, związków
  POWIATÓW i związków POWIATOWO-GMINNYCH NIE wymienia — ich rozliczenia
  ustal odrębnie, nie wywodź obowiązku z tej ustawy

⛔ ZASADA "WSZYSTKO ALBO NIC": centralizacji NIE MOŻNA dokonać CZĘŚCIOWO
  — NIE MOŻNA rozliczać SIĘ w sposób SCENTRALIZOWANY tylko W wybranych
  obszarach DZIAŁALNOŚCI JST LUB tylko W wybranych OKRESACH
  rozliczeniowych (NP. w miesiącach PARZYSTYCH), a W pozostałych
  KONTYNUOWAĆ dotychczasową PRAKTYKĘ odrębnego rozliczania POSZCZEGÓLNYCH
  jednostek — organ SKARBOWY konsekwentnie EGZEKWUJE pełną, JEDNOLITĄ
  centralizację

PRAKTYCZNE ZNACZENIE PROCESOWE: NIK w kontroli (przywołanej W
  wynikach wyszukiwania) ODNOTOWAŁ, że problematyka CENTRALIZACJI
  generuje wysoką LICZBĘ wniosków O interpretacje indywidualne
  (369 wniosków W skontrolowanych jednostkach) ORAZ długotrwałe spory
  SĄDOWO-ADMINISTRACYJNE (średni CZAS postępowania PRZED WSA — POWYŻEJ
  1000 dni; PRZED NSA — POWYŻEJ 2000 dni) — ⭐⭐ ISTOTNE PRZY doradztwie
  dla KLIENTÓW z sektora SAMORZĄDOWEGO: sprawy VAT DOTYCZĄCE
  centralizacji CZĘSTO wymagają WIELOLETNIEGO horyzontu procesowego,
  co WARTO komunikować klientowi NA wczesnym etapie

⭐ POWIĄZANIE Z GRUPĄ VAT: centralizacja JST i GRUPA VAT
  (`part-03-bialalista-wnt-oss-wis-grupaVAT.md`) TO DWIE ODRĘBNE instytucje O odmiennej
  PODSTAWIE prawnej — centralizacja JST jest OBOWIĄZKOWA i wynika Z
  odrębnej ustawy, GRUPA VAT jest FAKULTATYWNA i wynika Z samej
  ustawy o VAT — NIE MYLIĆ obu mechanizmów, mimo iż OBA prowadzą DO
  traktowania wielu PODMIOTÓW jako JEDNEGO podatnika VAT.
```

### 7.4. Art. 43 ust. 3–5 — rezygnacja rolnika ryczałtowego ze zwolnienia

```
MECHANIZM (art. 43 ust. 3): rolnik RYCZAŁTOWY dokonujący dostawy
  produktów ROLNYCH lub świadczący USŁUGI rolnicze, ZWOLNIONE na
  podstawie art. 43 ust. 1 pkt 3, MOŻE zrezygnować Z tego zwolnienia
  POD warunkiem DOKONANIA zgłoszenia rejestracyjnego Z art. 96 ust.
  1 (formularz VAT-R; ust. 2 uchylony od 2027-01-01 przez
  2026/1270) — ⭐ UPROSZCZENIE od 1.04.2011 r.: dawniej
  (do 31.03.2011 r.) wymagany BYŁ DODATKOWO próg WARTOŚCI sprzedaży
  W poprzednim roku PODATKOWYM przekraczający 20 000 zł — TEN
  dodatkowy WARUNEK ZOSTAŁ zniesiony, DZIŚ wystarcza SAMO zgłoszenie
  rejestracyjne, BEZ progu kwotowego; termin: PRZED początkiem miesiąca,
  w którym rolnik rezygnuje ze zwolnienia (art. 96 ust. 5 pkt 3)

SKUTKI REZYGNACJI: rolnik STAJE SIĘ czynnym PODATNIKIEM VAT W
  zakresie prowadzonej DZIAŁALNOŚCI rolniczej — konsekwencje:
  □ obowiązek WYSTAWIANIA faktur WEDŁUG zasad OGÓLNYCH
  □ obowiązek PROWADZENIA ewidencji VAT I składania plików JPK_V7
  □ PRAWO do odliczenia VAT NALICZONEGO od zakupów ZWIĄZANYCH z
    działalnością OPODATKOWANĄ (maszyny ROLNICZE, paliwo, CZĘŚCI,
    usługi remontowe, INWESTYCJE w gospodarstwo) — ⭐ TO jest
    GŁÓWNA praktyczna KORZYŚĆ rezygnacji, zwłaszcza PRZY znaczących
    inwestycjach W gospodarstwie

⚠️ WSPÓLNE GOSPODARSTWO kilku odrębnych podatników (w brzmieniu od 2027-01-01, 2026/1270): gdy choć
  jeden zrezygnował ze zwolnienia, WSZYSCY prowadzą ewidencję (dostawy i usługi rolnicze,
  nabycia, kontrahenci, dowody) i przechowują ją 5 lat od końca roku transakcji (art. 117 ust. 2–4)

POWRÓT DO ZWOLNIENIA (art. 43 ust. 5): MOŻLIWY DOPIERO po UPŁYWIE 3
  LAT od DATY rezygnacji — POD warunkiem PISEMNEGO zawiadomienia
  naczelnika US PRZED początkiem miesiąca (KWARTAŁU), OD którego
  rolnik PONOWNIE chce SKORZYSTAĆ ze zwolnienia — ⭐⭐ KOLEJNY przykład
  wzorca "WYBÓR wiąże NA czas określony" (analogicznie DO art. 28k/
  28p — 2 lata, art. 114 taksówki — 12 miesięcy, PODATEK tonażowy —
  OKRES wieloletni) — konsekwentnie POWTARZający się mechanizm W
  konstrukcji polskiego VAT, WART odnotowania PRZY doradztwie
  strategicznym DLA klientów rozważających DOWOLNY z tych wyborów

⭐ PRAKTYCZNE ZASTOSOWANIE: relevantne PRZY doradztwie dla GOSPODARSTW
  rolnych planujących ZNACZĄCE inwestycje (np. modernizacja PARKU
  maszynowego, budowa NOWYCH obiektów gospodarczych) — REZYGNACJA ze
  zwolnienia MOŻE być OPŁACALNA, jeśli SPODZIEWANY VAT naliczony OD
  inwestycji PRZEWYŻSZA utracone UPROSZCZENIA rozliczeniowe — WYMAGA
  jednak KALKULACJI uwzględniającej 3-LETNI okres związania.
```

### 7.5. Pozostałe pozycje grupy złożonej — ujęcie nawigacyjne

```
⚠️ Poniższe pozycje POZOSTAJĄ nieopracowane merytorycznie w TYM
etapie — wskazano WYŁĄCZNIE ich UMIEJSCOWIENIE systemowe I priorytet,
zgodnie z METODOLOGIĄ już zastosowaną przy Dziale VII/VIII rozdz. 3
(iteracja VII) — TAM gdzie temat jest WĄSKI/niszowy, moduł WSKAZUJE
ścieżkę dotarcia zamiast pełnego opracowania NA zapas (ZASADA lazy
loading):

□ Art. 108c-108f (Rozdział 1a — mechanizm PODZIELONEJ płatności,
  dalsza część) — KONTYNUACJA regulacji MPP z art. 108a-108b, m.in.
  wyłączenie sankcji z art. 112b-112c przy zapłacie w MPP (art. 108c)
  i obowiązek posiadania rachunku rozliczeniowego (art. 108e)
□ ⭐⭐ Art. 108g (ODRĘBNY rozdział 1b) — czynny podatnik płacący innemu
  czynnemu podatnikowi za faktury z KSeF musi podać w płatności numer
  KSeF faktury albo identyfikator zbiorczy; stosuje się do płatności
  OD 1.01.2027 (ustawa zm. 2025/1203)

□ Art. 92 (Dział IX rozdz. 2) — tylko upoważnienia do rozporządzeń
  (zwrot podatku naliczonego jednostce nabywającej; ograniczenia
  odliczenia w działalności rolniczej); art. 93-95 są UCHYLONE.
  Korekta wieloletnia: art. 90a-91

□ Art. 112-112aa (Rozdział 4 — TERMINY przechowywania dokumentów) —
  temat TECHNICZNY, względnie NISKIE ryzyko sporne, WYSOKI priorytet
  TYLKO przy konkretnych sporach DOT. przedawnienia obowiązku
  przechowywania

□ Art. 134a-134c (Rozdział 7a — SZCZEGÓLNA procedura DLA
  międzynarodowego okazjonalnego PRZEWOZU drogowego osób) — TEMAT
  WĄSKI, dotyczy WYŁĄCZNIE przewoźników AUTOKAROWYCH w RUCHU
  międzynarodowym — NISKA częstotliwość W typowej praktyce KANCELARII
  cywilno-karnej

□ Art. 138i-138j (Rozdział 10 — procedura DEKLAROWANIA i zapłaty
  podatku Z tytułu IMPORTU towarów, tzw. "IOSS uproszczony"; art. 138i
  w brzmieniu od 2026-11-04 (2026/1446: osoba odpowiedzialna za pobór —
  operator pocztowy albo AEO + oświadczenie, ust. 2 pkt 2; deklaracja
  miesięczna elektronicznie do 16. dnia, ust. 5–5a; niedoręczona
  przesyłka, ust. 6a; ewidencja, ust. 7a; przejściowe art. 4–5 noweli)) —
  POWIĄZANE tematycznie Z już OPRACOWANYM w iteracji VII modułem
  mod-VAT-import-towarow-i-zwolnienia-importowe.md — PRZY sprawie Z
  tego zakresu, sprawdź NAJPIERW ten moduł, GDYŻ może JUŻ zawierać
  wystarczające OMÓWIENIE nawigacyjne

□ Art. 106a/106d/106f/106l/106m/106o-106q (SZCZEGÓŁOWE elementy systematyki
  fakturowania, poza JUŻ opracowanymi w iteracji III art. 106b/106e/
  106i/106j; art. 106k i 106n są UCHYLONE) — DROBNE, techniczne PRZEPISY o zakresie STOSOWANIA
  poszczególnych PRZEPISÓW faktur (np. faktury UPROSZCZONE, faktury
  wystawiane PRZEZ nabywcę — "self-billing", elementy FAKTUR w
  procedurach SZCZEGÓLNYCH) — NAJNIŻSZY priorytet W tej grupie, DO
  opracowania PRZY konkretnym stanie FAKTYCZNYM wymagającym analizy
  jednego Z tych szczegółowych PRZEPISÓW, nie NA zapas.

⭐ REKOMENDACJA METODOLOGICZNA: powyższe POZYCJE, w PRZECIWIEŃSTWIE
do sekcji 1-4 tego etapu, MAJĄ NISKĄ częstotliwość WYSTĘPOWANIA w
typowej praktyce kancelaryjnej OBEJMUJĄCEJ prawo cywilne/rodzinne/
karne/gospodarcze (profil UŻYTKOWNIKA systemu) — dalsze POGŁĘBIANIE
tych wątków REKOMENDUJE SIĘ WYŁĄCZNIE reaktywnie, PRZY faktycznym
wystąpieniu sprawy Z danego zakresu, ZAMIAST dalszego wypełniania
"na zapas" wbrew ZASADZIE lazy loading systemu.
```

⚠️ Sekcja 7 ZAMYKA grupę "złożoną" (ETAP 2c) w zakresie tematów
o wyższym priorytecie praktycznym. Pozostałe drobne pozycje z 7.5
pozostają świadomie nawigacyjne.

---

## WYMIANA DANYCH VAT W UE — ETAPY

Rozporządzenie (UE) 2025/517 zmienia rozp. 904/2010 (współpraca administracyjna) wraz z dyrektywą (UE) 2025/516 („VAT w epoce cyfrowej"): kolejne części stosuje się od 1.07.2028, 1.07.2029, 1.07.2030 i 1.07.2032 (EUR-Lex/Cellar, odczyt 2027-01-02). Obowiązki podatnika wynikają z ustawy o VAT po wdrożeniu dyrektywy, nie z tego rozporządzenia.
