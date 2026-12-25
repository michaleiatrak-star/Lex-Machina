# mod-UPEA-egzekucja-administracyjna

**Akt:** KPA — t.j. Dz.U. 2025 poz. 1691 (stan 2025-11-03).
**Akt:** PPSA — t.j. Dz.U. 2026 poz. 143 (zm. 2025/1882 od 2026-03-01 — art. 175 § 3 pkt 1; 2026/846 od 2026-06-26 — art. 53 § 1, 264 § 2; 2023/1860 [OD 2029-10-01: 2023/1860] — art. 66 (doręczenia); 2020/2320 [OD 2029-10-01: 2020/2320] — art. 12b, 37, 37a, 46, 47, 48, 49a, 54, 65, 65a (dodany), 65b (dodany), 67, 70, 74a (uchylony), 75, 77, 83, 156).
**Akt:** UPEA (ustawa o postępowaniu egzekucyjnym w administracji) — t.j. Dz.U. 2026 poz. 1311 (stan 2026-08-31; zm. 2026/1003 od 2026-10-28 — art. 17).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-11-14 (W-1: terminy i progi porównane z t.j.).
**Stan prawny na dzień:** 2026-11-14 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Status:** moduł klasy kancelaryjnej — poziom DR-03
**Źródło weryfikacji:** UPEA — Dz.U. 2026 poz. 1311 t.j. (ogł. 9.10.2026; obejmuje zm. 2026/516, 739 i 1003; art. 17 § 1a w dwóch brzmieniach — dotychczasowym do 27.10.2026 i nadanym art. 116 ustawy 2026/1003 od 28.10.2026 (odnośniki 13–14 t.j.); brak zmian po t.j. (ELI 2026-10-12, obwieszczenie odczytane)) | KPA — Dz.U. 2025 poz. 1691 | PPSA — Dz.U. 2026 poz. 143
**Data weryfikacji online:** 2026-06-05
**Zasada:** Każde brzmienie przepisu przed powołaniem → isap.sejm.gov.pl

---

## ⚠️ ZASADA KRYTYCZNA — EGZEKUCJA ADMINISTRACYJNA ≠ EGZEKUCJA KOMORNICZA

```
Egzekucja administracyjna (UPEA) — obowiązki z aktów administracyjnych
  → Wierzycielem jest organ (US, ZUS, organ samorządowy, inne)
  → Organem egzekucyjnym jest naczelnik US, dyrektor oddziału ZUS, starosta lub inny
  → Środki egzekucyjne: zajęcie wynagrodzenia, rachunku, wierzytelności, ruchomości
  → Kontrola: zarzuty (do wierzyciela, ZA POŚREDNICTWEM organu
    egzekucyjnego, art. 33 §1 UPEA) → zażalenie na postanowienie w sprawie
    zarzutów (do organu odwoławczego WŁAŚCIWEGO DLA WIERZYCIELA, ZA
    POŚREDNICTWEM organu, który wydał postanowienie, art. 17 i art. 34 §3
    UPEA; gdy organem wyższego stopnia jest minister albo takiego organu
    brak — do tego samego organu, odpowiednio art. 127 §3 KPA, 7 dni,
    art. 17 §1a; na OSZACOWANIE zajętej ruchomości służy nie zażalenie,
    lecz SKARGA do organu egzekucyjnego w 7 dni, art. 99 §2) → skarga do WSA. Zweryfikowano
    online 2026-07-25 — patrz `prawo-polskie-v2/krajowe/shared/ZAZALENIE-ADRESAT-GATE.md`.

Egzekucja komornicza (KPC) — obowiązki z wyroków i nakazów sądowych
  → DR-02 → mod-KPC-egzekucja-windykacja
```

---

## 1. CORE

### Zakres modułu
Tytuł wykonawczy administracyjny, upomnienie, zarzuty w postępowaniu egzekucyjnym, skarga na czynności egzekucyjne, zajęcie wynagrodzenia / rachunku bankowego / wierzytelności / ruchomości / nieruchomości, koszty egzekucyjne, zawieszenie i umorzenie egzekucji, egzekucja obowiązków niepieniężnych.

