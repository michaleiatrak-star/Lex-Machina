# Analizator umów — przepisy prawa polskiego (plik zbiorczy A)

*Plik zbiorczy pakietu PL dla `analizator-umow-v1` (migracja jurysdykcji E4, 2026-12-16): sekcja na plik źródłowy; klucze
JUR grupy umów w `prawo-polskie-v2/JURYSDYKCJA.md` wskazują ten plik i nazwę sekcji. Czytaj tylko sekcję wskazaną w odesłaniu.*

## mod-J6-it-konsorcjum.md — prawo autorskie do programów i umowy IT

*Moduł `JUR:umowy-j6-it-przepisy` — wydzielone 2026-12-16 z `analizator-umow-v1/references/mod-J6-it-konsorcjum.md` (metoda zostaje w narzędziu).
Stan ELI 2026-12-16: PrAut t.j. Dz.U. 2025 poz. 24 (zm. po t.j.: 2026/1296 — art. 22¹; 2026/1477 — art. 35¹, 127² — nie obejmują art. 1, 41–77²);
KC t.j. Dz.U. 2026 poz. 795 (przyszłe ujęte w t.j.: 2026/507 [OD 2028-11-01: 2026/507] — art. 860 § 3–4 (dodane)) (brak zmian po t.j.); u.z.n.k. t.j. Dz.U. 2026 poz. 85 (brak zmian po t.j.).*

### J6.1 Podstawy prawne

```
Weryfikuj aktualne brzmienie:
  Prawo autorskie: ustawa z 4.02.1994 o prawie autorskim i prawach pokrewnych,
    t.j. Dz.U. 2025 poz. 24 (zm. 2026 poz. 1296, 1477)
    → art. 1 (co jest utworem IT), art. 41–65 (prawa majątkowe, pola eksploatacji)
    → art. 53 (forma pisemna przeniesienia praw), art. 67 ust. 5 (forma pisemna licencji wyłącznej)
    → art. 74–77² (szczególna ochrona programów komputerowych)
  KC (t.j. Dz.U. 2026 poz. 795): art. 627–646 (umowa o dzieło — software development)
      art. 734–751 (umowa zlecenia — wsparcie, maintenance; art. 750 — usługi)
  Ustawa o zwalczaniu nieuczciwej konkurencji: t.j. Dz.U. 2026 poz. 85
    → art. 11 (tajemnica przedsiębiorstwa)
```

### SD-1 — przeniesienie praw do oprogramowania

