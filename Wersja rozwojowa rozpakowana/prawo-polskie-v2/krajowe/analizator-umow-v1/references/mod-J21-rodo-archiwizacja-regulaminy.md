# MODUŁ J21 — RODO: DOKUMENTY WEWNĘTRZNE, ARCHIWIZACJA, REGULAMINY WEWNĘTRZNE
## Analizator Umów v1 · Moduł J21 (DOMAIN, lazy-loaded)

> Wczytaj dla: polityka prywatności, polityka ochrony danych osobowych/
> bezpieczeństwa informacji (PBI), rejestr czynności przetwarzania (RCP/RCO,
> art. 30 RODO), klauzule informacyjne (art. 13/14 RODO), upoważnienia do
> przetwarzania danych osobowych, wyznaczenie IOD, instrukcja kancelaryjna /
> polityka archiwizacji i retencji dokumentów, regulamin pracy, regulamin
> wynagradzania, regulamin ZFŚS, regulamin korzystania ze sprzętu służbowego/
> poczty/Internetu, procedura zgłaszania naruszeń ochrony danych (J21.3).
> Procedura zgłoszeń wewnętrznych sygnalistów (ustawa z 14.06.2024, Dz.U. 2024
> poz. 928; od 50 osób, a w usługach finansowych, AML, bezpieczeństwie transportu
> i ochronie środowiska bez progu — art. 23 ust. 3; konsultacje 5–10 dni) → DR-15/mod-ustawa-sygnalisci.md.
>
> **Status:** moduł NOWY — utworzony 2026-06-15, kontynuacja serii J20
> (dokumenty założycielskie). ✅ VER online 2026-06-15.
>
> ⛔ ZAKRES vs DR-11 (mod-RODO-GDPR-2016-679.md, mod-RODO-szczegolowy.md):
> moduły DR-11 = SUBSTANTYWNE PRAWO RODO i SPORY (naruszenia, odszkodowania,
> kary UODO, postępowania). TEN moduł = REDAKCJA/ANALIZA DOKUMENTÓW
> COMPLIANCE (co dokument musi zawierać, kiedy jest wymagany, jak go
> wdrożyć). Dla sporu o naruszenie RODO → DR-11. Dla "napisz/sprawdź naszą
> politykę prywatności / RCP / regulamin pracy" → ten moduł.
>
> ⛔ ZAKRES vs prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-shared-rodo.md: ten moduł SHARED
> obejmuje klauzule RODO W UMOWACH (DPA jako część umowy głównej — art. 28
> RODO, klauzule powierzenia). TEN moduł J21 obejmuje SAMODZIELNE DOKUMENTY
> WEWNĘTRZNE organizacji (polityki, rejestry, regulaminy) — nie część
> umowy z kontrahentem. Jeśli analiza obejmuje oba (np. umowa z dostawcą +
> wewnętrzna polityka retencji danych z tej umowy) — wczytaj OBA moduły.
>
> ⛔ ZAKRES vs J20 (prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-FA-founders-dokumenty-zalozycielskie.md): J20 =
> regulaminy ORGANÓW KORPORACYJNYCH (zarząd, RN, walne — wynikające z KSH).
> TEN moduł = regulaminy WEWNĘTRZNE DOTYCZĄCE PRACOWNIKÓW/PRZETWARZANIA DANYCH
> (regulamin pracy, wynagradzania, ZFŚS, polityki RODO) — wynikające z KP i
> RODO. Różne podstawy prawne, różni adresaci, różne procedury uchwalania.
>
> ⛔ ZAKRES vs DR-16 (mod-ustawa-archiwa-dokumentacja.md): moduł DR-16 = SPORY
> o dostęp do akt/archiwów publicznych, KPA, informacja publiczna —
> kontekst PUBLICZNOPRAWNY. TEN moduł J21 = WEWNĘTRZNA POLITYKA ARCHIWIZACJI
> w prywatnej organizacji (instrukcja kancelaryjna, JRWA jako WZÓR
> dobrowolny, okresy przechowywania dokumentacji pracowniczej/podatkowej/
> handlowej) — kontekst PRYWATNOPRAWNY/COMPLIANCE.

---

> ⛔ HARD GATE — przed podaniem JAKIEGOKOLWIEK artykułu RODO/KP/ustawy o
> ochronie danych osobowych, terminu, okresu przechowywania weryfikuj w
> ISAP/EUR-LEX/UODO. Zakaz cytowania z pamięci. Znacznik ✅ [VER: źródło,
> data] obowiązkowy.
>
> ```
> KLUCZOWE AKTY — ZWERYFIKOWANE 2026-06-15:
> RODO (Rozporządzenie UE 2016/679) — eur-lex.europa.eu
> Ustawa o ochronie danych osobowych (wdrażająca RODO, z 10.05.2018) —
>   weryfikuj aktualny t.j. w ELI (RZĄD 1)
> Kodeks pracy — t.j. Dz.U. 2026 poz. 1245 ze zm.
>   ✅ VER: nowelizacja Dz.U. 2026 poz. 25 (ustawa z 4.12.2025, w życie
>   27.01.2026 wg ELI) — forma "papierowa lub elektroniczna" wniosków KP,
>   art. 171 § 4–5; NIE zmienia progów regulaminu pracy/wynagradzania
>   (KOREKTA 2026-12-16: było „w życie 26/27.01.2026 … KLUCZOWA dla
>   regulaminu pracy/wynagradzania”; ELI DU/2026/25), patrz J21.4
> Ustawa o ZFŚS — t.j. Dz.U. 2024 poz. 288 ze zm.
>   ✅ VER: zmieniona RÓWNIEŻ przez Dz.U. 2026 poz. 25 (reprezentacja
>   pracowników przy uzgadnianiu regulaminu ZFŚS w braku związków
>   zawodowych) — patrz J21.5
> Ustawa o narodowym zasobie archiwalnym i archiwach — kontekst publiczny,
>   DR-16/mod-ustawa-archiwa-dokumentacja.md; dla podmiotów prywatnych
>   relewantne tylko fragmentarycznie (np. JRWA jako wzór dobrowolny)
> Przepisy o przechowywaniu dokumentacji podatkowej (Ordynacja podatkowa) i
>   ZUS/kadrowej (ustawa o emeryturach i rentach z FUS, KP) — patrz J21.6
> ```

---

## J21.1 ROUTING WEWNĘTRZNY — KTÓRY DOKUMENT?