### Akty i źródła kontrolne

| Akt | Dz.U. |
|---|---|
| Ustawa o postępowaniu egzekucyjnym w administracji (UPEA) | Dz.U. 2026 poz. 1311 t.j. (ogł. 9.10.2026; obejmuje zm. 2026/516, 739 i 1003; art. 17 § 1a w dwóch brzmieniach — dotychczasowym do 27.10.2026 i nadanym art. 116 ustawy 2026/1003 od 28.10.2026 (odnośniki 13–14 t.j.); brak zmian po t.j. (ELI 2026-10-12, obwieszczenie odczytane)) |
| KPA | Dz.U. 2025 poz. 1691 t.j. |
| PPSA | Dz.U. 2026 poz. 143 t.j. |

> ⚠️ **NOWELIZACJA OBJĘTA t.j. 2026/1311 — ustawa z 15.05.2026, Dz.U. 2026 poz. 739**
> (ustalona 2026-08-15 przy zamykaniu flagi audytowej F-16; wcześniej znany był
> wyłącznie numer druku sejmowego 2319). Zakres:
> 1. **art. 67da — „Portal eLicytacje KAS"**: system teleinformatyczny prowadzony przez
>    Szefa KAS; naczelnik urzędu skarbowego może prowadzić w nim licytacje elektroniczne oraz
>    sprzedaż z wolnej ręki ruchomości i nieruchomości, a także publikuje obwieszczenia
>    i protokoły opisu i oszacowania nieruchomości.
> 2. **art. 3a § 1** — rozszerzenie katalogu o środki z doładowań (art. 331 ust. 9 Prawa
>    komunikacji elektronicznej).
> 3. Wejście w życie: po upływie 14 dni od dnia ogłoszenia.
>
> ⛔ Wiersz „Zajęcie nieruchomości → licytacja" w sekcji środków egzekucyjnych opisuje
> stan SPRZED tej zmiany. **Przed powołaniem trybu licytacji w piśmie** — sprawdzić
> brzmienie art. 67da i przepisów o sprzedaży (art. 105–111f UPEA) w ISAP.
> Weryfikacja: dziennikustaw.gov.pl (Rząd 1, snippet — bezpośredni `web_fetch`
> ROBOTS_DISALLOWED) + prosteustawy.pl/akt/WDU20260000739 (Rząd 2B).

---

## 2. INTAKE

```
□ Rodzaj obowiązku: pieniężny (podatek, ZUS, grzywna) czy niepieniężny?
□ Kto jest wierzycielem (art. 5), a kto organem egzekucyjnym (art. 19–20)? — to mogą być różne organy
□ Czy istnieje tytuł wykonawczy (TW-1 lub inny)?
□ Czy doręczono upomnienie (także przy obowiązkach niepieniężnych; wyjątki — art. 15 § 1 i 3a–5)?
□ Jaki środek egzekucyjny zastosowano?
□ Czy jest podstawa do zarzutów (art. 33 UPEA)?
□ Terminy: kiedy doręczono zajęcie / upomnienie / tytuł wykonawczy?
□ Czy istnieje podstawa do zawieszenia lub umorzenia?
```

---

## 3. PROCEDURA

### Schemat egzekucji administracyjnej

```
Powstanie obowiązku (decyzja, przepis ustawy, deklaracja podatkowa)
  ↓
Obowiązek niewykonany w terminie → wymagane UPOMNIENIE (pieniężne i niepieniężne; chyba że przepis szczególny lub rozporządzenie z art. 15 § 5 zwalnia)
  → Egzekucja może być wszczęta dopiero po upływie 7 dni od doręczenia upomnienia (art. 15 § 1 zd. 2 UPEA);
    koszty upomnienia obciążają zobowiązanego i powstają z chwilą doręczenia (art. 15 § 2)
  ↓ [brak zapłaty]
Wystawienie TYTUŁU WYKONAWCZEGO (TW-1 lub inny wzór)
  ↓
Wszczęcie egzekucji — zawiadomienie o zajęciu
  ↓
ZARZUT zobowiązanego (art. 33 UPEA) — do wierzyciela za pośrednictwem organu egz.;
  terminy KOŃCOWE z art. 33 § 5, a dla ZAWIESZENIA egzekucji 7 dni od doręczenia odpisu TW
  (art. 35 § 1) — patrz tabela niżej
SKARGA NA CZYNNOŚĆ EGZEKUCYJNĄ (art. 54 UPEA) — 7 dni od doręczenia odpisu dokumentu
  stanowiącego podstawę czynności, do organu egzekucyjnego
  ↓ [rozpatrzenie przez wierzyciela i organ egzekucyjny]
ZAŻALENIE na postanowienie o zarzutach — 7 dni
  ↓
SKARGA DO WSA na postanowienie ostateczne
```

