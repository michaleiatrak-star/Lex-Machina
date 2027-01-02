---
name: mod-AC-chemikalia-reach

**Standard jakości:** stosuj `prawo-polskie-v2/krajowe/shared/MODULE-STANDARD-POLISH-LAW.md` oraz `prawo-polskie-v2/krajowe/shared/POLISH-LAW-COMPLETENESS-MATRIX.md`.
description: |
  Moduł prawa chemicznego: karty charakterystyki (SDS), rozporządzenie REACH
  (1907/2006) i CLP (1272/2008). Stosuj ZAWSZE gdy użytkownik pyta o:
  - kartę charakterystyki (SDS, MSDS) — kiedy wymagana, jak zbudowana, kto musi
    sporządzić, jak przekazać odbiorcy
  - obowiązki producenta, importera lub dystrybutora chemikaliów na rynku UE/PL
  - rejestrację substancji lub mieszaniny w ECHA (REACH)
  - klasyfikację i oznakowanie substancji/mieszanin (CLP, piktogramy, zwroty H/P)
  - zezwolenia REACH (Annex XIV), ograniczenia (Annex XVII), SVHC
  - kontrolę Inspekcji Ochrony Środowiska lub PIP w zakresie chemikaliów
  - naruszenia przepisów REACH/CLP i sankcje (ustawa o substancjach chemicznych)
  Powiązane: `dr-09-budownictwo-srodowisko-energia-transport/modules/mod-POS-prawo-ochrony-srodowiska.md` (środowisko/DŚU), `dr-10-zdrowie-farmacja-zywnosc-rolnictwo/modules/mod-PrFarm-prawo-farmaceutyczne.md` (farmacja), `dr-06-podatki-finanse-publiczne-aml/modules/mod-ustawa-akcyzowa-i-clo-UCC.md` (akcyza/cło na wybrane substancje), `prawo-polskie-v2`.
compatibility:
  tools:
    - web_search
    - web_fetch
---

# mod-AC — Chemikalia: REACH / CLP / Karta Charakterystyki (SDS)

**Akt:** PrFarm (Prawo farmaceutyczne) — t.j. Dz.U. 2026 poz. 612 (zm. po t.j.: 2026/791 od 2026-07-01 — art. 75, 83; 2026/1004 od 2026-08-27 — art. 72; 2026/1079 od 2026-09-10 — art. 37ava (dodany), 96, 103; 2026/1518 od 2026-12-03 — art. 94a, 108, 129b; 2026/1814 od 2027-01-01 — art. 2 pkt 35a, 4, 4aa–4ad, 4d, 4e, 37azh (dodany), 52, 54, 63, 96 ust. 4², 96a; 2026/1814 [OD 2027-01-14: 2026/1814] — art. 81 ust. 1a; 2026/1814 [OD 2027-04-01: 2026/1814] — art. 36z ust. 2a; 2026/1814 [OD 2027-07-01: 2026/1814] — art. 4ab ust. 1 i 3a, 4ac ust. 8 i 9, 4ad ust. 7a i 7b, 36z ust. 2, 72 ust. 5 pkt 9, 72a ust. 1, 78 ust. 1 pkt 6a, 87 ust. 4, 95 ust. 1b, 127c ust. 1; 2026/1814 [OD 2028-01-01: 2026/1814] — art. 36z ust. 5–7, 72a ust. 1a i 3).
**Akt:** UPIS (ustawa o Państwowej Inspekcji Sanitarnej) — t.j. Dz.U. 2024 poz. 416 (zm. po t.j.: 2026/605 od 2026-05-21 — art. 2, 2b, 3, 4, 4c, 4d, 4e, 4g, 4j, 4k, 4m, 4n, 4p, 8, 11, 13, 13a, 13d, 13e, 20).
**Akt:** UPB (ustawa o produktach biobójczych) — t.j. Dz.U. 2026 poz. 1502 (obwieszczenie z 6.11.2026, stan prawny na 2026-11-05; obejmuje 2025/1716 — art. 3, 7, 8, 11, 12, 13, 17, 19, 20, 21, 23, 24, 26, 27, 28, 29, 30, i 2025/1709 — art. 6, 6a, 45, 45a; poza t.j.: art. 2–6 ustawy 2025/1716 i art. 15 ustawy 2025/1709; brak zmian po t.j. — ELI 2026-11-19; przyszłe ujęte w t.j.: 2025/1716 [OD 2031-01-01: 2025/1716] — art. 17 ust. 2 pkt 3 (uchylony), 17 ust. 4 (uchylony), 20 ust. 2a (dodany), 43).
**Akt:** USCh (ustawa o substancjach chemicznych i ich mieszaninach) — t.j. Dz.U. 2022 poz. 1816.
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2027-01-01 (nowelizacje po t.j. i zmienione przez nie jednostki — W-2/W-4/W-5/W-6; W-1: terminy, progi i kwoty porównane z t.j. 2026-11-14).
**Stan prawny na dzień:** 2026-12-16 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

