# ESSENTIALIA — regulaminy, uchwały/protokoły, pełnomocnictwa
## Analizator Umów v1 · Moduł generator/ (wczytywany przez workflows/generator-regulaminu.md i workflows/generator-dokumentow-korporacyjnych.md)

> HARD GATE: przepisy poniżej wymagają weryfikacji online przy każdym użyciu
> w konkretnej sprawie (R1 w `rdzen-generowania.md`). Oznaczenia `[VER: ...]`
> poniżej pochodzą z research przeprowadzonego przy tworzeniu tego modułu —
> **nie zwalniają** z ponownej weryfikacji przy generowaniu konkretnego dokumentu
> dla klienta, jeśli sesja jest inna niż sesja utworzenia tego pliku.

---

## §1 REGULAMIN ŚWIADCZENIA USŁUG DROGĄ ELEKTRONICZNĄ (art. 8 u.ś.u.d.e.)

**Podstawa:** art. 8 ustawy z 18.07.2002 r. o świadczeniu usług drogą elektroniczną
(t.j. Dz.U. 2024 poz. 1513, zm. Dz.U. 2026 poz. 1296 — art. 8 bez zmian) [VER: isap/arslege, zob. R1 przy użyciu].

**Essentialia minimalne (art. 8 ust. 3):**
1. rodzaje i zakres usług świadczonych drogą elektroniczną;
2. warunki świadczenia usług, w tym: (a) wymagania techniczne niezbędne do
   współpracy z systemem teleinformatycznym usługodawcy, (b) zakaz dostarczania
   przez usługobiorcę treści o charakterze bezprawnym;
3. warunki zawierania i rozwiązywania umów o świadczenie usług drogą elektroniczną;
4. tryb postępowania reklamacyjnego.

**Obowiązek towarzyszący (art. 8 ust. 1):** nieodpłatne udostępnienie regulaminu
usługobiorcy **przed** zawarciem umowy, w formie umożliwiającej pozyskanie,
odtworzenie i utrwalenie treści. Postanowienia nieudostępnione w ten sposób nie
wiążą usługobiorcy (art. 8 ust. 2) — sankcja kluczowa dla treningu użytkownika:
sam fakt istnienia regulaminu nie wystarcza, liczy się dowód udostępnienia.

**Rozszerzenia zależne od typu serwisu (dobieraj wg wywiadu):**
- **E-commerce (sklep):** dodaj warunki zawarcia umowy sprzedaży, prawo odstąpienia
  konsumenta (ustawa o prawach konsumenta), reklamację z tytułu braku zgodności towaru z umową (art. 43a i n. tej ustawy), dane
  o cenach i kosztach dostawy — routing do `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J8-b2c.md` dla pełnej checklisty B2C.
- **SaaS/usługa cykliczna:** dodaj SLA, okres rozliczeniowy, warunki wypowiedzenia
  subskrypcji, poziom dostępności — routing do `mod-J6-it-konsorcjum.md`.
- **Platforma z UGC/treściami użytkowników:** dodaj zasady moderacji i zgłaszania
  treści bezprawnych (routing do DSA/Aktu o usługach cyfrowych — `mod-shared-regulatory-horizon.md`),
  ponieważ Akt o Usługach Cyfrowych rozszerza obowiązki regulaminowe względem
  „warunków korzystania z usług” równoważnych regulaminowi z u.ś.u.d.e.
- **Dane osobowe zbierane przez serwis:** regulamin **nie zastępuje** obowiązku
  informacyjnego RODO — odeślij do odrębnej Polityki Prywatności, patrz §J21.2
  w `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J21-rodo-archiwizacja-regulaminy.md`; nie mieszaj obu dokumentów w jednym
  pliku, chyba że klient świadomie wybierze wariant połączony (odnotuj to wybór).
- **Klauzule abuzywne / UOKiK:** każdy regulamin B2C generowany od zera przechodzi
  przez `prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-shared-abusive-clauses.md` PRZED finalizacją — nie po.

