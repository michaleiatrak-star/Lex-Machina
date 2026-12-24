---
module: KPK-zazalenie-umorzenie-subsydiarny-nakazowe-odszkodowanie
version: "1.0"
verified_on: "2026-12-24"
coverage: "B — art. 305–306, 325e, 330, 55; art. 500–507; art. 552–558 KPK"
source_policy: "RZĄD 1 only"
---

# KPK — zażalenie na odmowę i umorzenie, subsydiarny akt oskarżenia, wyrok nakazowy, odszkodowanie za niesłuszne skazanie i areszt

**Akt:** KPK — t.j. Dz.U. 2026 poz. 490 (zm. po t.j., w mocy: 2026/421 od 2026-04-14 — art. 213, 332, 336; 2026/760 od 2026-06-12 — art. 213, 332; 2026/638 od 2026-05-28 — art. 25; 2026/882 od 2026-07-16 — art. 607k, 607m, 607t, 607ya (dodany), 607zb; 2026/901 od 2026-07-21 — art. 87; 2026/1600 od 2026-12-18 — art. 81a, 119, 132, 148a, 191, 192a, 299a, 332, 333, 589y, 607c; przyszłe: 2026/1657 [OD 2027-03-01: 2026/1657] — art. 16, 244, 263, 300, 338, 339, 343, 353, 489, 505, 517c, 573, 607l; przyszłe ujęte w t.j.: 2026/187 [OD 2028-05-19: 2026/187] — art. 180 § 2; 2020/2320 [OD 2028-10-01: 2020/2320] — art. 100b (dodany); 2020/2320 [OD 2029-10-01: 2020/2320] — art. 55, 100a (dodany), 116, 119, 120, 124, 128, 130, 131, 131a (dodany), 132, 133, 138, 139, 140, 141, 148a, 157, 213, 299a, 300a (dodany), 302a (dodany), 332, 333, 334, 338, 338b, 505, 517d, 517e, 589s, 611tj).
**Akt:** KK — t.j. Dz.U. 2026 poz. 1342 (zm. po t.j., w mocy: 2026/1466 od 2026-11-21 — art. 42 § 1b, 1c, 2, art. 84 § 2).
**Akt:** UOSK (ustawa o opłatach w sprawach karnych) — t.j. Dz.U. 2023 poz. 123.
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-24.
**Stan prawny na dzień:** 2026-12-24 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).
**Hasła spraw:** prokurator umorzył sprawę, policja odmówiła wszczęcia, brak odpowiedzi na zawiadomienie, własny akt oskarżenia pokrzywdzonego, wyrok nakazowy, sprzeciw, niesłuszne aresztowanie, odszkodowanie za zatrzymanie.

## 1. FAZA 0 — ustal przed odpowiedzią

```
□ Rola klienta: pokrzywdzony / zawiadamiający niebędący pokrzywdzonym / oskarżony / uniewinniony
□ Dokument: odmowa wszczęcia, umorzenie, umorzenie z wpisem do rejestru przestępstw, wyrok nakazowy
□ Kto wydał i kto zatwierdził (Policja, inny organ, prokurator)
□ Data i sposób doręczenia — od niej biegnie termin (7 dni / miesiąc)
□ Które to z kolei postanowienie w sprawie? Czy sąd wcześniej uchylił poprzednie?
□ Tryb ścigania: publiczny, wnioskowy, prywatny (→ `mod-KPK-tryby-scigania`)
```

| Sytuacja | Pismo | Termin | Wnosi się do | Rozpoznaje |
|---|---|---|---|---|
| odmowa wszczęcia lub umorzenie | zażalenie | 7 dni | organu, który wydał postanowienie | sąd (postanowienie prokuratora) |
| umorzenie z wpisem do rejestru przestępstw | zażalenie | 7 dni | prokuratora nadzorującego dochodzenie | prokurator; gdy się nie przychyli — sąd |
| brak wiadomości o wszczęciu lub odmowie | zażalenie na bezczynność | po 6 tygodniach | prokuratora nadrzędnego albo nadzorującego | ten prokurator |
| ponowne umorzenie lub odmowa po uchyleniu przez sąd | zażalenie | 7 dni | organu, który wydał postanowienie | tylko prokurator nadrzędny |
| utrzymanie ponownego postanowienia w mocy | subsydiarny akt oskarżenia | miesiąc | sądu | sąd |
| wyrok nakazowy | sprzeciw | 7 dni | sądu, który wydał wyrok | sąd na rozprawie |
| niesłuszne skazanie, areszt, zatrzymanie | wniosek o odszkodowanie | rok | sądu okręgowego | sąd okręgowy |