## AKTY PRAWNE — WERYFIKUJ ZAWSZE NA ISAP / EUR-LEX

| Akt | Oznaczenie | Przedmiot |
|-----|-----------|-----------|
| Rozporządzenie REACH | (WE) nr 1907/2006 | Rejestracja, ocena, udzielanie zezwoleń |
| Rozporządzenie CLP | (WE) nr 1272/2008 | Klasyfikacja, oznakowanie, pakowanie |
| Ustawa o substancjach chem. | Dz.U. 2022 poz. 1816 t.j. | Przepisy krajowe, sankcje, nadzór |
| Rozporządzenie Komisji (zmienia zał. II REACH) | (UE) 2020/878 | Aktualna struktura SDS (16 sekcji) |
| Rozporządzenie Biobójcze | (UE) nr 528/2012 | Produkty biobójcze |

> ⚠ Zawsze weryfikuj aktualność przepisów: https://echa.europa.eu i https://ELI (RZĄD 1)

---

## 1. KARTA CHARAKTERYSTYKI (SDS) — KIEDY WYMAGANA

### Obowiązek sporządzenia SDS (art. 31 REACH)

SDS jest **obowiązkowa** dla:

1. **Substancji** spełniających kryteria klasyfikacji jako niebezpieczne (CLP)
2. **Substancji** trwałych, bioakumulujących i toksycznych (PBT) lub vPvB
3. **Substancji** z listy SVHC kandydackiej (art. 59 REACH)
4. **Mieszanin** sklasyfikowanych jako niebezpieczne (CLP)
5. **Mieszanin** niesklasyfikowanych — SDS na żądanie odbiorcy (art. 31 ust. 3), gdy zawierają:
   - co najmniej 1% wag. (gazy: 0,2% obj.) substancji stwarzającej zagrożenie dla zdrowia lub środowiska (lit. a)
   - co najmniej 0,1% wag. substancji rakotwórczej kat. 2, szkodliwej na rozrodczość albo uczulającej kat. 1 (lit. b)
   - substancję z unijnym najwyższym dopuszczalnym stężeniem w środowisku pracy (lit. c)
   - substancję SVHC ≥ 0,1% w/w — SDS na żądanie odbiorcy; ⚠️ DODANE
     2026-07-30: dla WYROBU (nie mieszaniny) — dostawca ma **45 DNI**
     na udzielenie informacji o bezpiecznym stosowaniu NA ŻĄDANIE
     konsumenta (art. 33 ust. 2 REACH), bezpłatnie — potwierdzone w
     7+ zgodnych źródłach (ekotox.pl, anwil.orlen.pl)
   - substancję PBT/vPvB ≥ 0,1% w/w — SDS na żądanie odbiorcy

Wyjątek: przy sprzedaży ogółowi społeczeństwa SDS nie jest konieczna, jeżeli towarzyszy jej dostateczna informacja
o bezpieczeństwie, chyba że zażąda jej dalszy użytkownik lub dystrybutor (art. 31 ust. 4).

> **Uwaga:** Od 01.01.2023 r. format SDS oparty wyłącznie na rozp. 2020/878 (Annex II REACH zmieniony).

### Kto ma obowiązek sporządzenia SDS

| Rola w łańcuchu dostaw | Obowiązek |
|------------------------|-----------|
| Producent substancji | SDS przed wprowadzeniem na rynek |
| Importer (spoza UE) | SDS przed pierwszym wprowadzeniem do UE |
| Dystrybutor | Przekazanie SDS otrzymanej od producenta/importera |
| Dalszy użytkownik | Może sporządzić własny scenariusz narażenia (ES) |

