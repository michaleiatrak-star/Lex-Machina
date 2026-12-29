# Prawo polskie dla bramek walidacji shared — status aktów i wymogi formalne KPC

*Moduł pakietu PL dla `shared` (migracja jurysdykcji E4, 2026-12-16, grupa shared-walidacja): jeden plik, sekcja na plik
źródłowy; klucze `shared-status-aktow` i `shared-walidacja-wymogi-kpc` (prefiks klucza JUR) wskazują ten plik i nazwę sekcji.
Czytaj tylko sekcję, do której odsyła bramka. Terminy zaskarżenia nie są tu powtarzane — są w `JUR:terminy-procesowe`.
Brzmienie cytuj z ELI, nie z modułu.*

*Stan ELI 2026-12-16: KPC t.j. Dz.U. 2026 poz. 468 (zm. po t.j.: 2026/473 — art. 461 § 1¹–1², § 2³–2⁴; 2026/830 — art. 4¹; 2026/1003, 2026/1046 — art. 461 § 1¹; 2026/1296 — art. 17 pkt 4⁶; 2026/1608 [OD 2027-01-03: 2026/1608] — art. 477¹⁴; żadna nie obejmuje art. 16, 17 pkt 4, 19–24, 27, 126, 128, 130, 130², 203, 205³, 205¹², 235¹, 235², 369, 458⁵, 461 § 1); KPK t.j. Dz.U. 2026 poz. 490 (zm. po t.j.: 2026/421 — art. 213, 332; 2026/638, 2026/760, 2026/882, 2026/901, 2026/1600 od 2026-12-18, 2026/1657 [OD 2027-03-01: 2026/1657] — nie obejmują art. 55, 330, 445, 460; przyszłe ujęte w t.j.: 2026/187 [OD 2028-05-19: 2026/187] — art. 180 § 2); KPW t.j. Dz.U. 2026 poz. 1336 (brak zmian po t.j.; przyszłe ujęte w t.j.: 2020/2320 [OD 2029-10-01: 2020/2320] — art. 38 § 1–2); KPA t.j. Dz.U. 2025 poz. 1691 (brak zmian po t.j.); Ordynacja podatkowa t.j. Dz.U. 2026 poz. 622 (zm. po t.j.: poz. 825, 846, 875, 1098, 1154, 1206, 1542 — nie obejmują art. 223); PPSA t.j. Dz.U. 2026 poz. 143 (zm. po t.j.: 2026/846 — art. 53 § 1: dodano akt z art. 3 § 2 pkt 4b, termin bez zmian; przyszłe ujęte w t.j.: 2023/1860 [OD 2029-10-01: 2023/1860] — art. 66); KP t.j. Dz.U. 2026 poz. 1245 (brak zmian po t.j.); KC t.j. Dz.U. 2026 poz. 795 (brak zmian po t.j.; przyszłe ujęte w t.j.: 2026/507 [OD 2028-11-01: 2026/507] — art. 860 § 3–4 (dodane)).*

## shared/LEGAL-STATUS-LOCK.md — status prawny aktów

*Moduł `JUR:shared-status-aktow` — wydzielone 2026-12-16 z `shared/LEGAL-STATUS-LOCK.md` (metoda zostaje w narzędziu:
wyzwalacze, kategorie LSL-1–LSL-6, pytania Q, tagi, raport). Stan ELI jak w nagłówku modułu.*

### Terminy zaskarżenia (LSL-1 Q2, LSL-2 Q2 i Q6, LSL-6 Q2)

Terminy i początek ich biegu: `view JUR:terminy-procesowe`. Przepisy, które tam odczytujesz: apelacja cywilna art. 369 § 1
i § 1¹ KPC; apelacja karna art. 445 § 1 KPK; wykroczenia — apelacja art. 105 § 1 KPW
(a termin zawity do żądania uzasadnienia — art. 35 § 1 KPW);
odwołanie od decyzji art. 129 § 2 KPA, art. 223 § 2 Ordynacji podatkowej; skarga do WSA art. 53 § 1 PPSA; zażalenie
w postępowaniu karnym art. 460 KPK.

Korekta 2026-12-16 względem dawnego tekstu bramki:
- KPC: nie ma już biegu terminu apelacji „od ogłoszenia” przy braku wniosku o uzasadnienie (art. 369 § 2 KPC uchylony);
  apelację wnosi się w dwa tygodnie od doręczenia wyroku z uzasadnieniem, a przy przedłużeniu terminu uzasadnienia — w trzy
  tygodnie (art. 369 § 1 i § 1¹ KPC). Uzasadnienie sporządza się na wniosek zgłoszony w terminie tygodnia od ogłoszenia wyroku, a gdy wyrok doręcza się z urzędu — od doręczenia (art. 328 § 1–2 KPC); bez wniosku termin apelacji nie zacznie biec i strona może utracić apelację.
