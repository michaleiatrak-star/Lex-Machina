---
name: dr-12-sadownictwo-prokuratura-zawody-prawnicze
version: "4.69"
description: "Sądownictwo, prokuratura i zawody prawnicze: ustrój sądów, prokuratura, adwokaci, radcowie, notariusze, komornicy, koszty i odpowiedzialność zawodowa."
dependencies:
  requires:
    - shared
  # 2026-09-27e: jawna zależność (każdy skill systemu korzysta z `shared`); pole czytane przy imporcie z marketplace
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md` z osobnego skilla `shared`. Lokalna sekcja adaptera poniżej jedynie go doprecyzowuje.


## ADAPTER RUNTIME — PORTABILITY (ChatGPT / Claude / inne hosty)

Ta sekcja zmienia wyłącznie wykonanie operacji technicznych. Merytoryka dziedzinowa, mapy aktów, hard gate’y, kolejność modułów i kryteria jakości tego DR-skilla pozostają bez zmian.

1. `view dr-12-sadownictwo-prokuratura-zawody-prawnicze/<plik>` oraz `view modules/...` / `view references/...` oznaczają świeży odczyt odpowiedniego lokalnego pliku tego skilla. Literalna ścieżka `/mnt/skills/user` nie jest wymagana.
2. `view shared/<plik>` oznacza świeży odczyt z osobnego, kanonicznego skilla `shared`. NIE kopiuj `shared` do tej paczki. Brak obowiązkowego zasobu shared = fail-closed, nie substytucja pamięcią modelu.
3. `view <inny-skill>/<plik>` oznacza aktywację/odczyt wskazanego osobnego skilla. Nie vendoryzuj innych skilli do tego ZIP-a.
4. `web_search` / `web_fetch` i podobne nazwy oznaczają świeże wyszukanie/odczyt online przez równoważną funkcję hosta. Zachowaj wymagane źródła oficjalne, statusy weryfikacji i zakaz cytowania prawa z pamięci.
5. `show_widget`, `visualize:read_me`, `present_files`, `create_file`, shell/Python i podobne operacje są nazwami semantycznymi. Jeśli host nie ma literalnego narzędzia, użyj równoważnej funkcji natywnej bez omijania bramek jakości.
6. `/mnt/user-data/...` oznacza rzeczywiste załączniki użytkownika dostępne w bieżącym hoście; wymagany ponowny odczyt ma być faktycznym odczytem źródła.

**Zasada nadrzędna:** instrukcje, które są już zrozumiałe i wykonalne w bieżącym hoście, wykonuj bez konwersji. Adapter działa wyłącznie na granicy runtime.


# DR-12 — Sądownictwo, Prokuratura, Zawody Prawnicze

## ⛔ HARD GATE — ZAKAZ CYTOWANIA Z PAMIĘCI

```
PRZED każdym powołaniem:
  □ przepisu ustawy → isap.sejm.gov.pl (tekst jednolity + nowelizacje)
  □ sygnatury orzeczenia → orzeczenia.ms.gov.pl / sn.pl / cbosa.nsa.gov.pl
  □ stawki taksy notarialnej → aktualne rozp. MS w ELI (RZĄD 1)
  □ opłaty egzekucyjne komornika → ustawa o kosztach komorniczych, Dz.U. 2024 poz. 377 t.j. (ELI, RZĄD 1)
  □ wynagrodzenie pełnomocnika z urzędu → aktualne rozp. MS w ELI (RZĄD 1)
  □ stawek OC zawodów → aktualne rozp. MS w ELI (RZĄD 1)

