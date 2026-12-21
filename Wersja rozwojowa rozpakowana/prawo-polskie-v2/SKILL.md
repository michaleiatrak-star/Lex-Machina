---
name: prawo-polskie-v2
version: "6.183"
type: domain-router
status: production
compatibility: "live_web_lookup, cross_skill_file_read"
description: "Fasada routingu prawa polskiego: wybiera jeden z DR-01–DR-16 i przekazuje sprawę do właściwego skilla dziedzinowego; nie zawiera treści prawa materialnego."
dependencies:
  requires:
    - shared
    - prawo-polskie-moduly-v1  # 2026-12-16: druga część warstwy PL (moduły kluczy JUR:)
  # 2026-09-27e: jawna zależność (każdy skill systemu korzysta z `shared`); pole czytane przy imporcie z marketplace
changelog: |
  Wersja bieżąca: 6.183 (2026-12-21): REJESTR-ZMIAN-W-CZASIE B: 2026/1632 art. 5–6 (brzmienie nadane, nie dotychczasowe), 2026/1646 art. 7 (brak modułu rejestracji pojazdów); KOREKTY-ELI: korekty dat 2026/1412 i 2026/1733; KATALOG-TJ: UOO 2026/1730, UOHZ 2021/36
  6.182 (2026-12-21): automatyczna aktualizacja numerów t.j. z ELI 2026-12-21: Kodeks pracy 2018/917 → 2026/1245; Ministra Kultury i Dziedzictwa Narodowego w sprawie sposobu i trybu zaliczania b 2021/251 → 2026/1737; Ministra Rolnictwa i Rozwoju Wsi w sprawie kwalifikacji osób uprawnionych do zaw 2021/1033 → 2026/1732; o finansowym wsparciu rodzin i innych osób w nabywaniu własnego mieszkania 2021/403 → 2023/1296; o obronie Ojczyzny 2025/825 → 2026/1730; o ograniczeniu prowadzenia działalności gospodarczej przez osoby pełniące funkcj 2025/499 → 2026/1705 (sam numer t.j.; treść przepisów nie porównywana)
  6.181 (2026-12-19): flash DR-04: komisja lekarska ZUS, sprzeciw do komisji lekarskiej, renta z tytułu niezdolności; „potrącenie”: DR-02 (wierzytelności, oświadczenie o potrąceniu), DR-03 (potrącenie pieszego, kierowca uciekł), DR-04 (z wynagrodzenia, z wypłaty, z emerytury); ROUTING-MAP: moduł renty FUS
  6.180 (2026-12-19): popularne sprawy: flash DR-02 (kontakty z córką/synem, Rzecznik Finansowy, reklamacja w banku, ogród działkowy), DR-03 (zakaz zbliżania, nakaz opuszczenia, ochrona świadka), DR-04 (fundusz alimentacyjny, renta socjalna, Karta Dużej Rodziny, czworo dzieci, RSU), DR-05 (Ukrainiec, status UKR), DR-12 (nieodpłatna pomoc prawna); ROUTING-MAP: 10 nowych modułów; routing-10000 bez strat
  6.179 (2026-12-19): flash DR-02: typy umów nazwanych i potoczne (umowa o dzieło, leasing, licencja, dzierżawa, sponsoring, kontraktacja, przejęcie długu, przelew, cesja, subrogacja, pośrednictwo, komis, przechowanie, przewóz, spedycja, agencja, franczyza, dożywocie, poręczenie, darowizna, ugoda, hurtownia, komisant, świadczenie wyrównawcze); flash DR-10: biuro podróży, impreza turystyczna, wycieczka, voucher turystyczny; zestaw 45 spraw umownych 45/45, routing-10000 bez strat
  6.178 (2026-12-19): flash DR-06: frazy rachunkowe (księgowość, pełna księgowość, zamknięcie ksiąg, dzień bilansowy, bilans, różnice kursowe, środki trwałe, amortyzacja, plan kont, sprawozdanie z działalności, błąd lat ubiegłych, zatwierdzenie i zmiana sprawozdania, odpis aktualizujący, informacja dodatkowa, jednostka mikro, odmowa wydania opinii, rezerwa na odprawy); zestaw 50 spraw księgowych 50/50
  6.177 (2026-12-19): flash DR-01: partia, sprawozdanie finansowe partii do PKW (regresja routing-10000 po frazie rachunkowości DR-06); jedna fraza „sprawozdanie finansowe” zamiast dwóch odmian
  6.176 (2026-12-19): JURYSDYKCJA: JUR:umowy-j22-kc-umowy-nazwane, JUR:wzory-urzedowe; flash: rachunkowość i sprawozdania finansowe (DR-06), KKS księgi (DR-03), umowy nazwane KC (DR-02); ROUTING-MAP: mod-KC-umowy-nazwane
  6.175 (2026-12-19): Routing spraw firm i podatków: DR-02 — CEIDG, działalność gospodarcza, zawieszenie/wznowienie działalności, kontrola przedsiębiorcy; DR-03 — czynny żal, fikcyjne/puste faktury, KKS; DR-06 — Krajowy System e-Faktur, PCC od pożyczki, nadpłata, beneficjent rzeczywisty, CRBR
  6.174 (2026-12-19): Routing typowych spraw rejestrowych i nieletnich (MS 2024: KW 4,6 mln, KRS 0,77 mln, nieletni 65 tys.): księdze/księgi wieczystej, wpis do KRS (Krajowy Rejestr Sądowy, S24), nieletni (demoralizacja, MOW, zakład poprawczy) — Krajowa Rada Sądownictwa bez zmian w DR-01
  6.173 (2026-12-19): Routing typowych spraw: DR-02 — komornik zajął wynagrodzenie/konto; DR-04 — orzeczenie o stopniu niepełnosprawności
  6.172 (2026-12-19): ROUTING-MAP: wiersz mod-KC-zlecenie-uslugi (DR-02, art. 734–751 KC; t.j. 2026/795 sprawdzone w ELI 2026-12-18) — naprawa F-138 check_rejestracja_modulow
  6.171 (2026-12-18): KATALOG-TJ: W-6 z wyprzedzeniem dla 2026/1618, 2026/1621, 2026/1622 (w mocy od 2026-12-19); ROUTING-MAP: migawki DR-01, DR-10, DR-12, DR-13, DR-16
  6.170 (2026-12-18): PROJEKTY-W-TOKU i ZMIANY-OD-AKTUALIZACJI odświeżone z API Sejmu (2026-12-18): ogłoszone ustawy (m.in. 2026/1600, 1609, 1709, 1713) usunięte z projektów, 24 nowelizacje ogłoszone od 2026-11-14
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md` z osobnego skilla `shared`. Lokalna sekcja adaptera poniżej jedynie go doprecyzowuje.


## ADAPTER RUNTIME — PORTABILITY (ChatGPT / Claude / inne hosty)

Ta sekcja zmienia wyłącznie sposób wykonania operacji technicznych. Routing DR-01–DR-16 i decyzja o nieduplikowaniu treści prawnej pozostają bez zmian.

1. `view prawo-polskie-v2/ROUTING-MAP.md` oznacza świeży odczyt lokalnego `ROUTING-MAP.md` tego skilla. Literalna ścieżka `/mnt/skills/user` nie jest wymagana.
2. `view <skill>/...` oznacza aktywację/odczyt wskazanego osobnego skilla przez mechanizm bieżącego hosta. Nie kopiuj DR-skilli ani `shared` do tej paczki.
3. `view shared/<plik>` oznacza świeży odczyt z kanonicznego skilla `shared`; brak obowiązkowego zasobu = fail-closed, nie substytucja pamięcią modelu.
4. `web_search` / `web_fetch` oznaczają świeżą weryfikację online przez dostępne narzędzie hosta. Dla `ROUTING-MAP.md` zachowaj istniejący reżim weryfikacji numerów Dz.U. i statusów.
5. Jeżeli ten skill zostanie wywołany bez `prawny-router-v3`, zachowaj istniejącą regułę: najpierw aktywuj router.

**Zasada nadrzędna:** instrukcje zrozumiałe i wykonalne w hoście wykonuj bez konwersji; adapter dotyczy tylko granicy runtime.

# prawo-polskie-v2 — Fasada Routera DR-01 do DR-16

## ⛔ STAŁE ZASADY WORKFLOW (odsyłacz — NIE duplikować)

> Sprawdzono 2026-07-06, zaktualizowano 2026-09-23: zasady zgłoszone przez
> użytkownika ("router→v3 pierwszy, przepisy przez ELI (nigdy z pamięci),
> HYBRID-VAL przed .docx, Karne: +kwalifikator") JUŻ są kanonicznie skodyfikowane w
> `prawny-router-v3/SKILL.md`, sekcja "PREFERENCJE UŻYTKOWNIKA (aktywne
> globalnie)" jako UP-1 do UP-5 — nie duplikuj ich treści tutaj.

Ten plik (`prawo-polskie-v2`) jest wywoływany DOPIERO z poziomu
`prawny-router-v3` (KROK 1B) — a więc UP-1..UP-5 są już aktywne, zanim
routing w tym pliku w ogóle się zacznie. Jedyne dodane tu wzmocnienie:
jeśli ten plik zostanie kiedykolwiek wywołany bezpośrednio, z pominięciem
routera (np. błąd w innym skillu) — potraktuj to jako naruszenie UP-1 i
najpierw wczytaj `prawny-router-v3/SKILL.md` zanim przejdziesz dalej.

## ⛔ DECYZJA ZAPISANA — ZAKRES `prawo-polskie-v2/krajowe/shared/PRAWO-HARDGATE.md` W TYM SKILLU

*(zapisana 2026-08-23g, flaga F-123 w `audyt-systemu-v4`. Powód zapisania, nie
tylko podjęcia: pomiar `grep -rl PRAWO-HARDGATE` wykazał tu ZERO odesłań i
zgłosił to jako lukę. Bez utrwalonej decyzji ten sam wynik wracałby jako nowe
zgłoszenie przy każdym kolejnym audycie — a każdy fałszywy alarm kosztuje tyle
co błąd przeoczony, patrz ZASADA 14 w `audyt-systemu-v4/SKILL.md`.)*

**Rozstrzygnięcie jest rozdzielne dla dwóch plików tego skilla:**

| Plik | Czy podlega PRAWO-HARDGATE | Uzasadnienie |
|---|---|---|
| `SKILL.md` (ten plik) | **NIE** | Czysta fasada routingu: kieruje do DR-skilla, nie twierdzi niczego o treści prawa — nie podaje przesłanek, terminów ani skutków. Bramka przed cytowaniem przepisu odpala się w DR-skillu, czyli w miejscu, w którym przepis faktycznie pada. Wpisanie jej także tutaj byłoby duplikacją bez zysku (CHECKLIST-DEDUP). |
| `ROUTING-MAP.md` | **TAK, w zakresie ograniczonym** | ⚠️ Ten plik **nie jest** czystą fasadą: nosi numery Dz.U., roczniki, pozycje i statusy tekstów jednolitych. To są weryfikowalne twierdzenia o stanie prawnym, a błędny numer propaguje się dalej w każdą sprawę, która przez ten routing przejdzie (klasa błędu F-82: numer należący do innego aktu o pokrewnym tytule). |

**Reżim dla `ROUTING-MAP.md`** — nie pełna bramka cytowania, lecz reżim mapy:
`audyt-systemu-v4` FAZA 3 (A–D) + ZASADA 8 (weryfikuj NUMER niezależnie od
zgodności NAZWY) + REGUŁA 3 HARDGATE-AUDYT (synchronizacja z lokalnymi
`MAPA-AKTOW.md` i mapą centralną Dz.U.). Numer wpisany do tego pliku bez
weryfikacji w Rzędzie 1/2 jest naruszeniem tego reżimu.

⛔ **Wyzwalacz zmiany decyzji.** Jeżeli do któregokolwiek pliku tego skilla
trafi kiedykolwiek twierdzenie o TREŚCI prawa — przesłanka, termin, właściwość
sądu, skutek procesowy, cokolwiek poza nazwą aktu, jego numerem i wskazaniem
modułu — decyzja wygasa z automatu i `view prawo-polskie-v2/krajowe/shared/PRAWO-HARDGATE.md`
staje się obowiązkowe. Zakres „tylko routing" jest warunkiem tej decyzji, nie
jej trwałą cechą.

---

## Zasada

```
prawny-router-v3
    ↓ KROK 1B (identyfikacja dziedziny)
