# UNIVERSAL-RUNTIME-ADAPTER — ChatGPT / Claude / Codex / zgodne hosty

> **Rola:** wspólny kontrakt wykonawczy Lex Machina. Ten plik nie zmienia prawa,
> metodologii, HARD GATE, routingu dziedzinowego ani bramek jakości. Ujednolica
> wyłącznie sposób rozumienia operacji zależnych od hosta.
>
> **Wersja:** 1.2 (2026-10-20) — §3: kontrakt `query_context` zdarzenia weryfikacji.
> 1.1 (2026-09-27, `shared` 3.85) — dodany §1A RESOLVER-SKILLI.

## 1. Zasoby i ścieżki

- Zapis `shared/PLIK.md` lub `<skill>/PLIK.md` oznacza **kanoniczny zasób
  zainstalowanego skilla**, a nie obowiązek istnienia konkretnego katalogu systemowego.
- Rozwiązuj zasób kolejno: natywny resolver skilli hosta → wspólny katalog projektu/
  sibling skills → skonfigurowany read-only resolver/MCP. Jeżeli zasób obowiązkowy
  nie może zostać świeżo odczytany, **FAIL-CLOSED**; nie zastępuj go pamięcią modelu.
- Ścieżki względne `references/...`, `modules/...`, `assets/...` dotyczą bieżącego skilla.
- Historyczne ścieżki w changelogach i dziennikach audytu są dokumentacją, nie instrukcją runtime.

<!-- lex:wykonuje-aplikacja: RESOLVER -->
## 1A. RESOLVER-SKILLI — instalacja z marketplace, kilka kopii tego samego skilla

**Adres logiczny, nie ścieżka hosta.** Zapisy `shared/X`, `<skill>/X`,
`/mnt/skills/user/<skill>/X`, `/mnt/skills/plugins/<skill>/X` i `skill/path` w każdym
pliku systemu oznaczają zasób `X` skilla `<skill>`. Katalog zapisany w ścieżce nie jest
faktem o bieżącym hoście — rozwiązuje go ta sekcja.

**Gdzie hosty kładą skille** (zmierzone 2026-09-27):

| Host i sposób instalacji | Katalog skilla |
|---|---|
| claude.ai / Cowork — plugin z marketplace | `/mnt/skills/plugins/<plugin>:<skill>/` (np. `shared:shared`) |
| claude.ai — skill wgrany lub organizacyjny | `/mnt/skills/user/<skill>/`, `/mnt/skills/plugins/<skill>/` |
| Claude Code — marketplace z GitHuba | `~/.claude/plugins/cache/<marketplace>/<skill>/<wersja-lub-hash>/` |
| Claude Code — marketplace lokalny | katalog źródłowy, rodzeństwo wołającego skilla |
| Claude Code — skill osobisty / projektu | `~/.claude/skills/<skill>/`, `.claude/skills/<skill>/` |

Plugin z marketplace **nie leży obok** innych skilli pod ich nazwami — dlatego
ścieżka zapisana na sztywno trafia w pustkę albo, co gorsze, w starą kopię z innej
instalacji.

**R-1 — wyszukanie.** Przed pierwszym odczytem zasobu danego skilla w sesji, gdy host
ma powłokę:

```bash
lm_resolve() {  # $1 = nazwa skilla; $2 = katalog wołającego skilla (opcjonalnie)
  T=$(printf '\t')
  for d in /mnt/skills/*/"$1" /mnt/skills/*/*:"$1" \
           "$HOME"/.claude/plugins/cache/*/"$1"/* \
           "$HOME"/.claude/skills/"$1" ./.claude/skills/"$1" \
           ${2:+"$2/../$1"}; do
    [ -f "$d/SKILL.md" ] || continue
    v=$(sed -n 's/^version: *"\{0,1\}\([0-9][0-9.]*\).*/\1/p' "$d/SKILL.md" | head -n 1)
    p=$(cd "$d" && pwd -P)
    case "$p" in *:"$1"|*/.claude/plugins/cache/*) w=1 ;; *) w=0 ;; esac
    printf '%s\t%s\t%s\n' "${v:-0}" "$w" "$p"
  done | sort -u | sort -t "$T" -k1,1Vr -k2,2nr | grep . || { echo "BRAK: $1" >&2; return 1; }
}
lm_resolve shared                 # przykład; drugi argument: katalog wołającego skilla
```

