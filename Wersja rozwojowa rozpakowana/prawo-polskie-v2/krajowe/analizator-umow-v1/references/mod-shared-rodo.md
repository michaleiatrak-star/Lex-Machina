# MODUŁ SHARED-RODO — KLAUZULE RODO/GDPR W UMOWACH
## Analizator Umów v1 · Moduł Współdzielony

> **Wczytaj gdy:** umowa wiąże się z przetwarzaniem danych osobowych;
> brak DPA (umowy powierzenia) a strony wymieniają dane; SaaS, IT, HR,
> marketing, call center, biuro rachunkowe, hosting, CRM — każda z tych
> sytuacji wymaga DPA. Stosuj przy każdej umowie usługowej B2B.
>
> ⛔ ZAKRES vs J21 (prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J21-rodo-archiwizacja-regulaminy.md, NOWY
> 2026-06-15): ten moduł = klauzule RODO/DPA JAKO CZĘŚĆ UMOWY z
> kontrahentem. Dla SAMODZIELNYCH dokumentów wewnętrznych (polityka
> prywatności, RCP, PBI, upoważnienia, IOD, procedura naruszeń, archiwizacja/
> retencja, regulamin pracy/wynagradzania/ZFŚS) → J21.

> ⛔ HARD GATE — art. 28 RODO weryfikuj: eur-lex.europa.eu lub uodo.gov.pl
> Decyzje UODO: uodo.gov.pl/pl/decyzje-prezesa-uodo

---

## RO.1 PODSTAWA PRAWNA

```
Weryfikuj aktualne brzmienie:
  RODO: eur-lex.europa.eu → GDPR 2016/679 → art. 28
  Polska ustawa o ochronie danych osobowych: isap.sejm.gov.pl → Dz.U. 2019 poz. 1781

KLUCZOWY PRZEPIS — Art. 28 ust. 3 RODO:
  Umowa powierzenia (DPA) MUSI zawierać co najmniej:
  □ Przedmiot i czas trwania przetwarzania
  □ Charakter i cel przetwarzania
  □ Rodzaj danych osobowych i kategorie osób, których dane dotyczą
  □ Obowiązki i prawa administratora
  □ Przetwarzanie wyłącznie na udokumentowane polecenie administratora, także co do przekazywania danych
    do państwa trzeciego (lit. a) — sam zakaz przetwarzania w innym celu nie wystarcza
  □ Zobowiązanie do poufności osób przetwarzających dane
  □ Obowiązek wdrożenia środków bezpieczeństwa (art. 32 RODO)
  □ Warunki korzystania z podprocesora (podpowierzenie)
  □ Pomoc administratorowi w realizacji praw osób fizycznych
  □ Pomoc w wywiązaniu się z obowiązków z art. 32–36 RODO (bezpieczeństwo, naruszenia,
    ocena skutków, uprzednie konsultacje — lit. f)
  □ Usunięcie lub zwrot danych po zakończeniu przetwarzania
  □ Udostępnienie wszelkich niezbędnych informacji + prawo do audytu
  □ Forma pisemna, w tym elektroniczna (ust. 9)
  
  SANKCJA za brak DPA: art. 83 ust. 4 RODO → do 10 000 000 EUR, a w przypadku przedsiębiorstwa do 2 % całkowitego rocznego światowego obrotu z poprzedniego roku obrotowego, **kwota wyższa** (obowiązki z art. 8, 11, 25–39, 42 i 43). ⚠️ Przy kilku naruszeniach w tych samych lub powiązanych operacjach — łączna kara nie przekracza pułapu za najpoważniejsze naruszenie (ust. 3). Jednostki sektora finansów publicznych, instytuty badawcze i NBP: do 100 000 zł, a jednostki z art. 9 pkt 13 ustawy o finansach publicznych: do 10 000 zł (art. 102 ust. 1 i 2 ustawy o ochronie danych osobowych). ✅ [VER] RZĄD 1 2026-09-17u — Cellar (Urząd Publikacji UE), polska wersja CELEX 32016R0679
  Przykłady kar UODO za brak/wadliwą umowę powierzenia — zweryfikuj aktualne decyzje: uodo.gov.pl/pl/decyzje-prezesa-uodo
```

---

## RO.2 KIEDY WYMAGANA JEST UMOWA POWIERZENIA (DPA)?

