# MOD-BUDOWA-ARGUMENTU — Obowiązkowy Schemat Budowy Każdego Argumentu

> **Plik:** `pisma-procesowe-v3/modules/MOD-BUDOWA-ARGUMENTU.md`
> **Status:** PRODUKCJA — moduł lokalny pisma-procesowe-v3 (do 2026-10-09 w `shared/`; jedyny konsument)
> **Pozycja w pipeline:** W2.2 (redakcja pisma) — KAŻDY akapit uzasadnienia
> **Wywołanie:** `view modules/MOD-BUDOWA-ARGUMENTU.md`
> **Trigger:** OBOWIĄZKOWY dla każdego bloku uzasadnienia w piśmie procesowym

---

## DLACZEGO TEN MODUŁ ISTNIEJE

Pismo merytorycznie poprawne może przegrać z pismem strategicznie silniejszym,
jeśli brakuje mu warstwy retoryczno-procesowej. Różnica między "pismem prawniczym"
a "pismem wygrywającym" leży w schemacie budowy każdego argumentu:

- Słabe pismo: OPIS → PRAWO → koniec.
- Silne pismo: FAKT → DOWÓD → PRAWO → SKUTEK → ANTYCYPACJA → ZAMKNIĘCIE → WNIOSEK.

Ten moduł jest implementacją tej różnicy.

---

## SCHEMAT OBOWIĄZKOWY — 7 ELEMENTÓW

```
Per każdy blok uzasadnienia (roszczenie / teza główna):

[1] FAKT
    Jedno zdanie o tym, co się stało.
    Reguła: konkretny fakt, data, podmiot. Bez ocen.
    Wzorzec: "W dniu [data] [podmiot] [czynność]."

[2] DOWÓD
    Natychmiastowe powołanie dowodu (kl. A/B wg MOD-DOWODY D1).
    Reguła: powołanie musi być BEZPOŚREDNIO po fakcie — nie na końcu pisma.
    Wzorzec: "([zał. nr / nazwa skrócona], [lokalizacja])"; fakty do wykazania są w wykazie dowodów (PNP-16)
    ⚠️ Fakt bez dowodu = poziom D — najsłabszy możliwy.

[3] PODSTAWA PRAWNA
    Konkretny przepis z numerem Dz.U. (zweryfikowany w W3.1).
    Reguła: przepis musi być spójny z PRZESŁANKĄ — nie tylko z tematem.
    Wzorzec: "Zgodnie z art. X § Y [ustawa] (Dz. U. z [rok] r. poz. [nr]), [treść przesłanki]."
    (zapis powołania: JUR:format-cytowania; przy kolejnym powołaniu sam skrót, np. k.p.)
    ⚠️ Nie: "Na podstawie Kodeksu pracy" — zawsze konkretny artykuł i paragraf.

[4] SKUTEK PROCESOWY
    Co z powyższego wynika dla tego postępowania.
    Reguła: jeden konkretny skutek — nie ogólne konkluzje.
    Wzorzec: "W konsekwencji [podmiot] jest zobowiązany do [konkret] / sąd winien ustalić [konkret]."
    ⚠️ Brak skutku = argument zamknięty, nie aktywny procesowo.

[5] ANTYCYPACJA ZARZUTU
    Przewidywany atak pełnomocnika przeciwnika + obalenie.
    Reguła: ZAWSZE po każdej tezie klasy 🔴/🟠 (z MOD-ATAK-NA-DRAFT D2).
    Wzorzec: "Pozwany może podnieść, że [zarzut]. Argument ten jest chybiony,
              albowiem [obalenie z dowodami/przepisem/orzecznictwem]."
    ⚠️ Brak antycypacji = zarzut bez obalenia = przeciwnik odpowiada jednym zdaniem.

[6] ZAMKNIĘCIE FURTKI (jeśli teza klasy 🔴/🟠)
    Alternatywna podstawa na wypadek nieuwzględnienia tezy głównej.
    Reguła: stosuj gdy teza ma ryzyko prawne >30% (wg D5 z MOD-ATAK-NA-DRAFT).
    Wzorzec: "Nawet gdyby Sąd nie podzielił powyższego stanowiska,
              to [alternatywna kwalifikacja prawna / alternatywna podstawa]
              prowadzi do tego samego skutku, ponieważ [argumentacja]."
    ⚠️ Bez zamknięcia furtki: oddalenie tezy głównej = koniec roszczenia.

[7] WNIOSEK CZĄSTKOWY
    Jedno zdanie konkluzji dla Sądu — co Sąd ma zrobić z tym argumentem.
    Wzorzec: "Mając na uwadze powyższe, Sąd winien / powód wnosi o [konkret]."
    Reguła: każdy blok kończy się wnioskiem — nie opisem.
```