| Dokument | Podstawa prawna | Kiedy wymagany | Sekcja |
|---|---|---|---|
| Polityka prywatności (strona/aplikacja) | RODO art. 13/14, Prawo komunikacji elektronicznej art. 399 (cookies) | praktycznie zawsze przy zbieraniu danych online | J21.2 |
| Klauzula informacyjna (art. 13/14 RODO) | RODO art. 13 (zbieranie od osoby) / art. 14 (od osoby trzeciej) | KAŻDE zbieranie danych osobowych | J21.2 |
| Rejestr czynności przetwarzania (RCP) | RODO art. 30 ust. 1 | do 17.01.2027: administrator ≥250 osób ZATRUDNIONYCH LUB przetwarzanie nie-okazjonalne / dane szczególnych kategorii / ryzyko; [OD 2027-01-18: 2026/2835]: ≥1000 osób LUB czynność o wysokim ryzyku albo główna działalność wymagająca IOD (art. 30 ust. 5) | J21.3 |
| Rejestr kategorii czynności przetwarzania (RCO) | RODO art. 30 ust. 2 | dla podmiotów przetwarzających (processor) | J21.3 |
| Polityka bezpieczeństwa informacji / ochrony danych (PBI) | RODO art. 24, 32 (zasada accountability) | brak formalnego wymogu CO DO NAZWY, ale praktyka rynkowa + dowód rozliczalności | J21.3 |
| Upoważnienie do przetwarzania danych osobowych | RODO art. 29, art. 32 ust. 4 | każda osoba mająca dostęp do danych z polecenia administratora | J21.3 |
| Wyznaczenie IOD (DPO) | RODO art. 37 | sektor publiczny / przetwarzanie na dużą skalę / monitorowanie regularne i systematyczne / dane szczególnych kategorii na dużą skalę (art. 37 ust. 1 — WERYFIKUJ kryteria) | J21.3 |
| Procedura zgłaszania naruszeń ochrony danych | RODO art. 33/34 | każdy administrator (procedura wewnętrzna) | J21.3 |
| Instrukcja kancelaryjna / polityka archiwizacji i retencji | przepisy sektorowe (Ordynacja podatkowa, KP, ustawa o rachunkowości) + RODO (zasada ograniczenia przechowywania, art. 5 ust. 1 lit. e) | każdy podmiot — zakres i forma zależą od wielkości | J21.6 |
| Regulamin pracy | KP art. 104 i n. | pracodawca ≥50 pracowników (art. 104 § 1¹); 20–49 na wniosek zakładowej organizacji związkowej (§ 3) — progi istniejące już w t.j. Dz.U. 2018 poz. 917, nie zmienione przez 2026/25 (KOREKTA 2026-12-16: było „NOWY PRÓG … od 26/27.01.2026, wcześniej ≥20”) — patrz J21.4 | J21.4 |
| Regulamin wynagradzania | KP art. 77² | próg ≥50 (art. 77² § 1; bez zmian w 2026/25 — KOREKTA 2026-12-16: było „analogiczny próg ≥50 (wcześniej ≥20)”) — patrz J21.4 | J21.4 |
| Regulamin ZFŚS | ustawa o ZFŚS | przy obowiązku/decyzji tworzenia ZFŚS — zmieniona procedura uzgadniania przy braku ZZ (Dz.U. 2026 poz. 25) | J21.5 |
| Regulamin korzystania ze sprzętu/poczty/Internetu, monitoring | KP art. 22²–22³ (monitoring) | przy wprowadzaniu monitoringu — obowiązek informacyjny i regulaminowy | J21.7 |
| Polityka korzystania z AI w organizacji | AI Act (Rozp. UE 2024/1689) art. 4 (kompetencje), art. 50 (transparentność) | KAŻDA firma korzystająca z AI, niezależnie od wielkości — art. 4 już obowiązuje, bez wyłączeń dla MŚP | J21.7a |

---

## J21.2 POLITYKA PRYWATNOŚCI I KLAUZULE INFORMACYJNE (ART. 13/14 RODO)

```
✅ VER online 2026-06-15 — RODO art. 13-14 (eur-lex.europa.eu)

RÓŻNICA: KLAUZULA INFORMACYJNA vs POLITYKA PRYWATNOŚCI:
- klauzula informacyjna = obowiązkowy, zwięzły dokument przy KAŻDYM
  zbieraniu danych (np. formularz kontaktowy, rekrutacja, umowa) —
  realizuje art. 13/14 RODO dla KONKRETNEGO procesu przetwarzania
- polityka prywatności = ZBIORCZY dokument (zwykle na stronie WWW/w
  aplikacji), opisujący WSZYSTKIE procesy przetwarzania danego podmiotu —
  praktyka rynkowa, nie odrębny wymóg ustawowy, ale musi zawierać elementy
  z art. 13/14 dla każdego procesu

CHECKLIST — ELEMENTY OBLIGATORYJNE (art. 13 ust. 1-2 RODO, weryfikuj
dokładne brzmienie):
□ tożsamość i dane kontaktowe administratora (oraz przedstawiciela, jeśli
  poza UE)
□ dane kontaktowe IOD (jeśli wyznaczony)
□ cele przetwarzania ORAZ podstawa prawna dla KAŻDEGO celu (art. 6 RODO —
  zgoda / umowa / obowiązek prawny / żywotny interes / interes publiczny /
  prawnie uzasadniony interes)
□ jeśli podstawa = prawnie uzasadniony interes (art. 6 ust. 1 lit. f) —
  JAKI interes?
□ odbiorcy lub kategorie odbiorców danych
□ informacja o przekazywaniu danych do państw trzecich/organizacji
  międzynarodowych + podstawa (decyzja KE o adekwatności / standardowe
  klauzule umowne / inne mechanizmy art. 46)
□ okres przechowywania (lub kryteria jego ustalenia) — POWIĄZANIE z J21.6
□ PRAWA OSOBY: dostęp, sprostowanie, usunięcie, ograniczenie, przenoszenie,
  sprzeciw, wycofanie zgody
□ prawo wniesienia skargi do organu nadzorczego (UODO)
□ czy podanie danych jest wymogiem ustawowym/umownym i konsekwencje
  niepodania
□ informacja o zautomatyzowanym podejmowaniu decyzji/profilowaniu (art. 22
  RODO), jeśli dotyczy

⚠️ ART. 14 vs ART. 13: jeśli dane NIE pochodzą od osoby, której dotyczą
(np. dane pozyskane od innej spółki grupy, z rejestru publicznego) —
stosuje się art. 14 z DODATKOWYMI elementami: KATEGORIE DANYCH (ust. 1 lit. d)
oraz ŹRÓDŁO POCHODZENIA DANYCH i informacja, czy pochodzą ze źródeł publicznie
dostępnych (ust. 2 lit. f). Terminy
poinformowania osoby — odrębne dla art. 14 ust. 3: najpóźniej w ciągu miesiąca,
a gdy dane służą do kontaktu z osobą — najpóźniej przy pierwszej komunikacji; gdy mają być
ujawnione innemu odbiorcy — najpóźniej przy pierwszym ujawnieniu.

PUŁAPKI:
□ polityka prywatności "kopiuj-wklej" z innej firmy — często nieaktualne
  podstawy prawne, nieistniejące procesy, brak adekwatności do faktycznego
  przetwarzania — KAŻDA polityka musi odpowiadać RZECZYWISTYM procesom
  (audyt przed redakcją!)
□ brak rozróżnienia cookies analitycznych/marketingowych vs niezbędnych —
  cookies niezbędne nie wymagają zgody, inne — wymagają (art. 399
  Prawa komunikacji elektronicznej, Dz.U. 2024 poz. 1221; zwolnienie
  z ust. 3 — transmisja komunikatu lub usługa żądana przez użytkownika)
□ podstawa prawna "zgoda" dla procesu, który faktycznie odbywa się na
  podstawie umowy/obowiązku prawnego — błędna podstawa = ryzyko, że osoba
  może "wycofać zgodę" dla procesu, który administrator chce/musi
  kontynuować
```

---

## J21.3 RCP/RCO, PBI, UPOWAŻNIENIA, IOD, PROCEDURA NARUSZEŃ