prawo-polskie-v2 (ten plik — routing)
    ↓
DR-skill właściwy (np. dr-04-Prawo-Pracy-ZUS-Swiadczenia)
    ↓
moduł aktu prawnego (np. modules/mod-KP-prawo-pracy.md)
```

Nie ładuj wszystkich DR-skills naraz. Wczytaj JEDEN pasujący.

## Centralna mapa routingu

```
view prawo-polskie-v2/ROUTING-MAP.md
```

## Routing błyskawiczny

| Fraza / temat sprawy | DR-skill |
|---|---|
| Konstytucja, TK, Trybunał Konstytucyjny, ustrój, skarga konstytucyjna, referendum, Rzecznik Praw Obywatelskich, mandat posła, mandat senatora, stan wyjątkowy, stan wojenny, stan klęski żywiołowej, partia polityczna, partia nie złożyła, sprawozdania finansowego do PKW, sprawozdanie finansowe partii, Państwowa Komisja Wyborcza, ustawa o Sądzie Najwyższym, Izba Kontroli Nadzwyczajnej, KRS, Sejm, Senat, Prezydent RP, weto, podpisanie ustawy, immunitet, wotum nieufności, inicjatywa ustawodawcza, źródła prawa, hierarchia aktów prawnych, umowa międzynarodowa a ustawa, przepisy przejściowe, specustawa, niedziałanie prawa wstecz, Rada Ministrów, uchwała Sejmu, wybory do Sejmu, wybory parlamentarne, wybory prezydenckie, protest wyborczy, ustrój sądów, sędzia Sądu Najwyższego, kadencja Sejmu, kadencja, kontrasygnata, ratyfikacja, ustawa zasadnicza, zmiana konstytucji, wolności obywatelskie, prawa obywatelskie, rozporządzenie ministra, delegacja ustawowa, Trybunał Stanu, Marszałek Sejmu, Krajowa Rada Sądownictwa, proces legislacyjny, projekt ustawy, Dziennik Ustaw, vacatio legis, obywatelski projekt ustawy, komitet inicjatywy ustawodawczej, poseł, senator, wybory samorządowe a konstytucja, zgodność ustawy z Konstytucją, działa wstecz, wsteczne działanie ustawy, przegłosowali ustawę, uchwalenie ustawy, komisja sejmowa, posłowie, posłanka, rozporządzenie wykraczające poza ustawę, przepisy wprowadzające, prawo intertemporalne | `dr-01-Ustroj-Konstytucyjny-i-Zrodla-Prawa` |
| Umowa, umowa zlecenia, zleceniodawca, zleceniobiorca, wypowiedzenie zlecenia, klauzula umowna, ograniczenie odpowiedzialności, wyłączenie odpowiedzialności, utracone korzyści, odszkodowanie, zadośćuczynienie, KC, spadek, zachowek, testament, dziedziczenie, alimenty, ojcostwo, ustalenie ojcostwa, zaprzeczenie ojcostwa, rozwód, separacja, władza rodzicielska, kontakty z dzieckiem, najem, czynsz, eksmisja, lokator, rękojmia, reklamacja, konsument, kredyt, frankowy, deweloper, wspólnota mieszkaniowa, nieruchomość, służebność, zasiedzenie, dobra osobiste, spółka, upadłość, upadłość konsumencka, windykacja, windykator, dług, zapłata, fundacja rodzinna, księga wieczysta, księgi wieczystej, księdze wieczystej, wpis hipoteki, odmowa wpisu, wpis do KRS, wniosek do KRS, zgłosić do KRS, zmiana wpisu w KRS, referendarz w KRS, Krajowy Rejestr Sądowy, rejestr przedsiębiorców, S24, chwilówka, parabank, kaucja, wyprowadzka, przedawnienie roszczenia, faktura, pies, pogryzienie, zwierzę, spółka cywilna, spółka jawna, uchwała wspólników, zgromadzenie wspólników, walne zgromadzenie, uchwała zarządu, hipoteka, ubezpieczyciel, sąsiad, dział spadku, podział majątku, majątek wspólny, rozdzielność majątkowa, odwołanie darowizny, wada prawna, wada fizyczna, kontakty z wnukiem, ubezwłasnowolnienie, wspólnik, sprzeciw od nakazu zapłaty, pozew o zapłatę, umowa deweloperska, umowa najmu, umowa najmu na czas określony, umowa najmu na czas nieokreślony, użytkowanie wieczyste, współwłasność, zniesienie współwłasności, odpowiedzialność deliktowa, zwrot pożyczki, pożyczka, poręczenie, weksel, gwarancja, przewoźnik bagaż, kontakty z wnukami, zepsuł się, sklep odsyła, naprawa gwarancyjna, wadliwy towar, usługi remontowe, reklamować towar, reklamować wadliwy, wspólnota, zarząd wspólnoty, egzekucja komornicza, zajęcie rachunku, zajęcie wynagrodzenia, egzekucja z wynagrodzenia, komornik zajął, zajął wynagrodzenie, zajął pensję, zajął konto, zajął rachunek, kwota wolna od zajęcia, skarga na czynność komornika, skarga na komornika, uprowadzenie dziecka, wywiózł dziecko, wywiozła dziecko, zabrał dziecko za granicę, powództwo przeciwegzekucyjne, zwolnienie spod egzekucji, SLAPP, debata publiczna, pozew zastraszający dziennikarza, bezpieczeństwo produktu, produkt niebezpieczny, GPSR, Safety Gate, wyczerpanie sumy gwarancyjnej, servicer, nabywca kredytu, sprzedaż kredytu, kredyt nieobsługiwany, OIPE, PEPP, przepisy wprowadzające, prawo intertemporalne, działalność gospodarcza, działalności gospodarczej, CEIDG, zawieszenie działalności, zawiesić działalność, wznowienie działalności, wykreślenie z CEIDG, kontrola przedsiębiorcy, kontroli przedsiębiorcy, odwołanie darowizny, odwołać darowiznę, rażąca niewdzięczność, rażącej niewdzięczności, umowa użyczenia, użyczyłem, zgubił przesyłkę, zaginęła przesyłka, uszkodzona przesyłka, odpowiedzialność przewoźnika, spedytor, hotel nie odpowiada, z pokoju hotelowego, komis sprzedał, umowa o dzieło, umowa leasingu, leasing, umowa licencyjna, umowa dzierżawy, umowa sponsoringu, sponsoring, umowa kontraktacji, kontraktacja, przejęcie długu, przelew wierzytelności, cesja, umowa pośrednictwa, pośrednik nieruchomości, umowa o udział w imprezie turystycznej, umowa komisu, umowa przechowania, umowa sprzedaży, umowa przewozu, umowa spedycji, umowa agencyjna, umowa franczyzy, umowa przekazu, umowa dożywocia, umowa poręczenia, umowa darowizny, umowa ugody, umowa spółki cywilnej, komisant, świadczenie wyrównawcze, w zamian za opiekę, hurtownia, nie dostarcza, zamówiłem wykonanie, stolarz, subrogacja, przystąpienie do długu, wstąpienie w prawa wierzyciela, utrudnia kontakty, kontakty z córką, kontakty z synem, Rzecznik Finansowy, Rzecznika Finansowego, reklamacja w banku, reklamacja do banku, bank odrzucił reklamację, ogród działkowy, ogródek działkowy, działkowiec, wypowiedzenie działki, potrącenie wierzytelności, wzajemnej wierzytelności, oświadczenie o potrąceniu, zarzut potrącenia | `dr-02-Prawo-Cywilne-Rodzinne-Gospodarcze` |
| Przestępstwo, KK, KPK, wykroczenie, nieletni, nieletniego, demoralizacja, czyn karalny, młodzieżowy ośrodek wychowawczy, młodzieżowym ośrodku wychowawczym, zakład poprawczy, sąd dla nieletnich, mandat, stalking, przemoc, cyberprzestępstwo, pobicie, kradzież, oszustwo, nietrzeźwy, po alkoholu, prokurator, śledztwo, akt oskarżenia, pokrzywdzony, areszt, niebieska karta, groźby karalne, zniesławienie, znieważenie, punkty karne, prawo jazdy, oszukany, przywłaszczenie, sprzeniewierzenie, fałszerstwo, podrobienie podpisu, zatarcie skazania, Krajowy Rejestr Karny, wypadek drogowy, narkotyki, marihuana, podrobić podpis, sfałszować, pijany kierowca, KKS, karny skarbowy, groźby, grozi śmiercią, nękanie, warunkowe przedterminowe zwolnienie, odroczenie wykonania kary, dozór elektroniczny, kara pozbawienia wolności, przesłuchanie w charakterze podejrzanego, podejrzany, oskarżony, wyłudzenie, metoda na wnuczka, metoda na policjanta, przemoc domowa, znęcanie, jazda bez uprawnień, bez prawa jazdy, niealimentacja, prywatny akt oskarżenia, zawiadomienie o przestępstwie, nadużycie zaufania, korupcja, łapówka, porwanie rodzicielskie, przepisy wprowadzające, prawo intertemporalne, czynny żal, fikcyjne faktury, puste faktury, karny skarbowy, kodeksu karnego skarbowego, nieprowadzenie ksiąg, nieprowadzenie ksiąg rachunkowych, nierzetelnie prowadzi księgę, nierzetelne prowadzenie ksiąg, zakaz zbliżania, zakaz zbliżania się, nakaz opuszczenia mieszkania, ochrona świadka, ochrona pokrzywdzonego, potrącenie pieszego, potrącił pieszego, potrącony pieszy, kierowca uciekł, ucieczka z miejsca wypadku | `dr-03-Prawo-Karne-Wykroczenia-Egzekucja` |
| Wypowiedzenie, KP, umowa o pracę, stopień niepełnosprawności, stopniu niepełnosprawności, orzeczenie o niepełnosprawności, orzekanie o niepełnosprawności, stosunek pracy, pracodawca, zwolnienie dyscyplinarne, mobbing, nadgodziny, urlop, sąd pracy, wypadek przy pracy, zakaz konkurencji, umowa zlecenie, minimalna stawka godzinowa, stawka godzinowa, ZUS, zasiłek, L4, zwolnienie lekarskie, macierzyński, emerytura, renta, KRUS, PFRON, pomoc społeczna, dyskryminacja płacowa, choroba zawodowa, świadectwo pracy, czas pracy, 800 plus, świadczenie wychowawcze, PIP, inspekcja pracy, odprawa, bezrobotny, wynagrodzenie, pensja, staż pracy, świadczenie rehabilitacyjne, renta rodzinna, emerytura rolnicza, urlop macierzyński, urlop rodzicielski, praca w niedziele, kodeks pracy, pracownik, zwolnienie grupowe, obniżenie wynagrodzenia, wypowiedzenie zmieniające, regulamin pracy, orzecznik ZUS, niezdolność do pracy, komisja lekarska ZUS, sprzeciw do komisji lekarskiej, renta z tytułu niezdolności, świadczenie przedemerytalne, praca w szczególnych warunkach, umowa na czas nieokreślony, umowa na czas określony, przełożony, kierownik, rencie, decyzja o rencie, szefowa, szef w pracy, przywrócenie do pracy, specjalny zespół negocjacyjny, asystencja osobista, asystent osobisty, bon senioralny, opieka długoterminowa, senior, kasa zapomogowo-pożyczkowa, KZP, przepisy wprowadzające, prawo intertemporalne, fundusz alimentacyjny, funduszu alimentacyjnego, renta socjalna, renty socjalnej, Karta Dużej Rodziny, Karty Dużej Rodziny, mama czwórki dzieci, czworo dzieci, rodzicielskie świadczenie uzupełniające, świadczenie dla matek czwórki, potrącenie z wynagrodzenia, potrącenia z wynagrodzenia, potrącił z wypłaty, potrącenie z pensji, potrącenia z emerytury | `dr-04-Prawo-Pracy-ZUS-Swiadczenia` |
| KPA, decyzja urzędu, decyzja administracyjna, SKO, WSA, NSA, bezczynność, przewlekłość, informacja publiczna, cudzoziemcy, karta pobytu, egzekucja admin., stwierdzenie nieważności decyzji, petycja, skarga kasacyjna do NSA, Samorządowe kolegium odwoławcze, postępowanie administracyjne, interes prawny, zaświadczenie, Rzecznik Praw Dziecka, zezwolenie na pracę, cudzoziemiec, ponaglenie, organ administracji, sąd administracyjny, wojewódzki sąd administracyjny, skarga kasacyjna, decyzja wojewody, wojewoda odmówił, zezwolenie na pobyt, zażalenie na postanowienie organu, wyłączenie pracownika organu, wznowienie postępowania administracyjnego, odwołanie od decyzji, kara administracyjna, administracyjna kara pieniężna, grzywna w celu przymuszenia, egzekucja administracyjna, decyzja ostateczna, organ pierwszej instancji, organ drugiej instancji, urzędnik, urząd nie odpowiada, dostęp do informacji publicznej, udostępnienie informacji publicznej, uchylenie decyzji, przywrócenie terminu do wniesienia odwołania, nie rozpatruje wniosku, rozpatrzenie wniosku, zwrot świadczenia, decyzja o zwrocie, oględziny, skarga do sądu administracyjnego, odrzucenie skargi, udostępnienie umów, udostępnienie dokumentów, starostwo, Karta Polaka, kurator oświaty, braki wniosku, uzupełnienie braków wniosku, wszczęcie postępowania administracyjnego, zawiadomienie o wszczęciu postępowania, legalizacja pobytu, skarga na bezczynność, Eurodac, odciski palców cudzoziemca, EES, System Wjazdu/Wyjazdu, przepisy wprowadzające, prawo intertemporalne, Ukrainiec, Ukrainka, status UKR, PESEL UKR | `dr-05-Prawo-Administracyjne-Sadowoadministracyjne` |
| PIT, VAT, CIT, podatki, podatek, urząd skarbowy, kontrola podatkowa, interpretacja podatkowa, ryczałt, KAS, akcyza, cło, finanse publiczne, podatek od nieruchomości, koszty uzyskania przychodu, opłata skarbowa, PCC, KSeF, biała lista, zeznanie roczne, podatek od wygranej, zeznanie podatkowe, korekta deklaracji, deklaracja VAT, odliczenie VAT, ulga na dziecko, ulga podatkowa, podatek od spadków i darowizn, podatek od darowizny, zgłoszenie darowizny, kantor, zaległość podatkowa, zaległość w podatku, zwolnienie z podatku, PIT-38, sprzedaż mieszkania a podatek, przychód, Ordynacja podatkowa, decyzja podatkowa, ryczałt od najmu, kontrola celno-skarbowa, rozliczenie najmu, wynajem krótkoterminowy, koszty w działalności, darowizna od rodziny, otrzymałem darowiznę, darowizna od rodziców, biuro rachunkowe, OKI, osobiste konto inwestycyjne, podatek od wartości aktywów, SInF, rejestr rachunków bankowych, Filar II, podatek wyrównawczy, GloBE, Pillar 2, przepisy wprowadzające, prawo intertemporalne, Krajowy System e-Faktur, podatek od czynności cywilnoprawnych, PCC od pożyczki, nadpłata, nadpłaty, stwierdzenie nadpłaty, beneficjent rzeczywisty, beneficjenta rzeczywistego, CRBR, Centralny Rejestr Beneficjentów Rzeczywistych, sprawozdanie finansowe, księgi rachunkowe, ksiąg rachunkowych, rachunkowość, rachunkowości, inwentaryzacja, dowody księgowe, dokumenty księgowe, polityka rachunkowości, rok obrotowy, roku obrotowego, KPiR, księga przychodów i rozchodów, JPK, biegły rewident, badanie sprawozdania, księgowość, pełna księgowość, zamknięcie ksiąg, zamknięte księgi, dzień bilansowy, bilans, różnice kursowe, środki trwałe, amortyzacja, plan kont, sprawozdanie z działalności, błąd lat ubiegłych, zatwierdzenie sprawozdania, odpis aktualizujący, informacja dodatkowa, jednostka mikro, odmowa wydania opinii, rezerwa na odprawy, zmiana sprawozdania | `dr-06-Podatki-Finanse-Publiczne-AML` |
| Przetarg, KIO, PZP, zamówienie, fundusze UE, notariat, zamówienie publiczne, partnerstwo publiczno-prywatne, PPP, akt notarialny, zamawiający, wykonawca w przetargu, najkorzystniejsza oferta, wadium, tryb podstawowy, koncesja na roboty, NIK, Najwyższa Izba Kontroli, RIO, regionalna izba obrachunkowa, dyscyplina finansów publicznych, dotacja unijna, dofinansowanie z funduszy europejskich, oferta przetargowa, SWZ, specyfikacja warunków zamówienia, odwołanie do KIO, zamówienie z wolnej ręki, podwykonawca, korekta finansowa, instytucja zarządzająca, beneficjent, wniosek o płatność, waloryzacja wynagrodzenia, konsorcjum, JEDZ, samooczyszczenie, rażąco niska cena, próg bagatelności, próg unijny, unieważnienie postępowania o udzielenie zamówienia, wykluczenie wykonawcy, odrzucenie oferty, termin realizacji umowy, realizacja zamówienia, przepisy wprowadzające, prawo intertemporalne | `dr-07-Zamowienia-Publiczne-Fundusze-UE` |
| Gmina, powiat, JST, związek metropolitalny, metropolia, GZM, Metropolia Pomorska, MPZP, miejscowy plan, warunki zabudowy, uchwała, radny, wójt, burmistrz, prawo lokalne, samorząd, referendum lokalne, odwołanie burmistrza, odwołanie wójta, strefa płatnego parkowania, rada gminy, renta planistyczna, odszkodowanie planistyczne, plan miejscowy, sołectwo, sołtys, budżet obywatelski, mienie komunalne, akt prawa miejscowego, dziennik urzędowy województwa, prezydent miasta, starosta, sejmik, uchwała krajobrazowa, skarga na wójta, skarga na działalność wójta, droga powiatowa, droga gminna, obywatelska inicjatywa uchwałodawcza, dodatek mieszkaniowy, regulamin utrzymania czystości, opłata za śmieci, opłata za odpady, nadzór wojewody, rozstrzygnięcie nadzorcze, nieważność uchwały, skarga na uchwałę, odśnieżanie chodnika, rada miasta, mieszkańcy gminy, odwołać burmistrza, odwołać wójta, przepisy wprowadzające, prawo intertemporalne | `dr-08-Samorzad-Terytorialny-Prawo-Lokalne` |
| Budowa, pozwolenie na budowę, samowola, PINB, nadzór budowlany, środowisko, odpady, energia, fotowoltaika, transport, szkody łowieckie, łowiectwo, obwód łowiecki, wywłaszczenie, ZRID, inwestycja kluczowa, kluczowe inwestycje infrastrukturalne, port zewnętrzny, elektrownia jądrowa, Czyste Powietrze, zwrot dotacji WFOŚiGW, wycinka drzew, farma wiatrowa, decyzja środowiskowa, charakterystyka energetyczna, system kaucyjny, pozwolenie na użytkowanie, odbiór budynku, usunięcie drzewa, URE, taryfa za prąd, polowanie, myśliwy, koło łowieckie, droga publiczna, pozwolenie wodnoprawne, studnia, prawo geologiczne, kopalina, konserwator zabytków, zabytek, geodeta, rozgraniczenie, Natura 2000, BDO, nadzór budowlany, prawo budowlane, zgłoszenie budowy, wiata, altana, zmiana sposobu użytkowania, odległość od granicy działki, zrzut ścieków, zanieczyszczenie rzeki, emisja, pompa ciepła, przyłączenie do sieci, operator sieci, sieć gazowa, OZE, elektrownia słoneczna, mikroinstalacja, przewóz osób, licencja na przewóz, taksówka, transport drogowy, las, wycinka lasu, linia energetyczna, służebność przesyłu, ferma, uciążliwość zapachowa, budowa domu letniskowego, inspektor nadzoru budowlanego, wstrzymanie budowy, legalizacja samowoli, nakaz rozbiórki, warunki techniczne, przewoźnik towar, list przewozowy, prawo przewozowe, CMR, list CMR, e-CMR, przewóz międzynarodowy, szkoda w transporcie, uszkodzony towar w transporcie, reklamacja przewoźnika, konwencja montrealska, zagubiony bagaż, COTIF, CIM, konosament, przerwa w dostawie prądu, farma fotowoltaiczna, kamieniołom, wibracje, biogazownia, wyciął drzewa, drzewa na granicy, zakład przemysłowy, zanieczyszcza, linia wysokiego napięcia, koncesja geologiczna, wydobywanie piasku, panele fotowoltaiczne, wycięcie drzewa, wyciąłem drzewo, wyciąłem dąb, energochłonni, odbiorca przemysłowy, działalność kosmiczna, satelita, POLSA, teren zdegradowany, Zachem, homologacja, indywidualne dopuszczenie pojazdu, TDT, przepisy wprowadzające, prawo intertemporalne | `dr-09-Budownictwo-Srodowisko-Energia-Transport` |
| Lekarz, szpital, pacjent, błąd medyczny, NFZ, apteka, farmacja, żywność, rolnictwo, rolnik, szkoła, uczeń, sport, impreza masowa, sanepid, szpital psychiatryczny, suplement diety, GIS, matura, egzamin maturalny, uczelnia, student, hodowla, weterynarz, wyroby medyczne, pielęgniarka, położna, telemedycyna, e-recepta, recepta, dokumentacja medyczna, lekarz rodzinny, przyjęcie do szpitala, skierowanie do szpitala, refundacja leczenia, produkt leczniczy, działanie niepożądane leku, rolniczy handel detaliczny, inspekcja weterynaryjna, eksperyment medyczny, badanie kliniczne, druga opinia lekarska, zakażenie szpitalne, Rzecznik Praw Pacjenta, prawa pacjenta, zdarzenie medyczne, ARiMR, dopłaty bezpośrednie, susza, gospodarstwo rolne, praktyka lekarska, działalność lecznicza, leczenie, przychodnia, zapisać do lekarza, agencja rolna, dopłaty do hektara, dopłaty rolnicze, Karta Nauczyciela, awans nauczyciela, nauczyciel w szkole, suplementy, nauczyciel ucznia, pielęgniarka środowiskowa, Krajowa Sieć Kardiologiczna, e-KOK, kardiologia, oznaczenie geograficzne, nazwa pochodzenia, produkt tradycyjny, kosmetyk, produkt kosmetyczny, przepisy wprowadzające, prawo intertemporalne, biuro podróży, impreza turystyczna, organizator turystyki, wycieczka, voucher turystyczny, agent turystyczny | `dr-10-Zdrowie-Farmacja-Zywnosc-Rolnictwo` |
| RODO, dane osobowe, ochrona danych, przetwarzanie danych, UODO, IOD, inspektor ochrony danych, wyciek danych, naruszenie ochrony danych, rejestr czynności przetwarzania, powierzenie przetwarzania, klauzula informacyjna, monitoring wizyjny, nagrywanie rozmów, wizerunek, cookies, spam, newsletter, profilowanie, KSC, NIS2, AI Act, cyberbezpieczeństwo, IP, prawo autorskie, znak towarowy, patent, wizerunek dziecka, publikacja wizerunku, ujawnienie danych, udostępnienie danych, lista dłużników z nazwiskami, podpis kwalifikowany, podpis zaufany, Digital Services Act, DSA, platforma internetowa, dostęp do danych, usunięcie danych, monitoruje, kamera, nagrywa, telemarketing, plagiat, skopiowany artykuł, autor utworu, CSIRT, incydent, atak hakerski, kryptowaluty, MiCA, dane klientów, baza klientów, hakerzy, ransomware, zaszyfrowali dane, włamanie do systemu, wzór przemysłowy, nazwa domeny, prawa do utworu, utwór muzyczny, nagranie w internecie, zdjęcie w internecie, prywatne maile, sklep internetowy dane, strona internetowa skopiowana, ochrona danych osobowych, zdjęcia uczniów, publikuje zdjęcia, nazwa marki, nazwy marki, akt o sztucznej inteligencji, AI Act, licencja na oprogramowanie, prawa do programu komputerowego, zablokowane konto w serwisie, usunięty post, skopiował kurs online, oprogramowanie sztuczna inteligencja, opublikował nagranie, przejęcie konta, przejął konto, konto na Facebooku, fałszywy profil, podszywa się, chatbot musi informować, zbiera lokalizację, przekazał moje dane, wysłał moje dane, udostępnił moje dane, sprostowanie danych, zdjęcie bez zgody, zdjęcie użyte bez zgody, Data Governance Act, altruizm danych, pośrednictwo danych, przepisy wprowadzające, prawo intertemporalne | `dr-11-Cyfrowe-Cyber-AI-Dane-IP` |
| Sąd, prokuratura, adwokat, radca, notariusz, koszty sądowe, opłata sądowa, biegły sądowy, mediacja, taksa notarialna, izba adwokacka, pełnomocnik z urzędu, opłata od pozwu, sąd polubowny, arbitraż, zapis na sąd polubowny, opłata egzekucyjna, komornik, komornik sądowy, wybór komornika, kurator sądowy, referendarz, asesor sądowy, rzecznik patentowy, doradca restrukturyzacyjny, odpowiedzialność dyscyplinarna, sędzia, koszty zastępstwa procesowego, radca prawny, ławnik, aplikacja adwokacka, aplikacja radcowska, skarga na sędziego, prezes sądu, wyłączenie sędziego, opłata od apelacji, zwolnienie od kosztów sądowych, tajemnica adwokacka, tajemnica zawodowa, postępowanie dyscyplinarne, adwokat z urzędu, nie wyznaczył rozprawy, wyznaczenie rozprawy, pełnomocnik nie informuje, mediator, biegły nie stawił się, zaginęły akta, aplikant adwokacki, aplikant radcowski, aplikacja adwokacka, aplikacja radcowska, ochrona adwokata, ochrona radcy prawnego, adwokat funkcjonariusz publiczny, radca prawny funkcjonariusz publiczny, adwokaci funkcjonariusze publiczni, nowelizacja prawa o adwokaturze, kancelaria adwokacka, tytuł adwokata, koszty pozwu, lekarz sądowy, usprawiedliwienie niestawiennictwa, przepisy wprowadzające, prawo intertemporalne, nieodpłatna pomoc prawna, nieodpłatnej pomocy prawnej, darmowa porada prawna, bezpłatna porada prawna, bezpłatna pomoc prawna | `dr-12-Sadownictwo-Prokuratura-Zawody-Prawnicze` |
| Policja, ABW, służby specjalne, informacje niejawne, wojsko, obrona, Straż Graniczna, pozwolenie na broń, poświadczenie bezpieczeństwa, retencja danych, CBA, Centralne Biuro Antykorupcyjne, straż pożarna, OSP, strażak, legitymowanie, przeszukanie, paralizator, Żandarmeria, ćwiczenia wojskowe, kwalifikacja wojskowa, karta mobilizacyjna, mobilizacja, rezerwa, żołnierz, żołnierz zawodowy, Wojska Obrony Terytorialnej, WOT, służba wojskowa, koncesja MSWiA, ochrona osób i mienia, agencja ochrony, pracownik ochrony, cofnięcie poświadczenia bezpieczeństwa, podsłuch, kontrola operacyjna, IPN, funkcjonariusz, interwencja policji, skarga na policjanta, postępowanie dyscyplinarne funkcjonariusza, dostęp służb do danych, billingi, dane telekomunikacyjne, przepisy wprowadzające, prawo intertemporalne | `dr-13-Sluzby-Bezpieczenstwo-Informacje-Niejawne` |
| Prawo UE, TSUE, EKPC, ETPC, prawo międzynarodowe, prawo prywatne międzynarodowe, prawo właściwe, europejski tytuł egzekucyjny, egzekucja za granicą, konwencja genewska, uchodźca, Karta praw podstawowych, pytanie prejudycjalne, Europejski Trybunał Praw Człowieka, rzetelny proces, Konwencja, jurysdykcja, różnych narodowości, zagraniczny wyrok, europejski nakaz zapłaty, konwencja wiedeńska, immunitet dyplomatyczny, dyplomata, mały ruch graniczny, swoboda przepływu, dyrektywa, TFUE, ONZ, Pakt Praw, arbitraż inwestycyjny, BIT, NATO, za granicą, Unia Europejska, Komisja Europejska, skarga do Komisji Europejskiej, europejski nakaz aresztowania, ENA, ekstradycja, rozporządzenie spadkowe, spadek za granicą, emerytura z zagranicy, koordynacja zabezpieczenia społecznego, formularz A1, uprowadzenie dziecka za granicę, konwencja haska, uznanie orzeczenia zagranicznego, wykonanie wyroku zagranicznego, status uchodźcy, azyl, ochrona czasowa, opóźniony lot, odwołany lot, pasażer linii lotniczej, procedura OSS, sąd zagraniczny, sankcje UE, sankcje unijne, obejście sankcji, towary podwójnego zastosowania, uznanie orzeczenia, uznać orzeczenie, rozwód za granicą | `dr-14-Prawo-UE-Miedzynarodowe-Prawa-Czlowieka` |
| Compliance, ISO, AML instytucjonalny, zamówienia obronne, sygnaliści, sygnalista, ISO 27001, ISO 37001, ISO 37301, ISO 42001, ustawa antykorupcyjna, DORA, ryzyko ICT, kodeks etyki, konflikt interesów, audyt wewnętrzny, whistleblowing, ład korporacyjny, dobre praktyki, nadużycia, szkolenia compliance, lista sankcyjna, sankcje, prezenty od dostawców, kodeks postępowania etycznego, system zarządzania zgodnością, system zarządzania bezpieczeństwem informacji, kontrola wewnętrzna, system kontroli wewnętrznej, zarządzanie ryzykiem, komitet audytu, due diligence, łańcuch dostaw, ESG, CSRD, raport zrównoważonego rozwoju, kanał zgłoszeń, zgłoszenia wewnętrzne, procedura zgłoszeń, polityka antykorupcyjna, rejestr konfliktów interesów, certyfikacja ISO, audyt zgodności, dochodzenie wewnętrzne, polityka bezpieczeństwa informacji, liście sankcyjnej, polityce antykorupcyjnej, audytor, audyt, mapa ryzyk, ryzyko braku zgodności, Europejski akt o dostępności, EAA, dostępność produktów | `dr-15-Compliance-ISO-Governance-Audyt` |
| Pismo procesowe, strategia, narzędzia, kalkulatory, e-doręczenia, portal informacyjny, odtworzenie akt, kalkulator, odsetki ustawowe, sprostowanie prasowe, prawo prasowe, wzór pisma, paszport, prasa, redakcja, kompletność pozwu, zameldowanie, meldunek, obywatelstwo, arbitraż sportowy, prawo do sądu, strategia procesowa, archiwizacja dokumentacji, plan dowodowy, wnioski dowodowe, siła dowodów, orzeczenia Sądu Najwyższego, weryfikacja sygnatury, sygnatura wyroku, podważyć opinię biegłego, argumenty na rozprawę, autoryzacja wywiadu, dziennikarz, sprostowanie artykułu, opublikować sprostowanie, nieprawdziwy artykuł, gazeta, wymeldowanie, przegląd orzecznictwa, zestawienie orzecznictwa, orzecznictwo SN, orzecznictwo Sądu Najwyższego, plan przesłuchania | `dr-16-Pisma-Strategia-Dowody-Orzecznictwo` |

## Jak wywołać DR-skill

```
view dr-[XX]-[Nazwa]/SKILL.md
# następnie:
view dr-[XX]-[Nazwa]/modules/mod-[akt].md
```

## Weryfikacja
- Teksty aktów: kanon E-1…E-5 (`prawo-polskie-v2/krajowe/shared/HIERARCHIA-ZRODEL.md`) — E-1 api.sejm.gov.pl/eli | eli.gov.pl; E-2 isap.sejm.gov.pl jako adres dla człowieka; E-3 LEX/Legalis; E-4 ArsLege
- Prawo UE: eur-lex.europa.eu
- Orzeczenia: orzeczenia.ms.gov.pl | sn.pl | nsa.gov.pl

---

## Pakiet jurysdykcji PL

- `JURYSDYKCJA.md` — dostawca jurysdykcji (język, waluta, dostawcy komponentów aplikacji) i klucze `JUR:` treści krajowej.
- `krajowe/` — moduły prawa polskiego wskazywane kluczami ze skilli wykonawczych i shared.
- `mcp-servers/` i `.mcp.json` — konektory MCP prawa polskiego (ISAP/ELI, SN, SAOS, CBOSA, KRS, biała lista VAT, CEIDG, NBP i in.); w Claude Code z pluginem `prawo-polskie-v2` startują same, instalacja w Claude Desktop: `mcp-servers/instaluj_serwery_mcp.py` (audyt, pozycja 14).

## Protokół integracji DR → prawo-polskie → audyt

### Przepływ danych (pull)

```
DR-XX/MAPA-AKTOW.md         ← źródło prawdy dla danej dziedziny
        ↓  pull przy audycie DZU
