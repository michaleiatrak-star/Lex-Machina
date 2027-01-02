---
name: mod-UCC-clo-taryfa-celna

**Standard jakości:** stosuj `prawo-polskie-v2/krajowe/shared/MODULE-STANDARD-POLISH-LAW.md` oraz `prawo-polskie-v2/krajowe/shared/POLISH-LAW-COMPLETENESS-MATRIX.md`.
description: |
  Moduł prawa celnego UE. Wydzielony z mod-ustawa-akcyzowa-i-clo-UCC (2026-06-14).
  Stosuj ZAWSZE gdy użytkownik pyta o:
  - Nomenklaturę Scaloną (CN) i klasyfikację taryfową towarów (TARIC)
  - Kodeks celny UE (UCC, rozp. 952/2013) — procedury celne, zgłoszenia celne
  - wiążącą informację taryfową (WIT) i wiążącą informację o pochodzeniu (WIP)
  - cło, wartość celna (metody wyceny), preferencje taryfowe (FTA, GSP)
  - odprawy celne, tranzyt (T1/T2), skład celny, uszlachetnianie czynne/bierne
  - zwrot cła, dług celny, zabezpieczenie celne
  Powiązane: mod-ustawa-akcyzowa-i-clo-UCC (podatek akcyzowy, WIA, KKS),
  `dr-06-podatki-finanse-publiczne-aml/modules/mod-VAT-import-towarow-i-zwolnienia-importowe.md` (VAT importowy), `dr-10-zdrowie-farmacja-zywnosc-rolnictwo/modules/mod-REACH-CLP-chemikalia.md` (REACH/CLP).
compatibility:
  tools:
    - web_search
    - web_fetch
---

# mod-UCC — Cło: Taryfa Celna / Kodeks Celny UE (UCC)

**Akt:** VAT (ustawa o podatku od towarów i usług) — t.j. Dz.U. 2026 poz. 1263 (zm. po t.j.: 2026/1446 od 2026-11-18 — art. 2, 33, 33a, 33b, 41 (art. 34, 52, 138i od 2026-11-04, art. 7 noweli); 2026/1556 od 2026-12-10 — art. 43; 2026/1270 od 2026-12-01 — art. 41 ust. 14i; 2026/1745 od 2026-12-31 — art. 106nd ust. 2 pkt 8, 106nh ust. 4, 145e ust. 1 (do 2030-06-30); 2026/1270 od 2027-01-01 — art. 12, 13, 14, 15, 15a, 17, 19a, 22, 29a, 33, 33a, 37, 41 ust. 1, 43, 45, 83, 88, 89a, 96, 96b, 99, 103, 105a, 106b, 108c, 109, 111, 112c, 113, 113a, 117, 120, 128 ust. 3, 130 ust. 1, 138k–138za (dodane, rozdział 11 w dziale XII), 145a ust. 10a, 11, 145e, załącznik nr 3, 15, 16–17 (dodane); 2026/1270 [OD 2027-07-01: 2026/1270] — art. 145a ust. 5; 2026/1270 [OD 2028-01-01: 2026/1270] — art. 111b; 2026/1270 [OD 2028-07-01: 2026/1270] — art. 2, 128 ust. 3a, 130 ust. 5; 2026/1509 od 2027-01-01 — art. 2, 7a, 19a, 21, 22a, 28k, 132, 138b, 138e, 145o (dodany); 2026/1509 [OD 2028-07-01: 2026/1509] — art. 13a–13l (rozdz. 3a i 3b uchylone), 97, 100, 109; przyszłe ujęte w t.j.: 2026/507 [OD 2028-11-01: 2026/507] — art. 96 ust. 3e (dodany), art. 96 ust. 3f (dodany), art. 96 ust. 8a część wspólna; 2023/1598 od 2027-01-01 — art. 111 ust. 3a pkt 1).
**Akt:** Akcyza (UPA, ustawa o podatku akcyzowym) — t.j. Dz.U. 2026 poz. 412 (zm. po t.j.: 2026/414 od 2026-03-29 — art. 164c (dodany; upoważnienie do 2026-06-30); 2026/846 od 2026-10-01 — art. 82 ust. 6a–6b, 107 ust. 5d–5e; 2026/1398 od 2026-11-07, stosowana od 2027-02-08 (art. 2 ust. 1) — art. 2, 99b ust. 4a, 99ca, 99cb, 122, 129, 137, 138 (uchylone), 123, 125, 126, 131, 132, 137a–137b (dodane) [OD 2027-02-08: 2026/1398]; 2026/1398 od 2027-01-01 — art. 99b ust. 4; 2026/1540 od 2027-01-01 — art. 93–97: stawki na alkohol; 2026/1206 [OD 2027-01-11: 2026/1206] — art. 67, 69).
**Akt:** Prawo celne — t.j. Dz.U. 2024 poz. 1373.
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-22 (W-1: terminy, progi i kwoty porównane z t.j. 2026-11-14; W-2/W-4–W-6: nowelizacje po t.j. i ich przepisy przejściowe — 2026-12-16).
**Stan prawny na dzień:** 2026-12-22 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Status:** moduł uzupełniający do `mod-ustawa-akcyzowa-i-clo-UCC.md`
**Wydzielony:** 2026-06-14 (audyt — podział tematyczny: akcyza domestic vs. cło UE)

