---
name: prawo-rwandyjskie
version: "1.11"
type: domain-router
description: "Fasada routingu prawa Rwandy: wybiera jedną z dziedzin RW-01–RW-16 i przekazuje sprawę do jej modułów; źródło: Official Gazette (amategeko.gov.rw)."
dependencies:
  requires:
    - shared
changelog: |
  Wersja bieżąca: 1.11 (2027-01-02): Atak na regulamin: kontrola gotowego regulaminu w dziewięciu obszarach z rejestrem ataków i ponowną kontrolą po poprawkach; podstawy polskie i unijne w osobnym module
  1.10 (2026-12-30): Rwanda: klucz pisma-zadania-uboczne (lista żądań w pozwie o zapłatę); korekta: odsetki należą się także bez stopy w umowie (UM art. 144, RCOMA 0148/11/CS); wyszukiwarka adwokatów czytana po nazwisku
  1.9 (2026-12-30): Sekcja „Kwoty ogłaszane okresowo” w odpowiedniku rwandyjskim (NIE DOTYCZY)
  1.8 (2026-12-29): Wymogi formalne każdego dokumentu: odwołania do macierzy niezależne od kraju
  1.7 (2026-12-29): Wymogi formalne każdego dokumentu: macierz umów, regulaminów, spółek, pełnomocnictw, HR i RODO (WF-GATE) oraz wiersze i bramka dla każdego wzoru pisma prostego
  1.6 (2026-12-27): korekta umowy IT: odesłanie do dokładnej polskiej sekcji; w pakiecie Rwandy wpis BRAK opracowania
  1.5 (2026-12-27): najem komercyjny w interesie wynajmującego (sekcja NK-4)
  Poprzednio: 1.4 (2026-12-24): klucze `JUR:kwalifikator-karny` (rw-03) i `JUR:kontroler-kompletnosci`
  Poprzednio: 1.3 (2026-12-24): pełne rzędy źródeł i kolejność E-1…E-5, serwisy z komentarzami, okno źródła dla serwisów za weryfikacją, nowsze dokumenty, zawody zaufania publicznego, dostawca semantyki, droga do danych spółki
  Poprzednio: 1.2 (2026-12-23): wykaz świąt, rozbieżność w liczeniu dni, źródła celne RRA, dostawca bazy sądów
  Poprzednio: 1.1 (2026-12-23): moduły `krajowe/` dla narzędzi wykonawczych (umowy, pisma, dowody, orzecznictwo, obliczenia); 174 klucze `JUR:`
  Poprzednia: 1.0 (2026-12-23): pierwsze wydanie pakietu prawa Rwandy, teksty z Official Gazette (amategeko.gov.rw)
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md`.

# prawo-rwandyjskie — fasada prawa Rwandy (RW-01…RW-16)

Ten plik wybiera dziedzinę. Nie zawiera przepisów. Działa po `prawny-router-v3`; wywołany bez routera — najpierw wczytaj router.

## Zasady

1. Stosuj wyłącznie prawo Rwandy. Prawo polskie, konektory polskie i ELI/ISAP nie mają tu zastosowania.
2. Przepis, termin, kwota, kara i sygnatura — tylko po odczycie w źródle: `view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md`.
3. Hierarchia źródeł i język rozstrzygający: `view prawo-rwandyjskie/krajowe/hierarchia-zrodel.md`.
4. Metoda systemu mieszanego: `view shared/RODZINA-PRAWA-COMMON-LAW.md` stosuj do orzecznictwa Supreme Court; w dziedzinach opartych na ustawie punktem wyjścia jest ustawa.
5. Wczytaj jedną dziedzinę, potem jeden moduł. Sprawa wielowątkowa: dziedzina główna, a pozostałe tylko dla konkretnego pytania.
6. Odpowiedź po polsku; nazwy sądów, organów i aktów w oficjalnej wersji angielskiej, przy pierwszym użyciu z polskim objaśnieniem.

```
prawny-router-v3 → prawo-rwandyjskie (ten plik) → rw-XX-…/SKILL.md → rw-XX-…/modules/mod-….md → odczyt przepisu na amategeko.gov.rw
```

## Routing błyskawiczny

| Fraza / temat sprawy | Dziedzina |
|---|---|
| Konstytucja Rwandy, Constitution, źródła prawa, hierarchia aktów, wykładnia autentyczna, authentic interpretation, język urzędowy, wersja językowa ustawy, kinyarwanda, Official Gazette, dziennik urzędowy, Parlament, Chamber of Deputies, Senat, ustawa organiczna, organic law, wybory, election, referendum, Narodowa Komisja Wyborcza, partia polityczna, political organisation, Prezydent Republiki, Premier, hymn, flaga, odznaczenie | `rw-01-ustroj-konstytucyjny-i-zrodla-prawa` |
| umowa, contract, klauzula umowna, naruszenie umowy, breach of contract, odszkodowanie, spadek, succession, testament, dziedziczenie, małżeństwo, rozwód, divorce, alimenty, ojcostwo, przysposobienie, adoption, opieka nad dzieckiem, ustrój majątkowy, darowizna, donation, spółka, company, dyrektor spółki, udziałowiec, shareholder, beneficjent rzeczywisty, spółdzielnia, cooperative, fundacja, trust, upadłość, niewypłacalność, insolvency, restrukturyzacja, hipoteka, mortgage, zastaw na ruchomościach, movable collateral, czek, weksel, leasing, konkurencja, competition, konsument, consumer protection, inwestor, investment, strefa ekonomiczna, turystyka, organizacja pozarządowa, NGO, związek wyznaniowy, wypadek drogowy odszkodowanie, ochrona dziecka, UOKiK, RICA, klauzula niedozwolona, KRS | `rw-02-prawo-cywilne-rodzinne-gospodarcze` |
| przestępstwo, offence, kodeks karny, penal code, zabójstwo, murder, pobicie, pobił mnie, ukradł, assault, kradzież, theft, oszustwo, fraud, zgwałcenie, rape, defilement, groźby, zniesławienie, fałszerstwo, forgery, korupcja, corruption, łapówka, przemoc domowa, gender-based violence, ideologia ludobójstwa, genocide ideology, ludobójstwo, handel ludźmi, human trafficking, terroryzm, narkotyki, narcotic, zatrzymanie, arrest, areszt tymczasowy, provisional detention, akt oskarżenia, prokurator, pokrzywdzony, kara więzienia, przedawnienie karalności, recydywa, zatarcie skazania, rehabilitation, ekstradycja, extradition, więzienie, correctional service | `rw-03-prawo-karne-postepowanie-wykonanie-kar` |
| umowa o pracę, employment contract, wypowiedzenie, dismissal, zwolnienie z pracy, termination of employment, odprawa, wynagrodzenie, salary, urlop, leave, nadgodziny, overtime, praca dzieci, związek zawodowy, trade union, strajk, inspektor pracy, labour inspector, wypadek przy pracy, choroba zawodowa, RSSB, emerytura, pension, składka, Ejo Heza, zasiłek macierzyński, maternity leave, niepełnosprawność, disability, ZUS, PIP, inspekcja pracy | `rw-04-prawo-pracy-zabezpieczenie-spoleczne` |
| decyzja administracyjna, administrative decision, odwołanie administracyjne, administrative appeal, skarga administracyjna, wiza, visa, pobyt, residence permit, zezwolenie na pracę cudzoziemca, work permit, imigracja, immigration, deportacja, obywatelstwo, nationality, uchodźca, refugee, azyl, paszport, urzędnik, public servant, dyscyplina służbowa, rekrutacja do służby, dostęp do informacji, access to information, dowód tożsamości, national ID, szkoła, edukacja, uniwersytet, prywatyzacja, mienie państwowe | `rw-05-prawo-administracyjne-cudzoziemcy-sluzba-publiczna` |
| podatek, tax, podatek dochodowy, income tax, PIT, CIT, PAYE, VAT, podatek u źródła, withholding tax, akcyza, excise duty, cło, celnik, celników, taryfa celna, customs, EACCMA, RRA, Rwanda Revenue Authority, kontrola podatkowa, tax audit, odwołanie podatkowe, EBM, podatek od nieruchomości, trading licence, budżet, finanse publiczne, bank, Narodowy Bank Rwandy, BNR, mikrofinanse, usługa płatnicza, mobile money, ubezpieczyciel, insurance, rynek kapitałowy, capital market, papiery wartościowe, pranie pieniędzy, AML, Financial Intelligence Centre, KNF, KAS, interpretacja podatkowa, tax ruling | `rw-06-podatki-finanse-publiczne-bankowosc-aml` |
| zamówienie publiczne, public procurement, przetarg, tender, oferta, bid, wykonawca, zamawiający, wykluczenie wykonawcy, debarment, odwołanie w przetargu, Independent Review Panel, RPPA, partnerstwo publiczno-prywatne, PPP, koncesja, KIO | `rw-07-zamowienia-publiczne-ppp` |
| dystrykt, district, miasto Kigali, City of Kigali, rada dystryktu, burmistrz, Mayor, sektor, sector, komórka, cell, wioska, village, prowincja, province, umuganda, community works, DASSO, cmentarz | `rw-08-jednostki-zdecentralizowane` |
| grunt, land, dzierżawa wieczysta, emphyteutic lease, freehold, tytuł do gruntu, land title, wywłaszczenie, wywłaszcza działkę, działka, expropriation, wycena nieruchomości, pozwolenie na budowę, building permit, planowanie, urban planning, kondominium, architekt, środowisko, environment, ocena oddziaływania, environmental impact assessment, REMA, las, forest, woda, mokradło, wetland, plastik, energia, electricity, RURA, paliwa, petroleum, górnictwo, mining, kopalnia, licencja górnicza, ruch drogowy, road traffic, prawo jazdy, przekroczenie prędkości, driving licence, punkty karne, transport, lotnictwo, aviation, dron | `rw-09-ziemia-budownictwo-srodowisko-energia-transport` |
| szpital, hospital, pacjent, patient, błąd medyczny, medical malpractice, lekarz, pielęgniarka, apteka, pharmacy, lek, medicine, Rwanda FDA, żywność, food safety, Mutuelle de santé, ubezpieczenie zdrowotne, przeszczep, organ donation, badania kliniczne, aborcja, zdrowie reprodukcyjne, tytoń, alkohol, rolnictwo, agriculture, nasiona, nawóz, pestycyd, hodowla, livestock, rybołówstwo, weterynarz, kawa, herbata | `rw-10-zdrowie-farmacja-zywnosc-rolnictwo` |
| dane osobowe, personal data, ochrona prywatności, privacy, NCSA, naruszenie danych, data breach, rejestracja administratora danych, cyberprzestępstwo, cybercrime, cyberbezpieczeństwo, podpis elektroniczny, electronic signature, telekomunikacja, spam, prawo autorskie, copyright, znak towarowy, trademark, patent, wzór przemysłowy, RDB rejestracja, media, dziennikarz, prasa, kryptowaluta, virtual asset, stablecoin, UODO | `rw-11-cyfrowe-cyber-dane-ip-media` |
| właściwość sądu, sąd właściwy, jurisdiction, Primary Court, Intermediate Court, High Court, Commercial Court, Court of Appeal, Supreme Court, sędzia, prokuratura, National Public Prosecution Authority, RIB, Rwanda Investigation Bureau, Abunzi, mediacja, adwokat, advocate, Bar Association, notariusz, notary, komornik, bailiff, zawód zaufania publicznego, zawody zaufania publicznego, samorząd zawodowy, izba zawodowa, arbitraż, arbitration, KIAC | `rw-12-sadownictwo-prokuratura-zawody-prawnicze` |
| policja, police, Rwanda National Police, wojsko, Rwanda Defence Force, służba wywiadu, NISS, broń, firearm, pozwolenie na broń, ochrona mienia, private security, zgromadzenie publiczne, demonstracja, demobilizacja | `rw-13-sluzby-obrona-policja` |
| umowa międzynarodowa, treaty, ratyfikacja, East African Community, EAC, EALA, wspólny rynek, prawa człowieka, human rights, National Commission for Human Rights, Karta afrykańska, African Charter, uznanie wyroku zagranicznego, exequatur, prawo właściwe, applicable law, immunitet, konwencja | `rw-14-prawo-miedzynarodowe-eac-prawa-czlowieka` |
| Ombudsman, oświadczenie majątkowe, declaration of assets, sygnalista, whistleblower, Auditor General, biegły rewident, certified public accountant, norma, Rwanda Standards Board, metrologia, compliance, governance, Rwanda Governance Board, konflikt interesów, kodeks etyki | `rw-15-compliance-governance-audyt` |
| pozew, napisać pozew, pozew o zapłatę, statement of claim, odpowiedź na pozew, submissions, apelacja, appeal, termin procesowy, time limit, doręczenie, summons, konferencja wstępna, pre-trial, wznowienie postępowania, review of judgement, wyrok zaoczny, default judgement, egzekucja, execution of judgement, zajęcie, seizure, zabezpieczenie, interim order, dowód, evidence, ciężar dowodu, burden of proof, świadek, biegły, przyznanie, przysięga, orzecznictwo, precedent, Rwanda Law Reports, sygnatura | `rw-16-pisma-dowody-orzecznictwo` |

## Mapy

- `prawo-rwandyjskie/ROUTING-MAP.md` — temat → ustawa → moduł.
- `rw-XX-…/MAPA-AKTOW.md` — wszystkie akty dziedziny, także rozporządzenia i umowy międzynarodowe.
- `prawo-rwandyjskie/INDEKS-AKTOW.md` — numer dokumentu każdej ustawy w portalu, także uchylonych.
- `prawo-rwandyjskie/JURYSDYKCJA.md` — dostawca jurysdykcji i klucze `JUR:` dla narzędzi wykonawczych.
- `prawo-rwandyjskie/krajowe/` — odpowiednik `prawo-polskie-moduly-v1`: umowy, pisma, dowody, przesłuchanie, orzecznictwo, strony, portale, obliczenia, definicje.

## Zastrzeżenie

Na końcu odpowiedzi z oceną prawną: `view shared/DISCLAIMER.md`. Dodaj, że reprezentacja przed sądem w Rwandzie wymaga adwokata uprawnionego do występowania w tym kraju, jeżeli przepis tak stanowi (`rw-12-…/modules/mod-adwokatura.md`).
