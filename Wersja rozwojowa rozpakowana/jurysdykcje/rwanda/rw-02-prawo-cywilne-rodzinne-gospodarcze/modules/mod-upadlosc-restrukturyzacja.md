# RW-02 — Niewypłacalność, restrukturyzacja, likwidacja, upadłość konsumencka

**Hasła spraw:** upadłość, niewypłacalność, likwidacja spółki, restrukturyzacja, wierzyciel, syndyk

> Stan: 2026-12-23, teksty z Official Gazette (amategeko.gov.rw). Przed powołaniem przepisu w piśmie odczytaj go
> ponownie i sprawdź ustawy zmieniające (`prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md`).
> Cytaty po angielsku; ustawę opracowano po angielsku, a rozpatrzono i uchwalono w kinyarwanda [NI art. 272].

## Akty

| Skrót | Akt | Official Gazette | Status i zmiany | Źródło |
|---|---|---|---|---|
| NI | Law n° 075/2021 of 06/12/2021 relating to insolvency | 2021-12-30 | obowiązuje; uchyliła ustawę o niewypłacalności i upadłości z 2018 r.; w wykazie portalu brak ustaw zmieniających | https://www.amategeko.gov.rw/view/doc/4920/5097 |

Sprawy w toku w dniu ogłoszenia sądzi się według nowej ustawy; dokonane czynności pozostają ważne [NI art. 271].

## Kiedy użyć

- Dłużnik (spółka, partnerstwo, osoba fizyczna) nie płaci długów w terminie; wierzyciel chce wszcząć postępowanie, zgłosić wierzytelność, wyegzekwować zabezpieczenie; syndyk podważa czynność; niewypłacalność transgraniczna.
- Likwidacja wypłacalnej spółki też podlega tej ustawie [NI art. 2].
- Wykreślenie z rejestru i odpowiedzialność dyrektorów: `mod-spolki.md`. Spółdzielnie: `mod-partnerstwa-spoldzielnie-fundacje-trusty.md`. Banki i ubezpieczyciele: `rw-06-podatki-finanse-publiczne-bankowosc-aml`.

## Rozstrzygnij po kolei

1. **Kim jest dłużnik?** Spółka lub partnerstwo → układ (compromise), administration, reorganization, likwidacja. Osoba fizyczna → debt arrangement albo bankruptcy.
2. **Czy jest podstawa?** Niemożność płacenia wymagalnych długów w zwykłym toku działalności albo majątek mniejszy niż długi i kapitał podstawowy [NI art. 7].
3. **Kto składa wniosek?** Wierzyciel, dłużnik, dyrektor, Registrar General, wspólnicy, organ regulacyjny [NI art. 8].
4. **Czy klient ma zabezpieczenie rzeczowe?** Od tego zależy, czy postępowanie go wstrzymuje [NI art. 12].
5. **Czy majątek starczy na koszty?** Jeśli oczywiście nie, sąd ogłasza niewypłacalność i zleca podział bez syndyka [NI art. 8].
6. **Czy w ostatnim roku były podejrzane czynności?** [NI art. 215–217]
7. **Czy dłużnik ma majątek lub główny ośrodek interesów za granicą?** [NI art. 237–262]

## Kto jest kim

| Osoba | Rola | Kto powołuje |
|---|---|---|
| Registrar General | główny administrator postępowań; powołuje provisional administrator, może wnieść wniosek i wstąpić do sprawy [NI art. 4] | — |
| Insolvency practitioner | licencjonowany zarządca [NI art. 231] | sąd; tymczasowo Registrar General w wyliczonych wypadkach [NI art. 9] |
| Provisional administrator | ocena i propozycja planu | Registrar General w 5 dni roboczych od wniosku [NI art. 42] |
| Liquidator | likwidacja | wspólnicy uchwałą szczególną, osoby wskazane w dokumentach spółki albo sąd [NI art. 103] |
| Trustee | upadłość osoby fizycznej | sąd [NI art. 166] |

Wykluczeni: wierzyciel spółki lub spółki powiązanej; osoba, która w ostatnich 2 latach była wspólnikiem, dyrektorem lub audytorem [NI art. 232]. Wierzyciel osoby fizycznej nie może być jej trustee ani supervisor [NI art. 233].
Roszczenia przeciw zarządcy przedawniają się w 3 lata od zakończenia postępowania [NI art. 236].