## AKTY PRAWNE — WERYFIKUJ NA EUR-LEX

| Akt | Oznaczenie | Przedmiot |
|-----|-----------|-----------|
| Kodeks celny UE (UCC) | Rozp. (UE) 952/2013 (do 20.09.2027) | Postępowanie celne w UE |
| Nowy unijny kodeks celny | Rozp. (UE) 2026/2108 [OD 2027-09-21; część przepisów już stosowana, część od 2028-07-01 — art. 287] | Zastępuje 952/2013 (art. 284; tabela korelacji w załączniku) |
| Taryfa celna UE | Rozp. (EWG) 2658/87 + Zał. I | Nomenklatura Scalona CN |
| Rozp. delegowane UCC | (UE) 2015/2446 | Przepisy uzupełniające |
| Rozp. wykonawcze UCC | (UE) 2015/2447 | Procedury celne (szczegóły) |
| Prawo celne (ustawa z 19.03.2004) | Dz.U. 2024 poz. 1373 t.j. | Uzupełnienie UCC: organy i odwołania (art. 69–70), odpowiednie stosowanie Ordynacji podatkowej (art. 73), powiadomienie o długu do 5 lat (art. 56) |

> ⚠ Taryfy celne zmieniają się — weryfikuj zawsze przed powołaniem.

---

## 1. NOMENKLATURA SCALONA (CN) — KLASYFIKACJA TARYFOWA

### Struktura kodu CN (8 cyfr + 2 cyfry dla TARIC)

```
Rozdział 84 — Reaktory jądrowe, kotły, maszyny
  8471       — Maszyny do automatycznego przetw. danych
    8471 30  — Przenośne maszyny (laptop)
      8471 30 00 — Kod CN 8-cyfrowy
        8471 30 00 10 — Kod TARIC 10-cyfrowy (ceł preferencyjne, kontyngenty)
```

### Reguły klasyfikacji (Ogólne Reguły Interpretacyjne — ORI)

1. **ORI 1** — Tytuły działów, sekcji mają charakter orientacyjny; klasyfikacja wg not i tytułów pozycji
2. **ORI 2a** — Wyroby niekompletne klasyfikować jak kompletne, jeśli mają charakter wyrobu gotowego
3. **ORI 3** — Gdy możliwe dwie pozycje → kolejno: a) bardziej szczegółowa; b) materiał lub składnik nadający zasadniczy charakter; c) ostatnia w kolejności numerycznej (wysokość cła nie ma znaczenia)
4. **ORI 6** — Klasyfikacja podpozycji według ich treści i not do podpozycji

### Wiążąca Informacja Taryfowa (WIT)

