# Serwery MCP Lex Machina — `prawo-polskie-v2/mcp-servers/`

Od audyt 6.143 / shared 3.93 (AUDYT-2026-09-27m). Serwery leżą **rozpakowane**, bo host
uruchamia serwer z pliku na dysku, nie z archiwum.

## Instalacja

| Gdzie | Jak |
|---|---|
| **Claude Desktop — zalecane** | rozszerzenie `lex-machina.mcpb`: Ustawienia → Rozszerzenia → zainstaluj z pliku. Node.js jest wbudowany w Desktop — nie instalujesz nic więcej. Budowa: `python zbuduj_pakiet.py --mcpb` → `dist/lex-machina.mcpb` (poza repozytorium: artefakt wydania) |
| Claude Code + plugin `prawo-polskie-v2` | nic — `../.mcp.json` startuje 13 serwerów `lex-*` z `${CLAUDE_PLUGIN_ROOT}` |
| Claude Desktop bez rozszerzenia / Claude Code bez pluginu / sieć z proxy HTTPS | `python instaluj_serwery_mcp.py [--scal-desktop]` (przepisuje `NODE_EXTRA_CA_CERTS`/proxy, których `.mcp.json` pluginu nie przekaże) |
| claude.ai w przeglądarce | nie dotyczy — serwery stdio tam nie działają; potrzebny serwer pod HTTPS (F-8) |

## Zawartość

| Co | Po co |
|---|---|
| `dist/lex-mcp.mjs` | wszystkie serwery w jednym pliku z wbudowanymi zależnościami; `node dist/lex-mcp.mjs <serwer>` albo `wszystkie` (jeden serwer z wszystkimi narzędziami — tryb rozszerzenia) |
| `dist/NOTICE-THIRD-PARTY.txt` | noty licencyjne 8 wbudowanych pakietów (MIT, BSD-3-Clause, ISC) — wymagane przy rozpowszechnianiu |
| `mcpb-manifest.json` | manifest rozszerzenia Claude Desktop (MCPB 0.3; walidowany `mcpb validate`) |
| `zbuduj_pakiet.py` | przebudowa `dist/`; `--sprawdz` = CI wykrywa nieaktualny `dist/`; `--mcpb` = rozszerzenie |
| `instaluj_serwery_mcp.py` | konfiguracja hosta; `--diagnoza` (czy ta maszyna ma Claude Desktop), `--scal-desktop`, `--mcpb KATALOG` (rozszerzenie bez sieci), `--sprawdz` (CI). Uruchamiany z pozycji 14 menu audytu (FAZA 0E) |
| `LICENSE` | GPL-3.0 repozytorium — dołączana do rozszerzenia `.mcpb` |
| `*-example/` | źródła i testy offline `test_normalizacja.mjs` (na prawdziwych odpowiedziach API) |
| `package.json`, `package-lock.json` | WSPÓLNE zależności wszystkich serwerów (od 27s; dawniej 10 identycznych kopii) — `npm ci` raz, w tym katalogu |
| `test_protokol.mjs` | protokół MCP wszystkich serwerów naraz (od 27s; dawniej 10 kopii `test_protokol_mcp.mjs`) |
| `test_poprawnosci.mjs` | test PRAWDZIWOŚCI treści (od 2026-10-01): każda odpowiedź porównana z niezależnym odczytem źródła (surowe API, pełny tekst, SPARQL, `pdftotext` dla PDF ISAP) + budżet czasu na zawieszonym źródle; `CEIDG_API_KEY` tylko w zmiennej środowiskowej |
| `wspolne/budzet.mjs` | wspólny budżet czasu wywołania narzędzia (domyślnie 50 s, `LEX_BUDZET_MS`) — zawieszone źródło daje ERROR serwera zamiast `-32001 Request timed out` klienta (60 s); HTTP 429/503 ponawiane po `Retry-After` (sekundy albo data HTTP, najwyżej 30 s, w budżecie); adnotacje MCP `readOnlyHint` (zapis sesji SN: nie) |
| `test_na_zywo.mjs` | test TREŚCI na żywym API (29 przypadków; `LEX_POMIN="SAOS|CBOSA"` pomija niedostępne kanały); wymaga `npm ci` w tym katalogu |