## Skutki wszczęcia

- Wstrzymane: pozwy i postępowania dotyczące majątku, egzekucja, prawo kontrahenta do rozwiązania umowy, zbywanie i obciążanie majątku [NI art. 11]. Pozwy przeciw innym osobom (np. poręczycielom) pozostają możliwe [NI art. 11].
- **Wierzyciel zabezpieczony co do zasady nie jest wstrzymany.** Wyjątek: dłużnik zapowiada plan reorganizacji razem z wnioskiem; plan składa w 3 miesiące, a wstrzymanie trwa najwyżej 6 miesięcy [NI art. 12]. Po tym czasie bez decyzji sądu wierzyciel może realizować zabezpieczenie [NI art. 12].
- Prąd, woda, telekomunikacja: dostawca nie może odmówić ani żądać zapłaty starych rachunków [NI art. 13].
- Najem, dzierżawa i umowy o pracę trwają; umowę niewykonaną przez obie strony zarządca może rozwiązać, a kontrahent staje się wierzycielem niezabezpieczonym [NI art. 14].

## Ścieżki ratunkowe

| Tryb | Dla kogo | Większość | Terminy | Wstrzymanie |
|---|---|---|---|---|
| Debt arrangement | osoba fizyczna, za zgodą sądu [NI art. 15] | 75% głosów biorących udział [NI art. 22] | zgromadzenie do 30 dni roboczych od postanowienia tymczasowego, zawiadomienie 10 dni roboczych [NI art. 21] | tak, bez zabezpieczonych [NI art. 17–18] |
| Compromise | spółka, partnerstwo; proponuje dłużnik, zarządca lub wierzyciel [NI art. 31] | 75% w każdej klasie [NI art. 35] | zawiadomienie 10 dni roboczych [NI art. 33]; skarga w 20 dni roboczych [NI art. 40] | od zawiadomienia, bez zabezpieczonych [NI art. 33] |
| Provisional administration i administration | spółka [NI art. 41–42] | zwykła [NI art. 224] | pierwsze zgromadzenie 5 dni roboczych [NI art. 44]; propozycje 20 dni roboczych [NI art. 54]; podpisanie deed 21 dni [NI art. 58] | tak, bez zabezpieczonych [NI art. 53] |
| Reorganization | spółka z widokiem na uratowanie [NI art. 84–85] | 75% [NI art. 91] | plan w 45 dni [NI art. 89]; zgromadzenie w 15 dni roboczych od planu [NI art. 90] | pełne; dla zabezpieczonych 6 miesięcy, odnawialne najwyżej 3 razy [NI art. 87] |

- Układ wiąże wszystkich zawiadomionych wierzycieli [NI art. 39]. Podstawy skargi: wadliwe zawiadomienie, istotna nieprawidłowość, niesprawiedliwe pokrzywdzenie wierzyciela, który głosował przeciw [NI art. 40].
- Administration deed wiąże spółkę, wspólników, dyrektorów i wierzycieli, którzy za nim głosowali [NI art. 62]; sprzeciwiający się mogą iść do sądu [NI art. 56].
- Rzecz obciążoną zarządca sprzedaje tylko w zwykłym toku, za pisemną zgodą wierzyciela, za zezwoleniem sądu albo gdy grozi zepsucie [NI art. 72].
- Uchylenie wstrzymania w reorganizacji: rzecz traci wartość, brak rekompensaty, rzecz zbędna, planu nie przyjęto w 30 dni [NI art. 88].
- **Business rescue finance**: nowe finansowanie zatwierdza zwykła większość wierzycieli [NI art. 99]; ma pierwszeństwo przed innymi długami niezabezpieczonymi [NI art. 100]; skarga w 20 dni roboczych [NI art. 101].
- Brak podpisania deed w terminie albo uchwała wierzycieli o likwidacji oznacza przejście do likwidacji [NI art. 79].

## Likwidacja spółki

