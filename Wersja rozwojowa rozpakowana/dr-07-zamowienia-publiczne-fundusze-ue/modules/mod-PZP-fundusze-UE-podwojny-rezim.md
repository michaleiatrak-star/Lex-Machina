# mod-PZP-fundusze-UE-podwojny-rezim

**Akt:** PZP (Prawo zamówień publicznych) — t.j. Dz.U. 2026 poz. 793 (zm. po t.j.: 2026/1347 od 2026-12-01 — art. 214, 364; 2026/1542 [OD 2027-01-01: 2026/1542] — art. 11).
**Akt:** UPSPP (ustawa o postępowaniu w sprawach dotyczących pomocy publicznej) — t.j. Dz.U. 2026 poz. 500 (zm. po t.j.: 2026/1605 od 2026-12-18 — art. 2, 39a–39e (dodane); 2026/1605 [OD 2028-01-01: 2026/1605] — art. 37).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-16 (W-1: terminy, progi i kwoty porównane z t.j.).
**Stan prawny na dzień:** 2026-12-22 (weryfikacja kwalifikatorów w ELI; UPSPP w brzmieniu 2026/1605 od 2026-12-18 — art. 2, 39a–39e: DR-07 mod-ustawa-fundusze-UE-pomoc-publiczna; zmiany późniejsze sprawdź w ELI).

**Wersja:** 1.0 | **Dodano:** 2026-07-18
**Rola w systemie:** odpowiedź na pytanie użytkownika o "przetargi
dotowane przez Unię Europejską" — dotąd temat funduszy UE był pokryty
w `mod-ustawa-fundusze-UE-pomoc-publiczna.md` od strony OGÓLNEJ (pomoc
publiczna, kwalifikowalność), ale BEZ specyficznego przecięcia z
procedurą PZP i mechanizmem korekt finansowych za naruszenia przy
zamówieniach.

> ⛔ HARDGATE — zweryfikuj aktualny t.j. na ISAP oraz aktualne Wytyczne
> kwalifikowalności wydatków (dokument programowy, nie ustawa —
> zmienia się częściej niż akty prawne, sprawdź wersję na dany rok).

---

## 1. PODWÓJNY REŻIM PRAWNY — RDZEŃ PROBLEMU

Zamówienia realizowane w ramach projektów współfinansowanych ze środków
UE PODLEGAJĄ RÓWNOCZEŚNIE:
```
1. Przepisom PZP (jeśli beneficjent jest zamawiającym w rozumieniu
   ustawy i wartość zamówienia przekracza próg) — patrz `mod-PZP-dzial-
   I-podstawy-wylaczenia-szacowanie.md` i `mod-PZP-zamowienia-publiczne-
   KIO.md`
2. WYTYCZNYM DOTYCZĄCYM KWALIFIKOWALNOŚCI WYDATKÓW na daną perspektywę
   finansową (obecnie: 2021-2027) — dokument PROGRAMOWY wydawany przez
   ministra właściwego ds. rozwoju regionalnego, NIE ustawa, ale
   WIĄŻĄCY na mocy UMOWY O DOFINANSOWANIE, do której stosowania
   beneficjent się zobowiązał
```

**Kluczowa konsekwencja:** nawet zamówienie PRAWIDŁOWE z punktu widzenia
PZP MOŻE zostać uznane za NIEKWALIFIKOWALNE (czyli: wydatek na nie
poniesiony NIE zostanie zrefundowany z UE) jeśli narusza dodatkowe
wymogi Wytycznych — te dwa reżimy NIE SĄ tożsame, mimo częściowego
pokrywania się.

---

## 2. ZASADA KONKURENCYJNOŚCI — DLA ZAMÓWIEŃ PONIŻEJ PROGU PZP

**Sytuacja szczególna:** dla zamówień, których wartość NIE OSIĄGA progu
obligującego do stosowania PZP (poniżej 170 000 zł — patrz `mod-PZP-
dzial-I-podstawy-wylaczenia-szacowanie.md`), beneficjent środków UE
MIMO TO musi zastosować **ZASADĘ KONKURENCYJNOŚCI** wynikającą z
Wytycznych kwalifikowalności — czyli PZP go formalnie NIE OBOWIĄZUJE,
ale Wytyczne WPROWADZAJĄ WŁASNY, ODRĘBNY obowiązek konkurencyjnego
wyboru wykonawcy (rozeznanie rynku, upublicznienie zapytania ofertowego,
minimalne terminy na składanie ofert) — analogiczny w celu, ale NIE
identyczny proceduralnie z PZP.

**Próg stosowania zasady konkurencyjności:** wg zgłoszenia #168 — zamówienia
o wartości > 80 000 zł netto (Wytyczne dotyczące kwalifikowalności wydatków
na lata 2021–2027 w brzmieniu z 25.03.2025, sekcja 3.2.1; wcześniej 50 000 zł);
poniżej progu — zasady z umowy o dofinansowanie / regulaminu wyboru projektów.
⚠️ [DO WERYFIKACJI] Wytyczne nie są aktem w ELI; sprawdź brzmienie i datę
stosowania w aktualnej wersji Wytycznych (funduszeeuropejskie.gov.pl) przed
powołaniem kwoty (2026-12-03: strona dokumentu niedostępna z narzędzia).