- Wiążąca przez **3 lata** od dnia, w którym stała się skuteczna (art. 33 ust. 3 UCC); traci ważność wcześniej m.in. przy zmianie nomenklatury (art. 34 ust. 1)
- Wydaje: **Dyrektor Krajowej Informacji Skarbowej** (art. 70 ust. 2a Prawa celnego)
- Wniosek: formularz BTI w EBTI-3 (system TAXUD)
- Weryfikuj wydane WIT: https://taxation-customs.ec.europa.eu/

---

## 2. PROCEDURY CELNE (UCC art. 201–272)

| Procedura | Opis | Typowe zastosowanie |
|-----------|------|---------------------|
| **Dopuszczenie do obrotu** | Nadanie statusu celnego unijnego | Import standardowy |
| **Tranzyt (T1/T2)** | Przemieszczanie pod nadzorem celnym | Przewóz przez UE |
| **Skład celny** | Składowanie bez uiszczania cła | Magazyn buforowy |
| **Odprawa czasowa** | Tymczasowy wwóz z pełnym/częściowym zwolnieniem | Targi, wystawy (naprawa → uszlachetnianie czynne, art. 5 pkt 37 lit. d) |
| **Uszlachetnianie czynne** | Przetwarzanie towarów spoza UE → reeksport | Produkcja pod zamówienie |
| **Uszlachetnianie bierne** | Czasowy WYWÓZ towarów unijnych do przetworzenia poza UE → powrót | Naprawa, obróbka |
| **Wolny obszar celny** | Składowanie towarów w wyznaczonym obszarze | Magazynowanie, przeładunek |
| **Końcowe przeznaczenie** | Dopuszczenie do obrotu ze stawką obniżoną lub zerową ze względu na przeznaczenie | Np. wskazane w taryfie branże |
| **Wywóz** | Wyprowadzenie towarów unijnych poza UE (art. 269) | Eksport |

Powrotny wywóz towarów nieunijnych nie jest procedurą celną — wymaga zgłoszenia do powrotnego wywozu (art. 270).

---

## 2a. ⭐⭐⭐ DŁUG CELNY — POWIADOMIENIE, PRZEDAWNIENIE, PŁATNOŚĆ
(dodano 2026-08-12, na żądanie użytkownika — DOTĄD tylko
WZMIANKOWANY w zakresie modułu, BEZ konkretnej treści)

