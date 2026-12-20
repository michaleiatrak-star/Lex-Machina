# MOD-AUDYT-AKT — audyt akt przed pierwszą wersją pisma

> Wersja: 1.2.0 (2026-12-20, F-249: przebieg etapowy E1–E4, ALARM, walidator odczytu z OCR strony i pętlą doczytywania) | Typ: moduł jakości | shared/
> Wywoływany z: pisma-procesowe-v3 W1.2c-AA (po SD-VER, przed W1.2b/W1.3); MOD-PEER-REVIEW (manifest wejścia, R-17)
> Wyzwalacz: odpowiedź na pismo przeciwnika albo pismo w toku sprawy, gdy akta mają ≥2 pisma stron.

⛔ Ten moduł ustala, CO z akt wynika dla strategii. Bez E1–E3 nie zaczyna się W1.3.

Luka źródłowa F-249: w sprawie pracy 12 z 23 istotnych ustaleń wyszło dopiero w kolejnych rundach recenzji, choć leżały w aktach od początku; recenzenci nie dostali dwóch dokumentów strony; chochoły przeciwnika znajdowano pojedynczo. Test A/B/C na tych samych aktach (wzorzec 23 pkt zamrożony przed testem): obecny mechanizm 14,25; moduł bez walidatora 18,4 (lektura niepełna, choć raportowana); moduł z walidatorem 21 (211/211 jednostek).

## Przebieg: lektura etapami, synteza raz, pismo etapami

| Etap | Co | Zakaz |
|---|---|---|
| E1 lektura partiami | czytelnicy równolegle po 40–50 jednostek; na jednostkę wpis rejestru + notatki A–G z cytatem i kartą | wniosków o strategii, ocen „korzystne/niekorzystne” dla sprawy, poprawiania cudzych ustaleń |
| E1-ALARM | ustalenie, które może zmienić ocenę sprawy (groźba lub warunkowanie w dokumentach strony, nowy dokument przeciwnika, upływ terminu) → zgłoś od razu użytkownikowi | czekania z nim do syntezy |
| E2 bramka AA-0 | `walidator_odczytu.py sprawdz` do `STATUS: KOMPLETNY`, doczytywanie tylko jednostek z `doczytaj.json` | syntezy przy statusie BRAKI (wyjątek: blok `NIEODCZYTANE` po 3 obiegach) |
| E3 synteza | AA-1…AA-6 jednym przebiegiem, na notatkach wszystkich czytelników; sprawdza na obrazie ustalenia, na których opiera wniosek | syntezy przyrostowej po każdej partii |
| E4 pismo | W1.3+ etapami: konspekt → sekcje → całość; każda sekcja na ustaleniach AA-2/AA-3 | pisania przed E3 |

Dlaczego nie synteza przyrostowa: AA-3 i D wymagają zestawienia dokumentów z różnych partii, a wnioski z wczesnej partii kotwiczą późniejsze (w teście synteza po pełnej lekturze skorygowała dwa błędne ustalenia czytelników). Dlaczego nie lektura całości bez notatek: szczegóły skanów giną; notatka z cytatem i kartą jest jednostką dowodu dla syntezy.

## AA-0 Walidator odczytu (blokujący)

Kompletność lektury liczy skrypt, nie agent.

```bash
W=shared/tools/walidator_odczytu.py
python3 $W inwentarz <akta> -o inw.json           # jednostki: strona PDF / 4000 znaków / obraz; duplikaty po md5
python3 $W ocr inw.json                           # OCR każdej strony-skanu do ocr_cache/ (pol+eng; słabe: 300 dpi, kor/chi/rus)
# E1: czytelnicy wg references/AUDYT-AKT-CZYTELNIK.md dopisują rej_<NR>.jsonl i notatki_<NR>.md
python3 $W sprawdz inw.json rej_*.jsonl -o doczytaj.json   # exit 1 = braki
```

- `doczytaj.json`: `nieodczytane` (brak wpisu), `popraw_cytat` (cytat nie z tej strony albo szablonowy), `niesprawdzalne` (brak OCR). Każda pozycja wraca do czytelnika; ostatni poprawny wpis jednostki zamyka ją.
- Cytat: tekst → dosłownie w warstwie tekstowej; skan → OCR tej strony (dopasowanie znakowe wyraźnie ponad zdania kontrolne); pasuje do >2 innych stron dokumentu → szablonowy.
- Pętla maks. 3 obiegi. Strona, której OCR nie czyta mimo poprawnego cytatu z obrazu → koordynator sprawdza obraz i dopisuje wpis z innym czytelnym zdaniem tej strony.
- Testy: `tools/test_walidator_odczytu.py` (tekst, duplikat, braki, zmyślony, cudzy i szablonowy cytat, skan bez OCR).

## AA-1 Inwentarz i luki