- KPW: od ogłoszenia biegnie zawity termin 7 dni na żądanie uzasadnienia (art. 35 § 1 KPW); apelację wnosi się w 7 dni
  od otrzymania wyroku z uzasadnieniem (art. 105 § 1 KPW), a nie „od ogłoszenia”.

### Ostateczność i prawomocność decyzji (LSL-2 Q3)

- Art. 16 § 1 KPA: decyzje, od których nie służy odwołanie w administracyjnym toku instancji lub wniosek o ponowne
  rozpatrzenie sprawy, są ostateczne.
- Art. 16 § 3 KPA: decyzje ostateczne, których nie można zaskarżyć do sądu, są prawomocne. Decyzja zaskarżalna do WSA staje
  się prawomocna, gdy skargi wnieść już nie można (upływ terminu z art. 53 § 1 PPSA bez skargi) albo gdy sąd prawomocnie
  skargę oddalił lub odrzucił. Decyzja pierwszej instancji staje się ostateczna i prawomocna także z dniem doręczenia organowi oświadczenia ostatniej ze stron o zrzeczeniu się odwołania (art. 127a § 2 KPA).
- Ostateczność i prawomocność to dwa różne stany — nie stosuj zamiennie.

### Doręczenie, forma i wady oświadczeń woli (LSL-3 Q3–Q5, LSL-5 Q2–Q3)

- Art. 61 § 1 KC: oświadczenie woli składane innej osobie jest złożone z chwilą, gdy doszło do niej tak, że mogła zapoznać
  się z jego treścią; § 2 — oświadczenie w postaci elektronicznej: z chwilą wprowadzenia do środka komunikacji
  elektronicznej tak, by adresat mógł zapoznać się z treścią.
- Wypowiedzenie umowy o pracę i rozwiązanie jej bez wypowiedzenia: oświadczenie każdej ze stron na piśmie (art. 30 § 3 KP).
- Umowa o pracę: zawiera się na piśmie; gdy nie zawarto jej na piśmie, pracodawca przed dopuszczeniem do pracy potwierdza
  pracownikowi na piśmie ustalenia co do stron, rodzaju i warunków umowy (art. 29 § 2 KP).
- Porozumienie stron rozwiązujące umowę o pracę (art. 30 § 1 pkt 1 KP): art. 30 § 3 KP go nie obejmuje (dotyczy wyłącznie
  wypowiedzenia i rozwiązania bez wypowiedzenia); wymaganą formę ustal w ELI dla konkretnego stanu, nie przyjmuj „pisemnej
  z art. 30 § 3”.
- Umowa zobowiązująca do przeniesienia własności nieruchomości i umowa przenosząca w wykonaniu takiego zobowiązania: akt
  notarialny (art. 158 KC).
- Wady oświadczenia woli: brak świadomości albo swobody (art. 82 KC — nieważność), pozorność (art. 83 KC — nieważność),
  błąd co do treści czynności prawnej (art. 84 KC), podstęp — celowe wywołanie błędu (art. 86 KC), groźba bezprawna —
  uzasadniona obawa poważnego niebezpieczeństwa osobistego lub majątkowego (art. 87 KC). Uchylenie się od skutków
  oświadczenia złożonego pod wpływem błędu lub groźby: oświadczenie na piśmie (art. 88 § 1 KC); uprawnienie wygasa z upływem roku od wykrycia błędu albo od ustania stanu obawy (art. 88 § 2 KC).

### Czynności procesowe stron (LSL-4 Q1)

- Art. 203 § 1 KPC: pozew może być cofnięty bez zezwolenia pozwanego aż do rozpoczęcia rozprawy, a gdy z cofnięciem
  połączone jest zrzeczenie się roszczenia — aż do wydania wyroku; później cofnięcie wymaga zgody pozwanego.
- Przy cofnięciu poza rozprawą milczenie pozwanego w terminie dwutygodniowym od zawiadomienia uważa się za zgodę, gdy skuteczność cofnięcia od niej zależy (art. 203 § 3 KPC).
- Art. 203 § 4 KPC: sąd może uznać cofnięcie pozwu, zrzeczenie się lub ograniczenie roszczenia za niedopuszczalne tylko wtedy, gdy okoliczności sprawy wskazują, że czynności te są sprzeczne z prawem lub zasadami współżycia społecznego albo zmierzają do obejścia prawa.

