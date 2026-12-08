# MODUŁ G — UMOWY B2B I PODWYKONAWCZE
## Analizator Umów v1 · Moduł Ekspercki

> **Wczytaj ten moduł gdy:** umowa B2B (kontrakt menedżerski, ramowa współpracy,
> umowa o świadczenie usług między przedsiębiorcami), umowa podwykonawcza
> (budowlana, IT, produkcyjna), lub gdy wykrywasz ryzyko kwalifikacji pracowniczej.

---

> ⛔ HARD GATE — przed podaniem art. KP, KC, uSUS weryfikuj w ELI (RZĄD 1):
> isap.sejm.gov.pl → Kodeks pracy (t.j. aktualny) → art. 22 §1, §1¹, §1² (test stosunku pracy
>   + wprost wyrażony zakaz zastępowania umowy o pracę umową cywilnoprawną — patrz niżej)
> isap.sejm.gov.pl → Kodeks cywilny → art. 66–70 (oferta i przyjęcie), 353¹, 734–751 (zlecenie), 627–646 (dzieło)
> isap.sejm.gov.pl → ustawa o systemie ubezpieczeń społecznych → art. 8 ust. 2a (zbieg tytułów)
> Orzecznictwo SN dot. kwalifikacji: sn.pl / orzeczenia.ms.gov.pl — nie cytuj z pamięci.

## G.1 KWALIFIKACJA: B2B vs STOSUNEK PRACY

### Test kwalifikacji — wykonaj ZAWSZE dla każdej umowy B2B

Weryfikuj w ELI (RZĄD 1): art. 22 §1 i §1¹ KP (tekst jednolity).

```
CECHY STOSUNKU PRACY (art. 22 §1 KP):
Jeśli spełnione ≥ 3 z poniższych → prawdopodobny stosunek pracy:

□ [A] Osobiste wykonanie — praca musi być świadczona osobiście,
      brak możliwości delegowania na zastępcę bez zgody zlecającego
□ [B] Podporządkowanie — zlecający określa godziny, miejsce, sposób pracy
□ [C] Ciągłość — regularne, powtarzalne zlecenia, nie projekt jednorazowy
□ [D] Ryzyko po stronie zlecającego — wykonawca nie ponosi ryzyka ekonomicznego
□ [E] Narzędzia po stronie zlecającego — komputer, biuro, telefon należą do zlecającego
□ [F] Wyłączność — zakaz świadczenia usług innym podmiotom (bez wyjątków)
□ [G] Stała kwota — wynagrodzenie stałe miesięcznie, niezależne od rezultatu
□ [H] Polecenia służbowe — wykonawca zobowiązany do wykonywania bieżących poleceń

WYNIK TESTU:
  0–2 cechy → typowe B2B, niskie ryzyko
  3–4 cechy → strefa szara — OSTRZEŻENIE; zidentyfikuj i rekomenduj korektę
  5–8 cech  → pseudosamozatrudnienie; ALERT KRYTYCZNY:
              → ryzyko: PIP/ZUS może zakwalifikować jako UoP
              → skutki: zaległe składki ZUS za okres nieprzedawniony + odsetki + sankcje; termin przedawnienia weryfikuj w ustawie o SUS
              → podstawa: art. 22 §1¹ KP (nazwa umowy nie decyduje o jej
                charakterze) + art. 22 §1² KP (⭐ dodane 2026-09-27, FAZA
                3E/F-205 — dotąd niecytowany w tym module mimo że to
                WPROST wyrażony ustawowy zakaz, silniejszy argument niż
                samo orzecznictwo: „Nie jest dopuszczalne zastąpienie
                umowy o pracę umową cywilnoprawną przy zachowaniu
                warunków wykonywania pracy, określonych w § 1” — ✅ [VER:
                ELI (api.sejm.gov.pl), t.j. Dz.U. 2026 poz. 1245, art. 22
                §1², 2026-09-27]) + art. 8 ust. 2a ustawy o SUS

⭐⭐ AKTUALIZACJA STAWKI TESTU (od 08.07.2026, Dz.U. 2026 poz. 473) —
dodane 2026-07-20: wynik ALERT KRYTYCZNY (5-8 cech) NIE OZNACZA już
WYŁĄCZNIE ryzyka sądowego. Od tej daty okręgowy inspektor pracy MOŻE,
W DRODZE DECYZJI ADMINISTRACYJNEJ (⚠️ POPRAWIONE 2026-08-08: właściwy
przepis to art. 11 ust. 1 pkt 7a ustawy o PIP, NIE "art. 10 ust. 1 pkt
7a" jak podawała poprzednia wersja — potwierdzone jednoznacznie
oficjalnym tekstem ustawy [orka.sejm.gov.pl] i 5+ zgodnymi źródłami
— pełny opis mechanizmu, w tym niuanse temporalne i zakaz
retorsji: `dr-04-prawo-pracy-zus-swiadczenia/modules/mod-ustawa-PIP-inspekcja-pracy.md` sekcja 6.2,
NIE duplikuj tutaj), SAMODZIELNIE stwierdzić istnienie stosunku pracy —
BEZ POŚREDNICTWA sądu. Kluczowe dla OCENY RYZYKA w tym module:
  □ ✅ ROZSTRZYGNIĘTE 2026-08-08 (FLAGA F-19 ZAMKNIĘTA): odwołanie od
    decyzji ⭐⭐ WSTRZYMUJE WYKONANIE decyzji DO CZASU prawomocnego
    rozstrzygnięcia — TO ZASADA (odwrotnie niż WCZEŚNIEJSZA, BŁĘDNA
    wersja tej sekcji twierdziła) — WYJĄTEK: rygor natychmiastowej
    wykonalności, zastrzeżony dla decyzji dot. OSÓB POD SZCZEGÓLNĄ
    OCHRONĄ — PEŁNE uzasadnienie i źródła: `dr-04/mod-ustawa-PIP-
    inspekcja-pracy.md` sekcja 6.2 (NIE duplikuj tutaj)
  □ WARUNKIEM wydania decyzji jest wcześniejsze NIEWYKONANIE polecenia
    inspektora usunięcia nieprawidłowości — czyli podmiot DOSTAJE
    najpierw szansę na dobrowolną korektę (patrz G.1B niżej — jak
    faktycznie skorygować, nie deklaratywnie)
  □ TO OZNACZA: raport z tego testu, przy wyniku 5-8 cech, MUSI teraz
    informować klienta o RYZYKU ADMINISTRACYJNYM (szybszym, bez etapu
    sądowego) obok dotychczasowego ryzyka sądowego/ZUS-owego
```

**Weryfikacja online obowiązkowa:**
```
1. ELI (RZĄD 1) → Kodeks pracy → art. 22
2. ELI (RZĄD 1) → ustawa z 13.10.1998 o systemie ubezpieczeń społecznych → art. 8 ust. 2a
3. Oficjalnie: pip.gov.pl → aktualne stanowiska/komunikaty kontrolne; ISAP → art. 22 KP
```

---

## G.1B ZAKAZ "OŚWIADCZENIA DEKLARATORYJNEGO" JAKO NAPRAWY RYZYKA

> ⛔ REGUŁA WIĄŻĄCA dla trybu redakcji/draftu (tryb 2/3/4). Stosuj ZAWSZE,
> gdy wynik testu G.1 wynosi ≥3 cechy, a użytkownik oczekuje "poprawki"
> lub "zabezpieczenia" umowy przed przekwalifikowaniem.

**Klauzula typu:**
„Strony zgodnie oświadczają, że niniejsza Umowa nie stanowi umowy
o pracę w rozumieniu art. 22 §1 Kodeksu pracy, a jej przedmiotem jest
świadczenie usług w ramach działalności gospodarczej Wykonawcy, z którą
wiąże się ryzyko gospodarcze" — **nie jest środkiem prawnym eliminującym
ryzyko przekwalifikowania** i NIE WOLNO jej proponować jako rozwiązania.