1. Podstawy sądowe: niemożność płacenia długów, uporczywe naruszanie prawa spółek, utrata cech spółki, względy słuszności [NI art. 104].
2. Początek: dzień powołania likwidatora [NI art. 102]; wierzyciele mogą żądać jego zmiany w 15 dni roboczych [NI art. 103].
3. Ogłoszenie w 5 dni roboczych [NI art. 106]; raport wstępny w 20 dni roboczych [NI art. 110]; raporty co 6 miesięcy [NI art. 111].
4. Skutki: likwidator przejmuje majątek, organy tracą uprawnienia, egzekucja wymaga jego pisemnej zgody lub zgody sądu; nie dotyczy to wierzyciela z zabezpieczeniem na rzeczy [NI art. 107].
5. Sąd może nakazać spółce powiązanej zapłatę długów albo połączyć likwidacje grupy [NI art. 125]; kryteria [NI art. 126].
6. Koniec: raport końcowy i rozliczenie u Registrar General [NI art. 109].

## Upadłość osoby fizycznej

- Wniosek: wierzyciel, dłużnik, supervisor; dłużnik zwykle mieszka w Rwandzie, jest obecny w dniu wniosku lub w ostatnich 3 latach prowadził tu działalność [NI art. 167].
- Majątek przechodzi na trustee [NI art. 170]; wykaz stanu majątku w 20 dni roboczych [NI art. 182].
- Oddłużenie: na wniosek albo po upływie 2 lat; sąd może okres przedłużyć lub uzależnić od spłat z przyszłych dochodów [NI art. 172].
- Nie gasną długi z oszustwa i grzywny z tej ustawy; oddłużenie nie zwalnia poręczycieli i współdłużników [NI art. 173]. Ograniczenia po oddłużeniu do 5 lat [NI art. 174].

## Zgłoszenie i kolejność zaspokojenia

- Odsetek za czas po otwarciu likwidacji lub upadłości się nie uznaje [NI art. 204]. Wzajemne długi się potrąca, zgłasza się tylko saldo [NI art. 206].
- Odrzucenie wierzytelności: poprawione zgłoszenie w 10 dni roboczych; skarga do sądu w 21 dni roboczych od uzasadnienia [NI art. 209].
- Pierwszeństwo zabezpieczenia liczy się od daty rejestracji, nie od daty długu; niezaspokojona reszta to wierzytelność niezabezpieczona [NI art. 208].

Kolejność podziału [NI art. 212]:

1. koszty utrzymania i sprzedaży majątku, wynagrodzenie zarządcy, koszty sądowe;
2. wierzyciele zabezpieczeni według rangi;
3. osoby z prawem zatrzymania za ulepszenie rzeczy;
4. koszty pogrzebu i testamentu zmarłego dłużnika;
5. wynagrodzenia byłych pracowników za 6 miesięcy, urlop z ostatniego roku, odprawy;
6. składki na zabezpieczenie społeczne;
7. podatki;
8. wierzytelności niezabezpieczone.

## Czynności podważalne

| Czynność | Okres | Przesłanki | Podstawa |
|---|---|---|---|
| Preferencja | rok przed likwidacją lub upadłością | stary dług, niewypłacalność, odbiorca dostał więcej niż w likwidacji; domniemanie przy 6 miesiącach; wyjątek: zwykły tok i przeniesienie do 45 dni od powstania długu | [NI art. 215] |
| Zaniżona wartość | rok przed wszczęciem | znacznie mniejsze świadczenie wzajemne i niewypłacalność w chwili czynności lub jej skutkiem | [NI art. 216] |
| Zabezpieczenie | domniemanie przy 6 miesiącach | za stary dług; nie dotyczy ceny nowej rzeczy ani zamiany zabezpieczenia starszego niż rok | [NI art. 217] |
| Zamiar oszukania wierzycieli znany kontrahentowi | bez granicy czasu | rzeczywisty zamiar | [NI art. 215] |

Tryb: zarządca składa w sądzie zawiadomienie i doręcza je kontrahentowi; kto nie wniesie sprzeciwu do sądu, traci czynność po 20 dniach roboczych od doręczenia [NI art. 218]. Ochrona nabywcy odpłatnego bez wiedzy o pochodzeniu rzeczy i osoby w dobrej wierze, która zmieniła swoje położenie [NI art. 220].

## Niewypłacalność transgraniczna

