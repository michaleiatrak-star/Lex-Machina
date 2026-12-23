# MODUŁ J9a — KOD TWORZONY Z UDZIAŁEM AI: TEST WKŁADU, KLAUZULE, DOWODY
## Pakiet PL · klucz `JUR:umowy-j9a-kod-ai` (wywołuje analizator-umow-v1 J9a; uzupełnia J9, J6 i mod-shared-ai-act)

> **Atrybucja (Apache 2.0):** plik pochodny — struktura testu, katalog klauzul § A–H i tabela negocjacyjna
> zaadaptowane z `commercial-legal-pl` (`references/baza-klauzul/24-kod-z-ai.md`,
> `references/baza-wiedzy/15-ochrona-utworu-test.md`; © 2026 Kancelaria Radców Prawnych Żurawska Piotrowski
> i Wspólnicy, Apache License 2.0); **zmieniony** w ramach Lex Machina: weryfikacja każdego przepisu i
> orzeczenia w źródle (stempel VER), tezy SN odczytane z uzasadnień, routing modułów, bramki systemu,
> pytania intake i oznaczenia statusu źródeł obcych. Szczegóły: `NOTICE` w katalogu skilla.

> **Wczytaj gdy:** oprogramowanie, dokumentacja lub inne rezultaty powstają z użyciem narzędzi AI
> (asystent kodu, agent, czat, model przez API; „vibecoding”), a umowa przenosi prawa „do Rezultatu”
> albo reguluje użycie AI. Typy: wdrożeniowa, dzieło IT, ramowa IT, zlecenie IT, body leasing.
> Wczytaj RÓWNIEŻ: J9 (pola eksploatacji, forma), J6 SD-1 (art. 74–77 PrAut, OSS), K (poufność),
> RODO (`JUR:umowy-shared-rodo`), AI-ACT (`mod-shared-ai-act.md`), słownik (`JUR:umowy-slownik-pojec`).

> **HARD GATE:** brzmienie przepisu zawsze z ELI (RZĄD 1) w dniu analizy; orzeczenie przed cytatem —
> pełny tekst z uzasadnieniem. Poniższe stemple VER to stan z dnia weryfikacji, nie zwolnienie z odczytu.

**Podstawa (VER 2026-12-08):**
- PrAut — ustawa z dnia 4 lutego 1994 r. o prawie autorskim i prawach pokrewnych, ELI DU/1994/83, brzmienie
  od 2026-11-10: art. 1 ust. 1, 2¹, 3; art. 3; art. 8 ust. 1–2; art. 41 ust. 2 i 4; art. 53; art. 67 ust. 5;
  art. 74 ust. 1–3 [VER: Leksio SIP / ELI, odczyt 2026-12-08].
- KC — ELI DU/1964/93, brzmienie od 2026-05-19 (kolejne od 2028-11-01): art. 65, 353¹, 361, 392, 471,
  473 § 1–2 [VER: Leksio SIP / ELI, odczyt 2026-12-08].
- u.z.n.k. — ELI DU/1993/211: art. 11 ust. 2 (brzmienie od 2026-01-12) [VER: Leksio SIP / ELI, 2026-12-08].
- KP — ELI DU/1974/141: art. 22 § 1, § 1¹ [VER: Leksio SIP / ELI, 2026-12-08].
- AI Act — rozporządzenie (UE) 2024/1689: art. 3 pkt 1, 63, 66 [VER: EUR-Lex, konsolidacja 02024R1689-20260727];
  motyw 12 [VER: EUR-Lex, tekst Dz.Urz. 32024R1689, 2026-12-08].
- RODO — rozporządzenie (UE) 2016/679: art. 28 ust. 2 i 4 [VER: EUR-Lex 32016R0679, 2026-12-08].

---

## 1. Teza robocza (do weryfikacji w sprawie, nie gotowa odpowiedź)

Przeniesienie „autorskich praw majątkowych do Rezultatu” działa tylko co do praw istniejących, przysługujących
wykonawcy i objętych umową. Według dominującego stanowiska wynik wygenerowany przez AI bez twórczego wkładu
człowieka nie jest utworem — praw, które nie powstały, nie da się przenieść. Brak ochrony nie wyklucza, że wynik
zawiera elementy chronione prawami osób trzecich (cudzy kod, kod na licencji copyleft).

| Przepis / źródło | Funkcja w analizie |
|---|---|
| art. 1 ust. 1 PrAut | utwór = przejaw działalności twórczej o indywidualnym charakterze, ustalony w jakiejkolwiek postaci |
| art. 1 ust. 2¹, art. 74 ust. 2 PrAut | chroniony tylko sposób wyrażenia; idee, procedury, metody, zasady działania, idee łączy — nie |
| art. 8 ust. 1 PrAut | prawo autorskie przysługuje twórcy; SN II CSK 281/13: „Twórcą może zatem być […] wyłącznie osoba fizyczna” |
| art. 8 ust. 2 PrAut | domniemanie autorstwa osoby uwidocznionej jako twórca — nie oznaczaj jako twórcy osoby, która tylko zatwierdziła wynik |
| art. 3 PrAut | zbiory i bazy danych chronione, gdy dobór, układ lub zestawienie ma twórczy charakter |
| art. 74 ust. 3 PrAut | program pracownika w ramach obowiązków — prawa majątkowe pracodawcy, o ile umowa nie stanowi inaczej; nie dotyczy B2B |
| art. 41 ust. 2 i 4, art. 53, art. 67 ust. 5 PrAut | pola eksploatacji wyraźnie wymienione i znane przy zawarciu; forma pisemna pod rygorem nieważności (przeniesienie, licencja wyłączna) |
| TSUE C-5/08 Infopaq, C-145/10 Painer, C-683/17 Cofemel | unijne pojęcie utworu: własna twórczość intelektualna, swobodne i twórcze wybory autora |
| TSUE C-406/10 SAS Institute, C-393/09 BSA | funkcjonalność, język programowania, format danych i GUI nie są formą wyrażenia programu (GUI może być odrębnym utworem) |

