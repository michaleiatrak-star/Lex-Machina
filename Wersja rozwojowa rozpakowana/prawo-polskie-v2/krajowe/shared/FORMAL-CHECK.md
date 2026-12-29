# FORMAL-CHECK — centralna walidacja formalna pisma

**Status:** moduł współdzielony, obowiązkowy dla generatorów pism.  
**Zakres:** pisma cywilne, pracownicze, gospodarcze, karne, administracyjne, sądowoadministracyjne, egzekucyjne i przedsądowe.  
**Zasada:** ten moduł nie zastępuje weryfikacji aktualnego tekstu ustawy. Przed wskazaniem przepisu, terminu albo opłaty sprawdź aktualny tekst aktu prawnego w ELI (RZĄD 1) / prawo.sejm.gov.pl lub innym oficjalnym źródle.

## 1. Bramka wejściowa

Przed redakcją ustal:

| Pole | Decyzja |
|---|---|
| Rodzaj pisma | pozew / odpowiedź / apelacja / zażalenie / wniosek / sprzeciw / zarzuty / zawiadomienie / odwołanie / skarga / inne |
| Tryb | KPC / KP / KPK / KPA / PPSA / egzekucja / przedsądowe |
| Etap | przedprocesowy / pierwsza instancja / odwoławczy / wykonawczy / nadzwyczajny |
| Termin | brak / zawity / instrukcyjny / materialny / przedawnienie |
| Opłata | brak / stała / stosunkowa / podstawowa / zwolnienie |
| Ryzyko | zwrot / odrzucenie / oddalenie / prekluzja / koszty |

Jeżeli nie da się ustalić rodzaju pisma, nie generuj wersji finalnej. Przygotuj szkic z polami `⬛ [UZUPEŁNIJ]` albo zadaj jedno pytanie zbiorcze tylko o dane krytyczne.

## 2. Wymogi wspólne dla pisma procesowego

Sprawdź przed oddaniem pisma:

- oznaczenie sądu albo organu,
- oznaczenie stron / uczestników / pełnomocników,
- adresy do doręczeń,
- PESEL / NIP / KRS / REGON, jeśli wymagane w danym trybie,
- sygnatura akt, jeżeli sprawa już się toczy,
- oznaczenie rodzaju pisma,
- jasne żądanie albo wniosek,
- podstawa faktyczna,
- dowody przypisane do konkretnych faktów,
- uzasadnienie,
- podpis,
- załączniki,
- odpisy dla stron przeciwnych, jeżeli wymagane,
- opłata albo wniosek o zwolnienie,
- właściwość rzeczowa, miejscowa i funkcjonalna,
- termin i sposób jego liczenia,
- wymogi szczególne dla danego pisma.

## 2a. KPC – macierz art. 126 (każde pismo procesowe, także krótkie)

Brzmienie: KPC t.j. Dz.U. 2026 poz. 468, art. 126 i art. 89 § 1 [VER: ELI DU/1964/296, 2026-12-08; zmiana Dz.U. 2026
poz. 1608 od 3.01.2027 nie dotyczy art. 89 ani 126]. Przed oddaniem pisma każdy wiersz ma wartość albo `⬛ [UZUPEŁNIJ]`.