### Rejestr czynności przetwarzania (RCP, art. 30 ust. 1 RODO)

```
KIEDY WYMAGANY: art. 30 ust. 5 RODO przewiduje WYJĄTEK dla podmiotów
<250 osób zatrudnionych — ALE wyjątek NIE STOSUJE SIĘ, jeśli przetwarzanie:
(a) może powodować ryzyko dla praw/wolności osób, (b) nie ma charakteru
okazjonalnego, lub (c) obejmuje dane szczególnych kategorii (art. 9) lub
dane o wyrokach skazujących (art. 10).
⚠️ W PRAKTYCE: prawie KAŻDY pracodawca przetwarza dane pracownicze
nie-okazjonalnie → RCP jest de facto wymagany niezależnie od wielkości.
[OD 2027-01-18: 2026/2835] wyjątek obejmuje podmioty zatrudniające <1000 osób;
nie działa tylko dla czynności, która może powodować WYSOKIE ryzyko (art. 35,
zwłaszcza ust. 3) albo jest główną działalnością wymagającą IOD (art. 37 ust. 1
lit. b lub c) — wtedy rejestr dotyczy tej czynności. Zwykłe dane kadrowe małej
firmy nie wymagają już same przez się rejestru; oceń monitoring i dane zdrowotne.
✅ VER: brzmienie obu wersji wyjątku — eur-lex.europa.eu, RODO art. 30 ust. 5

ELEMENTY RCP (art. 30 ust. 1 — checklist):
□ nazwa i dane kontaktowe administratora (+ współadministratorów,
  przedstawiciela, IOD)
□ cele przetwarzania
□ kategorie osób, których dane dotyczą
□ kategorie danych osobowych
□ kategorie odbiorców (w tym w państwach trzecich/organizacjach
  międzynarodowych)
□ przekazania do państw trzecich + dokumentacja zabezpieczeń (art. 49 ust.
  1 akapit drugi, jeśli dotyczy)
□ planowane terminy usunięcia różnych kategorii danych
□ opis środków technicznych i organizacyjnych bezpieczeństwa (art. 32)

RCO (art. 30 ust. 2) — dla PROCESORA (podmiotu przetwarzającego na
zlecenie): nazwa/kontakt procesora i każdego administratora w jego imieniu,
kategorie przetwarzań dla każdego administratora, przekazania do państw
trzecich, opis środków bezpieczeństwa.

FORMAT: forma pisemna, w tym elektroniczna (art. 30 ust. 3 RODO) — najczęściej tabela/arkusz (Excel,
dedykowany system). Praktyczna rekomendacja: jeden wiersz = jeden proces
przetwarzania, aktualizacja przy KAŻDEJ zmianie procesu.
```

### Polityka bezpieczeństwa informacji / ochrony danych (PBI)

```
✅ VER 2026-06-15: RODO NIE WYMAGA dokumentu o tej konkretnej nazwie — to
spuścizna terminologiczna z poprzedniej ustawy o ochronie danych osobowych
(1997, wymagającej "polityki bezpieczeństwa" i "instrukcji zarządzania
systemem informatycznym"). RODO opiera się na ZASADZIE ROZLICZALNOŚCI
(art. 5 ust. 2, art. 24) — administrator MUSI być w stanie WYKAZAĆ
zgodność, ale formę dokumentacji wybiera sam (risk-based approach).

PRAKTYKA RYNKOWA — typowa treść PBI (jako dokument dobrowolny, ale
rekomendowany dla wykazania rozliczalności):
□ zasady ogólne przetwarzania (zasady art. 5 RODO — legalność, celowość,
  minimalizacja, prawidłowość, ograniczenie przechowywania, integralność i
  poufność, rozliczalność)
□ klasyfikacja danych (zwykłe / szczególne kategorie / dotyczące wyroków)
□ środki techniczne i organizacyjne (art. 32) — kontrola dostępu,
  szyfrowanie, backup, polityka haseł, zarządzanie incydentami
□ procedura oceny skutków dla ochrony danych (DPIA, art. 35) — kiedy
  wymagana (przetwarzanie "wysokiego ryzyka" — lista przykładów od UODO,
  WERYFIKUJ aktualną listę)
□ procedura realizacji praw osób (terminy: 1 miesiąc, możliwość
  przedłużenia o 2 miesiące — art. 12 ust. 3)
□ procedura zgłaszania naruszeń (patrz niżej)
□ zasady retencji i usuwania danych — POWIĄZANIE z J21.6
```

### Upoważnienia do przetwarzania danych osobowych

```
PODSTAWA: RODO art. 29 (przetwarzanie wyłącznie na polecenie administratora)
+ art. 32 ust. 4 (zapewnienie, że osoby mające dostęp przetwarzają tylko na
polecenie)

⚠️ TERMINOLOGIA: poprzednia ustawa o ochronie danych osobowych (1997)
WYMAGAŁA formalnych "upoważnień" z imiennym rejestrem. RODO nie nazywa tego
dokumentu wprost, ale WYMÓG FUNKCJONALNY pozostaje (art. 29/32 ust. 4), a PISEMNE
upoważnienie jest obowiązkowe dla danych szczególnych kategorii pracowników i kandydatów
(art. 22¹ᵇ § 3 KP) oraz danych o zdrowiu w ZFŚS (art. 8 ust. 1b UZFŚS); poza tym
praktyka rynkowa kontynuuje wydawanie upoważnień jako dowód realizacji tego
wymogu.

ELEMENTY TYPOWEGO UPOWAŻNIENIA:
□ dane osoby upoważnionej
□ zakres przetwarzania (jakie kategorie danych, w jakim celu, jakim
  systemie)
□ zobowiązanie do zachowania tajemnicy (również po ustaniu zatrudnienia/
  współpracy)
□ data nadania i ew. data wygaśnięcia (np. przy zmianie stanowiska)
□ podpis administratora/osoby upoważnionej do nadawania upoważnień

REJESTR UPOWAŻNIEŃ: praktyka rynkowa — lista osób z zakresem i datami,
aktualizowana przy zmianach kadrowych
```

### Wyznaczenie Inspektora Ochrony Danych (IOD)

```
PODSTAWA: RODO art. 37 ust. 1 — IOD OBLIGATORYJNY gdy:
(a) przetwarzania dokonuje organ/podmiot publiczny (z wyjątkiem sądów w
zakresie wymiaru sprawiedliwości),
(b) główna działalność administratora/procesora polega na operacjach
przetwarzania, które wymagają REGULARNEGO i SYSTEMATYCZNEGO MONITOROWANIA
osób NA DUŻĄ SKALĘ, lub
(c) główna działalność polega na przetwarzaniu NA DUŻĄ SKALĘ danych
szczególnych kategorii (art. 9) lub danych o wyrokach (art. 10)
✅ VER: dokładne kryteria "dużej skali" i "regularnego/systematycznego
monitorowania" — wytyczne EDPB/UODO, eur-lex.europa.eu

DOKUMENTY: decyzja/uchwała o wyznaczeniu IOD, zakres obowiązków (art. 39),
zawiadomienie Prezesa UODO w 14 dni od wyznaczenia, a także od zmiany danych lub
odwołania IOD, w postaci elektronicznej z podpisem kwalifikowanym albo zaufanym
(art. 10 ust. 1, 4 i 6 ustawy z 10.05.2018, Dz.U. 2019 poz. 1781),
publikacja danych kontaktowych IOD (np. w polityce prywatności)

JEŚLI IOD NIE JEST WYMAGANY: rekomendacja wyznaczenia osoby/zespołu
odpowiedzialnego za ochronę danych (bez formalnego statusu IOD) — dla
zachowania rozliczalności
```