Korekta 2026-12-16: dawny tekst bramki wiązał zgodę pozwanego z doręczeniem odpisu pozwu; granicą z art. 203 § 1 KPC jest
rozpoczęcie rozprawy (przy zrzeczeniu się roszczenia — wydanie wyroku).

### Postanowienia prokuratorskie — subsydiarny akt oskarżenia (LSL-6 Q5)

- Art. 330 § 2 KPK: ponowne postanowienie o umorzeniu lub odmowie wszczęcia podlega zaskarżeniu tylko do prokuratora
  nadrzędnego; pokrzywdzony, który co najmniej dwukrotnie wykorzystał uprawnienia z art. 306 § 1 lub 1a KPK, w tym zaskarżył
  postanowienie utrzymane w mocy przez prokuratora nadrzędnego, może wnieść akt oskarżenia z art. 55 § 1 KPK.
- Subsydiarny akt oskarżenia wnosi się w terminie miesiąca od doręczenia zawiadomienia o utrzymaniu w mocy postanowienia przez prokuratora nadrzędnego (art. 55 § 1 KPK); akt powinien sporządzić i podpisać adwokat, radca prawny albo radca Prokuratorii Generalnej (art. 55 § 2 KPK).

## shared/MOD-WALIDACJA_v2.md — podstawy KPC wymogów formalnych (bloki A, D, F)

*Moduł `JUR:shared-walidacja-wymogi-kpc` — wydzielone 2026-12-16 z `shared/MOD-WALIDACJA_v2.md` (metoda zostaje w narzędziu:
checklisty bloków A–J, format alertów, raport). Stan ELI jak w nagłówku modułu.*

### Blok A — wymogi proceduralne

- Właściwość rzeczowa i miejscowa ogólna (art. 16, 17, 27–28 KPC): `view JUR:wlasciwosc-sadow`. Sprawy z zakresu prawa
  pracy — właściwość przemienna: sąd ogólnie właściwy dla pozwanego albo sąd, w którego obszarze praca jest, była lub miała
  być wykonywana (art. 461 § 1 KPC); właściwość rzeczowa: sprawy z art. 461 § 1¹ KPC — sąd rejonowy bez względu na wartość (od 5.11.2026 także mobbing, dobra osobiste i nierówne traktowanie; sprawy wcześniej wszczęte — brzmienie dotychczasowe, Dz.U. 2026 poz. 1046, art. 5). Błąd właściwości → przekazanie sprawy = opóźnienie.
- Identyfikacja stron w pierwszym piśmie (adresy, PESEL lub NIP powoda — osoby fizycznej, KRS albo inny rejestr lub NIP
  powoda niebędącego osobą fizyczną): art. 126 § 2 KPC; pełna macierz art. 126: `view JUR:wymogi-formalne-pism`.
- **Kiedy PESEL w piśmie** (odczyt ELI 2026-12-29). Wymagany:
  1) pierwsze pismo w sprawie cywilnej — PESEL **lub** NIP powoda będącego osobą fizyczną (art. 126 § 2 pkt 2 KPC; w innych
     rodzajach postępowania odpowiednio, art. 13 § 2 KPC); PESEL pozwanego ustala sąd z urzędu (art. 208¹ KPC),
     wyjątek: elektroniczne postępowanie upominawcze — PESEL lub NIP pozwanego w pozwie (art. 505³² § 2 pkt 1 KPC);
  2) pierwsze pismo do sądu administracyjnego — PESEL strony wnoszącej (art. 46 § 2 pkt 1 lit. b PPSA);
  3) przepis szczególny, np. wniosek do WFOŚiGW o zawieszenie spłaty (art. 4 ust. 4 pkt 1) albo o umorzenie, raty lub odroczenie
     (art. 7 ust. 2 pkt 1 ustawy z 8.10.2026 o pomocy beneficjentom „Czyste Powietrze”, Dz.U. 2026 poz. 1609), żądanie
     zaświadczenia o dochodzie od gminy (art. 411 ust. 10o pkt 2 POŚ), albo urzędowy formularz lub regulamin programu.
  Zbędny w zwykłym piśmie do organu lub funduszu: podanie zawiera osobę, adres i żądanie oraz to, czego żądają przepisy szczególne
  (art. 63 § 2 KPA). WFOŚiGW i NFOŚiGW to osoby prawne (art. 400 POŚ), dofinansowują na podstawie umów cywilnoprawnych
  (art. 411 ust. 8 POŚ) — tu KPA nie musi mieć zastosowania, ale obowiązku podania PESEL też nie ma; sprawę oznacza numer umowy lub wniosku.
