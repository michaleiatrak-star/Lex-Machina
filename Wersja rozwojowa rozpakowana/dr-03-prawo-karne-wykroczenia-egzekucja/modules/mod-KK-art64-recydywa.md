# Recydywa i powrót do przestępstwa (art. 64-65 KK) v1.0.0 (dodany 2026-07-16)

**Akt:** KK — t.j. Dz.U. 2026 poz. 1342 (zm. po t.j., w mocy: 2026/1466 od 2026-11-21 — art. 42 § 1b, 1c, 2, art. 84 § 2).
**Akt:** KKW — t.j. Dz.U. 2026 poz. 1307 (zm. po t.j.: 2026/1592 [OD 2027-06-03: 2026/1592] — art. 43la § 1 pkt 1, § 6; wnioski złożone i nierozpoznane przed tą datą — przepisy dotychczasowe, art. 2 ustawy 2026/1592).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-16 (W-1: zagrożenia karą i terminy porównane z t.j.).
**Stan prawny na dzień:** 2026-12-16 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

> ⛔ Do 2026-07-16 recydywa nie miała żadnego dedykowanego omówienia w
> dr-03 (0 wystąpień "art. 64" w całym module) — mimo że jest przesłanką
> zaostrzającą przywoływaną krzyżowo w kilku innych modułach (zawieszenie
> wykonania kary, warunkowe zwolnienie). Ten moduł naprawia lukę.
> ⚠️ Terminy zweryfikowane 2026-07-16 — do potwierdzenia na
> isap.sejm.gov.pl przed użyciem w piśmie (PRAWO-HARDGATE).

---

## DRZEWO R.1 — RECYDYWA SPECJALNA PODSTAWOWA (art. 64 §1 KK)

```
START: Czy sprawca był już wcześniej skazany?
│
├─ NIE → recydywa NIE zachodzi (pierwszy raz w konflikcie z prawem)
│
└─ TAK → sprawdź WSZYSTKIE poniższe przesłanki ŁĄCZNIE:
   │
   ├─ 1. Poprzednie skazanie: za przestępstwo UMYŚLNE, na karę
   │     pozbawienia wolności
   │
   ├─ 2. Sprawca ODBYŁ co najmniej 6 miesięcy tej kary (nie: orzeczono —
   │     ODBYŁ; sama kara zawieszona bez zarządzenia wykonania NIE
   │     wypełnia tej przesłanki)
   │
   ├─ 3. Nowy czyn: UMYŚLNE przestępstwo PODOBNE do poprzedniego
   │     (art. 115 §3 KK definiuje "przestępstwo podobne" — należące
   │     do tego samego rodzaju, popełnione z użyciem przemocy/groźby,
   │     lub w celu osiągnięcia korzyści majątkowej — sprawdź definicję
   │     ustawową, nie potoczne rozumienie "podobieństwa")
   │
   └─ 4. Czasowo: w ciągu 5 LAT od odbycia co najmniej 6 miesięcy
        poprzedniej kary

   → Jeśli WSZYSTKIE 4 przesłanki spełnione → art. 64 §1 KK ma DWA
     elementy, nie jeden (⚠️ POPRAWKA 2026-07-26, FAZA 3E/ZASADA 14 —
     poprzednia wersja opisywała WYŁĄCZNIE element fakultatywny,
     pomijając obowiązkowy — potwierdzone w lexlege.pl, arslege.pl,
     przepisy.gofin.pl, infor.pl — 4 źródła zgodne co do dosłownego
     brzmienia):
     a) OBOWIĄZKOWY: sąd WYMIERZA karę w wysokości POWYŻEJ dolnej
        granicy ustawowego zagrożenia — sąd NIE MOŻE orzec kary na
        samej dolnej granicy ani poniżej niej (to nie jest fakultatywne)
     b) FAKULTATYWNY: sąd MOŻE (nie musi) wymierzyć karę w wysokości do
        górnej granicy ustawowego zagrożenia zwiększonego o połowę —
        TYLKO ta górna, podwyższona granica jest opcjonalna
```

⚠️ **Częsty błąd praktyczny:** traktowanie CAŁEJ instytucji z art. 64 §1
jako "fakultatywnej" (skoro sąd "może" zaostrzyć) — w rzeczywistości
punkt (a) jest OBOWIĄZKOWY: przy spełnieniu przesłanek recydywy sąd NIE
MOŻE wymierzyć kary na zwykłej dolnej granicy zagrożenia, musi wyjść
POWYŻEJ niej. Fakultatywność dotyczy WYŁĄCZNIE tego, czy sąd sięgnie aż
do podwyższonej górnej granicy (+50%).

⚠️ **Przesłanka 3 (podobieństwo czynów) jest najczęstszym źródłem błędu**
— art. 115 §3 KK definiuje przestępstwo podobne jako należące do tego
samego rodzaju ALBO popełnione z zastosowaniem przemocy lub groźby jej
użycia ALBO popełnione w celu osiągnięcia korzyści majątkowej. Kradzież
(mienie) i rozbój (przemoc + mienie) mogą być "podobne" na dwóch
niezależnych podstawach jednocześnie — ale kradzież i np. znieważenie
zwykle NIE są podobne (różny rodzaj, brak wspólnego kryterium z art. 115 §3).