Wynik: `wersja  plugin(1/0)  katalog`, posortowany od najlepszej kopii. Bez powłoki —
wylistuj narzędziem odczytu katalogi z tabeli wyżej i odczytaj `version:` z każdego
znalezionego `SKILL.md`.

**R-2 — wybór.** Używasz **pierwszej** pozycji: najwyższa `version:` (porównanie
segmentami, `3.84` > `3.9`); przy równych wersjach kopia z pluginu przed kopią
wgraną. Jedna kopia na skill przez całą sesję — **zakaz łączenia plików z dwóch
kopii** (mieszanie wersji to cicha niespójność bramek).

**R-3 — duplikat.** Więcej niż jedna pozycja z **różnymi** wersjami →
`⚠️ DUPLIKAT SKILLA: <skill> <v1> (<katalog>) i <v2> (<katalog>) — użyto <v>` w śladzie
i jedno zdanie dla użytkownika na sesję: starą instalację należy usunąć. Kopie o tej
samej wersji odnotuj w śladzie bez ostrzeżenia.

**R-4 — mapa sesji.** Zapamiętaj `<skill> → katalog` i rozwiązuj przez nią każdy adres
logiczny (`<katalog>/X`). Brak jakiejkolwiek kopii → **FAIL-CLOSED** (§1) z nazwą
skilla i listą sprawdzonych lokalizacji.

**R-5 — skill wołany bez routera.** Zanim wykona pierwszy `view shared/...`, stosuje
R-1…R-4 do `shared`. Router robi to w PATH-SELFTEST i wypisuje wynik w KROKU 3A.

## 1B. KLUCZE JURYSDYKCJI `JUR:`

Odwołanie `view JUR:<klucz>` (np. `JUR:terminy-procesowe`) wskazuje treść prawa krajowego,
nie plik. Klucz wybiera prawo według **jurysdykcji aktywnej**, a tę ustala użytkownik.

**Która jurysdykcja jest aktywna** (pierwsza spełniona):

1. aplikacja: kraj z ustawienia „Jurysdykcja”; pytanie o inny kraj → powiedz, że trzeba go przełączyć;
2. czat: kraj wskazany przez użytkownika w tej rozmowie („prawo Rwandy”, „przełącz na Polskę”);
3. kraj wynikający jednoznacznie ze sprawy (sąd, organ, akt); przy wątpliwości zapytaj;
4. w pozostałych przypadkach Polska.

Zmiana działa od następnego odczytu, na wszystkie klucze naraz. Przy zmianie odrzuć moduły, terminy, kwoty
i sygnatury odczytane dla poprzedniego kraju.

| Jurysdykcja | Manifest kluczy |
|---|---|
| Polska (PL) | `prawo-polskie-v2/JURYSDYKCJA.md` |
| Rwanda (RW) | `prawo-rwandyjskie/JURYSDYKCJA.md` (katalog `jurysdykcje/rwanda/`) |
| kolejny kraj | manifest `JURYSDYKCJA.md` fasady w `jurysdykcje/<kraj>/` |

Rozwiązanie: otwórz manifest aktywnej jurysdykcji, znajdź wiersz klucza i wczytaj moduł z kolumny
„Moduł” (adresem logicznym jak w §1). Aplikacja Lex Machina robi to sama (`read_legal_resource`
z `path=JUR:<klucz>`). Klucz bez wiersza albo brak modułu → `⛔ TRYB ZDEGRADOWANY — klucz
jurysdykcji nierozwiązany`; nie zastępuj go pamięcią modelu **ani modułem innego kraju**. Kraj bez pakietu:
prawo tylko z odczytu źródeł urzędowych tego kraju (`prawny-router-v3`, UP-5).
Sprawa dotyczy dwóch krajów → dwa osobne odczyty i dwie oznaczone części odpowiedzi, bez mieszania przepisów.

**Moduł dziedzinowy innego kraju.** Ścieżka `dr-NN-…/modules/…` w skillu wykonawczym to przykład polski. Przy innej
jurysdykcji czytaj dziedzinę o tym samym numerze z jej pakietu (`dr-03` → `rw-03`), moduł według jej ROUTING-MAP;
brak odpowiednika → napisz „nie dotyczy”. Aplikacja podstawia dziedzinę sama i podaje `counterpartOf`.

