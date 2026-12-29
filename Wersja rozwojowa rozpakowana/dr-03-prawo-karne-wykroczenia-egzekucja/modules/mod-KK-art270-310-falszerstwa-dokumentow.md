# Fałszerstwa dokumentów, pieniędzy i papierów wartościowych (art. 270-277d, 310 KK) v1.0.0 (dodany 2026-07-16)

**Akt:** KK — t.j. Dz.U. 2026 poz. 1342 (zm. po t.j., w mocy: 2026/1466 od 2026-11-21 — art. 42 § 1b, 1c, 2, art. 84 § 2).
**Akt:** KKS — t.j. Dz.U. 2025 poz. 633 (zm. po t.j., w mocy: 2026/347 od 2026-03-18 — art. 80cb–80cc; 2026/421 od 2026-04-14 — art. 113; 2026/901 od 2026-07-21 — art. 122; 2026/846 od 2026-10-01 — art. 16b (uchylony), 80f, 133, 140; 2026/846 od 2026-12-26 — art. 137, 138, 140 § 1 zd. 1 (art. 35 pkt 2 ustawy 2026/846); przyszłe: 2026/1509 [OD 2029-07-01: 2026/1509] — art. 53 § 30c, uchylenie art. 80g; do czynów sprzed 2029-07-01 brzmienie dotychczasowe — art. 6 ustawy 2026/1509).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-29 (nowelizacje po t.j. — W-2/W-4–W-6: 2026/846 w mocy od 2026-12-26; wcześniej 2026-12-16: W-1: zagrożenia karą i terminy porównane z t.j.).
**Stan prawny na dzień:** 2026-12-29 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

> ⛔ Do 2026-07-16 Rozdział XXXIV KK ("Przestępstwa przeciwko wiarygodności
> dokumentów", art. 270-277d) i Rozdział XXXVII KK (art. 310-316, obrót
> pieniędzmi/papierami wartościowymi) NIE miały własnego modułu w dr-03.
> Jedyne dotknięcie tematu to warianty "fakturowe" (art. 270a/271a/277a-d)
> wewnątrz mod-KKS-karny-skarbowy-i-AML.md — klasyczne fałszerstwo
> materialne/intelektualne dokumentu (nie-fakturowe) było całkowicie
> niepokryte. Ten moduł naprawia tę lukę.
> ⚠️ Wszystkie zagrożenia karą zweryfikowane 2026-07-16 (lexlege.pl,
> arslege.pl, e-prawnik.pl, wielokrotnie zgodne źródła) — do potwierdzenia
> na isap.sejm.gov.pl przed użyciem w piśmie (PRAWO-HARDGATE).

---

## 0. MAPA POJĘĆ — nie mylić trzech różnych "fałszerstw"

```
FAŁSZ MATERIALNY (art. 270 KK)
  → dokument "udaje" coś, czym nie jest (autentyczność formy)
  → podrobienie (stworzenie od podstaw) LUB przerobienie (zmiana istniejącego)
  → przestępstwo POWSZECHNE (może popełnić każdy)

FAŁSZ INTELEKTUALNY (art. 271 KK)
  → dokument jest autentyczny (wystawiony przez uprawnioną osobę), ale
    TREŚĆ jest nieprawdziwa co do okoliczności mającej znaczenie prawne
  → przestępstwo INDYWIDUALNE (tylko funkcjonariusz publiczny lub osoba
    uprawniona do wystawienia danego dokumentu)

FAŁSZERSTWO ŚRODKÓW PŁATNICZYCH (art. 310 KK)
  → lex specialis względem art. 270 — dotyczy WYŁĄCZNIE pieniędzy, znaków
    pieniężnych, innych środków płatniczych i papierów wartościowych
  → zagrożenie karą DRASTYCZNIE wyższe niż zwykły fałsz materialny
```

---

## DRZEWO F.1 — FAŁSZ MATERIALNY (art. 270 KK)

