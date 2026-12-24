# Rwanda — terminy procesowe i liczenie terminów

> Stan: 2026-12-23, teksty z Official Gazette (amategeko.gov.rw). Przed powołaniem przepisu w piśmie odczytaj go
> ponownie i sprawdź ustawy zmieniające (`prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md`).
> Cytaty po angielsku; akty uchwalono w kinyarwanda i ta wersja rozstrzyga przy rozbieżności.

## Akty

| Skrót | Akt | Official Gazette | Status i zmiany | Źródło |
|---|---|---|---|---|
| KPC | Law n° 22/2018 of 29/04/2018 relating to the civil, commercial, labour and administrative procedure | 2018-04-29 | obowiązuje; zmienione 217, 225, 255, 261, 266 (KPC-2021), 252, 253 (KPC-2023); dodane 280 bis, 278 bis, 278 ter; uchylony 184 | https://www.amategeko.gov.rw/view/doc/4005/4173 |
| KPC-2021 | Law n° 025/2021 of 12/05/2021 amending Law n° 22/2018 | 2021-05-17 | obowiązuje; egzekucja | https://www.amategeko.gov.rw/view/doc/3969/4140 |
| KPC-2023 | Law n° 007/2023 of 22/01/2024 amending Law n° 22/2018 | 2024-03-08 | obowiązuje; egzekucja | https://www.amategeko.gov.rw/view/doc/3967/4136 |
| WS | Law n° 30/2018 of 02/06/2018 determining the jurisdiction of courts | 2018-06-02 | obowiązuje; 47 zmieniony (Law n° 041/2024) | https://www.amategeko.gov.rw/view/doc/3999/4177 |
| AB | Law n° 37/2016 of 08/09/2016 — Abunzi Committee | 2016-09-12 | obowiązuje; zmieniony skład (Law n° 020/2020) | https://www.amategeko.gov.rw/view/doc/3981/4150 |
| KPK | Law n° 027/2019 of 19/09/2019 relating to the criminal procedure | 2019-11-08 | obowiązuje; z terminów niżej zmieniony 174 (KPK-2023) | https://www.amategeko.gov.rw/view/doc/4000/4176 |
| KPK-2023 | Law n° 058/2023 of 04/12/2023 amending Law n° 027/2019 | 2023-12-05 | obowiązuje; zmienia m.in. 15–17, 24, 49, 58, 70, 72, 76, 173, 174, 199, 216, 233, 234 | https://www.amategeko.gov.rw/view/doc/3985/4154 |
| ARB | Law n° 005/2008 of 14/02/2008 on arbitration and conciliation in commercial matters | 2008-03-06 | obowiązuje | https://www.amategeko.gov.rw/view/doc/4683/4857 |

## 1. Liczenie terminów — trzy różne reguły

| | Cywilne, handlowe, pracownicze, administracyjne | Karne | Abunzi |
|---|---|---|---|
| Dzień zdarzenia | nie liczy się [KPC art. 275] | nie liczy się [KPK art. 262] | nie liczy się [AB art. 35] |
| Dzień upływu | liczy się [KPC art. 275] | liczy się [KPK art. 262] | liczy się [AB art. 35] |
| Weekendy i święta w środku | **nie liczą się** przy dniach i godzinach [KPC art. 276] | **liczą się** [KPK art. 262] | liczą się [AB art. 35] |
| Ostatni dzień wolny | następny dzień roboczy [KPC art. 276] | następny dzień roboczy [KPK art. 262] | następny dzień roboczy [AB art. 35] |
| Miesiące i lata | do dnia poprzedzającego odpowiadającą datę [KPC art. 277] | tak samo [KPK art. 263] | – |
| Przeszkoda wyjątkowa | przedłuża termin środka zaskarżenia do jej ustania [KPC art. 278] | tak samo dla apelacji [KPK art. 262] | – |