## 2. Operacje semantyczne

Nazwy odziedziczone z wcześniejszych runtime są semantyką, nie wymaganiem API:

- `view` → świeży odczyt wskazanego zasobu;
- `web_search` → bieżące wyszukanie zewnętrzne;
- `web_fetch` → otwarcie i odczyt konkretnego źródła;
- `show_widget` → natywny interaktywny widok, jeżeli host go obsługuje;
- `create_file` → natywne utworzenie artefaktu/pliku;
- `present_files` → udostępnienie użytkownikowi utworzonego artefaktu;
- shell/Python/konwertery → użyj tylko, gdy host faktycznie udostępnia równoważne
  narzędzie. Nigdy nie deklaruj wykonania narzędzia, którego nie użyto.

`HOST_CAPABILITY[document_generation]` oznacza natywną funkcję generowania DOCX/PDF
lub równoważnego artefaktu. Brak takiej funkcji nie znosi bramek jakości.

## 3. Prawo i źródła

- `PRAWO-HARDGATE`, `PRAWO-HARDGATE-ORZECZENIA`, `TEMPORAL-LAW-CHECK`,
  `LEGAL-QUALITY-GATE` i powiązane bramki zachowują pełną moc.
- Artykułu, §, Dz.U., kwoty/terminu ustawowego, sygnatury ani statusu aktu nie
  wolno podawać z pamięci, jeżeli istniejąca instrukcja wymaga świeżej weryfikacji.
- Gdy host nie ma dostępu do wymaganej weryfikacji, zastosuj status przewidziany
  przez bramkę i poinformuj użytkownika; nie udawaj wykonania fetch/search.
- **Zdarzenie weryfikacji** (log dla `tools/walidator_cytowan.py`): `query_context` niesie
  numer jednostki i skrót aktu tak jak w piśmie, nie tylko ELI/URL.
  `{"tool": "isap_tekst", "url": "https://api.sejm.gov.pl/eli/acts/DU/2026/795/text.pdf", "query_context": "art. 415 k.c."}`
  Bez skrótu walidator odrzuca poprawnie zweryfikowany przepis (fałszywy FAIL); sam rozpoznaje
  tylko ELI aktów bazowych kodeksów, nie ELI tekstu jednolitego.

## 4. Pliki użytkownika

- Legacy `/mnt/user-data/...` oznacza rzeczywisty plik/artefakt użytkownika w bieżącym
  hoście. Użyj natywnego mechanizmu plików; literalny katalog nie jest wymagany.
- Obowiązek „ponownego odczytu” oznacza rzeczywiste ponowne otwarcie źródła,
  a nie odtworzenie go z pamięci kontekstu.

## 5. Prywatność i zewnętrzne API

- Statyczne widgety/skrypty Lex Machina **nie wysyłają danych bezpośrednio do
  Anthropic, OpenAI ani innego dostawcy AI**.
- Tryb wymagający wysłania treści do zewnętrznego dostawcy może zostać wykonany
  tylko przez hosta i po jawnej decyzji użytkownika dotyczącej konkretnej operacji,
  z uwzględnieniem dostawcy, zakresu danych i retencji.
- Akta sprawy, tajemnica zawodowa i dane osobowe nie mogą zostać wysłane do
  zewnętrznej usługi tylko dlatego, że historyczny widget zawierał endpoint API.
- Domyślny fallback anonimizacji: lokalny/deterministyczny, bez transmisji danych.
- Kontrola: `python3 shared/tools/check_widget_no_ai_egress.py` (kod 1 = endpoint
  dostawcy AI w `*.html`/`*.js`/`*.jsx`/`*.mjs`).

## 6. UI i artefakty

- Brak widgetu/JSX/HTML nie może obniżyć jakości merytorycznej. Zwróć równoważny
  raport strukturalny.
- Brak generatora DOCX/PDF: poinformuj o ograniczeniu; nie pomijaj walidacji końcowej.

## 7. Zasada zgodności

Jeżeli istniejąca instrukcja jest zrozumiała i wykonalna w bieżącym hoście,
wykonaj ją bez kosmetycznego przepisywania. Ten adapter działa tylko na granicy
runtime i ma zapobiegać zależności od jednego dostawcy lub konkretnego filesystemu.