---

## 2. Test wkładu twórczego — trzy kroki, per Jednostka Rezultatu

Przeprowadź przed oceną lub redakcją klauzuli IP dla rezultatu jako całości i dla każdej istotnej części.
Ochrona całości nie oznacza ochrony każdego fragmentu. Nie istnieje próg procentowy ręcznej edycji.

### Krok 1 — model pracy z AI (wstępne rozpoznanie)

| Model | Przebieg pracy | Wstępny wniosek |
|---|---|---|
| **1. Wysoki wkład** | człowiek podejmuje konkretne, swobodne wybory co do końcowego sposobu wyrażenia: architektura, struktury, istotne przeróbki i łączenie fragmentów | ochrona możliwa dla elementów odzwierciedlających te wybory |
| **2. Wkład mieszany** | ogólne polecenia, niewielkie zmiany, ale dobór i układ fragmentów | ochrona możliwa dla twórczego doboru i układu; nie obejmuje automatycznie składników |
| **3. Wkład minimalny** | ogólne polecenie i przyjęcie wyniku | co do zasady brak podstaw do przypisania autorstwa; nadal zbadaj prawa osób trzecich |

Sytuacje szczególne:
- **Człowiek nie napisał linii kodu, ale podjął decyzje architektoniczne** — wkład możliwy, jeżeli decyzje
  (podział na moduły, struktura, organizacja i powiązania elementów) przesądziły o konkretnym kształcie kodu
  i są w nim widoczne. Sama koncepcja architektury, funkcje i wymagania są poza ochroną (art. 1 ust. 2¹,
  art. 74 ust. 2 PrAut; C-406/10). Orzecznictwo tej sytuacji nie rozstrzygnęło.
- **Kod pisze człowiek, AI go przegląda** — zwykłe zasady; osobno oceń przyjęte poprawki i kod zaproponowany przez AI.
- **Kod wcześniejszy pisany ręcznie, włączony do kodu AI** — każdą część osobno, całość także pod kątem
  doboru i układu; ustal, komu przysługują prawa do kodu wcześniejszego, i oznacz go jako komponent istniejący (§ E ust. 2).

### Krok 2 — cztery pytania do konkretnego fragmentu

1. Czy zapis był zdeterminowany funkcją, standardem lub składnią? Fragment narzucony technicznie nie jest
   twórczy — także pisany ręcznie. SN I CK 281/05: cechą pracy technicznej jest „przewidywalność i
   powtarzalność osiągniętego rezultatu”.
2. Czy inny kompetentny programista z tym samym zadaniem napisałby to tak samo? Tylko wskazówka —
   SN V CSK 180/13: możliwość uzyskania analogicznego rezultatu przez różnych autorów „nie stanowi samodzielnej
   przesłanki wykluczającej” indywidualnego charakteru.
3. Czy wynik AI został realnie przekształcony (architektura, struktura, brzmienie)? Dowód wkładu, ale ani warunek
   konieczny, ani wystarczający — refaktoryzacja bywa mechaniczna.
4. Czy w ocenianym rezultacie widać ślad ludzkich wyborów (dobór, układ, przekształcenie), które mogły wypaść inaczej?

Nie przesądzają: samo polecenie, samo wygenerowanie, liczba iteracji, czas pracy, rozmiar zmian. Ogólny prompt
opisujący funkcję to zwykle idea (art. 74 ust. 2). Szczegółowe materiały wejściowe (np. własny kod w poleceniu)
oceń osobno; nawet jedno polecenie może wystarczyć, jeżeli jego twórcza treść przesądziła o kształcie wyniku.
Pytanie pomocnicze: czy model bez tego konkretnego wkładu doszedłby do wyniku o tych samych twórczych cechach?
Odpowiedź to wskazówka (losowość generowania, niezależne podobne wyniki) — rozstrzyga ustalenie, które cechy
sposobu wyrażenia wynikają z udokumentowanych wyborów człowieka.

### Krok 3 — dowody wkładu

Strona wywodząca skutki z ochrony musi wykazać chroniony sposób wyrażenia i swoje uprawnienie. Dowody nie
zastępują przesłanek; brak dokumentacji może naruszać umowę, ale sam nie przesądza o braku ochrony.
- historia repozytorium: wersje, opisy powodów zmian, diff wersja AI → wersja po redakcji (autor commitu nie
  dowodzi, kto twórczo ukształtował kod); oznaczanie commitów z kodem AI (np. trailer w opisie);
- istotne fragmenty sesji z narzędziem AI: co zaproponowało, co człowiek zmienił, odrzucił, połączył;
- specyfikacje i zapisy decyzji architektonicznych (ADR) powiązane z implementacją, z datą i autorem;
- przeglądy kodu (code review) z wymuszonymi zmianami;
- rzetelne oznaczenia autorstwa i zakresu AI w plikach, np. „Wersję początkową przygotowano z użyciem [narzędzie].
  [Osoba] opracowała [elementy]” — art. 8 ust. 2 PrAut;
- w sporze: opinia biegłego co do pochodzenia fragmentów (SN V CSK 180/13 — sprawy wymagające wiadomości
  specjalnych dotyczących twórczego i indywidualnego charakteru); kwalifikację prawną ustala sąd.