| Element | Podstawa | Kiedy |
|---|---|---|
| Sąd i wydział, do którego pismo jest skierowane | art. 126 § 1 pkt 1 | zawsze |
| Strony z rolą procesową (powód/pozwany, wnioskodawca/uczestnik), ich przedstawiciele ustawowi i pełnomocnicy | § 1 pkt 2 | zawsze |
| Rodzaj pisma (tytuł) | § 1 pkt 3 | zawsze |
| Osnowa wniosku lub oświadczenia | § 1 pkt 4 | zawsze |
| Fakty i dowód na każdy fakt | § 1 pkt 5 | gdy konieczne do rozstrzygnięcia |
| Podpis strony / przedstawiciela / pełnomocnika | § 1 pkt 6; e-pismo: § 5 | zawsze |
| Wymienienie załączników i ich dołączenie | § 1 pkt 7, § 1¹ | zawsze |
| Przedmiot sporu; miejsce zamieszkania/siedziba i adresy stron; adresy przedstawicieli i pełnomocników; PESEL/NIP lub KRS powoda | § 2 pkt 1, 1¹, 2, 3 | pierwsze pismo w sprawie |
| Wartość przedmiotu sporu / zaskarżenia, w złotych, w górę do pełnego złotego | art. 126¹ | gdy zależy od niej właściwość, opłata lub dopuszczalność środka, a przedmiotem nie jest oznaczona kwota |
| Sygnatura akt | § 2¹ | dalsze pisma |
| Pełnomocnictwo albo uwierzytelniony odpis; przy e-piśmie elektroniczne; numer wpisu pełnomocnika na listę (adwokat, radca, rzecznik patentowy) | § 3; art. 89 § 1 | pierwsze pismo pełnomocnika |
| Odpis pełnomocnictwa dla strony przeciwnej | art. 89 § 1 | pierwsza czynność pełnomocnika |
| Dowód uiszczenia opłaty skarbowej od pełnomocnictwa | `JUR:oplaty-komornicze-skarbowe-notarialne` | gdy pełnomocnictwo podlega opłacie |

**Zgłoszenie pełnomocnika i pierwsze pismo strony pozwanej / uczestnika:** brzmienie nie zawęża „pierwszego pisma
w sprawie” do pisma wszczynającego, więc postępuj zachowawczo: podaj wszystkie elementy § 2 dotyczące reprezentowanej
strony i jej pełnomocnika, oprócz sygnatury (§ 2¹). Brak elementu = ryzyko wezwania do uzupełnienia (art. 130 – sprawdź w ELI).

**Wykonanie macierzy (przed oddaniem każdego pisma do sądu):** wypisz sobie każdą osobę z bloku stron i przy każdej odhacz:
imię (imiona jak w dokumentach) i nazwisko, rola, adres; przy przedstawicielu ustawowym i pełnomocniku: własny adres
(§ 2 pkt 1¹); przy adwokacie, radcy i rzeczniku patentowym: numer wpisu (§ 3). Dane stoją w bloku stron: stopka i papier
firmowy ich nie zastępują. Małoletni ma własny adres i przedstawiciela ustawowego. Najpierw szukaj danej w aktach, brak →
`⬛ [UZUPEŁNIJ: nazwa danej]` w jej miejscu i wiersz w raporcie. Nie dopisuj danych, których przepis nie wymaga: PESEL/NIP/KRS
z § 2 pkt 2–3 dotyczy powoda (wnioskodawcy, art. 511 § 1), nie pozwanego, uczestnika ani sprawy wszczętej z urzędu.
Przedmiot sprawy podaj też w zgłoszeniu pełnomocnika („w sprawie o …”).

**Układ graficzny (zwyczaj sądów):** miejscowość i data – prawy górny róg; sąd z wydziałem i adresem – po prawej;
pod nim blok stron: rola procesowa wytłuszczona („Powód:”, „Pozwany:”), pod każdą stroną adres i identyfikator,
pod reprezentowaną stroną „reprezentowany przez:” z pełnomocnikiem i adresem kancelarii; wartość przedmiotu sporu,
gdy dotyczy; „Sygn. akt” wytłuszczona; tytuł wersalikami, wyśrodkowany. Nie myl stron: rolę bierz z akt
(pozew, wezwanie, zarządzenie), nie z opisu użytkownika.

**Wyróżnienia w uzasadnieniu:** każdy punkt rozdziału zaczyna się numerem i krótką tezą wytłuszczoną razem z nim, po niej
zwykły tekst: „**1. Brak wskazania naruszenia.** Wezwanie powołuje się na…”. Teza ma 2–8 słów i mówi, co punkt wykazuje
(nie „Uwagi ogólne”); sąd ma z samych tez odczytać tok argumentacji. Numeracja od 1 w każdym rozdziale; akapit, który
rozwija ten sam punkt, bez numeru i bez wytłuszczenia. Wytłuszczone są też nagłówki rozdziałów, kolumn tabeli i etykieta
„Podsumowanie.”. Wewnątrz zdań nie wytłuszczaj: wyróżnienie wszystkiego nie wyróżnia niczego. Petitum i lista dowodów bez tez.
Rozdział z jednym krótkim akapitem nie wymaga tezy.