### Terminy — ABSOLUTNY PRIORYTET

```
⛔ NAPRAWIONE 2026-09-12h / odtworzone 2026-09-16 (F-189). ✅ [VER] RZĄD 1 2026-09-16
— UPEA `Dz.U. 2026 poz. 1311` t.j. (ogł. 9.10.2026; obejmuje zm. 516 i 739, które zmieniały art. 3a
i przepisy o sprzedaży, NIE art. 15, 33, 54, 80, oraz zm. 2026/1003 — tylko art. 17 § 1a, nowe brzmienie
od 28.10.2026, w t.j. obok dotychczasowego; brak zmian po t.j., ELI 2026-10-12).
Zarzut w sprawie egzekucji (art. 33 § 5 UPEA) — wnosi się NIE PÓŹNIEJ NIŻ:
  1) 30 dni od wyegzekwowania w całości obowiązku, kosztów upomnienia
     i kosztów egzekucyjnych;
  2) do dnia wykonania w całości obowiązku niepieniężnego albo zapłaty
     w całości należności z odsetkami, kosztami upomnienia i egzekucyjnymi;
  3) 7 dni od doręczenia postanowienia o UMORZENIU postępowania.
  ⛔ „7 dni od doręczenia TW" NIE jest terminem DOPUSZCZALNOŚCI. Dopóki
  egzekucja trwa i obowiązek nie został wykonany — zarzut jest dopuszczalny.
  ⭐⭐⭐ ALE tylko zarzut wniesiony w **7 DNI od doręczenia odpisu TW**
  ZAWIESZA postępowanie egzekucyjne (art. 35 § 1), do ostatecznego
  postanowienia w sprawie zarzutu. Zarzut późniejszy tego skutku nie ma —
  wnoś w 7 dni, gdy tylko to możliwe.
  ⛔ Dawna adnotacja „POTWIERDZONE, Rząd 2B" przy regule „7 dni od TW"
  była błędna: dla terminów zawitych weryfikację domyka wyłącznie RZĄD 1.
Zażalenie na postanowienie:               7 dni od doręczenia postanowienia (adresat: patrz sekcja wyżej i `prawo-polskie-v2/krajowe/shared/ZAZALENIE-ADRESAT-GATE.md` — NIE zakładaj domyślnie sądu)
Skarga na czynność egzekucyjną:           7 dni od doręczenia zobowiązanemu odpisu dokumentu
                                          stanowiącego podstawę czynności; do organu egzekucyjnego,
                                          który jej dokonał (art. 54 § 3 UPEA)
Skarga do WSA na postanowienie ostateczne: 30 dni od doręczenia
⚠️ Terminy ZAWITE — weryfikuj aktualne brzmienie UPEA w ELI (RZĄD 1).
```

### Podstawy zarzutu (art. 33 § 2 UPEA — katalog ZAMKNIĘTY, ✅ [VER] RZĄD 1 2026-09-16)