```
PRAWO (art. 41 ust. 2 PrAut): umowa o przeniesienie praw autorskich lub licencja
  obejmuje tylko pola eksploatacji wyraźnie w niej wymienione. Brak pola = brak
  skutecznego nabycia/licencji w tym zakresie; przeniesienie praw wymaga formy
  pisemnej pod rygorem nieważności (art. 53 PrAut), licencja wyłączna — także
  (art. 67 ust. 5 PrAut).

POLA EKSPLOATACJI (art. 50 PrAut — katalog przykładowy):
  □ Utrwalanie i zwielokrotnianie (wytwarzanie egzemplarzy)
  □ Obrót oryginałem lub egzemplarzami (wprowadzanie do obrotu, użyczenie, najem)
  □ Rozpowszechnianie w inny sposób (publiczne udostępnienie, internet)
  □ Modyfikacja i tworzenie opracowań (prawo zależne — art. 46)
  □ Dla programu: zwielokrotnianie, tłumaczenie, przystosowanie, zmiany układu
    i rozpowszechnianie (w tym użyczenie i najem) — formułuj zgodnie z art. 74 ust. 4 PrAut
  UWAGA: kopie zapasowe, obserwowanie/testowanie i dekompilacja w celu
  interoperacyjności to ustawowe wyjątki z art. 75 ust. 2 PrAut (postanowienia
  sprzeczne z art. 75 ust. 2 i 3 są nieważne — art. 76), nie „pola eksploatacji”.
  (KOREKTA 2026-12-16: kopia zapasowa to art. 75 ust. 2 pkt 1, nie art. 75 ust. 1;
  t.j. Dz.U. 2025 poz. 24)

SD-1b — wynagrodzenie za przeniesienie praw do programu:
  Do programów komputerowych NIE stosuje się art. 43 i 44 PrAut (art. 77 ust. 1);
  stosuje się art. 45 — jeżeli umowa nie stanowi inaczej, twórcy przysługuje
  odrębne wynagrodzenie za korzystanie na każdym odrębnym polu eksploatacji.
  → Ryzyko: roszczenie o odrębne wynagrodzenie za poszczególne pola — zastrzeż,
    że wynagrodzenie łączne obejmuje wszystkie pola.
  (KOREKTA 2026-12-16: było „art. 43 PrAut: twórcy należy się wynagrodzenie
  odpowiednie” — art. 43 wyłączony dla programów przez art. 77 ust. 1;
  t.j. Dz.U. 2025 poz. 24)

SD-1c — utwory przyszłe (art. 41 ust. 3 PrAut):
  Nieważna jest umowa w części dotyczącej wszystkich utworów lub wszystkich utworów
  określonego rodzaju tego samego twórcy mających powstać w przyszłości.
  → UMOWA RAMOWA: ogranicz przedmiot do utworów oznaczonych umową ("oprogramowanie
    tworzone na zlecenie Zamawiającego w ramach niniejszej Umowy, opisane w zamówieniach");
    samo wskazanie typu lub rodzaju przyszłych utworów nie wystarcza.
  → ZAKAZ: "wszystkie przyszłe dzieła twórcy bez ograniczeń" oraz "wszystkie przyszłe
    programy twórcy" (wszystkie utwory określonego rodzaju) — nieważne.

Program stworzony przez pracownika w wyniku wykonywania obowiązków — prawa
majątkowe przysługują pracodawcy, o ile umowa nie stanowi inaczej (art. 74 ust. 3).
```

### Korekta umowy IT w interesie zamawiającego

Odczyt z t.j. ELI 2026-12-27: PrAut Dz.U. 2025 poz. 24 (zmiany po t.j.: 2026/1296 i 2026/1477 nie dotyczą tych artykułów), KC Dz.U. 2026 poz. 795.

- **Milczenie przy odbiorze** — art. 55 ust. 4 PrAut: brak zawiadomienia twórcy o przyjęciu, nieprzyjęciu lub uzależnieniu
  przyjęcia od zmian w 6 miesięcy od dostarczenia utworu = przyjęcie bez zastrzeżeń; „Strony mogą określić inny termin”.
  Z chwilą przyjęcia wygasają roszczenia z tytułu usterek z art. 55 ust. 1 (ust. 3), dlatego gwarancję umowną zapisz osobno.
  Art. 77 PrAut nie wyłącza art. 55 dla programów komputerowych.
- **Wypowiedzenie licencji** — art. 68 ust. 1 PrAut: licencję na czas nieoznaczony twórca może wypowiedzieć, „jeżeli umowa nie stanowi
  inaczej”; licencja udzielona na okres dłuższy niż 5 lat po ich upływie jest na czas nieoznaczony (ust. 2). Skuteczność całkowitego
  zakazu wypowiedzenia opisz w wykazie jako sporną i dodaj długi termin wypowiedzenia jako zapis zapasowy.
- **Chwila przejścia praw** — art. 64 PrAut: przyjęcie utworu, chyba że umowa stanowi inaczej; dla poprawek po odbiorze końcowym
  wpisz osobną chwilę (np. dostarczenie). Forma pisemna pod rygorem nieważności — art. 53.
- **Przedawnienie** — art. 646 KC (umowa o dzieło): 2 lata od oddania dzieła, a gdy go nie oddano, od dnia, w którym miało być oddane;
  dotyczy roszczeń obu stron. Przy umowie o usługi sprawdź art. 750 i 751 KC.