```
START: Czy sprawca fizycznie ingerował w dokument (podrobił od podstaw lub
przerobił istniejący) W CELU użycia go za autentyczny — LUB użył takiego
dokumentu jako autentycznego (niekoniecznie sam go fałszując)?
│
├─ NIE — sprawca stworzył/zmienił dokument, ale BEZ celu użycia za
│  autentyczny (np. żart, wzór szkoleniowy nigdy nie użyty) → BRAK
│  przestępstwa z art. 270 (element celu jest znamieniem koniecznym —
│  SN uchylał wyroki za pominięcie tego w opisie czynu)
│  ⚠️ Wzór/żart o cechach dokumentu PUBLICZNEGO: wytworzenie, oferowanie, zbycie,
│  przechowywanie w celu zbycia repliki → art. 58 ustawy o dokumentach publicznych
│  (Dz.U. 2026 poz. 1208) — do 2 lat PW
│
└─ TAK → SPRAWDŹ WARIANT
   │
   ├─ Podrobienie/przerobienie DOKUMENTU ZWYKŁEGO (nie tożsamości) w celu
   │  użycia za autentyczny, LUB użycie takiego dokumentu
   │   → ART. 270 §1 KK — pozbawienie wolności OD 3 MIESIĘCY DO LAT 5
   │     (grzywna lub ograniczenie wolności: §2a — wypadek mniejszej wagi)
   │
   ├─ Wypełnienie BLANKIETU/WEKSLA IN BLANCO opatrzonego cudzym podpisem,
   │  NIEZGODNIE z wolą podpisanego i NA JEGO SZKODĘ (lub użycie takiego)
   │   → ART. 270 §2 KK — ta sama kara co §1 (3 m-ce do 5 lat)
   │
   ├─ Podrobienie/przerobienie DOKUMENTU TOŻSAMOŚCI (dowód, paszport,
   │  prawo jazdy, legitymacja) w celu użycia za autentyczny
   │   → ART. 270 §1 KK (typ ogólny; §2 dotyczy blankietu) — waga dokumentu
   │     wpływa na wymiar kary, nie na kwalifikację
   │
   ├─ WYPADEK MNIEJSZEJ WAGI (np. jednorazowy, niska szkodliwość,
   │  sprawca niekarany, dokument mało istotny)
   │   → ART. 270 §2a KK — grzywna, ograniczenie wolności albo
   │     pozbawienie wolności DO LAT 2
   │
   └─ Sprawca dopiero CZYNIŁ PRZYGOTOWANIA (np. ćwiczył cudzy podpis,
      gromadził narzędzia) — czyn jeszcze nie dokonany
       → ART. 270 §3 KK — grzywna, ograniczenie wolności albo
         pozbawienie wolności DO LAT 2 (przygotowanie karalne wyjątkowo —
         zasadniczo w KK przygotowanie nie jest karalne, tu jest wyjątek)

⚠️ Zgoda "poszkodowanego" na podpisanie się za niego NIE wyłącza
odpowiedzialności — dobro chronione to WIARYGODNOŚĆ DOKUMENTU jako takiego
(interes publiczny w pewności obrotu), nie tylko interes osoby podpisanej.
```

---

## DRZEWO F.2 — FAŁSZ INTELEKTUALNY I POCHODNE (art. 271-273 KK)