---

## KLASYFIKACJA ARGUMENTÓW PRZED REDAKCJĄ (obowiązkowa)

Przed napisaniem bloku oceń siłę argumentu:

```
A — PRAKTYCZNIE PEWNY
    Oparty na przepisie bezwzględnie obowiązującym + dokumencie kl. A.
    Strategia: napisz jako fakt oczywisty; nie subtelizuj; sąd widzi od razu.
    Kolejność: ZAWSZE na początku uzasadnienia.

B — BARDZO MOCNY
    Silna podstawa prawna + dowód kl. B lub wiele dowodów kl. C.
    Strategia: pełny schemat 7-elementowy; antycypacja obowiązkowa.
    Kolejność: po argumencie A.

C — POMOCNICZY
    Wspiera tezę A lub B, ale sam niewystarczający.
    Strategia: używaj jako wzmocnienie, nie jako samodzielną tezę główną.
    Kolejność: wewnątrz bloku A lub B jako element [2]/[5].

D — AWARYJNY
    Słaba podstawa lub brak bezpośredniego dowodu.
    Strategia: zaznacz jako żądanie ewentualne; złóż wniosek o dowód (art. 248 KPC).
    Kolejność: ZAWSZE na końcu lub jako żądanie ewentualne w petitum.
    ⚠️ Nigdy nie otwieraj pismem argumentem D.
```

---

## KOLEJNOŚĆ BLOKÓW W UZASADNIENIU

```
ZASADA OPTYMALNEJ KOLEJNOŚCI:

[1] Argument A — "szybkie zwycięstwo" (sąd widzi natychmiast)
    → maximally niepodważalny; przerzuca ciężar dowodu na pozwanego

[2] Argument B — "twarda podstawa"
    → pełny schemat 7-elementowy; antycypacja kluczowa

[3] Argument B (dodatkowy, jeśli jest)
    → niezależna podstawa alternatywna (każde roszczenie min. 2 podstawy)

[4] Argumenty C — "wzmocnienie"
    → jako część bloków A/B lub oddzielny akapit wspierający

[5] Zamknięcia furtki
    → na końcu każdego bloku 🔴/🟠 lub jako oddzielny blok "ewentualnie"

[6] Argumenty D — wyłącznie jako żądania ewentualne
    → "Na wypadek gdyby Sąd nie uwzględnił powyższego, powód wnosi ewentualnie o..."

Reguła priorytetu: nie zaczynaj nigdy od argumentu C lub D.
Reguła niezależności: każde główne roszczenie musi mieć ≥2 niezależne podstawy.
```

---

## PISMO NIE PRACUJE ZA PRZECIWNIKA (obowiązkowe dla petitum i uzasadnienia)

