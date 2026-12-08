# mod-ustawa-SKO

**Akt:** KPA — t.j. Dz.U. 2025 poz. 1691 (stan 2025-11-03).
**Akt:** PPSA — t.j. Dz.U. 2026 poz. 143 (zm. 2025/1882 od 2026-03-01 — art. 1, 2, 175; 2026/846 od 2026-06-26 — art. 53 § 1, 264 § 2; 2023/1860 [OD 2029-10-01: 2023/1860] — art. 66 (doręczenia)).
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
  □ Decyzje starosty i marszałka województwa
  □ Decyzje organów samorządowych w sprawach indywidualnych z zakresu adm. publ.

NIE jest właściwe SKO:
  □ Decyzje organów rządowej administracji specjalnej (US, WUW, ZUS itd.)
    → właściwy organ wyższy stopnia (Dyrektor IAS, Wojewoda, Dyrektor ZUS itd.)
  □ Decyzje Prezydenta RP, ministrów — właściwy: ponowne rozpatrzenie przez ten sam organ
```

### Terminy i tryb odwoławczy

```
Termin na odwołanie:    14 dni od doręczenia decyzji I instancji (art. 129 §2 KPA)
Wniesienie:            Za pośrednictwem organu I instancji (ten przekazuje do SKO)
SKO orzeka:            W terminie 30 dni od wpływu odwołania (w praktyce dłużej)
Bezczynność SKO:       Skarga do WSA (art. 37 KPA + art. 3 §2 pkt 8 PPSA)
Skarga na decyzję SKO: 30 dni od doręczenia decyzji SKO (art. 53 §1 PPSA)
  → bezpośrednio do WSA (bez ponownego rozpatrzenia — SKO = organ II instancji)
```

### Zakaz reformatio in peius (art. 139 KPA)

```
SKO NIE może orzec na niekorzyść strony odwołującej się
  WYJĄTEK: rażące naruszenie prawa LUB interes społeczny wymaga pogorszenia
  ⚠️ Weryfikuj aktualne brzmienie art. 139 KPA w ELI (RZĄD 1).
```

### Rodzaje rozstrzygnięć SKO

```
□ Utrzymanie decyzji w mocy (oddalenie odwołania)
□ Uchylenie decyzji i orzeczenie co do istoty (SKO rozstrzyga merytorycznie)
□ Uchylenie decyzji i przekazanie do ponownego rozpatrzenia
  → Gdy sprawa wymaga przeprowadzenia postępowania wyjaśniającego w całości lub znacznej części
□ Stwierdzenie nieważności
□ Umorzenie postępowania odwoławczego
```

---

## 4. STRATEGIA, DOWODY, QUALITY GATE, OUTPUT

**Strategia:** Zarzuty w odwołaniu do SKO muszą być konkretne — wskaż przepis naruszony i na czym polega naruszenie. Przy decyzji kasacyjnej (uchylenie i przekazanie) SKO musi wskazać organ I instancji co ma ustalić — monitoruj wykonanie wytycznych.

**Dowody:** Decyzja I instancji + pełne uzasadnienie + dokumenty z akt postępowania I instancji.

**Ryzyka:** Termin 14 dni zawity. Skarga do WSA możliwa dopiero po decyzji SKO (nie wcześniej).

**Quality gate:** Właściwość SKO ustalona (organ JST)? Termin 14 dni nie upłynął? Zarzuty konkretne?

**Output:** 1. Kwalifikacja (właściwość SKO); 2. Terminy; 3. Zarzuty merytoryczne; 4. Ryzyko reformatio in peius; 5. Strategia (po decyzji SKO: WSA); 6. Rekomendacja.

**Powiązania:** `dr-05` → `mod-KPA-postepowanie-administracyjne` | `dr-08` (samorząd terytorialny) | `pisma-procesowe-v3`

**Źródła:** https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20230000825

---

## UZUPEŁNIENIE — SKŁAD KOLEGIUM I WERYFIKACJA Dz.U.

### Skład orzekający SKO

```
Orzekanie: 3-osobowy skład
  → 1 etatowy członek SKO (jako przewodniczący składu)
  → 2 pozaetatowi członkowie kolegium

Wyłączenie członka: art. 24 KPA — te same zasady co dla pracownika organu
Prezes SKO: nadzór organizacyjny; etatowy; powoływany przez Prezesa RM
```

### Dz.U. — weryfikacja

```
Ustawa o SKO: Dz.U. 2018 poz. 570 t.j.
  ✅ VER: isap.sejm.gov.pl 2026-06-05
  Nowszy t.j. NIE ogłoszony — Dz.U. 2023 poz. 825 jest aktualnym t.j.
  → Weryfikuj zmiany po t.j. w ELI (RZĄD 1): isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20230000825
```

**Źródła:** https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20230000825
