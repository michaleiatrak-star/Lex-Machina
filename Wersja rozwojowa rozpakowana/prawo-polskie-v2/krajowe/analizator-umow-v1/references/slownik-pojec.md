# SŁOWNIK POJĘĆ UMOWNYCH
## Pakiet PL · klucz `JUR:umowy-slownik-pojec` (generator, audyt i kontrola spójności analizator-umow-v1)

> **Atrybucja (Apache 2.0):** plik pochodny — układ haseł (definicja, warianty, kiedy używać, pułapki, powiązane)
> i część brzmień zaadaptowane z `commercial-legal-pl` (`references/slownik-pojec.md`; © 2026 Kancelaria Radców
> Prawnych Żurawska Piotrowski i Wspólnicy, Apache License 2.0); **zmieniony** w ramach Lex Machina: odesłania do
> modułów systemu, stemple weryfikacji przepisów, reguły audytu dostosowane do bramek systemu. Szczegóły: `NOTICE`.

Wspólna baza definicji. Hasła alfabetycznie; każde ma definicję wzorcową, zakres użycia, pułapki i powiązania,
wybrane także warianty stron. Nowy moduł z własnymi pojęciami dopisuje tu hasła.

**Przepisy powołane w hasłach (VER 2026-12-08, Leksio SIP / ELI, EUR-Lex):** PrAut (DU/1994/83) art. 1 ust. 1,
art. 41 ust. 2, art. 53; u.z.n.k. (DU/1993/211) art. 11 ust. 2; KP (DU/1974/141) art. 22 § 1 i § 1¹;
KC (DU/1964/93) art. 435 § 1 (siła wyższa jako przesłanka egzoneracyjna); AI Act (UE) 2024/1689 art. 3 pkt 1, 63, 66.
Brzmienie przed użyciem w dokumencie — zawsze odczyt w ELI w dniu analizy.

## Zasady stosowania

1. **Generator** (`analizator-umow-v1/workflows/generator-umowy.md`) bierze definicje ze słownika, nie tworzy własnych. Brak hasła →
   powiedz to i zaproponuj brzmienie do akceptacji użytkownika.
2. **Jedno pojęcie, jedno znaczenie.** Pojęcie pisane wielką literą ma definicję i to samo znaczenie w całej umowie
   i załącznikach — sprawdza `analizator-umow-v1/workflows/weryfikacja-spojnosci-odeslan.md`.
3. **Audyt definicji umownych.** Inne brzmienie niż w słowniku samo nie jest uchybieniem. Przy pojęciu z hasłem
   sprawdź błędy z punktu „Pułapki”; uwagę zgłoś, gdy definicja jest niejasna, sprzeczna z innymi postanowieniami
   albo stwarza istotne ryzyko dla reprezentowanej strony — z cytatem definicji z umowy i wskazaniem hasła.
   Brak hasła w słowniku nie jest powodem uwagi.
4. **Definicje odsyłające do ustawy** („w rozumieniu art. …”): sprawdź, czy umowa zawęża, rozszerza albo
   warunkuje pojęcie ustawowe. Przytocz brzmienie z umowy i brzmienie przepisu odczytane w ELI (`isap_tekst`).
   Odróżnij niezgodne odtworzenie pojęcia ustawowego od dopuszczalnego określenia zakresu umownego
   (np. „Utwory” = tylko utwory z danego Zamówienia). Rozbieżność zgłoś, gdy powoduje niejasność, kolizję z ustawą
   albo istotne ryzyko, ze wskazaniem skutku.
5. **„W szczególności” i „w tym”** = wyliczenie przykładowe. Pola eksploatacji wymień wyraźnie (art. 41 ust. 2
   PrAut); te zwroty mogą podawać przykłady w obrębie oznaczonego pola, ale nie zastępują wskazania dodatkowych pól.
6. **Odesłanie do ustawy** z nazwą aktu i jednostką redakcyjną; brzmienie z ELI przed użyciem (HARD GATE).

## Hasła

### Dzień Roboczy
**Definicja:** dzień od poniedziałku do piątku, z wyjątkiem dni ustawowo wolnych od pracy.
**Kiedy używać:** terminy w dniach roboczych (odbiory, zgłoszenia wad, SLA).
**Pułapki:** bez definicji spór o soboty. Przy kontrahencie zagranicznym wskaż kalendarz dni wolnych.
**Powiązane:** Odbiór; `analizator-umow-v1/references/mod-shared-lifecycle.md`.

