# mod-KRUS-rolnicze-ubezpieczenia

**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-11-14 (W-1: terminy, progi i kwoty porównane z t.j.).
**Stan prawny na dzień:** 2026-12-23 (art. 5a, 5b, 7, 9–14, 16, 21, 36, 46 oraz rozporządzenie o wysokości świadczeń odczytane w ELI; pozostałe 2026-11-14).

**Status:** moduł klasy kancelaryjnej — poziom DR-03
**Źródło weryfikacji:** KRUS — Dz.U. 2025 poz. 1770 t.j. (obwieszczenie
Marszałka Sejmu z 20.11.2025, publ. 12.12.2025; zastępuje t.j. 2025.197,
które zastąpiło 2024.90) ✅ VER: 2026-08-15 (FAZA 3E, naprawa F-28 pkt 1)
— TREŚĆ MODUŁU POTWIERDZONA ZGODNA. Zmiany między t.j. 2024.90 a 2025.1770
(ustawa o rynku pracy poz. 620, ustawa o powierzaniu pracy cudzoziemcom
poz. 621, zmiana Karty Nauczyciela poz. 1160) dotyczą definicji
podmiotowych (rozszerzenie na obywateli UE/EFTA i określone kategorie
cudzoziemców) oraz odesłań międzyustawowych — ŻADNA nie dotyka progu
1 ha przeliczeniowego (art. 7 ust. 1 pkt 1, art. 16 ust. 1 pkt 1), definicji wypadku przy pracy
rolniczej (art. 11) ani procedury odwoławczej (KPC art. 477⁸-477¹⁴)
opisanych w tym module. Próg 1 ha przeliczeniowego potwierdzony jako
nadal aktualny w 5+ niezależnych źródłach z 2026 r. (infor.pl, inEwi,
odpowiedziprawne.pl, praworolne.info — wielokrotnie, portalkadrowy.pl).
**Data weryfikacji online:** 2026-08-15
**Zasada:** Każde brzmienie przepisu przed powołaniem → isap.sejm.gov.pl

---

## 1. CORE

### Zakres
Ubezpieczenie społeczne rolników (emerytalno-rentowe, wypadkowe, chorobowe i macierzyńskie), podleganie KRUS, wyłączenia, wypadki przy pracy rolniczej, choroby zawodowe rolników, odwołania od decyzji KRUS.

### Akty

| Akt | Dz.U. |
|---|---|
| Ustawa o ubezpieczeniu społecznym rolników (KRUS) | Dz.U. 2025 poz. 1770 t.j. ze zm. |
| Rozporządzenie w sprawie wysokości jednorazowego odszkodowania i zasiłku chorobowego | Dz.U. 2026 poz. 469 t.j. |
| Obwieszczenie w sprawie rocznej kwoty granicznej za 2026 r. | M.P. 2026 poz. 451 |
| KPC art. 477⁸–477¹⁴ | Dz.U. 2026 poz. 468 |

---

## 2. INTAKE

```
□ Czy rolnik podlega KRUS czy ZUS? → ustal warunki podlegania
□ Jaki rodzaj świadczenia: emerytura rolnicza / renta rolnicza z tytułu niezdolności do pracy / zasiłek chorobowy / jednorazowe odszkodowanie za wypadek?
□ Data doręczenia decyzji KRUS → OBLICZ TERMIN 1 MIESIĄCA na odwołanie
□ Czy od orzeczenia lekarza rzeczoznawcy KRUS odwołano się do komisji lekarskiej (art. 46 ust. 1)
  w 14 dni od doręczenia wypisu orzeczenia (§ 15 ust. 1 rozporządzenia, Dz.U. 2005 poz. 46)?
  Bez tego sąd odrzuci odwołanie oparte tylko na zarzutach do orzeczenia (KPC art. 477⁹ § 3¹ i § 3³)
□ Czy rolnik prowadzi jednocześnie działalność gospodarczą albo ma zlecenie? → art. 5a i 5b (sekcja 3)
```

---

## 3. PROCEDURA

### Warunki podlegania KRUS (art. 5a, 5b, 7, 16)