### § 1a SKLEP INTERNETOWY B2C — lista kompletności (sprawdź każdy punkt przed oddaniem)

Skróty: PK — ustawa o prawach konsumenta (t.j. Dz.U. 2026 poz. 1244), DSA — rozporządzenie (UE) 2022/2065.
[VER: ELI i EUR-Lex 2026-12-27; R1 przy użyciu]

1. **Usługi elektroniczne:** elementy z art. 8 ust. 3 u.ś.u.d.e. oraz dostęp do aktualnej informacji
   o szczególnych zagrożeniach związanych z usługą i o wprowadzanym oprogramowaniu lub danych, np. plikach
   cookie (art. 6 u.ś.u.d.e.).
2. **Złożenie zamówienia:** przycisk „zamówienie z obowiązkiem zapłaty” albo równoważny; bez niego umowa nie
   zostaje zawarta (art. 17 ust. 3–4 PK). Moment zawarcia umowy, konkretny termin przyjęcia zamówienia i zwrot
   wpłaty bez zbędnej zwłoki, gdy sprzedawca zamówienia nie przyjmie (termin 14 dni z art. 32 PK dotyczy
   odstąpienia, nie tej sytuacji). Potwierdzenie umowy na trwałym nośniku najpóźniej przy dostarczeniu (art. 21 PK).
3. **Odstąpienie:** 14 dni od objęcia towaru w posiadanie, przy kilku towarach dostarczanych osobno od ostatniego
   (art. 27–28 PK); zwrot płatności z kosztem dostarczenia i wstrzymanie zwrotu do otrzymania towaru lub dowodu
   odesłania (art. 32), koszt odesłania (art. 34), wyjątki pasujące do asortymentu (art. 38). Załączniki: **pouczenie**
   (zał. nr 1 do PK; doręczenie zgodnego pouczenia spełnia obowiązki z art. 12 ust. 1 pkt 9–11, art. 13 PK)
   **i formularz** (zał. nr 2). Odstąpienie także od umowy o Konto (termin od jej zawarcia, art. 28 pkt 2).
4. **Odstąpienie online:** funkcja „odstąp od umowy tutaj” dostępna przez cały termin, dane (imię i nazwisko,
   umowa, adres do potwierdzenia), osobny krok „potwierdź odstąpienie od umowy”, potwierdzenie na trwałym nośniku
   z treścią, datą i godziną (art. 11a dyrektywy 2011/83/UE). W PK brak odpowiednika w t.j. 2026 poz. 1244 —
   sprawdź stan wdrożenia; w regulaminie przewidź funkcję i napisz o tym w uwagach.
5. **Niezgodność towaru z umową:** naprawa lub wymiana na koszt sprzedawcy (art. 43d), obniżenie ceny albo odstąpienie
   (art. 43e), prawo powstrzymania się z zapłatą ceny (art. 43f), 2 lata (art. 43c); odpowiedź na reklamację w 14 dni,
   brak odpowiedzi = uznanie (art. 7a PK).
6. **Konto jako usługa cyfrowa:** zgodność z umową (art. 43k), zmiana tylko z przyczyn wskazanych w umowie, bez
   kosztów (art. 43p), wypowiedzenie w 30 dni przy zmianie istotnej i negatywnej (art. 43q PK).
7. **Opinie:** czy i jak sprzedawca sprawdza, że pochodzą od nabywców (art. 6 ust. 4 pkt 7 u.p.n.p.r.; zakazy:
   art. 7 pkt 25–26). Treści klientów: punkty kontaktowe dla organów i odbiorców wraz z językami (art. 11–12 DSA),
   zasady moderacji (art. 14), zgłaszanie treści nielegalnych z potwierdzeniem i decyzją (art. 16),
   uzasadnienie usunięcia lub blokady z pouczeniem o odwołaniu (art. 17 DSA).