```
PNP-1  JEDNO PIĘTRO. Jeden punkt żądań ma najwyżej jeden warunek („w razie…”, „na wypadek…”).
       Kaskada „a jeżeli sporne będzie także… – co do…” wychodzi z petitum. Zostaje jedna kwota: ta, która
       należy się przy wszystkich spornych zarzutach naraz. Pozostałe warianty podaj użytkownikowi poza pismem.
PNP-2  BEZ USTĘPSTW NA ZAPAS. Pismo nie pisze, co odpadnie, gdy strona czegoś nie wykaże („nie należy się …”),
       ani jak przeciwnik może naprawić swój błąd („potrącenie można ponowić po…”), ani zarzutu, którego przeciwnik nie
       podniósł i którego akta nie zapowiadają („jeżeli pozwany twierdzi, że zapłacił więcej…”). Takie ustalenie jest ryzykiem
       i trafia do uwag dla użytkownika. Wyjątek: obowiązek ujawnienia z przepisu albo fakt, który przeciwnik już podniósł.
PNP-3  STANOWISKO EWENTUALNE mówi, co strona dostaje także wtedy, a nie co traci. Kwotę, do której sąd ma obniżyć
       karę albo inne świadczenie, podaj z rachunkiem w uzasadnieniu, nie jako osobną propozycję w petitum. Miara musi
       mieć własną podstawę (przepis, dokument przeciwnika, rozmiar szkody). Postanowienie nieważne albo zwalczane
       w tym piśmie nią nie jest. Bez takiej miary wnieś o obniżenie i podaj powody, bez kwoty.
       OBOWIĄZKOWE, gdy od jednej spornej tezy zależy kwota. Przejdź składniki żądania i rozliczenia po kolei i przy
       każdym sprawdź, co się stanie, gdy sąd w tym punkcie przyzna rację przeciwnikowi (jego potrącenie skuteczne, inna
       kolejność umorzenia albo zaliczenia, inna kwalifikacja). Jeżeli ta sama kwota albo jej część należy się wtedy
       z innej podstawy lub rachunku, napisz to od razu przy tej tezie: jedno, dwa zdania z kwotą i podstawą. Własna
       wierzytelność użyta do potrącenia jest takim przypadkiem: gdy potrącenie nie ma już przedmiotu, strona żąda jej
       zapłaty. Jeżeli kwota wtedy odpada, pismo o tym nie mówi, a ryzyko trafia do uwag dla użytkownika (PNP-2).
PNP-4  JEDEN ARGUMENT, JEDNO MIEJSCE. Tę samą myśl rozwijaj raz; dalej odesłanie. Rozbieżność bez znaczenia dla
       wyniku (omyłka w oznaczeniu strony, dwie nazwy tej samej roli) to jedno zdanie, nie osobna część.
PNP-5  POPRAWKA NIE DOKŁADA PIĘTRA. Uwagę recenzenta wprowadzasz przez zmianę albo skrócenie zdania; dopisanie
       kolejnego warunku, wariantu kwoty albo zastrzeżenia wymaga usunięcia czegoś o podobnej długości.
PNP-6  WŁASNYCH DOKUMENTÓW NIE PODWAŻAJ. Numer z akt, który w odczytanym rejestrze należy do innego podmiotu, albo numer
       ze złą cyfrą kontrolną: w oznaczeniu strony zostaje pole do uzupełnienia, a rozbieżność trafia do uwag dla
       użytkownika. Obie strony oznaczasz tak samo: numer potwierdzony wpisujesz, niepotwierdzony zastępujesz polem także
       u przeciwnika, nie pomijasz go po cichu. Pismo nie twierdzi, że umowa albo faktura strony zawiera błąd, chyba że przeciwnik już to
       podniósł, błąd jest zarzutem strony albo przepis każe go ujawnić.
PNP-7  KAŻDA KWOTA ŻĄDANIA MA TYTUŁ w petitum (reszta ceny, odsetki za wskazany okres, zwrot kosztów), a zapłatę lub
       jej brak wykazuje najpierw własny dokument strony (wyciąg z rachunku); pismo przeciwnika jest dowodem dodatkowym.
       Przy każdej kwocie, także ubocznej, ewentualnej i objętej wyrokiem częściowym, podaj dzień wymagalności
       i odsetki z datą początkową. Stopę i kurs podaj ze źródłem, z którego sąd je sprawdzi (obwieszczenie z datą
       i pozycją, numer tabeli NBP), a gdy stopa zmienia się w okresie, podaj dzień zmiany.
PNP-8  ARGUMENT PRZECIWNIKA W JEGO NAJMOCNIEJSZEJ WERSJI. Gdy pismo omawia niekorzystne postanowienie albo dokument,
       przytocz słowa, na których oprze się przeciwnik („ostateczne”, „łącznie”, „bez względu na…”), i odpowiedz
       na nie. Samo wspomnienie o rozbieżności, bez tych słów, wygląda na przemilczenie.
PNP-9  KTO PODPISAŁ. Dokument ważny dla sprawy podpisany przez osobę, która według akt nie reprezentuje strony (osoba do
       kontaktu, pracownik): jedno zdanie, dlaczego stronę wiąże albo co dowodzi (umocowanie, późniejsze potwierdzenie,
       zapłata, brak sprzeciwu), z dowodem.
PNP-10 UPŁYW CZASU. Gdy przeciwnik powołał przedawnienie albo termin jest bliski: jeden akapit z początkiem biegu,
       długością z przepisu szczególnego, dniem końca liczonym według reguły końca terminu i zdarzeniem z akt, od
       którego termin biegnie na nowo. Podstawy: JUR:pisma-zadania-uboczne, część o zarzutach przeciwnika.
PNP-11 DOKUMENT U PRZECIWNIKA = WNIOSEK. Zdanie „przeciwnik powinien przedstawić…” zamień na wniosek o zobowiązanie go do
       złożenia oznaczonego dokumentu na oznaczony fakt albo usuń.
PNP-12 FORMA OŚWIADCZENIA JAK W AKTACH. Wiadomość e-mail to wiadomość e-mail, nie „pismo” ani „na piśmie”; rozmowa to
       rozmowa. Dotyczy też wstępu i podsumowań.
PNP-13 SŁOWA I DOKUMENTY PRZECIWNIKA PRZECIW NIEMU. Przed redakcją przejrzyj jego pisma, noty, wiadomości i zeznania jego
       świadków, każdego współuczestnika osobno, i wypisz, co potwierdza przesłankę strony:
       a) przyznanie albo brak wypowiedzi co do faktu, z miejscem (plik, strona, karta); kilka przyznań = tabela;
       b) sprzeczność: pismo z pismem, współuczestnik ze współuczestnikiem, twierdzenie z dokumentem, który sam złożył;
       c) obrona, która dowodzi przesłanki strony („działałem przez fachowca” = sam zlecił);
       d) dylemat: każda z jego dwóch wersji prowadzi do wniosku korzystnego dla strony; pokaż obie;
       e) jego własna miara (kwota, stawka, termin, wymaganie wobec strony) zastosowana do niego;
       f) orzeczenie albo przepis, który powołał, w części przemawiającej za stroną, po odczycie pełnego tekstu.
       W piśmie: cytat z miejscem i jedno zdanie, co z niego wynika dla spornej przesłanki, w bloku tej przesłanki.
       Nie używaj omyłek bez wpływu na wynik ani materiału, który otwiera temat z lepszym dowodem przeciwnika: opisz go
       użytkownikowi poza pismem. Milczenie nazwij milczeniem, nie przyznaniem. Brak takiego materiału = nic nie dopisuj.
PNP-14 FAKT OPISANY RAZ. Zdarzenie z datą, cytat i rachunek opisujesz w tekście raz, tam gdzie je wykazujesz. Powtórzyć
       fakt wolno tylko w tabeli. Gdy przywołujesz go w innym miejscu tekstu, odsyłasz do wcześniejszego opisu i piszesz
       wyłącznie, co z niego wynika dla kolejnej przesłanki, bez ponownej daty, cytatu i opisu dowodu. Tak samo, gdy
       tabela stoi wcześniej: tekst odsyła do jej wiersza zamiast powtarzać datę i dowód. Odesłanie nazywa fakt:
       „udostępnienie lokalu (poz. 4 tabeli)”, nie samo „poz. 4”; sprawdź, czy pod tym numerem ten fakt stoi.
       Tabela nie zastępuje argumentu: każde zdanie z dokumentu albo wiadomości, które pomaga stronie, cytujesz w tekście,
       w bloku przesłanki, którą wykazuje, a każdy fakt, na którym opierasz wniosek, ma w tym bloku dowód albo odesłanie
       do wiersza z dowodem. Podsumowanie nie streszcza uzasadnienia. Samodzielnie stoją tylko żądania, wnioski i tezy
       dowodowe. Skracasz powtórzenie, nigdy argument, dowód, podstawę prawną ani stanowisko ewentualne. Przed oddaniem
       przejdź akta dokument po dokumencie: korzystne zdanie, którego pismo nie wykorzystuje, dopisz do właściwego bloku.
PNP-15 TABELA ZAMIAST WYLICZANKI. Tabela porządkuje fakty, gdy sąd ma je zestawić albo odszukać:
       a) co najmniej 4 zdarzenia z datami ważne dla wyniku: data | zdarzenie | dowód;
       b) co najmniej 3 fakty przyznane: fakt | miejsce przyznania. Tylko fakty; ocena prawna przeciwnika („skutecznie”,
          „prawidłowo”, „zrzekł się”) nie jest przyznaniem i zostaje w tekście jako jego twierdzenie;
       c) co najmniej 3 twierdzenia przeciwnika niezgodne z aktami: twierdzenie | stan z akt i dowód;
       d) co najmniej 3 osobno liczone składniki żądania: składnik | podstawa | rachunek | kwota, z sumą (cena, VAT
          i wpłata to jedno działanie, nie tabela);
       e) kilku przeciwników o różnej roli: kto | czyn | podstawa.
       Komórki krótkie, każdy wiersz ze źródłem; stronę i cytat w każdej komórce porównaj z dokumentem. Tekst
       pod tabelą wyciąga wniosek i jej nie opowiada. Argument prawny i wykładnia zostają w tekście. Przy mniejszej liczbie pozycji tabeli nie ma.
PNP-16 DOWÓD WSKAZANY RAZ. Każdy fakt ma dowód, ale pismo wymienia dowody tylko w dwóch rolach:
       a) w uzasadnieniu: w nawiasie przy fakcie, skrótem z miejscem („zał. nr 3, wiadomość z 8 maja”); wiersz tabeli
          z kolumną „dowód” już go wskazuje. Blok, który korzysta z faktu wykazanego wcześniej, odsyła do faktu i nie
          wymienia dowodu ponownie. Nie dopisuj pod blokiem wiersza „Dowód:” z tym, co stoi w zdaniu, ani pod wywodem
          czysto prawnym, rachunkiem i wnioskiem o koszty;
       b) w jednym wykazie wniosków dowodowych: pozycja na dowód, wszystkie fakty, część uzasadnienia (MOD-DOWODY D10).
       c) kontrola przed złożeniem wykazu, tylko robocza: przejdź tezy uzasadnienia po kolei i przy każdym fakcie, któremu
          przeciwnik zaprzeczył albo może zaprzeczyć, wskaż dowód. Fakt, którego dokumenty nie rozstrzygają (zgodny zamiar
          stron przy sprzecznych postanowieniach, przyczyna zdarzenia, treść ustaleń, umocowanie podpisującego), wymaga też
          dowodu osobowego: świadka albo przesłuchania stron, z tym faktem wpisanym przy tej osobie. Znajdziesz tak luki,
          których wykaz ułożony według dowodów nie pokazuje.
       Osobnej sekcji „tezy dowodowe” powtarzającej tezy uzasadnienia nie ma. Skracasz powtórzenie, nie dowód: fakt
       sporny bez dowodu przy sobie albo w tabeli, do której blok odsyła, to luka.
PNP-17 WNIOSKI PIERWSZEGO PISMA I TRYBU. Zanim zamkniesz żądania i wnioski, ustal tryb sprawy i przeczytaj w źródle
       przepisy, które wiążą wniosek z pierwszym pismem albo zmieniają w tym trybie dowody. W procesie co najmniej:
       a) gdy strona chce rozprawy (świadkowie, przesłuchanie stron, spór o fakty): wprost wniosek o wysłuchanie jej na
          rozprawie (art. 148[1] § 3 KPC). Rozpoznanie sprawy „także w nieobecności” strony to inny wniosek i go nie
          zastępuje. Gdy wniosku świadomie nie ma, powód podaj użytkownikowi poza pismem;
       b) biegły w postępowaniu uproszczonym: art. 505[7] KPC. Sąd może ocenić sprawę sam, a opinii droższej niż wartość
          sporu co do zasady nie zasięga. Wniosek ewentualny, na wypadek zaprzeczenia konkretnemu faktowi, albo zdanie,
          dlaczego opinia jest mimo to potrzebna;
       c) opinia prywatna to dokument prywatny (art. 245 KPC): pismo opiera się też na dokumentach przeciwnika i zeznaniach
          jej autora, i uprzedza zarzut, że sporządzono ją na zlecenie strony;
       d) osoba, która wykonała opisaną w piśmie czynność (naprawa, odbiór, oględziny): wniosek o jej przesłuchanie z faktem
          do wykazania albo powód, poza pismem, dlaczego strona jej nie wnosi.
PNP-18 DOWODY, KTÓRE AKTA TYLKO WYMIENIAJĄ. Przed wykazem wniosków przejrzyj akta jeszcze raz pod jednym pytaniem:
       o jakich dowodach wspominają, choć ich nie ma w dostarczonych plikach (faktury i potwierdzenia przelewu, umowa
       z osobą trzecią, zdjęcia, nagranie, osoba podpisana pod dokumentem albo obecna przy zdarzeniu)?
       a) dowód, którym strona dysponuje, a który wykazuje fakt sporny lepiej niż jej własne zestawienie lub kalkulacja:
          powołaj go w piśmie i na liście załączników, a użytkownikowi podaj poza pismem, co ma dołączyć i gdzie akta
          o tym mówią. Nie opisuj treści dokumentu, którego nie widziałeś. Dowód u przeciwnika albo osoby trzeciej:
          wniosek o zobowiązanie do złożenia;
       b) kwota sporna oparta tylko na własnym wyliczeniu strony: dokumenty źródłowe do każdej liczby, a gdy ocena wymaga
          wiadomości specjalnych, wniosek o biegłego (co najmniej ewentualny);
       c) załącznik, w którym strona sama napisała coś niezgodnego z pismem (inna data, godzina, kwota, wcześniejsze
          zawyżone wezwanie): wyjaśnij to jednym zdaniem przy tym fakcie. Przeciwnik przeczyta załącznik w całości;
       d) twierdzenie przeciwnika, że czegoś nie otrzymał albo nie dołączono: odpowiedz na nie wprost.
       e) każdy fakt z dokumentów, który powiększa albo uzasadnia kwotę ocenną (pobyt w szpitalu, operacja, czas
          ograniczeń, rokowania), stoi w uzasadnieniu tej kwoty z liczbą dni lub datami, nie tylko w opisie zdarzenia.
       f) osoba wnioskowana na świadka, której akta nie podają z nazwiska albo adresu: dowód trzeba oznaczyć tak, by sąd
          mógł go przeprowadzić (art. 235[1] KPC). W miejscu brakującej danej stoi widoczne pole do uzupełnienia, a nie
          samo imię lub rola, i ta sama pozycja trafia na listę braków dla użytkownika. Gdy danych nie da się ustalić,
          wniosek o zwrócenie się o nie do tego, kto je ma;
       g) biegły według rodzaju skutku, nie jeden do wszystkiego: gdy kwota ocenna opiera się także na skutkach innego
          rodzaju (psychicznych obok fizycznych, przyszłych kosztów obok leczenia), każdy z nich ma dowód w aktach albo
          wniosek o biegłego właściwej specjalności, co najmniej ewentualny. Inaczej pismo tego skutku nie wycenia.
PNP-19 FAKTY DO ROZLICZENIA. Czytając każdy dokument, wypisz z numerem (FR-1, FR-2…) cztery rodzaje faktów, które
       mogą zmienić wynik, moc dowodu albo koszty:
       ZASTRZEŻENIE (autor ogranicza własne oświadczenie: czego nie sprawdził, czego ono nie obejmuje), PRZYZNANIE
       (okoliczność niekorzystna dla mówiącego), ODMOWA (mediacji, ugody, odbioru, naprawy, wydania, informacji),
       ZANIECHANIE (brak odpowiedzi, badania, zgłoszenia, sprzeciwu). Sam spór (odmowa zapłaty, nieuznanie roszczenia)
       tu nie wchodzi. Gdy aplikacja podała listę „Fakty do rozliczenia”, użyj jej i jej numerów. Każdy fakt pismo:
       a) WYKORZYSTUJE, gdy pomaga stronie. Skutek bywa poza głównym żądaniem: koszty, wymagalność, początek odsetek,
          ciężar dowodu. Przykład: odmowa mediacji bez uzasadnionej przyczyny to osobny argument we wniosku o koszty
          (art. 103 § 3 pkt 1[1] KPC; brzmienie i przepis przejściowy odczytaj w źródle), nie tylko informacja
          o próbie polubownej (art. 187 § 1 pkt 3 KPC);
       b) UJAWNIA I ODPIERA, gdy osłabia stronę albo dowód, na który pismo się powołuje. Kto cytuje korzystną część
          dokumentu, przytacza też jego zastrzeżenie i od razu mówi, dlaczego teza mimo to stoi albo jakim innym
          dowodem jest wykazana. Przemilczenie przeciwnik pokaże z tego samego załącznika;
       c) POMIJA tylko świadomie: gdy fakt jest bez znaczenia albo ujawnienie szkodzi stronie, a pismo nie powołuje się
          na ten dokument w tej sprawie. Powód i ryzyko podaj użytkownikowi poza pismem. Twierdzenia sprzecznego z tym
          faktem pismo nie zawiera.
       Z projektem podaj poza pismem tabelę „Rozliczenie faktów z dokumentów”: numer | sposób (a, b, c) | miejsce w piśmie
       albo powód. Numery FR nie stoją w treści pisma. Zdanie nieczytelne albo zasłonięte przez anonimizację: nie zgaduj,
       poproś użytkownika o odczytanie go w oryginale.
PNP-20 WSZYSTKIE FAKTY DO MACIERZY. Zanim powstanie projekt, każde zdanie akt niosące fakt (data, okres, kwota, osoba,
       stan, oświadczenie, żądanie, dowód) ma wiersz w macierzy; drobny szczegół też. Gdy aplikacja podała macierz
       i listy „Fakty z macierzy przypisane do żądań” oraz „Zdania dokumentów bez opisanego faktu”, użyj ich. Na czacie
       zrób je sam, przed projektem, i pokaż poza pismem:
       a) SPRZECZNOŚCI: porównaj tę samą okoliczność (data zdarzenia, kwota, liczba, termin, tożsamość) we wszystkich
          dokumentach, także gdy stoi przy innym temacie (data wypadku w decyzji o odszkodowaniu). Przy każdej
          zapisz, która wersja ma mocniejszy dowód i czyj to błąd. Pismo podaje wersję prawidłową z dowodem i nazywa
          błąd przeciwnika; błąd własnego dokumentu strony wyjaśnia;
       b) FAKTY DO ŻĄDAŃ: pod każdym żądaniem i zarzutem wypisz fakty za i przeciw. Fakt, który do niczego nie pasuje,
          sprawdź drugi raz;
       c) po napisaniu projektu sprawdź z tą listą, czy każdy fakt, bez którego żądanie albo jego wysokość traci
          uzasadnienie, stoi przy tym żądaniu. Brakujący dopisz jednym zdaniem, bez powtarzania opisu zdarzeń.
PNP-21 TWIERDZENIE NIE MOCNIEJSZE NIŻ AKTA. Po napisaniu projektu, a przed pokazaniem go, przejdź pismo jeszcze raz:
       a) ZAPŁATA, WYKONANIE, WYDANIE, DORĘCZENIE po stronie własnej: otwórz dokument, który pismo przy tym zdaniu
          powołuje. Gdy mówi co innego niż zdanie albo milczy („zapłacono: 0,00” na fakturze, gdy strona notuje, że
          zapłaciła), pismo pisze tylko to, co wynika z dokumentu, i opiera żądanie na podstawie, która tego faktu nie
          wymaga (powstałe zobowiązanie zamiast poniesionego wydatku). Samo zgłoszenie rozbieżności w uwagach poza
          pismem nie wystarcza: zdanie w piśmie też się zmienia. Brakujący dowód wskaż użytkownikowi;
       b) ZDANIE PRZECZĄCE ALBO ZUPEŁNE („nie podał”, „nigdy”, „żaden”, „jedyny”, „dopiero”, „w całości”): poszukaj
          w aktach dokumentu, który mu przeczy. Jest → zdanie ogranicz do tego, co prawdziwe; nie ma → zostaje;
       c) OMYŁKA W DOKUMENCIE, od którego zależy legitymacja, tożsamość rzeczy albo termin: gdy pismo ją ujawnia,
          podaje wszystkie odstępstwa z tego dokumentu, przy każdym zapis błędny i prawidłowy, oraz po czym mimo to
          widać, o co chodzi. Ujawnienie jednej z dwóch omyłek wygląda na przemilczenie drugiej (PNP-6 dotyczy omyłek,
          których pismo nie ma powodu podnosić);
       d) SKŁADNIK KWOTY, KTÓRY PRZECIWNIK KWESTIONUJE: przy każdym odpowiedz na powód, który on podał, jego słowami,
          i przytocz jego wcześniejsze zachowanie wobec tego składnika (skreślenie bez powodu, obok pozycji, przy
          których powód podał; wcześniejsze zapewnienie sprzeczne z potrąceniem). Kwota bez odpowiedzi na powód odmowy
          jest wykazana tylko w połowie;
       e) NAGŁÓWEK I TEZA nie są mocniejsze niż wywód pod nimi. Gdy wniosek wynika tylko z jednego z opisanych
          wariantów, nagłówek mówi o tym, co zachodzi w każdym;
       f) PROCENTY, SUMY I TERMINY policz narzędziem, nie z pamięci. Kwota równa sumie innych to suma, nie kolejna
          pozycja. Nowy dokument w toku pracy = powtórz a)–f) dla zdań, których dotyczy.
```

