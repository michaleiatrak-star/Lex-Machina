# mod-UDP-strefy-platnego-parkowania

**Akt:** USG (ustawa o samorządzie gminnym) — t.j. Dz.U. 2026 poz. 662 (zm. po t.j.: 2026/912 od 2026-07-31 — art. 10b; 2026/1273 [OD 2027-03-30: 2026/1273] — art. 36, 37, 37e (dodany)).
**Akt:** UDP (ustawa o drogach publicznych) — t.j. Dz.U. 2025 poz. 889 (zm. po t.j.: 2026/982 od 2026-09-21 — art. 13, 13k, 13naa, 40a).
**Akt:** KPA (Kodeks postępowania administracyjnego) — t.j. Dz.U. 2025 poz. 1691.
**Akt:** UPEA (ustawa o postępowaniu egzekucyjnym w administracji) — t.j. Dz.U. 2026 poz. 1311.
**Akt:** UDIP (ustawa o dostępie do informacji publicznej) — t.j. Dz.U. 2022 poz. 902 (zm. po t.j.: 2025/1844 od 2026-07-01 — art. 10).
**Akt:** KW (Kodeks wykroczeń) — t.j. Dz.U. 2026 poz. 1372 (zm. po t.j.: 2026/1775 [OD 2027-01-07: 2026/1775] — art. 60¹ § 4 pkt 2, 2a, 3 (uchylone)).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-29 (nowelizacje po t.j. — W-2/W-4–W-6: KW — 2026/1775; wcześniej 2026-12-16: przegląd reform 2023–2026: treść i nowelizacje; wcześniej 2026-11-14; W-1: terminy, progi i kwoty porównane z t.j.).
**Stan prawny na dzień:** 2026-12-29 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Status:** nowy moduł 2026-06-09 (weryfikacja online)
**Zakres:** SPP, ŚSPP — opłaty, opłaty dodatkowe, tryb obrony, egzekucja, orzecznictwo NSA

**Źródła (weryfikuj w ELI (RZĄD 1) przed powołaniem):**

| Akt | Dz.U. | Art. | Uwaga |
|---|---|---|---|
| Ustawa o drogach publicznych (UDP) | **Dz.U. 2025 poz. 889 t.j.** ze zm. Dz.U. 2026 poz. 815 (od 4.07.2026), 982 (od 21.09.2026) | art. 13, 13b, 13f | Aktualny t.j. — weryfikuj ELI (RZĄD 1). Poz. 815 dodała wyłącznie art. 20i (czasowe ograniczenia ruchu w sytuacji kryzysowej) — bez wpływu na SPP/ŚSPP |
| Ustawa o postępowaniu egzekucyjnym w administracji (UPEA) | Dz.U. 2026 poz. 1311 t.j. | art. 33 (zarzuty) | Obrona w egzekucji |
| KW | Dz.U. 2026 poz. 1372 t.j. | art. 92 §1 | Niezastosowanie się do znaku drogowego (np. zakaz postoju); sam brak opłaty w SPP/ŚSPP nie jest tym wykroczeniem — skutkiem jest opłata dodatkowa (art. 13f UDP) |
| KPA | Dz.U. 2025 poz. 1691 | art. 189a i n. | Nie dotyczy bezpośrednio opł. park. |

```
⛔ HARD GATE: Stawki opłat w SPP/ŚSPP zmieniają się COROCZNIE (% płacy minimalnej).
Przed każdym powołaniem konkretnych kwot:
  web_search: "maksymalne stawki SPP ŚSPP [rok] minimalne wynagrodzenie art 13b UDP"
  web_search: "opłata dodatkowa parkingowa maksymalna [rok] kwota PLN"
```

---

## ⚡ ALERT — KLUCZOWE USTALENIE PRAWNE

```
Opłata parkingowa i opłata dodatkowa za postój w SPP/ŚSPP:
  → NIE są decyzją administracyjną
  → NIE wymagają wszczęcia postępowania administracyjnego
  → Obowiązek wynika bezpośrednio z przepisu prawa (mocy prawa)
  → Wezwanie do zapłaty (zawiadomienie) NIE jest zaskarżalne do WSA!

LINIA NSA (konsekwentna — weryfikuj orzeczenia.nsa.gov.pl):
  → Wyrok WSA Białystok II SA/Bk 159/24 z 28.05.2024: nie ma przepisu umożliwiającego
    skarżenie działalności zarządcy drogi w zakresie pobierania opłaty dodatkowej art. 13f UDP;
    skarga na niedopuszczalność zażalenia oddalona; kwestionowanie dopiero w postępowaniu
    egzekucyjnym (parafraza, nie cytat; pełny tekst: kopia anylawyer.com, 2026-12-24; CBOSA niedostępna)
  → Obrona: ZARZUT w sprawie egzekucji, do WIERZYCIELA przez organ egzekucyjny (art. 33 § 1 UPEA);
    wniesiony w ciągu 7 dni od doręczenia odpisu TW ZAWIESZA egzekucję (art. 35 § 1 UPEA)

→ STRATEGIA: NIE składaj skargi do WSA na wezwanie do zapłaty!
  Poczekaj na wszczęcie egzekucji → złóż zarzuty (art. 33 UPEA)
```