8. **Kto jest chroniony:** zdefiniuj osobno konsumenta i osobę z art. 7aa PK (rozdz. 4, 5a i 5b) i przy każdym
   uprawnieniu wskaż, komu przysługuje; ogólne „Klient” tylko tam, gdzie postanowienie dotyczy wszystkich.
   Ograniczeń wobec innych przedsiębiorców nie dopisuj, jeśli zlecenie dotyczy sprzedaży konsumentom.
9. **Zmiana regulaminu:** zamknięta lista konkretnych przyczyn, uprzedzenie, prawo wypowiedzenia Konta, bez wpływu
   na złożone zamówienia.
10. **Informacja o dostępności** sklepu dla osób z niepełnosprawnościami (ustawa z 26.04.2024, Dz.U. 2024 poz. 731,
    art. 12 i 18; nie dotyczy usług mikroprzedsiębiorcy, art. 4 pkt 1) — odesłanie w regulaminie albo wzmianka w uwagach.
11. **Poza regulaminem, w uwagach dla sprzedawcy:** w ofercie każdego towaru dane producenta z adresem pocztowym
    i elektronicznym oraz informacje o bezpieczeństwie (art. 19 rozporządzenia (UE) 2023/988).

## §2 UCHWAŁY ORGANÓW SPÓŁKI I PROTOKOŁY (KSH)

**Zakres:** uchwały zarządu, uchwały zgromadzenia wspólników sp. z o.o., uchwały
walnego zgromadzenia S.A./P.S.A., wraz z protokołami.

**Tryby zwołania/podjęcia (rozróżnij w wywiadzie — kluczowe dla essentialia):**
- **Tryb formalny** — zwołanie zgodnie ze statutem/umową spółki (zaproszenia,
  terminy, porządek obrad) → protokół musi stwierdzać prawidłowość zwołania.
- **Tryb art. 240 KSH (odformalizowany; w S.A. art. 405 KSH)** — dopuszczalny, gdy cały kapitał
  zakładowy jest reprezentowany i nikt z obecnych nie zgłasza sprzeciwu co do
  odbycia zgromadzenia lub wniesienia spraw do porządku obrad; **nie wymaga**
  formalnego zwołania, ale protokół musi wprost stwierdzić spełnienie tych
  przesłanek — pominięcie tego stwierdzenia to najczęstszy błąd formalny
  [VER: art. 240 KSH przy generowaniu].
- **Uchwały pisemne (obiegowe)** — dopuszczalne, jeśli wszyscy wspólnicy
  wyrażą na piśmie zgodę na postanowienie, które ma być powzięte, albo na głosowanie
  pisemne (art. 227 § 2 KSH dla sp. z o.o.) — sam brak sprzeciwu nie wystarcza.

**Essentialia protokołu (art. 248 KSH i praktyka):**
1. data, miejsce, oznaczenie rodzaju zgromadzenia/posiedzenia;
2. stwierdzenie prawidłowości zwołania (tryb formalny) LUB stwierdzenie przesłanek
   trybu art. 240 KSH (tryb odformalizowany) — jedno z dwóch, nigdy pominięte;
3. stwierdzenie zdolności do powzięcia uchwał (kworum/reprezentowany kapitał);
4. lista obecności z podpisami (załącznik), ew. pełnomocnictwa dołączone do
   księgi protokołów — **członek zarządu i pracownik spółki nie mogą być
   pełnomocnikami na zgromadzeniu wspólników** (art. 243 § 3 KSH) — sprawdź to
   w wywiadzie, zanim wygenerujesz pełnomocnictwo na zgromadzenie; forma: sp. z o.o. i PSA — od
   3.12.2026 dokumentowa, chyba że umowa spółki przewiduje surowsze wymogi (art. 243 § 2 i art. 300⁹⁵ § 2 KSH,
   zm. Dz.U. 2026 poz. 1440; do pełnomocnictw udzielonych wcześniej — przepisy dotychczasowe); S.A.
   niepubliczna — pisemna pod rygorem nieważności (art. 412¹ § 1 KSH);
