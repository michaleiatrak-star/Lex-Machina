# MOD-REJESTR-TWIERDZEN — rejestr sprawy i kontrola pisma poza modelem (RT-0…RT-8)

> **Wersja:** 1.0.0 (2026-12-18, F-243)
> **Wyzwalacz (mechaniczny):** każde pismo (procesowe, proste, redakcja gotowego pisma) oddawane
> jako plik ALBO jako nowa wersja wcześniej oddanego pisma.
> **Pozycja:** RT-0 w W1 (przed redakcją); RT-1…RT-7 w W3 i przy KAŻDEJ kolejnej wersji, przed ST-FINAL;
> RT-8 na początku każdej tury po skróceniu rozmowy lub w nowej sesji.
> **Narzędzie:** `shared/tools/rejestr_twierdzen.py` (offline, deterministyczne; testy: `test_rejestr_twierdzen.py`).
> Wynik narzędzia jest źródłem statusu. Ocena modelu „sprawdziłem, jest dobrze” nie zastępuje wyniku.

## Diagnoza (F-243)

Jedno pismo, 25 wersji. Błędy merytoryczne wykrywali użytkownik i niezależny recenzent; samokontrola
autora wykryła niewiele, a dwie poprawki autora wprowadziły nowe błędy. Powtarzalne klasy (każda sprawa):

| Klasa | Wzorzec awarii | Bramka |
|---|---|---|
| K1 cytat | cytat urwany, zmieniony albo przypisany innej stronie niż ta, której pismo go zawiera | RT-1 (narzędzie) |
| K2 orzeczenie | przemilczany wynik (oddalenie, uchylenie), pogląd sądu I instancji podany jako pogląd sądu odwoławczego, teza przeciwna w tym samym orzeczeniu, cytat ze streszczenia narzędzia pośredniczącego | RT-6 |
| K3 modalność | „przyznał”, „nie odniósł się”, „wiedza z wewnątrz”, „był obecny” mocniejsze niż źródło; liczby (osoby, kwoty, dni) nieprzeliczone | RT-3 |
| K4 pochodzenie | fakt znany tylko z relacji klienta podany jako ustalony | RT-3 (narzędzie) |
| K5 sprawy równoległe | zdanie lub orzeczenie przyznające to, co klient kwestionuje w innej sprawie | RT-4 (narzędzie) |
| K6 role | strona nazwana pełnomocnikiem, pomylony autor dokumentu, pracodawca, parafujący | RT-2 (narzędzie) |
| K7 utrata treści | skrót lub „przepisanie od nowa” usuwa argumenty, tabele, orzeczenia bez decyzji klienta | RT-5 (narzędzie) |
| K8 regresja poprawki | poprawka na prośbę użytkownika usuwa trafny argument albo wprowadza nowy błąd | RT-5 + RT-7 |
| K9 proces | wersje oddawane bez ponownej recenzji; samoocena „nic nie zmieniałbym” bez kontroli | RT-7 |
| K10 kontekst | role i treść dokumentów utracone po skróceniu rozmowy | RT-8 |

Podstawa: modele językowe bez zewnętrznej informacji zwrotnej słabo korygują własne rozumowanie, a po
samokorekcie wynik bywa gorszy (Huang i in., *Large Language Models Cannot Self-Correct Reasoning Yet*,
ICLR 2024); skuteczność wykorzystania informacji spada z długością kontekstu i zależy od jej położenia
(Liu i in., *Lost in the Middle*, TACL 2024, t. 12, s. 157–173); narzędzia prawnicze z wyszukiwaniem
nadal halucynują (Magesh i in., *Hallucination-Free?*, J. Empirical Legal Stud. 2025, t. 22, s. 216).
Wniosek konstrukcyjny: kontrola ma być zewnętrzna wobec autora — skrypt albo recenzent bez kontekstu autora.

## RT-0 · Rejestr sprawy (W1, przed redakcją)

Plik `rejestr.json` w katalogu roboczym sprawy. Buduj z akt; każdą korektę użytkownika dopisz od razu.

```json
{"sprawy_rownolegle": [{"sygnatura": "VII P 1/25", "stanowisko": "klient kwestionuje ważność umowy",
   "ryzykowne": ["umow\\w* (jest|była) ważn", "ustani\\w*\\W*\\s*stosunku pracy.{0,80}\\d{4}"],
   "kwalifikatory": ["według pozwanego", "co powód kwestionuje"]}],
 "fakty": [{"id": "F1", "wzorzec": "zawiadomienie\\w* powoda .{0,60}art\\. 238",
   "pochodzenie": "OSWIADCZENIE_STRONY", "kwalifikatory": ["według powoda"]}],
 "role": [{"osoba": "Jan\\w* Nowak\\w*", "rola": "pozwany 3 (strona)", "zakazane_role": ["pełnomocnik\\w*"]}]}
```

- `sprawy_rownolegle`: każda inna sprawa klienta z tym samym przeciwnikiem lub tym samym stanem faktycznym.
  Zapytaj o nie w W1, jeśli akta ich nie ujawniają. `ryzykowne` = sformułowania przyznające sporny fakt.
- `fakty`: każdy fakt potrzebny pismu, którego nie ma w dokumencie, a jest tylko w relacji klienta.
- `role`: każda osoba wymieniona w piśmie: strona / pełnomocnik / świadek / autor dokumentu.

## RT-1 · Cytat = źródło + podmiot (narzędzie)