Tabela: dokument | data | autor | strony/karty | odczytany TAK/NIE.
Potem lista LUK: każdy dokument **powołany** w aktach (pismo strony, zarządzenie, zobowiązanie, postanowienie, załącznik), którego nie ma w materiale.
Każda luka → pozycja `ŻĄDANIE DO UŻYTKOWNIKA` z tym, czemu dokument służy. Luki nie zastępuje się opisem z cudzego pisma.

## AA-2 Ustalenia A–G

Każde ustalenie: cytat dosłowny ≤20 słów + dokument + strona/karta. Bez cytatu → `NIEPOTWIERDZONE`.

| Kat. | Szukaj |
|---|---|
| A | przyznania przeciwnika korzystne dla strony |
| B | powiązania podmiotów i pełnomocników (adresy, domeny e-mail, siedziby, zlecenia, wspólne fragmenty pism) |
| C | przekłamania stanowiska strony → AA-3 |
| D | sprzeczności: przeciwnik vs przeciwnik, pismo vs załącznik, pismo vs protokół, data vs data |
| E | ryzyka we własnych dokumentach strony → AA-4 |
| F | formalne: daty doręczeń podane w pismach, terminy, data pisma vs data wydruku/stempla |
| G | inne |

## AA-3 Macierz chochołów

Dla KAŻDEGO zdania przeciwnika, które opisuje stanowisko, żądanie, zarzut, dowód lub dokument strony:

`twierdzenie przeciwnika (cytat, karta) | co faktycznie mówi strona/dokument (cytat, źródło) | ZGODNE / UPROSZCZONE / CHOCHOŁ / KONTEKST INNY`

- KONTEKST INNY = przeciwnik używa dokumentu strony, który dotyczy innej sprawy, osoby lub postępowania.
- Bez własnego pisma strony w materiale → wiersz `NIEPOTWIERDZONE — luka AA-1`.
- Przegląd zdanie po zdaniu, nie próbka. Zero wierszy przy piśmie przeciwnika = moduł niewykonany.

## AA-4 Komunikacja własna strony

Każdy e-mail, wezwanie, skarga, SMS strony do przeciwnika, jego pełnomocników lub organów:

`data | adresat | którego postępowania dotyczy | zdania ryzykowne (cytat) | jak przeciwnik może je użyć | wykorzystany już przez przeciwnika? (karta)`

⛔ Kolumna „którego postępowania dotyczy” jest obowiązkowa. Gdy z dokumentu nie wynika → pytanie AA-5, nie domysł.
Szukaj wprost: warunkowanie (ugoda ↔ zaniechanie zawiadomień/skarg), groźby postępowań, sprzeczne daty, sprzeczne deklaracje (kompromis/mediacja).
⛔ Każde zdanie strony o kompromisie, rezygnacji, ugodzie, warunkach lub „niezakończeniu” sporu → obowiązkowe pytanie AA-5 „którego postępowania dotyczy”, nawet gdy odczyt wydaje się oczywisty. Do odpowiedzi zakaz wiązania go z mediacją w tej sprawie.

## AA-5 Pytania do użytkownika o kontekst spoza akt

Maks. 7, zamknięte lub krótkie. Tylko gdy odpowiedź zmienia ocenę ustalenia z AA-2…AA-4.
Format: `pytanie | które ustalenie zależy od odpowiedzi | wariant TAK → … / NIE → …`.
⛔ Zakaz interpretowania intencji strony bez odpowiedzi; do czasu odpowiedzi ustalenie ma status warunkowy.

## AA-6 Manifest wejścia recenzji (R-17)

Lista dokumentów z AA-1 przekazanych każdej roli MOD-PEER-REVIEW + pominięte z powodem.
Zakaz pomijania: własnych pism strony, dokumentów z AA-4, dokumentów z luk uzupełnionych po AA-1.

## Wyjście

Blok `AUDYT-AKT` (AA-1…AA-6) przed W1.3. Ustalenia A/D/F → mapa przesłanek; C → riposty; E → lista „nie ruszać / zneutralizować”; AA-5 → zadaj przed W2.

## Self-check

- [ ] E1 bez wniosków strategicznych; ALARM-y zgłoszone użytkownikowi od razu
- [ ] walidator AA-0: `STATUS: KOMPLETNY` albo jawny blok `NIEODCZYTANE`
- [ ] synteza E3 jednym przebiegiem, po bramce; pismo E4 dopiero po niej
- [ ] każda luka AA-1 ma żądanie do użytkownika
- [ ] każde ustalenie ma cytat i kartę albo `NIEPOTWIERDZONE`
- [ ] AA-3 obejmuje wszystkie zdania przeciwnika o stronie
- [ ] AA-4 ma kolumnę postępowania wypełnioną albo pytanie AA-5
- [ ] manifest AA-6 zawiera komplet dokumentów strony