- Zagraniczny zarządca może wprost wystąpić do sądu o uznanie albo wszczęcie [NI art. 240]; wierzyciele zagraniczni mają te same prawa co krajowi [NI art. 244].
- Wniosek o uznanie: poświadczona decyzja o wszczęciu i powołaniu zarządcy, zaświadczenie sądu, oświadczenie o innych postępowaniach; samo złożenie wstrzymuje działania wobec majątku [NI art. 246]. Rozpoznanie w trybie pilnym [NI art. 248].
- Siedziba rejestrowa jest domniemanym głównym ośrodkiem interesów [NI art. 247]. Zagraniczne wstrzymanie nie działa wobec wierzycieli mieszkających lub działających w Rwandzie co do majątku w Rwandzie [NI art. 249].
- Uznanie postępowania głównego jest dowodem niewypłacalności dla wszczęcia krajowego [NI art. 261].

## Kary

| Czyn | Kara | Podstawa |
|---|---|---|
| Działanie bez kwalifikacji zarządcy | 6 miesięcy–2 lata i 500 000–2 000 000 FRW albo jedna z tych kar | [NI art. 263] |
| Ucieczka, ukrycie majątku lub akt | 6 miesięcy–2 lata i 500 000–2 000 000 FRW albo jedna z tych kar | [NI art. 264] |
| Zaciąganie kredytu z zatajeniem upadłości | 6 miesięcy–2 lata i 500 000–2 000 000 FRW albo jedna z tych kar | [NI art. 265] |
| Niezłożenie wykazu majątku | 2–6 miesięcy i 500 000–1 000 000 FRW albo jedna z tych kar | [NI art. 267] |
| Przywłaszczenie majątku, fikcyjny wierzyciel | 3–5 lat i 3 000 000–5 000 000 FRW | [NI art. 269] |
| Prowadzenie działalności mimo powołania zarządcy | 6 miesięcy–1 rok i 1 000 000–2 000 000 FRW albo jedna z tych kar | [NI art. 270] |

Bankructwo oszukańcze spółek ma osobne przepisy: `mod-spolki.md`.

## Pytania, dowody, druga strona

**Zapytaj klienta:**

- Kim jest dłużnik i których długów nie płaci od kiedy? [NI art. 7]
- Czy klient jest wierzycielem zabezpieczonym? [NI art. 12]
- Jakie płatności i przeniesienia były w ostatnim roku? [NI art. 215–217]

**Zbierz:**

- sprawozdania, wyciągi, lista wierzycieli i zabezpieczeń.
- umowa i wpis zabezpieczenia; tytuły i wezwania.
- dokumenty czynności z ostatniego roku i zapłaty za nie.

| Druga strona powie | Odpowiedź |
|---|---|
| postępowanie wstrzymuje egzekucję | zależy od trybu: porównaj regułę ogólną i reorganizację [NI art. 12, 87] |
| płatność faworyzowała wierzyciela | odpowiedz na zawiadomienie w terminie, bierność działa jak przegrana [NI art. 218] |

Moc dowodów i ciężar dowodu: `rw-16-pisma-dowody-orzecznictwo`, `mod-dowody.md`.

## Pułapki

- Przepisy o wstrzymaniu są rozproszone i nie w pełni zgodne: ogólnie zabezpieczony wierzyciel działa dalej [NI art. 12], ale w reorganizacji jest wstrzymany [NI art. 87]. Sprawdź najpierw tryb.
- Pracownicy są dopiero na 5 miejscu, po wierzycielach zabezpieczonych [NI art. 212].
- Bierność kontrahenta po zawiadomieniu o podważeniu czynności działa jak przegrana [NI art. 218].
- Ustawa nie nakłada na dyrektorów terminu w dniach na złożenie wniosku, odmiennie niż polskie prawo upadłościowe; ryzyko dyrektora wynika z prawa spółek. <!-- PL -->

## Akty wykonawcze

| Akt | Przedmiot | Źródło |
|---|---|---|
| Ministerial Order n° 001/MINICOM/23 of 05/10/2023 | insolvency practitioners: organizacja, licencje, wynagrodzenie | https://www.amategeko.gov.rw/view/doc/4781/4951 |

## Powiązania

- `mod-zabezpieczenia-hipoteka-zastaw.md` (ranga i egzekucja zabezpieczeń), `mod-spolki.md`, `rw-04-prawo-pracy-zabezpieczenie-spoleczne` (zwolnienia grupowe), `rw-12-sadownictwo-prokuratura-zawody-prawnicze` (właściwość sądu handlowego).