5. treść każdej podjętej uchwały (numer, przedmiot, dokładna treść — bez skrótów);
6. liczba głosów oddanych za/przeciw/wstrzymujących się przy każdej uchwale; przy wyborach, odwołaniu
   członków organów i w sprawach osobowych — zapis o głosowaniu tajnym (art. 247 § 2 KSH);
7. zgłoszone sprzeciwy (kto, do czego);
8. podpisy: obecnych, lub co najmniej przewodniczącego i osoby sporządzającej
   protokół (minimalny wymóg art. 248 § 1 KSH — tylko sp. z o.o.). PROTOKÓŁ NOTARIALNY jest potrzebny
   dla uchwał walnego zgromadzenia S.A. (art. 421 § 1 KSH), zmiany umowy sp. z o.o. (art. 255 § 3;
   wyjątek: wzorzec S24, § 4) i zmiany umowy PSA (art. 300¹⁰⁰ § 2) — nie generuj wtedy zwykłego protokołu;
9. wpis do księgi protokołów — odnotuj to jako czynność następczą, poza samym
   dokumentem uchwały.

**Numeracja uchwał:** ciągła w obrębie roku kalendarzowego lub kadencji organu —
ustal konwencję z klientem i stosuj konsekwentnie w całej relacji (nie tylko w
jednym dokumencie) — to częsty punkt niespójności przy generowaniu kolejnych
uchwał w oderwaniu od poprzednich.

**Materia zastrzeżona do uchwały wspólników (nie zarządu)** — jeśli generowana
uchwała dotyczy m.in. zatwierdzenia sprawozdań i absolutorium, zbycia
przedsiębiorstwa, nabycia/zbycia nieruchomości (chyba że umowa spółki stanowi
inaczej), zwrotu dopłat — zweryfikuj, że projekt trafia do właściwego organu,
nie do zarządu z automatu.

**Statut / umowa spółki jako akt założycielski** — essentialia i redakcja: patrz
`prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-FA-founders-dokumenty-zalozycielskie.md` § J20.5 (moduł już istnieje w
systemie, nie duplikuj). Ten plik (§2) dotyczy wyłącznie uchwał i protokołów
bieżących, nie samego aktu założycielskiego.

## §3 PEŁNOMOCNICTWA (art. 98–109 KC)

**Trzy rodzaje wg zakresu umocowania (art. 98 KC):**

| Rodzaj | Zakres | Forma | Kiedy stosować |
|---|---|---|---|
| **Ogólne** | czynności zwykłego zarządu | pisemna pod rygorem nieważności (art. 99 § 2 KC) | bieżące sprawy przedsiębiorstwa/majątku, bez czynności przekraczających zwykły zarząd |
| **Rodzajowe** | określony rodzaj czynności (np. „zawieranie umów najmu lokali”) | forma odpowiadająca czynności, do której upoważnia (art. 99 § 1 KC) | powtarzalne czynności jednego typu, przekraczające zwykły zarząd |
| **Szczególne (do poszczególnej czynności)** | jedna, konkretnie wskazana czynność | jw. — forma zależna od czynności | jednorazowa czynność, zwłaszcza wymagająca formy szczególnej (np. akt notarialny do zbycia nieruchomości) |

**Zasada formy (art. 99 § 1 KC):** forma pełnomocnictwa **musi odpowiadać** formie
wymaganej dla czynności, której dotyczy. Najczęstszy błąd przy generowaniu:
pełnomocnictwo w zwykłej formie pisemnej do czynności wymagającej aktu
notarialnego (np. zbycie/nabycie nieruchomości) — takie pełnomocnictwo jest
nieskuteczne dla tej czynności, niezależnie od intencji stron. Ustal w wywiadzie
**dokładną czynność**, zanim wybierzesz formę dokumentu.

