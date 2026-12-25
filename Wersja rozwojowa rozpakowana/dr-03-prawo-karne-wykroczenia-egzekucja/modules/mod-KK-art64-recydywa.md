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
├─ NIE → recydywa NIE zachodzi; sprawdź jednak art. 65 §1 KK: stałe źródło
│  dochodu, zorganizowana grupa albo związek, przestępstwo terrorystyczne →
│  wymiar kary i środki jak wobec sprawcy z art. 64 §2, BEZ uprzedniego skazania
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
START: Czy spełniono ŁĄCZNIE poniższe przesłanki (samodzielne wobec §1 —
       nowy czyn nie musi być podobny; liczy się WCZEŚNIEJSZE skazanie w warunkach §1 lub art. 64a):
│
├─ Był już WCZEŚNIEJ skazany w warunkach §1 lub art. 64a
│
├─ Odbył ŁĄCZNIE co najmniej 1 ROK kary pozbawienia wolności, a nowy czyn
│  popełnił w ciągu 5 LAT po odbyciu (w całości lub części) OSTATNIEJ kary
│
└─ Nowy czyn: umyślne przestępstwo przeciwko ŻYCIU LUB ZDROWIU, ZGWAŁCENIE,
   ROZBÓJ, KRADZIEŻ Z WŁAMANIEM lub inne przestępstwo przeciwko MIENIU z użyciem
   przemocy albo groźby jej użycia (katalog zamknięty)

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
| Warunkowe zawieszenie wykonania kary | wyłączone nie przez recydywę, lecz przez art. 69 §1: sprawca nie może być w chwili czynu skazany na karę pozbawienia wolności, a kara nie może przekraczać roku | `mod-KK-art69-84-warunkowe-zawieszenie-zwolnienie.md` DRZEWO Z.1 |
| Warunkowe przedterminowe zwolnienie | próg z 1/2 → 2/3 kary (§1) lub 3/4 kary (§2 i art. 64a) — art. 78 §2 | `mod-KK-art69-84-warunkowe-zawieszenie-zwolnienie.md` DRZEWO Z.2 |
| Okres próby przy warunkowym zwolnieniu | co najmniej 3 lata dla §2 i art. 64a (art. 80 §2) | j.w. |
| Dozór kuratora | przy zawieszeniu kary obligatoryjny wobec sprawcy z §2 i art. 64a (art. 73 §2); przy warunkowym zwolnieniu — z §1, §2 i art. 64a (art. 159 §1 KKW) | `mod-KKW-kodeks-karny-wykonawczy.md` |

---

## 3a. RECYDYWA SEKSUALNA (art. 64a KK)

W ciągu 5 lat po odbyciu co najmniej 6 miesięcy kary pozbawienia wolności za zabójstwo
w związku ze zgwałceniem lub za przestępstwo przeciwko wolności seksualnej zagrożone karą
o górnej granicy co najmniej 8 lat ponownie taki czyn → sąd WYMIERZA karę od dolnej granicy
zwiększonej o połowę do górnej zwiększonej o połowę (górna — nie przy zbrodni).

---

## 4. ZBRODNIE I TERMIN 5 LAT (art. 64 §3 KK)

§ 3: podwyższenie GÓRNEJ granicy zagrożenia z §1 lub §2 nie dotyczy ZBRODNI. Kodeks nie
zna 10-letniego terminu wygaśnięcia recydywy — czas wyznacza wymóg popełnienia nowego czynu
w ciągu 5 lat po odbyciu kary (§1, §2) oraz zatarcie skazania (art. 106 KK).

---

## CROSS-REFERENCJE

- Warunkowe zawieszenie / przedterminowe zwolnienie (progi zależne od
  recydywy) → `mod-KK-art69-84-warunkowe-zawieszenie-zwolnienie.md`.
- Definicja "przestępstwa podobnego" (art. 115 §3 KK) — sprawdzaj przy
  KAŻDEJ analizie recydywy, nie zakładaj z pamięci → weryfikuj pełne
  brzmienie na isap.sejm.gov.pl.
- Kwalifikacja czynu bazowego (potrzebna przed analizą recydywy) →
  `mod-KK-kwalifikator-karnomaterialny.md`.