---

## DRZEWO R.2 — RECYDYWA WIELOKROTNA / MULTIRECYDYWA (art. 64 §2 KK)

```
START: Czy sprawca spełnia przesłanki recydywy z §1 (patrz DRZEWO R.1)
       ORAZ dodatkowo:
│
├─ Był już WCZEŚNIEJ skazany w warunkach recydywy z §1 (tj. to już
│  DRUGI powrót do podobnego przestępstwa w warunkach art. 64)
│
├─ Odbył ŁĄCZNIE co najmniej 1 ROK kary pozbawienia wolności
│  (sumarycznie z poprzednich skazań objętych recydywą)
│
└─ Nowy czyn: umyślne przestępstwo przeciwko życiu/zdrowiu, wolności,
   wolności seksualnej, mieniu, obrotowi gospodarczemu, bezpieczeństwu
   powszechnemu, przy użyciu przemocy lub groźby jej użycia (katalog
   zamknięty rodzajowo — węższy niż w §1)

   → Jeśli spełnione → art. 64 §2 KK: sąd WYMIERZA karę W CAŁYM
     PRZEDZIALE OD dolnej granicy ustawowego zagrożenia ZWIĘKSZONEJ O
     POŁOWĘ DO górnej granicy zwiększonej o połowę — ⚠️ POPRAWKA
     2026-07-26 (FAZA 3E/ZASADA 14, potwierdzone lexlege.pl/arslege.pl):
     to NIE jest "zwykła dolna granica + opcjonalna górna" jak w §1 —
     w §2 OBIE granice przedziału są podwyższone o połowę i CAŁY ten
     podwyższony przedział jest obligatoryjny (nie ma tu elementu
     fakultatywnego analogicznego do §1)
```

⚠️ **Różnica kluczowa §1 vs §2 (POPRAWIONA 2026-07-26):** w §1 sąd musi
wyjść POWYŻEJ zwykłej dolnej granicy (element obowiązkowy), a MOŻE (nie
musi) sięgnąć aż do podwyższonej górnej granicy (+50%, element
fakultatywny) — mieszany reżim obowiązkowo-fakultatywny. W §2 CAŁY
przedział kary jest przesunięty w górę o połowę na OBU końcach i jest
to w całości OBLIGATORYJNE — sąd nie ma tu żadnej dyskrecji analogicznej
do fakultatywnego elementu z §1. To istotnie surowszy reżim niż samo
"podwyższenie minimum" — poprzednia wersja tej sekcji myliła to z logiką
§1, sugerując że §2 ma swój własny element fakultatywny (górna granica),
podczas gdy w §2 GÓRNA granica podwyższona o połowę jest sufitem
OBOWIĄZKOWEGO przedziału, nie opcją analogiczną do §1.

---

## 3. WPŁYW RECYDYWY NA INNE INSTYTUCJE (cross-cutting)

Recydywa z art. 64 §1/§2 nie działa w próżni — modyfikuje progi
i dostępność innych instytucji w tym samym KK:

| Instytucja | Wpływ recydywy | Moduł |
|---|---|---|
| Warunkowe zawieszenie wykonania kary | art. 64 §1 → zawieszenie WYŁĄCZONE (art. 69 §4), poza wyjątkiem szczególnie uzasadnionym | `mod-KK-art69-84-warunkowe-zawieszenie-zwolnienie.md` DRZEWO Z.1 |
| Warunkowe przedterminowe zwolnienie | próg z 1/2 → 2/3 kary (§1) lub 3/4 kary (§2) | `mod-KK-art69-84-warunkowe-zawieszenie-zwolnienie.md` DRZEWO Z.2 |
| Okres próby (zawieszenie/zwolnienie) | wydłużony do 2-5 lat zamiast standardowego | j.w. |
| Dozór kuratora | obligatoryjny wobec recydywisty z §2 | `mod-KKW-kodeks-karny-wykonawczy.md` |

---

## 4. TERMIN PRZEDAWNIENIA SKAZANIA DLA POTRZEB RECYDYWY (art. 64 §3 KK)

Nie można powoływać się na poprzednie skazanie w ramach recydywy, jeśli
od uprzedniego odbycia kary (w całości lub części, albo od
darowania/przedawnienia jej wykonania) upłynęło **10 lat**. Praktyczna
konsekwencja: recydywa "wygasa" jako przesłanka po dekadzie od odbycia
poprzedniej kary, niezależnie od liczby wcześniejszych skazań.

---

## CROSS-REFERENCJE

- Warunkowe zawieszenie / przedterminowe zwolnienie (progi zależne od
  recydywy) → `mod-KK-art69-84-warunkowe-zawieszenie-zwolnienie.md`.
- Definicja "przestępstwa podobnego" (art. 115 §3 KK) — sprawdzaj przy
  KAŻDEJ analizie recydywy, nie zakładaj z pamięci → weryfikuj pełne
  brzmienie na isap.sejm.gov.pl.
- Kwalifikacja czynu bazowego (potrzebna przed analizą recydywy) →
  `mod-KK-kwalifikator-karnomaterialny.md`.