**Essentialia treści pełnomocnictwa:**
1. oznaczenie mocodawcy (dane pełne — dla osoby prawnej: firma, siedziba, KRS/NIP,
   sposób reprezentacji przy udzielaniu — kto podpisuje w imieniu mocodawcy);
2. oznaczenie pełnomocnika (dane pełne, PESEL/nr dokumentu jeśli wymagane przez
   odbiorcę pełnomocnictwa, np. sąd, urząd, notariusz);
3. jednoznaczne określenie zakresu umocowania — rodzaj (ogólne/rodzajowe/
   szczególne) i **dokładny opis czynności lub kategorii czynności** (unikaj
   sformułowań blankietowych typu „wszelkie sprawy” przy pełnomocnictwie
   rodzajowym — to zaciera granicę z ogólnym i bywa kwestionowane);
4. ewentualne umocowanie do udzielania dalszych pełnomocnictw (substytucja) —
   musi wynikać z treści pełnomocnictwa, ustawy lub stosunku podstawowego (art. 106 KC); bez zapisu nie zakładaj go,
   a gdy klient substytucji nie chce, wyłącz ją wprost;
5. czas trwania / warunek wygaśnięcia — jeśli inny niż ustawowy (śmierć
   mocodawcy/pełnomocnika, odwołanie — art. 101 § 2 KC), zapisz to wprost, bo
   ograniczenie musi wynikać z treści stosunku prawnego będącego podstawą
   pełnomocnictwa;
6. data i podpis mocodawcy (oświadczenie jednostronne — pełnomocnik nie musi
   podpisywać samego dokumentu pełnomocnictwa, choć praktyka bywa różna przy
   odbiorze);
7. przy pełnomocnictwie procesowym (KPC) — odrębne, dodatkowe wymogi zakresowe
   (ogólne / do prowadzenia poszczególnych spraw / do niektórych czynności
   procesowych, art. 88 § 1 KPC) — routing do modułów proceduralnych systemu
   (`pisma-procesowe-v3`/`pisma-proste-v2`), nie do tego modułu.

**Prokura (art. 109¹ i n. KC)** — odrębna instytucja, nie „zwykłe” pełnomocnictwo:
udzielana przez przedsiębiorcę podlegającego wpisowi do CEIDG albo do rejestru przedsiębiorców KRS, obejmuje czynności
sądowe i pozasądowe związane z prowadzeniem przedsiębiorstwa (zbycie lub oddanie przedsiębiorstwa do czasowego
korzystania oraz zbycie i obciążenie nieruchomości — tylko z osobnym pełnomocnictwem do poszczególnej czynności,
art. 109³ KC); prokurentem może być tylko osoba fizyczna z pełną zdolnością do czynności prawnych (art. 109² § 2 KC); wymaga formy
pisemnej pod rygorem nieważności i zgłoszenia do CEIDG albo KRS (art. 109⁸ KC). Jeśli wywiad wskaże na prokurę,
NIE stosuj tabeli essentialia powyżej wprost — dopytaj o rodzaj prokury
(samoistna/łączna/oddziałowa) i zweryfikuj aktualne wymogi KRS przed generowaniem.

**Odwołanie i wygaśnięcie (art. 101 KC):** pełnomocnictwo może być odwołane w
każdym czasie (chyba że mocodawca zrzekł się odwołania z przyczyn uzasadnionych
treścią stosunku bazowego — zapisz to zastrzeżenie wprost, jeśli klient go chce).
Umocowanie wygasa ze śmiercią mocodawcy lub pełnomocnika, chyba że w
pełnomocnictwie zastrzeżono inaczej z takich samych przyczyn. Po wygaśnięciu
pełnomocnik ma obowiązek zwrócić dokument mocodawcy — warto to zapisać jako
przypomnienie w treści przy pełnomocnictwach długoterminowych.