Dowody gromadź na bieżąco. Zapisy sesji przechowywane tylko u dostawcy narzędzia zwykle nie dają się odtworzyć.

**Pytania intake:** kto decydował o strukturze; ile kodu przeszło bez zmian; jakie narzędzie, dostawca, plan i
konto (warunki co do outputu i danych — aktualny regulamin, nie z pamięci); czy kod mógł powielić cudzy kod (OSS).

### Wynik testu → klauzule

- **Wkład zidentyfikowany** — można zaproponować zapewnienie twórczego charakteru oznaczonych Jednostek (§ C–D).
- **Ocena niepewna** — przedstaw niepewność, zakres możliwej ochrony i wariant przejęcia ryzyka przez wykonawcę.
- **Wkładu brak** — nie przedstawiaj przeniesienia jako dającego wyłączność; zmień sposób wykonania albo oprzyj
  się na § F (elementy niechronione) i § G (roszczenia osób trzecich); po stronie wykonawcy wariant bez zapewnienia.

---

## 3. Red flags

- **(zamawiający)** umowa zakłada nabycie ochrony istotnej gospodarczo, ale nie wskazuje chronionych elementów,
  dokumentowania ani odpowiedzialności za brak ochrony;
- **(zamawiający)** brak zasad ujawniania komponentów osób trzecich, przestrzegania ich licencji i obsługi roszczeń
  (copyleft wymaga oceny zgodności z planowanym użyciem — nie oznacza automatycznie naruszenia);
- **(wykonawca)** zapewnienie twórczego charakteru obejmuje nieoznaczony zakres, a wykonawca nie ma dowodów ani kontroli;
- **(wykonawca)** nieograniczone pokrywanie roszczeń i kosztów bez zasad obrony i ugód;
- **(obie)** zakaz albo dopuszczenie AI bez wskazania narzędzi, sposobu użycia i procedury zmian;
- **(obie)** brak zasad ochrony informacji, danych osobowych i danych dostępowych, także przy automatycznym
  przekazywaniu kontekstu do narzędzia;
- **(audyt)** szeroka klauzula „przenosi prawa do wszystkich rezultatów” bez rozróżnienia utwór / nie-utwór →
  flaga WYSOKA (klauzula częściowo bezprzedmiotowa, spór o zakres nabytych praw).

---

## 4. Klauzule wzorcowe § A–H

Oznaczenia § A–H są robocze; przy wklejaniu zastąp numeracją umowy i uzupełnij odesłania. Definicje przenieś
do słowniczka umowy — brzmienia kanoniczne w `JUR:umowy-slownik-pojec` (Rezultat, Jednostka Rezultatu,
Narzędzia AI, Informacje Poufne).

### Definicje

> 1. **Rezultat** — wszelkie wyniki prac Wykonawcy wytworzone na podstawie Umowy, w szczególności kod źródłowy i wynikowy, dokumentacja, testy i konfiguracja, w każdej wersji przekazanej Zamawiającemu.
> 2. **Jednostka Rezultatu** — wyodrębniona część Rezultatu, w szczególności moduł, komponent, biblioteka, interfejs lub dokument, wskazana w Załączniku nr [_] przez nazwę, zakres funkcjonalny i miejsce przechowywania, w szczególności lokalizację w repozytorium kodu, wraz z przypisaną jej częścią wynagrodzenia. Jeżeli Załącznik nie wskazuje Jednostek Rezultatu, odrębną Jednostką Rezultatu jest część Rezultatu odpowiadająca każdej pozycji harmonogramu podlegającej odrębnemu odbiorowi; przypisaną jej część wynagrodzenia określa harmonogram, a w jego braku Strony uzgadniają ją w formie dokumentowej przed rozpoczęciem prac nad tą częścią.
> 3. **Narzędzia AI** — wykorzystywane przy wykonywaniu Umowy: a) systemy AI w rozumieniu art. 3 pkt 1 rozporządzenia Parlamentu Europejskiego i Rady (UE) 2024/1689 z dnia 13 czerwca 2024 r. (akt w sprawie sztucznej inteligencji), w tym systemy AI ogólnego przeznaczenia w rozumieniu art. 3 pkt 66 tego rozporządzenia, oraz b) modele AI ogólnego przeznaczenia w rozumieniu art. 3 pkt 63 tego rozporządzenia wykorzystywane bezpośrednio, w tym lokalnie lub przez interfejs programistyczny (API) — w szczególności asystenci programistyczni zintegrowani z edytorem, agenci programistyczni i czaty AI. Narzędziami AI nie są systemy oparte na zasadach określonych wyłącznie przez osoby fizyczne w celu automatycznego wykonywania operacji, w tym kompilatory, lintery i formatery kodu spełniające ten warunek. Z zastrzeżeniem zdania poprzedniego, w razie uzasadnionych wątpliwości, których nie usuwa dostępna dokumentacja techniczna, oprogramowanie lub usługę uważa się na potrzeby Umowy za Narzędzie AI. Kwalifikacja przyjęta na potrzeby Umowy nie zmienia kwalifikacji wynikającej z przepisów prawa ani obowiązków z nich wynikających.
> 4. **Informacje Poufne** — informacje objęte obowiązkiem poufności na podstawie § [_] Umowy.

**Wariant wykonawcy pkt 3** (zamiast zdania o uzasadnionych wątpliwościach): „Oprogramowanie i usługi wymienione w Załączniku nr [_] jako niebędące Narzędziami AI nie są Narzędziami AI na potrzeby Umowy.”

