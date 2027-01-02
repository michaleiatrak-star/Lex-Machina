# DR-04 — Mapa Pokrycia Treściowego

**Stan operacyjny:** 2026-08-28

Mapa pokazuje wyłącznie bieżący stan pokrycia używany przez system. Historia zmian jest poza mapą runtime.

## Legenda

- 🟢 — pokrycie pogłębione / praktycznie użyteczne;
- 🟡 B/B+ — pokrycie operacyjne, niepełne artykuł-po-artykule;
- 🔴 — brak treści;
- ⚪ — zakres techniczny/przejściowy.

## Kodeks pracy

**Baza operacyjna:** Dz.U. 2026 poz. 1245 t.j.; ELI wskazuje późniejsze akty zmieniające, dlatego przy każdej konkretnej jednostce obowiązuje fresh gate do tekstu ujednoliconego i daty wejścia w życie.

| Zakres | Status bieżący | Dowód pokrycia |
|---|---|---|
| current-state indeks całego Kodeksu pracy | 🟢 B+ / COV | `mod-KP-current-state-COV.md` |
| Działy I–II — zasady / stosunek pracy / praca zdalna | 🟢 B+ / COV | indeks COV + `mod-KP-prawo-pracy.md` + `mod-KP-praca-zdalna.md` |
| Dział III — wynagrodzenie i świadczenia | 🟢/🟡 B+ | indeks COV + moduł główny; wartości dynamiczne fresh gate |
| Dział IV — obowiązki pracodawcy i pracownika | 🟢 B+ / COV | indeks COV + moduły tematyczne |
| Dział V — odpowiedzialność materialna pracowników | 🟢/🟡 B+ | indeks COV + moduły prawa pracy |
| Dział VI — czas pracy | 🟢 B+ / COV | `mod-KP-dzial-VI-czas-pracy.md` |
| Dział VII — urlopy pracownicze | 🟢 B+ / COV | `mod-KP-dzial-VII-urlopy-pracownicze.md` |
| Dział VIII — rodzicielstwo | 🟢/🟡 B+ | indeks COV + ustawa zasiłkowa dla świadczeń |
| Dział IX — młodociani | 🟢/🟡 B+ | indeks COV + moduł główny |
| Dział X — BHP | 🟢/🟡 B+ | indeks COV + akty wykonawcze fresh gate |
| Dział XI — układy zbiorowe | 🟢/🟡 B+ | indeks COV + prawo związkowe |
| Dział XII — spory pracownicze | 🟢 B+ / COV | indeks COV + routing KPC/sąd pracy |
| Dział XIII — wykroczenia przeciw prawom pracownika | 🟢/🟡 B+ | indeks COV + routing DR-03/PIP |
| Dział XIV — przedawnienie | 🟢 B+ / COV | indeks COV; termin kwalifikowany per roszczenie |
| Dział XV — przepisy końcowe | 🟢/🟡 B+ | indeks COV + aktualne akty wykonawcze |
| mobbing / dyskryminacja | 🟢 | `mod-KP-mobbing-dyskryminacja.md` |

## Ustawa o systemie ubezpieczeń społecznych (SUS)

**Baza operacyjna:** Dz.U. 2026 poz. 1474 t.j. (ELI 2026-11-11); fresh gate przed cytowaniem jednostki.

| Zakres | Status bieżący | Dowód pokrycia |
|---|---|---|
| current-state indeks wszystkich 13 rozdziałów | 🟢 B+ / COV | `mod-SUS-current-state-COV.md` |
| przepisy ogólne | 🟡 B | `mod-SUS-uzupelnienie-pokrycia-2026.md` |
| podleganie ubezpieczeniom społecznym | 🟢 | `mod-SUS-dzial-2-podleganie-ubezpieczeniom.md` |
| ustalanie składek | 🟡 B | `mod-SUS-uzupelnienie-pokrycia-2026.md` |
| zgłoszenia, konta, rozliczenia | 🟡 B | jw. |
| FUS / FRD jako fundusze | 🟡 B | jw. |
| organizacja i zadania ZUS | 🟡 B | jw. |
| obowiązki ubezpieczonych / odwołania | 🟢/🟡 B+ | `mod-SUS-ZUS-ubezpieczenia-spoleczne.md` + KPC w DR-02 |
| nienależne świadczenia / odsetki | 🟡 B | `mod-SUS-uzupelnienie-pokrycia-2026.md` |
| orzecznictwo dla celów świadczeń | 🟢/🟡 B+ | `mod-SUS-ZUS-ubezpieczenia-spoleczne.md` |
| kontrola ZUS | 🟡 B | `mod-SUS-uzupelnienie-pokrycia-2026.md` |
| odpowiedzialność wykroczeniowa | 🟡 B | jw. + routing DR-03 |

## Ustawa o emeryturach i rentach z FUS

**Baza operacyjna:** Dz.U. 2026 poz. 1533 t.j.; fresh gate przed cytowaniem jednostki.