```
⭐⭐⭐ TERMIN POWIADOMIENIA DŁUŻNIKA (art. 103 UCC) — PODSTAWOWY:
  → O DŁUGU CELNYM NIE POWIADAMIA SIĘ dłużnika PO UPŁYWIE **3 LAT**
    OD dnia POWSTANIA długu celnego — PO tym terminie dług NIE MOŻE
    już zostać SKUTECZNIE zakomunikowany

⭐⭐ WYDŁUŻONY termin — DŁUG POWSTAŁY W ZWIĄZKU Z CZYNEM KARALNYM: JEŻELI
  dług celny POWSTAŁ W WYNIKU czynu, KTÓRY W CZASIE popełnienia
  PODLEGAŁ sądowemu postępowaniu KARNEMU — 3-letni okres
  PRZEDŁUŻA SIĘ (zgodnie Z prawem KRAJOWYM danego państwa
  członkowskiego): MINIMALNIE do **5 LAT**, MAKSYMALNIE do
  **10 LAT** — w Polsce **5 LAT** od dnia
  powstania długu celnego (art. 56 Prawa celnego)

⭐⭐ ZAWIESZENIE biegu TERMINU — przypadki a, b oraz przywrócenie
  długu po zwrocie lub umorzeniu (art. 103 ust. 4, art. 116 ust. 7 — od
  wniosku o zwrot lub umorzenie do decyzji w tej sprawie):
  a) ZŁOŻENIE ODWOŁANIA (art. 44 UCC) — zawieszenie OBOWIĄZUJE OD
     daty złożenia ODWOŁANIA PRZEZ CAŁY okres trwania postępowania
     odwoławczego
  b) ORGANY CELNE poinformowały dłużnika (art. 22 ust. 6 UCC) O
     przyczynach, DLA których ZAMIERZAJĄ powiadomić O długu celnym
     — zawieszenie OD daty tego POWIADOMIENIA DO końca okresu, W
     KTÓRYM dłużnik MA możliwość PRZEDSTAWIENIA swojego punktu
     widzenia

⭐⭐⭐ TERMIN ZAPŁATY (art. 108 UCC) — PO powiadomieniu O długu:
  → **10 DNI** OD daty powiadomienia dłużnika O długu celnym
  → ⭐ SZCZEGÓLNY przypadek: GDY kwota NALEŻNOŚCI odpowiada KWOCIE
    WPISANEJ do zgłoszenia CELNEGO — SAMO zwolnienie TOWARÓW przez
    organ CELNY jest RÓWNOZNACZNE z powiadomieniem dłużnika O długu
    celnym (termin 10 DNI liczy się WIĘC OD dnia zwolnienia
    TOWARÓW, NIE od odrębnej decyzji)
  → W INNYCH przypadkach: organ CELNY wydaje ODRĘBNĄ decyzję
    określającą NALEŻNĄ kwotę
  → ⚠️ ODRĘBNY, DŁUŻSZY termin dotyczy SAMEGO zaksięgowania
    (rejestracji KSIĘGOWEJ) należności PRZEZ organ celny — **14
    DNI** (NIE MYLIĆ z 10-dniowym terminem ZAPŁATY przez dłużnika —
    TO DWA różne, NIEZALEŻNE terminy, dotyczące różnych CZYNNOŚCI)

⭐ MOŻLIWOŚĆ PRZEDŁUŻENIA terminu ZAPŁATY: organy CELNE, NA WNIOSEK
  dłużnika, MOGĄ przedłużyć TERMIN — TYLKO gdy NALEŻNA kwota
  została OKREŚLONA W TOKU kontroli PO zwolnieniu towarów

⭐ ZWROT LUB UMORZENIE (art. 116, 121 UCC) — wniosek do organu celnego od
  powiadomienia o długu: 3 LATA (zawyżenie kwoty, błąd organu, zasada
  słuszności) albo 1 ROK (towary wadliwe lub niezgodne z umową); odwołanie
  od powiadomienia zawiesza ten termin (art. 121 ust. 3)

Potwierdzone w 6+ zgodnych źródeł, w tym BEZPOŚREDNIO dosłowny
tekst art. 103/108 UCC (lexlege.pl) oraz orzecznictwo TSUE (sprawa
C-39/20, dot. WYKŁADNI art. 103 ust. 1 i 3 lit. b UCC — zawieszenie
terminu, stosowanie W CZASIE przepisów regulujących PRZYCZYNY
zawieszenia).
```

---

## 3. WARTOŚĆ CELNA

### Metody wyceny (art. 70–74 UCC) — hierarchia

```
Metoda 1 — Wartość transakcyjna (cena zapłacona/należna + korekty)
  ↓ jeśli niemożliwa
Metoda 2 — Wartość transakcyjna towarów identycznych
  ↓ jeśli niemożliwa
Metoda 3 — Wartość transakcyjna towarów podobnych
  ↓ jeśli niemożliwa
Metoda 4 — Metoda dedukcyjna (cena sprzedaży w UE minus marża)
  ↓ jeśli niemożliwa
Metoda 5 — Metoda kalkulacyjna (koszty produkcji + zysk); na wniosek zgłaszającego przed metodą 4
  ↓ jeśli niemożliwa
Metoda 6 — Metoda ostateczna (elastyczne zastosowanie powyższych)
```

**Korekty do wartości transakcyjnej (dodawane do ceny faktycznie zapłaconej lub należnej, o ile nie są w niej ujęte):**
- Koszty transportu do granicy UE
- Ubezpieczenie
- Prowizje i koszty pośrednictwa, z wyjątkiem prowizji od zakupu (tej nie dolicza się)
- Tantiemy i opłaty licencyjne, gdy kupujący musi je zapłacić jako warunek sprzedaży towarów