- **Zakaz przelewu** — art. 509 § 1 KC (zastrzeżenie umowne). Wobec nabywcy działa, gdy pismo stwierdzające wierzytelność zawiera
  wzmiankę o zakazie albo nabywca o nim wiedział (art. 514 KC).

### Stopka — podstawa prawna J6

```
Prawo autorskie — t.j. Dz.U. 2025 poz. 24 (obwieszczenie z 6.12.2024; zm. 2026 poz. 1296, 1477)
KC art. 627–646 (o dzieło), art. 750 (usługi) — t.j. Dz.U. 2026 poz. 795 · RODO art. 28 (DPA)
```

## mod-J3-dystrybucja.md — franczyza i umowa agencyjna

*Moduł `JUR:umowy-j3-agencja-franczyza` — wydzielone 2026-12-16 z `analizator-umow-v1/references/mod-J3-dystrybucja.md` (metoda zostaje w narzędziu).
Stan ELI 2026-12-16: KC t.j. Dz.U. 2026 poz. 795 (brak zmian po t.j.); brzmienie art. 353¹, 758–764⁹ odczytane z text.pdf t.j.*

### J.5 Franczyza — podstawa

```
Podstawa: KC art. 353¹ (swoboda umów; umowa nienazwana)
UWAGA: Brak osobnej regulacji franczyzy w prawie polskim.
  Stosuje się KC oraz przepisy szczególne zależnie od modelu (konsument, konkurencja,
  dane, własność intelektualna). Kodeksy branżowe traktuj wyłącznie jako standard
  kontraktowy/etyczny, nie jako źródło powszechnie obowiązującego prawa.
```

### J.6 Umowa agencyjna — przepisy

```
Podstawa: KC art. 758–764⁹ (t.j. Dz.U. 2026 poz. 795).
SZCZEGÓLNA UWAGA: przepisy o umowie agencyjnej zawierają liczne normy bezwzględnie
wiążące — strony nie mogą ich wyłączyć ani ograniczyć na niekorzyść agenta. Do czasu rozwiązania umowy strony nie mogą umówić się
na niekorzyść agenta odmiennie od art. 764³ i 764⁴ (art. 764⁵); wypowiedzenie
— minimalne terminy z art. 764¹;
zakaz konkurencji — art. 764⁶ (max 2 lata od rozwiązania; forma pisemna pod rygorem nieważności;
ważny tylko, gdy dotyczy grupy klientów lub obszaru objętych działalnością agenta oraz rodzaju towarów
lub usług z umowy — § 1; dający zlecenie płaci odpowiednią sumę za czas ograniczenia, chyba że umowa
stanowi inaczej albo rozwiązano ją z przyczyn, za które odpowiada agent — § 3).

AG-1 — Świadczenie wyrównawcze (art. 764³–764⁵ KC):
  Art. 764³ § 1 — po rozwiązaniu umowy agent może żądać świadczenia wyrównawczego, jeżeli:
    (1) pozyskał nowych klientów lub doprowadził do istotnego wzrostu obrotów
        z dotychczasowymi klientami,
    (2) dający zlecenie czerpie nadal znaczne korzyści z umów z tymi klientami,
    (3) przemawiają za tym względy słuszności.
  § 2 — górna granica: wynagrodzenie agenta za jeden rok (średnia z ostatnich 5 lat
        albo z całego okresu umowy, gdy krótszy).
  § 5 — roszczenie wymaga zgłoszenia żądania przed upływem roku od rozwiązania umowy.
  Art. 764⁴ — świadczenie NIE przysługuje, jeżeli:
    → dający zlecenie wypowiedział umowę na skutek okoliczności, za które odpowiada agent,
      usprawiedliwiających wypowiedzenie bez zachowania terminów (także gdy termin zachował);
    → agent sam wypowiedział umowę (wyjątek: okoliczności, za które odpowiada dający
      zlecenie, albo wiek, ułomność lub choroba agenta, gdy względy słuszności nie pozwalają
      domagać się dalszego wykonywania czynności);
    → agent ZA ZGODĄ dającego zlecenie przeniósł prawa i obowiązki z umowy na inną osobę.
  Art. 764⁵ — zrzeczenie/ograniczenie PRZED rozwiązaniem umowy jest nieskuteczne
    (postanowienia odbiegające na niekorzyść agenta od art. 764³ i 764⁴);
    po rozwiązaniu — dopuszczalne.
  (KOREKTA 2026-12-16: było „art. 764³ § 4 — agent traci prawo” (to art. 764⁴;
  § 4 art. 764³ dotyczy spadkobierców), „przeniósł prawa BEZ zgody” (art. 764⁴ pkt 3:
  ZA ZGODĄ) oraz „art. 764⁹: zrzeczenie przed rozwiązaniem bezskuteczne” (to art. 764⁵;
  art. 764⁹ dotyczy umowy zawartej z agentem przez osobę niebędącą przedsiębiorcą
  i wyłącza art. 761–761², 761⁵ i 764³–764⁸, w tym świadczenie wyrównawcze);
  dodano § 2 i § 5; KC t.j. 2026/795)

AG-2 — Del credere (art. 761⁷ KC):
  § 1 — w umowie zawartej w formie pisemnej można zastrzec, że agent za ODRĘBNYM
  wynagrodzeniem (prowizja del credere), w uzgodnionym zakresie, odpowiada za wykonanie
  zobowiązania przez klienta; bez formy pisemnej — umowa bez tego zastrzeżenia.
  § 2 — odpowiedzialność tylko co do oznaczonej umowy lub umów z oznaczonym klientem,
  przy których agent pośredniczył albo które zawarł.
  → Zastrzeżenie del credere bez odrębnego wynagrodzenia lub obejmujące wszystkich
    klientów ogólnie — sprzeczne z art. 761⁷.
```