### Procedura zgłaszania naruszeń ochrony danych (art. 33/34 RODO)

```
TERMINY (✅ VER eur-lex.europa.eu, RODO art. 33):
□ zgłoszenie do UODO: BEZ ZBĘDNEJ ZWŁOKI, jeśli to możliwe NIE PÓŹNIEJ niż
  72 GODZINY od stwierdzenia naruszenia (jeśli po 72h — uzasadnienie
  zwłoki)
□ wyjątek: jeśli naruszenie nie skutkuje ryzykiem dla praw/wolności osób —
  zgłoszenie do UODO NIE jest wymagane (ale UDOKUMENTUJ tę ocenę!)
□ zawiadomienie osób (art. 34): jeśli naruszenie MOŻE POWODOWAĆ WYSOKIE ryzyko —
  bez zbędnej zwłoki (wyjątki: art. 34 ust. 3, np. dane skutecznie zaszyfrowane)

ELEMENTY PROCEDURY WEWNĘTRZNEJ:
□ kto przyjmuje zgłoszenie wewnętrzne (pierwszy punkt kontaktu)
□ kto ocenia ryzyko i podejmuje decyzję o zgłoszeniu do UODO/zawiadomieniu
  osób (IOD / zespół / zarząd)
□ szablon zgłoszenia do UODO (elementy z art. 33 ust. 3: charakter
  naruszenia, kategorie i liczba osób/wpisów, konsekwencje, środki
  zaradcze)
□ rejestr naruszeń (wewnętrzny — również naruszeń NIE zgłaszanych do UODO,
  dla wykazania rozliczalności)
□ procedura komunikacji z osobami (jeśli wymagane)
```

---

## J21.4 REGULAMIN PRACY I REGULAMIN WYNAGRADZANIA — progi i forma po 2026/25

```
(KOREKTA 2026-12-16: blok opisywał „zmianę progów 20→50” przez Dz.U.
2026 poz. 25 „w życie 26/27.01.2026”. Ustawa 2026/25 (w życie 27.01.2026
wg ELI) NIE zmienia art. 104 ani 77² KP — zmienia formę czynności
(„w postaci papierowej lub elektronicznej”), art. 171 § 4–5 KP oraz
art. 4 ust. 3 i art. 8 ust. 2 UZFŚS. Progi poniżej obowiązywały już
przed nią, m.in. w t.j. Dz.U. 2018 poz. 917; aktualny t.j. KP 2026/1245.)

BRZMIENIE OBOWIĄZUJĄCE — art. 104 KP (t.j. 2026/1245):
- § 1¹: pracodawca zatrudniający CO NAJMNIEJ 50 PRACOWNIKÓW wprowadza
  regulamin pracy (chyba że obowiązuje układ zbiorowy w zakresie § 1)
- § 2: pracodawca <50 pracowników MOŻE wprowadzić regulamin pracy
  (fakultatywnie)
- § 3: pracodawca zatrudniający ≥20 i <50 pracowników WPROWADZA regulamin
  pracy, JEŚLI zakładowa organizacja związkowa WYSTĄPI Z WNIOSKIEM o jego
  wprowadzenie (chyba że obowiązuje układ zbiorowy)
- regulamin wynagradzania (art. 77² KP): ≥50 — obowiązek (§ 1); <50 —
  fakultatywnie (§ 1¹); 20–49 — na wniosek zakładowej organizacji
  związkowej (§ 1²); do regulaminu wynagradzania stosuje się odpowiednio
  art. 7 ust. 1, 10 ust. 3, 16 ust. 4–6 i 18 ust. 1 ustawy o układach
  zbiorowych pracy 2025/1661 (art. 77² § 5, od 13.12.2025)

PRAKTYCZNA KONSEKWENCJA DLA KLIENTÓW SILNIKA:
□ pracodawca z 20-49 pracowników bez regulaminu — obowiązek tylko na
  wniosek zakładowej organizacji związkowej
□ pracodawca z ≥50 pracowników — obowiązek (o ile nie obowiązuje układ
  zbiorowy w odpowiednim zakresie)
□ wprowadzenie mniej korzystnych postanowień regulaminu wynagradzania —
  art. 77² § 5 KP w zw. z art. 16 ust. 4–6 ustawy 2025/1661 (dawny
  art. 241¹³ KP uchylony wraz z działem XI przez 2025/1661 art. 40 pkt 8)
(KOREKTA 2026-12-16: usunięto opis „stanu do 01.2026 (≥20)” i
odesłanie do art. 241¹³ KP — dział XI KP uchylony; t.j. 2026/1245)

CHECKLIST TREŚCI REGULAMINU PRACY (art. 104¹ KP — weryfikuj aktualne
brzmienie po nowelizacji, część przepisów zmieniona z "na piśmie" na
"w postaci papierowej lub elektronicznej" — Dz.U. 2026/25):
□ organizacja pracy, warunki przebywania na terenie zakładu w czasie pracy
  i po jej zakończeniu
□ wyposażenie pracowników w narzędzia i materiały, odzież i obuwie robocze,
  środki ochrony indywidualnej
□ systemy i rozkłady czasu pracy oraz przyjęte okresy rozliczeniowe
□ termin, miejsce, czas i częstotliwość wypłaty wynagrodzenia
□ wykazy prac wzbronionych kobietom/młodocianym (jeśli dotyczy — weryfikuj
  aktualny stan po zmianach w prawie pracy)
□ rodzaj prac i wykaz stanowisk dozwolonych pracownikom młodocianym
□ obowiązki dotyczące BHP i ochrony przeciwpożarowej
□ przyjęty u pracodawcy sposób potwierdzania przybycia/obecności i
  usprawiedliwiania nieobecności
□ pora nocna (pkt 4), wykaz lekkich prac dla młodocianych (pkt 7a), informacja o
  karach porządkowych (§ 2)
□ OD 5.11.2026 (Dz.U. 2026 poz. 1046): reguły, procedury i częstotliwość działań
  przeciw naruszaniu godności, nierównemu traktowaniu, dyskryminacji i mobbingowi
  (pkt 10), chyba że wydano odrębny regulamin z art. 94³ᵃ KP — ten obowiązkowy już
  od 10 pracowników, uzgadniany z ZZ albo przedstawicielami pracowników;
  dostosowanie w 6 miesięcy od wejścia ustawy w życie (art. 4 ustawy)
□ uzgodnienie z zakładową organizacją związkową; gdy jej nie ma albo treści nie uzgodniono
  w ustalonym przez strony terminie, regulamin ustala pracodawca (art. 104² KP); wejście w życie po
  2 tygodniach od podania do wiadomości (art. 104³ KP)
□ ⚡ FORMA SKŁADANIA WNIOSKÓW (po Dz.U. 2026/25): regulamin powinien
  odzwierciedlać, że dla wielu czynności (monitoring — art. 22² §8,
  przejście zakładu — art. 23¹ §3, wnioski o czas wolny/urlop bezpłatny —
  art. 174, 174¹, 237⁴ §3) dopuszczalna jest "postać papierowa lub
  elektroniczna" — UAKTUALNIJ stare regulaminy wymagające wyłącznie formy
  papierowej/pisemnej!

CHECKLIST TREŚCI REGULAMINU WYNAGRADZANIA (art. 77² KP — elementy):
□ warunki wynagradzania za pracę (stawki/tabele, dodatki)
□ inne świadczenia związane z pracą i zasady ich przyznawania
□ ⚠️ NIE MOŻE być mniej korzystny dla pracowników niż KP/ustawy/układy
  zbiorowe (art. 9 §2-3 KP)
□ jeśli pracodawca ≥20 i <50 pracowników wprowadza regulamin "na wniosek
  ZZ" — sprawdź, czy wniosek został złożony i jaka jest procedura
  konsultacji
```