---

## 1. INTAKE — PYTANIA OBOWIĄZKOWE

```
□ Mamy: wezwanie do zapłaty (zawiadomienie) / tytuł wykonawczy / egzekucję?
  → Tytuł wykonawczy: zarzut najlepiej w 7 dni (zawieszenie, art. 35 § 1 UPEA); później nadal dopuszczalny
□ Gdzie stał pojazd: droga publiczna w SPP/ŚSPP czy parking prywatny?
  → Droga publiczna: przepisy UDP
  → Parking prywatny (deweloper, galeria): umowa cywilna, BCC/UOKiK
□ Czy strefa jest właściwie oznakowana (znaki D-44 lub D-44b)?
□ Czy opłata wniesiona, ale zawiadomienie wystawiono mimo to?
□ Czy pojazd uprawniony do zwolnienia (niepełnosprawny, służby, itp.)?
□ Czy identyfikator/karta był widoczny za szybą?
□ Jaka kwota: opłata parkingowa (niezapłacona) czy opłata DODATKOWA?
□ Czy jest uchwała rady gminy dla tej SPP/ŚSPP (obowiązek uchwały)?
```

---

## 2. SYSTEM SPP/ŚSPP — PODSTAWY PRAWNE

### Typy stref
```
SPP — Strefa Płatnego Parkowania (art. 13b ust. 1 UDP):
  → Postój w wyznaczonym miejscu, w określone DNI ROBOCZE, w określonych godzinach
    lub całodobowo
  → Obszar: charakteryzujący się "znacznym deficytem miejsc postojowych"
  → Decyzja: uchwała rady gminy na wniosek wójta/burmistrza/prezydenta

ŚSPP — Śródmiejska Strefa Płatnego Parkowania (art. 13b ust. 1a + 2a UDP):
  → Opłata w określone dni lub codziennie — uchwała MOŻE objąć także weekendy i święta (sprawdź uchwałę)
  → Obszar: "zgrupowanie intensywnej zabudowy funkcjonalnego śródmieścia"
  → Stawki: wyższe (do 0,45% płacy min. za pierwszą godzinę = 3× max SPP)
  → Uzdrowiska: strefa A i B

KTO USTANAWIA:
  → Rada gminy (rada miasta) uchwałą na wniosek wójta/burmistrza/prezydenta, zaopiniowany przez organy
    zarządzające drogami i ruchem na drogach (art. 13b ust. 3); ŚSPP: uprzednia analiza rotacji (ust. 2b)
  → Uchwała = akt prawa miejscowego (art. 87 ust. 2 Konstytucji)
  → Uchwała musi określać: granice, wysokość opłat, zasady pobierania,
    ewentualne abonamentowe/zerowe stawki, opłatę dodatkową
```