```
Wypadkowe, chorobowe i macierzyńskie z mocy ustawy (art. 7 ust. 1):
  □ rolnik z gospodarstwem powyżej 1 ha przeliczeniowego lub działem specjalnym, domownik takiego rolnika
  □ brak innego ubezpieczenia społecznego i prawa do emerytury, renty lub świadczeń
  □ pomocnik rolnika: tylko jednorazowe odszkodowanie (art. 7 ust. 1a)

Wypadkowe, chorobowe i macierzyńskie na wniosek:
  □ inny rolnik lub domownik, dla którego działalność rolnicza jest stałym źródłem utrzymania, oraz
    rolnik, który przeznaczył grunty do zalesienia (art. 7 ust. 2)
  □ kto ma inne ubezpieczenie, emeryturę lub rentę: tylko jednorazowe odszkodowanie (art. 7 ust. 3)
  ⛔ nie dla emerytów i rencistów z orzeczoną niezdolnością do samodzielnej egzystencji (art. 7 ust. 4)

Emerytalno-rentowe z mocy ustawy (art. 16 ust. 1) — krąg osób INNY niż w art. 7:
  □ rolnik powyżej 1 ha przeliczeniowego lub z działem specjalnym oraz jego domownik (pkt 1–2)
  □ pobierający rentę strukturalną współfinansowaną z funduszy UE (pkt 3) i jego małżonek, jeżeli renta
    jest wypłacana ze zwiększeniem na małżonka (pkt 4)

Emerytalno-rentowe na wniosek (art. 16 ust. 2):
  □ inny rolnik lub domownik, który podlega ubezpieczeniu z art. 7 w PEŁNYM zakresie (pkt 1)
  □ były rolnik, który zaprzestał działalności bez prawa do emerytury lub renty, po co najmniej
    12 latach i 6 miesiącach ubezpieczenia emerytalno-rentowego (pkt 2)
  □ pobierający okresową rentę rolniczą z tytułu niezdolności do pracy (pkt 3)
  □ pobierający rodzicielskie świadczenie uzupełniające, do uzyskania 25 lat ubezpieczenia (pkt 3a)
⛔ Wyłączenie (art. 16 ust. 3): inne ubezpieczenie społeczne albo prawo do emerytury, renty lub świadczeń
   z ubezpieczeń społecznych. Obejmuje ust. 1 oraz ust. 2 pkt 1 i 2; pkt 3 i 3a NIE

Działalność gospodarcza a pozostanie w KRUS (art. 5a), warunki łączne:
  ⛔ nie dotyczy wspólników spółek prawa handlowego ani wolnych zawodów (ust. 10): dla nich inne ubezpieczenie
  □ co najmniej 3 lata nieprzerwanego ubezpieczenia w pełnym zakresie z mocy ustawy
  □ oświadczenie do KRUS w 14 dni od rozpoczęcia działalności; dotyczy też wznowienia po zawieszeniu
    i zmiany przedmiotu działalności według PKD (ust. 2)
  □ dalsze prowadzenie gospodarstwa powyżej 1 ha przeliczeniowego lub działu specjalnego
  □ brak etatu, stosunku służbowego oraz prawa do emerytury, renty lub świadczeń
  □ podatek należny z działalności za poprzedni rok nie wyższy niż roczna kwota graniczna:
    za 2026 r. 4713 zł (M.P. 2026 poz. 451)
  □ co roku do 31 maja zaświadczenie lub oświadczenie o nieprzekroczeniu kwoty (ust. 4)
  Skutek uchybienia: ustanie ubezpieczenia (ust. 5–6); przywrócenie terminu tylko przy zdarzeniach losowych (ust. 7)

Zlecenie lub rada nadzorcza (art. 5b; tylko ubezpieczeni w pełnym zakresie Z MOCY USTAWY, nie na wniosek): KRUS trwa, gdy przychód miesięczny nie przekracza minimalnego wynagrodzenia
```

### Odwołanie od decyzji KRUS

```
Decyzja KRUS
  ↓ [1 miesiąc] ODWOŁANIE DO SĄDU — za pośrednictwem KRUS
Właściwy sąd (KPC art. 477⁸): SO w sprawach podlegania, składek, emerytur i rent;
  SR w sprawach o zasiłek chorobowy i o odszkodowanie z tytułu wypadku przy pracy rolniczej (§ 2 pkt 1 i 3)
Brak decyzji: odwołanie także przy niewydaniu decyzji (art. 36 ust. 3; KPC art. 477⁹ § 4 — po 2 miesiącach)
Decyzja o podleganiu i składkach jest wykonalna mimo odwołania (art. 36 ust. 4)
Tryb: KPC art. 477⁸–477¹⁴ — NIE tryb WSA (sprawy z art. 36 ust. 1 pkt 1–9 i 12)
WYJĄTEK — bez odwołania do sądu powszechnego (art. 36 ust. 1 pkt 10–11): ulgi i umorzenie należności (art. 41a),
  świadczenie w drodze wyjątku (art. 55), przyznanie lub odmowa rodzicielskiego świadczenia uzupełniającego
  → wniosek do Prezesa KRUS o ponowne rozpatrzenie, potem skarga do WSA (art. 52 ust. 1 w zw. z art. 83 ust. 4
  ustawy o SUS; RSU — art. 5 ust. 4 ustawy t.j. Dz.U. 2025 poz. 1577)
```