---

## 2. STRUKTURA SDS — 16 SEKCJI (rozp. 2020/878)

```
SEKCJA  1 — Identyfikacja substancji/mieszaniny i identyfikacja przedsiębiorstwa
SEKCJA  2 — Identyfikacja zagrożeń (klasyfikacja CLP, zwroty H, piktogramy)
SEKCJA  3 — Skład/informacja o składnikach
SEKCJA  4 — Środki pierwszej pomocy
SEKCJA  5 — Postępowanie w przypadku pożaru
SEKCJA  6 — Postępowanie w przypadku niezamierzonego uwolnienia
SEKCJA  7 — Postępowanie z substancją i jej magazynowanie
SEKCJA  8 — Kontrola narażenia/środki ochrony indywidualnej (NDS/NDSCh)
SEKCJA  9 — Właściwości fizyczne i chemiczne
SEKCJA 10 — Stabilność i reaktywność
SEKCJA 11 — Informacje toksykologiczne
SEKCJA 12 — Informacje ekologiczne (trwałość, bioakumulacja, ekotoksyczność)
SEKCJA 13 — Postępowanie z odpadami (kody odpadów z decyzji 2014/955/UE)
SEKCJA 14 — Informacje dotyczące transportu (ADR/RID/IMDG/IATA)
SEKCJA 15 — Informacje dotyczące przepisów prawnych
SEKCJA 16 — Inne informacje (data sporządzenia, zmiany)
```

**Język SDS:** W języku urzędowym państwa, na którego terytorium substancja lub mieszanina jest wprowadzana do obrotu (w Polsce — **po polsku**, art. 31 ust. 5 REACH).

---

## 3. KLASYFIKACJA I OZNAKOWANIE (CLP)

### Główne klasy zagrożeń (piktogramy GHS)

| Piktogram | Symbol | Klasy zagrożeń |
|-----------|--------|----------------|
| GHS01 | 💥 | Materiały wybuchowe, nadtlenki org. |
| GHS02 | 🔥 | Łatwopalne (ciecze, gazy, ciała stałe) |
| GHS03 | ⭕ | Utleniające |
| GHS04 | 🔴 | Gazy pod ciśnieniem |
| GHS05 | ⚗️ | Działanie żrące (skóra, metal) |
| GHS06 | ☠️ | Toksyczność ostra (kat. 1–3) |
| GHS07 | ⚠️ | Szkodliwe (toksyczność ostra kat. 4), drażniące, uczulające na skórę |
| GHS08 | ❗ | Działanie szkodliwe na org. (CMR; PBT/vPvB nie mają piktogramu, tylko zwroty EUH440/EUH441) |
| GHS09 | 🌿 | Środowisko wodne |

### Zwroty H i P
- **Zwroty H** (Hazard statements) — opis zagrożenia np. H225 „Wysoce łatwopalna ciecz i pary"
- **Zwroty P** (Precautionary statements) — środki ostrożności
- Pełna lista: zwroty H — Annex III, zwroty P — Annex IV CLP (rozp. 1272/2008)

---

## 4. REACH — REJESTRACJA SUBSTANCJI

### Progi rejestracyjne (art. 6–7 REACH)

| Ilość substancji (t/rok na producenta/importera) | Obowiązek |
|--------------------------------------------------|-----------|
| ≥ 1 tona | Rejestracja w ECHA (obowiązkowa) |
| < 1 tony | Brak obowiązku rejestracji (poza SVHC/Annex XIV) |
| Faza-in substancje | Terminy graniczne: 2010/2013/2018 (zakończone) |