### Stawki opłat (powiązane z płacą minimalną — WERYFIKUJ co roku)
```
Minimalne wynagrodzenie: 2026 — 4 806 zł (rozp. RM Dz.U. 2025 poz. 1242 § 1); 2027 — 4 950 zł (Dz.U. 2026 poz. 1213 § 1)
  ✅ [VER: ELI text.pdf, RZĄD 1, 2026-11-14]

MAKSYMALNE STAWKI ZA 1. GODZINĘ (art. 13b ust. 4 pkt 1 UDP; nie może przekraczać — zaokrąglaj w dół do grosza):
  SPP   — 0,15% płacy min. (lit. a): 2026 → 7,20 zł (7,209); 2027 → 7,42 zł (7,425)
  ŚSPP  — 0,45% płacy min. (lit. b): 2026 → 21,62 zł (21,627); 2027 → 22,27 zł (22,275)
PROGRESJA (art. 13b ust. 5): przez pierwsze 3 godziny, max +20% względem poprzedniej godziny;
  4. godzina i kolejne ≤ stawce za 1. godzinę

OPŁATA DODATKOWA (art. 13f UDP):
  → Za NIEUISZCZENIE opłaty za postój
  → Określa: RADA GMINY uchwałą
  → Max (art. 13f ust. 2): 10% płacy min. — 2026: 480,60 zł; 2027: 495,00 zł (2025: 466,60 zł)
  → Niższa opłata dodatkowa (np. za szybką zapłatę) tylko, gdy przewiduje ją uchwała; ustawa ulg nie zna

ZWOLNIENIA OD OPŁAT (art. 13 ust. 3 UDP — weryfikuj pełną listę):
  → Pojazdy Sił Zbrojnych RP / sił zbrojnych obcych (gdy umowa)
  → Służby ratownicze, Straż Graniczna, Policja, ABW, SOP, SWW itp.
  → Pojazdy zarządów dróg; pojazdy elektryczne (ust. 3 pkt 1 lit. b, e); autobusy szkolne (pkt 2)
  ⛔ Karta parkingowa NIE daje zwolnienia ustawowego w SPP/ŚSPP — ust. 4 pkt 2 dotyczy tylko
     przepraw promowych; zwolnienie wynika wyłącznie z uchwały (stawka zerowa, art. 13b ust. 4 pkt 2)
  → Inne zwolnienia lokalne uchwałą rady gminy (np. mieszkańcy, pierwsze 15 min.)

ODHOLOWANIE — maksima z obwieszczenia MF (art. 130a ust. 6c PRD); stawkę powiatu ustala uchwała:
  do 3,5 t:  2026 — 749 zł + 65 zł/doba (M.P. 2025 poz. 723); 2027 — 770 zł + 67 zł/doba (M.P. 2026 poz. 727)
  motocykl:  2026 — 348 zł + 48 zł/doba; 2027 — 358 zł + 50 zł/doba (te same obwieszczenia)
```

---

## 3. TRYB OBRONY — KROK PO KROKU

### A. Gdy dostałeś ZAWIADOMIENIE (wezwanie do zapłaty) za wycieraczką
```
STATUS: Wezwanie = pismo informacyjne, NIE decyzja, NIE tytuł wykonawczy

OPCJA 1: Zapłacić (jeśli słuszne)
  → Zazwyczaj: obniżona stawka przy szybkiej płatności (weryfikuj uchwałę gminy)
  → Termin: zgodnie z zawiadomieniem (zazwyczaj 14–30 dni)

OPCJA 2: NIE płacić gdy niesłuszne
  → NIE składaj skargi do WSA! (odrzucona — brak zaskarżalności)
  → Poczekaj na wszczęcie egzekucji
  → WTEDY: złóż ZARZUT do wierzyciela przez organ egzekucyjny (art. 33 § 1 UPEA)

OPCJA 3: Reklamacja do zarządcy drogi (nieformalnie)
  → Brak formalnej podstawy, ale często skuteczna praktycznie
  → Zwróć się pisemnie / przez BIP / e-mail z dowodem braku naruszenia
  → Zarząd drogi może cofnąć zawiadomienie przed egzekucją
  → KLUCZOWE: zachowaj dowody (zdjęcia, paragon z parkomatu, potwierdzenie płatności)
```