---

## J21.5 REGULAMIN ZFŚS — ⚡ ZMIANA PROCEDURY UZGADNIANIA 2026

```
✅ VER online 2026-06-15: Dz.U. 2026 poz. 25 (ta sama ustawa jak J21.4)
zmienia RÓWNIEŻ ustawę o ZFŚS (t.j. Dz.U. 2024 poz. 288 ze zm. — sprawdź,
czy wydano nowszy t.j. po tej nowelizacji)

OBOWIĄZEK TWORZENIA ZFŚS: pracodawcy ≥50 pracowników w przeliczeniu na
pełne etaty (próg ISTNIEJĄCY już wcześniej, NIE zmieniony przez tę
nowelizację; 20–49 — na wniosek zakładowej organizacji związkowej, art. 3
ust. 1c UZFŚS; jednostki budżetowe i samorządowe zakłady budżetowe — bez względu na liczbę
pracowników, art. 3 ust. 2; progi regulaminu pracy/wynagradzania również nie zmienione —
KOREKTA 2026-12-16: było „który DOPIERO TERAZ zrównano na 50”)

⚡ ZMIANA — REPREZENTACJA ZAŁOGI PRZY UZGADNIANIU REGULAMINU ZFŚS W BRAKU
ZWIĄZKÓW ZAWODOWYCH:
- u pracodawców ≥50 pracowników (oraz 20-49 nieobjętych układem zbiorowym)
  BEZ działającej zakładowej organizacji związkowej — postanowienia
  REGULAMINU WYNAGRADZANIA o WYSOKOŚCI ODPISU na Fundusz lub o JEGO
  NIETWORZENIU WYMAGAJĄ UZGODNIENIA z pracownikami WYBRANYMI PRZEZ ZAŁOGĘ
  do reprezentowania jej interesów (art. 4 ust. 3 UZFŚS); z tymi samymi
  pracownikami uzgadnia się regulamin ZFŚS (art. 8 ust. 2 UZFŚS)
- cel: zwiększenie reprezentacji pracowniczej i ujednolicenie sposobu
  reprezentacji w różnych sprawach prawa pracy (jeden mechanizm
  reprezentacji, nie ad hoc dla każdej sprawy)

CHECKLIST PRZY REDAKCJI/AKTUALIZACJI REGULAMINU ZFŚS:
□ czy w zakładzie działa zakładowa organizacja związkowa? → jeśli TAK,
  uzgodnienie z ZZ (procedura jak dotychczas)
□ jeśli NIE → czy wybrano przedstawicieli załogi do reprezentowania jej
  interesów W SPRAWACH ZFŚS (zgodnie z nowym mechanizmem reprezentacji)?
□ czy postanowienia o wysokości odpisu / nietworzeniu Funduszu zostały
  UZGODNIONE z tymi przedstawicielami (nie tylko "skonsultowane")?
□ kwoty odpisów na ZFŚS — WERYFIKUJ aktualne stawki online (zmieniają się
  rocznie, podstawa = przeciętne wynagrodzenie w gospodarce w roku poprzednim
  lub w jego II półroczu, jeżeli było wyższe — patrz DR-04/mod-ustawa-ZFSS.md)

POWIĄZANIE: DR-04/mod-ustawa-ZFSS.md zawiera już procedurę uzgadniania
po Dz.U. 2026/25 i odsyła tutaj (J21.5); próg 50 pracowników dla obowiązku
tworzenia ZFŚS nie zmienił się.
```

---

## J21.6 INSTRUKCJA KANCELARYJNA / POLITYKA ARCHIWIZACJI I RETENCJI DOKUMENTÓW

```
⛔ KONTEKST PRYWATNOPRAWNY — dla podmiotów PUBLICZNYCH (urzędy, JST) →
DR-16/mod-ustawa-archiwa-dokumentacja.md (ustawa o narodowym zasobie
archiwalnym, instrukcja kancelaryjna i JRWA są dla nich OBLIGATORYJNE wg
rozporządzeń wykonawczych).

DLA PODMIOTÓW PRYWATNYCH: brak jednego całościowego obowiązku "instrukcji
kancelaryjnej", ALE liczne przepisy SEKTOROWE określają OKRESY PRZECHOWYWANIA
konkretnych dokumentów — polityka archiwizacji/retencji SCALA te wymogi
w jeden dokument wewnętrzny + realizuje zasadę ograniczenia przechowywania
(RODO art. 5 ust. 1 lit. e) dla danych osobowych.

PRZYKŁADOWE OKRESY PRZECHOWYWANIA — ✅ KAŻDY WYMAGA WERYFIKACJI ONLINE
(przepisy zmieniają się, podane tu wyłącznie jako KATEGORIE do sprawdzenia,
NIE jako gotowe liczby):
□ dokumentacja pracownicza (akta osobowe, listy płac) — okres wynika z KP
  + ustawy o emeryturach i rentach z FUS (dla celów emerytalnych) —
  WERYFIKUJ aktualny okres (był zmieniany — reforma z 2019 skróciła okres
  dla nowych zatrudnień, ale dla starszych może obowiązywać dłuższy okres)
□ dokumentacja podatkowa (księgi, faktury) — okres wynika z Ordynacji
  podatkowej (przedawnienie zobowiązania podatkowego — WERYFIKUJ aktualny
  termin w DR-06/mod-OP-ordynacja-podatkowa)
□ dokumentacja ZUS (deklaracje, dowody opłacania składek) — WERYFIKUJ w
  ustawie o systemie ubezpieczeń społecznych
□ dokumentacja korporacyjna (umowa spółki, uchwały, protokoły) —
  praktycznie BEZTERMINOWO (dokumenty założycielskie i ich zmiany — J20)
□ dane osobowe klientów (np. dane z formularza kontaktowego, dane z umowy
  po jej zakończeniu) — zasada ograniczenia przechowywania (RODO art. 5
  ust. 1 lit. e): tak długo, jak NIEZBĘDNE do celu, z uwzględnieniem
  przedawnienia roszczeń (KC — ogólny termin przedawnienia, weryfikuj
  DR-02)
□ logi systemów IT / monitoring — WERYFIKUJ regulamin monitoringu (KP art.
  22² — okres przechowywania nagrań monitoringu wizyjnego, weryfikuj
  aktualny termin)

CHECKLIST POLITYKI ARCHIWIZACJI/RETENCJI:
□ kategoryzacja dokumentów (np. wg JRWA jako wzór dobrowolny — Jednolity
  Rzeczowy Wykaz Akt, opcjonalnie adaptowany z sektora publicznego)
□ dla KAŻDEJ kategorii: okres przechowywania + podstawa prawna (WERYFIKUJ
  każdą online — to NAJBARDZIEJ podatny na zmiany element systemu)
□ forma przechowywania (papierowa / elektroniczna / mieszana) — przepisy
  o e-fakturach/KSeF mogą wymuszać formę elektroniczną dla części
  dokumentacji — patrz DR-06
□ procedura BRAKOWANIA (zniszczenia) dokumentów po upływie okresu —
  protokół brakowania, kto zatwierdza
□ procedura archiwizacji elektronicznej — backup, kontrola integralności,
  dostęp
□ POWIĄZANIE Z RODO: dla danych osobowych — czy upływ okresu retencji
  TRIGGERUJE automatyczne usunięcie/anonimizację? Czy proces to
  realizuje (manualnie/automatycznie)?

⚠️ PUŁAPKA: różne kategorie dokumentów mają RÓŻNE okresy przechowywania,
które mogą być ze sobą w KONFLIKCIE z zasadą minimalizacji RODO (np.
dokument zawiera dane osobowe + jest wymagany podatkowo na dłużej niż
"potrzebne" dla celu pierwotnego) — w takim przypadku przechowywanie na
podstawie OBOWIĄZKU PRAWNEGO (art. 6 ust. 1 lit. c RODO) jest ODRĘBNĄ
podstawą od pierwotnego celu zbierania i NIE wymaga zgody/nie podlega
prawu do usunięcia w tym zakresie (art. 17 ust. 3 lit. b RODO).
```