```
Zarzut może opierać się wyłącznie na:
  □ 1) nieistnieniu obowiązku
  □ 2) określeniu obowiązku niezgodnie z treścią obowiązku wynikającego
       z orzeczenia (art. 3–4), dokumentu (art. 3a § 1) lub przepisu prawa
  □ 3) błędzie co do zobowiązanego
  □ 4) braku uprzedniego doręczenia upomnienia, jeżeli jest wymagane
  □ 5) wygaśnięciu obowiązku w całości albo w części
  □ 6) braku wymagalności (odroczenie terminu, raty, inna przyczyna)

⛔ „Zbyt uciążliwy środek egzekucyjny" NIE jest podstawą zarzutu — to podstawa
SKARGI NA CZYNNOŚĆ EGZEKUCYJNĄ (art. 54 § 1 pkt 2), obok czynności dokonanej
z naruszeniem ustawy (pkt 1). Ten sam argument jako zarzut zostanie oddalony.
(Dawna lista: „zbyt uciążliwy środek", „niewłaściwy organ", „wymogi formalne TW"
— stan sprzed nowelizacji, nieaktualny.)

UWAGA: Zarzuty NIE służą do ponownego badania zasadności decyzji źródłowej
  → Kwestionowanie decyzji: tryb odwoławczy KPA / skarga do WSA, nie zarzuty w egzekucji
```

---

## 4. ŚRODKI EGZEKUCYJNE — KWALIFIKATOR

### Obowiązki pieniężne

| Środek | Organ egzekucyjny | Uwagi |
|---|---|---|
| Zajęcie wynagrodzenia za pracę | Naczelnik US; w swoim zakresie też dyrektor oddziału ZUS i organ gminy miejskiej (art. 19 § 2 i 4 — także niżej przy rachunku i wierzytelnościach) | Kwoty wolne: Kodeks pracy (art. 9 § 1 UPEA) |
| Zajęcie rachunku bankowego (art. 80 § 1–2 UPEA) | Naczelnik US | Kwota wolna — NIE w UPEA: art. 54 ust. 1 Prawa bankowego (`Dz.U. 2026 poz. 38`) — 75 % minimalnego wynagrodzenia miesięcznie, tylko rachunki oszczędnościowe, oszczędnościowo-rozliczeniowe i lokaty oszczędnościowe osób fizycznych (nie rachunek firmowy); osobno wolne od zajęcia są świadczenia z art. 80 § 2a UPEA, m.in. alimentacyjne, rodzinne, wychowawcze i z pomocy społecznej (formuła, kwota zmienia się co roku — `prawo-polskie-v2/krajowe/shared/oplaty/04-wartosci-powtarzalne-kotwice.md` 4f) |
| Zajęcie wierzytelności pieniężnej | Naczelnik US | |
| Zajęcie ruchomości | Naczelnik US | Spis i oszacowanie |
| Zajęcie nieruchomości | Naczelnik US | Wpis do KW, licytacja |
| Przymusowe ściągnięcie | Naczelnik US | |

### Obowiązki niepieniężne

```
Grzywna w celu przymuszenia:
  → Może być nakładana kilkakrotnie (art. 121 § 1); ⛔ przy obowiązku z prawa
    BUDOWLANEGO — JEDNORAZOWA, chyba że chodzi o nieoszpecający stan obiektu (§ 4)
  → Jedna grzywna do 10 000 zł, łącznie do 50 000 zł; osoby prawne i jednostki
    organizacyjne: 50 000 zł i 200 000 zł (§ 2–3); przymusowa rozbiórka budynku —
    odrębny wzór (§ 5)
  → Po wykonaniu obowiązku: wniosek o umorzenie grzywny nieuiszczonej (art. 125),
    zwrot uiszczonej w 75 % lub w całości — fakultatywnie (art. 126)
  
Wykonanie zastępcze:
  → Organ wykonuje obowiązek na koszt zobowiązanego

Odebranie rzeczy ruchomych / nieruchomości:
  → Przy obowiązku wydania

Przymus bezpośredni:
  → Ostateczność — przy obowiązkach o charakterze osobistym
```

---

## 5. ZAWIESZENIE I UMORZENIE EGZEKUCJI