---

## 4. PREFERENCJE TARYFOWE I UMOWY FTA

### Główne umowy / systemy preferencyjne dla PL (jako państwa UE)

| System | Zakres |
|--------|--------|
| **GSP** (Ogólny System Preferencji) | Kraje rozwijające się → zerowe/obniżone cło |
| **GSP+** | Kraje spełniające normy pracy/środowiska |
| **EBA** (Everything But Arms) | Kraje najsłabiej rozwinięte |
| **CETA** (UE–Kanada) | Obustronnie zniesione/obniżone cła |
| **JEEPA** (UE–Japonia) | Obustronnie obniżone cła |
| **Strefy Wolnego Handlu UE** | Ukraina, Maroko, Gruzja, Mołdawia i in. |

**Reguły pochodzenia** — warunek korzystania z preferencji:
- Kumulacja (dwustronna / diagonalna / pełna)
- Obróbka wystarczająca (zmiana kodu CN, wartość dodana %)
- Dowód: świadectwo EUR.1, deklaracja na fakturze, REX (Registered Exporter)

---

## 5. ORGANY I ŚCIEŻKA ODWOŁAWCZA

```
Urząd Celno-Skarbowy (UCS)
  ↓ decyzja I instancji (cło, klasyfikacja taryfowa)
Dyrektor Izby Administracji Skarbowej (IAS)
  ↓ odwołanie (14 dni od doręczenia decyzji UCS)
    ⚠️ NIE wstrzymuje wykonania decyzji; organ wstrzymuje je, gdy ma
    uzasadnione powody sądzić, że decyzja jest sprzeczna z prawem celnym,
    albo grozi nieodwracalna szkoda — przy należnościach co do zasady za
    zabezpieczeniem (art. 45 UCC)
Wojewódzki Sąd Administracyjny (WSA)
  ↓ skarga (30 dni od doręczenia decyzji IAS)
Naczelny Sąd Administracyjny (NSA)
  ↓ skarga kasacyjna (30 dni od doręczenia odpisu wyroku WSA z uzasadnieniem)
```

**WIĄŻĄCA INFORMACJA TARYFOWA (WIT) — ścieżka:**
- Wniosek → Dyrektor KIS (Krajowej Informacji Skarbowej — ⚠️ ZMIANA
  ORGANU od 1.07.2023, wcześniej Dyrektor IAS Warszawa) → decyzja WIT
  (⚠️ POPRAWKA 2026-07-27, FAZA 3E/ZASADA 14: **120 DNI**, nie 90 —
  potwierdzone jednogłośnie w 7+ źródłach, w tym biznes.gov.pl i KIS;
  termin liczony od PRZYJĘCIA KOMPLETNEGO wniosku, może się wydłużyć o
  dodatkowe max 30 dni, gdy organ nie może dotrzymać terminu i zawiadomi o tym przed jego upływem, art. 22 ust. 3 UCC) → wiążąca przez 3 lata,
  na całym obszarze celnym UE. Odwołanie: 14 dni od doręczenia, do
  Dyrektora KIS przez PUESC (elektronicznie, plik PDF)

> Naruszenia celne (KKS), czynny żal, kwalifikator karny: `ustawa-akcyzowa-clo/part-06-clo-naruszenia-organy-weryfikacja.md` sekcja 3 oraz `ustawa-akcyzowa-clo/part-07-klasyfikacja-CN-strategia.md` sekcja 4a.

---

## 6. ŚCIEŻKA WERYFIKACJI ONLINE (obowiązkowa)

```
1. Sprawdź kod CN/TARIC:
   https://taxation-customs.ec.europa.eu/customs-4/calculation-customs-duties/customs-tariff/eu-customs-tariff-taric_en
   (TARIC online — pełna baza kodów CN z cłami i środkami)

2. Sprawdź wydane WIT:
   https://ec.europa.eu/taxation_customs/dds2/ebti/ebti_home.jsp

3. Sprawdź umowy FTA i zasady origin:
   https://taxation-customs.ec.europa.eu/customs-4/rules-origin/rules-origin-preferential-trade_en
```