```
DLACZEGO NIE DZIAŁA:
□ art. 22 §1¹ KP — o rodzaju stosunku prawnego decyduje SPOSÓB WYKONYWANIA
  umowy, nie nazwa ani deklaracja nadana przez strony (utrwalone stanowisko
  SN — weryfikuj aktualne orzecznictwo w orzeczenia.ms.gov.pl / sn.pl,
  nie cytuj sygnatur z pamięci)
□ Sąd/ZUS/PIP bada FAKTYCZNY sposób świadczenia pracy, niezależnie od
  treści oświadczenia — deklaracja stron nie jest dowodem przeciwko
  ustaleniom faktycznym
□ Jeśli POZOSTAŁE postanowienia umowy (godziny, podporządkowanie,
  wyłączność, brak ryzyka ekonomicznego — patrz G.1) nadal spełniają
  ≥3 cechy testu, dodanie samego oświadczenia:
    a) nie zmienia wyniku testu ani o jeden punkt,
    b) tworzy WEWNĘTRZNĄ SPRZECZNOŚĆ w dokumencie — oświadczenie
       zaprzecza treści innych paragrafów tej samej umowy, co samo
       w sobie jest dodatkowym argumentem dla organu kontrolnego
       (dokument "sam się demaskuje")

OBOWIĄZEK PRZY GENEROWANIU DRAFTU:
□ NIGDY nie wstawiaj takiej klauzuli jako samodzielnej "poprawki" —
  jeśli użytkownik o to prosi, wyjaśnij wprost dlaczego nie zadziała
  (patrz wyżej) zamiast dostarczyć tekst klauzuli
□ Jeśli wynik testu G.1 to 5–8 cech → ALERT KRYTYCZNY musi zostać
  utrzymany w raporcie NAWET jeśli draft zawiera takie oświadczenie —
  zakaz "wyciszania" alertu przez samą obecność deklaracji
□ Jedyne realne rozwiązania: (a) faktyczna zmiana sposobu współpracy —
  konkretne postanowienia usuwające cechy z G.1 (np. zniesienie sztywnych
  godzin, dopuszczenie substytucji, przeniesienie ryzyka na wykonawcę,
  zniesienie wyłączności) — wskaż KTÓRE cechy i JAK je usunąć §-po-§;
  (b) rekomendacja zawarcia umowy o pracę, jeśli relacja faktycznie ma
  charakter pracowniczy
□ Po zaproponowaniu poprawek (a) — uruchom PONOWNIE test G.1 na całym
  poprawionym dokumencie (nie tylko na zmienionych klauzulach) i podaj
  nowy wynik liczbowy w raporcie — zgodnie z B.0 (synteza krzyżowa,
  mod-core-checklist.md)

PRECYZJA JĘZYKOWA (dotyczy też trybu LAIK):
□ Nazywaj cechy testu ich właściwym terminem prawnym (podporządkowanie,
  osobiste świadczenie, ryzyko gospodarcze, ciągłość) — nie zastępuj ich
  ogólnikowym opisem potocznym ("chodzi o to, żeby nie było za bardzo
  jak w pracy"); dla klienta-laika PO nazwaniu terminu dodaj JEDNO zdanie
  wyjaśnienia w prostym języku, dopasowane do konkretnej branży/rodzaju
  działalności z dokumentu — nie generyczny szablon niezależny od stanu
  faktycznego sprawy
```

---

## G.1C ⭐ KONKRETNE WSKAZÓWKI REDAKCYJNE — CO ZMIENIAĆ §-PO-§ (dodane 2026-07-20)

> Uzupełnienie G.1B — TAM wyjaśniono, DLACZEGO samo oświadczenie nie
> działa; TU konkretne, sprawdzone online wskazówki, JAK faktycznie
> skorygować poszczególne klauzule, z potwierdzonym orzecznictwem SN.

### Orzecznictwo potwierdzające kryteria testu G.1 (zweryfikowane 2026-07-20)

```
□ SN, postanowienie z 13.05.2020, I PK 121/19: podporządkowania NIE
  MOŻNA utożsamiać ze STAŁYM NADZOREM nad SPOSOBEM/TEMPEM wykonywania
  czynności — WYSTARCZY wskazanie ZADANIA i TERMINU, a następnie
  kontrola JAKOŚCI i TERMINOWOŚCI already wykonanej pracy — TO NIE
  JEST jeszcze podporządkowanie pracownicze. Kluczowe dla cechy [B]/[H]:
  sama kontrola REZULTATU (nie SPOSOBU) nie przesądza o stosunku pracy.
□ SN, wyrok z 10.05.2018, I PK 60/17: JEDNOSTRONNE wyznaczanie MIEJSCA
  wykonywania pracy ORAZ GODZIN — wskazuje na cechę CHARAKTERYSTYCZNĄ
  dla umowy o pracę (cecha [B] testu G.1)
□ SN, wyrok z 4.12.1997, I PKN 394/97: art. 22 §1¹ KP NIE MA
  zastosowania, gdy w łączącym strony stosunku BRAK podstawowych
  elementów (osobiste świadczenie + podporządkowanie organizacyjne/
  służbowe) — POTWIERDZA że test wymaga ŁĄCZNEGO wystąpienia cech,
  nie pojedynczego elementu
□ SN, wyrok z 28.10.1998, I PKN 416/98: BRAK bezwzględnego obowiązku
  OSOBISTEGO świadczenia (czyli dopuszczenie SUBSTYTUTA) WYKLUCZA
  możliwość zakwalifikowania jako umowa o pracę — POTWIERDZA znaczenie
  cechy [A] jako jednej z NAJSILNIEJSZYCH linii obrony
```

### Konkretne zmiany redakcyjne wg cechy testu G.1

```
CECHA [A] OSOBISTE WYKONANIE → NAPRAW przez:
  □ Wprost DOPUŚĆ możliwość wykonania czynności przez OSOBĘ TRZECIĄ
    (substytuta), z określeniem ODPOWIEDZIALNOŚCI zleceniobiorcy za
    jej działania — to JEDNA Z NAJSILNIEJSZYCH klauzul obronnych
    (I PKN 416/98) — ALE musi być REALNA, nie tylko "na papierze"
    (patrz G.1B — sprzeczność z faktycznym wykonywaniem demaskuje umowę)

CECHA [B] PODPORZĄDKOWANIE (miejsce/godziny/sposób) → NAPRAW przez:
  □ UNIKAJ określania SZTYWNEGO miejsca wykonywania czynności, chyba
    że jest to OBIEKTYWNIE konieczne dla natury usługi (np. obsługa
    konkretnej maszyny w konkretnej lokalizacji)
  □ Opisuj REZULTAT lub CZYNNOŚĆ do wykonania, NIE "bycie do
    dyspozycji" zlecającego
  □ NIE FORMUŁUJ zapisów o BIEŻĄCYM nadzorze typowym dla relacji
    przełożony-pracownik — kontrola MOŻE dotyczyć TYLKO jakości i
    terminowości REZULTATU (zgodnie z I PK 121/19), NIE sposobu/tempa
    wykonywania
  □ Rozliczaj czynności BEZ odwoływania się do pojęcia "CZASU PRACY"
    ani sztywnych GRAFIKÓW — jeśli wymagane jest potwierdzanie liczby
    godzin (np. dla minimalnej stawki godzinowej przy zleceniu, art.
    8b ustawy o minimalnym wynagrodzeniu za pracę), ustal ODRĘBNY,
    UPROSZCZONY sposób potwierdzania, INNY niż ewidencja czasu pracy
    pracowników

CECHA [D]/[G] RYZYKO GOSPODARCZE / STAŁA KWOTA → NAPRAW przez:
  □ Wynagrodzenie opisz jako zależne od CZYNNOŚCI/USŁUGI/REZULTATU
    (nie "etat miesięczny" sformułowany jako stała pensja bez związku
    z wykonaną pracą)
  □ Rozważ elementy RZECZYWISTEGO ryzyka ekonomicznego wykonawcy
    (własne narzędzia, własna odpowiedzialność za wady, możliwość
    świadczenia dla innych podmiotów)

CECHA [F] WYŁĄCZNOŚĆ → NAPRAW przez:
  □ UNIKAJ całkowitego zakazu świadczenia usług innym podmiotom BEZ
    WYJĄTKÓW — jeśli ograniczenie jest uzasadnione (np. konkurencja
    bezpośrednia), OGRANICZ je do KONKRETNYCH, wąsko określonych
    podmiotów/branż, nie do "wszelkiej innej działalności zarobkowej"

⭐ SZCZEGÓLNY PRZYPADEK — UMOWA ZLECENIA Z WŁASNYM PRACODAWCĄ:
Zawarcie DODATKOWEJ umowy cywilnoprawnej (zlecenie) z tym SAMYM
podmiotem, u którego dana osoba JEST już zatrudniona na umowę o pracę,
NIE JEST zakazane SAMO W SOBIE — ALE jeśli dodatkowa umowa obejmuje
TE SAME obowiązki, wykonywane pod TYM SAMYM kierownictwem i wg TEJ
SAMEJ organizacji pracy — istnieją PODSTAWY do zakwestionowania jako
PRÓBY OBEJŚCIA przepisów o CZASIE PRACY/nadgodzinach (nie tylko
przepisów o stosunku pracy jako takim) — SANKCJA: grzywna od 1000 zł
do 30 000 zł (⚠️ zweryfikuj czy kwoty te zostały już zaktualizowane
zgodnie z podwyższonymi widełkami z reformy 2026, patrz odesłanie
wyżej do sekcji 6.3 mod-ustawa-PIP-inspekcja-pracy.md — MOŻLIWA
NIESPÓJNOŚĆ między źródłami co do aktualnych kwot, zweryfikuj na ISAP).
```