## mod-shared-economic.md — kara umowna, odsetki, wyłączenie odpowiedzialności

*Moduł `JUR:umowy-economic-kary-odsetki` — wydzielone 2026-12-16 z `analizator-umow-v1/references/mod-shared-economic.md` (metoda zostaje w narzędziu).
Stan ELI 2026-12-16: KC t.j. Dz.U. 2026 poz. 795 (brak zmian po t.j.); brzmienie art. 359, 473, 481, 483, 484 odczytane z text.pdf t.j.
Stopę referencyjną NBP i wysokość odsetek ustawowych (obwieszczenie MS, M.P.) sprawdzaj w dniu analizy.*

### OEK.3a Zastrzeżenia bezwzględnie obowiązujące (kara umowna)

```
1. Prawo do miarkowania (art. 484 § 2 KC) jest NIEZRZEKALNE. Dłużnik może żądać
   zmniejszenia kary przy jednej z dwóch rozłącznych przesłanek: (a) zobowiązanie
   wykonane w znacznej części, (b) kara rażąco wygórowana. Zapis o zrzeczeniu się
   tego prawa jest bezskuteczny — nie sugerować go jako zabezpieczenia.

2. Kara za zobowiązanie PIENIĘŻNE jest nieważna: art. 483 § 1 KC dopuszcza karę
   umowną wyłącznie dla zobowiązania niepieniężnego. Kara za opóźnienie w ZAPŁACIE
   — cała klauzula nieważna niezależnie od wysokości; zabezpieczeniem są odsetki
   (art. 481 KC).

3. Brak zastrzeżenia odszkodowania uzupełniającego (art. 484 § 1 zd. 2 KC):
   żądanie odszkodowania przenoszącego wysokość kary nie jest dopuszczalne, chyba
   że strony inaczej postanowiły — kara stanowi wtedy CAŁOŚĆ odszkodowania.
   Kara należy się w zastrzeżonej wysokości bez względu na wysokość szkody
   (art. 484 § 1 zd. 1).
```

### OEK.4 Odsetki