Uwagi: wyłączenie systemów opartych na regułach przejmuje kryterium motywu 12 AI Act. Modele ogólnego
przeznaczenia wymienione osobno, bo AI Act odróżnia model (pkt 63) od systemu (pkt 1, 66) — bez tego bezpośrednie
wywołanie modelu mogłoby wypaść poza definicję. Domniemanie działa na potrzeby umowy, nie wiąże organów nadzoru.
Jeżeli umowa nie ma klauzuli poufności, dodaj ją (moduł K) albo opisz chronione informacje w § H przez cechy.

### § A. Narzędzia AI

> 1. Wykonawca może korzystać przy wykonywaniu Umowy wyłącznie z Narzędzi AI wskazanych w Załączniku nr [_], który dla każdego narzędzia określa sposób wdrożenia (usługa zewnętrzna albo instalacja w infrastrukturze Strony), dostawcę, a jeżeli występują — usługę i plan, dopuszczone zastosowania oraz kategorie przekazywanych informacji.
> 2. Dodanie Narzędzia AI albo planowana przez Wykonawcę istotna zmiana warunków przetwarzania informacji przez Narzędzie AI wymaga uprzedniej akceptacji Zamawiającego w formie dokumentowej; pozostałe planowane zmiany Wykonawca zgłasza z wyprzedzeniem [_] dni. O zmianach wprowadzonych przez dostawcę Narzędzia AI Wykonawca zawiadamia Zamawiającego niezwłocznie, nie później niż w terminie [_] dni od uzyskania o nich informacji. Jeżeli zmiana dotyczy istotnych warunków przetwarzania informacji, do czasu akceptacji Zamawiającego Wykonawca nie przekazuje temu narzędziu informacji, o których mowa w § H ust. 1, ocenia wpływ zmiany na informacje przekazane wcześniej (przechowywany kontekst, indeksy repozytoriów, pliki, historia sesji), przedstawia wynik oceny w terminie [_] dni i niezwłocznie, bez oczekiwania na zakończenie oceny, podejmuje dostępne działania ograniczające ryzyko, w szczególności wyłącza integrację, ogranicza dostęp, zachowuje dotychczasowe warunki usługi albo żąda usunięcia informacji. Jeżeli usunięcie jest niemożliwe albo koliduje z ustawowym obowiązkiem przechowywania, Strony uzgadniają dalsze postępowanie.
> 3. Aktualizacja wykazu Narzędzi AI, dopuszczonych zastosowań i kategorii informacji następuje w formie dokumentowej; nie stosuje się do niej wymogu surowszej formy przewidzianego dla innych zmian Umowy.
> 4. *(opcjonalnie — narzędzie udostępnia Zamawiający, np. body leasing)* Jeżeli Narzędzie AI udostępnia Zamawiający, odpowiada on w stosunkach między Stronami za wybór usługi i planu oraz za konfigurację pozostającą pod jego kontrolą, w tym za spełnienie w tym zakresie warunku z § H ust. 1 lit. b. Udostępnienie stanowi akceptację w rozumieniu § H ust. 1 lit. a pod warunkiem ujęcia narzędzia w Załączniku nr [_], wyłącznie w zakresie wskazanych tam zastosowań i kategorii informacji. Postanowienie nie uchyla warunków z § H ani obowiązków Stron wynikających z RODO. Wykonawca uprzedza Zamawiającego o ryzykach, które rozpoznał lub powinien był rozpoznać przy zachowaniu zawodowej staranności.

**Wariant wykonawcy ust. 2:** „Wykonawca zgłasza planowaną zmianę z wyprzedzeniem [_] dni; Zamawiający może w tym terminie zgłosić uzasadniony sprzeciw, a jego brak oznacza akceptację zgłoszonej zmiany. W razie sprzeciwu Wykonawca nie wdraża zmiany do czasu uzgodnienia. Brak sprzeciwu nie zastępuje akceptacji wymaganej przez § H ust. 1 lit. a. O zmianach wprowadzonych przez dostawcę Narzędzia AI Wykonawca zawiadamia Zamawiającego w terminie [_] dni od uzyskania o nich informacji, a jeżeli dotyczą istotnych warunków przetwarzania informacji — w tym samym terminie przedstawia ocenę ich wpływu na informacje przekazane wcześniej i na żądanie Zamawiającego wyłącza integrację albo żąda od dostawcy usunięcia tych informacji, w zakresie, w jakim jest to możliwe.”

Uwagi: liczy się dostawca, plan i warunki przetwarzania, nie sama nazwa narzędzia. Nie wymagaj raportu z każdego
polecenia (obowiązek nieproporcjonalny i martwy). Samo udostępnienie konta nie zastępuje wykazu zastosowań i kategorii informacji.

### § B. Dokumentowanie wkładu człowieka

> 1. Wykonawca dokumentuje na bieżąco wkład człowieka w Jednostki Rezultatu objęte zapewnieniem z § C, prowadząc: a) historię zmian w repozytorium kodu z opisami zmian; b) zapisy istotnych decyzji dotyczących architektury i sposobu implementacji; c) ewidencję wykorzystania Narzędzi AI wskazującą Jednostkę Rezultatu, zakres użycia Narzędzi AI i osoby, które opracowały wynik.
> 2. Przy odbiorze Wykonawca przekazuje repozytorium z historią zmian, zapisy decyzji i ewidencję. Na uzasadnione żądanie Zamawiającego Wykonawca udostępnia w terminie [_] dni istotne zapisy sesji z Narzędziami AI albo równoważne materiały, które przechowuje przez [_] od odbioru; dostawca Narzędzia AI nie może być jedynym miejscem ich przechowywania.
> 3. Zakres dokumentowania ogranicza się do informacji potrzebnych do wykazania wkładu człowieka. Zasady dostępu, zabezpieczenia i usuwania tych materiałów określa Załącznik nr [_].