---

## G.1D ⭐ UMOWA RAMOWA ZLECENIA Z KONSTRUKCJĄ OFERTA–PRZYJĘCIE — RYZYKO PRZEKWALIFIKOWANIA (dodane 2026-09-27, FAZA 3E — naprawa F-205/U-14)

> Uzupełnienie G.1/G.1B/G.1C o konstrukcję częstą w praktyce (agencje pracy
> czasowej, platformy zleceń, stałi podwykonawcy usługowi): umowa RAMOWA
> zlecenia ustala warunki ogólne (stawki, IP, poufność, SLA), a POSZCZEGÓLNE
> zadania są przekazywane jako odrębne, każdorazowo akceptowane „zlecenia" —
> skonstruowane formalnie jako oferta i jej przyjęcie. Dotąd BRAK w systemie
> odrębnego opracowania tej konstrukcji (sprawdzone `grep` po całym
> `analizator-umow-v1` i `dr-04-prawo-pracy-zus-swiadczenia` — 0 trafień
> poza ogólnym testem G.1/G.1B).

### Podstawa cywilnoprawna (weryfikuj każdorazowo w ELI — RZĄD 1)

```
✅ [VER: ELI (api.sejm.gov.pl), t.j. KC Dz.U. 2026 poz. 795, 2026-09-27]

Konstrukcja oferta–przyjęcie (art. 66–70 KC):
„Art. 66 § 1. Oświadczenie drugiej stronie woli zawarcia umowy stanowi
ofertę, jeżeli określa istotne postanowienia tej umowy."
„Art. 68. Przyjęcie oferty dokonane z zastrzeżeniem zmiany lub uzupełnienia
jej treści poczytuje się za nową ofertę."
„Art. 69. Jeżeli według ustalonego w danych stosunkach zwyczaju lub według
treści oferty dojście do składającego ofertę oświadczenia drugiej strony
o jej przyjęciu nie jest wymagane [...] umowa dochodzi do skutku, skoro
druga strona w czasie właściwym przystąpi do jej wykonania" — ⚠️ TO
OZNACZA, że przy stałej współpracy samo PRZYSTĄPIENIE do wykonania
zleconego zadania (bez odrębnego pisemnego „przyjmuję") może już
prawnie stanowić zawarcie umowy jednostkowej — praktyczna konsekwencja:
brak formalnej akceptacji NIE dowodzi braku związania.

Zlecenie jako podstawa poszczególnych zadań (art. 734 §1, art. 750, 736 KC):
„Art. 734 § 1. Przez umowę zlecenia przyjmujący zlecenie zobowiązuje się
do dokonania określonej czynności prawnej dla dającego zlecenie." —
dla czynności FAKTYCZNYCH (nie prawnych) stosuje się ODPOWIEDNIO przez
art. 750 KC.
„Art. 736. Kto zawodowo trudni się załatwianiem czynności dla drugich,
powinien, jeżeli nie chce zlecenia przyjąć, zawiadomić o tym niezwłocznie
dającego zlecenie." — ⭐ KLUCZOWE: profesjonalista MA prawo odmówić
przyjęcia zlecenia; ustawa nakłada jedynie OBOWIĄZEK NIEZWŁOCZNEGO
ZAWIADOMIENIA o odmowie, NIE obowiązek przyjęcia. Milczenie nie jest
tu automatycznie zgodą — w przeciwieństwie do art. 68² KC (przedsiębiorcy
w stałych stosunkach gospodarczych), który przewiduje domniemanie
przyjęcia oferty przy braku niezwłocznej odpowiedzi — SPRAWDŹ, czy
umowa ramowa nie wprowadza WŁASNEGO zastrzeżenia „brak odpowiedzi w
terminie X = przyjęcie" (typowa klauzula w umowach ramowych) — TAKIE
zastrzeżenie odwraca ciężar bierności i jest kluczowe dla testu niżej.
```

### Test: czy konstrukcja oferta–przyjęcie jest REALNA czy POZORNA

```
Sam fakt nazwania poszczególnych zadań „ofertami” podlegającymi
„przyjęciu” NIE JEST środkiem prawnym eliminującym ryzyko przekwalifikowania
— to ten sam mechanizm co G.1B (deklaracja/nazwa nie decyduje o
charakterze stosunku, art. 22 §1¹ i §1² KP), zastosowany na poziomie
KONSTRUKCJI UMOWY RAMOWEJ zamiast pojedynczej klauzuli.

CZYNNIKI PRZEMAWIAJĄCE ZA TYM, ŻE KONSTRUKCJA JEST REALNA (niższe ryzyko):
□ Udokumentowane przypadki FAKTYCZNEJ odmowy przyjęcia zlecenia przez
  zleceniobiorcę bez negatywnych konsekwencji (brak kary, brak wypowiedzenia
  umowy ramowej, brak pomniejszenia przyszłych ofert)
□ Zmienna, nieregularna częstotliwość zleceń — nie zbliżona do 100% czasu
  pracy analogicznego etatu
□ Zleceniobiorca świadczy faktycznie (nie tylko formalnie) na rzecz
  więcej niż jednego podmiotu w porównywalnym okresie
  (patrz też cecha [F] testu G.1 — wyłączność)
□ Wynagrodzenie zależne wyłącznie od FAKTYCZNIE przyjętych i wykonanych
  zleceń (art. 744 KC — przy zleceniu odpłatnym wynagrodzenie należy się
  po wykonaniu), nie stała kwota „gotowości" niezależna od wolumenu
□ Umowa ramowa NIE nakłada na dającego zlecenie obowiązku zapewnienia
  minimalnego wolumenu ani na zleceniobiorcę obowiązku przyjęcia
  minimalnego wolumenu
□ Dopuszczona i realnie stosowana możliwość substytucji przy realizacji
  przyjętego zlecenia (art. 738 KC) — patrz cecha [A] testu G.1
□ Forma/tryb każdorazowej „oferty” pozostawia zleceniobiorcy realny czas
  i sposób na odmowę (nie: żądanie natychmiastowego przystąpienia w
  trybie art. 69 KC jako STAŁA praktyka, co eliminuje realną możliwość
  odmowy w praktyce)

CZYNNIKI WSKAZUJĄCE NA POZORNOŚĆ KONSTRUKCJI (ALERT — ryzyko przekwalifikowania
mimo formy „oferta–przyjęcie”):
□ Zleceniobiorca NIGDY (w praktyce, na przestrzeni całej współpracy) nie
  odmówił przyjęcia zlecenia — 100% akceptacji jest silną poszlaką braku
  RZECZYWISTEJ swobody odmowy, zwłaszcza łącznie z ciągłością (cecha [C]
  testu G.1)
□ Umowa ramowa zawiera klauzulę penalizującą odmowę (kara umowna, obniżenie
  stawki na przyszłość, wypowiedzenie umowy ramowej w razie odmowy) —
  TAKA klauzula sama w sobie znosi swobodę oferta–przyjęcie i jest
  jednym z NAJSILNIEJSZYCH dowodów pozorności konstrukcji
□ Klauzula „brak odpowiedzi w terminie X = przyjęcie” (domniemanie
  milczącej zgody) połączona z regularnym, cyklicznym przydzielaniem
  zadań — odwraca ciężar bierności tak, że faktyczna „akceptacja”
  wymaga aktywnego działania (odmowy), a nie odwrotnie — to zbliża
  konstrukcję do jednostronnego polecenia służbowego (cecha [H] testu G.1)
□ Zlecenia mają STAŁY, powtarzalny charakter (te same czynności, ten sam
  harmonogram, ta sama lokalizacja) — a nie zróżnicowane zadania
  projektowe — sugeruje to jedną CIĄGŁĄ relację sztucznie podzieloną
  na formalnie odrębne „zlecenia” dla celów dowodowych
□ Ekonomiczna zależność wyłącznie/w przeważającej mierze od jednego
  dającego zlecenie w całym okresie umowy ramowej (brak realnej
  możliwości/czasu na inną działalność zarobkową)
□ Brak faktycznej negocjacji warunków poszczególnych „ofert” — treść
  identyczna, jednostronnie narzucona, zleceniobiorca nie ma wpływu
  na zakres/termin/sposób wykonania poszczególnego zadania

WYNIK: jeśli przeważają czynniki z drugiej grupy — sąd/ZUS/PIP może
uznać, że seria formalnie odrębnych „zleceń przyjmowanych ofertą” to
w rzeczywistości JEDNA ciągła relacja o cechach stosunku pracy (test
G.1 stosuje się do CAŁOŚCI relacji z całego okresu, nie do pojedynczego
„zlecenia" z osobna) — przekwalifikowanie obejmuje wówczas CAŁY okres
współpracy w ramach umowy ramowej, ze skutkami jak w G.1 (zaległe składki,
ew. roszczenia pracownicze) oraz możliwością decyzji administracyjnej
inspektora pracy (patrz G.1 wyżej, aktualizacja od 08.07.2026).
```