```
TEST: Czy w związku z wykonaniem umowy głównej kontrahent będzie przetwarzał
      dane osobowe TWOICH klientów/pracowników/kontrahentów?

  □ Hosting / cloud (dane klientów na serwerach dostawcy) → DPA WYMAGANA
  □ CRM / ERP (dostawca widzi dane kontrahentów, klientów) → DPA WYMAGANA
  □ Biuro rachunkowe (przetwarza dane pracowników) → DPA WYMAGANA
  □ Agencja marketingowa (dane kontaktowe do kampanii) → DPA WYMAGANA
  □ Call center (obsługuje klientów na zlecenie) → DPA WYMAGANA
  □ Rekruter zewnętrzny (przetwarza CV kandydatów) → DPA WYMAGANA
  □ Szkolenia e-learning (dane pracowników w systemie) → DPA WYMAGANA
  □ Drukarnia (drukuje dokumenty z danymi osobowymi) → DPA WYMAGANA

  □ Sprzedaż produktu (kupujący nie przetwarza danych sprzedającego) → DPA NIE
  □ Umowa z osobą fizyczną (poza działalnością) → RÓŻNE REGUŁY
  □ Doradztwo prawne (adwokat jako oddzielny administrator) → DPA NIE (joint admin?)

ALERT: Brak DPA przy faktycznym przetwarzaniu = naruszenie art. 28 RODO
  → Kara UODO + odpowiedzialność cywilna wobec osób których dane dotyczą

STAWKA BŁĘDU: naruszenie art. 28 RODO zagrożone jest karą do 10 mln EUR albo 2% obrotu
(art. 83 ust. 4 lit. a RODO), także gdy umowa formalnie istnieje, lecz nie odzwierciedla faktycznego
zakresu przetwarzania (np. nie wymienia rzeczywiście używanych podprocesorów).
Wniosek praktyczny: sama obecność klauzuli odsyłającej do "Załącznika DPA" w umowie
głównej NIE jest wystarczająca — przy audycie zawsze weryfikuj, czy załącznik
FAKTYCZNIE istnieje i pokrywa wszystkie elementy z checklisty RO.3 KROK 3, oraz czy
odzwierciedla rzeczywisty, aktualny stan przetwarzania (nie tylko stan z dnia
podpisania umowy).
```

---

## RO.3 ANALIZA KLAUZUL RODO W UMOWIE GŁÓWNEJ

```
KROK 1 — IDENTYFIKACJA: Czy umowa w ogóle wspomina o danych osobowych?
  □ TAK — przejdź do KROK 2
  □ NIE — sprawdź czy dane osobowe faktycznie będą przetwarzane (test RO.2)
    → Brak wzmianki + faktyczne przetwarzanie = ALERT: brak DPA

KROK 2 — WERYFIKACJA KLAUZUL RODO W TREŚCI UMOWY:
  □ Czy jest odesłanie do oddzielnej umowy DPA? (optymalne)
  □ Czy umowa główna zawiera art. 28-compatible klauzule wprost?
  □ Czy klauzule są wystarczające czy tylko deklaratywne?

KROK 3 — LISTA KONTROLNA KLAUZUL DPA (wymagane przez art. 28 RODO):
  [ ] Cel i zakres przetwarzania danych → czy precyzyjnie wskazane?
  [ ] Rodzaj danych → czy wymienione kategorie?
  [ ] Kategorie osób → klienci / pracownicy / kontrahenci?
  [ ] Zakaz przetwarzania poza zleconym celem → czy jest?
  [ ] Poufność osób przetwarzających → czy zobowiązanie?
  [ ] Bezpieczeństwo (art. 32 RODO) → czy odesłanie lub konkretne środki?
  [ ] Podpowierzenie (podprocesory) → tryb zgody (ogólna/indywidualna)?
  [ ] Prawa osób (dostęp, sprostowanie, usunięcie) → procedura współpracy?
  [ ] Naruszenia bezpieczeństwa → termin powiadomienia administratora przez procesora (bez zbędnej zwłoki, art. 33 ust. 2; 72 h biegnie dla administratora)?
  [ ] Usunięcie danych po zakończeniu → termin + potwierdzenie?
  [ ] Audyt → prawo administratora do weryfikacji procesora?

KROK 4 — OCENA RYZYKA RODO:
  Brak wszystkich elementów → KRYTYCZNE (kara UODO)
  Brak >5 elementów → WYSOKIE
  Brak 2–4 elementów → ŚREDNIE
  Brak 1 elementu → NISKIE (uzupełnić aneksem)
```

---

## RO.4 PUŁAPKI W KLAUZULACH RODO