## 2b. Macierz dla każdego pisma – środki zaskarżenia, inne tryby, urzędy, pisma prywatne

Każde pismo przechodzi tę kontrolę, nie tylko pierwsze i nie tylko do sądu. Znajdź wiersz, odhacz elementy; brak → `⬛ [UZUPEŁNIJ: …]`
i wiersz w raporcie (§ 5). [VER: ELI, 2026-12-29: KPC DU/2026/468, PPSA DU/2026/143, KPK DU/2026/490 ze zm. DU/2026/1600,
KPA DU/2025/1691, Ordynacja DU/2026/622, KP DU/2026/1245, KC DU/2026/795, PK DU/2026/1244; pozostałe w wierszach.
Wiersz wskazuje przepis; w sprawie odczytaj jego brzmienie]. Umowy, regulaminy, uchwały, pełnomocnictwa, testamenty, RODO: `JUR:wymogi-formalne-dokumentow`.

| Pismo | Elementy ponad wymogi ogólne trybu | Podstawa |
|---|---|---|
| Apelacja cywilna | wyrok i zakres (w całości/w części); zarzuty; ich uzasadnienie; wniosek o zmianę lub uchylenie z zakresem; WPZ w sprawie majątkowej | art. 368 § 1–2 k.p.c. |
| Zażalenie cywilne | zaskarżone postanowienie; wniosek o zmianę lub uchylenie; zwięzłe uzasadnienie | art. 394 § 3 k.p.c. |
| Skarga kasacyjna cywilna | orzeczenie i zakres; podstawy z uzasadnieniem; wniosek o uchylenie (i zmianę) z zakresem; wniosek o przyjęcie do rozpoznania z uzasadnieniem; WPZ | art. 398⁴ § 1–3 k.p.c. |
| Sprzeciw, zarzuty od nakazu zapłaty | w całości czy w części; zarzuty pod rygorem utraty; w zarzutach także fakty i dowody | art. 480³ § 2, art. 493 § 2 k.p.c. |
| Sprzeciw od wyroku zaocznego | zarzuty pod rygorem utraty, twierdzenia i dowody | art. 344 § 2 k.p.c. |
| Odwołanie do sądu ubezpieczeń | decyzja lub orzeczenie; zwięzłe zarzuty i wnioski z uzasadnieniem; podpis | art. 477¹⁰ § 1 k.p.c. |
| Wniosek o wszczęcie egzekucji | świadczenie; tytuł wykonawczy w załączniku; przy upływie przedawnienia z treści tytułu dokument jego przerwania | art. 797 § 1–1¹ k.p.c. |
| Skarga na czynność komornika | czynność lub zaniechanie; wniosek o zmianę, uchylenie lub dokonanie; uzasadnienie | art. 767 § 3 k.p.c. |
| Każde pismo do WSA/NSA | sąd, strony, przedstawiciele, pełnomocnicy; rodzaj; osnowa; podpis; załączniki; dalsze: sygnatura. Pierwsze: adresy wszystkich, PESEL strony wnoszącej i jej przedstawiciela albo KRS/REGON/NIP, przedmiot sprawy | art. 46 § 1–2 p.p.s.a. |
| Skarga do WSA | decyzja, akt lub czynność; organ; naruszenie prawa lub interesu prawnego | art. 57 § 1 p.p.s.a. |
| Skarga kasacyjna do NSA | orzeczenie i zakres; podstawy z uzasadnieniem; wniosek z zakresem; wniosek o rozprawę albo zrzeczenie się jej | art. 176 p.p.s.a. |
| Zażalenie do NSA | postanowienie; wniosek o zmianę lub uchylenie; zwięzłe uzasadnienie | art. 194 § 3 p.p.s.a. |
| Każde pismo karne | organ i sprawa; oznaczenie i adres wnoszącego; numer wpisu obrońcy/pełnomocnika; treść; data i podpis. Pierwsze: telefon i e-mail albo oświadczenie, że ich nie ma | art. 119 § 1 k.p.k. |
| Apelacja, zażalenie karne | rozstrzygnięcie i czego się domaga; od obrońcy, pełnomocnika, oskarżyciela publicznego także zarzuty i uzasadnienie | art. 427 § 1–2 k.p.k. |
| Podanie, odwołanie do urzędu | osoba, jej adres, żądanie, podpis; odwołanie: decyzja i niezadowolenie z niej, bez obowiązku szczegółowego uzasadnienia. PESEL tylko z przepisu szczególnego lub formularza | art. 63 § 2–3, art. 128 k.p.a. |
| Podanie do organu podatkowego | żądanie, osoba, adres, identyfikator podatkowy (NIP/PESEL), podpis; odwołanie: zarzuty, istota i zakres żądania, dowody | art. 168 § 2–3, art. 222 Ordynacji |
| Wypowiedzenie umowy o pracę przez pracodawcę | na piśmie; przyczyna (poza okresem próbnym); pouczenie o odwołaniu do sądu pracy | art. 30 § 3–5 k.p. |
| Wniosek o klauzulę wykonalności | tytuł egzekucyjny (sąd, data, sygnatura); prawomocność albo wykonalność; dłużnik. Nakaz z EPU: klauzula z urzędu, wniosku nie składaj | art. 781, 782 k.p.c. |
| Wniosek o uzasadnienie wyroku | wyrok; całość czy część (które rozstrzygnięcia); tydzień od ogłoszenia albo doręczenia; opłata | art. 328 § 1–4 k.p.c. |
| Wniosek o zabezpieczenie | sposób; przy roszczeniu pieniężnym suma, nie wyższa niż w § 3; uprawdopodobnienie; przed wszczęciem sprawy jej przedmiot | art. 736 § 1–3 k.p.c. |
| Wniosek o zwolnienie od kosztów | oświadczenie o stanie rodzinnym, majątku, dochodach i źródłach utrzymania na urzędowym wzorze; z zawodowym pełnomocnikiem wniosek bez oświadczenia jest zwracany bez wezwania | art. 102 u.k.s.c. (DU/2025/1228) |
| Wniosek o przywrócenie terminu | czynność i termin; kiedy ustała przyczyna (tydzień); uprawdopodobnienie braku winy; równocześnie sama czynność | art. 168, 169 k.p.c. |
| Wniosek o wgląd do akt, odpisy | sygnatura; rola w sprawie; zakres i sposób (czytelnia, portal, odpisy, zapis dźwięku) | art. 9 k.p.c. |
| Doręczenie przez komornika | zobowiązanie sądu z datą doręczenia (dwa miesiące); przesyłka; adresat i adres | art. 139¹ k.p.c. |
| Skarga na orzeczenie referendarza | orzeczenie z datą doręczenia (tydzień); wniosek; zwięzłe uzasadnienie; opłata | art. 398²² k.p.c. |
| Zawezwanie do próby ugodowej i odpowiedź | zwięzłe oznaczenie sprawy i propozycje ugodowe; odpowiedź: sygnatura i stanowisko wobec propozycji | art. 185 § 1¹ k.p.c. |
| Interpretacja podatkowa (KIS) | zaistniały stan faktyczny lub zdarzenie przyszłe, wyczerpująco; pytanie; własne stanowisko; przepisy; opłata; oświadczenie, że sprawa nie jest w toku | art. 14b, 14f Ordynacji |
| Interpretacja ZUS | stan faktyczny lub zdarzenie przyszłe i własne stanowisko; firma, adres, NIP, numer w rejestrze, adres do korespondencji; opłata | art. 34 ust. 3–6 Prawa przedsiębiorców (DU/2026/1484) |
| Interpretacja GIP | elementy z podstaw wzoru: opis współpracy, własne stanowisko, dane przedsiębiorcy, opłata | `JUR:pisma-proste-spl-gip-podstawy` |
| Skarga do Prezesa UODO | jak podanie; administrator; naruszenie; żądanie (nie kara pieniężna) | art. 77 RODO, art. 63 k.p.a. |
| Oświadczenie o sankcji kredytu darmowego | na piśmie; umowa; naruszenie z ustawy; żądanie rozliczenia; rok od wykonania umowy | art. 45 ust. 1, 5 u.k.k. (DU/2025/1362) |
| Wypowiedzenie umowy | strony, umowa, podstawa, termin i skutek; forma dokumentowa, gdy umowa pisemna, chyba że ustawa lub umowa zastrzega inną. Lokal mieszkalny, właściciel: na piśmie pod rygorem nieważności z przyczyną, po upomnieniu z miesięcznym terminem, gdy wymaga go ustawa | art. 77 § 2 KC, art. 11 u.o.p.l. |
| Odstąpienie od umowy | umowa, podstawa, zwrot świadczeń; konsument na odległość: 14 dni, bez przyczyny. Zwłoka: najpierw termin dodatkowy z zagrożeniem odstąpieniem | art. 27, 30 PK; art. 491, 560, 636 KC |
| Reklamacja; odpowiedź na nią | towar lub usługa, data umowy, wada i kiedy ją stwierdzono, jedno żądanie; odpowiedź: w 14 dni, na trwałym nośniku, uznanie albo odmowa z przyczyną | art. 43d, 43e, 7a PK; art. 560, 561 KC |
| Wezwanie do zapłaty | wierzyciel, dłużnik, tytuł, kwota, wymagalność, odsetki, termin, rachunek, skutek braku zapłaty | art. 455, 481 KC |
| Potrącenie; uchylenie się od skutków oświadczenia | obie wierzytelności z kwotami i wymagalnością; uchylenie: na piśmie, oświadczenie i wada, rok od wykrycia błędu | art. 498, 499; art. 88 KC |
| Inne pismo prywatne | nadawca, adresat, treść, termin, podpis; forma i elementy z ustawy szczególnej lub umowy – sprawdź je; bez danych sądowych | przepis właściwy dla czynności |