| Zakres | Status bieżący | Dowód pokrycia |
|---|---|---|
| zakres / okresy / niezdolność / podstawa wymiaru | 🟡 B/B+ | moduł główny + `mod-FUS-uzupelnienie-pokrycia-2026.md` |
| emerytury — systemy i wysokość | 🟡 B | `mod-FUS-uzupelnienie-pokrycia-2026.md` |
| renta z tytułu niezdolności do pracy | 🟢 | moduł główny / aneks rentowy |
| renta rodzinna | 🟢 | `mod-FUS-zasilek-pogrzebowy-renta-rodzinna-waloryzacja.md` |
| dodatki do emerytur i rent | 🟢 | `mod-dodatek-pielegnacyjny-swiadczenie-rehabilitacyjne-wyrownawcze.md` |
| zasiłek pogrzebowy | 🟢 | `mod-FUS-zasilek-pogrzebowy-renta-rodzinna-waloryzacja.md` |
| świadczenia w szczególnym trybie | 🟡 B | `mod-FUS-uzupelnienie-pokrycia-2026.md` |
| waloryzacja | 🟢 | `mod-FUS-zasilek-pogrzebowy-renta-rodzinna-waloryzacja.md` |
| zbieg świadczeń / powstanie i ustanie prawa / zawieszanie | 🟡 B | `mod-FUS-uzupelnienie-pokrycia-2026.md` |
| postępowanie i wypłata | 🟢/🟡 B+ | moduł główny + KPC DR-02 |

## Inne prawo pracy i świadczenia

| Akt / temat | Status bieżący |
|---|---|
| zwolnienia grupowe | 🟢 B+ / COV; `mod-zwolnienia-grupowe-current-state-COV.md` mapuje art. 1–12 i 28–30 |
| ustawa zasiłkowa | 🟢 B+ / COV; `mod-ustawa-zasilkowa-current-state-COV.md` mapuje wszystkie 13 rozdziałów |
| handel w niedziele | 🟢/🟡; t.j. Dz.U. 2025 poz. 301, `mod-obchodzenie-prawa-pracy-reforma-PIP-2026` |
| „Za życiem” i świadczenia szczególne | 🟢/🟡; bieżące metryki w MAPA-AKTOW |

## Akty spoza map — uzupełnienie 2026-12

| Zakres | Status bieżący | Główny moduł |
|---|---|---|
| Koordynacja zabezpieczenia społecznego w UE (A1, delegowanie, praca w kilku państwach) | 🟢 B (właściwość, A1, bezrobocie, świadczenia rodzinne; emerytury i rozliczenia instytucji tylko wskazane) | `mod-UE-koordynacja-zabezpieczenia-883-2004-987-2009.md` |
| Uczestnictwo pracowników w spółce po transgranicznym przekształceniu, połączeniu lub podziale | 🟢 B (cała ustawa) | `mod-ustawa-uczestnictwo-pracownikow-spolka-transgraniczna.md` |
| Umorzenie należności ZUS sprzed 1.01.1999 (30 dni na odstąpienie) | 🟢 B (cała ustawa) | `mod-SUS-umorzenie-naleznosci-sprzed-1999.md` |
| Asystencja osobista osób z niepełnosprawnościami | 🟢 B (struktura całej ustawy) | `mod-ustawa-asystencja-osobista.md` |
| Osoby starsze, koordynacja opieki długoterminowej, bon senioralny | 🟢 B (cała ustawa) | `mod-ustawa-osoby-starsze-opieka-dlugoterminowa-bon-senioralny.md` |
| Kasy zapomogowo-pożyczkowe (KZP) | 🟢 B (cała ustawa) | `mod-ustawa-kasy-zapomogowo-pozyczkowe.md` |
| Sądy pracy i ubezpieczeń społecznych — ustawa z 1985 r. (historyczna) | 🟢 FULL (mapa art. 1–20) | `mod-ustawa-sady-pracy-1985-historyczna.md` |
| Przepisy wprowadzające Kodeks pracy | B (przepisy własne ustaw wprowadzających) | `mod-przepisy-wprowadzajace-DR04.md` |

## Aktywne luki

1. Kodeks pracy ma bieżący status B+/COV dla całej struktury, ale nie status `FULL` artykuł-po-artykule.
2. SUS ma strukturalny B+/COV przez indeks wszystkich 13 rozdziałów; lokalna głębokość części działów pozostaje B/B+ i nie jest utożsamiana z FULL. FUS nadal ma zakresy B/B+ poza F-108.
3. Ustawa zasiłkowa i zwolnienia grupowe mają current-state B+/COV; dalsze pogłębianie dotyczy wyjątków, kwot i wariantów, nie braków struktury.
4. Przed użyciem kwot, progów, terminów lub konkretnego artykułu obowiązuje świeża weryfikacja ELI/ISAP i właściwego obwieszczenia.