```
PUŁAPKA RO-1 — Klauzula "zgodności z RODO" bez treści (CRITICAL)
  PROBLEM: "Kontrahent zapewnia zgodność z RODO."
  → Gołosłowne zapewnienie bez żadnej konkretnej klauzuli z art. 28 RODO
  → UODO uznaje taką klauzulę za niewystarczającą (naruszenie art. 28 ust. 3)
  REKOMENDACJA: Zastąp lub uzupełnij o pełne postanowienia DPA

PUŁAPKA RO-2 — Brak klauzuli podpowierzenia (HIGH RISK)
  PROBLEM: Umowa milczy o podprocesorach.
  → Milczenie umowy nie jest zgodą: procesor nie może korzystać z sub-procesora (np. AWS, Google Cloud); gdy mimo to z niego korzysta, administrator nie ma nad tym kontroli
  → Naruszenie art. 28 ust. 2 RODO
  → Ryzyko: dane trafiają do krajów trzecich bez standardowych klauzul (SCC)
  REKOMENDACJA:
    "§X. Procesor może korzystać z usług podprocesora wyłącznie za uprzednią
     [szczegółową / ogólną] pisemną zgodą Administratora. [Przy zgodzie ogólnej: Procesor
     informuje o każdej zamierzonej zmianie podprocesorów z [14]-dniowym wyprzedzeniem,
     a Administrator może wyrazić sprzeciw.] Lista zatwierdzonych podprocesora
     stanowi Załącznik nr [Y]. Procesor zobowiązuje każdego podprocesora do
     zachowania obowiązków ochrony danych co najmniej równoważnych niniejszej
     Umowie. Za działania podprocesora Procesor odpowiada jak za własne."

  ### RO-2a Tryb zgody na podprocesora — rozróżnienie o realnym znaczeniu
  (dodane 2026-07-30, w toku zewnętrznej analizy porównawczej klauzul kontraktowych)

  Zapis "ogólna / uprzednia pisemna zgoda" w rekomendacji powyżej NIE jest
  równoważnym wyborem stylistycznym — to dwa różne tryby proceduralne
  o różnych konsekwencjach operacyjnych dla administratora:

  - **ZGODA SZCZEGÓŁOWA** — administrator z góry zatwierdza KONKRETNEGO,
    wymienionego z nazwy podprocesora. Każda zmiana (dodanie/zastąpienie)
    wymaga NOWEJ, odrębnej zgody administratora przed jej wprowadzeniem.
    Daje pełną kontrolę, ale jest operacyjnie ciężka przy usługach z licznymi
    poddostawcami (np. chmura, gdzie lista podwykonawców zmienia się często).
  - **ZGODA OGÓLNA** — administrator z góry dopuszcza korzystanie z podprocesorów
    w ogóle (np. z określonej listy/kategorii), pod warunkiem: (a) obowiązku
    informowania administratora o każdej zamierzonej zmianie z wyprzedzeniem,
    (b) prawa administratora do SPRZECIWU wobec konkretnej, planowanej zmiany
    w określonym terminie. Bez mechanizmu notyfikacji + prawa sprzeciwu, sama
    "zgoda ogólna" jest niekompletna i nie spełnia w pełni ducha art. 28 ust. 2
    RODO — administrator traci realną kontrolę nad tym, kto przetwarza dane.

  PRZY AUDYCIE: jeśli umowa przewiduje zgodę ogólną BEZ mechanizmu notyfikacji
  zmian i prawa sprzeciwu — flagować jako lukę odrębną od samego braku zgody
  (PUŁAPKA RO-2 powyżej), nawet jeśli formalnie "zgoda" w jakiejś formie istnieje.

PUŁAPKA RO-3 — Termin powiadomienia o naruszeniu dłuższy niż 72h (CRITICAL)
  PROBLEM: "Procesor powiadomi Administratora o naruszeniu w terminie 7 dni."
  → Art. 33 ust. 1 RODO: zgłoszenie bez zbędnej zwłoki, w miarę możliwości nie później niż 72 h po STWIERDZENIU naruszenia; brak obowiązku przy mało prawdopodobnym ryzyku (✅ [VER] RZĄD 1 2026-09-17q — EUR-Lex, tekst skonsolidowany 02016R0679)
  → Art. 33 ust. 2 RODO: procesor zgłasza naruszenie administratorowi BEZ ZBĘDNEJ ZWŁOKI (nie ma
    własnych 72 h) → termin 7 dni jest z tym sprzeczny i opóźnia ochronę osób oraz notyfikację
  REKOMENDACJA:
    "§X. Procesor zgłasza Administratorowi każde naruszenie bezpieczeństwa
     danych osobowych nie później niż w terminie 24 godzin od powzięcia
     o nim wiedzy, w formie pisemnej na adres [email]."

PUŁAPKA RO-4 — Dane nie są usuwane po zakończeniu umowy (HIGH RISK)
  PROBLEM: Umowa milczy o losie danych po zakończeniu współpracy.
  → Art. 28 ust. 3 lit. g RODO: procesor musi usunąć lub zwrócić dane
  → Brak klauzuli = ryzyko że dane zostają u procesora w nieskończoność
  REKOMENDACJA:
    "§X. Po zakończeniu Umowy Procesor, według wyboru Administratora, niezwłocznie
     usuwa lub zwraca Administratorowi wszystkie dane osobowe oraz usuwa
     istniejące kopie, chyba że prawo UE lub polskie nakazuje dalsze
     przechowywanie danych. Procesor potwierdza usunięcie na piśmie w terminie
     [14] dni od zakończenia Umowy."

PUŁAPKA RO-5 — Brak prawa do audytu (MEDIUM RISK)
  PROBLEM: "Kontrahent zapewnia poufność."
  → Art. 28 ust. 3 lit. h RODO: procesor musi umożliwić przeprowadzenie audytów
  → Prawo do audytu jest OBLIGATORYJNE — nie można go wyłączyć umownie
  REKOMENDACJA:
    "§X. Administrator jest uprawniony do przeprowadzenia audytu lub inspekcji
     przetwarzania danych przez Procesora, z zachowaniem [14]-dniowego terminu
     powiadomienia, w godzinach pracy Procesora, planowo raz w roku, a ponadto w razie
     naruszenia, uzasadnionego podejrzenia niezgodności lub żądania organu nadzorczego.
     Procesor zapewnia wszelką niezbędną pomoc przy audycie."
```

