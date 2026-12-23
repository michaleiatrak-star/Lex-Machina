# mod-ustawa-petycje

**Akt:** KPA — t.j. Dz.U. 2025 poz. 1691 (stan 2025-11-03).
**Akt:** PPSA — t.j. Dz.U. 2026 poz. 143 (zm. 2025/1882 od 2026-03-01 — art. 1, 2, 175; 2026/846 od 2026-06-26 — art. 53 § 1, 264 § 2; 2023/1860 [OD 2029-10-01: 2023/1860] — art. 66 (doręczenia)).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-11-14 (W-1: terminy i progi porównane z t.j.).
**Stan prawny na dzień:** 2026-11-14 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Status:** moduł klasy kancelaryjnej — poziom DR-03
**Źródło weryfikacji:** Ustawa o petycjach — Dz.U. 2018 poz. 870 t.j. — weryfikuj w ELI (RZĄD 1) | Konstytucja RP art. 63
**Data weryfikacji online:** 2026-06-05
**Zasada:** Każde brzmienie przepisu przed powołaniem → isap.sejm.gov.pl

---

## 1. CORE

Zakres: petycja do organu władzy publicznej w interesie publicznym lub własnym; terminy rozpatrzenia; petycja wielokrotna; jawność; bezczynność (skarga do WSA); różnice względem skargi i wniosku KPA.

**Akt:** Ustawa o petycjach — Dz.U. 2018 poz. 870 t.j. — weryfikuj aktualne zmiany w ELI (RZĄD 1).

---

## 2. INTAKE

```
□ Czy żądanie dotyczy interesu publicznego lub własnego podmiotu wnoszącego?
□ Do kogo kierowana: Sejm / Senat / organ JST / organ administracji rządowej?
□ Czy petycja jest anonimowa? (brak oznaczenia podmiotu lub adresu — pozostawiona bez rozpatrzenia, art. 7 ust. 1)
□ Czy toczy się postępowanie w tej samej sprawie (indywidualnej)?
□ Czy jest pilność — szkoda grożąca w razie bezczynności?
```

---

## 3. PROCEDURA

### Terminy i tryb

```
Wniesienie: pisemne lub elektronicznie (BIP organu / ePUAP)
Termin rozpatrzenia: 3 miesiące od złożenia
Przedłużenie: okoliczności niezależne od rozpatrującego — do 3 miesięcy od upływu terminu (art. 10 ust. 3)
Braki z art. 7 ust. 2: wezwanie w 30 dni od złożenia, uzupełnienie w 14 dni; termin biegnie od uzupełnienia
Odpowiedź: pisemna lub elektronicznie — z uzasadnieniem sposobu rozpatrzenia
Jawność: organ publikuje petycje i odpowiedzi na BIP
```

### Petycja wielokrotna

```
Gdy w ciągu MIESIĄCA od otrzymania petycji wpływają dalsze w tej samej sprawie (art. 11 ust. 1):
→ Organ ogłasza na BIP oczekiwanie na dalsze petycje (nie dłużej niż 2 miesiące od ogłoszenia, art. 11 ust. 2)
→ Następnie rozpatruje łącznie; termin 3 miesięcy biegnie od upływu okresu oczekiwania
```

### Petycja vs skarga i wniosek KPA — kwalifikator

```
PETYCJA: żądanie w interesie publicznym / własnym / innej osoby (za jej zgodą)
         → SPOSÓB ZAŁATWIENIA petycji nie może być przedmiotem skargi (art. 13 ust. 2)
  → skarga do WSA na samą bezczynność: dopuszczalność ustal w CBOSA przed wniesieniem (🟨 nieustalone)

SKARGA KPA (art. 221, 227): krytyka działania organu / zaniedbanie / naruszenie prawa
         → Tryb KPA; termin 1 miesiąc na rozpatrzenie

WNIOSEK KPA (art. 221, 241): propozycja ulepszenia, udoskonalenia pracy organu
         → Tryb KPA; termin 1 miesiąc na rozpatrzenie
```

---

## 4. STRATEGIA, QUALITY GATE, OUTPUT

**Strategia:** Petycja skuteczna przy kwestiach systemowych lub legislacyjnych — nie do rozstrzygnięcia indywidualnej sprawy. Przy braku odpowiedzi — monit; skarga na bezczynność (art. 3 § 2 pkt 8 PPSA) dopiero po sprawdzeniu dopuszczalności w orzecznictwie. Treści odpowiedzi nie da się zaskarżyć (art. 13 ust. 2).

**Quality gate:** Dane podmiotu wskazane (nie anonimowa)? Organ właściwy? Termin 3 miesięcy — czy minął?

**Output:** Kwalifikacja (petycja / skarga / wniosek KPA) → wniesienie → monitoring terminu → skarga WSA przy bezczynności.

**Powiązania:** `dr-05-prawo-administracyjne-sadowoadministracyjne/modules/mod-KPA-postepowanie-administracyjne.md` | `pisma-procesowe-v3`

**Źródła:** https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20180000870

---

## WERYFIKACJA Dz.U.

```
Ustawa o petycjach: Dz.U. 2018 poz. 870 t.j.
  ✅ VER: isap.sejm.gov.pl 2026-06-05
  Nowszy t.j. NIE został ogłoszony — Dz.U. 2018 poz. 870 jest aktualnym t.j.
  → Weryfikuj zmiany po t.j. w ELI (RZĄD 1): isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20180000870
```