**Praktyczna pułapka:** beneficjent, który POPRAWNIE ustalił, że PZP go
nie obowiązuje (wartość poniżej progu), może MIMO TO popełnić
NIEPRAWIDŁOWOŚĆ, jeśli zignoruje ODRĘBNY obowiązek z Wytycznych — te
dwa obowiązki (PZP i zasada konkurencyjności) trzeba analizować
NIEZALEŻNIE, nie wystarczy sprawdzić tylko PZP.

---

## 3. KWALIFIKOWALNOŚĆ WYDATKU — KRYTERIA OCENY

Ocena kwalifikowalności wydatku polega na analizie zgodności jego
poniesienia z:
```
□ Obowiązującymi przepisami prawa UNIJNEGO i KRAJOWEGO
□ UMOWĄ O DOFINANSOWANIE
□ WYTYCZNYMI (i innymi dokumentami, do których stosowania beneficjent
  się zobowiązał w umowie)
□ Warunkami określonymi w PROGRAMIE i szczegółowym opisie priorytetów
  programu oraz regulaminie wyboru projektów
```
⚠️ **Podpisanie umowy o dofinansowanie NIE oznacza automatycznego
rozliczenia wszystkich wydatków** przedstawionych we wniosku o płatność
— każdy wydatek podlega odrębnej weryfikacji kwalifikowalności.

---

## 4. KOREKTY FINANSOWE — "TARYFIKATOR" NAJCZĘSTSZYCH BŁĘDÓW

### Trzy kategorie nieprawidłowości najczęściej skutkujące korektą:

```
KATEGORIA 1 — Ogłoszenie o zamówieniu oraz OPIS PRZEDMIOTU ZAMÓWIENIA
  □ Opis przedmiotu OGRANICZAJĄCY KONKURENCJĘ — bezpośrednie powiązanie
    z `mod-PZP-opis-przedmiotu-zakaz-znakow-towarowych.md` (naruszenie
    art. 99 ust. 4 PZP jest JEDNOCZEŚNIE naruszeniem kwalifikującym się
    do korekty finansowej przy zamówieniach z UE)

KATEGORIA 2 — Warunki udziału NIEPROPORCJONALNE do przedmiotu zamówienia

KATEGORIA 3 — Błędy w OCENIE OFERT
```

**Dodatkowy, częsty obszar:** NIEPEŁNE stosowanie zasady konkurencyjności
POZA Prawem zamówień publicznych — czyli dokładnie sytuacja z sekcji 2
(zamówienie poniżej progu PZP, ale z zignorowaniem odrębnego obowiązku
z Wytycznych).

### Wysokość i mechanizm korekty

```
□ Korekta finansowa może wynosić OD KILKU PROCENT DO NAWET 100% wartości
  DOFINANSOWANIA — nie samej wartości pojedynczego zamówienia, lecz
  WARTOŚCI CAŁEGO DOFINANSOWANIA projektu (⚠️ zweryfikuj czy dotyczy
  całego projektu czy proporcjonalnej części związanej z danym
  zamówieniem — źródła tej sesji wskazują różne sformułowania,
  wymagana dalsza weryfikacja przy konkretnej sprawie)
□ ZASADA: wartość korekty = wartość wydatków poniesionych w ramach
  DANEGO zamówienia objętych finansowaniem UE
□ MOŻLIWE OBNIŻENIE korekty — gdy zakwestionowanie CAŁOŚCI wydatku
  byłoby NIEWSPÓŁMIERNE do charakteru/wagi nieprawidłowości
□ ⭐ BRAK MOŻLIWOŚCI OBNIŻENIA korekty, gdy nieprawidłowość wiąże się
  z NADUŻYCIEM FINANSOWYM albo CELOWYM UPRZYWILEJOWANIEM jednego
  wykonawcy — ALE TYLKO jeśli zostało to stwierdzone PRAWOMOCNYM
  ORZECZENIEM SĄDU lub OSTATECZNĄ DECYZJĄ ADMINISTRACYJNĄ (czyli sam
  zarzut/podejrzenie nie wystarcza do wyłączenia możliwości obniżenia —
  potrzebne formalne, prawomocne stwierdzenie)
□ ⚠️ SKUTEK CZASOWY: naliczenie korekty PO ZATWIERDZENIU wniosku o
  płatność oznacza, że NIE MA już możliwości przedstawienia do
  dofinansowania INNYCH wydatków kwalifikowanych w zamian — korekta
  jest wtedy "ostateczna" w tym sensie
```

---

## 5. KONTROLA — RÓŻNICE MIĘDZY KRAJOWĄ A UNIJNĄ