Serwery: `isap`, `saos`, `sn`, `kio` (orzeczenia KIO i sądów zamówień — wyszukiwarka UZP), `krs`, `nbp`, `eurlex`, `eureka`, `sudop`, `cbosa`, `uodo`, `wl` (biała lista VAT), `ceidg` (tylko z `CEIDG_API_KEY`), `umowy` (Centralny Rejestr Umów JSFP), `dzu` (dzienniki urzędowe 16 województw: `dzu_szukaj`, `dzu_akt` — prawo miejscowe, powiązania z rejestru dziennika, treść z PDF; hosty jak w aplikacji, `VOIVODESHIP_JOURNALS`), `bzp` (`bzp_szukaj` — ogłoszenia BZP z e-Zamówień od 2021; API filtruje przedmiot, CPV, zamawiającego i województwo, ignoruje NIP i numer strony, zwraca najwyżej 100 ogłoszeń — kolejne okna przez przesunięcie daty), `zus` (`zus_szukaj`, `zus_pobierz` — interpretacje ZUS z BIP; decyzje są skanami, oddawane jako obrazy stron), `knf` (`knf_szukaj`, `knf_pobierz` — KNF/UKNF w pełnym zakresie dat), `uokik` (`uokik_klauzule` — rejestr klauzul z eksportu CSV; decyzji Prezesa UOKiK brak: zapora serwisu), `oznaczenie`.

⚠️ `cbosa`: port 1:1 parsera `orzeczenia-sadowe-v2/tools/cbosa_parser.py` (równoważność:
`cbosa-example/test_normalizacja.mjs`, 25 przypadków generowanych z Pythona + paginacja). Warstwa
HTTP (sesja, cookies, przekierowania) NIEZMIERZONA na żywo — z sandboxa Claude brama wyjściowa
zwraca 503 (F-213). Pierwsze uruchomienie `test_na_zywo.mjs` u siebie rozstrzyga.

⚠️ `sn` (konektor 1.7.0): `sn-example/sn-mcp-server.js` + `sn-example/sn-captcha-auto.mjs` +
`sn-example/przegladarka-systemowa.mjs`. Narzędzia: `sn_sprawdz_sygnature`, `sn_szukaj`, `sn_pobierz` oraz obsługa
blokady sn.pl (Incapsula): `sn_sesja_status` (bez wartości ciasteczek; stan okna weryfikacji), `sn_sesja_ustaw`
(wklejony nagłówek Cookie), `sn_captcha_auto` — **bez płatnych usług**: widoczne okno przeglądarki użytkownika
(Edge/Chrome/Chromium przez DevTools, tymczasowy profil, port tylko na 127.0.0.1), w którym użytkownik przechodzi
weryfikację; sesja (ciasteczka sn.pl + rzeczywisty User-Agent przeglądarki) zapisuje się sama, okno się zamyka.
Wywołanie MCP wraca od razu: `PENDING`, stan w `sn_sesja_status`. Bez zależności — działa z rozszerzenia Claude
Desktop. Mac bez Chrome/Edge (Safari nie ma DevTools): `sn_sesja_ustaw`. Z zainstalowanym Playwrightem
(`npm i playwright && npx playwright install chromium`, nie jest wbudowany w `dist/`) najpierw próba bez okna, a gdy
nie ma przeglądarki systemowej — okno Playwrighta.
Sukces potwierdza sonda snproxy z wnętrza strony (odpowiedź JSON), nie sama obecność ciasteczek — Incapsula
ustawia `incap_ses`/`visid_incap` już na stronie blokady (pomiar 2026-10-06: HTTP 403 + oba ciasteczka).
Sesja: `SN_SESSION_FILE` albo domyślnie `~/.lex-machina/sn-session.json` (poza katalogiem pluginu, prawa 0600)
lub `SN_COOKIE`. Zmienne: `SN_PRZEGLADARKA` (ścieżka przeglądarki), `SN_CAPTCHA_AUTO=1` (automat przy każdej
blokadzie), `SN_CAPTCHA_HEADLESS=0` (bez próby Playwrighta bez okna), `SN_CAPTCHA_RECZNIE=0` (bez okna, np. serwer
bez ekranu), `SN_CAPTCHA_TIMEOUT_MS`, `SN_CAPTCHA_RECZNIE_MS`.
Gdy blokada trwa: `SN_WERYFIKACJA_WYMAGANA`, opcjonalnie SAOS jako RZĄD 3 z jawnym oznaczeniem — nigdy oficjalne
FOUND z SAOS. Endpoint snproxy: `/pl/index.php` (1.4.0; dawniej `/index.php`) — NIEZMIERZONY: z sandboxa Claude
oba warianty dają 403 Incapsula, a Playwright z sandboxa nie przechodzi wyzwania w 40 s (adres serwerowy).
Pole `endpoint` w wyniku `sn_captcha_auto` pokazuje, która ścieżka odpowiedziała JSON-em u Ciebie.