ROUTING-MAP.md               ← centralna mapa wszystkich 16 DR
        ↓  porównanie (FAZA 3 audytu)
audyt-systemu-v4/references/mapa_dzu_*.md  ← rejestr Dz.U.
```

### Jak zaktualizować po zmianie w DR-skill

1. Wczytaj zmieniony `dr-XX/MAPA-AKTOW.md`
2. Porównaj z odpowiednią sekcją `ROUTING-MAP.md`
3. Uzupełnij rozbieżności — nowe akty, zmienione t.j., nowe statusy
4. Zaktualizuj liczniki w tabeli TABELA STATUSU
5. Wpis z vacatio legis → dodaj do sekcji MONITORING na końcu ROUTING-MAP.md
6. Wywołaj `audyt-systemu-v4` TRYB DZU — zweryfikuje `mapa_dzu_*.md`

### Akty oczekujące (MONITORING) — reguły

| Sytuacja | Akcja |
|---|---|
| Nowy Dz.U. z vacatio legis znaleziony podczas weryfikacji w ELI (RZĄD 1) | Dodaj `⏳ OCZEKUJE` do tabeli DR i do sekcji MONITORING |
| Data wejścia w życie minęła | Zmień `⏳→✅ OK`, usuń z MONITORING, zaktualizuj mapa_dzu |
| Akt uchylony przed wejściem | Status `❌`, usuń z MONITORING, odnotuj w AUDIT-JOURNAL |
| Wejście w ciągu 90 dni od daty audytu | Zmień na `⚡ WCHODZI` — priorytetowa aktualizacja modułu |

*Numer wersji: wyłącznie pole `version:` we frontmatterze — decyzja generalna
F-102(C), dwa źródła prawdy o wersji zawsze się rozjeżdżają (ta stopka niosła
„5.2" przy `version: 6.1`, rozjazd o dziewięć wersji, usunięty 2026-08-23g).*

*Ostatnia zmiana treści: 2026-08-23g — zapisana decyzja o zakresie
`prawo-polskie-v2/krajowe/shared/PRAWO-HARDGATE.md` w tym skillu (F-123). Wcześniej: 2026-07-02,
WARN-28 zamknięty — ABW/AW to nowy t.j. tej samej ustawy z 2002 r., nie
reforma; sync ROUTING-MAP.*