---

## 4. WYPADEK PRZY PRACY ROLNICZEJ

```
Definicja (art. 11 ust. 1): nagłe zdarzenie wywołane przyczyną zewnętrzną podczas czynności związanych
z działalnością rolniczą albo w związku z nimi:
  → na terenie gospodarstwa rolnego lub domowego bezpośrednio z nim związanego (pkt 1)
  → w drodze z mieszkania do gospodarstwa i z powrotem (pkt 2)
  → poza gospodarstwem, przy zwykłych czynnościach rolniczych, oraz w drodze do nich i z powrotem (pkt 3–4)

Zgłoszenie wypadku do KRUS: bez zbędnej zwłoki, najpóźniej w 6 miesięcy (art. 45 ust. 1); zwłoka jest oceniana
przy ustalaniu prawa do odszkodowania (ust. 3).

Świadczenia z ubezpieczenia wypadkowego (art. 9): jednorazowe odszkodowanie i zasiłek chorobowy.
Renta rolnicza i rodzinna należą do ubezpieczenia emerytalno-rentowego; przy wypadku wystarcza jakikolwiek
okres ubezpieczenia obejmujący dzień wypadku (art. 21 ust. 4).

Jednorazowe odszkodowanie (art. 10, 13):
  → 1431 zł za każdy procent uszczerbku (rozporządzenie, Dz.U. 2026 poz. 469 t.j., § 1)
  → niezdolność do samodzielnej egzystencji: dodatkowo jak za 20% (art. 13 ust. 6)
  → pogorszenie o co najmniej 10 punktów procentowych: dopłata za różnicę (ust. 7)
  → śmierć: małżonek lub dziecko jak za 100%, inny członek rodziny 50% tej kwoty (ust. 8–13)
  → odmowa: umyślność lub rażące niedbalstwo; nietrzeźwość lub środki odurzające, gdy ubezpieczony sam
    znacznie przyczynił się do wypadku (art. 10 ust. 2 — dotyczy odszkodowania należnego UBEZPIECZONEMU, nie członkom rodziny po jego śmierci)

Zasiłek chorobowy (art. 14): niezdolność do pracy nieprzerwanie co najmniej 30 dni; do 180 dni,
  przedłużenie najwyżej o 360 dni przy rokowaniu odzyskania zdolności; nie po ustaniu ubezpieczenia (ust. 7 pkt 2); 25 zł za dzień (Dz.U. 2026 poz. 469 § 2)

Rolnicza choroba zawodowa: z wykazu chorób zawodowych (art. 12); stwierdza ją powiatowy inspektor sanitarny (art. 46 ust. 5)
```

⚠️ Kwoty 1431 zł i 25 zł: stan na 2026-12-23; przed podaniem sprawdź, czy rozporządzenia nie zmieniono.

---

## 5. DOWODY, STRATEGIA, QUALITY GATE, OUTPUT

**Dowody:** dokumenty potwierdzające prowadzenie gospodarstwa rolnego (ewidencja gruntów), historia leczenia po wypadku, dokumenty ZUS o nieubezpieczeniu, zeznania świadków zdarzenia.

**Strategia:** Zbierz dokumentację wypadku natychmiast. Jeśli KRUS odmawia uznania wypadku za związany z pracą rolniczą — zeznania świadków są kluczowym dowodem.

**Quality gate:** Termin 1 miesiąca na odwołanie? Właściwy sąd (SO/SR)? Warunki podlegania KRUS zweryfikowane? Stawka odszkodowania i zasiłku z rozporządzenia aktualna na dzień sprawy? Przy działalności gospodarczej: oświadczenie w 14 dni i do 31 maja?

**Output:** stan faktyczny → kwalifikacja → terminy → dowody → ryzyka → strategia → rekomendacja → ISAP/temporalność.

**Źródła:** https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250001770 | https://www.krus.gov.pl