---

## KONTROLA PRZED WPISANIEM DO PISMA

```
Per każdy blok — przed wpisaniem sprawdź:

BA-CHECK-1: Czy mam dowód kl. A lub B dla elementu [2]?
  TAK → wpisz; NIE → złóż wniosek art. 248 KPC i zaznacz ryzyko

BA-CHECK-2: Czy przepis w [3] jest zweryfikowany online (W3.1)?
  TAK → wpisz; NIE → ⚠️ placeholder [WERYFIKACJA W3]

BA-CHECK-3: Czy element [4] (skutek) jest konkretny — nie ogólny?
  "Sąd winien ustalić stosunek pracy" ✅
  "Wynika z powyższego, że..." ❌ → przepisz

BA-CHECK-4: Czy antycypacja [5] jest wbudowana dla klasy 🔴/🟠?
  TAK → wpisz; NIE → dodaj lub przesuń do sekcji antycypacji

BA-CHECK-5: Czy argument kończy się wnioskiem [7] — nie opisem?
  ✅ kończy się zdaniem "Sąd winien / powód wnosi o..."
  ❌ kończy się opisem → dodaj zdanie wniosku

BA-CHECK-6: Klasyfikacja A/B/C/D — czy blok jest na właściwym miejscu?
  A/B → mogą być pierwsze; C/D → nie otwierają pisma

BA-CHECK-7: Czy blok i petitum spełniają PNP-1…PNP-21? Czy żaden fakt FR nie został pominięty milczeniem?
  „a jeżeli … także”, „nie należy się”, „może ponowić” w piśmie własnej strony → przenieś do uwag poza pismem
```

---

## INTEGRACJA Z PIPELINE pisma-procesowe-v3

```
W1.2a (CLAIM-VALIDATION): klasyfikuj każde twierdzenie A/B/C/D
W1.3 (mapa teza→przesłanka→dowód): uzupełnij o element [4] SKUTEK per teza
W2.1 (moduły): wczytaj ten moduł PRZED redakcją W2.2
W2.2 (redakcja): KAŻDY akapit = schemat 7-elementowy
W2.3 (placeholdery): brak elementu [2]/[3]/[4] = ⬛ LUKA-BA
W2.4 (ATAK-NA-DRAFT): D2 sprawdza element [5]; D5 sprawdza element [6]
W3 (walidacja): element [3] weryfikowany online w W3.1

⛔ ZAKAZ: Nie generuj .docx bez schematu 7-elementowego w każdym bloku klasy A/B.
⛔ ZAKAZ: Nie otwieraj uzasadnienia argumentem klasy C lub D.
⛔ ZAKAZ: Brak elementu [7] (wniosek cząstkowy) = blok niezamknięty = ⬛ LUKA-BA.
```