```
python3 shared/tools/rejestr_twierdzen.py cytaty PISMO --zrodla AKTA/ OCR/ [--potwierdzone potwierdzone.txt]
```
| Status | Działanie |
|---|---|
| ZGODNY | sprawdź, czy kolumna `zrodla` odpowiada podmiotowi, któremu pismo przypisuje cytat |
| ZBLIZONY | szum OCR albo zmiana słów: porównaj ze skanem; zgodny → dopisz do `potwierdzone.txt` |
| BRAK | ⛔ cytat popraw albo usuń; wyjątek: skan potwierdza (OCR przestawił wiersze) → `potwierdzone.txt` |
| PRAWNICZY | cytat z orzeczenia/przepisu spoza akt: dopuszczalny tylko po odczycie RT-6 status A |

`potwierdzone.txt`: `cytat | dokument, strona/karta, sposób sprawdzenia`. Wiersz bez uzasadnienia = błąd.

## RT-2 · Role (narzędzie + reguła)

`rejestr_twierdzen.py rejestr PISMO --rejestr rejestr.json` (bramka RT-2 ROLA). Ta sama reguła obowiązuje
w odpowiedzi czatu: przed oceną pisma, maila lub zachowania osoby nazwij jej rolę z `rejestr.json`.

## RT-3 · Pochodzenie i moc twierdzenia

- Fakt z `fakty` o pochodzeniu `OSWIADCZENIE_STRONY` tylko z kwalifikatorem („według powoda”) — narzędzie blokuje.
- „Przyznał / potwierdził” tylko przy cytacie przyznania. „Nie odniósł się” tylko po odczycie pisma,
  na które przeciwnik odpowiadał. Liczby (osoby, dni, kwoty) — przelicz z wypisaniem składników.
- Fakt niekorzystny znany z akt (np. wcześniejsza choroba, kontakty zakazane umową) — ujawnij albo
  uprzedź; nie zastępuj twierdzeniem przeciwnym.

## RT-4 · Sprawy równoległe (narzędzie + reguła)

`rejestr` (bramka RT-4 PRZYZNANIE) + pytanie kontrolne do każdego powołanego orzeczenia i każdej daty
skutku prawnego: czy przeciwnik użyje tego w sprawie z `sprawy_rownolegle`? TAK → kwalifikator albo usunięcie.

## RT-5 · Regresja wersji (narzędzie)

```
python3 shared/tools/rejestr_twierdzen.py regresja POPRZEDNIA NOWA [--akceptuj usuniete.txt]
```
- Porównuj z ostatnią wersją ODDANĄ użytkownikowi, nie z roboczą.
- Każda utracona kotwica (sygnatura, przepis, karta, data, kwota, cytat, tabela) → wiersz w
  `usuniete.txt`: `pozycja | powód`. Usunięcie treści merytorycznej wymaga zgody użytkownika
  (MOD-REDAKCJA R.3); lista idzie do raportu zmian.
- `zdania_bez_odpowiednika` przejrzyj w całości; trafny argument usunięty → przywróć.
- Skrót = redakcja istniejącego tekstu. Przepisanie od nowa = nowa wersja, pełna RT-5 bez wyjątku.

## RT-6 · Karta orzeczenia (przed cytatem)

Dla każdego orzeczenia w piśmie: sąd, data, sygnatura | wynik (kto wygrał, co z apelacją/skargą) |
czyj pogląd (sąd orzekający / sąd niższej instancji / pogląd referowany) | stan faktyczny w 1 zdaniu |
teza przeciwna lub ograniczenie w tym samym orzeczeniu | status odczytu:
A = pełny tekst przeczytany bezpośrednio; B = tekst odczytany przez narzędzie streszczające; C = źródło wtórne.
Cytat w cudzysłowie tylko A. B/C → parafraza z oznaczeniem albo odczyt A. Przemilczany wynik
lub teza przeciwna = ⛔ (HARD-GATES-ORZECZNICTWO).

## RT-7 · Wersja oddawana = kontrola zewnętrzna

Każda wersja po pierwszej (także „drobna poprawka na prośbę”):
1. RT-1, RT-4, RT-5 na CAŁYM piśmie (narzędzie, kilka sekund).
2. Recenzja zmian (MOD-PEER-REVIEW §5): recenzent bez kontekstu autora dostaje pismo, poprzednią
   wersję i listę wcześniejszych zarzutów; werdykt dotyczy TEJ wersji.
3. ST-FINAL: wiersz `RT` z wynikami 1–2 i numerem wersji, której dotyczą. Brak albo inna wersja →
   STATUS = DRAFT, nazwa pliku z sufiksem `_DRAFT`.
Samoocena („pismo kompletne”, „nic bym nie zmieniał”) dopuszczalna tylko z wynikami 1–2 tej wersji.

## RT-8 · Kontekst po skróceniu rozmowy

Rozmowa skrócona, nowa sesja albo powrót po przerwie → przed odpowiedzią o sprawie odczytaj
`rejestr.json`, eksport MOD-KONTEKST-SESJI i dokument, o który pyta użytkownik. Role i treść dokumentów
bierz z plików, nie ze streszczenia rozmowy.

## Wpis do ST-FINAL (wzór)

```
RT  wersja v7 | cytaty: 41 (BRAK 0, ZBLIZONY 2 potwierdzone) | rejestr: 0 trafień |
    regresja vs v6: kotwice utracone 3 (zaakceptowane 3, zgoda użytkownika) | recenzja v7: PEER-UWAGI
```

## Ograniczenia jawne

Narzędzie nie ocenia trafności tezy, wierności parafrazy ani kompletności rejestru: rejestr bez
pozycji = brak kontroli tej pozycji. Wzorce `ryzykowne` pisze model z akt — przegląd przy RT-7.
