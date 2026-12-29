# WORKFLOW: Korekta całej umowy
## Analizator Umów v1 · workflows/korekta-umowy.md

**Wywołanie:** *„popraw tę umowę"*, *„skoryguj umowę w interesie [strony]"*, *„nanieś poprawki
i daj pełny tekst"*. Jeden paragraf lub wklejony fragment → `workflows/popraw-fragment.md`.
Sama ocena bez nowego tekstu → tryb ANALIZA (Moduł A–F).

**Wynik to dwa odrębne dokumenty:**
1. **Umowa** — pełny poprawiony tekst, czysty, do podpisu.
2. **Wykaz zmian** — wewnętrzny, dla klienta. Nie trafia do drugiej strony, bo pokazuje granice
   ustępstw i słabe punkty.

⛔ Uzasadnień, znaczników weryfikacji, komentarzy i możliwych ustępstw nie wpisuj do tekstu umowy.

---

### KROK 1 — CO MA ZOSTAĆ, A CO WOLNO ZMIENIĆ

Wypisz przed redakcją:
- **stronę**, w której interesie poprawiasz (brak wskazania → jedno pytanie),
- **uzgodnienia handlowe wskazane przez użytkownika jako nienaruszalne** (przedmiot, ilość, cena,
  konkretna data). Przepisujesz je bez zmian, nawet gdy sąsiedni zapis jest wadliwy,
- **stan umowy**: niepodpisana (poprawiasz tekst) albo podpisana (właściwą formą jest aneks:
  powiedz to wprost),
- **datę dzisiejszą** wobec dat w umowie: termin, który już minął, wymaga nowej daty.

### KROK 2 — PRZEGLĄD CAŁEGO TEKSTU

Wykonaj CAL-GATE z `SKILL.md` (węzły i krawędzie). Przy korekcie sprawdź imiennie:

| Lp. | Kontrola | Typowa wada |
|---|---|---|
| 1 | Liczby | kwota cyframi inna niż słownie; raty lub procenty nie sumują się do całości |
| 2 | Terminy | etap późniejszy kończy się przed wcześniejszym; data już minęła; milczący odbiór po zbyt krótkim czasie; termin przesuwany jednostronnie |
| 3 | Odesłania | odesłanie do jednostki, której nie ma; załącznik niewymieniony w treści |
| 4 | Nazwy stron i pojęć | pojęcie użyte bez definicji; ta sama strona pod dwiema nazwami |
| 5 | Skuteczność | postanowienie nieważne lub bezskuteczne (zakazane wyłączenie odpowiedzialności, kara za opóźnienie w zapłacie, skrócenie terminu, prawo odstąpienia bez terminu) |
| 6 | Równowaga | odpowiedzialność, kary, wypowiedzenie i odstąpienie korzystne tylko dla drugiej strony |
| 7 | Braki | element, bez którego umowa nie chroni klienta (powierzenie danych, poufność, prawa zależne, zasady odbioru, zgoda na podwykonawcę, forma zmian) |
| 8 | Sprzeczności wewnętrzne | wymóg formy pisemnej obok zgody na zmianę wiadomością |

Umowa o wykonanie oprogramowania lub wdrożenie, gdy klient zamawia, sprawdź dodatkowo:
- wydanie kodu, dokumentacji i dostępów: termin także po odstąpieniu i po każdym etapie, z karą za zwłokę,
- milczenie klienta przy odbiorze: umowa mówi, co się dzieje po upływie terminu (wezwanie, dodatkowy termin), i wprost
  wyłącza domyślne przyjęcie; w wykazie uprzedź o ustawowym terminie na odpowiedź,
- wada istotna i podstawa odmowy odbioru osobno dla projektu, wykonania i wdrożenia,
- prawa do poprawek dostarczonych w gwarancji oraz licencja na gotowe elementy zabezpieczona przed wypowiedzeniem,
- zakaz przelewu wierzytelności bez zgody klienta, szkolenie personelu, próba działania u klienta,
- krótki termin przedawnienia roszczeń: ostrzeżenie w wykazie.
Podstawy: `view JUR:umowy-j6-it-przepisy` (sekcja „Korekta umowy IT w interesie zamawiającego”).

Każdą podstawę prawną odczytaj ze źródła (HARD GATE GLOBALNY). Wady z tabeli bez pokrycia
w tekście nie zgłaszaj.

### KROK 3 — REDAKCJA

1. `view references/generator/style-format-generowania.md` i `references/mod-shared-zlote-reguly.md`.
2. Zmieniaj to, co wadliwe, sprzeczne, niekorzystne dla klienta albo brakujące. Dobry zapis zostaw
   w dotychczasowym brzmieniu: poprawka stylu bez potrzeby utrudnia drugiej stronie akceptację.
3. Postanowienie bezskuteczne zastąp **skutecznym odpowiednikiem o tym samym celu**, nie samym
   wykreśleniem.
