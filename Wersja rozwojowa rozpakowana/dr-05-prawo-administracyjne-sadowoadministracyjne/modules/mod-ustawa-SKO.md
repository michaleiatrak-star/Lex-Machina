# mod-ustawa-SKO

**Akt:** KPA — t.j. Dz.U. 2025 poz. 1691 (stan 2025-11-03).
**Akt:** PPSA — t.j. Dz.U. 2026 poz. 143 (zm. 2025/1882 od 2026-03-01 — art. 175 § 3 pkt 1; 2026/846 od 2026-06-26 — art. 53 § 1, 264 § 2; 2023/1860 [OD 2029-10-01: 2023/1860] — art. 66 (doręczenia); 2020/2320 [OD 2029-10-01: 2020/2320] — art. 12b, 37, 37a, 46, 47, 48, 49a, 54, 65, 65a (dodany), 65b (dodany), 67, 70, 74a (uchylony), 75, 77, 83, 156).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-11-14 (W-1: terminy i progi porównane z t.j.).
**Stan prawny na dzień:** 2026-11-14 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Status:** moduł klasy kancelaryjnej — poziom DR-03
**Źródło weryfikacji:** Ustawa o SKO — Dz.U. 2018 poz. 570 t.j. | KPA — Dz.U. 2025 poz. 1691
**Data weryfikacji online:** 2026-06-05
**Zasada:** Każde brzmienie przepisu przed powołaniem → isap.sejm.gov.pl

---

## 1. CORE

### Zakres
Samorządowe Kolegia Odwoławcze jako organ odwoławczy od decyzji organów JST; właściwość SKO; zakaz reformatio in peius; skład kolegium; zaskarżenie decyzji SKO do WSA; bezczynność SKO.

### Akty

| Akt | Dz.U. |
|---|---|
| Ustawa o samorządowych kolegiach odwoławczych | Dz.U. 2018 poz. 570 t.j. |
| KPA | Dz.U. 2025 poz. 1691 t.j. |
| PPSA | Dz.U. 2026 poz. 143 t.j. |

---

## 2. INTAKE

```
□ Czy decyzja wydana przez organ JST (wójt/burmistrz/prezydent/starosta/marszałek)?
□ Czy sprawa dotyczy indywidualnej sprawy z zakresu administracji publicznej?
□ Data doręczenia decyzji I instancji → OBLICZ TERMIN 14 DNI na odwołanie!
□ Jaki jest etap: odwołanie do SKO / decyzja SKO / skarga do WSA?
□ Czy SKO wydało decyzję merytoryczną czy kasacyjną (uchylenie i przekazanie)?
```

---

## 3. PROCEDURA

### Właściwość SKO — kwalifikator

```
SKO właściwe (sprawy JST):
  □ Decyzje wójta/burmistrza/prezydenta (zasiłki, pomoc społeczna, zezwolenia, podatki lokalne)
  □ Decyzje starosty i marszałka województwa — chyba że ustawa szczególna wskazuje inny organ (art. 17 pkt 1
    KPA), np. od pozwolenia na budowę wydanego przez starostę odwołanie do WOJEWODY (art. 82 ust. 3 Prawa budowlanego)
  □ Decyzje organów samorządowych w sprawach indywidualnych z zakresu adm. publ.

NIE jest właściwe SKO:
  □ Decyzje organów rządowej administracji specjalnej (US itd.; ZUS — odwołanie do sądu pracy i ubezpieczeń społecznych, nie do SKO)
    → właściwy organ wyższy stopnia (Dyrektor IAS, wojewoda, właściwy minister itd.)
  □ Decyzje ministrów w I instancji — wniosek o ponowne rozpatrzenie do tego samego organu (art. 127 § 3 KPA)
```

### Terminy i tryb odwoławczy

```
Termin na odwołanie:    14 dni od doręczenia decyzji I instancji (art. 129 §2 KPA)
Wniesienie:            Za pośrednictwem organu I instancji (ten przekazuje do SKO)
SKO orzeka:            W ciągu miesiąca od otrzymania odwołania (art. 35 § 3 KPA); w sprawach podatkowych
                       2 miesiące, a przy rozprawie 3 (art. 139 § 3 Ordynacji podatkowej)
Bezczynność SKO:       Ponaglenie, potem skarga do WSA (art. 37 KPA, art. 52–53 PPSA + art. 3 §2 pkt 8 PPSA)
Decyzja kasacyjna (art. 138 § 2 KPA): SPRZECIW w 14 dni, skarga NIE przysługuje (art. 64a, 64c § 1 PPSA);
  sprzeciw nie dotyczy decyzji z art. 233 § 2 Ordynacji podatkowej — tam skarga w 30 dni
Skarga na inną decyzję SKO: 30 dni od doręczenia decyzji SKO (art. 53 §1 PPSA)
  → do WSA za pośrednictwem SKO (art. 54 § 1 PPSA), bez ponownego rozpatrzenia, gdy SKO = organ II instancji
  → decyzja SKO w I instancji (np. o nieważności): można złożyć wniosek o ponowne rozpatrzenie do SKO
    w 14 dni (art. 127 § 3 KPA) albo od razu skargę (art. 52 § 3 PPSA)
```