### B. Gdy dostałeś TYTUŁ WYKONAWCZY (TW) — egzekucja wszczęta
```
TERMIN zarzutu (UPEA t.j. Dz.U. 2026 poz. 1311):
  → w 7 dni od doręczenia odpisu TW: egzekucja zawieszona z mocy prawa (art. 35 § 1)
  → później: nadal dopuszczalny, bez zawieszenia; terminy końcowe z art. 33 § 5:
    do zapłaty całości należności z odsetkami i kosztami (pkt 2); 30 dni od wyegzekwowania
    całości (pkt 1); 7 dni od doręczenia postanowienia o umorzeniu egzekucji (pkt 3)

PODSTAWY ZARZUTU (art. 33 § 2 UPEA — katalog zamknięty):
  1. nieistnienie obowiązku
  2. określenie obowiązku niezgodnie z jego treścią (tu: wynikającą z przepisu, pkt 2 lit. c)
  3. błąd co do zobowiązanego
  4. brak uprzedniego doręczenia upomnienia, jeżeli jest wymagane (art. 15 § 1)
  5. wygaśnięcie obowiązku w całości albo w części
  6. brak wymagalności (odroczenie, raty, inna przyczyna)

NAJSKUTECZNIEJSZE ARGUMENTY w sprawach parkingowych:
  □ Pojazd nie stał w SPP/ŚSPP (poza granicami strefy — wymagaj mapy strefy)
  □ Uchwała przewiduje stawkę zerową dla karty parkingowej, a jej warunki były spełnione
  □ Opłata był wniesiona (dowód płatności: paragon, SMS, aplikacja)
  □ Pojazd był uprawniony do zwolnienia z mocy prawa (służby ratownicze itp.)
  □ Brak właściwego oznakowania (znak D-44/D-44b) w miejscu postoju
  □ Uchwała gminy wadliwa (niezgodna z UDP) — argument do zaskarżenia uchwały
  □ Przedawnienie — 5 lat od końca roku, w którym opłata powinna być uiszczona (art. 40d ust. 3 UDP, nie art. 70 OP)

ORGAN ROZPATRUJĄCY ZARZUTY:
  → WIERZYCIEL (zarząd / zarządca drogi) — organ egzekucyjny tylko przekazuje zarzut (art. 34 § 1–2 UPEA)
  → Postanowienie: oddala, uznaje w całości lub części albo stwierdza niedopuszczalność
  → Zażalenie (art. 34 § 3 UPEA), 7 dni od doręczenia (art. 141 § 2 KPA w zw. z art. 18 UPEA)
  → Skarga do WSA: po wyczerpaniu trybu administracyjnego
```

### C. Parking prywatny — odrębny reżim prawny
```
Parking na terenie galerii, osiedla, centrum handlowego = NIE podlega UDP
  → Umowa cywilna (art. 750 KC — umowa o świadczenie usług)
  → Zasady określone w regulaminie parkingu (tabela/tablice)
  → Spór: droga cywilna (sąd powszechny) lub ADR
  → KLAUZULE ABUZYWNE: jeśli stawka kary nieproporcjonalna (art. 385¹ KC)
  → Dawny rejestr klauzul (rejestr.uokik.gov.pl): od 18.04.2026 tylko materiał historyczny (art. 9 i 12 ustawy Dz.U. 2015 poz. 1634)
  → Decyzje UOKiK ws. parkingów: uokik.gov.pl

POPULARNE SCHEMATY PRYWATNYCH PARKINGOW:
  → "Opłata manipulacyjna" za brak biletu — weryfikuj klauzule w regulaminie
  → Monitoring + "wezwanie do zapłaty" od firmy zewnętrznej
  → W orzecznictwie: firmy windykacyjne działające w imieniu właścicieli parkingów
    → sprawdź legalność cesji wierzytelności i umowy z właścicielem parkingu
  → web_search: "parking prywatny wezwanie do zapłaty klauzula abuzywna UOKiK 2024 2025"
```

---

## 4. KARTA PARKINGOWA

```
Podstawa: art. 8 ust. 1–4 Prawo o ruchu drogowym (weryfikuj w ELI (RZĄD 1) — Dz.U. 2024 poz. 1251)
Organ wydający: przewodniczący powiatowego zespołu ds. orzekania o niepełnosprawności (art. 8 ust. 4 PRD)

UPRAWNIENIA Z KARTY PARKINGOWEJ:
  → Postój na stanowiskach wyznaczonych dla pojazdów z kartą (art. 12a UDP)
  → Niestosowanie się do niektórych znaków zakazu ruchu lub postoju (art. 8 ust. 1 PRD)
  → Opłata w SPP/ŚSPP: zwolnienie tylko, gdy przewiduje je uchwała rady gminy (sprawdź warunki:
    koperta, widoczność karty)
  ⚠️ Karta nie zwalnia z parkowania w miejscach zabronionych (bezwzględny zakaz)
  ⚠️ Karta za przednią szybą — widoczne zabezpieczenia, numer i data ważności muszą dać się odczytać (art. 8 ust. 3 PRD)

ODMOWA UZNANIA KARTY przez zarządcę:
  → Najpierw: dokumentacja fotograficzna karty w pojeździe (własne zdjęcia)
  → Następnie: zarzuty do TW gdy egzekucja (błąd co do osoby / brak obowiązku)
  → web_search: "karta parkingowa strefa SPP zwolnienie z opłat kontroler 2024 2025"
```

---

## 5. ZASKARŻENIE UCHWAŁY RADY GMINY O SPP/ŚSPP