```
ZAWIESZENIE (art. 56 UPEA — weryfikuj w ELI (RZĄD 1)):
  → Na żądanie wierzyciela (§ 1 pkt 4)
  → Wstrzymanie wykonania, odroczenie terminu albo raty (§ 1 pkt 1)
  → Śmierć zobowiązanego, gdy obowiązek nie jest z nim ściśle związany, a egzekucja
    toczy się z rzeczy lub prawa, które nie wygasło (§ 1 pkt 2)
  → Utrata zdolności do czynności prawnych przy braku przedstawiciela (§ 1 pkt 3)
  → Zarzut wniesiony w 7 dni od doręczenia odpisu TW (art. 35 § 1)
  ⛔ Samo zaskarżenie decyzji źródłowej do WSA NIE zawiesza egzekucji — potrzebne
    wstrzymanie wykonania (art. 61 § 2–3 PPSA)

UMORZENIE (art. 59 UPEA — weryfikuj w ELI (RZĄD 1)):
  □ Obowiązek wygasł, nie istnieje, nie jest wymagalny, błąd co do osoby, brak upomnienia —
    umorzenie na wniosek WIERZYCIELA albo z urzędu, gdy organ jest wierzycielem (§ 1a);
    zobowiązany działa ZARZUTEM z art. 33 (uznanie → umorzenie, art. 34 § 4 pkt 3)
  □ Egzekucja jest niedopuszczalna (§ 1 pkt 1)
  □ TW nie spełnia wymogów art. 27 (§ 1 pkt 3)
  □ Wierzyciel wnosi o umorzenie (§ 1 pkt 6)
  □ Brak majątku lub dochodu przewyższającego koszty egzekucyjne — organ MOŻE umorzyć (§ 2)
```

---

## 6. KOSZTY EGZEKUCYJNE

> ⚠️ Stawki opłat egzekucyjnych — weryfikuj aktualne przepisy UPEA i rozporządzeń w ELI (RZĄD 1).

```
Koszty egzekucyjne obciążają zobowiązanego:
  → Opłata manipulacyjna i egzekucyjna, opłaty za czynności, wydatki (art. 64–64c)
  → Opłata egzekucyjna: 10 % wyegzekwowanych środków; 5 % przy zapłacie po wszczęciu
    egzekucji (art. 64 § 4–5, z limitami na każdy TW)
  → Koszty upomnienia — osobno, na rzecz wierzyciela (art. 15 § 2)
  → Wierzyciel pokrywa koszty m.in. przy niezgodnym z prawem wszczęciu egzekucji (art. 64c § 3)

Kwestionowanie kosztów (nie zarzut z art. 33):
  → Wniosek o postanowienie w sprawie wysokości kosztów w 30 dni od wyegzekwowania, zapłaty
    całości albo ostateczności umorzenia (art. 64c § 9 pkt 1) → zażalenie (§ 10)
```

---

## 7. DOWODY

| Teza | Dowód | Źródło | Siła | Luka | Działanie |
|---|---|---|---|---|---|
| Brak doręczenia upomnienia | Brak potwierdzenia odbioru | wnioskodawca | wysoka | spór o doręczenie | awizo / usługa pocztowa |
| Wygaśnięcie obowiązku | Dowód zapłaty, decyzja uchylająca | bank / organ | wysoka | — | wyciąg bankowy + pokwitowanie |
| Błąd co do osoby | PESEL, dane z TW vs rzeczywiste | dokumenty tożsamości | wysoka | — | porównanie danych |
| Zbyt uciążliwy środek (SKARGA z art. 54 § 1 pkt 2, nie zarzut) | Proporcja środka do kwoty / sytuacja majątkowa | dokumenty finansowe | średnia | — | dowód innych aktywów |
| Niedopuszczalność egzekucji | Brak podstawy prawnej TW / przedawnienie | akta organu | wysoka | — | oblicz termin przedawnienia |

---

## 8. STRATEGIA

### Perspektywa zobowiązanego

1. Sprawdź czy doręczono upomnienie i tytuł wykonawczy prawidłowo.
2. Zarzut — wyłącznie z podstaw art. 33 § 2 UPEA, najlepiej w 7 dni od doręczenia odpisu TW
   (zawiesza egzekucję, art. 35 § 1), najpóźniej w terminach końcowych z art. 33 § 5;
   uciążliwość środka lub wadliwa czynność — skarga z art. 54 w 7 dni (art. 54 § 3).