### Rekomendacje redakcyjne — jak skonstruować RZECZYWISTĄ (nie pozorną) umowę ramową zlecenia

```
DLA DAJĄCEGO ZLECENIE (zamawiającego):
□ NIE wprowadzaj kar/sankcji za odmowę przyjęcia pojedynczego zlecenia
□ NIE zobowiązuj się do zapewnienia minimalnego wolumenu zleceń ANI
  nie żądaj od zleceniobiorcy gotowości przyjęcia minimalnego wolumenu —
  jeśli którakolwiek ze stron potrzebuje przewidywalności wolumenu,
  rozważ czy to w ogóle powinna być umowa zlecenia, czy raczej umowa
  o świadczenie usług z określonym z góry zakresem (inna kwalifikacja)
□ Dokumentuj (np. w systemie zleceń) każdą odmowę — jej istnienie jest
  dowodem ochronnym w razie kontroli
□ Unikaj klauzuli „brak odpowiedzi = przyjęcie” przy zleceniach o
  charakterze regularnym/powtarzalnym — jeśli potrzebna dla szybkości
  obrotu, ogranicz ją do zleceń o zmiennej treści, nie identycznych zadań

DLA PRZYJMUJĄCEGO ZLECENIE (wykonawcy):
□ Rzeczywiście korzystaj z prawa odmowy (art. 736 KC) choćby sporadycznie,
  jeśli odmowa jest uzasadniona — bierność przez cały okres współpracy
  osłabia argument o swobodzie
□ Zachowuj dokumentację świadczenia na rzecz innych podmiotów, jeśli to
  możliwe — przeciwdowód wyłączności faktycznej
□ Nie akceptuj klauzuli penalizującej odmowę — jeśli jest to warunkiem
  współpracy, to sama ta klauzula jest silnym argumentem ZA istnieniem
  stosunku pracy, nie przeciwko niemu

WSPÓLNE DLA OBU STRON — PO ZAPROPONOWANIU POPRAWEK:
□ Uruchom ponownie test G.1 na CAŁOŚCI faktycznego wzorca współpracy
  (nie tylko na treści umowy ramowej) — zgodnie z zasadą z G.1B, że
  o kwalifikacji decyduje SPOSÓB WYKONYWANIA, nie forma dokumentu
```

### Powiązanie z prawem pracy (dr-04)

```
Jeśli analiza dotyczy strony pracowniczej relacji (np. spór o ustalenie
istnienia stosunku pracy, odwołanie od decyzji inspektora pracy) —
wczytaj dodatkowo `dr-04-prawo-pracy-zus-swiadczenia/modules/mod-KP-prawo-pracy.md`
(sekcja kwalifikacji prawnej stosunku, tabela kontrargumentów/ryzyk) oraz
`dr-04-prawo-pracy-zus-swiadczenia/modules/mod-ustawa-PIP-inspekcja-pracy.md`
sekcja 6.2 (decyzja administracyjna inspektora pracy — mechanizm i tryb
odwoławczy). Ten moduł (G.1D) pozostaje właściwy dla analizy TREŚCI SAMEJ
UMOWY ramowej/zleceń; dr-04 — dla postępowania i skutków po stronie prawa
pracy/ZUS.
```

---

## G.2 PUŁAPKI W UMOWACH B2B — KATALOG EKSPERCKI

### PUŁAPKA 1 — Zakaz konkurencji bez limitów (HIGH RISK)
```
PROBLEM: Klauzula "Wykonawca nie może świadczyć usług podmiotom
         konkurencyjnym przez okres 2 lat po zakończeniu współpracy"
         → w B2B: klauzula wiąże (brak ochrony jak w KP art. 101²)
         → BRAK obowiązku odszkodowania (w przeciwieństwie do UoP!)
         → może faktycznie uniemożliwić działalność zawodową

ALERT: Zakaz B2B bez odszkodowania jest co do zasady ważny (KC art. 353¹),
       ale może być uznany za nadużycie prawa (art. 5 KC) lub sprzeczny
       z zasadami współżycia społecznego (art. 58 §2 KC) jeśli eliminuje
       możliwość zarobkowania.

PEŁNA ANALIZA (matryca reżimów, test ważności, wszystkie pułapki ZK-1 do ZK-11,
szablony klauzul, scoring, rekomendacje):
→ OBOWIĄZKOWO wczytaj: view prawo-polskie-v2/krajowe/analizator-umow-v1/references/zakaz-konkurencji.md (Moduł I)
  — jest to jedyne kompletne źródło dla zakazu konkurencji w tym systemie

Dla klauzuli poufności / NDA towarzyszącej umowie B2B (odrębna instytucja od
zakazu konkurencji — patrz Moduł I, Pułapka ZK-11):
→ view analizator-umow-v1/references/poufnosc-nda.md (Moduł K)
```

### PUŁAPKA 2 — Prawa autorskie "na wszelki wypadek" (HIGH RISK)
```
PROBLEM: "Wykonawca przenosi na Zamawiającego wszelkie majątkowe prawa autorskie
          do wszystkich utworów stworzonych w trakcie realizacji Umowy"
          → klauzula zbyt szeroka → może obejmować narzędzia, frameworki, open-source
          → brak określenia pól eksploatacji → art. 41 ust. 2 PrAut: bez wskazania pól → nieważna!
          → brak wynagrodzenia za przeniesienie → art. 43 PrAut: jeśli umowa o przeniesienie nie
            określa wynagrodzenia, twórcy należy się "wynagrodzenie odpowiednie"

WERYFIKUJ: ELI (RZĄD 1) → ustawa z 4.02.1994 o prawie autorskim → art. 41, 43, 45, 65

REKOMENDACJA:
  „§X ust. Y. Wykonawca przenosi na Zamawiającego autorskie prawa majątkowe
  wyłącznie do Rezultatów, zdefiniowanych w §1 pkt [X], na następujących polach
  eksploatacji: [lista: utrwalenie, zwielokrotnienie, publiczne udostępnienie, etc.].
  Przeniesienie nie obejmuje narzędzi, bibliotek i frameworków preistniejących
  przed zawarciem Umowy, w tym oprogramowania open-source. Wynagrodzenie za
  przeniesienie praw zawarte jest w wynagrodzeniu określonym w §[Y]."

PUŁAPKA: przeniesienie praw do "przyszłych utworów" nieznanych w chwili zawarcia umowy
→ art. 41 ust. 3 PrAut → nieważne w zakresie przekraczającym specyfikację
```

### PUŁAPKA 3 — Termin płatności >60 dni (MEDIUM/HIGH RISK)
```
PROBLEM: Termin płatności powyżej 60 dni w transakcjach handlowych
         → naruszenie ustawy z 8.03.2013 o przeciwdziałaniu nadmiernym opóźnieniom
           w transakcjach handlowych (weryfikuj: ELI (RZĄD 1), t.j. Dz.U. 2023 poz. 1790)
         → TWARDY LIMIT 60 dni (bez wyjątku) gdy dłużnikiem jest DUŻE PRZEDSIĘBIORSTWO,
           a wierzycielem jest MŚP (art. 7 ust. 2a ustawy)
         → Strony B2B symetryczne mogą umówić >60 dni jeśli nie jest rażąco nieuczciwe

WERYFIKUJ:
  isap.sejm.gov.pl → ustawa 2013 przeciwdziałanie nadmiernym opóźnieniom (t.j. Dz.U.2023.1790) → art. 7, 8, 10
  Sprawdź aktualny próg odsetek ustawowych za opóźnienie w transakcjach handlowych
  (M.P. 2025 poz. 602 — od 1.07.2025; wcześniej M.P. 2024 poz. 1106)

AUTOMATYCZNE UPRAWNIENIA WIERZYCIELA (bez klauzuli w umowie!):
  → Odsetki ustawowe za opóźnienie w transakcjach handlowych (wyższe niż zwykłe)
  → Rekompensata za koszty odzyskiwania należności (art. 10 ustawy) bez wezwania:
      • 40 EUR gdy wartość wierzytelności ≤ 5 000 zł
      • 70 EUR gdy wartość wierzytelności > 5 000 zł i < 50 000 zł
      • 100 EUR gdy wartość wierzytelności ≥ 50 000 zł
    (przeliczenie wg kursu NBP z ostatniego dnia roboczego miesiąca poprzedzającego wymagalność)
  → Prawo do rozwiązania lub zmiany postanowień umowy rażąco niesprawiedliwych

REKOMENDACJA:
  „§X Wynagrodzenie płatne będzie w terminie [14/30] dni od daty doręczenia
  faktury VAT, na rachunek bankowy Wykonawcy nr [IBAN].
  Za opóźnienie w płatności przysługują odsetki ustawowe za opóźnienie
  w transakcjach handlowych oraz rekompensata, o której mowa w ustawie
  z dnia 8 marca 2013 r. o przeciwdziałaniu nadmiernym opóźnieniom
  w transakcjach handlowych."
```