```
START: Czy sprawca to FUNKCJONARIUSZ PUBLICZNY lub inna osoba UPRAWNIONA
do wystawienia danego dokumentu, i czy poświadczyła w nim NIEPRAWDĘ co do
okoliczności MAJĄCEJ ZNACZENIE PRAWNE?
│
├─ TAK, sam wystawca poświadcza nieprawdę → ART. 271 KK
│   │
│   ├─ Typ podstawowy → §1 — pozbawienie wolności OD 3 MIESIĘCY DO LAT 5
│   ├─ Wypadek mniejszej wagi → §2 — grzywna albo ograniczenie wolności
│   └─ Działanie W CELU osiągnięcia korzyści majątkowej lub osobistej
│       → §3 — pozbawienie wolności OD 6 MIESIĘCY DO LAT 8 (typ
│       kwalifikowany, znacznie surowszy)
│
├─ NIE sam wystawca — ktoś WYŁUDZIŁ poświadczenie nieprawdy, PODSTĘPNIE
│  wprowadzając w błąd funkcjonariusza/osobę uprawnioną
│   → ART. 272 KK — pozbawienie wolności DO LAT 3
│
└─ Sprawca (niekoniecznie ten, kto fałszował) UŻYWA dokumentu z art. 271
   lub 272 jako autentycznego
    → ART. 273 KK — grzywna, ograniczenie wolności albo pozbawienie
      wolności DO LAT 2
    ⛔ NIE stosuje się do używania dokumentu z art. 270 (tam używanie jest
    już częścią samego art. 270 §1 — nie dubluj kwalifikacji)

⚠️ Różnica kluczowa 270 vs 271: w art. 270 dokument SAM W SOBIE jest
fałszywy (forma/autentyczność); w art. 271 dokument jest autentyczny
(prawdziwy wystawca), ale jego TREŚĆ kłamie. Klasyczny błąd kwalifikacyjny:
mylenie "kto podpisał" (270) z "co jest napisane" (271).
⚠️ Zbieg z prawem podatkowym: nierzetelna faktura — dawniej art. 62 §2 KKS
traktowano jako lex specialis wobec art. 271 KK; od uchwały SN z 24.01.2013,
I KZP 19/12, przyjmuje się idealny zbieg (art. 8 §1 KKS) i stosuje KAŻDY
z tych przepisów — tak SN, postanowienie z 15.11.2013, II KK 295/13. Sprawdź
też warianty fakturowe 270a/271a/277a-d w mod-KKS-karny-skarbowy-i-AML.md.
```

---

## DRZEWO F.3 — DOKUMENTY TOŻSAMOŚCI I ICH NADUŻYCIA (art. 274-277 KK)

```
├─ Sprawca ZBYWA (sprzedaje/oddaje) własny lub cudzy dokument tożsamości
│   → ART. 274 KK — grzywna, ograniczenie wolności albo pozbawienie
│     wolności DO LAT 2
│
├─ Sprawca POSŁUGUJE SIĘ dokumentem stwierdzającym tożsamość innej osoby
│  albo jej prawa majątkowe (także bezprawnie wywozi/przesyła go za
│  granicę — §2, ta sama kara) ALBO taki dokument KRADNIE/PRZYWŁASZCZA
│   → ART. 275 §1 KK — grzywna, ograniczenie wolności albo pozbawienie
│     wolności DO LAT 2
│
├─ Sprawca NISZCZY, USZKADZA, CZYNI BEZUŻYTECZNYM, UKRYWA lub USUWA
│  dokument, którym nie ma prawa wyłącznie rozporządzać
│   → ART. 276 KK — grzywna, ograniczenie wolności albo pozbawienie
│     wolności DO LAT 2
│
└─ Sprawca NISZCZY/PRZESUWA/USUWA znaki graniczne (lub fałszywie je
   wystawia)
    → ART. 277 KK — grzywna, ograniczenie wolności albo pozbawienie
      wolności DO LAT 2

⚠️ Art. 275: częsty w praktyce przy zgubionych/skradzionych dowodach
osobistych używanych przez inną osobę (np. do wyłudzenia kredytu — sprawdź
ZBIEG z art. 297 KK, oszustwo kredytowe, i art. 286 KK, oszustwo ogólne).
```

---

## DRZEWO F.4 — FAŁSZERSTWO ŚRODKÓW PŁATNICZYCH (art. 310 KK, lex specialis wobec 270)