### Zakaz reformatio in peius (art. 139 KPA)

```
SKO NIE może orzec na niekorzyść strony odwołującej się
  WYJĄTEK: zaskarżona decyzja RAŻĄCO narusza prawo lub RAŻĄCO narusza interes społeczny (art. 139 KPA)
  ⚠️ Weryfikuj aktualne brzmienie art. 139 KPA w ELI (RZĄD 1).
```

### Rodzaje rozstrzygnięć SKO

```
□ Utrzymanie decyzji w mocy (oddalenie odwołania)
□ Uchylenie decyzji i orzeczenie co do istoty (SKO rozstrzyga merytorycznie; w sprawach
  podatkowych tylko, gdy przepisy nie pozostawiają rozstrzygnięcia uznaniu organu
  I instancji, inaczej SKO ogranicza się do uchylenia: art. 233 § 3 OP)
□ Uchylenie decyzji i przekazanie do ponownego rozpatrzenia
  → Naruszenie przepisów postępowania + konieczny do wyjaśnienia zakres sprawy istotny dla rozstrzygnięcia (art. 138 § 2 KPA)
□ Uchylenie decyzji i umorzenie postępowania I instancji w całości albo w części (art. 138 § 1 pkt 2 KPA)
□ (odrębny tryb, nie wynik odwołania) stwierdzenie nieważności decyzji ostatecznej organu JST —
  art. 157 § 1 KPA
□ Umorzenie postępowania odwoławczego
```

---

## 4. STRATEGIA, DOWODY, QUALITY GATE, OUTPUT

**Strategia:** Zarzuty w odwołaniu do SKO muszą być konkretne — wskaż przepis naruszony i na czym polega naruszenie. Przy decyzji kasacyjnej (uchylenie i przekazanie) SKO musi wskazać organ I instancji co ma ustalić — monitoruj wykonanie wytycznych.

**Dowody:** Decyzja I instancji + pełne uzasadnienie + dokumenty z akt postępowania I instancji.

**Ryzyka:** Termin 14 dni zawity. Skarga do WSA dopiero po decyzji SKO; na decyzję kasacyjną — sprzeciw w 14 dni, nie skarga.

**Quality gate:** Właściwość SKO ustalona (organ JST)? Termin 14 dni nie upłynął? Zarzuty konkretne?

**Output:** 1. Kwalifikacja (właściwość SKO); 2. Terminy; 3. Zarzuty merytoryczne; 4. Ryzyko reformatio in peius; 5. Strategia (po decyzji SKO: WSA); 6. Rekomendacja.

**Powiązania:** `dr-05` → `mod-KPA-postepowanie-administracyjne` | `dr-08` (samorząd terytorialny) | `pisma-procesowe-v3`

**Źródła:** https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20180000570

---

## UZUPEŁNIENIE — SKŁAD KOLEGIUM I WERYFIKACJA Dz.U.

### Skład orzekający SKO

```
Orzekanie: 3-osobowy skład
  → przewodniczy prezes lub etatowy członek kolegium (art. 18 ust. 1 ustawy o SKO)
  → pozostali: członkowie etatowi albo pozaetatowi

Wyłączenie członka: art. 24 § 1 i 3 w zw. z art. 27 § 1 KPA; ponadto członek, który brał udział w wydaniu decyzji
  objętej wnioskiem o ponowne rozpatrzenie sprawy, jest wyłączony z jego rozpoznania (art. 27 § 1a) —
  naruszenie to podstawa wznowienia (art. 145 § 1 pkt 3)
Prezes SKO: nadzór organizacyjny; etatowy; powoływany przez Prezesa RM na wniosek zgromadzenia ogólnego spośród 2 kandydatów; kadencja 6 lat (art. 5)
```

### Dz.U. — weryfikacja

```
Ustawa o SKO: Dz.U. 2018 poz. 570 t.j.
  ✅ VER: isap.sejm.gov.pl 2026-06-05
  Nowszy t.j. NIE ogłoszony — aktualny jest Dz.U. 2018 poz. 570 (ELI 2026-12-23)
  → Weryfikuj zmiany po t.j. w ELI (RZĄD 1): isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20180000570
```

**Źródła:** https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20180000570