### Informacje Poufne
**Definicja (NDA samodzielne):** wszelkie informacje techniczne, technologiczne, handlowe, finansowe, prawne i organizacyjne posiadające wartość gospodarczą, przekazane przez Stronę Ujawniającą — niezależnie od formy przekazu i od tego, czy zostały oznaczone jako poufne.
**Definicja (umowa z klauzulą poufności):** informacje objęte obowiązkiem poufności na podstawie § [_] Umowy.
**Warianty:** ujawniający — „w razie wątpliwości informację uznaje się za Informację Poufną”; otrzymujący — wymóg oznaczenia informacji jako poufnej.
**Pułapki:** pojęcie umowne, nietożsame z tajemnicą przedsiębiorstwa (art. 11 ust. 2 u.z.n.k. wymaga m.in. działań z należytą starannością dla poufności). Definicja zbyt szeroka bez wyjątków (informacje publiczne, uzyskane niezależnie) utrudnia wykonanie umowy.
**Powiązane:** `analizator-umow-v1/references/poufnosc-nda.md` (K); `JUR:umowy-j9a-kod-ai` § H.

### Jednostka Rezultatu
**Definicja:** wyodrębniona część Rezultatu, w szczególności moduł, komponent, biblioteka, interfejs lub dokument, wskazana w Załączniku nr [_] przez nazwę, zakres funkcjonalny i miejsce przechowywania, w szczególności lokalizację w repozytorium kodu, wraz z przypisaną jej częścią wynagrodzenia. Jeżeli Załącznik nie wskazuje Jednostek Rezultatu, odrębną Jednostką Rezultatu jest część Rezultatu odpowiadająca każdej pozycji harmonogramu podlegającej odrębnemu odbiorowi; przypisaną jej część wynagrodzenia określa harmonogram, a w jego braku Strony uzgadniają ją w formie dokumentowej przed rozpoczęciem prac nad tą częścią.
**Kiedy używać:** wytworzenie oprogramowania z zapewnieniem twórczego charakteru albo z rozliczeniem części rezultatu.
**Pułapki:** bez przypisanej części wynagrodzenia nie da się policzyć obniżki. „Rezultat jako całość” jako Jednostka osłabia zamawiającego — całość łatwiej uznać za utwór niż każdy moduł.
**Powiązane:** Rezultat; `JUR:umowy-j9a-kod-ai` § C–D.

### Know-how
**Definicja:** poufny, istotny i zidentyfikowany zbiór nieopatentowanych informacji praktycznych, posiadających wartość gospodarczą, wynikających z wiedzy i doświadczenia [Strony], obejmujący w szczególności [opis], stanowiący tajemnicę przedsiębiorstwa [Strony] w rozumieniu art. 11 ust. 2 ustawy z dnia 16 kwietnia 1993 r. o zwalczaniu nieuczciwej konkurencji.
**Kiedy używać:** licencje, umowy doradcze, franczyza, przekazanie wiedzy.
**Pułapki:** „zidentyfikowany” wymaga opisu (najlepiej w załączniku). Bez działań poufnościowych know-how nie będzie tajemnicą przedsiębiorstwa.
**Powiązane:** `analizator-umow-v1/references/poufnosc-nda.md`, `analizator-umow-v1/references/mod-J3-dystrybucja.md`, `analizator-umow-v1/references/mod-J9-ip-prawa-autorskie.md`.

### Narzędzia AI
**Definicja:** wykorzystywane przy wykonywaniu Umowy: a) systemy AI w rozumieniu art. 3 pkt 1 rozporządzenia Parlamentu Europejskiego i Rady (UE) 2024/1689 z dnia 13 czerwca 2024 r. (akt w sprawie sztucznej inteligencji), w tym systemy AI ogólnego przeznaczenia w rozumieniu art. 3 pkt 66 tego rozporządzenia, oraz b) modele AI ogólnego przeznaczenia w rozumieniu art. 3 pkt 63 tego rozporządzenia wykorzystywane bezpośrednio, w tym lokalnie lub przez interfejs programistyczny (API) — w szczególności asystenci programistyczni zintegrowani z edytorem, agenci programistyczni i czaty AI. Narzędziami AI nie są systemy oparte na zasadach określonych wyłącznie przez osoby fizyczne w celu automatycznego wykonywania operacji, w tym kompilatory, lintery i formatery kodu spełniające ten warunek. Z zastrzeżeniem zdania poprzedniego, w razie uzasadnionych wątpliwości, których nie usuwa dostępna dokumentacja techniczna, oprogramowanie lub usługę uważa się na potrzeby Umowy za Narzędzie AI. Kwalifikacja przyjęta na potrzeby Umowy nie zmienia kwalifikacji wynikającej z przepisów prawa ani obowiązków z nich wynikających.
**Wariant wykonawcy:** zamiast zdania o uzasadnionych wątpliwościach — „Oprogramowanie i usługi wymienione w Załączniku nr [_] jako niebędące Narzędziami AI nie są Narzędziami AI na potrzeby Umowy.”
**Kiedy używać:** wytworzenie oprogramowania, wdrożenia, body leasing — gdy strony regulują użycie AI.
**Pułapki:** sama definicja systemu AI nie obejmuje wprost modelu wywoływanego bezpośrednio (AI Act odróżnia model od systemu). Wyłączenie systemów regułowych odpowiada motywowi 12 AI Act. Domniemanie działa tylko na potrzeby umowy.
**Powiązane:** `JUR:umowy-j9a-kod-ai` § A, § H; `analizator-umow-v1/references/mod-shared-ai-act.md`.