## 2. Zażalenie na odmowę wszczęcia i umorzenie

### Kto może (art. 306)

- **Odmowa wszczęcia (§ 1):** pokrzywdzony; instytucja państwowa, samorządowa lub społeczna, która zawiadomiła; osoba, która zawiadomiła, jeżeli wskutek przestępstwa naruszono jej prawa.
- **Umorzenie (§ 1a):** strony; instytucja państwowa lub samorządowa, która zawiadomiła; zawiadamiający niebędący pokrzywdzonym — tylko przy przestępstwach wymienionych w § 1a pkt 3 (m.in. art. 228–231, 233, 270–277, 278–294, 296–306c KK), gdy sprawę wszczęto z jego zawiadomienia i naruszono jego prawa.
- Uprawnieni mogą przejrzeć akta (§ 1b) — złóż wniosek od razu; nie wydłuża to terminu.

### Termin i droga

- 7 dni od ogłoszenia, a gdy postanowienie podlega doręczeniu — od doręczenia (art. 460 KPK); wnosi się do organu, który wydał postanowienie (art. 428 § 1 w zw. z art. 465 § 1).
- Zażalenie na postanowienie prokuratora rozpoznaje sąd właściwy do rozpoznania sprawy (art. 465 § 2). Umorzenie z powodu braku interesu społecznego w sprawie prywatnoskargowej: prokurator nadrzędny (art. 465 § 2a).
- Postanowienie Policji zatwierdzone przez prokuratora (art. 305 § 3, 325e § 2) zaskarża się jak wyżej; pouczenie w piśmie porównaj z ustawą.
- Uchybienie terminowi z przyczyn niezależnych: wniosek o przywrócenie w 7 dni od ustania przeszkody **razem z zażaleniem** (art. 126 § 1).
- Zażalenie pokrzywdzonego nie podlega przymusowi adwokackiemu; ustawa o opłatach nie przewiduje opłaty przy jego wniesieniu.

### Dochodzenie (art. 325e)

- Postanowienie nie wymaga uzasadnienia; na wniosek **strony** organ podaje ustnie najważniejsze powody (§ 1) — poproś o nie przed napisaniem zażalenia.
- Umorzenie z wpisem do rejestru przestępstw nie jest zatwierdzane przez prokuratora (§ 2); zażalenie wnosi się do prokuratora nadzorującego (§ 4).

### Treść zażalenia

1. Oznaczenie postanowienia, data doręczenia, status skarżącego i naruszone dobro.
2. Zarzuty: pominięte dowody, błędne ustalenia, błędna wykładnia znamion.
3. **Konkretne czynności do wykonania** (świadkowie, monitoring, billingi, opinia) — sąd uchylając postanowienie wskazuje okoliczności i czynności, a wskazania **wiążą** organ (art. 330 § 1).
4. Wniosek: uchylenie i przekazanie do dalszego prowadzenia.

Wzór i silnik pisma: `pisma-procesowe-v3/references/engines/prosecution-complaint-engine-v8.md`.

## 3. Subsydiarny akt oskarżenia (art. 55 i 330 § 2)

**Warunki — wszystkie łącznie:**

```
1. Pierwsze postanowienie (odmowa lub umorzenie) → zażalenie pokrzywdzonego → sąd UCHYLA
2. Drugie postanowienie (odmowa lub umorzenie) → zażalenie pokrzywdzonego do prokuratora nadrzędnego
3. Prokurator nadrzędny UTRZYMUJE je w mocy i zawiadamia pokrzywdzonego (art. 330 § 2a)
4. Akt oskarżenia w MIESIĄC od doręczenia zawiadomienia (art. 55 § 1)
```

- Pokrzywdzony musi co najmniej dwa razy wykorzystać uprawnienie z art. 306 § 1 lub 1a, w tym zaskarżyć postanowienie utrzymane przez prokuratora nadrzędnego (art. 330 § 2). **Kto nie zaskarżył któregoś z postanowień, traci tę drogę.**
- Jeżeli sąd już za pierwszym razem utrzymał postanowienie w mocy, subsydiarny akt oskarżenia nie przysługuje; pozostają nowe dowody i podjęcie lub wznowienie postępowania przez prokuratora (art. 327).

