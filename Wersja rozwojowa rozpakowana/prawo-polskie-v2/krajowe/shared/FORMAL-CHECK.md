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