### Odbiór
**Definicja:** przyjęcie przez Zamawiającego Rezultatu albo jego części na zasadach określonych w Umowie, potwierdzone w Protokole Odbioru albo następujące wskutek upływu terminu, jeżeli Umowa wyraźnie przewiduje taki skutek.
**Warianty:** zamawiający — Odbiór wymaga zgodności ze Specyfikacją, a Wady Kosmetyczne go nie wstrzymują (zdefiniuj kategorie, zob. Wada); wykonawca — „Brak zgłoszenia niezgodności uprawniających zgodnie z Umową do odmowy Odbioru w terminie [_] Dni Roboczych od udostępnienia Rezultatu albo jego części objętej odbiorem, wraz z materiałami niezbędnymi do testów odbiorczych, oznacza Odbiór. Odbiór w tym trybie nie wyłącza roszczeń dotyczących wad, których nie można było wykryć podczas prawidłowo przeprowadzonych testów odbiorczych.”
**Kiedy używać:** gdy Umowa przewiduje weryfikację i przyjęcie wyników prac (dzieło, wdrożenie, oprogramowanie).
**Pułapki:** utożsamienie Odbioru z samym podpisem protokołu, bez przesłanek odbioru i odmowy, rodzi spór o obowiązek podpisu i skutki jego braku. Przy odbiorach częściowych i końcowym wskaż, z którym zdarzeniem związane są płatności i przejście praw.
**Powiązane:** Protokół Odbioru, Specyfikacja, Rezultat, Jednostka Rezultatu, Wada; `analizator-umow-v1/references/mod-J6-it-konsorcjum.md`.

### Protokół Odbioru
**Definicja:** dokument utrwalający wynik procedury odbioru, w szczególności dokonanie albo odmowę Odbioru, wraz ze wskazaniem stwierdzonych niezgodności ze Specyfikacją i ich kategorii określonych w Umowie.
**Warianty:** wykonawca — jak przy haśle Odbiór (odbiór milczący po upływie terminu).
**Kiedy używać:** gdy wynik procedury odbioru ma być dokumentowany.
**Pułapki:** odmowa bez wskazania niezgodności blokuje wykonawcę — wymagaj ich wskazania i kategorii. Ustal formę protokołu; e-mail może spełniać formę dokumentową, ale nie zastępuje formy wymaganej dla zawartych w nim odrębnych czynności, np. przeniesienia autorskich praw majątkowych (forma pisemna — art. 53 PrAut).
**Powiązane:** Odbiór, Specyfikacja, Dzień Roboczy.

### Rezultat
**Definicja:** wszelkie wyniki prac Wykonawcy wytworzone na podstawie Umowy, w szczególności kod źródłowy i wynikowy, dokumentacja, testy i konfiguracja, w każdej wersji przekazanej Zamawiającemu.
**Kiedy używać:** wytworzenie oprogramowania lub innych rezultatów pracy twórczej.
**Pułapki:** Rezultat jest szerszy niż Utwór — część rezultatów może nie być utworem (test: `JUR:umowy-j9a-kod-ai` sekcja 2). Klauzula przenosząca prawa „do Rezultatu” obejmuje tylko części będące utworami; dla reszty — obowiązki przekazania i zobowiązania umowne (§ F).
**Powiązane:** Utwór, Jednostka Rezultatu; `analizator-umow-v1/references/mod-J9-ip-prawa-autorskie.md`.