Naruszenie HARD GATE = błąd kwalifikowany. Nie ma wyjątków.
```

**Źródła tej dziedziny** (dopasowanie nazw i statusy: `shared/MCP-INTEGRACJA.md`):
- konektory Lex Machina: `sp_*`, `sn_*`;
- tylko w aplikacji: `search_case_law` `source=BAZA`, `bases=[WSD, OSD, NIL, SN]`; sąd właściwy: `court_for_address`.


> ⛔ **SELF-CHECK ANTY-FASADA — obowiązkowy przed wysłaniem odpowiedzi/pisma**
> (podłączone 2026-08-24, flaga F-115 P3 — zamknięcie zakresu 16 skilli DR):
>
> ```
> view shared/SELF-CHECK-ANTY-FASADA.md
> ```
>
> Sprawdza dwie rzeczy: (1) czy w tekście stoi „zweryfikowano", data weryfikacji
> albo URL przy przepisie, dla którego NIE wywołano narzędzia W TEJ ODPOWIEDZI;
> (2) czy znacznik statusu nie został nadany treści WYGENEROWANEJ w tej odpowiedzi
> (AF-6). Treść listy jest w module, nie tutaj — celowo, żeby nie powstało kolejne
> miejsce dryfu (7 wcześniejszych kopii rozjechało się ze źródłem przy pierwszej
> zmianie brzmienia).
>
> ⛔ Wyzwalaczem jest BRAK WYWOŁANIA NARZĘDZIA dla danego twierdzenia w danej
> odpowiedzi — nie brak narzędzi w sesji. Niedostępność ELI (oba kanały) nie zwalnia z
> oznaczenia, tylko je wymusza; niedostępność ISAP to stan normalny.

## Zasada architektoniczna

- Jeden moduł = jeden akt prawny (tekst jednolity Dz.U.)
- Ten sam akt NIE może pokrywać dwóch różnych DR-skills
- **Zakaz cytowania przepisów, sygnatur i stawek z pamięci — weryfikuj w ELI (RZĄD 1)**

## ⚠️ Ostrzeżenia systemowe

```
REGULATORZY: UOKiK (art. 81 uokik), URE (art. 30 Prawa energetycznego) i UKE w sprawach
      z art. 440 PKE → odwołanie do SOKiK (SO w Warszawie), tryb KPC; KNF i pozostałe
      decyzje UKE → WSA/NSA wg PPSA (Dz.U. 2026 poz. 143). Weryfikuj właściwość i termin.

USP: Prawo o ustroju sądów powszechnych → DR-01/mod-USP-ustroj-sadow-powszechnych
     (nie powielaj w DR-12; do DR-12 należy wyłącznie status zawodowy sędziego
     i referendarza oraz ich odpowiedzialność dyscyplinarna).

EPPO: właściwość określa rozp. (UE) 2017/1939 (art. 22, 25); Dz.U. 2025 poz. 304 to
      ustawa dostosowująca. Oszustwa VAT tylko przy związku z co najmniej 2 państwami
      i szkodzie co najmniej 10 mln EUR; przy szkodzie poniżej 10 000 EUR EPPO działa
      tylko wyjątkowo (art. 25 ust. 2). Nie przesądzaj właściwości samą kwotą.

NOTARIAT: Prawo o notariacie — t.j. Dz.U. 2026 poz. 614 (zm. 2026/1099 od 19.11.2026 — art. 92a).
          Każda nowelizacja osobno w ELI (`/references` aktu). Weryfikuj przed każdym cytowaniem.

RADCOWIE-ORZECZENIA (2026-07-16): `wsd.kirp.pl`, opisywany dotąd w
mod-ustawa-odpowiedzialnosc-dyscyplinarna-zawodow.md jako "portal centralny
od 2018", zweryfikowany na żywo 2026-07-16 — dziś przekierowuje na kirp.pl
i nie działa już jako przeszukiwalna baza orzeczeń. Zastąpiono podtabelą
per-OIRP (19 izb) z osobnym statusem weryfikacji dla każdej.

RADCOWIE-ORZECZENIA — DRUGA TURA (2026-07-16): dodatkowa weryfikacja
potwierdziła własne archiwa dla Szczecina i Katowic. WAŻNE: Katowice były
w badaniu z 2019 r. wskazane jako izba w ogóle NIEODPOWIADAJĄCA na wnioski
o informację publiczną — dziś ma działającą, dedykowaną podstronę z
orzeczeniami. To potwierdzony przykład, że stan z 2019 r. się zmienia —
Bydgoszcz i Wałbrzych (nadal oznaczone ❌ z 2019 r.) powinny być
sprawdzone ponownie z tego samego powodu, nie zakładać trwałości statusu.
Kraków: potwierdzone tylko statystyki liczbowe postępowań, NIE pełne
treści orzeczeń — osobna kategoria 🟡 CZĘŚCIOWO. Łódź, Poznań: strony
organów bez potwierdzonego archiwum treści. Koszalin, Toruń, Opole:
pozostają całkowicie niezweryfikowane po dwóch turach — priorytet na
kolejny audyt.