---

## J21.7 INNE REGULAMINY WEWNĘTRZNE (MONITORING, SPRZĘT, BHP)

```
REGULAMIN MONITORINGU (KP art. 22²–22³; cele, zakres i sposób ustala układ zbiorowy,
regulamin pracy albo obwieszczenie — art. 22² § 6):
□ cel monitoringu (bezpieczeństwo pracowników, ochrona mienia, kontrola
  produkcji, zachowanie tajemnicy — katalog z art. 22² §1, weryfikuj)
□ zakres (pomieszczenia/obszar) — WYŁĄCZENIA: pomieszczenia ZZ — bezwzględnie
  (§ 1¹); sanitarne, szatnie, stołówki, palarnie — chyba że niezbędne i bez
  naruszenia godności, a w sanitarnych także uprzednia zgoda ZZ lub
  przedstawicieli pracowników (§ 2)
□ okres przechowywania nagrań: do 3 miesięcy (art. 22² § 3 KP; dłużej, gdy
  nagranie jest lub może być dowodem — § 4)
□ obowiązki informacyjne: pracownicy — nie później niż 2 tygodnie przed uruchomieniem
  (art. 22² § 7); nowy pracownik — przed dopuszczeniem do pracy, w postaci papierowej
  lub elektronicznej (§ 8); oznaczenie terenu — nie później niż dzień przed
  uruchomieniem (§ 9)
□ analogicznie: monitoring poczty elektronicznej/innych narzędzi (art.
  22³) — odrębne wymogi celowości i proporcjonalności

REGULAMIN KORZYSTANIA ZE SPRZĘTU SŁUŻBOWEGO / POCZTY / INTERNETU:
□ dopuszczalny zakres korzystania prywatnego (zakaz całkowity / ograniczony
  / dozwolony)
□ zasady bezpieczeństwa (hasła, VPN, urządzenia mobilne — BYOD jeśli
  dotyczy)
□ konsekwencje naruszenia (odpowiedzialność porządkowa wg art. 108 KP;
  regulamin pracy ma zawierać informację o karach — art. 104¹ § 2 KP)
□ POWIĄZANIE z monitoringiem poczty/Internetu (art. 22³ KP) — regulamin
  powinien być spójny z regulaminem monitoringu

⚠️ JEŚLI PRACODAWCA NIE MA REGULAMINU PRACY (patrz J21.4:
pracodawcy <50 bez wniosku ZZ): kary porządkowe (upomnienie, nagana,
kara pieniężna) stosuje się wprost na podstawie art. 108 KP. Sprawdź, czy
zasady korzystania ze sprzętu należą do ustalonej i znanej pracownikowi
organizacji i porządku pracy (§ 1); kara pieniężna tylko w przypadkach z § 2.
Katalogu kar nie można rozszerzyć umową ani regulaminem.
```

### J21.7a POLITYKA KORZYSTANIA Z AI W ORGANIZACJI (dodane 2026-07-30)

> Odrębna od klauzul kontraktowych AI Act w umowach z dostawcami/wdrażającymi
> (te są w `mod-shared-ai-act.md`) — tu chodzi o WEWNĘTRZNY dokument regulujący,
> jak PRACOWNICY organizacji mogą korzystać z narzędzi AI w codziennej pracy
> (ChatGPT, Copilot, Gemini i inne). Wczytaj gdy: klient wdraża AI w firmie
> i pyta o politykę/regulamin AI dla pracowników, o obowiązek szkolenia z AI,
> lub o oznaczanie treści tworzonych z użyciem AI w komunikacji z klientami.