## 3. Minimalna mapa podstaw formalnych

| Tryb | Podstawowe przepisy do sprawdzenia |
|---|---|
| KPC — pismo procesowe | art. 126–130 k.p.c.; przy pozwie także art. 187 k.p.c. |
| KPC — apelacja | art. 367–369, 371 i 373 k.p.c. (art. 370 i 372 uchylone); wymogi pisma: art. 368 k.p.c.; portal informacyjny (apelacja, zażalenie, wniosek o uzasadnienie i inne z katalogu): adwokat lub radca może przez niego wnosić (art. 14 ust. 2 ustawy Dz.U. 2025 poz. 1172), a od 1.03.2027 musi (art. 125¹ § 2 k.p.c.); pismo spoza katalogu wniesione portalem jest bezskuteczne (art. 125³ § 2 k.p.c.) |
| KPC — zażalenie | przepisy o zażaleniu właściwe dla danego rodzaju postanowienia; sprawdź aktualny model zażaleniowy |
| KPC — sprzeciw / zarzuty | właściwy przepis dla nakazu zapłaty i trybu, w którym został wydany |
| KPK — pisma | art. 119–120 k.p.k. oraz przepisy szczególne dla środka zaskarżenia / zawiadomienia |
| KPA — podania | art. 63–64 k.p.a. oraz przepisy szczególne dla odwołania, zażalenia, ponaglenia; ⛔ podanie na zwykły e-mail organu co do zasady pozostaje bez rozpoznania (art. 63 § 1) — pismo, e-Doręczenia albo konto w systemie organu |
| PPSA | art. 46 (pierwsze pismo: PESEL albo KRS wnoszącego), 49 (braki: 7 dni, potem bez rozpoznania), 57 (skarga), 176 (skarga kasacyjna) oraz przepisy o zażaleniu |
| Koszty cywilne | ustawa o kosztach sądowych w sprawach cywilnych, zwłaszcza właściwe przepisy o opłacie stałej / stosunkowej |