Uwagi: zapisy sesji i repozytorium mogą zawierać informacje poufne obu stron, sekrety i dane osobowe — ustal role,
dostęp i retencję (moduł K, RODO). Nie ustalaj jednego okresu przechowywania dla wszystkich materiałów.

### § C. Zapewnienie twórczego charakteru

> 1. Wykonawca zapewnia, że każda Jednostka Rezultatu objęta zapewnieniem, w wersji przekazanej do odbioru, stanowi utwór w rozumieniu art. 1 ust. 1 ustawy z dnia 4 lutego 1994 r. o prawie autorskim i prawach pokrewnych, a w przypadku programu komputerowego podlega ochronie zgodnie z art. 74 tej ustawy, dzięki twórczemu wkładowi człowieka odzwierciedlonemu w jej sposobie wyrażenia — także jeżeli przy jej tworzeniu korzystano z Narzędzi AI.
> 2. Zapewnieniem objęte są Jednostki Rezultatu wskazane w Załączniku nr [_]; jeżeli Załącznik ich nie wskazuje, zapewnienie obejmuje wszystkie Jednostki Rezultatu, z zastrzeżeniem ust. 3.
> 3. Zapewnienie nie obejmuje elementów wskazanych w Załączniku nr [_] przy zawarciu Umowy albo w zmianie zaakceptowanej przez obie Strony przed włączeniem elementu do Rezultatu. Wykonawca nie może jednostronnie rozszerzyć wyłączeń przy odbiorze. Wyłączenie nie uchyla obowiązków dotyczących praw do Rezultatu, praw osób trzecich ani przekazania Rezultatu.
> 4. Wykonawca odpowiada za niezgodność z zapewnieniem z ust. 1 niezależnie od winy, także jeżeli dochował należytej staranności.

Uwagi: to umowne przejęcie ryzyka kwalifikacji (art. 353¹, art. 473 § 1 KC) — nie tworzy praw, które nie powstały,
i nie wiąże osób trzecich. O charakterze zobowiązania decyduje treść (art. 65 KC), nie nazwa. Wykonawca przyjmuje
je tylko z dokumentowaniem (§ B) i uzgodnionymi wyłączeniami (np. kod zdeterminowany funkcją).

### § D. Skutki niezgodności z zapewnieniem

> 1. Jeżeli Jednostka Rezultatu objęta zapewnieniem nie ma cechy określonej w § C ust. 1, Zamawiający może: a) żądać jej zastąpienia albo zmiany na koszt Wykonawcy w terminie [_] dni, w sposób usuwający niezgodność, bez pogorszenia uzgodnionej funkcjonalności, bezpieczeństwa i współdziałania z pozostałymi elementami Rezultatu, wraz z dokumentacją zgodnie z § B i przeniesieniem praw zgodnie z Umową; albo b) zamiast tego obniżyć wynagrodzenie, oświadczeniem w formie dokumentowej, o pełną kwotę przypisaną tej Jednostce Rezultatu; Wykonawca zwraca nadpłatę w terminie [_] dni od otrzymania oświadczenia.
> 2. Jeżeli zastąpienie albo zmiana są niemożliwe albo nie nastąpią w terminie, Zamawiający może obniżyć wynagrodzenie zgodnie z ust. 1 lit. b. Obniżenie nie ogranicza prawa do dalszego korzystania z przekazanego Rezultatu.
> 3. Zgłaszając żądanie albo składając oświadczenie, Zamawiający wskazuje Jednostkę Rezultatu i przyczyny zakwestionowania cechy; Wykonawca w terminie [_] dni przedstawia stanowisko i dowody. Prawomocne orzeczenie nie jest warunkiem żądania ani oświadczenia.
> 4. Niezależnie od uprawnień z ust. 1 Wykonawca naprawia szkodę wynikającą z niezgodności; przy ustalaniu odszkodowania uwzględnia się świadczenia otrzymane na podstawie ust. 1 i innych postanowień Umowy pokrywające ten sam uszczerbek.
> 5. Łączna odpowiedzialność odszkodowawcza Wykonawcy z ust. 4 jest ograniczona do [_]. Limit zastępuje ogólny limit z § [_] Umowy i nie dotyczy szkody wyrządzonej umyślnie. Koszty z ust. 1 lit. a i zwrot z ust. 1 lit. b nie podlegają limitowi ani go nie pomniejszają. Do świadczeń z § G stosuje się wyłącznie ograniczenia z § G.

Uwagi: odpowiedzialność niezależna od winy nie zwalnia z wykazania szkody i związku przyczynowego (art. 361, 471 KC);
hipotetyczna niższa wycena spółki nie wystarczy. Wyłączenia odpowiedzialności za szkodę umyślną nie da się zastrzec
(art. 473 § 2 KC). Rozstrzygnij wprost relację § D do rękojmi (obok czy zamiast).

### Wariant wykonawcy — bez zapewnienia twórczego charakteru (zastępuje § C–D; usuń § F ust. 4)

> 1. Wykonawca informuje, że przy wykonywaniu Umowy korzysta z Narzędzi AI na zasadach § A. Przeniesienie autorskich praw majątkowych obejmuje istniejące prawa do tych elementów Rezultatu, które stanowią utwory i zgodnie z Umową są objęte przeniesieniem.
> 2. Wykonawca nie zapewnia, że Rezultat lub jego elementy stanowią utwór. Postanowienie nie uchyla obowiązków ani odpowiedzialności Wykonawcy z pozostałych postanowień Umowy, w szczególności § E, § F i § G.