```
START: Czy przedmiotem fałszerstwa jest PIENIĄDZ (polski/obcy), ZNAK
PIENIĘŻNY jeszcze niewprowadzony do obiegu, INNY ŚRODEK PŁATNICZY, lub
DOKUMENT uprawniający do otrzymania sumy pieniężnej / stwierdzający
uczestnictwo w spółce (akcja, obligacja, weksel, list zastawny)?
│
├─ TAK — PODRABIANIE/PRZERABIANIE takiego środka, LUB usuwanie z niego
│  oznaki umorzenia
│   → ART. 310 §1 KK — pozbawienie wolności OD LAT 5 DO 25 (jedno z
│     najsurowszych zagrożeń w całym KK — porównywalne do zbrodni
│     przeciwko życiu/ludzkości)
│
├─ PUSZCZANIE W OBIEG takiego (już podrobionego) środka, LUB przyjmowanie/
│  przechowywanie/przewożenie/przesyłanie/pomoc w zbyciu lub ukryciu W TYM
│  CELU
│   → ART. 310 §2 KK — pozbawienie wolności OD ROKU DO LAT 10
│   ⚠️ Sprawca sam otrzymał falsyfikat jako prawdziwy i puścił go w obieg
│   → ART. 312 KK — grzywna / ograniczenie wolności / do roku PW
│
├─ WYPADEK MNIEJSZEJ WAGI
│   → ART. 310 §3 KK — sąd MOŻE zastosować nadzwyczajne złagodzenie kary
│     (fakultatywne, nie automatyczne obniżenie ustawowego zagrożenia)
│
└─ PRZYGOTOWANIE do czynu z §1 lub §2
    → ART. 310 §4 KK — od 3 miesięcy do 5 lat pozbawienia wolności

⚠️ NIE MYLIĆ z art. 306 KK (usuwanie/podrabianie/przerabianie znaku
identyfikacyjnego, daty produkcji/przydatności towaru) — inny rozdział,
inne dobro chronione (uczciwość obrotu gospodarczego, nie pieniądz).
⚠️ Pieniądz BEZGOTÓWKOWY (zapis na koncie) nie może być "podrobiony" w
sensie fizycznym — przedmiotem czynu może być tu co najwyżej NOŚNIK.
Podrobiona lub przerobiona karta płatnicza to „inny środek płatniczy” z art. 310
§1 KK (SN, V KK 39/03, 7.10.2003); inne czyny bez fałszu nośnika — m.in. art. 287 KK.
```

---

## SEKCJA C — FAKSYMILE I REPRODUKCJE W PRAKTYCE DOWODOWEJ/PROCESOWEJ

```
⛔ To NIE jest osobne przestępstwo — to zagadnienie ważności/mocy dowodowej,
łączące się z ryzykiem kwalifikacji z art. 270 KK, gdy reprodukcja jest
używana W CELU podszycia się pod oryginał.

PODPIS FAKSYMILOWY (mechaniczne odwzorowanie podpisu — pieczątka, druk):
  → CO DO ZASADY nie jest równoważny podpisowi własnoręcznemu w rozumieniu
    art. 78 KC / art. 126 §1 KPC, poza wyjątkami wskazanymi WPROST w
    ustawie szczególnej (np. niektóre papiery wartościowe masowej emisji,
    niektóre dokumenty bankowe — sprawdź podstawę w danej sprawie, nie
    zakładaj analogii).
  → Użycie faksymile "za" kogoś BEZ podstawy ustawowej i BEZ jego wiedzy/
    zgody w celu wywołania wrażenia autentycznego podpisu → może wyczerpać
    znamiona art. 270 §1 KK (podrobienie dokumentu).

KOPIA / REPRODUKCJA DOKUMENTU (skan, kserokopia, zdjęcie):
  → NIE ma mocy dokumentu urzędowego dopóki nie zostanie POŚWIADCZONA ZA
    ZGODNOŚĆ Z ORYGINAŁEM (art. 129 §2 KPC) — przez notariusza albo
    występującego w sprawie pełnomocnika strony: adwokata, radcę
    prawnego, rzecznika patentowego, albo radcę/referendarza Prokuratorii
    Generalnej RP; na żądanie przeciwnika trzeba złożyć oryginał (§1).
  → NIEODPOWIEDNIO poświadczona reprodukcja to PROBLEM DOWODOWY (sąd może
    odmówić mocy dowodowej, żądać oryginału — art. 129 §4 KPC), nie
    automatycznie przestępstwo — ale jeśli ktoś świadomie przedstawia
    SPREPAROWANĄ (zmienioną) reprodukcję jako wierne odzwierciedlenie
    oryginału → wraca ścieżka art. 270 §1 KK (przerobienie dokumentu).

PRAKTYCZNE ZASTOSOWANIE: przy analizie dowodów w analizator-dowodow-v3 —
jeśli strona kwestionuje autentyczność kopii, to pytanie "czy jest
poświadczona zgodnie z art. 129 KPC" idzie PRZED pytaniem o wiarygodność
treści. Brak poświadczenia ≠ automatyczne odrzucenie, ale przesuwa ciężar
dowodowy.
```