### 3a. Zapis powołań aktów

Każde powołanie aktu w treści pisma: `prawo-polskie-v2/krajowe/shared/FORMAT-CYTOWANIA.md` (kontrola F1–F9; narzędzie:
`python3 shared/tools/walidator_cytowan.py --document PISMO --format`, kod 3 = naruszenia).
Naruszenie F1–F9 w treści dla adresata = brak uzupełniający; F6 (metryka lub URL w treści) = brak krytyczny.

## 4. Decyzja walidacyjna

Po sprawdzeniu wydaj jedną z decyzji:

- `✅ FORMALNIE GOTOWE` — brak krytycznych braków.
- `⚠️ DO UZUPEŁNIENIA` — pismo może być szkicem, ale wymaga danych.
- `⛔ NIE SKŁADAĆ` — ryzyko zwrotu, odrzucenia albo nieskuteczności jest istotne.

## 5. Raport końcowy

Przed finalnym pismem lub po nim podaj krótki raport:

```text
FORMAL-CHECK
Tryb: ...
Termin: ...
Opłata: ...
Właściwość: ...
Braki krytyczne: ...
Braki uzupełniające: ...
Zapis powołań (FORMAT-CYTOWANIA F1–F9): ✅ / lista kodów
Ryzyko procesowe: ...
Decyzja: ✅ / ⚠️ / ⛔
```