Zamiast § B: „1. Wykonawca prowadzi historię zmian Rezultatu w repozytorium kodu z opisami zmian i wraz z przekazaniem Rezultatu albo jego części do odbioru udostępnia odpowiadającą im historię oraz informację o zakresie użycia Narzędzi AI przy poszczególnych częściach. 2. Zasady dostępu, zabezpieczenia i przechowywania tych materiałów określa Załącznik nr [_].”

Sprawdź, czy Specyfikacja ani ogólna klauzula IP nie ustanawiają równoległego zapewnienia. Wynagrodzenie należy się
za wynik prac, nie za „utwór” — brak ochrony go nie obniża, chyba że strony uzgodnią § C–D.

### § E. Prawa do Rezultatu

> 1. Wykonawca zapewnia, że najpóźniej w chwili przeniesienia praw przewidzianego Umową będą mu przysługiwać autorskie prawa majątkowe objęte przeniesieniem, wolne od kolidujących rozporządzeń i obciążeń, także do wkładów pracowników i podwykonawców. Na uzasadnione żądanie Zamawiającego przedstawi dokumenty potwierdzające nabycie praw, z możliwością zasłonięcia informacji nieistotnych.
> 2. Komponenty, do których Wykonawca udziela licencji zamiast przeniesienia praw (w tym narzędzia i biblioteki własne Wykonawcy), oraz komponenty osób trzecich wraz z ich licencjami wskazuje Załącznik nr [_].
> 3. Wykonawca zapewni, w zakresie prawnie dopuszczalnym, że twórcy nie będą wykonywać autorskich praw osobistych w sposób utrudniający korzystanie z Rezultatu zgodnie z Umową.

Uwagi: nie zastępuje klauzuli przenoszącej (pola eksploatacji — art. 41 ust. 2 i 4; forma — art. 53 PrAut; J9).
Art. 74 ust. 3 PrAut działa tylko dla pracowników — przy B2B i podwykonawcach potrzebny łańcuch umów.

### § F. Elementy niechronione

> 1. Brak ochrony prawnoautorskiej elementu Rezultatu nie uchyla obowiązku przekazania go w uzgodnionych postaciach, w tym kodu źródłowego i dokumentacji.
> 2. Wykonawca przez [_] od odbioru nie wykorzystuje na rzecz osób trzecich ani nie udostępnia elementów niechronionych opracowanych wyłącznie dla Zamawiającego i wskazanych w Załączniku nr [_]. Zobowiązanie nie obejmuje ogólnej wiedzy i umiejętności zawodowych ani komponentów przeznaczonych do wielokrotnego wykorzystania wskazanych w Załączniku nr [_].
> 3. Wykonawca nie dochodzi wobec Zamawiającego ani osób korzystających za jego zgodą roszczeń związanych z korzystaniem z elementów niechronionych w zakresie uzgodnionym w Umowie; nie dotyczy to roszczeń o wynagrodzenie ani z naruszenia obowiązków umownych.
> 4. Ust. 1–3 nie zwalniają Wykonawcy z odpowiedzialności z § C i § D.

Uwagi: skutek względny, bez prawa wyłącznego wobec osób trzecich. Tajemnica przedsiębiorstwa działa niezależnie,
jeżeli spełnione są przesłanki art. 11 ust. 2 u.z.n.k. (wartość gospodarcza, brak powszechnej znajomości, działania
z należytą starannością dla poufności). Do elementu, który nie jest utworem, nie udziela się licencji prawnoautorskiej.

### § G. Roszczenia osób trzecich

> 1. Wykonawca, niezależnie od winy, ponosi wobec Zamawiającego skutki roszczeń osób trzecich opartych na zarzucie, że Rezultat albo korzystanie z niego zgodnie z Umową narusza prawa własności intelektualnej, tajemnicę przedsiębiorstwa albo warunki licencji komponentów, w tym w związku ze sposobem korzystania z Narzędzi AI przez Wykonawcę.
> 2. Wykonawca pokrywa w całości: a) uzasadnione koszty obrony, w tym wynagrodzenie pełnomocników i ekspertów oraz opłaty sądowe — także gdy roszczenie okaże się bezzasadne; b) kwoty podlegające zapłacie przez Zamawiającego na podstawie wykonalnego orzeczenia, także nieprawomocnego, albo ugody zawartej zgodnie z ust. 5; c) uzasadnione koszty zaprzestania naruszeń i zastąpienia spornej części Rezultatu.
> 3. Koszty nie są ograniczone do kwot zasądzonych tytułem zwrotu kosztów procesu. Wykonawca zwraca udokumentowane wydatki w terminie [_] dni od wezwania, a na żądanie Zamawiającego wpłaca zaliczkę na uzasadnione koszty obrony; Zamawiający rozlicza zaliczkę na żądanie Wykonawcy i zwraca jej niewykorzystaną część w terminie [_] dni od zakończenia obrony. Jeżeli podstawa zapłaty odpadnie, Zamawiający podejmuje uzasadnione działania w celu odzyskania zapłaconych kwot i zwraca Wykonawcy kwoty odzyskane w części przez niego sfinansowanej.
> 4. Zamawiający zawiadamia Wykonawcę o roszczeniu bez zbędnej zwłoki i udostępnia informacje potrzebne do obrony; opóźnienie ogranicza obowiązki Wykonawcy tylko o wykazany wzrost kosztów. Zamawiający zachowuje kontrolę nad swoim stanowiskiem procesowym; Wykonawca może uczestniczyć w przygotowaniu obrony i, jeżeli jest to dopuszczalne, przystąpić do postępowania.
> 5. Ugoda finansowana przez Wykonawcę wymaga jego zgody, której nie może bezzasadnie odmówić ani opóźniać; jeżeli nie odpowie w terminie [_] dni od otrzymania projektu z informacjami potrzebnymi do oceny, Zamawiający może zawrzeć ugodę na obiektywnie uzasadnionych warunkach. Każda Strona może we własnym imieniu podejmować pilne czynności niezbędne do zachowania terminów, zabezpieczenia dowodów lub zapobieżenia zwiększeniu szkody — z wyłączeniem ugody, uznania roszczenia i zrzeczenia się prawa.
> 6. Do świadczeń z niniejszego paragrafu nie stosuje się limitów kwotowych ani wyłączeń kategorii szkód z § [_].