> Substancja niezarejestrowana = **nie może być wprowadzana na rynek UE** (zasada „no data, no market").

### SVHC i Annex XIV (zezwolenia)

- **SVHC** (Substances of Very High Concern) — lista kandydacka ECHA; > 200 substancji (aktualizacja co 6 mies.)
- **Annex XIV** — lista substancji wymagających zezwolenia REACH (sunset date)
- **Annex XVII** — lista ograniczeń w stosowaniu i wprowadzaniu na rynek

---

## 5. OBOWIĄZKI W ŁAŃCUCHU DOSTAW

```
Producent / Importer
  ↓  sporządza SDS + rejestruje w ECHA (≥1 t/rok)
Dystrybutor
  ↓  przekazuje SDS bez zmian; może dodać sekcje jeśli jest dalszym użytkownikiem
Dalszy Użytkownik (DU)
  ↓  sprawdza zastosowanie na liście scenariuszy narażenia (ES)
  ↓  jeśli zastosowanie poza ES → własny raport CSR (12 mies.) ORAZ zgłoszenie do ECHA (6 mies. od otrzymania numeru rejestracji)
  ↓  zwolnienia z raportu: art. 37 ust. 4 lit. a–f, m.in. < 1 t/rok — przy lit. c i f nadal zgłoszenie do ECHA (art. 38 ust. 1 lit. b, art. 39)
Użytkownik końcowy (nie DU)
     przechowuje SDS, stosuje środki ochrony z sekcji 8
```

---

## 6. NADZÓR I SANKCJE W POLSCE

### Organy kontrolne

| Organ | Zakres |
|-------|--------|
| **Państwowa Inspekcja Sanitarna** (i Wojskowa) | Nadzór ogólny nad ustawą oraz REACH/CLP (art. 29) |
| **Inspekcja Ochrony Środowiska** | Zagrożenia dla środowiska: SDS (uwolnienie, magazynowanie, odpady, informacje ekologiczne), warunki zezwoleń, ograniczenia (art. 29 pkt 1) |
| **Państwowa Inspekcja Pracy** | Zakres swoich kompetencji — środowisko pracy (art. 29 pkt 2) |
| **Inspekcja Handlowa** | Rejestracja substancji i dostarczenie SDS, ograniczenia, oznakowanie i pakowanie CLP w handlu (art. 29 pkt 3) |
| **Państwowa Straż Pożarna** | Oznakowanie miejsc składowania (art. 29 pkt 4) |
| **Organy celno-skarbowe** | Przywóz i wywóz chemikaliów, zakazy i ograniczenia importu (art. 29 pkt 5) |

### Sankcje (ustawa o substancjach chemicznych i ich mieszaninach)

Rozdział 7 przewiduje kary KARNE (grzywna orzekana przez sąd), nie kary administracyjne GIOŚ; czyny z art. 35, 41–49 i 52–63 rozpoznaje się w trybie kodeksu postępowania w sprawach o wykroczenia (art. 64):

- Niedostarczenie SDS zgodnej z załącznikiem II REACH albo SDS niezaktualizowana: **grzywna** (art. 52)
- Produkcja lub obrót bez rejestracji (art. 5 REACH): **grzywna do 200 000 zł** (art. 49 ust. 1); brak aktualizacji rejestracji: do 50 000 zł (ust. 2)
- Załącznik XIV bez zezwolenia lub wbrew jego warunkom: grzywna, ograniczenie wolności albo pozbawienie wolności do roku (art. 37)
- Naruszenie ograniczeń: grzywna, ograniczenie wolności albo pozbawienie wolności do lat 2 (art. 36)
- CLP — brak klasyfikacji (art. 41), oznakowania (art. 44), właściwego opakowania (art. 46): **grzywna**
- Brak informacji o SVHC w wyrobie, także na żądanie konsumenta: grzywna (art. 54)
- Art. 35 dotyczy wyłącznie oznakowania detergentów

> **Kwalifikator karny:** Jeśli naruszenie stwarza bezpośrednie zagrożenie dla zdrowia/życia → rozważ art. 164 KK (bezpośrednie niebezpieczeństwo zdarzenia z art. 163 §1, np. rozprzestrzeniania się substancji trujących; art. 163 §1 dopiero, gdy zdarzenie nastąpi), art. 165 §1 pkt 2 KK (wprowadzanie do obrotu szkodliwych substancji) lub art. 182 KK (zanieczyszczenie środowiska).

---

## 7. POWIĄZANIA Z INNYMI MODUŁAMI

| Moduł | Powiązanie |
|-------|-----------|
| **DR-09 `mod-POS-prawo-ochrony-srodowiska.md`** | Ocena oddziaływania na środowisko substancji REACH; kody odpadów z SDS sekcja 13 |
| **`mod-PrFarm-prawo-farmaceutyczne.md`** | Substancje aktywne w lekach — równolegle REACH i Prawo farm. |
| **DR-06 `mod-ustawa-akcyzowa-i-clo-UCC.md`** | Podatek akcyzowy na niektóre substancje energetyczne i alkohol etylowy |
| **DR-06 `mod-ustawa-akcyzowa-i-clo-UCC.md` + `mod-UCC-clo-taryfa-celna.md`** | Klasyfikacja taryfowa CN substancji chemicznych przy imporcie |
| **DR-09 `mod-PrBud-prawo-budowlane.md`** | SDS dla materiałów budowlanych (farby, kleje, uszczelniacze) |

---

## 8. ŚCIEŻKA WERYFIKACJI ONLINE (obowiązkowa)

```
1. Sprawdź listę SVHC (kandydacką):
   https://echa.europa.eu/candidate-list-table

2. Sprawdź Annex XIV (substancje wymagające zezwolenia):
   https://echa.europa.eu/authorisation-list

3. Sprawdź rejestrację substancji w bazie ECHA:
   https://echa.europa.eu/information-on-chemicals

4. Weryfikuj aktualność rozp. REACH i CLP:
   https://isap.sejm.gov.pl (implementacja UE w PL)
   https://eur-lex.europa.eu (teksty źródłowe UE)

5. NDS/NDSCh (sekcja 8 SDS):
   Rozporządzenie MRPiPS — weryfikuj na ELI (RZĄD 1)
```

---

*mod-AC-chemikalia-reach · v1.0 · 2026-05*
*Powiązane: DR-09 POŚ, Prawo farmaceutyczne, DR-06 akcyza/UCC — używaj pełnych modułów wskazanych w tabeli wyżej.*
*Weryfikacja przepisów: echa.europa.eu + ELI (RZĄD 1)*

---

# STANDARDOWE UZUPEŁNIENIE MODUŁU — poziom prawa pracy / prawa karnego

> Ten blok jest częścią obowiązkową modułu. Ma pierwszeństwo przed opisowym użyciem modułu. Nie zastępuje kontroli ISAP; wymusza praktyczny workflow kancelaryjny.

## 1. Intake szczególny

Przed odpowiedzią ustal co najmniej:
- substancja/mieszanina;
- rola podmiotu;
- rejestracja/zezwolenie/ograniczenie;
- SDS;
- organ;
- łańcuch dostaw;

## 2. Mapa proceduralna

```text
Identyfikacja trybu i organu/sądu
  ↓
Kontrola terminu, doręczenia, właściwości i legitymacji
  ↓
Ustalenie faktów materialnych i proceduralnych
  ↓
Matryca dowodowa: fakt → dowód → ciężar dowodu → luka
  ↓
Dobór pisma/środka: wniosek / odwołanie / zażalenie / skarga / pozew / zawiadomienie
  ↓
Walidacja formalna: prawo-polskie-v2/krajowe/shared/FORMAL-CHECK.md + shared/WARUNKI-SKUTECZNOSCI.md
  ↓
Ocena ryzyka: shared/RISK-ASSESSMENT.md + shared/QUALITY-CHECK.md
  ↓
Strategia: minimum, optimum, wariant eskalacyjny
```

## 3. Warunki skuteczności

```text
□ prawidłowy tryb
□ właściwy organ albo sąd
□ termin liczony od prawidłowego zdarzenia
□ legitymacja strony
□ żądanie możliwe prawnie
□ fakty powiązane z podstawą prawną
□ dowody przypisane do każdej tezy
□ kontrola opłat, odpisów, pełnomocnictw i podpisu
□ kontrola ISAP na dzień sporządzenia pisma
□ kontrola stanu prawnego na dzień zdarzenia oraz na dzień orzekania
```

## 4. Matryca dowodowa

Dowody typowe dla tego modułu:
- karty charakterystyki;
- rejestracje;
- umowy dostaw;
- etykiety;
- korespondencja ECHA/organy;
- badania;

Każdy dowód oceniaj według schematu:

```text
Dowód → fakt, który ma wykazać → bezpośredni/pośredni → wiarygodność → ryzyko podważenia → brakujący dowód wzmacniający
```

## 5. Typowe zarzuty i kontrzarzuty

W każdej sprawie przygotuj dwie wersje:

1. argumentację strony inicjującej sprawę,
2. argumentację organu/przeciwnika procesowego.

Typowe ryzyka i kontrargumenty:
- brak danych produktu;
- zła rola w łańcuchu;
- nieaktualna SDS;
- ryzyko wycofania produktu;

## 6. Strategia procesowa

Zastosuj trzy warianty:

### Wariant ostrożny
Minimalizuje ryzyko formalne. Priorytet: termin, kompletność, zabezpieczenie dowodów.

### Wariant ofensywny
Eksponuje naruszenia proceduralne, wadliwość ustaleń, niewłaściwą wykładnię, naruszenie zasady proporcjonalności albo praw strony.

### Wariant eskalacyjny
Zakłada przejście do organu II instancji, WSA/NSA, sądu powszechnego, SN, TSUE, ETPC albo organu sektorowego — tylko gdy wynika to z trybu.

## 7. Quality gate

Przed końcową odpowiedzią sprawdź:

```text
□ Czy moduł działa praktycznie, a nie opisowo?
□ Czy wskazano decydujący element prawny?
□ Czy oddzielono fakty od interpretacji?
□ Czy podano ryzyka przeciwnika/organu?
□ Czy wskazano słabe punkty klienta?
□ Czy każdy przepis i Dz.U. ma kontrolę ISAP albo oznaczenie braku weryfikacji?
□ Czy użyto prawo-polskie-v2/krajowe/shared/MODULE-STANDARD-POLISH-LAW.md?
```

## 8. Łącz obowiązkowo z

| Potrzeba | Moduł współdzielony / skill |
|---|---|
| aktualność prawa | `shared/ISAP-AUDIT-PROTOCOL.md` + `prawo-polskie-v2/krajowe/shared/ISAP-METRYKI-AKTOW.md` |
| stan prawny w czasie | `shared/TEMPORAL-LAW-CHECK.md` |
| braki formalne | `prawo-polskie-v2/krajowe/shared/BRAKI-FORMALNE.md` |
| warunki skuteczności | `shared/WARUNKI-SKUTECZNOSCI.md` |
| dowody | `shared/DOWODY-METODOLOGIA.md` + `analizator-dowodow-v3` |
| ryzyka | `shared/RISK-ASSESSMENT.md` |
| pisma | `pisma-procesowe-v3` albo `pisma-proste-v2` |
| analiza sądowa | `analiza-sadowa-v6` |

## 9. ZMIANY UNIJNE Z DATĄ (CLP, ECHA, obronność) (EUR-Lex/Cellar, odczyt 2027-01-02)

- [OD 2028-07-19: 2026/2655] CLP w nowym brzmieniu: aktualizacja etykiety bez zbędnej zwłoki, najpóźniej 15 miesięcy od nowych wyników klasyfikacji (art. 30); etykieta czytelna, bez sztywnej czcionki (art. 31 ust. 3); reklama dla ogółu ze zdaniem „Przed każdym użyciem przeczytaj informacje zamieszczone w etykiecie…" (art. 48); oferta na odległość pokazuje elementy etykiety (art. 48a). Część zmian z rozp. 2024/2865 została przesunięta na ten sam dzień — nie powołuj jej wcześniejszych terminów bez sprawdzenia art. 2 tego rozporządzenia.
- [OD 2030-01-19: 2026/2655] kontakt elektroniczny dostawcy na etykiecie (art. 17).
- Zapasy: wprowadzone do obrotu przed 31.07.2028 wolno zbywać do 19.07.2030, przed 19.01.2030 — do 19.01.2032 (art. 61 ust. 9–10).
- ECHA: rozp. (UE) 2026/2773 o Agencji — w życie 18.01.2027, stosowane od 19.01.2028 (część od 1.01.2028); przy odwołaniu od decyzji Agencji sprawdź, który akt obowiązywał w jej dniu.
- Gotowość obronna: rozp. (UE) 2026/2382 (od 23.11.2026) dopuszcza szczególne zasady dla obronności w REACH, CLP i produktach biobójczych.