- Reguły cywilne działają, gdy ustawa nie stanowi inaczej [KPC art. 274].
- Terminy z aktów podustawowych bez własnej reguły liczenia to kolejne dni kalendarzowe: Court of Appeal, 14.10.2022, RCOMAA 00090/2022/CA (https://www.amategeko.gov.rw/view/doc/9884/10386) — instrukcje Registrar General o hipotece.
- Przykłady: apelacja cywilna, wiedza o ogłoszeniu 10 marca → ostatni dzień 9 kwietnia (termin w miesiącach). Tryb pilny, ogłoszenie w piątek 20.12.2024 → 3 dni robocze → wtorek 24.12.2024 (RCOMAA 00007/2025/CA, https://www.amategeko.gov.rw/view/doc/11021/11596).

### Święta

Presidential Order n° 062/01 of 19/10/2022, art. 27–28 (https://www.amategeko.gov.rw/view/doc/8898/9241):
1 i 2 stycznia, 1 lutego, Wielki Piątek, Poniedziałek Wielkanocny, 7 kwietnia, 1 maja, 1 i 4 lipca, piątek pierwszego tygodnia sierpnia (Umuganura), 15 sierpnia, 25 i 26 grudnia, Eid al-Fitr i Eid al-Adha (ogłaszane co roku).

- Święto w weekend: wolny jest następny dzień roboczy, poza 7 kwietnia. Dwa kolejne święta w weekend dają jeden dzień. Zbieg dwóch świąt: wolny następny dzień roboczy.
- W aplikacji `country_deadline` liczy termin z tymi świętami. Gdy blisko jest Eid, sprawdź ogłoszenie.
- **Rozbieżność:** art. 275 KPC pomija dzień zdarzenia, a w RCOMAA 00007/2025/CA sąd policzył dzień ogłoszenia (piątek 20.12.2024) jako pierwszy z 3 dni. Przy terminach w dniach składaj według ostrożniejszego liczenia.

## 2. Terminy cywilne — wszczęcie i pierwsza instancja

| Czynność | Termin | Skutek lub uwaga | Podstawa |
|---|---|---|---|
| Odwołanie od odmowy rejestracji pozwu | 5 dni od zawiadomienia; prezes ma 5 dni | decyzja ostateczna | [KPC art. 22] |
| Zaproszenie na rozprawę wstępną | 15 dni od otrzymania projektu raportu | nieobecność: grzywna | [KPC art. 25–26] |
| Stawiennictwo, wezwanie zwykłe | 8 pełnych dni roboczych od doręczenia | elektronicznie: od dnia wysłania | [KPC art. 49] |
| Stawiennictwo, znany adres tylko za granicą | 2 miesiące | | [KPC art. 49] |
| Stawiennictwo, adres nieznany | 3 miesiące | | [KPC art. 49] |
| Wezwanie w skróconym terminie | co najmniej 3 dni; 15 dni przy znanym adresie za granicą | | [KPC art. 49] |
| Wywieszenie wezwania w sądach (adres za granicą albo nieznany) | 2 miesiące | | [KPC art. 44, 46] |
| Ponowny wpis sprawy skreślonej z listy | 15 dni od skreślenia | ważna przyczyna nieobecności | [KPC art. 55] |
| Bezczynność powoda | 6 miesięcy | sprawa schodzi z listy | [KPC art. 126] |
| Odwołanie od grzywny | 24 godziny; decyzja w 24 godziny | do prezesa sądu | [KPC art. 19] |
| Wniosek o nagrywanie rozprawy | 48 godzin przed rozprawą | na piśmie | [KPC art. 71] |
| Wniosek o wyłączenie sędziego zgłoszony na rozprawie | pismo w 1 dzień | inaczej niezgłoszony | [KPC art. 106] |
| Odpowiedź sędziego na wniosek o wyłączenie | 48 godzin | | [KPC art. 107] |
| Rozstrzygnięcie wniosku o wyłączenie | 8 dni od odpowiedzi | | [KPC art. 108] |
| Apelacja od skazania za obrazę sądu | 5 dni; wyrok w 15 dni | jedna | [KPC art. 82] |
| Rozstrzygnięcie sprawy | 6 miesięcy od wniesienia | instrukcyjny dla sądu | [KPC art. 16] |
| Ogłoszenie wyroku | 1 miesiąc od zamknięcia rozprawy | | [KPC art. 132] |
| Sprostowanie lub wykładnia wyroku | 1 miesiąc od powiadomienia | | [KPC art. 140] |

**Odpowiedź na pozew**: ogólnego terminu ustawa nie podaje — nieustalone. Drobne roszczenia: 15 dni [KPC art. 206].

## 3. Środki zaskarżenia — sprawy cywilne

| Środek | Termin | Początek | Podstawa |
|---|---|---|---|
| Sprzeciw od wyroku zaocznego | 15 dni | wiedza o wyroku | [KPC art. 142] |
| Apelacja | 1 miesiąc | wiedza o ogłoszeniu | [KPC art. 148] |
| Odwołanie od niedopuszczenia drugiej apelacji | 5 dni | zawiadomienie | [WS art. 46, 52] |
| Sprzeciw osoby trzeciej | 2 miesiące | powiadomienie | [KPC art. 164] |
| Wznowienie | 2 miesiące; spadkobiercy dłużej o 12 miesięcy | odkrycie przyczyny | [KPC art. 171] |
| Injustice | 30 dni; odpowiedź w 3 miesiące | powiadomienie o wyroku | [WS art. 56–57] |
| Tryb pilny, sprzeciw | 5 dni roboczych | wiedza | [KPC art. 188] |
| Tryb pilny, apelacja | 3 dni robocze | ogłoszenie albo wiedza | [KPC art. 188] |
| Ex parte, apelacja | 5 dni | zawiadomienie | [KPC art. 192] |
| Ex parte, sprzeciw osoby trzeciej | 1 miesiąc | zawiadomienie | [KPC art. 193] |
| Drobne roszczenia | bez apelacji | – | [KPC art. 211] |

Jeden środek wyklucza drugi [KPC art. 15].

## 4. Sprawy administracyjne

| Czynność | Termin | Podstawa |
|---|---|---|
| Odpowiedź organu przełożonego na odwołanie | 1 miesiąc od otrzymania | [KPC art. 178] |
| Skarga do sądu | 6 miesięcy od otrzymania odpowiedzi | [KPC art. 178] |
| Milczenie: odwołanie uważa się za zasadne; wniosek jednostronny o przywrócenie praw | 1 miesiąc | [KPC art. 178] |
| Zapłata zasądzonej kwoty przez organ | 6 miesięcy od zawiadomienia | [KPC art. 183] |

Ustawy szczególne mają własne terminy (podatki, zamówienia, dyscyplina); reguła szczególna ma pierwszeństwo — sprawdź moduł dziedziny.

## 5. Tryby szczególne

| Tryb | Kiedy | Terminy | Podstawa |
|---|---|---|---|
| Pilny (summary) | pilny środek, bez przesądzania istoty | wezwanie co najmniej 4 dni robocze, 15 dni bez adresu w Rwandzie; postanowienie w 48 godzin | [KPC art. 185–186] |
| Ex parte | środki ochronne i zajęcia, sprawa pozornie niesporna | wysłuchanie w 2 dni | [KPC art. 189–190] |
| Wniosek wspólny | zgoda obu stron | jak ex parte | [KPC art. 195] |
| Drobne roszczenia | do 5 000 000 FRW | odpowiedź 15 dni; rozprawa w 5 dni roboczych | [KPC art. 196, 206–207] |
| Skarga administracyjna | decyzja organu, po odwołaniu | jak wyżej | [KPC art. 177–178] |
| Potwierdzenie po zajęciu | zajęcie rzeczy najemcy, zajęcie handlowe | pozew w 48 godzin od zajęcia; forma i terminy trybu pilnego (przy najemcy angielski tekst to zdanie pomija, wersja kinyarwanda je zawiera) | [KPC art. 231–232] |

## 6. Egzekucja

| Czynność | Termin | Podstawa |
|---|---|---|
| Dobrowolne wykonanie | 30 dni | [KPC art. 247] |
| Publikacja przed licytacją elektroniczną | co najmniej 7 dni | [KPC-2023 art. 3] |
| Zapłata ceny | 72 godziny | [KPC-2021 art. 3] |
| Wycena zajętej rzeczy | 15 dni; przeciwwycena w 15 dni od zawiadomienia | [KPC-2023 art. 2] |
| Obwieszczenie licytacji po wycenie | 48 godzin | [KPC-2023 art. 3] |

Zaskarżanie licytacji: `rw-16`: `mod-kpc-egzekucja-zabezpieczenie.md`.

## 7. Abunzi i arbitraż

- Abunzi: sprzeciw 10 dni [AB art. 24]; odwołanie do Sector 30 dni [AB art. 25]; osoba trzecia 10 dni [AB art. 26]; Primary Court 30 dni [AB art. 27].
- Arbitraż: uchylenie wyroku 30 dni od zawiadomienia [ARB art. 48]; wybór arbitra 15 dni [ARB art. 13].

## 8. Sprawy karne (skrót; pełny opis w `rw-03`)

| Czynność | Termin | Podstawa |
|---|---|---|
| Zatrzymanie na podstawie protokołu RIB | 5 dni, bez przedłużenia | [KPK art. 66] |
| Nakaz zatrzymania prokuratora | 5 dni, bez odnowienia | [KPK art. 35] |
| Rozprawa o areszt i postanowienie | 2 dni robocze; 3 dni robocze od zamknięcia | [KPK art. 77] |
| Areszt tymczasowy | 30 dni, odnawialne po 30; najwyżej 3 miesiące przy występkach i 6 miesięcy przy zbrodniach | [KPK art. 79] |
| Odwołanie od postanowienia o areszcie | 5 dni od zawiadomienia | [KPK art. 87] |
| Stawiennictwo oskarżonego | 8 dni; za granicą 1 miesiąc; nieznany adres 2 miesiące | [KPK art. 103] |
| Powództwo cywilne w procesie karnym | do zamknięcia rozprawy w pierwszej instancji | [KPK art. 116] |
| Ogłoszenie wyroku | 30 dni od zamknięcia | [KPK art. 138] |
| Sprzeciw od wyroku zaocznego | 15 dni od wiedzy o wyroku; Gacaca po powrocie do kraju: 30 dni | [KPK-2023 art. 13] |
| Apelacja | 30 dni od ogłoszenia, a dla nieobecnego i niezawiadomionego o dacie od powiadomienia | [KPK art. 181] |
| Wznowienie | 2 miesiące od zdarzenia | [KPK art. 203] |
| Przedawnienie ścigania | 10 lat zbrodnie, 3 lata występki, 1 rok wykroczenia | [KPK art. 6] |

## 9. Terminy w ustawach szczególnych — gdzie czytać

Mają pierwszeństwo przed regułami wyżej i często liczą dni robocze. Termin podaj po odczycie modułu.

| Sprawa | Moduł |
|---|---|
| Decyzja podatkowa: odwołanie do Commissioner General, potem sąd | `mod-procedura-podatkowa` (rw-06) |
| Decyzja celna: ponowne rozpatrzenie, sąd | `mod-clo-eac` (rw-06) |
| Kara nadzorcy AML | `mod-aml-cft` (rw-06) |
| Przetarg: odwołanie do organu odwoławczego | `mod-zamowienia-odwolania-umowa-wykluczenie` (rw-07) |
| Mandat i punkty karne | `mod-ruch-drogowy` (rw-09) |
| Wywłaszczenie: odszkodowanie, wycena, pozew | `mod-wywlaszczenie-wycena` (rw-09) |
| Spór gruntowy, pozwolenie na budowę, pozwolenie wodne | `mod-ziemia`, `mod-budownictwo-planowanie-mieszkalnictwo`, `mod-przyroda-lasy-woda` (rw-09) |
| Organizacja pozarządowa lub wyznaniowa: odmowa rejestracji | `mod-organizacje-pozarzadowe-wyznaniowe` (rw-02) |
| Protest wyborczy | `mod-wybory-referendum-partie` (rw-01) |
| Roszczenie z ubezpieczenia | `mod-ubezpieczenia` (rw-06) |
| Zwolnienie z pracy i spór pracowniczy | `mod-rozwiazanie-umowy-spory` (rw-04) |

## 10. Pułapki

- Ta sama liczba dni znaczy co innego w sprawie cywilnej i karnej: w karnej weekendy się liczą [KPK art. 262].
- Apelacja cywilna to 1 miesiąc [KPC art. 148], karna 30 dni [KPK art. 181]; nie zamieniaj ich.
- Termin zwykle biegnie od **ogłoszenia**, nie od doręczenia uzasadnienia [KPC art. 148].
- W sprawach o potwierdzenie długu po zajęciu (najemca, zajęcie handlowe) apelacja ma 3 dni robocze, jak w trybie pilnym [KPC art. 188].

## Powiązania

Opłaty: `prawo-rwandyjskie/krajowe/oplaty.md`; wymogi pism: `prawo-rwandyjskie/krajowe/pisma.md`; środki zaskarżenia: `mod-kpc-srodki-zaskarzenia.md`; aresztowanie: `mod-kpk-dochodzenie-zatrzymanie-areszt.md`; organy: `mod-postepowanie-przed-administracja-skarga.md`.