```
PODSTAWY PRAWNE (Rozporządzenie UE 2024/1689 — AI Act):

Art. 4 AI Act — obowiązek kompetencyjny (AI literacy):
  □ Dotyczy KAŻDEJ firmy korzystającej z AI, niezależnie od poziomu ryzyka
    systemu i wielkości przedsiębiorstwa — brak wyłączeń dla MŚP
  □ Obowiązuje OD 2.02.2025 r. — to już aktualne prawo, nie przyszły wymóg
  □ Obejmuje pracowników ORAZ osoby trzecie działające w imieniu organizacji
    (podwykonawcy, konsultanci)
  □ Standard (brzmienie po zmianie 2026/1744): środki wspierające rozwój
    kompetencji, bez obowiązku zapewnienia określonego poziomu u poszczególnych
    osób; dostosowane do wiedzy
    technicznej, doświadczenia, wykształcenia i kontekstu użycia (np. dyrektor
    finansowy używający AI do prognoz i asystentka piszą maile z AI — różne
    programy szkoleniowe, obie udokumentowane)
  □ Przepis nie narzuca formy środków; dobra praktyka: zamiast jednorazowego
    ogólnego szkolenia podejście systematyczne, ciągłe, z dokumentacją (programy, wskaźniki uczestnictwa,
    wyniki ocen, regularne aktualizacje)

Art. 50 AI Act — obowiązki transparentności (stosowany OD 2.08.2026 r.;
  art. 50 ust. 2 dla systemów sprzed tej daty — od 2.12.2026, art. 111 ust. 4):
  □ Obowiązek informowania o interakcji z AI (chatboty, asystenci głosowi) — adresatem
    jest DOSTAWCA systemu (ust. 1), obowiązki z ust. 3–4 (m.in. deepfake, teksty niżej) ciążą na
    podmiocie stosującym — nie dotyczy, gdy jest to całkowicie oczywiste z kontekstu
  □ Obowiązek ujawniania treści typu deepfake (obrazy/wideo/audio generowane
    lub zmanipulowane przez AI, przypominające realistyczne obiekty/osoby/
    zdarzenia) — WYJĄTEK dla treści fikcyjnych obiektów nieistniejących
    w rzeczywistości (np. smok), ale NIE dla realistycznych wizualizacji
    (np. wizualizacja mieszkania z wygenerowanymi meblami — TO wymaga
    oznaczenia)
  □ Obowiązek oznaczania tekstów publikowanych w celu informowania opinii
    publicznej o sprawach interesu publicznego, WYJĄTEK: treści poddane
    rzeczywistej weryfikacji redakcyjnej z odpowiedzialnością człowieka
  □ Informacja musi być jasna, odróżnialna, przekazana najpóźniej przy
    pierwszej interakcji/ekspozycji — ukrycie na końcu regulaminu może NIE
    spełniać wymogu, jeśli odbiorca styka się z treścią wcześniej
  □ Dotyczy NIE TYLKO systemów wysokiego ryzyka — każdego systemu AI w jednej
    z opisanych sytuacji

TREŚĆ MINIMALNA POLITYKI KORZYSTANIA Z AI (checklist):
□ Rejestr narzędzi AI dopuszczonych do użytku (oficjalne + uwzględnienie
  ryzyka "shadow IT AI" — nieformalnego korzystania z narzędzi poza
  oficjalnym rejestrem)
□ Kategorie danych zakazanych do wprowadzania do narzędzi AI (dane osobowe
  klientów, tajemnica przedsiębiorstwa, dane objęte NDA — powiąż z
  `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-shared-rodo.md` i `analizator-umow-v1/references/poufnosc-nda.md`, Moduł K)
□ Zasady weryfikacji wyników AI przed wykorzystaniem (halucynacje, błędy
  merytoryczne — szczególnie istotne przy tekstach prawnych/finansowych)
□ Obowiązek oznaczania treści tworzonych z istotnym udziałem AI w komunikacji
  zewnętrznej (klienci, media) — zgodnie z art. 50, jeśli dotyczy
  kwalifikowanych kategorii treści (patrz wyżej)
□ Program szkoleniowy (AI literacy, art. 4) dostosowany do stanowisk —
  NIE jednorazowe szkolenie ogólne, tylko systematyczny, udokumentowany
  proces z ewaluacją
□ Procedura zgłaszania incydentów związanych z AI (błędna decyzja wspierana
  przez AI, wyciek danych do narzędzia zewnętrznego, wykryty deepfake)
□ Osoba/funkcja odpowiedzialna za nadzór nad zgodnością z AI Act w organizacji
□ Data wejścia w życie i wersjonowanie (analogicznie jak inne dokumenty
  wewnętrzne tego modułu — patrz J21.8 poniżej)

RÓŻNICA WOBEC KLAUZUL KONTRAKTOWYCH (mod-shared-ai-act.md):
  Ten dokument reguluje relację PRACODAWCA-PRACOWNICY (jak wolno korzystać
  z AI wewnątrz organizacji). mod-shared-ai-act.md reguluje relację
  DOSTAWCA-WDRAŻAJĄCY (klauzule w umowie na konkretny system AI). Firma
  może potrzebować OBU dokumentów jednocześnie — np. wdraża system AI od
  dostawcy (klauzule z mod-shared-ai-act.md) I jednocześnie musi uregulować,
  jak jej pracownicy korzystają z tego i innych narzędzi AI na co dzień
  (polityka z niniejszej sekcji).
```

---

### J21.7b MONITORING PRACOWNIKÓW Z UŻYCIEM AI (nagrania, analiza rozmów, ocena wydajności) (dodane 2026-11-27)

> Atrybucja (Apache 2.0): zakres zagadnień na podstawie commercial-legal-pl v0.8
> (baza-klauzul/22-monitoring-pracownikow), opracowanie własne; brzmienia z ELI
> i z tekstu skonsolidowanego AI Act.
> Wczytaj gdy: pracodawca nagrywa lub analizuje rozmowy, poczte, aktywność albo
> wydajność pracowników narzędziem AI (call center, scoring, transkrypcje,
> „produktywność”). Trzy reżimy naraz: KP, RODO, AI Act.

```
1. KP — PODSTAWA I PROCEDURA ✅ [VER: https://api.sejm.gov.pl/eli/acts/DU/2026/1245/text.pdf, 2026-11-27]
   □ Monitoring obrazu: art. 22² § 1 (katalog celów), § 1¹–§ 2 (wyłączenia: pomieszczenia
     ZZ, sanitarne, szatnie, stołówki, palarnie), § 3 (nagrania do 3 miesięcy), § 4
     (przedłużenie, gdy nagranie jest dowodem w postępowaniu).
   □ Poczta służbowa: art. 22³ § 1–2; INNE FORMY MONITORINGU (w tym nagrywanie i analiza
     rozmów, aktywności w systemach): art. 22³ § 4 — tylko gdy konieczne do celów z § 1
     (organizacja pracy, pełne wykorzystanie czasu pracy, właściwe użytkowanie narzędzi);
     nie może naruszać tajemnicy korespondencji ani dóbr osobistych (§ 2).
   □ Procedura (art. 22³ § 3 → art. 22² § 6–10): cele, zakres i sposób ustala się w układzie
     zbiorowym, regulaminie pracy albo obwieszczeniu; informacja dla pracowników najpóźniej
     2 tygodnie przed uruchomieniem; informacja przed dopuszczeniem do pracy w postaci
     papierowej lub elektronicznej (§ 8, w brzmieniu od 27.01.2026, Dz.U. 2026 poz. 25);
     oznaczenie obszaru najpóźniej dzień wcześniej (§ 9).

2. RODO — ✅ [VER: https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:32016R0679, 2026-11-27]
   □ Art. 22 ust. 1: prawo do niepodlegania decyzji opartej WYŁĄCZNIE na
     zautomatyzowanym przetwarzaniu, w tym profilowaniu, wywołującej skutki prawne lub
     podobnie istotnie wpływającej (decyzja kadrowa, premia, zwolnienie). Wyjątki
     z ust. 2 i środki z ust. 3 (co najmniej interwencja człowieka, własne stanowisko,
     zakwestionowanie decyzji).
   □ Klauzula informacyjna art. 13 (zob. J21.2) — osobny cel: monitoring/analiza AI.
   □ Ocena skutków (art. 35 ust. 1): przed rozpoczęciem przetwarzania, gdy rodzaj
     przetwarzania — w szczególności z użyciem nowych technologii — z dużym
     prawdopodobieństwem powoduje wysokie ryzyko; wymagana w szczególności przy
     systematycznej, kompleksowej ocenie czynników osobowych opartej na zautomatyzowanym
     przetwarzaniu, w tym profilowaniu, będącej podstawą decyzji o skutkach prawnych lub
     podobnie znaczących (ust. 3 lit. a). Konsultacja z IOD, jeśli wyznaczony (ust. 2).

3. AI ACT — ✅ [VER: https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:02024R1689-20260727, 2026-11-27]
   ⛔ ZAKAZ od 2.02.2025 (art. 5 ust. 1 lit. f): system AI do wyciągania wniosków na temat
     emocji osoby fizycznej w miejscu pracy — wyjątek tylko ze względów medycznych lub
     bezpieczeństwa. Sprawdź analizę głosu, tonu i mimiki (def. art. 3 pkt 39: dane biometryczne).
   □ Zał. III pkt 4 lit. b: system AI do „monitorowania lub oceny wydajności i zachowania
     osób pozostających w takich stosunkach” (oraz decyzje o warunkach pracy, awansie,
     rozwiązaniu, przydziale zadań) = system WYSOKIEGO RYZYKA.
   □ Art. 6 ust. 3: system z zał. III, który PROFILUJE osoby fizyczne, jest zawsze
     systemem wysokiego ryzyka (bez odstępstwa).
   □ Art. 26 ust. 7: pracodawca jako podmiot stosujący informuje przedstawicieli
     pracowników i pracowników przed oddaniem systemu do użytku w miejscu pracy.
   ⏳ Obowiązki z rozdz. III (m.in. art. 26) dla zał. III stosuje się od 02.12.2027
     (art. 113 lit. c pkt i po zmianie 2026/1744). KP i RODO obowiązują JUŻ.

KLAUZULA DO REGULAMINU (szkic, uzupełnij ⬛):
  § ⬛. 1. Pracodawca stosuje [system ⬛] do [cel z art. 22³ § 1 KP ⬛] w zakresie [⬛].
  2. Wynik analizy systemu nie jest wyłączną ani automatycznie rozstrzygającą podstawą
     decyzji dotyczącej pracownika; decyzję podejmuje [osoba ⬛] po własnej ocenie,
     a pracownik może przedstawić stanowisko i zakwestionować decyzję.
  3. Nagrania i wyniki analizy przechowuje się przez [⬛, nie dłużej niż wynika z KP/celu].
  4. System nie obejmuje [pomieszczeń i treści wyłączonych ⬛] ani korespondencji prywatnej.
  5. O wprowadzeniu systemu pracodawca informuje pracowników na co najmniej 2 tygodnie
     przed uruchomieniem, a nowego pracownika przed dopuszczeniem do pracy.

CHECKLIST: □ cel z art. 22³ § 1 i konieczność · □ regulamin/układ/obwieszczenie ·
  □ terminy informacji (2 tyg., przed dopuszczeniem) · □ klauzula art. 13 RODO ·
  □ brak decyzji wyłącznie automatycznej (art. 22 RODO) · □ ocena skutków ·
  □ klasyfikacja AI Act (zał. III pkt 4 lit. b, profilowanie) i plan na 02.12.2027 ·
  □ informacja z art. 26 ust. 7 AI Act · □ umowa z dostawcą (mod-shared-ai-act AI.4.5).
```