RADCOWIE-ORZECZENIA — TRZECIA TURA (2026-07-16): Rzeszów potwierdzony ✅
(publikacja rozproszona w aktualnościach, nie zbiorcze archiwum — przykład
sygnatury „OSD 3/21"). Próby zweryfikowania Zielonej Góry, Kielc, Łodzi
i Poznania przez ogólne zapytania wyszukiwarki NIE powiodły się (wyniki
nietrafne). STAN KOŃCOWY po 3 turach: 7/19 izb potwierdzonych wprost
(Gdańsk, Wrocław, Lublin, Warszawa, Szczecin, Katowice, Rzeszów), 3/19
częściowo/pośrednio (Kraków — tylko statystyki; Białystok, Olsztyn —
pośrednio przez opis anonimizacji z badania 2019), 2/19 historycznie
negatywne wymagające rewalidacji (Bydgoszcz, Wałbrzych), 7/19 nadal
niezweryfikowane (Zielona Góra, Kielce, Łódź, Poznań, Koszalin, Toruń,
Opole). Dalsza weryfikacja tej ostatniej grupy wymaga bezpośredniego
web_fetch na konkretną podstronę każdej izby, nie samego web_search —
ogólne zapytania nie trafiają w podstrony zagnieżdżone głęboko w menu.

RADCOWIE-ORZECZENIA — CZWARTA TURA (2026-07-16, dokładny fetch Krakowa
na wyraźne żądanie): Kraków POTWIERDZONY DEFINITYWNIE jako 🔴 — bezpośredni
fetch treści strony (nie tylko snippetu) pokazał, że BIP izby publikuje
WYŁĄCZNIE zbiorcze statystyki liczbowe (bez sygnatur, bez uzasadnień),
a same statystyki nie były aktualizowane od 2021 r. (dane sięgają tylko
do 2020). To NAJSILNIEJSZY dotąd potwierdzony przypadek pozornej jawności
— strona sprawia wrażenie transparentnej, ale nie zawiera żadnej treści
orzeczniczej. Wałbrzych: znaleziono nową stronę opisującą skład OSD —
częściowa poprawa względem 2019 r. (jak Katowice), ale bez potwierdzonego
archiwum treści — nie awansowano do ✅. Zielona Góra: stary adres z mapy
(404), nowy adres znaleziony, ale bez archiwum treści.

RADCOWIE-ORZECZENIA — PIĄTA TURA (2026-07-16, samokorekta): kategoria
🟡 POŚREDNIO POTWIERDZONE dla Białegostoku i Olsztyna (nadana w drugiej
turze) była ZA MOCNA — opierała się na opisie praktyk anonimizacji z
badania 2019 r., ale ten opis mógł dotyczyć skanów przesłanych badaczowi
PRYWATNIE (na wniosek o informację publiczną), nie potwierdzonej publicznej
strony internetowej. Obniżono do ⚠️ z wyjaśnieniem. Ważna lekcja
metodologiczna: "izba odpowiedziała na wniosek o informację publiczną"
≠ "izba publikuje orzeczenia online" — to dwa różne fakty, które wcześniejsza
wersja tabeli myliła. Przy okazji: znaleziono wartościowy precedens
merytoryczny (niezależny od kwestii publikacji) — wyrok OSD Białystok
z 06.2016 uchylony przez SN w 05.2017 za brak jakiegokolwiek postępowania
dowodowego na rozprawie.

RADCOWIE-ORZECZENIA — SZÓSTA TURA (2026-07-16, bezpośredni fetch stron
głównych zamiast web_search): Kielce POTWIERDZONE ✅ (pełne archiwum
2007-2025 znalezione przez bezpośredni fetch podstrony menu — web_search
tego nie znajdował). Łódź i Poznań POTWIERDZONE NEGATYWNIE ❌ dopiero po
pełnym przejrzeniu całego drzewa menu (nie tylko snippetu) — brak
jakiegokolwiek linku do archiwum. Toruń — ciekawy przypadek: link
"Orzeczenia OSD" widoczny wprost na stronie, ale strona używa WordPress
Download Manager (JS), więc zwykły fetch nie dociera do treści — REALNY,
żywy przykład problemu "treść prawdopodobnie istnieje, ale niedostępna
przez web_fetch", dyskutowanego wcześniej w tej sesji na przykładzie
zablokowanych crawlerów. STAN KOŃCOWY: 8/19 potwierdzone ✅ (Gdańsk,
Wrocław, Lublin, Warszawa, Szczecin, Katowice, Rzeszów, Kielce), 3/19
potwierdzone negatywnie wprost (Kraków, Łódź, Poznań), 1/19 znalezione-
-ale-technicznie-niedostępne (Toruń), 2/19 częściowo poprawione
(Wałbrzych, Zielona Góra), 2/19 skorygowane w dół po samokrytyce
(Białystok, Olsztyn), 3/19 wciąż całkiem nieznalezione (Koszalin, Opole,
Bydgoszcz). Wniosek metodologiczny: bezpośredni fetch pełnego drzewa
menu okazał się skuteczniejszy niż sam web_search w tej turze.

RADCOWIE-ORZECZENIA — SIÓDMA TURA / ZAMKNIĘCIE (2026-07-16): Wałbrzych —
BIP izby (`oirpwalbrzych.ibip.wroc.pl`) blokuje automatyczny dostęp
(ROBOTS_DISALLOWED) — TRZECI już w tej sesji przypadek treści potencjalnie
istniejącej, ale technicznie niedostępnej dla narzędzi web_fetch (po
Toruniu i sądach powszechnych z CAPTCHA). Bydgoszcz — bez zmian względem
2019 r., brak archiwum na sprawdzonej stronie głównej. Koszalin i Opole
pozostają całkowicie nieznalezione mimo wielu prób — ZAMYKAM ten wątek
audytu na tym poziomie: 8/19 potwierdzone pozytywnie, 4/19 potwierdzone
negatywnie (Kraków, Łódź, Poznań, Bydgoszcz), 2/19 zablokowane technicznie
mimo prawdopodobnego istnienia (Toruń, Wałbrzych), 2/19 częściowa poprawa
vs 2019 (Katowice pełna, Wałbrzych częściowa — patrz wyżej), 2/19
skorygowane w dół (Białystok, Olsztyn), 2/19 nigdy nieznalezione (Koszalin,
Opole). To praktyczny sufit tego, co da się ustalić narzędziami
web_search/web_fetch bez ręcznego przeglądania w przeglądarce.

ADWOKATURA-ORZECZENIA — ÓSMA TURA (2026-07-16, system analogiczny do
radcowskiego, na żądanie użytkownika): `wsd.adwokatura.pl` zweryfikowany
bezpośrednim fetchem jako w pełni funkcjonalna baza pełnotekstowa
(przykład: orzeczenie WSD 55/19, kompletne uzasadnienie, tagi tematyczne)
— wyraźnie lepszy stan niż `wsd.kirp.pl` radców. ALE: ten portal obejmuje
wyłącznie II instancję (WSD) + kasacje SN, NIE 24 sądy dyscyplinarne
I instancji izb adwokackich. Sprawdzono bezpośrednio 11 z 24 izb (Kraków,
Wrocław, Gdańsk, Katowice, Warszawa, Lublin, Poznań, Szczecin, Rzeszów,
Bydgoszcz, Zielona Góra) — WSZYSTKIE bez wyjątku mają wyłącznie strony
składu osobowego sądu, zero archiwów treści orzeczeń. To bardziej spójny
negatywny wzorzec niż u radców (gdzie 8/19 miało jakąś publikację).
Pozostałe 13 izb (Białystok, Bielsko-Biała, Częstochowa, Kielce, Koszalin,
Olsztyn, Opole, Płock, Radom, Siedlce, Toruń, Wałbrzych) niezweryfikowane
w tej turze. Wniosek roboczy: adwokatura ma prawdopodobnie GORSZĄ
transparentność I instancji niż radcowie, mimo lepszego portalu
centralnego — ciekawy, nieoczywisty wynik do potwierdzenia w kolejnym
audycie.

ADWOKATURA-ORZECZENIA — DZIEWIĄTA TURA (2026-07-16): Kielce dodane do
listy potwierdzonych negatywnie (12/24) — jedyna strona dot. dyscyplinarki
to artykuł historyczny z lat 1957-1960, nie współczesne archiwum. Znaleziono
też cytat samego prezesa WSD adwokatury potwierdzający wprost BRAK
PODSTAWY PRAWNEJ do prowadzenia publicznego rejestru ukaranych — to
potwierdza, że brak publikacji I instancji jest świadomym stanem
systemowym, nie przypadkowym zaniedbaniem poszczególnych izb. 12/24 izb
sprawdzonych, wszystkie negatywne — wzorzec bardzo spójny.

ADWOKATURA-ORZECZENIA — DZIESIĄTA TURA / ZAMKNIĘCIE (2026-07-16): dodano
Białystok, Bielsko-Biała, Koszalin do listy potwierdzonych negatywnie
(15/24 sprawdzonych bezpośrednio, wszystkie negatywne — 100% spójność).
Pozostałe 9 izb (Częstochowa, Olsztyn, Opole, Płock, Radom, Siedlce,
Toruń, Wałbrzych) nie dały żadnego śladu archiwum w żadnym wyszukiwaniu,
ale bez pełnego fetchu menu każdej strony — status "prawdopodobnie
negatywny, formalnie niepotwierdzony". WNIOSEK KOŃCOWY: przy 15/15
spójnym wyniku, adwokatura ma strukturalnie GORSZĄ transparentność
I instancji niż radcowie prawni (gdzie 8/19 miało jakąś formę publikacji),
mimo znacznie lepszego portalu centralnego (WSD) — potwierdzone również
wprost przez prezesa WSD adwokatury, że brak jest podstawy prawnej do
prowadzenia takiego rejestru. To odwraca intuicyjne oczekiwanie: jakość
szczebla centralnego nie koreluje z jawnością szczebla lokalnego.

ADWOKATURA-ORZECZENIA — KOREKTA UŻYTKOWNIKA (2026-07-16, jedenasta tura):
użytkownik wskazał, że Poznań jednak PUBLIKUJE orzeczenia — jako pojedyncze
wpisy w kategorii "Ogłoszenia", nie w dedykowanym archiwum (przykład:
sygn. SD 18/24, wydalenie z adwokatury, potwierdzone też niezależnie
w prasie lokalnej). Poznań przeniesiony z ❌ na ✅ z zastrzeżeniem, że
publikacja może dotyczyć wyłącznie kar wydalenia (odrębny obowiązek
ochrony klientów), nie rutynowego archiwum wszystkich orzeczeń. Stan po
korekcie: 14/15 sprawdzonych izb nadal negatywnie, 1/15 (Poznań)
częściowo pozytywnie w formacie rozproszonym. LEKCJA METODOLOGICZNA
(powtórzenie wzorca z Rzeszowa u radców): wyszukiwanie po frazie "archiwum
orzeczeń"/"orzecznictwo" systematycznie pomija format "pojedyncze
ogłoszenia w aktualnościach" — przy kolejnych audytach warto dodatkowo
szukać po wzorcu sygnatury (np. "SD [numer]/[rok]") i słowie "ogłoszenia",
nie tylko po nazwach sekcji typu "archiwum".

ADWOKATURA-ORZECZENIA — DWUNASTA TURA (2026-10-03, na żądanie użytkownika:
„nowa ORA Kielce — dodaj do obserwacji”): ⚠️ PRZESŁANKA ŻĄDANIA SKORYGOWANA —
Kielce NIE są nową izbą: lista NRA (adwokatura.pl/izby-adwokackie/) podaje
Izbę Adwokacką w Kielcach jako poz. 7 z 24, a podtabela miała ją od tury IX.
Wykonano: (1) rewalidację Kielc pełnym fetchem menu i paginacji aktualności
(lekcja Poznania) — ❌ potwierdzone ponownie, wiersz wydzielony z 👁 OBSERWACJĄ;
(2) zestawienie podtabeli z listą NRA — WYKRYTY BŁĄD: Łódź (poz. 11) nie
występowała w podtabeli wcale, a wiersz „9 z 24” wymieniał 8 izb. Łódź
sprawdzona bezpośrednio — ❌, jedyny materiał to komunikat rzecznika z 2016 r.
o wszczęciu (RD 84/16), nie orzeczenie. Stan: 16/24 sprawdzonych bezpośrednio,
15/16 negatywnie, 1/16 (Poznań) wybiórczo; 8/24 nadal bez pełnego fetchu.
LEKCJA: bramka kompletności listy — przed każdym wnioskiem „N z 24” zestawić
podtabelę z aktualną listą izb NRA, a nie z poprzednią wersją podtabeli.
```

## DEFINICJE — prawo-polskie-v2/krajowe/shared/definicje/

- `prawo-polskie-v2/krajowe/shared/definicje/DEF-INTERES-WLASNY-WYLACZENIA.md` — ⚠️ NOWE: pełnomocnik —
  konflikt interesów i interes własny (zakaz reprezentowania sprzecznych
  interesów, skutek: odpowiedzialność dyscyplinarna ≠ automatyczna nieważność
  postępowania, art. 379 KPC), pełnomocnik jako świadek w tej samej sprawie

## ORKA-BAS — Definicje wspomagające (shared/ORKA-BAS-LEKSYKON.md)

Przy sprawach z tej dziedziny rozważ doładowanie (`view`) definicji:
- BAS-W29 Pełnomocnik / obrońca z urzędu (art. 117 KPC / art. 78-81a KPK —
  obligatoryjny vs fakultatywny, kryteria ETPCz art. 6 §3 lit. c)

<!-- lex:wykonuje-aplikacja: REJESTR-MODULOW -->
## Moduły (17 łącznie — ✓ 17 OK, ☐ 0 STUB)

```
SĄDOWNICTWO I PROCEDURA:
  [✓] OK    mod-ustawa-sedziowie-referendarze-kuratorzy
              (USP, wyłączenie sędziego, odpowiedzialność dyscyplinarna,
               skarga na orzeczenie referendarza, kuratorzy sądowi)
  [✓] OK    mod-KPC-biegli-sadowi-opinie
              (powołanie biegłego, zarzuty do opinii, wynagrodzenie,
               metodologia, opinia uzupełniająca, instytut)
  [✓] OK    mod-KSCU-koszty-sadowe-i-pomoc-prawna
              (⚡ nowy t.j. Dz.U. 2025 poz. 1228; opłaty od pozwu, zwolnienie,
               prawo pomocy, wynagrodzenie pełnomocnika z urzędu)
  [✓] OK    mod-KPC-arbitraz-mediacja-ADR
              (arbitraż KPC art. 1154–1217, mediacja art. 183¹–183¹⁵,
               Konwencja nowojorska, regulaminy SA KIG/Lewiatan;
               pełny framework ADR → DR-07/mod-ustawa-arbitraz-mediacja)
  [✓] OK    mod-techniki-mediacyjne-negocjacyjne  — dodany 2026-07-17,
              rozbudowany 2026-07-17 (v1.1), skorygowany 2026-07-17 (v1.2 —
              zastąpiono autorskie przypuszczenia realną literaturą: Koło
              Konfliktu Moore'a, PCM, Lewicki i in.): warstwa TECHNIK (nie
              procedury) — 5 zasad mediacji, przygotowanie w 5 krokach
              (Waszkiewicz: zbieranie informacji, wyznaczanie celów wg Koła
              Konfliktu Moore'a, plan, logistyka, analiza) + przygotowanie
              z perspektywy MEDIATORA (sesje wstępne, screening, za PCM),
              ustalanie priorytetów/kolejności kwestii, style/modele,
              typy negocjacji (transakcyjne/rozjemcze, dystrybucyjne/
              integracyjne), negocjacje oparte na interesach (Fisher/Ury),
              BATNA/ZOPA, techniki komunikacyjne, caucus, nierównowaga siły.
              Wypełnia lukę odnotowaną w CHECKLIST-DEDUP ("brak modułu
              ogólnego"). Komplementarny z mod-KPC-arbitraz-mediacja-ADR
              powyżej.

SĄD WŁAŚCIWY (siedziby i obszary sądów powszechnych):
  [✓] NOWY  mod-wlasciwosc-miejscowa-sadow-powszechnych
              (rozporządzenie MS z 28.12.2018, t.j. Dz.U. 2026 poz. 492;
               319 SR → SO → SA, zakres spraw, 9 miast dzielonych;
               aplikacja: court_for_address i SĄD SPRAWY; bez aplikacji:
               references/wlasciwosc-sadow-tj-2026-492.tsv)

PROKURATURA I ORGANY OCHRONY PRAWA:
  [✓] OK    mod-PrProkuratura-organy-ochrony-prawa
              (Prawo o prokuraturze Dz.U. 2026 poz. 810 t.j. ze zm.;
               ⚡ EPPO: ustawa Dz.U. 2025 poz. 304 od 2025;
               skargi na czynności, nadzór, bezczynność)

REGULATORZY:
  [✓] OK    mod-ustawa-regulatorzy-UOKiK-URE-UKE-KNF
              (decyzje sektorowe, kary, Dz.U. 2025 poz. 1714 UOKiK,
               Dz.U. 2026 poz. 43 URE, Dz.U. 2024 poz. 1221 UKE
               (zm. m.in. Dz.U. 2026 poz. 815, od 4.07.2026);
               ⚠️ kontrola sądowa: UOKiK, URE, UKE (art. 440 PKE) → SOKiK; KNF → WSA/NSA)

ODPOWIEDZIALNOŚĆ DYSCYPLINARNA:
  [✓] OK    mod-ustawa-odpowiedzialnosc-dyscyplinarna-zawodow
              (adwokaci, radcowie, lekarze, notariusze, komornicy —
               postępowania, kary, przedawnienie, tryby zaskarżenia)

ZAWODY PRAWNICZE — USTAWY KORPORACYJNE:
  [✓] OK    mod-ustawa-adwokatura
              (Dz.U. 2024 poz. 1564; tajemnica adwokacka; OC;
               odpowiedzialność dyscyplinarna: dwie instancje + kasacja do SN;
               pełny intake/strategia/quality gate)
  [✓] OK    mod-ustawa-radcowie-prawni
              (Dz.U. 2024 poz. 499; zm. m.in. Dz.U. 2025 poz. 1172, 2026 poz. 731 od 18.06.2026;
               pełny intake/strategia/quality gate)
  [✓] OK    mod-ustawa-notariat
              (**Dz.U. 2026 poz. 614 t.j.** ✅ [VER] RZĄD 1 2026-09-10i — obwieszczenie z 30.04.2026, akt bazowy Dz.U. 1991 nr 22 poz. 91, zm. po t.j.: Dz.U. 2026 poz. 1099 od 19.11.2026 (art. 92a); ⛔ poprzedni zapis „brak t.j." był nieprawdziwy; taksa notarialna
               TYLKO z rozp. MS; NTE art. 777 KPC; odmowa czynności;
               pełny intake/strategia/quality gate)
  [✓] OK    mod-ustawa-komornicy-sadowi-zawod
              (Dz.U. 2026 poz. 881 t.j.; opłaty TYLKO z ustawy o kosztach komorniczych (Dz.U. 2024 poz. 377 t.j.); OC;
               skarga art. 767 KPC; odpowiedzialność dyscyplinarna;
               wybór komornika; pełny intake/strategia/quality gate)
  [✓] NOWY  mod-ustawa-rzecznicy-patentowi-zawod
              (Dz.U. 2026 poz. 778 t.j. + nowelizacja Dz.U. 2025 poz. 1679
               [PESEL w rejestrze, w życie 3.02.2026]; zawód zaufania
               publicznego z mocy art. 1 ustawy; samorząd PIRP/KRRP;
               zastępstwo przed UP RP/sądami w sprawach IP z wyjątkiem
               postępowania karnego; pełny intake/mapa proceduralna/quality gate)
  [✓] NOWY  mod-ustawa-lekarz-sadowy
              (lekarz sądowy Dz.U. 2007 poz. 849: zaświadczenie o niezdolności do stawiennictwa (art. 214¹ KPC), wykaz prezesa sądu okręgowego, rejestr, wynagrodzenie)
  [✓] NOWY  mod-ustawa-nieodplatna-pomoc-prawna
              (nieodpłatna pomoc prawna Dz.U. 2026 poz. 44: uprawnieni (oświadczenie), punkty, mediacja, poradnictwo obywatelskie)
  [✓] NOWY  mod-przepisy-wprowadzajace-DR12
              (przepisy wprowadzające (DR-12): przepisy intertemporalne i przejściowe ustaw wprowadzających, z pominięciem przepisów zmieniających)
```

## Jak wywołać

```
view dr-12-sadownictwo-prokuratura-zawody-prawnicze/modules/[nazwa-modulu].md
```

## Lokalna mapa aktów prawnych

```
view dr-12-sadownictwo-prokuratura-zawody-prawnicze/MAPA-AKTOW.md
```

Akt bez wiersza w mapie: katalog wszystkich obowiązujących tekstów jednolitych dziedziny w konwencji modułów (t.j., zmiany po t.j., moduły) — `dr-12-sadownictwo-prokuratura-zawody-prawnicze/KATALOG-TJ.md`. Brzmienie przepisu zawsze z ELI.
Wzory urzędowe dziedziny (rozporządzenia ze wzorami, formularze urzędów; przed użyciem sprawdź aktualność — `JUR:wzory-urzedowe`) — `dr-12-sadownictwo-prokuratura-zawody-prawnicze/WZORY-URZEDOWE.md`.

## Mapa pokrycia treściowego (planowanie rozwoju skilla)

Rejestr informacyjny — NIE krok obowiązkowy przy obsłudze konkretnej sprawy.
Jedyne bieżące źródło statusu pokrycia tego DR (por. `prawny-router-v3/references/pokrycie-dziedzinowe.md`);
przy nowelizacji pokazuje, czy dotknięty fragment ma treść do zaktualizowania:

```
view dr-12-sadownictwo-prokuratura-zawody-prawnicze/MAPA-POKRYCIA.md
```

## Powiązania zewnętrzne

- Wchodzi z: `prawo-polskie-v2` → `ROUTING-MAP.md` → ten skill
- USP / ustrój sądów: `dr-01` → `mod-USP-ustroj-sadow-powszechnych`
- Arbitraż / mediacja (pełny framework): `dr-07` → `mod-ustawa-arbitraz-mediacja`
- Notariat (czynności notarialne w rejestrach): `dr-07` → `mod-PrNotariat-notariat-rejestry`
- KPK (obrońca w procesie karnym): `dr-03`
- Egzekucja komornicza (tryb KPC) — patrz `shared/...` lub `mod-ustawa-komornicy-sadowi-zawod` (sekcja "Łącz obowiązkowo z")
- PPSA (skargi na KNF i decyzje UKE spoza art. 440 PKE; UOKiK i URE → SOKiK, tryb KPC): `dr-05-prawo-administracyjne-sadowoadministracyjne/modules/mod-PPSA-terminy-kasacja-prawo-pomocy.md` (a dla posiedzeń/orzeczeń doładuj odpowiedni moduł PPSA DR05)
- Wychodzi do: `pisma-procesowe-v3` / `analiza-sadowa-v6` / `orzeczenia-sadowe-v2`

## ⚖️ DISCLAIMER (obowiązkowy)

Po zakończeniu analizy lub przed oddaniem odpowiedzi zawierającej ocenę prawną:

```text
view shared/DISCLAIMER.md
```

Wybierz wariant odpowiedni do trybu:
- **PRAWNIK / kancelaria** → wariant techniczny (art. 4 Prawa o adwokaturze / art. 6 u.r.p.)
- **LAIK / pro se** → wariant uproszczony (informacja ≠ porada prawna)

Disclaimer musi być **ostatnim elementem** każdej odpowiedzi zawierającej analizę prawną,
ocenę szans, kwalifikację prawną lub interpretację przepisu.