### PUŁAPKA 4 — Odpowiedzialność nieograniczona wykonawcy (CRITICAL)
```
PROBLEM: "Wykonawca ponosi pełną odpowiedzialność za wszelkie szkody"
         → w B2B brak limitu KP (art. 119 KP) → odpowiedzialność pełna włącznie z utraconym zyskiem
         → możliwa odpowiedzialność wielokrotnie przekraczająca wynagrodzenie

REKOMENDACJA DLA WYKONAWCY:
  „§X ust. Y. Łączna odpowiedzialność odszkodowawcza Wykonawcy z tytułu
  niewykonania lub nienależytego wykonania Umowy, niezależnie od podstawy
  prawnej roszczenia, ograniczona jest do [3-krotności / wartości] wynagrodzenia
  netto Wykonawcy z ostatnich [3/12] miesięcy realizacji Umowy, chyba że szkoda
  wynikła z winy umyślnej lub rażącego niedbalstwa Wykonawcy."

PUŁAPKA: Wyłączenie odpowiedzialności za winę umyślną → art. 473 §2 KC → bezskuteczne
```

### PUŁAPKA 5 — Kara umowna od wynagrodzenia (CRITICAL)
```
PROBLEM: "Kara umowna w wysokości 50% wartości umowy za każde naruszenie"
         → kara umowna może przekroczyć wynagrodzenie → de facto praca za darmo lub dopłata
         → kara umowna za zwłokę bez limitu → może narastać bez górnego pułapu

WERYFIKUJ: ELI (RZĄD 1) → KC → art. 483, 484 (miarkowanie)

REKOMENDACJA:
  „§X. Kary umowne nie mogą przekroczyć łącznie [20/30]% wynagrodzenia
  należnego Wykonawcy z tytułu realizacji Umowy. Kara za każdy dzień opóźnienia
  wynosi [0,1/0,5]% wynagrodzenia, nie więcej niż [X]% łącznie."
```

### PUŁAPKA 6 — Cesja wierzytelności wyłączona (MEDIUM RISK)
```
PROBLEM: "Wykonawca nie może przelewać wierzytelności wynikających z Umowy
          na osoby trzecie"
          → ogranicza faktoring i finansowanie wierzytelności
          → art. 509 §1 KC: cesja domyślnie dozwolona bez zgody dłużnika
          → blokada faktoringu = realne utrudnienie cash flow

UWAGA SZCZEGÓLNA: Weryfikuj czy Zamawiający jest dużym przedsiębiorcą —
  ustawa o przeciwdziałaniu nadmiernym opóźnieniom zakazuje takich klauzul
  w relacji: MŚP (wierzyciel) vs duże przedsiębiorstwo (dłużnik)

REKOMENDACJA:
  „§X. Cesja wierzytelności wymagać będzie uprzedniej pisemnej zgody Zamawiającego,
  która nie może być bezzasadnie odmówiona. Ograniczenie to nie dotyczy umów
  faktoringu zawieranych przez Wykonawcę z instytucją finansową."
```

### PUŁAPKA 7 — Poufność bez wyjątków i bez limitu (MEDIUM RISK)
```
PROBLEM: Klauzula poufności obejmująca "wszelkie informacje" bez wyjątków i bezterminowa:
  → uniemożliwia wykorzystanie doświadczenia zawodowego (portfolio, referencje)
  → nie wyłącza informacji publicznych, już znanych, ujawnionych przez prawo
  → może uniemożliwiać realizację obowiązków prawnych (np. kontrola skarbowa)

REKOMENDACJA:
  „§X. Obowiązek poufności nie dotyczy:
  a) informacji powszechnie znanych lub dostępnych publicznie;
  b) informacji, które Strona znała przed zawarciem Umowy;
  c) informacji ujawnionych Stronie przez osoby trzecie bez naruszenia zobowiązań;
  d) informacji, których ujawnienie wymagane jest przez przepisy prawa lub nakaz
     właściwego organu — wyłącznie w niezbędnym zakresie.
  Okres obowiązywania poufności wynosi [2/3] lata od zakończenia Umowy."
```

### PUŁAPKA 8 — Automatyczne przedłużenie bez limitu (MEDIUM RISK)
```
PROBLEM: "Umowa ulega automatycznemu przedłużeniu na kolejny okres, jeżeli żadna
          ze Stron nie złoży wypowiedzenia na [X] dni przed upływem okresu"
          → długi termin wypowiedzenia + automatyczne odnowienie = pułapka
          → szczególnie ryzykowne gdy termin wypowiedzenia = 90+ dni

REKOMENDACJA:
  „§X. Automatyczne przedłużenie może nastąpić nie więcej niż [2/3]-krotnie.
  Termin na złożenie wypowiedzenia wynosi [30] dni przed upływem okresu umowy.
  Zamawiający zobowiązuje się do przesłania Wykonawcy przypomnienia
  na [X] dni przed upływem terminu wypowiedzenia."
```

### PUŁAPKA 9 — Rozwiązanie umowy bez okresu wypowiedzenia "za naruszenie" (HIGH RISK)
```
PROBLEM: "Zamawiający może rozwiązać Umowę ze skutkiem natychmiastowym
          w przypadku jakiegokolwiek naruszenia jej postanowień przez Wykonawcę"
          → "jakiekolwiek naruszenie" = nawet formalne, nieistotne
          → Wykonawca traci wynagrodzenie za bieżący okres + może ponieść kary

WERYFIKUJ: ELI (RZĄD 1) → KC → art. 746 (umowa zlecenia) lub art. 644 (dzieło)
           Czy klauzula nie wyłącza prawa do wynagrodzenia za częściowe wykonanie?

REKOMENDACJA:
  „§X. Zamawiający może rozwiązać Umowę ze skutkiem natychmiastowym wyłącznie
  w przypadku istotnego naruszenia jej postanowień przez Wykonawcę, przy czym:
  a) Zamawiający uprzednio wezwał Wykonawcę na piśmie do usunięcia naruszenia;
  b) Wykonawca nie usunął naruszenia w terminie [14] dni od wezwania.
  Wykonawcy przysługuje wynagrodzenie za prace wykonane do dnia rozwiązania Umowy."
```

### PUŁAPKA 10 — Zakaz podwykonawstwa bez zgody (MEDIUM/HIGH RISK)
```
PROBLEM: "Wykonawca nie może powierzać realizacji Umowy podwykonawcom
          bez uprzedniej pisemnej zgody Zamawiającego"
          → w IT/kreatywnych: uniemożliwia skalowanie działalności
          → w budownictwie: specjalne przepisy o odpowiedzialności solidarnej

WERYFIKUJ (umowy budowlane):
  isap.sejm.gov.pl → KC → art. 647¹ (solidarna odpowiedzialność inwestora za podwykonawców)
  Sprawdź aktualny próg kwotowy i wymogi zgłoszenia podwykonawcy

REKOMENDACJA:
  „§X. Wykonawca może angażować podwykonawców bez zgody Zamawiającego,
  pod warunkiem że: (a) Wykonawca pozostaje odpowiedzialny za ich działania,
  (b) podwykonawcy są zobowiązani do zachowania poufności zgodnie z §[Y],
  (c) Wykonawca poinformuje Zamawiającego o tożsamości podwykonawcy na żądanie."
```

---

## G.3 UMOWY PODWYKONAWCZE BUDOWLANE — SPECJALNA SEKCJA

### Weryfikacja obligatoryjna: art. 647¹ KC (odpowiedzialność solidarna)