| Element | Reguła | Przepis |
|---|---|---|
| przymus adwokacki | sporządza i podpisuje adwokat, radca prawny albo radca Prokuratorii Generalnej | art. 55 § 2 |
| treść | wymogi art. 332 i 333 § 1 | art. 55 § 2 |
| załączniki | zawiadomienie o utrzymaniu w mocy i odpis postanowienia prokuratora nadrzędnego | art. 55 § 2b |
| odpisy | po jednym dla każdego oskarżonego i dla prokuratora; od 1.10.2029 kopie [OD 2029-10-01: 2020/2320] | art. 55 § 1 |
| akta | prezes sądu wzywa prokuratora do nadesłania akt w 14 dni | art. 330 § 3 |
| inni pokrzywdzeni | mogą się przyłączyć do rozpoczęcia przewodu sądowego | art. 55 § 3 |
| prokurator | może wstąpić w każdym czasie jako oskarżyciel publiczny | art. 55 § 4 |

- **Koszt na wejściu:** zryczałtowana równowartość wydatków — **1000 zł** dla obowiązku powstałego od 1.07.2025 (art. 640 § 1 i 621 KPK, rozporządzenie Dz.U. 2025 poz. 770). Zwolnienie i opłaty przy uniewinnieniu (art. 13 UOSK) → `mod-ustawa-oplaty-w-sprawach-karnych`.
- Pełnomocnik z urzędu: wniosek złóż natychmiast po doręczeniu zawiadomienia, z dokumentami o majątku (art. 88 § 1 w zw. z art. 78 KPK; wyznacza prezes lub referendarz sądu właściwego do rozpoznania sprawy) — miesiąc biegnie dalej.

## 4. Wyrok nakazowy i sprzeciw (art. 500–507)

| Kwestia | Reguła | Przepis |
|---|---|---|
| kiedy dopuszczalny | prowadzono dochodzenie; okoliczności czynu i wina nie budzą wątpliwości; wystarcza ograniczenie wolności lub grzywna | art. 500 § 1, 3 |
| tryb | posiedzenie bez udziału stron | art. 500 § 4 |
| niedopuszczalny | oskarżenie prywatne; okoliczności obrony obowiązkowej z art. 79 § 1 | art. 501 |
| maksimum | ograniczenie wolności albo grzywna do 200 stawek dziennych lub do 200 000 zł; obok środek karny, przepadek, środek kompensacyjny | art. 502 |
| uzasadnienie | może go nie być | art. 504 § 2 |
| brak sprzeciwu | wyrok prawomocny jak każdy skazujący (wpis w KRK) | art. 507 |

**Sprzeciw (art. 506):**
- termin **zawity 7 dni** od doręczenia; do sądu, który wydał wyrok; wnosi oskarżony i oskarżyciel,
- wystarczy jednoznaczne oświadczenie — ustawa nie wymaga uzasadnienia ani zarzutów,
- **pokrzywdzony:** warunkiem jest oświadczenie, że będzie działał jako oskarżyciel posiłkowy, złożone najpóźniej razem ze sprzeciwem (art. 505 § 2),
- skutek: wyrok traci moc, sprawa toczy się na zasadach ogólnych (§ 3); sąd **nie jest związany** treścią wyroku (§ 6) — **może orzec surowiej**; uprzedź o tym klienta,
- cofnięcie: do rozpoczęcia przewodu sądowego na pierwszej rozprawie głównej (§ 5); wtedy wyrok staje się prawomocny (art. 507),
- odmowa przyjęcia: po terminie lub od osoby nieuprawnionej (§ 2); przy usprawiedliwionym opóźnieniu wniosek z art. 126.
- [OD 2027-03-01: 2026/1657] zmienia się art. 505 (pouczenia) — sprawdź brzmienie przy doręczeniu od tej daty.