**Wariant wykonawcy:** ust. 1 opcjonalnie na zasadzie winy („…chyba że naruszenie jest następstwem okoliczności, za które Wykonawca nie ponosi odpowiedzialności”); ust. 6: „Łączna odpowiedzialność Wykonawcy z niniejszego paragrafu, obejmująca koszty obrony, jest ograniczona do większej z kwot: a) [_]% wynagrodzenia netto [przy umowie ramowej: za Zamówienia, których dotyczą roszczenia, każde liczone raz]; b) [_] zł. Limit jest wspólny dla wszystkich roszczeń; na jego wykorzystanie zalicza się wyłącznie świadczenia nim objęte, pomniejszone o kwoty zwrócone Wykonawcy (zaliczkę uwzględnia się raz). Świadczenia dotyczące szkody wyrządzonej umyślnie nie podlegają limitowi ani go nie pomniejszają. Limit zastępuje ogólny limit z § [_]”; dodatkowo ust. 7: „Obowiązki z niniejszego paragrafu nie obejmują skutków wynikających wyłącznie z materiałów Zamawiającego, wyboru usługi lub planu Narzędzia AI albo konfiguracji pod kontrolą Zamawiającego, zmian dokonanych bez udziału Wykonawcy lub korzystania poza zakresem Umowy, chyba że Wykonawca przy zachowaniu zawodowej staranności powinien był rozpoznać ryzyko i nie uprzedził o nim Zamawiającego.”

**Opcjonalnie (zamawiający) — ubezpieczenie:** „Wykonawca utrzymuje, z zachowaniem ciągłości ochrony, przez okres wykonywania Umowy i [_] od późniejszego z dwóch zdarzeń — ostatniego Odbioru albo zakończenia wykonywania Umowy (także bez Odbioru) — ubezpieczenie OC obejmujące naruszenie praw własności intelektualnej osób trzecich, w tym odpowiedzialność przyjętą w Umowie, na sumę gwarancyjną nie niższą niż [_] zł, i na żądanie przedstawia dokument potwierdzający.”

Uwagi: roszczenia wynikają zwykle z naruszenia (wynik AI może odtwarzać cudzy kod), nie z braku utworu. Punkt
odniesienia: przyrzeczenie zwolnienia z długu (art. 392 KC) — samo nie reguluje finansowania obrony i ugód, stąd
ust. 2–5. Ochrona bez limitu jest warta tyle, ile wypłacalność wykonawcy. Przy polisie sprawdź zakres IP,
odpowiedzialność umowną, trigger zgłoszenia roszczenia, datę retroaktywną i okres dodatkowy.

### § H. Dane w Narzędziach AI

> 1. Wykonawca nie przekazuje Narzędziom AI Informacji Poufnych ani danych osobowych przetwarzanych w związku z wykonywaniem Umowy — także przez automatyczne pobieranie kontekstu, indeksowanie repozytoriów lub telemetrię — chyba że łącznie: a) Zamawiający uprzednio zaakceptował dane Narzędzie AI, zastosowanie i kategorie informacji w Załączniku nr [_] lub jego aktualizacji zgodnie z § A; b) warunki usługi i konfiguracja (a przy instalacji w infrastrukturze Strony — konfiguracja, kontrola dostępu, telemetria i retencja) zapewniają poufność, bezpieczeństwo, uzgodnioną retencję i niewykorzystywanie informacji do trenowania ani dostrajania modeli; c) w przypadku danych osobowych spełniono wymagania RODO, w tym dotyczące dalszego powierzenia (art. 28 ust. 2 i 4) i przekazywania do państw trzecich.
> 2. Wykonawca nie umieszcza haseł, kluczy API, tokenów ani innych danych dostępowych w materiałach udostępnianych Narzędziom AI (polecenia, pliki, dzienniki, automatycznie pobierany kontekst) i stosuje zabezpieczenia ograniczające ich automatyczne przekazanie. Zakaz nie dotyczy użycia poświadczenia przez zatwierdzony mechanizm uwierzytelnienia, jeżeli nie jest ono ujawniane modelowi.

Uwagi: weryfikuj konkretną usługę, plan i konfigurację (trenowanie, retencja, dostęp personelu dostawcy, dalsi
procesorzy, lokalizacja, usuwanie). „Bez trenowania” nie oznacza braku przechowywania ani pełnej zgodności z RODO.

---

## 5. Dwie perspektywy — punkt wyjścia do negocjacji

| Temat | Zamawiający | Wykonawca | Możliwe uzgodnienie |
|---|---|---|---|
| Wkład twórczy | ochrona gospodarczo istotnych elementów | oznaczony zakres przejętego ryzyka | zapewnienie dla wskazanych Jednostek, uprzednie wyłączenia, dokumentowanie |
| Brak ochrony | usunięcie niezgodności i pokrycie szkody | przewidywalne środki i ekspozycja | zastąpienie albo zmiana, obniżka według załącznika, odszkodowanie bez podwójnej kompensaty, odrębny limit |
| Roszczenia osób trzecich | pełne finansowanie obrony i następstw | określony zakres, udział w obronie, limit | brak limitu albo osobny limit; procedura obrony, ugód i usuwania naruszeń |
| Dokumentowanie | materiał do dochodzenia praw | proporcjonalny nakład, ochrona informacji | repozytorium, ADR, ewidencja AI, istotne zapisy sesji z uzgodnioną retencją |
| Użycie AI | kontrola ryzyk narzędzi | sprawna realizacja | lista narzędzi i zastosowań, procedura istotnych zmian |
| Dane | zgodne z prawem, bezpieczne przetwarzanie | jasne zasady użycia | minimalizacja, akceptacja usług, poufność i RODO |