### Siła Wyższa
**Definicja:** zdarzenie zewnętrzne, niemożliwe do przewidzenia, którego skutkom nie można zapobiec mimo zachowania należytej staranności, takie jak wojna, klęski żywiołowe, strajki o zasięgu ogólnokrajowym, akty władzy państwowej, uniemożliwiające Stronie wykonanie jej zobowiązań.
**Kiedy używać:** umowy o świadczenia ciągłe lub z odległym terminem.
**Pułapki:** KC posługuje się pojęciem siły wyższej (np. art. 435 § 1), ale go nie definiuje — definicja umowna doprecyzowuje zakres. Określ skutki: zawiadomienie, zawieszenie terminów, prawo rozwiązania przy przeszkodzie dłuższej niż uzgodniony okres.
**Powiązane:** `JUR:umowy-shared-fm-hardship`.

### Specjalista
**Definicja:** osoba fizyczna prowadząca działalność gospodarczą lub współpracująca z Usługodawcą na podstawie umowy cywilnoprawnej, delegowana lub wskazana do świadczenia Usług na rzecz Usługobiorcy.
**Kiedy używać:** body leasing, outsourcing personelu IT.
**Pułapki:** deklaracja, że Specjalista „nie jest pracownikiem”, nie przesądza o braku stosunku pracy — rozstrzygają faktyczne warunki wykonywania pracy (art. 22 § 1 i § 1¹ KP).
**Powiązane:** `JUR:umowy-b2b-podwykonawcze` (G.1 test pracy), `JUR:umowy-zakaz-konkurencji`.

### Specyfikacja
**Definicja:** dokument stanowiący Załącznik nr [_] do Umowy, określający wymagania funkcjonalne, techniczne i jakościowe Rezultatu [oraz harmonogram prac].
**Kiedy używać:** gdy wymagania wyznaczają zakres świadczenia i kryteria odbioru.
**Pułapki:** przywołanie Specyfikacji bez załączenia lub jednoznacznego oznaczenia wersji utrudnia ustalenie zakresu i kryteriów odbioru, a gdy nie wynikają one z innych postanowień — może uniemożliwić dostateczne oznaczenie przedmiotu zobowiązania. Ustal procedurę zmian (wniosek, wycena, akceptacja) i hierarchię dokumentów przy sprzeczności z Umową.
**Powiązane:** Rezultat, System, Odbiór; `analizator-umow-v1/references/mod-J6-it-konsorcjum.md`.

### System
**Definicja:** oprogramowanie [krótki opis przeznaczenia], wykonane [i wdrożone] przez Wykonawcę na podstawie Umowy zgodnie ze Specyfikacją, wraz z dokumentacją.
**Kiedy używać:** gdy potrzebna jest nazwa konkretnego oprogramowania objętego pracami.
**Pułapki:** nie mieszaj nazw (System, Oprogramowanie, Aplikacja) dla tego samego przedmiotu. Ustal, czy System wyczerpuje Rezultat, czy jest jego częścią. Rozróżnij elementy wytworzone w ramach Umowy, komponenty istniejące wcześniej i komponenty osób trzecich oraz zasady przeniesienia albo licencji dla każdej grupy (`JUR:umowy-j9a-kod-ai` § E).
**Powiązane:** Rezultat, Specyfikacja; `analizator-umow-v1/references/mod-J9-ip-prawa-autorskie.md`.

### Utwór
**Definicja:** każdy rezultat pracy Wykonawcy stanowiący utwór w rozumieniu ustawy z dnia 4 lutego 1994 r. o prawie autorskim i prawach pokrewnych, w tym kod źródłowy, dokumentacja techniczna, oprogramowanie, projekty graficzne.
**Kiedy używać:** umowy z przeniesieniem praw autorskich lub licencją.
**Pułapki:** „w tym kod źródłowy” nie przesądza, że każdy kod jest utworem — decyduje art. 1 ust. 1 PrAut. Przy kodzie tworzonym z AI — test w `JUR:umowy-j9a-kod-ai`.
**Powiązane:** Rezultat; `analizator-umow-v1/references/mod-J9-ip-prawa-autorskie.md`.

### Wada
**Definicja:** niezgodność Systemu ze Specyfikacją, dotycząca jego działania lub wyglądu; Strony wyróżniają: Wadę Krytyczną (uniemożliwia korzystanie), Wadę Istotną (ogranicza funkcjonalność), Wadę Kosmetyczną (nie wpływa na działanie).
**Kiedy używać:** umowy wdrożeniowe, utrzymaniowe, SaaS z SLA.
**Pułapki:** bez Specyfikacji kategorie są nieostre. Powiąż kategorie z czasem reakcji i naprawy. To klasyfikacja wad technicznych — wady prawne, bezpieczeństwo i dokumentacja wymagają odrębnej regulacji, jeżeli nie mieszczą się w definicji.
**Powiązane:** Odbiór; `analizator-umow-v1/references/mod-J6-it-konsorcjum.md` (SLA).