## 6. Nazewnictwo stron — tabela referencyjna (cross-ref: prawo-polskie-v2/krajowe/shared/NAZEWNICTWO-STRON.md)

> Pełne tabele T1–T10 i wzory nagłówków N1–N7:
> `view prawo-polskie-v2/krajowe/shared/NAZEWNICTWO-STRON.md`

**Skrócona reguła do szybkiej weryfikacji (przed wysłaniem pisma):**

| Tryb | Strona czynna | Strona bierna | Uczestnik |
|---|---|---|---|
| KPC — procesowy | Powód / Powódka | Pozwany / Pozwana | — |
| KPC — nieprocesowy | Wnioskodawca | — | Uczestnik |
| KPK — przygotowawcze | Pokrzywdzony | Podejrzany | — |
| KPK — sądowe | Oskarżyciel (publiczny/posiłkowy/prywatny) | Oskarżony | — |
| KPW — sądowe | Oskarżyciel | Obwiniony | — |
| KPA — organ I inst. | Strona | — | — |
| PPSA — WSA/NSA | Skarżący | Organ | Uczestnik |
| Egzekucja KPC | Wierzyciel | Dłużnik | — |
| Zabezpieczenie KPC | Uprawniony | Obowiązany | — |
| Przedsądowe | [wzywający] | [adresat] | — |

**Reguła rodzaju gramatycznego (stosuj zawsze):**

```
osoba fizyczna M  → Powód / Pozwany / Wnioskodawca
osoba fizyczna F  → Powódka / Pozwana / Wnioskodawczyni
spółka z o.o. / S.A. / spółka jawna / fundacja / gmina
                  → Pozwana / Powódka (rodzaj żeński)
spółka cywilna    → nie ma zdolności sądowej (art. 64 § 1¹ KPC); stronami są wspólnicy
bank / zakład ubezpieczeń / Skarb Państwa / powiat
                  → Pozwany (rodzaj męski)
```

**Test LA-RODZAJ (2 kroki):**
1. Ustal prawidłowy rodzaj gramatyczny z tabeli powyżej
2. Sprawdź KAŻDE wystąpienie nazwy strony w piśmie — petitum, uzasadnienie, wnioski
   → niezgodność = [LA-RODZAJ] per wystąpienie

**Test LA-PODMIOT-POWTORZONY (nagłówek wielopodmiotowy):**
1. Wypisz podmioty z nagłówka: [A], [B]
2. Wypisz podmioty z treści pisma
3. Jeśli treść zawiera [A] + [A] zamiast [A] + [B] → [LA-PODMIOT-POWTORZONY]