3. Przy kwestionowaniu decyzji źródłowej — tryb odwoławczy KPA, nie zarzuty.
4. Przy zaskarżeniu decyzji źródłowej do WSA: skarga nie wstrzymuje wykonania — złóż wniosek o wstrzymanie (art. 61 § 2–3 PPSA); dopiero ono zawiesza egzekucję (art. 56 § 1 pkt 1 UPEA).
5. Przy nieregularnych dochodach — wnioskuj do wierzyciela o rozłożenie na raty (podatki — art. 67a Ordynacji podatkowej; składki ZUS — umowa, art. 29 ustawy systemowej); raty zawieszają egzekucję (art. 56 § 1 pkt 1 UPEA).

### Perspektywa wierzyciela / organu

1. Upomnienie musi być doręczone przed wszczęciem egzekucji — brak = podstawa zarzutu (art. 33 § 2 pkt 4).
2. TW musi zawierać wszystkie elementy z art. 27 — brak = umorzenie (art. 59 § 1 pkt 3), nie zarzut.
3. Zasada stosowania najmniej uciążliwego środka (proporcjonalność).

### Ryzyka

| Ryzyko | Opis | Działanie zaradcze |
|---|---|---|
| Przeoczenie 7 dni na skargę na czynność (art. 54 § 3) albo terminu końcowego zarzutu (art. 33 § 5) | Utrata środka | Ustal datę doręczenia odpisu dokumentu / stan wykonania obowiązku |
| Zarzuty w złym trybie | WSA odrzuci skargę | Ustal właściwy środek (zarzuty vs KPA) |
| Egzekucja mimo uchylenia decyzji | Kontynuacja mimo wygaśnięcia obowiązku | Zarzut z art. 33 § 2 pkt 1 lub 5 z dowodem uchylenia (umorzenie na wniosek wierzyciela — art. 59 § 1a) |

---

## 9. ORZECZNICTWO

```
web_search: "egzekucja administracyjna zarzuty art 33 UPEA NSA orzecznictwo 2025 2026"
web_search: "tytuł wykonawczy brak doręczenia upomnienia egzekucja wadliwość NSA"
web_search: "UPEA Dz.U. 2026 poz. 1311 isap.sejm.gov.pl tekst jednolity"
```

---

## 10. QUALITY GATE

- [ ] Rodzaj obowiązku (pieniężny / niepieniężny) ustalony?
- [ ] Upomnienie i tytuł wykonawczy doręczone prawidłowo?
- [ ] Termin końcowy zarzutu (art. 33 § 5) nie upłynął? Skarga na czynność — 7 dni z art. 54 § 3?
- [ ] Właściwy organ egzekucyjny wskazany?
- [ ] Aktualny t.j. UPEA (Dz.U. 2026 poz. 1311) zweryfikowany; przy art. 17 § 1a brzmienie właściwe dla daty (zmiana od 28.10.2026)?
- [ ] Tryb (zarzuty vs KPA vs WSA) prawidłowo dobrany?

---

## 11. OUTPUT

1. Stan faktyczny; 2. Kwalifikacja (pieniężny/niepieniężny, organ egzekucyjny); 3. Stan prawny; 4. Terminy (zarzut — art. 33 § 5; skarga na czynność — 7 dni, art. 54 § 3); 5. Podstawy zarzutów; 6. Matryca dowodowa; 7. Strategia; 8. Ryzyka; 9. Rekomendacja; 10. Kontrola ISAP/temporalności.

---

## POWIĄZANIA

| Sytuacja | Skill / Moduł |
|---|---|
| Egzekucja komornicza (KPC) | `dr-02` → `mod-KPC-egzekucja-windykacja` |
| Postępowanie administracyjne (KPA) | `dr-05` → `mod-KPA-postepowanie-administracyjne` |
| Podatki (zaległości US) | `dr-06` |
| ZUS (zaległości składek) | `dr-04` → `mod-SUS-ZUS-ubezpieczenia-spoleczne` |
| Pismo: zarzuty / skarga do WSA | `pisma-procesowe-v3` |

---

**Źródła:** https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260001311