---

## 6. Orzecznictwo i stanowiska — status weryfikacji

Przed powołaniem w umowie, opinii albo piśmie: pełny tekst z uzasadnieniem i zbieżność stanu faktycznego.

| Źródło | Teza (odczytana) | Status |
|---|---|---|
| SN 14.02.2014, II CSK 281/13 | „Twórcą może zatem być — co wynika z samej natury procesu twórczego — wyłącznie osoba fizyczna” (art. 8 ust. 1) | ✅ [VER] SN (repozytorium2.sn.pl) 2026-12-23 (pełny tekst) |
| SN 25.01.2006, I CK 281/05 | praca techniczna: „przewidywalność i powtarzalność osiągniętego rezultatu”; nowość nie jest niezbędna | zweryfikowano w pełnym tekście (API SN) 2026-12-23 |
| SN 19.02.2014, V CSK 180/13 | ustalenie twórczego i indywidualnego charakteru wymaga wiadomości specjalnych (biegły); analogiczny rezultat innych autorów nie wyklucza indywidualności | jw. |
| NSA 7.12.2023, II FSK 812/22 | fragment kodu (podprogram) może być samodzielnie chroniony (kontekst IP Box) | data i cytat tezy potwierdzone w interpretacjach KIS (EUREKA, m.in. 0114-KDIP3-1.4011.970.2026.2.MŁ) 2026-12-23; CBOSA niedostępna, przed użyciem odczyt pełnego tekstu |
| TSUE 16.07.2009, C-5/08 Infopaq; 1.12.2011, C-145/10 Painer; 12.09.2019, C-683/17 Cofemel; 13.11.2018, C-310/17 Levola Hengelo | pojęcie utworu: własna twórczość intelektualna, swobodne i twórcze wybory, wyrażenie dostatecznie precyzyjne i obiektywne | FOUND EUR-Lex (metadane, ECLI) 2026-12-08; punkty wyroku odczytaj przed cytatem |
| TSUE 2.05.2012, C-406/10 SAS Institute; 22.12.2010, C-393/09 BSA; 17.10.2024, C-159/23 Sony v Datel | zakres ochrony programu: funkcjonalność, język, format danych, GUI, treści zmiennych w pamięci | jw. |
| Dyrektor KIS 29.04.2025, 0115-KDIT1.4011.190.2025.1.MN | treści wygenerowane wyłącznie przez AI nie są utworami (koszty 50 %) | FOUND EUREKA, aktualna; interpretacja podatkowa — niewiążąca w sprawach cywilnych |
| Dyrektor KIS 25.04.2025, 0114-KDIP3-1.4011.236.2025.2.EC | praca z AI jako narzędziem może być twórcza przy decydującym wpływie człowieka | FOUND EUREKA, aktualna; jw. |
| Orzeczenia obce (USA: Thaler v. Perlmutter; Praga: 10 C 13/2023; Chiny: Feng v. Dongshan) | argument porównawczy co do autorstwa człowieka i dowodów | POZA ZAKRESEM konektorów systemu — niezweryfikowane; tylko jako argument porównawczy z oznaczeniem źródła wtórnego |

IP Box: interpretacja podatkowa nie dowodzi ochrony kodu GenAI prawem autorskim (DR-06).

---

## 7. Jak używać

1. **Audyt** (`analizator-umow-v1/workflows/triage-szybki.md`, raport F.1): ustal rezultat, wymagany zakres ochrony, sposób użycia AI,
   źródła komponentów i łańcuch nabycia praw; przeprowadź test (sekcja 2) dla istotnych Jednostek; ryzyko braku
   ochrony i ryzyko naruszenia cudzych praw oceniaj odrębnie; przypisz każde ryzyko stronie.
2. **Generowanie** (`analizator-umow-v1/workflows/generator-umowy.md`): dobierz wariant do podziału ryzyka; przed przedstawieniem tekstu
   jako gotowego ustal Jednostki, wyłączenia, kwoty, terminy, limity, procedurę obrony, narzędzia i dane — brak
   informacji oznacz jako decyzję do uzgodnienia. **Nie wymyślaj list komponentów, twórców, narzędzi ani wyników kontroli.**
3. **Spójność** (`analizator-umow-v1/workflows/weryfikacja-spojnosci-odeslan.md`): przeniesienie praw, licencje, odbiór, wady,
   rozwiązanie, odpowiedzialność, poufność i dane; definicje według `JUR:umowy-slownik-pojec`. Wynik skanera
   podobieństwa lub analizy licencji nie dowodzi „pełnej czystości prawnej” kodu.

### Routing
- Prawo autorskie ogólnie, licencje, pola eksploatacji → `analizator-umow-v1/references/mod-J9-ip-prawa-autorskie.md`.
- Oprogramowanie, OSS, SaaS → `analizator-umow-v1/references/mod-J6-it-konsorcjum.md` (SD-1).
- Obowiązki z AI Act (dostawca / podmiot stosujący) → `analizator-umow-v1/references/mod-shared-ai-act.md`; DR-11.
- Spór o naruszenie, środki ochrony → DR-11 `mod-PrAut-wlasnosc-intelektualna-IP`.