---

## RO.4b DPA — ORGAN PAŃSTWA TRZECIEGO, ART. 82 A INDEMNIFIKACJA, WARSTWA AI (dodane 2026-11-27)

> Atrybucja (Apache 2.0): zakres zagadnień na podstawie commercial-legal-pl v0.8
> (checklist-dpa-art28, baza-klauzul/11-odpowiedzialnosc), opracowanie własne.

```
1. ŻĄDANIE ORGANU PAŃSTWA TRZECIEGO ✅ [VER: https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:32016R0679, 2026-11-27]
   Art. 28 ust. 3 lit. a: podmiot przetwarzający przetwarza dane wyłącznie na
   udokumentowane polecenie administratora — także co do przekazania do państwa
   trzeciego — chyba że obowiązek nakłada prawo Unii lub państwa członkowskiego;
   wtedy informuje administratora przed rozpoczęciem przetwarzania.
   Art. 48: wyrok sądu lub decyzja organu państwa trzeciego żądające przekazania lub
   ujawnienia danych są uznawane lub egzekwowalne tylko na podstawie umowy
   międzynarodowej (np. o wzajemnej pomocy prawnej).
   □ Klauzula: procesor niezwłocznie informuje administratora o żądaniu organu państwa
     trzeciego (o ile prawo nie zakazuje), nie ujawnia danych bez podstawy z art. 48 /
     rozdz. V, kwestionuje żądanie nadmierne, dokumentuje sprawę.

2. ART. 82 RODO A UMOWNY PODZIAŁ RYZYKA ✅ [VER: https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:32016R0679, 2026-11-27]
   Art. 82 ust. 1–2: odszkodowanie od administratora LUB podmiotu przetwarzającego;
   procesor odpowiada, gdy nie dopełnił obowiązków nałożonych bezpośrednio na niego
   albo działał poza instrukcjami / wbrew nim. Ust. 3: zwolnienie po wykazaniu braku winy.
   Ust. 4: odpowiedzialność SOLIDARNA wobec osoby, której dane dotyczą; ust. 5: regres.
   □ Limit odpowiedzialności i indemnifikacja działają tylko MIĘDZY STRONAMI (regres
     z ust. 5) — nie ograniczają roszczenia osoby, której dane dotyczą (ust. 4).
   □ Wyłączenie odpowiedzialności procesora za działanie wbrew instrukcjom jest
     sprzeczne z ust. 2 zdanie drugie — oznacz jako ryzyko.

3. WARSTWA AI W DPA
   □ Zakaz wykorzystywania danych administratora (i informacji poufnych) do trenowania,
     dostrajania lub ewaluacji modeli bez udokumentowanego polecenia (art. 28 ust. 3
     lit. a — przetwarzanie tylko na polecenie).
   □ Podprocesorzy dostarczający modele (API LLM) — w wykazie podprocesorów, z lokalizacją
     przetwarzania i podstawą przekazania (rozdz. V).
   □ Retencja promptów, logów i wyników: art. 28 ust. 3 lit. g — po zakończeniu usług
     procesor, zależnie od decyzji administratora, usuwa lub zwraca dane i usuwa ich
     kopie, chyba że prawo Unii lub państwa członkowskiego nakazuje przechowywanie;
     kopie w logach i cache dostawcy modelu też są „kopiami”.
   □ Powiązanie z AI Act (system wysokiego ryzyka, art. 26) → mod-shared-ai-act.
```