## Źródła blokujące zapytania automatyczne — mechanizmy i znane błędy (porównanie 2026-12-03)

Okno weryfikacji i plik `LEX_BROWSER_SESSIONS_FILE` daje tylko aplikacja Lex Machina. W Claude desktop i Claude Code ich nie ma: komunikat blokady mówi to wprost, a ELI działa przez `eli.gov.pl` (#180).

| Źródło | Objaw | U nas | Inne konektory (GitHub) |
|---|---|---|---|
| sn.pl (Imperva/Incapsula) | 403 + strona weryfikacji, ciasteczka `incap_ses` już na stronie blokady | okno przeglądarki użytkownika (`sn_captcha_auto`), sesja z UA; sukces = JSON z snproxy, nie ciasteczka; w aplikacji raz pobrany tekst SN jest weryfikowany z kopii bez sn.pl | brak obsługi blokady (matematicsolutions: `forbidden`, przegląd człowieka) |
| orzeczenia.nsa.gov.pl (CBOSA) | blokada IP / 503, zrywanie połączeń seriami, obca strona 200 bez licznika | odstęp 1,5 s, limit dzienny, ponowienie zerwanych, `cbosa_diagnoza`; strona bez licznika = ERROR, doc_id 404/410 = OUT_OF_SCOPE | mcp-nsa: te same kody; wydanie wstrzymane przy blokadzie IP |
| orzeczenia.ms.gov.pl (SP) | 503, strona z kodem z obrazka zamiast pustej listy | strona z kodem ≠ pusty rok; sesja z okna aplikacji (`LEX_BROWSER_SESSIONS_FILE`) | Orzeczenia-MS: tylko przez SAOS (portal pomijany) |
| api.sejm.gov.pl (ELI, F5) | „The requested URL was rejected” z HTTP 200 zamiast JSON/PDF | to samo zapytanie do `eli.gov.pl/api/acts` (ten sam JSON i pliki), w wyniku pole `zrodlo_zastepcze`; oba odmawiają = jawny błąd, nigdy treść aktu (#180); `isap_diagnoza` mówi, który host odmawia i czy to F5 (blokada IP/odcisku klienta), awaria źródła czy sieć użytkownika | numikel 2.1.0: zła nagłówka `Accept` wywoływała zaporę (u nas nie występuje) |
| saos.org.pl | „Przerwa techniczna” HTML z 200 (godziny) | ERROR bez ponawiania w pętli | mcp-saos: `upstream_maintenance`, retryable=false |

Znane błędy pomiaru w sandboksie Claude (nie u użytkownika): `fetch` w Node przez proxy sandboksa dostaje 503 po 15 s w ok. 40% zapytań do ELI (curl nie) — test `test_poprawnosci.mjs` ISAP przekracza wtedy budżet; SN/SP/CBOSA z sandboksa zawsze zablokowane.

⛔ Po każdej zmianie w `*-example/*.js`: `python zbuduj_pakiet.py`, inaczej CI zgłosi nieaktualny `dist/`.

<!-- dawniej nbp-example/README.md -->
> ⛔ **STAN 2026-09-27j (AUDYT-2026-09-27j, shared 3.90):** NBP 1.1.0 — w dni bez publikacji (weekend, święto, przed ok. 12:00) zwraca ostatnią tabelę przed datą z jawnym `przesuniecie_dni` i `uwaga`; wcześniej NOT_FOUND, także bez podanej daty.

Testy: `test_normalizacja.mjs` (offline, na prawdziwych odpowiedziach z `fixtures/`), `../test_protokol.mjs` (tylko protokół MCP — nie sprawdza treści), `../test_na_zywo.mjs` (treść na żywym API; jedyny test, który wykrywa błędy treści).

---

## nbp-example — referencyjny serwer MCP dla NBP Web API

### Status uczciwie
✅ Protokół MCP zweryfikowany realnym klientem.
✅ Normalizacja: 2/2 przypadki (FOUND, NOT_FOUND — brak notowania w dniu wolnym, nie ERROR).
✅ Kształt API jest najbardziej ugruntowany w tej sesji — oficjalna, publiczna, jednoznaczna dokumentacja (`api.nbp.pl/en.html`).

⚠️ **Nie zweryfikowane:** samo żywe wywołanie (środowisko nie ma dostępu do `api.nbp.pl`).

### Instalacja
```bash
cd shared/tools/mcp-servers/nbp-example
npm install
node test_normalizacja.mjs
node ../test_protokol.mjs
```

### Podłączenie
```json
{"mcpServers": {"nbp": {"command": "node", "args": ["/pełna/ścieżka/nbp-mcp-server.js"]}}}
```

### Zastosowanie prawne
Przeliczanie kwot w walutach obcych wg kursu z konkretnego dnia — sprawy cywilne/gospodarcze z elementem zagranicznym, odsetki, odszkodowania.

<!-- dawniej sudop-example/README.md -->
> ⛔ **STAN 2026-09-27j (AUDYT-2026-09-27j, shared 3.90):** SUDOP 1.1.0 — API asynchroniczne: `sudop_szukaj_pomocy` zleca i czeka ≤50 s, potem zwraca ERROR/`PENDING` z `kolejka_id`; `sudop_odbierz_wynik` odbiera. ⚠️ Wyniku końcowego nie zaobserwowano w pomiarze (kolejka >30 min bez odpowiedzi) — kształt JSON wyniku NIEZWERYFIKOWANY.

Testy: `test_normalizacja.mjs` (offline, na prawdziwych odpowiedziach z `fixtures/`), `../test_protokol.mjs` (tylko protokół MCP — nie sprawdza treści), `../test_na_zywo.mjs` (treść na żywym API; jedyny test, który wykrywa błędy treści).

---

## sudop-example — referencyjny serwer MCP dla API SUDOP (UOKiK)

### Status uczciwie
✅ Protokół MCP zweryfikowany realnym klientem.
✅ Normalizacja: 3/3 przypadki (NOT_FOUND, FOUND, AMBIGUOUS — wiele przypadków pomocy dla tego samego NIP).
✅ API publicznie potwierdzone, bez rejestracji, limit 8 zapytań/s (dokumentacja: `api-sudop.uokik.gov.pl:9443/devportal/apis`).

⚠️ **Nie zweryfikowane:** żywe wywołanie (brak dostępu do `saos.org.pl`/`uokik.gov.pl` z tego środowiska); dokładne nazwy pól JSON oparte na dokumentacji tekstowej, nie na specyfikacji Swagger (nie udało się pobrać pliku `.json` z portalu deweloperskiego z tego środowiska).

### Instalacja
```bash
cd shared/tools/mcp-servers/sudop-example
npm install
node test_normalizacja.mjs
node ../test_protokol.mjs
```

### Podłączenie
```json
{"mcpServers": {"sudop": {"command": "node", "args": ["/pełna/ścieżka/sudop-mcp-server.js"]}}}
```

### Zastosowanie prawne
Weryfikacja pomocy publicznej/de minimis otrzymanej przez podmiot — sprawy o zwrot pomocy, zamówienia publiczne, kontrole UOKiK.

<!-- dawniej isap-eli-example/README.md -->
> ✅ **STAN 2026-09-27j:** treść zmierzona na żywym API (`../test_na_zywo.mjs`) — bez zmian w kodzie.

Testy: `test_normalizacja.mjs` (offline, na prawdziwych odpowiedziach z `fixtures.json`), `../test_protokol.mjs` (tylko protokół MCP — nie sprawdza treści), `../test_na_zywo.mjs` (treść na żywym API; jedyny test, który wykrywa błędy treści).

---

## isap-eli-example — referencyjny serwer MCP dla Sejm ELI API

### Status uczciwie

✅ **Zweryfikowane w tej sesji, realnym testem:**
- Serwer poprawnie implementuje protokół MCP (stdio) — prawdziwy klient MCP
  (`@modelcontextprotocol/sdk` Client) połączył się, wykonał handshake,
  zobaczył narzędzie `isap_lookup` przez `tools/list`, wywołał je przez
  `tools/call` i poprawnie odebrał odpowiedź. Patrz `../test_protokol.mjs`.
- Funkcja normalizująca odpowiedź (`normalizujOdpowiedzELI`) do schematu
  FOUND/NOT_FOUND/AMBIGUOUS/ERROR z `shared/SCHEMAT-ODPOWIEDZI-MCP.md —
  3/3 przypadków testowych PASS. Patrz `test_normalizacja.mjs`.
- Obsługa błędu sieciowego jest łagodna (zwraca `ERROR` w ustrukturyzowanej
  odpowiedzi), nie powoduje awarii serwera — zweryfikowane właśnie przez brak
  dostępu do `api.sejm.gov.pl` w środowisku, w którym to pisano.

⚠️ **NIE zweryfikowane — wymaga developera:**
- Rzeczywisty kształt odpowiedzi JSON z `api.sejm.gov.pl/eli/acts/DU/search`
  (nazwy pól, struktura, paginacja). Ten serwer zakłada pola
  `year/pos/publisher/title/status/announcementDate/ELI` w `items[]` — do
  potwierdzenia lub korekty przy pierwszym uruchomieniu z realnym dostępem
  sieciowym do `api.sejm.gov.pl`.
- Dokładny endpoint wyszukiwania (`?title=...`) — do zweryfikowania względem
  aktualnej dokumentacji Sejm ELI API.
- Zachowanie przy dużych zbiorach wyników / paginacji.

### Dlaczego to istnieje mimo zasady "integruj, nie buduj od zera"

`shared/KONEKTORY-REKOMENDOWANE.md` rekomenduje podłączenie istniejących,
utrzymywanych projektów OSS zamiast pisania własnych connectorów. Ta zasada
pozostaje słuszna dla środowiska produkcyjnego. Ten plik istnieje, bo
użytkownik zapytał wprost, czy można "wstawić realny connector MCP" — a
żadnego gotowego, zweryfikowanego projektu nie dało się zainstalować i
przetestować z tego sandboksa (brak dostępu do repozytoriów trzecich firm
poza npm/pypi/github, i to głównie na potrzeby zależności, nie gotowych
serwerów MCP dla polskich baz prawnych). Napisano więc minimalny, ale
**realnie działający** serwer referencyjny — nie jako zamiennik rekomendacji
z KONEKTORY-REKOMENDOWANE.md, tylko jako konkretny punkt startowy, gdyby
developer wolał zacząć od czegoś działającego niż od zera.

### Instalacja i uruchomienie

```bash
cd shared/tools/mcp-servers/isap-eli-example
npm install
node test_normalizacja.mjs      # test bez sieci — powinien przejść zawsze
node ../test_protokol.mjs      # test protokołu MCP — przejdzie, ale
                                 # isap_lookup zwróci ERROR bez dostępu do
                                 # api.sejm.gov.pl (tak jak w tym środowisku)
```

### Podłączenie do Claude Desktop / Claude Code

W `claude_desktop_config.json` (lub analogicznym pliku konfiguracyjnym MCP):
```json
{
  "mcpServers": {
    "isap-eli": {
      "command": "node",
      "args": ["/pełna/ścieżka/do/isap-eli-mcp-server.js"]
    }
  }
}
```
Po podłączeniu, `shared/MCP-INTEGRACJA.md` (KROK 1) wykryje narzędzie
`isap_lookup` jako dostępny connector i router (od wersji 3.16, po naprawie
F-12 — patrz `orzeczenia-sadowe-v2` i `analizator-przepisow-v2`) użyje go
przed `web_search`/`web_fetch`.

### Co dalej

1. Uruchomić w środowisku z dostępem do `api.sejm.gov.pl`, potwierdzić kształt
   odpowiedzi, skorygować `pobierzZEli()`/`normalizujOdpowiedzELI()` jeśli trzeba.
2. Rozważyć analogiczne serwery dla SAOS (orzecznictwo) i CBOSA (choć CBOSA,
   wg dokumentacji `orzeczenia-sadowe-v2`, nie ma publicznego REST API —
   wymagałby web scrapingu, nie prostego wrappera API).
3. Dodać obsługę paginacji i cache'owania (z TTL, zgodnie z zasadami w
   `shared/KONEKTORY-REKOMENDOWANE.md`).