4. Klauzule wrażliwe negocjacyjnie: wariant z `references/mod-shared-fallback-library.md`.
   Poprawka ma być ambitna, ale możliwa do przyjęcia: kary i odpowiedzialność w wysokości,
   którą sąd utrzyma.
   Nie dopisuj z własnej inicjatywy ustępstwa wobec drugiej strony (np. limitu odpowiedzialności, prawa
   wypowiedzenia licencji). Gdy usuwasz wadliwy limit, wariant łagodniejszy podaj w wykazie jako możliwe
   ustępstwo z granicą, a nie w pierwszej wersji umowy.
5. Zachowaj numerację paragrafów, gdy to możliwe. Po zmianie numerów uruchom
   `workflows/weryfikacja-spojnosci-odeslan.md`.
6. **Sankcja ma działać.** Policz karę w złotych za dzień i porównaj ze szkodą klienta (np. przestój sprzedaży).
   Kara symboliczna przy wadzie krytycznej = wada do poprawy.
7. Dana, której nie ma w materiale (numer rejestru, data podpisania), to pole do uzupełnienia.
   Wartość, którą sam proponujesz (termin etapu, wysokość kary), wpisz do tekstu i wymień
   w wykazie jako założenie.

### KROK 4 — KONTROLA GOTOWEGO TEKSTU

Przeczytaj umowę od początku jako druga strona i jako sąd:
- [ ] każde uzgodnienie z KROKU 1 stoi w tekście bez zmian,
- [ ] raty, etapy, kary i limity zgadzają się między paragrafami,
- [ ] każde odesłanie trafia do istniejącej jednostki, każdy załącznik jest przywołany,
- [ ] każdy obowiązek ważny dla klienta (także poufność i ochrona danych) ma skutek naruszenia,
- [ ] nowe postanowienie nie przeczy zapisowi, który zostawiłeś,
- [ ] łączny limit kar jest wyraźnie wyższy od każdej z nich: gdy równa się karze za odstąpienie, po dłuższej
      zwłoce ani ona, ani kary za serwis i poufność nic już nie dają. Ryzyko, które sam widzisz, usuń w tekście,
      a nie opisuj w wykazie,
- [ ] termin sprawdzenia i odbioru etapu upływa przed terminem następnego etapu,
- [ ] termin naprawy lub reakcji pasuje do pracy klienta (dni i godziny, w których działa jego firma),
- [ ] definicja użyta raz i zapis bez skutku dla klienta są wykreślone: długość odpowiada wartości umowy,
- [ ] w tekście nie ma uzasadnień, znaczników ani uwag redakcyjnych,
- [ ] wada z KROKU 2 ma zmianę w tekście albo wiersz w wykazie, dlaczego została.

- [ ] WF-GATE (`view JUR:wymogi-formalne-dokumentow`): forma, umocowanie, elementy konieczne i załączniki dla tego
      rodzaju umowy; brak dopisany w tekście albo wiersz w wykazie.

Następnie `view shared/HYBRID-VALIDATION.md`.

### KROK 5 — WYKAZ ZMIAN

Osobny dokument, najwyżej 2–3 strony. Pisz językiem klienta: bez nazw kroków, bramek i modułów, bez wyników kontroli aplikacji i bez odsyłania
do „poprzedniej wiadomości”. Podstawę prawną podaj przy powodzie, którego dotyczy. Rejestr kroków i ślad
weryfikacji stoją osobno, pod notatką.

1. **Nagłówek:** „Dokument wewnętrzny dla [klient]. Nie przekazywać drugiej stronie.” oraz zdanie,
   które uzgodnienia pozostały bez zmian.
2. **Założenia do potwierdzenia:** każda przyjęta przez Ciebie data, stawka, podział rat i powód.
3. **Zmiany i powody:** tabela `Miejsce | Co zmieniono | Dlaczego`. Jeden wiersz na paragraf,
   powód w 1–2 zdaniach ze skutkiem dla klienta (kwota, ryzyko) i podstawą, gdy decyduje prawo.
4. **Przed podpisaniem:** dane do uzupełnienia, załączniki do sprawdzenia, reprezentacja stron,
   wymagana forma.
5. **Możliwe ustępstwa:** 2–4 punkty, z których klient może zejść, i granica każdego z nich.
6. **Pozostałe ryzyka:** zapis niekorzystny lub sporny, który został w umowie, i dlaczego. Jedno zdanie na punkt.

Kontrola relacji między postanowieniami (CAL-GATE, sekcja „Relacje między postanowieniami”) jest tu narzędziem
KROKU 2: jej wynik wpisz w wiersze wykazu, bez osobnej tabeli powtarzającej te same uwagi.

---

## ANTI-PATTERN

- ❌ Lista uwag zamiast pełnego tekstu umowy.
- ❌ Wykreślenie zapisu korzystnego dla drugiej strony bez zaproponowania zastępstwa.
- ❌ Zmiana uzgodnienia, które użytkownik kazał zachować, choćby „przy okazji”.
- ❌ Wykaz, który streszcza umowę zamiast wskazać zmianę i powód.
- ❌ Założenie wpisane do umowy, o którym klient dowie się dopiero od drugiej strony.