```
Uchwała rady gminy o SPP/ŚSPP = akt prawa miejscowego

KTO MOŻE ZASKARŻYĆ:
  → Każdy czyj interes prawny/uprawnienie naruszono (art. 101 ustawy o samorządzie gminnym)
  → Termin: w każdym czasie (art. 53 § 2a PPSA)

PODSTAWY ZASKARŻENIA:
  □ Stawki powyżej maksimum z UDP (art. 13b ust. 4)
  □ ŚSPP ustalona bez uprzedniej analizy rotacji (art. 13b ust. 2b — wymóg tylko dla ŚSPP); SPP lub ŚSPP bez
    znacznego deficytu miejsc postojowych (ust. 2, 2a) albo bez opinii zarządzających drogami i ruchem (ust. 3)
  □ Brak wymaganych elementów uchwały
  □ Uchwała wprowadzona bez zachowania wymaganej procedury

TRYB: skarga do WSA → wyrok → kasacja do NSA (30 dni)

WERYFIKUJ: orzeczenia.nsa.gov.pl → "SPP uchwała rady gminy zaskarżenie 2023 2024 2025"
```

---

## 6. QUALITY GATE

```
□ Czy to SPP/ŚSPP (droga publiczna) czy parking prywatny?
  → Dwie różne ścieżki prawne!
□ Co mamy: wezwanie do zapłaty / tytuł wykonawczy / egzekucja czynna?
□ Tytuł wykonawczy → czy trwa 7 dni dające zawieszenie egzekucji (art. 35 § 1 UPEA)? Jeśli nie — terminy z art. 33 § 5
□ Czy postój był w wyznaczonym miejscu w strefie?
□ Czy pojazd miał kartę parkingową widoczną za szybą?
□ Czy opłata była wniesiona (zachowaj dowód: paragon, SMS, potwierdzenie app)?
□ Czy miejsca zostały właściwie oznakowane (znaki D-44/D-44b)?
□ Stawki opłat: weryfikuj przez web_search aktualną uchwałę gminy
□ Nie składaj skargi do WSA na wezwanie — tylko zarzuty w egzekucji!
```

---

## POWIĄZANIA

| Sytuacja | Skill / Moduł |
|---|---|
| Zarzuty do TW (art. 33 UPEA) | `pisma-procesowe-v3` + `dr-05/mod-UPEA-egzekucja-administracyjna` |
| Klauzule abuzywne parking prywatny | `analizator-umow-v1` → `mod-shared-abusive-clauses` |
| Zaskarżenie uchwały SPP | `pisma-procesowe-v3` + `dr-05-prawo-administracyjne-sadowoadministracyjne/modules/mod-KPA-postepowanie-administracyjne.md` |
| Kara za wykroczenie parkingowe (art. 92 KW) | `mod-KW-kodeks-wykroczen` + `mod-grzywny-mandaty-szczegolowe` |
| Odwołanie od decyzji administracyjnej | `dr-05-prawo-administracyjne-sadowoadministracyjne/modules/mod-KPA-postepowanie-administracyjne.md` |
| Grzywny i mandaty karne | `mod-grzywny-mandaty-szczegolowe` |

---

## ŹRÓDŁA ONLINE

```
UDP t.j.: isap.sejm.gov.pl → WDU20250000889 → art. 13, 13b, 13f
UPEA t.j.: isap.sejm.gov.pl → WDU20260001311 → art. 33–35 (zarzut)
KW: isap.sejm.gov.pl → WDU20260001372

NSA orzecznictwo (parkingowe):
  orzeczenia.nsa.gov.pl → szukaj: "strefa płatnego parkowania opłata dodatkowa zaskarżenie"
WSA Białystok II SA/Bk 159/24 z 28.05.2024:
  orzeczenia.nsa.gov.pl → wyszukaj sygn.

web_search:
  "SPP ŚSPP stawki 2026 maksymalne minimalne wynagrodzenie"
  "opłata dodatkowa parkingowa maksymalna 2026 kwota gmina"
  "karta parkingowa strefa SPP zwolnienie z opłat 2024 2025 NSA"
  "odholowanie samochód stawki maksymalne 2026 rozporządzenie MI"
  "parking prywatny wezwanie zapłaty klauzula abuzywna UOKiK 2024 2025"
  "uchwała SPP zaskarżenie WSA NSA 2024 2025"
```

---
*mod-UDP-strefy-platnego-parkowania.md · DR-08 · 2026-06-09*
*Podstawa: UDP (Dz.U. 2025 poz. 889 ze zm. 2026 poz. 815, 982) + UPEA (Dz.U. 2026 poz. 1311 t.j.) + KW (Dz.U. 2026 poz. 1372 t.j.)*
*Weryfikuj stawki: web_search co roku (% płacy minimalnej)*