```
PROCEDURA:
1. Oficjalnie: ISAP → KC art. 647¹ w aktualnym tekście ujednoliconym; orzeczenia wyłącznie z sn.pl/orzeczenia.ms.gov.pl
2. ELI (RZĄD 1) → KC art. 647¹ — sprawdź aktualne brzmienie
3. Ustal: czy inwestor wyraził zgodę na podwykonawcę? (pisemnie / milcząco?)
4. Ustal: czy umowa podwykonawcza zawiera wynagrodzenie i zakres?

SKUTEK art. 647¹ KC:
  Inwestor odpowiada solidarnie z generalnym wykonawcą za zapłatę wynagrodzenia
  podwykonawcy — niezależnie od rozliczeń między inwestorem a GW.

PUŁAPKI SPECYFICZNE DLA BUDOWNICTWA:
```

**Pułapka B-1 — Brak pisemnego zgłoszenia podwykonawcy:**
```
MECHANIZM (art. 647¹ KC — aktualne brzmienie po nowelizacji 2017):
  → Odpowiedzialność solidarna inwestora powstaje gdy:
    (a) podwykonawca zgłoszony inwestorowi pisemnie PRZED przystąpieniem do robót,
        inwestor nie złożył sprzeciwu w ciągu 30 dni (lub krócej gdy umowa skraca),
    LUB
    (b) umowa GW z Inwestorem określa szczegółowy przedmiot robót podwykonawcy
        (art. 647¹ §2 KC)
  → Sprzeciw inwestora: forma pisemna pod rygorem nieważności (art. 647¹ §4 KC)
  → Inwestor odpowiada tylko do wysokości wynagrodzenia GW (art. 647¹ §3 KC)
  → Formularz sprzeciwu i zgłoszenia: wyłącznie forma pisemna!
→ ZAWSZE wymagaj pisemnego zgłoszenia podwykonawcy inwestorowi przed rozpoczęciem robót
→ Dokumentuj brak sprzeciwu (brak odpowiedzi w 30 dniach = odpowiedzialność inwestora)
→ Weryfikuj: ELI (RZĄD 1) → KC art. 647¹ (t.j. Dz.U. 2026 poz. 795)
```

**Pułapka B-2 — Wynagrodzenie podwykonawcy > wynagrodzenie GW:**
```
→ Inwestor odpowiada do wysokości wynagrodzenia GW (nie więcej)
→ Jeśli PW wynegocjował niższe wynagrodzenie niż PdW → ryzyko niedoboru
→ Weryfikuj: harmonogram płatności GW vs harmonogram płatności PW
```

**Pułapka B-3 — Kaskada kar umownych (CRITICAL):**
```
SCHEMAT: Inwestor → GW → Podwykonawca → Pod-podwykonawca
  Kara umowna Inwestora → GW (100%)
  GW przenosi karę → Podwykonawca (często 100% lub więcej!)
  EFEKT: Podwykonawca odpowiada za opóźnienia na całej budowie

REKOMENDACJA DLA PODWYKONAWCY:
  „§X. Kary umowne nałożone przez Inwestora lub Generalnego Wykonawcę
  mogą być przenoszone na Podwykonawcę wyłącznie w zakresie, w jakim
  opóźnienie lub wada wynika bezpośrednio z działania lub zaniechania
  Podwykonawcy. Podstawą naliczenia kary jest protokół wskazujący
  przyczynę i zakres naruszenia podpisany przez obie Strony."
```

**Pułapka B-4 — Retencja / kaucja gwarancyjna:**
```
PROBLEM: "Zamawiający potrąci 5% każdej faktury tytułem kaucji gwarancyjnej
          zwracanej po upływie okresu rękojmi"
          → Kaucja zablokowana przez 2-5 lat
          → Brak odsetek od kaucji = realna strata finansowa
          → Ryzyko upadłości GW i utraty kaucji

REKOMENDACJA:
  „§X. Kaucja gwarancyjna może zostać zastąpiona gwarancją bankową lub
  gwarancją ubezpieczeniową na żądanie Wykonawcy. Kaucja przechowywana
  jest na odrębnym rachunku escrow i oprocentowana. Zwrot kaucji nastąpi
  w terminie 30 dni po upływie okresu rękojmi i gwarancji."
```

**Pułapka B-5 — Rozszerzony zakres rękojmi:**
```
PROBLEM: Umowa wydłuża rękojmię do 5-10 lat dla robót budowlanych
WERYFIKUJ: ELI (RZĄD 1) → KC art. 568 (rękojmia nieruchomości = 5 lat)
           Strony mogą skrócić lub wydłużyć ten termin w B2B (art. 558 §1 KC)

ALERT: Rękojmia B2B może być ograniczona lub wyłączona — sprawdź klauzulę
```

---

## G.4 UMOWY PODWYKONAWCZE IT — ODESŁANIE DO MODUŁU J6

> ⛔ TREŚĆ PRZENIESIONA — nie duplikuj. Pułapki IT opisane szczegółowo w dedykowanym module.

Dla umów podwykonawczych IT (software development, SaaS, wdrożenia, licencje, SLA)
**obowiązkowo wczytaj**:

```
view analizator-umow-v1/references/mod-J6-it-konsorcjum.md
```

Moduł J6 zawiera pełne opracowanie pułapek IT, których skróty znajdują się w G.5:
- T&M cap → SD-3 / J6.2
- Acceptance criteria / odbiór → SD-2 / J6.2
- Escrow kodu → SD-4 / J6.2
- Licencja vs przeniesienie praw → SD-1 / J6.2 + szablony J6.5
- Change request / scope creep → SD-3 / J6.2
- SLA / uptime / kary → J6.3
- RODO w umowach IT → J6.4 + prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-shared-rodo.md

> **Uwaga G.2 Pułapka 2 vs J6 SD-1:** Pułapka 2 w G.2 (prawa autorskie B2B ogólnie)
> i SD-1 w J6 (prawa autorskie oprogramowania) to dwa poziomy szczegółowości:
> G.2 → zasady ogólne dla każdej umowy B2B;
> J6 SD-1 → szczegóły specyficzne dla oprogramowania (art. 74 PrAut, dekompilacja,
> open-source, pola eksploatacji dla SaaS). Wczytaj OBA gdy umowa dotyczy IT.

---

## G.5 CHECKLISTA ANALIZY UMOWY B2B/PODWYKONAWCZEJ

```
IDENTYFIKACJA:
□ Typ: B2B / podwykonawcza budowlana / podwykonawcza IT / ramowa / inna
□ Test pseudosamozatrudnienia (G.1) — ile cech stosunku pracy?
□ Jeśli tryb redakcji/draftu i wynik ≥3 cechy → obowiązkowo G.1B
  (zakaz oświadczenia deklaratoryjnego jako "naprawy")
□ Jeśli umowa to UMOWA RAMOWA ZLECENIA z systemem poszczególnych ofert/
  zleceń przyjmowanych odrębnie → obowiązkowo G.1D (test realności
  konstrukcji oferta–przyjęcie, ryzyko przekwalifikowania całości relacji)
□ Prawo właściwe — polskie? Inna jurysdykcja?

KLUCZOWE KLAUZULE DO WERYFIKACJI:
□ Zakaz konkurencji (Pułapka 1) — zakres, czas, odszkodowanie
  → Pełna analiza: view prawo-polskie-v2/krajowe/analizator-umow-v1/references/zakaz-konkurencji.md (Moduł I)
□ Prawa autorskie / IP (Pułapka 2) — pola eksploatacji, wyłączenia, wynagrodzenie
□ Termin płatności (Pułapka 3) — max 60 lub 30 dni; sprawdź ustawę
□ Limit odpowiedzialności (Pułapka 4) — czy jest? Czy uwzględnia winę umyślną?
□ Kary umowne (Pułapka 5) — symetria, cap, proporcjonalność
□ Cesja wierzytelności (Pułapka 6) — blokada faktoringu?
□ Poufność (Pułapka 7) — wyjątki, termin, zakres
  → Pełna analiza: view analizator-umow-v1/references/poufnosc-nda.md (Moduł K)
□ Automatyczne przedłużenie (Pułapka 8) — termin wypowiedzenia, max odnowień
□ Rozwiązanie natychmiastowe (Pułapka 9) — "jakiekolwiek naruszenie" = red flag
□ Podwykonawstwo (Pułapka 10) — zgoda, odpowiedzialność, budownictwo → art. 647¹

DODATKOWE DLA BUDOWLANYCH:
□ Zgłoszenie podwykonawcy do inwestora (B-1)
□ Cap kasy solidarnej (B-2)
□ Kaskada kar umownych (B-3)
□ Kaucja gwarancyjna — warunki zwrotu (B-4)
□ Rękojmia — termin i zakres (B-5)

DODATKOWE DLA IT:
  → OBOWIĄZKOWO wczytaj: view analizator-umow-v1/references/mod-J6-it-konsorcjum.md
□ T&M cap → J6 SD-3
□ Acceptance criteria / odbiór → J6 SD-2
□ Escrow kodu → J6 SD-4
□ Licencja vs przeniesienie → J6 SD-1
□ Change request / scope creep → J6 SD-3
□ SLA / uptime → J6.3

SCORING:
□ Balans B2B — tabela D.1 (sekcja "MODUŁ D — BALANS DOKUMENTU" w SKILL.md)
□ Raport końcowy — sekcja F.1 (sekcja "MODUŁ F — RAPORT KOŃCOWY" w SKILL.md)
```