## RO.5 SZABLON MINIMALNEJ KLAUZULI DPA (ZGODNEJ Z ART. 28 RODO)

```
"§[X]. POWIERZENIE PRZETWARZANIA DANYCH OSOBOWYCH

1. ZAKRES POWIERZENIA. Na podstawie niniejszej Umowy Administrator powierza
   Procesorowi przetwarzanie danych osobowych w zakresie niezbędnym do
   realizacji Umowy:
   a) Cel przetwarzania: [np. obsługa klientów Administratora / prowadzenie
      księgowości / hosting systemu informatycznego]
   b) Rodzaj danych: [np. imię, nazwisko, adres e-mail, adres zamieszkania,
      numer telefonu, dane finansowe] — uszczegółowić!
   c) Kategorie osób: [np. klienci Administratora / pracownicy / kontrahenci]
   d) Czas przetwarzania: przez czas trwania Umowy.

2. OBOWIĄZKI PROCESORA. Procesor zobowiązuje się do:
   a) przetwarzania danych wyłącznie na udokumentowane polecenie Administratora,
      także co do przekazywania do państwa trzeciego, chyba że obowiązek nakłada prawo
      Unii lub państwa członkowskiego (wtedy Procesor uprzedza Administratora, o ile prawo
      tego nie zabrania), oraz niezwłocznego informowania, że polecenie narusza RODO;
   b) zapewnienia, że osoby upoważnione do przetwarzania danych zobowiązały się
      do zachowania tajemnicy lub podlegają stosownym ustawowym obowiązkom
      zachowania tajemnicy;
   c) wdrożenia i utrzymania środków bezpieczeństwa zgodnie z art. 32 RODO;
   d) korzystania z usług podprocesora wyłącznie za uprzednią [szczegółową / ogólną]
      pisemną zgodą Administratora; przy zgodzie ogólnej — informowania o każdej
      zamierzonej zmianie z [14]-dniowym wyprzedzeniem, z prawem Administratora do sprzeciwu;
   e) udzielania Administratorowi pomocy przy realizacji praw osób fizycznych oraz
      wywiązywaniu się z obowiązków z art. 32–36 RODO;
   f) niezwłocznego, nie później niż w terminie [24] godzin, powiadamiania
      Administratora o wszelkich naruszeniach bezpieczeństwa danych osobowych;
   g) po zakończeniu Umowy: usunięcia lub zwrotu wszystkich danych na wybór
      Administratora oraz usunięcia istniejących kopii, chyba że prawo Unii lub państwa członkowskiego
      nakazuje przechowywanie danych, z pisemnym potwierdzeniem w terminie [14] dni;
   h) udostępnienia Administratorowi wszelkich informacji niezbędnych do
      wykazania zgodności z art. 28 RODO oraz umożliwienia przeprowadzenia
      audytów, z [14]-dniowym uprzedzeniem.

3. PODPROCESORY. Lista zatwierdzonych podprocesorów stanowi Załącznik [nr].
   Na każdego podprocesora Procesor nakłada co najmniej takie same obowiązki
   ochrony danych. Za działania podprocesora Procesor odpowiada jak za własne.

4. ODPOWIEDZIALNOŚĆ. Procesor ponosi odpowiedzialność wobec Administratora
   za szkody wynikłe z przetwarzania danych niezgodnie z RODO lub niniejszą
   Umową, z zastrzeżeniem art. 82 RODO."
```

---

*← Powrót do routingu: `view prawo-polskie-v2/krajowe/analizator-umow-v1/references/mod-J0-routing.md`*
*Podstawa prawna: art. 28, 32, 33, 82, 83 RODO — weryfikuj: eur-lex.europa.eu → GDPR*
*Decyzje UODO: uodo.gov.pl/pl/decyzje-prezesa-uodo*
*Wytyczne EROD 07/2020 (podprocesory): edpb.europa.eu*