```
ODSETKI USTAWOWE (kapitałowe, art. 359 § 2 KC): stopa referencyjna NBP + 3,5 p.p.
ODSETKI USTAWOWE ZA OPÓŹNIENIE (art. 481 § 2 KC): stopa referencyjna NBP + 5,5 p.p.
TRANSAKCJE HANDLOWE (B2B i podmioty publiczne; ustawa z 8.03.2013, t.j. Dz.U. 2023 poz. 1790):
  art. 481 § 2 KC nie stosuje się (art. 4a); odsetki ustawowe za opóźnienie w transakcjach
  handlowych = stopa referencyjna NBP + 10 p.p. (dłużnik: publiczny podmiot leczniczy + 8 p.p. — art. 4 pkt 3)
MAKSYMALNE:
  → odsetki z czynności prawnej (kapitałowe): 2× odsetki ustawowe (art. 359 § 2¹)
  → odsetki za opóźnienie: 2× odsetki ustawowe za opóźnienie (art. 481 § 2¹)
  Przekroczenie → należą się odsetki maksymalne (art. 359 § 2², art. 481 § 2²) —
  nie zero; postanowienia nie mogą wyłączyć tych przepisów, także przy wyborze
  prawa obcego (art. 359 § 2³, art. 481 § 2³).
  (KOREKTA 2026-12-16: było „Maksymalne odsetki umowne: 2× ustawowe za opóźnienie
  (art. 481 § 2¹ KC)” — art. 481 § 2¹ dotyczy tylko odsetek za opóźnienie; limit
  odsetek kapitałowych to art. 359 § 2¹; usunięto nieaktualne „2024/2025”; KC t.j. 2026/795)
Wysokość odsetek ogłasza Minister Sprawiedliwości w M.P. (art. 359 § 4, art. 481 § 2⁴)
  → weryfikuj obwieszczenie aktualne na dzień analizy (RZĄD 1).
```

### OEK.5a Wyjątek winy umyślnej

```
Art. 473 § 2 KC: nieważne jest zastrzeżenie, iż dłużnik nie będzie odpowiedzialny
za szkodę, którą może wyrządzić wierzycielowi umyślnie — niezależnie od tego, czy
strony to zapisały. Brak tego wyjątku w treści limitu odpowiedzialności nie unieważnia
całej klauzuli, ale wprowadza niejasność rozstrzyganą na korzyść wyjątku ustawowego.
Zakres szkody bez wyłączenia umownego: strata i utracone korzyści (art. 361 § 2 KC).
```

## boilerplate-strukturalne.md — doręczenia oświadczeń i cesja

*Moduł `JUR:umowy-boilerplate-doreczenia-cesja` — wydzielone 2026-12-16 z `analizator-umow-v1/references/generator/boilerplate-strukturalne.md` (metoda zostaje w narzędziu).
Stan ELI 2026-12-16: KC t.j. Dz.U. 2026 poz. 795 (brak zmian po t.j.); brzmienie art. 61, 509, 511, 512, 516 odczytane z text.pdf t.j.*

### B.4 pkt 7 — chwila złożenia oświadczenia (art. 61 KC)

```
Bez ust. 3 klauzuli doręczeń (fikcja doręczenia na ostatni adres) dwa pierwsze
ustępy są „bezzębne”:
  art. 61 § 1 KC — oświadczenie jest złożone z chwilą, gdy doszło do adresata
    w taki sposób, że MÓGŁ zapoznać się z jego treścią;
  art. 61 § 2 KC — postać elektroniczna: z chwilą wprowadzenia do środka komunikacji
    elektronicznej w taki sposób, by adresat mógł zapoznać się z treścią.
[VER: https://api.sejm.gov.pl/eli/acts/DU/2026/795/text.pdf, 2026-11-27; ponownie 2026-12-16]
E-mail bez kwalifikowanego podpisu elektronicznego to postać dokumentowa, nie pisemna.
```

### B.6 — cesja wierzytelności (art. 509–518 KC)