---

## TABELA ZBIORCZA — ZAGROŻENIA KARĄ (do szybkiej weryfikacji)

| Przepis | Czyn | Kara |
|---|---|---|
| Art. 270 §1 | Podrobienie/przerobienie dokumentu, użycie | 3 m-ce – 5 lat |
| Art. 270 §2 | Blankiet/weksel in blanco wbrew woli | 3 m-ce – 5 lat |
| Art. 270 §2a | Wypadek mniejszej wagi | do 2 lat |
| Art. 270 §3 | Przygotowanie | do 2 lat |
| Art. 271 §1 | Poświadczenie nieprawdy (funkcjonariusz) | 3 m-ce – 5 lat |
| Art. 271 §2 | Wypadek mniejszej wagi | grzywna/ogr. wolności |
| Art. 271 §3 | ...w celu korzyści majątkowej/osobistej | 6 m-cy – 8 lat |
| Art. 272 | Wyłudzenie poświadczenia nieprawdy | do 3 lat |
| Art. 273 | Użycie dokumentu z 271/272 | do 2 lat |
| Art. 274 | Zbycie dokumentu tożsamości | do 2 lat |
| Art. 275 §1 | Posługiwanie się/kradzież dokumentu tożsamości | do 2 lat |
| Art. 276 | Niszczenie/ukrywanie dokumentu | do 2 lat |
| Art. 277 | Znaki graniczne | do 2 lat |
| Art. 310 §1 | Podrabianie pieniędzy/papierów wartościowych | 5 – 25 lat |
| Art. 310 §2 | Puszczanie w obieg | 1 – 10 lat |
| Art. 310 §3 | Wypadek mniejszej wagi | nadzw. złagodzenie (fakultatywne) |
| Art. 310 §4 | Przygotowanie | 3 m-ce – 5 lat |

⚠️ WSZYSTKIE wartości do potwierdzenia na isap.sejm.gov.pl przed użyciem
w piśmie procesowym — ta tabela to punkt startowy analizy, nie substytut
weryfikacji (PRAWO-HARDGATE).

---

## CROSS-REFERENCJE

- Warianty fakturowe (270a, 271a, 277a-d) → mod-KKS-karny-skarbowy-i-AML.md
  (NIE dubluj — to lex specialis dla dokumentów podatkowych/faktur)
- Oszustwo z użyciem sfałszowanego dokumentu (kredyt/pożyczka) → art. 297 KK
  (poza zakresem tego modułu — sprawdź mod-KK-kwalifikator-karnomaterialny.md)
- Cyberprzestępstwa (fałszerstwo dokumentu elektronicznego, podpis
  kwalifikowany) → mod-KK-art267-269c-cyberprzestepstwa.md
- Ocena mocy dowodowej reprodukcji w praktyce → analizator-dowodow-v3