**Kiedy rozważyć sprzeciw:** kwestionowanie winy, zakaz prowadzenia pojazdów lub zawodu, skutki skazania dla pracy (→ `mod-ustawa-KRK-rejestr-karny`), szansa na warunkowe umorzenie.
Wyrok nakazowy w sprawach o wykroczenia ma osobne przepisy → `mod-KPW-kodeks-postepowania-w-sprawach-o-wykroczenia`, `mod-grzywny-mandaty-szczegolowe`.

## 5. Odszkodowanie i zadośćuczynienie od Skarbu Państwa (rozdz. 58)

| Podstawa | Przesłanka | Rok liczony od | Sąd okręgowy |
|---|---|---|---|
| art. 552 § 1 | uniewinnienie lub łagodniejsza kara po wznowieniu, kasacji albo skardze nadzwyczajnej; wykonano karę, której nie należało ponieść | uprawomocnienia orzeczenia dającego podstawę | okręgu wydania orzeczenia w I instancji |
| art. 552 § 2 | umorzenie po uchyleniu skazania z powodu okoliczności wcześniej nieuwzględnionych | jak wyżej | jak wyżej |
| art. 552 § 3 | środek zabezpieczający w tych warunkach | jak wyżej | jak wyżej |
| art. 552 § 4 | **niewątpliwie niesłuszne** tymczasowe aresztowanie | uprawomocnienia orzeczenia kończącego sprawę | miejsca zwolnienia |
| art. 552 § 4 | **niewątpliwie niesłuszne** zatrzymanie | daty zwolnienia | miejsca zwolnienia |

- ⚠️ Przy zatrzymaniu rok biegnie od zwolnienia, nie od końca sprawy (art. 555) — nie czekaj na finał postępowania.
- Wyłączenie: umyślne wprowadzenie w błąd fałszywym zawiadomieniem lub wyjaśnieniem, które spowodowało niekorzystne orzeczenie (art. 553 § 1, wyjątki § 2); przyczynienie się — art. 362 KC odpowiednio (§ 3).
- Zaliczenie okresu izolacji na poczet innej kary obniża odszkodowanie (art. 553a).
- Postępowanie: wyrok na rozprawie, jeden sędzia; strony: wnioskodawca, prokurator, Skarb Państwa reprezentowany przez organ z art. 554 § 2b.
- **Bez kosztów sądowych**; przy uwzględnieniu choćby w części zwrot uzasadnionych wydatków, w tym jednego pełnomocnika (art. 554 § 4).
- KPC tylko w kwestiach nieuregulowanych w KPK (art. 558). Apelację od wyroku sądu okręgowego sporządza i podpisuje adwokat, radca prawny albo radca Prokuratorii Generalnej (art. 446 § 1; nie dotyczy prokuratora).
- Śmierć uprawnionego: osoby, które utraciły utrzymanie; termin z art. 555 albo rok od śmierci (art. 556).
- Wniosek: osobno szkoda (utracony dochód, koszty) i krzywda (czas izolacji, warunki, skutki zdrowotne i rodzinne), z dowodami.
- Zażalenie na zatrzymanie lub areszt w toku sprawy → `mod-KPK-srodki-zapobiegawcze-tymczasowe-aresztowanie`; niesłuszne ukaranie za wykroczenie → `mod-KPW-kodeks-postepowania-w-sprawach-o-wykroczenia`.

## 6. QUALITY GATE

- [ ] Termin policzony od właściwej daty doręczenia i podany klientowi jako konkretny dzień.
- [ ] Sprawdzono, które to z kolei postanowienie i kto rozpoznaje zażalenie.
- [ ] Przy subsydiarnym: cztery warunki, przymus adwokacki, ryczałt, załączniki z § 2b.
- [ ] Przy sprzeciwie: ostrzeżenie o braku związania sądu wyrokiem nakazowym.
- [ ] Przy odszkodowaniu: osobny termin dla zatrzymania i aresztu.
- [ ] Projekty zmian KPK traktowane jako projekty; stan sprawdzony w dniu odpowiedzi.

## 7. Powiązania

`mod-KPK-tryby-scigania`, `mod-KPK-podstawy-odwolawcze-przeslanki-zarzuty-biegli`, `mod-KPK-srodki-zapobiegawcze-tymczasowe-aresztowanie`, `mod-ustawa-oplaty-w-sprawach-karnych`, `mod-ustawa-fundusz-pomocy-pokrzywdzonym`, `mod-KW-KPW-framework-szczegolowy`.