```
- Przelew bez zgody dłużnika, chyba że sprzeciwia się to ustawie, zastrzeżeniu
  umownemu (pactum de non cedendo) albo właściwości zobowiązania (art. 509 § 1);
  przy wierzytelności stwierdzonej pismem zastrzeżenie działa wobec nabywcy tylko, gdy pismo
  zawiera o nim wzmiankę albo nabywca o nim wiedział (art. 514);
  z wierzytelnością przechodzą prawa związane, w tym roszczenie o zaległe odsetki (§ 2).
- Zbywca odpowiada za istnienie wierzytelności (nomen); za wypłacalność dłużnika
  w chwili przelewu — tylko o ile tę odpowiedzialność przyjął (art. 516).
- Wierzytelność stwierdzona pismem → przelew również powinien być stwierdzony
  pismem (art. 511).
- Do zawiadomienia dłużnika świadczenie do rąk zbywcy ma skutek wobec nabywcy,
  chyba że dłużnik wiedział o przelewie (art. 512) — zawiadomienie nie jest
  przesłanką skuteczności cesji między stronami.
```

## doktryna-uzupelnienie.md — wizerunek, regulamin usług elektronicznych

*Moduł `JUR:umowy-doktryna-wizerunek-regulamin` — wydzielone 2026-12-16 z `analizator-umow-v1/references/generator/doktryna-uzupelnienie.md` (metoda zostaje w narzędziu).
Stan ELI 2026-12-16: PrAut t.j. Dz.U. 2025 poz. 24 (zm. 2026/1296, 1477 — nie obejmują art. 41, 81); KC t.j. Dz.U. 2026 poz. 795 (brak zmian po t.j.);
u.ś.u.d.e. t.j. Dz.U. 2024 poz. 1513, zm. Dz.U. 2026 poz. 1296 (w życie po 30 dniach od ogłoszenia 6.10.2026: zmiana art. 1–3, uchylenie rozdz. 3,
nowe rozdz. 3a i 4a–4f — wykonanie DSA; art. 8 bez zmian).*

### D.1 — przeniesienie praw a komponent copyleft

```
Pełne przeniesienie praw majątkowych (art. 41 ust. 1 pkt 1 PrAut) do Utworu
z komponentem copyleft jest niewykonalne w części tego komponentu — Wykonawca
nie może przenieść więcej praw, niż sam nabył od licencjodawcy OSS.
```

### D.2 — wizerunek (art. 81 PrAut, art. 23 KC)

```
Ochrona wizerunku (art. 81 PrAut) to dobro osobiste (art. 23 KC), niezależne od
praw autorskich do utworu (zdjęcia, nagrania).
- Rozpowszechnianie wizerunku wymaga zezwolenia osoby przedstawionej (art. 81 ust. 1
  zd. 1); ustawa nie wymaga formy szczególnej.
- Wyjątki ustawowe (art. 81 ust. 2): (1) osoba powszechnie znana — wizerunek wykonany
  w związku z pełnieniem funkcji publicznych (politycznych, społecznych, zawodowych);
  (2) osoba stanowiąca jedynie szczegół całości (zgromadzenie, krajobraz, publiczna
  impreza) — wąska wykładnia w orzecznictwie.
- Zapłata za pozowanie (art. 81 ust. 1 zd. 2): w braku wyraźnego zastrzeżenia
  zezwolenie nie jest wymagane, jeżeli osoba otrzymała umówioną zapłatę za pozowanie.
```

### D.3 — regulamin usług drogą elektroniczną (art. 8 u.ś.u.d.e.) a DSA

```
DSA (rozporządzenie (UE) 2022/2065) rozszerza — nie zastępuje — obowiązki
regulaminowe z art. 8 u.ś.u.d.e.: usługodawca określa regulamin i udostępnia go
nieodpłatnie przed zawarciem umowy (ust. 1); postanowienia nieudostępnione nie
wiążą usługobiorcy (ust. 2); minimalna treść regulaminu — ust. 3 (rodzaje i zakres
usług, warunki świadczenia, w tym wymagania techniczne i zakaz treści bezprawnych,
warunki zawierania i rozwiązywania umów, tryb reklamacyjny).
Od nowelizacji Dz.U. 2026 poz. 1296 u.ś.u.d.e. reguluje też krajowe wykonanie DSA
(koordynator do spraw usług cyfrowych, tryb postępowania, kary — rozdz. 4a–4f).
```