---

## G.6 SZABLONY KLAUZUL EKSPERCKICH B2B

### Szablon: Zakaz konkurencji B2B (wersja wyważona)
```
§[X]. ZAKAZ KONKURENCJI
1. W trakcie obowiązywania Umowy Wykonawca zobowiązuje się nie świadczyć usług
   na rzecz podmiotów prowadzących działalność bezpośrednio konkurencyjną
   wobec Zamawiającego, wskazanych w Załączniku nr [X] do Umowy.
2. Po zakończeniu Umowy, przez okres [6] miesięcy, Wykonawca zobowiązuje się
   nie pozyskiwać aktywnie klientów Zamawiającego, z którymi Wykonawca miał
   bezpośredni kontakt w ramach realizacji Umowy.
3. Za każdy miesiąc obowiązywania zakazu po zakończeniu Umowy Zamawiający
   wypłaci Wykonawcy odszkodowanie w wysokości [X]% średniego miesięcznego
   wynagrodzenia netto z ostatnich 3 miesięcy współpracy.
4. Zakaz nie dotyczy branż i klientów niewymienionych w Załączniku nr [X].
```

### Szablon: Prawa autorskie B2B (wersja pełna)
```
§[X]. PRAWA AUTORSKIE I WŁASNOŚĆ INTELEKTUALNA
1. Z chwilą zapłaty pełnego wynagrodzenia Wykonawca przenosi na Zamawiającego
   autorskie prawa majątkowe do Rezultatów — zdefiniowanych w §1 pkt [Y] —
   na następujących polach eksploatacji:
   a) utrwalenie i zwielokrotnienie techniką cyfrową i analogową;
   b) publiczne wyświetlanie, odtwarzanie i udostępnianie;
   c) modyfikacja, adaptacja i tworzenie opracowań;
   d) wprowadzenie do obrotu i dystrybucja;
   e) najem i użyczenie egzemplarzy;
   f) nadawanie i reemitowanie;
   g) wystawienie i eksponowanie.
2. Przeniesienie praw nie obejmuje:
   a) narzędzi, frameworków, bibliotek i komponentów preistniejących;
   b) oprogramowania open-source (na które stosuje się odpowiednie licencje);
   c) materiałów chronionych prawem autorskim podmiotów trzecich.
3. Wykonawca udziela Zamawiającemu nieodpłatnej, niewyłącznej licencji
   na elementy wymienione w ust. 2, w zakresie niezbędnym do korzystania
   z Rezultatów zgodnie z ich przeznaczeniem.
4. Wykonawca oświadcza, że Rezultaty nie naruszają praw osób trzecich.
   W razie naruszenia Wykonawca przejmie obronę prawną na swój koszt.
```

### Szablon: Limit odpowiedzialności B2B (wersja wykonawcy)
```
§[X]. ODPOWIEDZIALNOŚĆ
1. Odpowiedzialność Wykonawcy z tytułu niewykonania lub nienależytego
   wykonania Umowy, niezależnie od podstawy prawnej, ograniczona jest do
   łącznej kwoty [3-krotności] wynagrodzenia netto Wykonawcy wypłaconego
   w ciągu [12] miesięcy poprzedzających zdarzenie szkodowe.
2. Wykonawca nie ponosi odpowiedzialności za:
   a) utratę zysków ani korzyści spodziewanych przez Zamawiającego;
   b) szkody pośrednie, wynikowe, specjalne ani karne;
   c) szkody wynikające z działania lub zaniechania Zamawiającego
      lub osób trzecich niezwiązanych z Wykonawcą.
3. Ograniczenia z ust. 1–2 nie stosuje się do szkód wyrządzonych umyślnie
   lub wskutek rażącego niedbalstwa Wykonawcy (art. 473 §2 KC).
```

---

## G.7 ELEMENTY OBOWIĄZKOWE, DOBRE PRAKTYKI I ZŁOTE ZASADY UMOWY B2B

> Dodane 2026-07-13m — uzupełnienie brakującego elementu (checklisty G.5 i
> szablony G.6 już istniały; brakowało odrębnej listy TREŚCI OBOWIĄZKOWEJ
> niezależnej od procesu analizy, oraz zestawu zasad przewodnich).

### G.7.1 Elementy obowiązkowe (bez których umowa B2B jest niekompletna lub ryzykowna)

```
KONIECZNE DO WAŻNOŚCI / EGZEKWOWALNOŚCI:
□ Oznaczenie stron: pełna firma, forma prawna, NIP, KRS/CEIDG, adres
  (weryfikuj aktualność wpisu — patrz shared/MCP-INTEGRACJA.md /
  KONEKTORY-REKOMENDOWANE.md: connector krs-example)
□ Przedmiot świadczenia — opisany na tyle precyzyjnie, by dało się
  ocenić wykonanie/niewykonanie (zakaz opisów blankietowych typu
  "usługi informatyczne wg potrzeb")
□ Wynagrodzenie LUB sposób jego ustalenia (art. 353¹ KC — swoboda umów,
  ale musi być oznaczalne; brak = ryzyko nieważności/sporu o wysokość)
□ Termin/sposób wykonania lub czas trwania umowy
□ Forma i skutki rozwiązania/wypowiedzenia
□ Prawo właściwe i sąd właściwy (istotne przy elemencie transgranicznym)

REKOMENDOWANE (nie obligatoryjne, ale ich brak = luka ryzyka — patrz G.2 Pułapki):
□ Zakres i limit odpowiedzialności (Pułapka 4)
□ Zasady poufności z określonymi wyjątkami (Pułapka 7)
□ Własność intelektualna — zakres przeniesienia/licencji (Pułapka 2)
□ Zasady podwykonawstwa/cesji (Pułapki 6, 10)
□ Klauzula siły wyższej
□ Klauzula salwatoryjna
```

### G.7.2 Dobre praktyki redakcyjne (pozytywne, nie tylko unikanie pułapek)

> Zaktualizowane 2026-07-13n po konfrontacji z praktyką kancelaryjną
> (Kancelaria Stawowski, KPR Kaczor Madejewska, Rautszko-legal, Mięsikowski
> i Wziętek — paraf­raza, nie cytat dosłowny) — dodano 3 pozycje poniżej,
> których pierwsza wersja nie uwzględniała.

```
□ Definiuj pojęcia kluczowe na początku umowy (§ Definicje), nie
  rozrzucaj definicji po całym dokumencie
□ Numeruj paragrafy i ustępy konsekwentnie — ułatwia odesłania i aneksowanie
□ Każdy termin (płatności, wykonania, wypowiedzenia) wyrażaj jednoznacznie
  (data kalendarzowa lub liczba dni + zdarzenie początkowe), nie opisowo
□ Kwoty: cyfrą + słownie, z walutą i wskazaniem netto/brutto
□ Odesłania do załączników — z dokładnym tytułem i datą załącznika,
  nie ogólnym "zgodnie z ustaleniami stron"
□ Klauzula integralności umowy (entire agreement) — jasno wskazuje, co
  zastępuje wcześniejsze ustalenia

DODANE PO KONFRONTACJI Z PRAKTYKĄ KANCELARYJNĄ (2026-07-13n):
□ Zweryfikuj kontrahenta PRZED podpisaniem: wpis w KRS/CEIDG (connector
  krs-example), historia finansowa, referencje — praktyka rekomendowana
  wprost jako "bezpieczne zawieranie umów B2B"
□ Jeśli umowę podpisuje pełnomocnik — zażądaj dokumentu pełnomocnictwa
  wskazującego kto go udzielił, w jakim zakresie i na jak długo; sam fakt
  twierdzenia "jestem pełnomocnikiem" nie potwierdza umocowania
□ Moment przeniesienia majątkowych praw autorskich — powiąż z zapłatą
  wynagrodzenia, nie tylko z powstaniem/ustaleniem utworu (typowy wzór
  przenosi prawa już w chwili powstania utworu, co jest mniej korzystne
  dla wykonawcy niż powiązanie z zapłatą)
```