- Wartość przedmiotu sporu: art. 19–24 KPC (m.in. roszczenie pieniężne — podana kwota, art. 19 § 1; kilka roszczeń — zlicza
  się ich wartość, art. 21; świadczenia powtarzające się — suma za rok, art. 22).
  Odsetki: za opóźnienie w zapłacie kwoty głównej, żądane obok niej — nie wlicza się (art. 20 KPC). Wlicza się: odsetki od **innej kwoty niż dochodzona**
  (np. od części zapłaconej z opóźnieniem — to samodzielne roszczenie) oraz odsetki **doliczone do kapitału** i dochodzone jako jedna suma. Sam zapis kwotą zamiast stopą niczego nie zmienia:
  postanowienie SN z 22.04.2010, II CZ 13/10; wyrok SN z 24.09.2015, V CSK 732/14 (oba odczytane 2026-12-25). WPS pisz z wyliczeniem składników i sprawdź próg opłaty z art. 13 KSCU.
- Opłata, pełnomocnictwo, podpis i inne braki formalne: wezwanie do poprawienia, uzupełnienia lub opłacenia pisma w terminie tygodniowym pod rygorem zwrotu (art. 130 § 1 KPC).
- Wyjątek — pismo adwokata, radcy prawnego lub rzecznika patentowego nieopłacone należycie, podlegające opłacie stałej albo
  stosunkowej od WPS wskazanej przez stronę: przewodniczący zwraca je bez wezwania (art. 130² § 1 KPC); strona może uiścić
  brakującą opłatę w terminie tygodniowym od doręczenia zarządzenia o zwrocie — pismo wywołuje wtedy skutek od daty pierwotnego wniesienia, ale nie przy kolejnym zwrocie z tej samej przyczyny (art. 130² § 2 KPC); § 1 nie stosuje się,
  gdy obowiązek opłaty stosunkowej powstał wskutek sprawdzenia WPS przez sąd (art. 130² § 5 KPC). Pytanie o „brak wezwania
  do opłaty” → zawsze ustal, kto wniósł pismo (art. 130 vs 130²).
  [VER: ELI DU/2026/468 (KPC t.j.), art. 130 i 130² — odczyt 2026-12-16, RZĄD 1]
- Odpisy pisma i załączników dla uczestniczących w sprawie osób oraz odpis każdego załącznika do akt, gdy nie złożono
  oryginału (art. 128 § 1 KPC).

### Blok D — prekluzja

- Pismo przygotowawcze na zobowiązanie przewodniczącego: twierdzenia i dowody zgłoszone z naruszeniem obowiązku podlegają
  pominięciu, chyba że strona uprawdopodobni, że ich powołanie wcześniej nie było możliwe albo potrzeba wynikła później
  (art. 205³ § 2 KPC).
- Posiedzenie przygotowawcze: twierdzenia i dowody zgłoszone po zatwierdzeniu projektu planu rozprawy albo sporządzeniu
  planu podlegają pominięciu z tym samym zastrzeżeniem (art. 205¹² § 1 KPC).
- Sprawy gospodarcze: wszystkie twierdzenia i dowody w pozwie i odpowiedzi na pozew (art. 458⁵ § 1 KPC), a strona bez zawodowego pełnomocnika — w terminie wyznaczonym w wezwaniu, co najmniej tygodniowym (§ 2); przewodniczący może określić inny termin (§ 3); spóźnione podlegają pominięciu, chyba że strona uprawdopodobni brak możliwości lub późniejszą potrzebę — wtedy dalsze w terminie dwóch tygodni (art. 458⁵ § 4 KPC).
- Pominięcie dowodu (katalog): art. 235² § 1 KPC. Kontrola spóźnionych dowodów: `view JUR:prekluzja-dowodowa`.

Korekta 2026-12-16: dawny tekst bramki powoływał „art. 205¹ § 3 KPC — dowody nieznane wcześniej”; art. 205¹ KPC dotyczy
doręczenia pozwu i terminu na odpowiedź (§ 1–2) i nie ma § 3. Podstawy prekluzji — wyżej.

### Blok F — wniosek o dowód ze świadka

- Wniosek dowodowy oznacza dowód w sposób umożliwiający jego przeprowadzenie (dla świadka — dane pozwalające go wezwać)
  i wyszczególnia fakty, które mają zostać nim wykazane (art. 235¹ KPC); wniosek niespełniający tych wymogów, gdy strona
  mimo wezwania nie usunęła braku, sąd może pominąć (art. 235² § 1 pkt 6 KPC).

Korekta 2026-12-16: dawny tekst bramki powoływał art. 258 KPC — przepis uchylony (KPC t.j. Dz.U. 2026 poz. 468).