## J21.8 MASTER CHECKLISTA — UZUPEŁNIENIE DLA DOKUMENTÓW RODO/ARCHIWIZACJI/REGULAMINÓW

```
Oprócz MASTER CHECKLISTY z prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J0-routing.md, dla dokumentów tego modułu
sprawdź DODATKOWO:

□ AUDYT PRZED REDAKCJĄ: czy dokument (polityka prywatności, RCP, regulamin)
  odpowiada RZECZYWISTYM procesom organizacji, nie jest "kopiuj-wklej"?
□ PRÓG ZATRUDNIENIA: czy sprawdzono AKTUALNY stan zatrudnienia względem
  progów (50 / 20–49 na wniosek ZZ — regulamin pracy/wynagradzania/ZFŚS,
  bez zmian w Dz.U. 2026/25 — KOREKTA 2026-12-16; 250, a od 18.01.2027
  1000 — wyjątek od RCP wg art. 30 ust. 5 RODO, z zastrzeżeniami)?
□ SPÓJNOŚĆ MIĘDZY DOKUMENTAMI: polityka prywatności ↔ RCP (te same procesy,
  te same okresy retencji) ↔ polityka retencji ↔ regulamin pracy
  (monitoring, kary porządkowe)?
□ FORMA: po Dz.U. 2026/25 wiele czynności KP dopuszcza "postać papierową
  LUB elektroniczną" — czy stare regulaminy/dokumenty wymagające wyłącznie
  formy papierowej zostały zaktualizowane?
□ PROCEDURA WPROWADZENIA/ZMIANY: czy zachowano wymaganą procedurę (np.
  uzgodnienie z ZZ/przedstawicielami załogi dla regulaminu ZFŚS po
  Dz.U. 2026/25; ogłoszenie regulaminu pracy pracownikom — art. 104³ KP,
  weryfikuj)?
□ DATY: każdy dokument powinien mieć datę wejścia w życie i historię zmian
  (wersjonowanie) — istotne dla wykazania rozliczalności RODO i dla
  pracowników (od kiedy ich obowiązuje nowa wersja)
```

---

## ŁĄCZ Z

| Sytuacja | Skill / Moduł |
|---|---|
| Spór/naruszenie RODO, odszkodowanie, kara UODO | DR-11/`mod-RODO-GDPR-2016-679.md`, `mod-RODO-szczegolowy.md` |
| Klauzule RODO/DPA w umowie z kontrahentem | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-shared-rodo.md` |
| Klauzule AI Act w umowie z dostawcą/wdrażającym systemu AI (odrębne od wewnętrznej polityki AI z J21.7a) | `mod-shared-ai-act.md` |
| Regulaminy organów korporacyjnych (zarząd/RN/walne) | `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-FA-founders-dokumenty-zalozycielskie.md` (J20) |
| Archiwizacja/dostęp do akt — sektor publiczny, spór | DR-16/`mod-ustawa-archiwa-dokumentacja.md` |
| Okresy przechowywania dokumentacji podatkowej | DR-06/`mod-OP-ordynacja-podatkowa.md` |
| ZFŚS — odpisy, świadczenia | DR-04/`mod-ustawa-ZFSS.md` |
| Cyberbezpieczeństwo, monitoring, art. 267 KK | DR-03/`mod-KK-cyberprzestepstwa-szczegolowy.md`, DR-11 |
| Zwolnienia grupowe (próg 20 — odrębny od progu regulaminu) | DR-04/`mod-ustawa-zwolnienia-grupowe.md` |
| Spór pracowniczy — pismo procesowe | `pisma-procesowe-v3` |

---

## WERYFIKACJA ONLINE

```
web_search: "Dz.U. 2026 poz. 25 Kodeks pracy zakładowy fundusz świadczeń socjalnych tekst"
web_search: "art 104 Kodeks pracy regulamin pracy 50 pracowników 2026 aktualne brzmienie"
web_search: "art 30 ust 5 RODO rejestr czynności przetwarzania wyjątek 1000 osób 2026/2835 wytyczne UODO EROD"
web_search: "art 37 RODO obowiązek wyznaczenia IOD kryteria duża skala wytyczne EDPB"
web_search: "okres przechowywania dokumentacji pracowniczej 2026 aktualny termin"
web_search: "monitoring pracownika art 22(2) KP okres przechowywania nagrań aktualny"
web_search: "regulamin ZFŚS uzgodnienie przedstawiciele załogi 2026 Dz.U. poz. 25"
```

---
*MODUŁ J21 / analizator-umow-v1 · utworzony 2026-06-15*
*⚡ Sekcje J21.4 i J21.5 dotyczą zmian Dz.U. 2026 poz. 25 (w życie
27.01.2026 wg ELI; KOREKTA 2026-12-16: było „26/27.01.2026”) — numerację
artykułów ZAWSZE weryfikuj w ELI (RZĄD 1) przed cytowaniem.*
*Prawo weryfikuj ZAWSZE w ELI (RZĄD 1)/EUR-LEX/UODO.*