### G.7.3 Złote zasady umów B2B

```
1. Symetria ryzyka > pozorna ochrona jednej strony — jednostronnie
   niekorzystna umowa częściej trafia do sądu i rzadziej jest wykonywana
   dobrowolnie.
2. Precyzja przedmiotu świadczenia zapobiega 80% sporów — większość
   sporów B2B to spory o zakres, nie o cenę.
3. Każdy limit (kwotowy, czasowy, terytorialny) musi mieć wyraźnie
   wskazaną wartość — brak limitu w klauzuli ryzyka = klauzula nieważna
   lub bezskuteczna przy kontroli sądowej (patrz G.2, art. 58 KC).
4. Nie kopiuj klauzul z niepowiązanych umów bez dostosowania definicji
   stron i przedmiotu — najczęstsze źródło wewnętrznych sprzeczności.
5. Jeśli klauzula brzmi dobrze dla obu stron — sprawdź, czy to
   rzeczywiście prawda, czy tylko brak jasności co do jej skutków.
```

---

*Moduł G / analizator-umow-v1 · Dla umów o pracę → prawo-polskie-v2/krajowe/analizator-umow-v1/references/umowy-o-prace.md (Moduł H)*
*Zakaz konkurencji (pełna analiza) → prawo-polskie-v2/krajowe/analizator-umow-v1/references/zakaz-konkurencji.md (Moduł I)*
*Poufność / NDA (pełna analiza) → analizator-umow-v1/references/poufnosc-nda.md (Moduł K)*
*Prawo weryfikuj w ELI (RZĄD 1) · Klauzule w rejestrze UOKiK · Zawsze aktualny tekst jednolity*

---

<a id="j9a-kod-ai"></a>
## MODUŁ J9a — KOD TWORZONY Z UDZIAŁEM AI: AUTORSTWO, UMOWA, DOWODY
### Pakiet PL · klucz `JUR:umowy-j9a-kod-ai` (wywołuje analizator-umow-v1 J9a; uzupełnia J9 i mod-shared-ai-act)

**Akt:** PrAut (ustawa o prawie autorskim i prawach pokrewnych) — t.j. Dz.U. 2025 poz. 24 (zm. po t.j.: 2026/1296, 2026/1477 — nie dotyczą art. 1, 8, 41, 53, 74) [VER: ELI DU/1994/83, 2026-12-08].
Moduł wskazuje przepis i jego funkcję (kwalifikator); brzmienie zawsze z ELI, orzeczenia TSUE z EUR-Lex (przeczytaj punkt wyroku przed cytatem).

### 1. Teza robocza (do weryfikacji w sprawie, nie gotowa odpowiedź)

| Przepis / źródło | Funkcja w analizie |
|---|---|
| art. 1 ust. 1 PrAut | utwór = przejaw działalności twórczej o indywidualnym charakterze; brak przejawu działalności człowieka → brak utworu |
| art. 1 ust. 2¹, art. 74 ust. 2 PrAut | chroniony sposób wyrażenia; idee, zasady, metody, koncepcje i idee łączy – nie |
| art. 8 ust. 1 PrAut | prawo przysługuje twórcy (człowiekowi); model AI nie jest twórcą |
| art. 74 ust. 3 PrAut | program pracownika w ramach obowiązków – prawa majątkowe pracodawcy, o ile umowa nie stanowi inaczej (B2B: nie działa, potrzebna umowa) |
| art. 41 ust. 2, art. 53 PrAut | przeniesienie: pola eksploatacji wyraźnie wymienione; forma pisemna pod rygorem nieważności |
| TSUE C-5/08 Infopaq (16.07.2009), C-406/10 SAS Institute (2.05.2012), C-683/17 Cofemel (12.09.2019) | unijne pojęcie utworu: własna twórczość intelektualna autora; funkcjonalność i język programowania poza ochroną (SAS) [VER: EUR-Lex, metadane 2026-12-08; punkty – odczytaj przed cytatem] |

**Wniosek ostrożny:** fragmenty, w których człowiek nie dokonał twórczych wyborów co do sposobu wyrażenia, mogą nie być
utworem. Prompt opisujący funkcję to zwykle idea (art. 74 ust. 2). Brak krajowego orzecznictwa przesądzającego status
kodu GenAI → odpowiedź wariantowa; nie twierdź, że kod jest albo nie jest chroniony, bez analizy udziału człowieka.

### 2. Test wkładu twórczego (per komponent, nie per repozytorium)

| Wkład człowieka | Ocena robocza |
|---|---|
| Kod napisany przez człowieka; AI tylko autouzupełnienie pojedynczych linii | wkład twórczy człowieka zwykle przeważa |
| Człowiek projektuje architekturę (podział na moduły, interfejsy, model danych), AI pisze implementację, człowiek wybiera, przerabia i scala | utwór możliwy co do wyborów człowieka widocznych w kodzie (struktura, selekcja, układ, istotne przeróbki); sama architektura jako idea – poza ochroną (art. 74 ust. 2) |
| Człowiek podaje funkcję w prompcie, AI generuje cały moduł, człowiek akceptuje bez zmian | wysokie ryzyko braku utworu w tym module |
| Kod AI + istotna redakcja człowieka (refaktoryzacja, optymalizacja, łączenie) | ochrona możliwa dla warstwy wkładu człowieka; ustal granicę |

Pytania intake: kto decydował o strukturze; ile kodu przeszło bez zmian; jaki model i konto (warunki licencyjne
dostawcy co do outputu i danych – sprawdź aktualny regulamin, nie z pamięci); czy kod mógł powielić cudzy kod (licencje OSS).

### 3. Dowody udziału człowieka (zbieraj w trakcie projektu)

- historia repozytorium: commity z autorem, opisy zmian, diff między wersją AI a wersją po redakcji;
- oznaczanie commitów z kodem AI (np. trailer w opisie commita) i odsetek kodu przyjętego bez zmian;
- zapis rozmów z modelem (prompty, odpowiedzi, odrzucone warianty) – z oceną poufności i RODO przed archiwizacją;
- dokumenty decyzji architektonicznych (ADR), diagramy, specyfikacje interfejsów z datą i autorem;
- przeglądy kodu (code review) – komentarze człowieka i wymuszone zmiany.

### 4. Klauzule – strona ZAMAWIAJĄCEGO

1. Oświadczenie o użyciu AI: lista narzędzi, zakres użycia, zgodność z ich warunkami (output może być wykorzystywany komercyjnie).
2. Przeniesienie autorskich praw majątkowych do utworów (art. 41 ust. 2, art. 53 – pola eksploatacji, forma pisemna)
   **oraz** przeniesienie / zobowiązanie do wydania wszystkich wyników prac, także niebędących utworami (know-how, kod
   bez ochrony), z zakazem dalszego korzystania przez wykonawcę – na wypadek braku utworu.
3. Gwarancja nienaruszania praw osób trzecich i zgodności z licencjami OSS (skan zależności i fragmentów), zwolnienie z odpowiedzialności.
4. Obowiązek prowadzenia i wydania dokumentacji z pkt 3 (repozytorium, ADR, rejestr użycia AI).
5. Zakaz wprowadzania danych poufnych zamawiającego do narzędzi AI bez zgody; tryby bez trenowania na danych.

### 5. Klauzule – strona WYKONAWCY

1. Wynagrodzenie za wynik prac, nie za „utwór” – brak ochrony nie obniża wynagrodzenia.
2. Gwarancja ograniczona do wiedzy wykonawcy i do kodu dostarczonego; wyłączenie odpowiedzialności za kod pochodzący z modelu w zakresie, w jakim zamawiający narzucił narzędzie.
3. Zastrzeżenie narzędzi i bibliotek własnych wykonawcy (licencja zamiast przeniesienia).
4. Zakres dokumentacji AI proporcjonalny i odpłatny ponad uzgodniony standard.

### 6. Routing

- Prawo autorskie ogólnie, licencje, pola eksploatacji → `analizator-umow-v1/references/mod-J9-ip-prawa-autorskie.md`.
- Obowiązki z AI Act (dostawca/podmiot stosujący, przejrzystość) → `analizator-umow-v1/references/mod-shared-ai-act.md`; DR-11 `mod-AI-Act-framework`.
- Spór o naruszenie, środki ochrony → DR-11 `mod-PrAut-wlasnosc-intelektualna-IP`.
- IP Box: interpretacja podatkowa nie dowodzi ochrony kodu GenAI prawem autorskim (DR-06).