## mod-shared-esg.md — antykorupcja i transpozycja ESG w Polsce

*Moduł `JUR:umowy-esg-antykorupcja` — wydzielone 2026-12-16 z `analizator-umow-v1/references/mod-shared-esg.md` (metoda zostaje w narzędziu).
Stan ELI 2026-12-16: KK t.j. Dz.U. 2026 poz. 1342 (zm. po t.j.: 2026/1466 — art. 42 i 84, nie obejmuje art. 228–230a, 296a);
ustawa o CBA t.j. Dz.U. 2025 poz. 712 (zm. 2025/718, 2026/1123, 2026/1281 — powołana bez jednostek); CSRD — ustawa z 6.12.2024
(Dz.U. 2024 poz. 1863) i ustawa z 9.07.2025 (Dz.U. 2025 poz. 1020); wyszukiwanie ELI 2026-12-16: brak ustawy transponującej CSDDD.*

### ESG.1 — transpozycja w Polsce

```
CSRD (dyrektywa 2022/2464): transponowana ustawą z 6.12.2024 o zmianie ustawy
  o rachunkowości, ustawy o biegłych rewidentach… (Dz.U. 2024 poz. 1863),
  zmienioną ustawą z 9.07.2025 (Dz.U. 2025 poz. 1020); ustawa o rachunkowości
  t.j. Dz.U. 2026 poz. 522 (zm. po t.j.).
  [OD 2027-01-01: 2026/1790] KLAUZULE ESG WOBEC DOSTAWCY (rok obrotowy po 31.12.2026): jednostka
  sprawozdająca nie może wymagać w umowie od dostawcy do 1000 osób (jednostka chroniona, art. 63p
  pkt 6) informacji na potrzeby sprawozdawczości ZR ponad dobrowolne standardy — takie postanowienie jest
  niewiążące, reszta umowy zostaje; dostawca ma prawo odmowy i musi być o nim pouczony (art. 63r
  ust. 5a–5c, 63x ust. 5a–5c). Nie dotyczy informacji na inne cele, np. należytej staranności (ust. 5f).
CSDDD (dyrektywa 2024/1760): na 2026-12-16 brak w ELI ustawy transponującej —
  sprawdź aktualny status przed cytowaniem w konkretnej sprawie.
  (KOREKTA 2026-12-16: źródło podawało „projekty ustaw ESG (w toku)” łącznie dla
  CSDDD i CSRD — CSRD jest już transponowana; ELI DU/2024/1863)
```

### ESG-4 — antykorupcja (prawo polskie)

```
→ Ustawa z 9.06.2006 o Centralnym Biurze Antykorupcyjnym — t.j. Dz.U. 2025 poz. 712
→ Kodeks karny (t.j. Dz.U. 2026 poz. 1342):
  art. 228–230a — łapownictwo bierne/czynne i płatna protekcja (osoba pełniąca
    funkcję publiczną); art. 229 — udzielenie lub obietnica korzyści osobie pełniącej
    funkcję publiczną;
  art. 296a — korupcja w sektorze prywatnym (osoba pełniąca funkcję kierowniczą
    w jednostce prowadzącej działalność gospodarczą lub pozostająca z nią w stosunku
    pracy, zlecenia lub dzieła; § 2 — strona czynna).
  Klauzula o korzyściach dla pracowników kontrahenta prywatnego → art. 296a,
  dla osób pełniących funkcję publiczną → art. 229.
  (KOREKTA 2026-12-16: wzór klauzuli powoływał wyłącznie art. 229 KK także dla
  pracowników Zamawiającego-przedsiębiorcy; KK t.j. 2026/1342)
```