---

## POWIĄZANIA

| Sytuacja | Skill / Moduł |
|---|---|
| Podatek akcyzowy, WIA, KKS, czynny żal | `mod-ustawa-akcyzowa-i-clo-UCC.md` |
| VAT przy imporcie | `dr-06-podatki-finanse-publiczne-aml/modules/mod-VAT-import-towarow-i-zwolnienia-importowe.md` |
| Substancje chemiczne / REACH | `dr-10-zdrowie-farmacja-zywnosc-rolnictwo/modules/mod-REACH-CLP-chemikalia.md` |
| Pismo: odwołanie / skarga do WSA | `pisma-procesowe-v3` / `pisma-proste-v2` |

---

*mod-UCC-clo-taryfa-celna · v1.0 · 2026-06-14*
*Weryfikacja: taxation-customs.ec.europa.eu*

## ⚖️ DISCLAIMER

Po zakończeniu analizy: `view shared/DISCLAIMER.md` — wariant wg trybu (PRAWNIK/LAIK).

## CŁO OD MAŁYCH PRZESYŁEK I OPŁATA UNIJNA (handel internetowy)

| Od kiedy | Reguła | Podstawa |
|---|---|---|
| do 30.06.2026 | zwolnienie z cła przesyłek o niewielkiej wartości (do 150 EUR) | rozp. (WE) 1186/2009, tytuł II rozdz. V |
| **1.07.2026–1.07.2028** | zwolnienie uchylone; **3 EUR od pozycji** w przesyłce o wartości rzeczywistej do 150 EUR, gdy import jest zwolniony z VAT dzięki IOSS (art. 143 ust. 1 lit. ca dyrektywy 2006/112) albo towar jest w przesyłce pocztowej; w innych przypadkach cło według taryfy | rozp. (UE) 2026/382, art. 1 i 2 |
| **od 1.11.2026** | dodatkowo unijna opłata manipulacyjna **2 EUR od pozycji** towaru ze sprzedaży na odległość dopuszczanego do obrotu; płaci dłużnik celny, opłata jest bezzwrotna | rozp. (UE) 2026/2108 art. 20 ust. 2, 5 i 6; stawka: rozp. deleg. (UE) 2026/2152 art. 1 |

(EUR-Lex/Cellar, odczyt 2027-01-02). Opłata nie jest cłem ani VAT-em: w kalkulacji dla klienta podaj trzy osobne kwoty. „Pozycja" to nie sztuka: jeden lub więcej towarów w przesyłce o tej samej klasyfikacji taryfowej, opisie i pochodzeniu (art. 1 pkt 61 rozp. 2015/2446, dodany przez 2026/1022, stosowany od 1.07.2026). „Towary w przesyłce pocztowej" nie obejmują towarów z IOSS (art. 1 pkt 24) — te wchodzą przez pierwszy wariant. Przy zwrocie towaru przez konsumenta odzyskanie cła oceń osobno; opłata manipulacyjna nie wraca.

Procedura od 1.07.2026: przesyłka do 150 EUR ze sprzedaży na odległość — zgłoszenie z ograniczonym zestawem danych, gdy brak zakazów (art. 143a rozp. 2015/2446 w brzmieniu 2026/1022); właściwy urząd celny w państwie zakończenia wysyłki, chyba że użyto IOSS (art. 221 ust. 4 rozp. 2015/2447 w brzmieniu 2026/1200). Zabezpieczenie generalne obejmuje te należności z obniżką do 30% dla upoważnionych przedsiębiorców (art. 158 ust. 2–3 w brzmieniu 2026/2403). Jedno okienko celne: rozp. (UE) 2022/2399, daty rozłożone do 2031 r.

Nowy kodeks celny (2026/2108) stosuje się co do zasady od 21.09.2027 — dla długu celnego i odwołań ustal przepisy z dnia powstania długu (art. 284 i 287).