Zamówienia finansowane ze środków UE podlegają KONTROLI PODWÓJNEJ —
zarówno na poziomie krajowym (w tym Prezes UZP — patrz `mod-PZP-dzial-
XI-XII-kontrola-kary-UZP.md`, zwłaszcza KONTROLA UPRZEDNIA dla zamówień
≥20 mln EUR robót budowlanych współfinansowanych z UE), jak i przez
INSTYTUCJE ZARZĄDZAJĄCE/POŚREDNICZĄCE programem unijnym (odrębny tryb,
z własnym harmonogramem kontroli i własnymi konsekwencjami — korekta
finansowa, NIE kara pieniężna PZP).

⚠️ Dokładne różnice proceduralne między tymi dwoma trybami kontroli NIE
zostały w pełni zbadane w tej sesji — oznaczone do dalszego opracowania
przy konkretnej sprawie.

---

## 6. WERYFIKACJA WYKONAWCY — DODATKOWE OBOWIĄZKI PRZY ZAMÓWIENIACH Z UE

Dla zamówień współfinansowanych z UE o wartości ≥10 mln EUR (dostawy/
usługi) lub ≥20 mln EUR (roboty budowlane), niezwłocznie PO wydaniu
przez KIO wyroku/postanowienia kończącego postępowanie odwoławcze
(dotyczącego wyboru najkorzystniejszej oferty), albo po upływie terminu
do wniesienia odwołania, a PRZED zawarciem umowy — zamawiający jest
zobowiązany BEZ WEZWANIA przekazać do UZP potwierdzoną za zgodność z
oryginałem dokumentację (⚠️ dokładny zakres tego obowiązku niepotwierdzony
w pełni w tej sesji — zweryfikuj na ISAP).

---

## 7. CHECKLIST PRAKTYCZNY

```
□ Czy wartość zamówienia przekracza próg PZP (170 000 zł)?
  TAK → stosuj PZP w pełni + sprawdź czy dodatkowo Wytyczne nakładają
        WYŻSZE wymogi niż sama PZP (np. dodatkowe kryteria oceny ofert
        preferowane w danym programie)
  NIE → PZP formalnie nie obowiązuje, ALE sprawdź ZASADĘ
        KONKURENCYJNOŚCI z Wytycznych (sekcja 2) — to ODRĘBNY, nie
        mniej istotny obowiązek
□ Czy opis przedmiotu zamówienia mógłby ograniczać konkurencję (Kategoria
  1 taryfikatora)? → sprawdź łącznie z `mod-PZP-opis-przedmiotu-zakaz-
  znakow-towarowych.md`
□ Czy warunki udziału są PROPORCJONALNE do przedmiotu (Kategoria 2)?
□ Czy ocena ofert była prawidłowa i udokumentowana (Kategoria 3)?
□ Jeśli już doszło do naruszenia — czy wniosek o płatność został już
  ZATWIERDZONY? (wpływa na możliwość kompensacji innymi wydatkami)
□ Czy istnieje ryzyko kwalifikacji jako "nadużycie finansowe/celowe
  uprzywilejowanie" (co wyklucza obniżenie korekty, ale TYLKO po
  prawomocnym potwierdzeniu sądowym/administracyjnym)?
```

---

## 8. INTEGRACJA Z SYSTEMEM

- **`mod-ustawa-fundusze-UE-pomoc-publiczna.md`** — ogólny reżim funduszy
  UE/pomocy publicznej — ten moduł dostarcza WYŁĄCZNIE przecięcie z
  procedurą PZP i mechanizm korekt finansowych, NIE duplikuje ogólnych
  zasad pomocy publicznej.
- **`mod-PZP-opis-przedmiotu-zakaz-znakow-towarowych.md`** — Kategoria 1
  taryfikatora korekt = naruszenie art. 99 PZP.
- **`mod-PZP-dzial-XI-XII-kontrola-kary-UZP.md`** — kontrola uprzednia
  Prezesa UZP dla dużych zamówień z UE jako RÓWNOLEGŁA (nie zastępująca)
  ścieżka kontroli obok instytucji zarządzającej programem.
- **`mod-PZP-dzial-I-podstawy-wylaczenia-szacowanie.md`** — próg PZP
  jako punkt wyjścia do oceny, czy stosuje się PZP czy sama zasada
  konkurencyjności z Wytycznych.

---

## 9. LITERATURA I ŹRÓDŁA (zweryfikowane online 2026-07-18)

- portalzp.pl — "Zasada konkurencyjności do zakupów unijnych – Pzp i
  Wytyczne", analiza porównawcza procedur.
- PARP (uslugirozwojowe.parp.gov.pl), ApexNet — programy szkoleń
  wskazujące strukturę taryfikatora korekt (3 kategorie główne).
- kio-odwolania.pl — mechanizm obniżenia/braku obniżenia korekty,
  wyjątek dla nadużycia finansowego potwierdzonego prawomocnie.
- halasiwspolnicy.pl — ogólny przegląd zamówień unijnych i błędów
  prowadzących do korekt.
- noweprzetargi.pl — kontekst 2026 (pięć nowelizacji w dwanaście
  miesięcy — sygnał do regularnej re-weryfikacji stanu prawnego).
