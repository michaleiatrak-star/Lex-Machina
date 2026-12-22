# MCP-INTEGRACJA.md
## Deterministyczna warstwa weryfikacji — uzupełnienie JUR:weryfikacja-przepisow-kanon (nie zamiennik)

status: production-ready (wymaga podłączenia connectorów przez developera)
wprowadzono: 2026-07-13 (jako osobny skill `mcp-zrodla-prawa-v1`)
skonsolidowano do `shared/`: 2026-07-13f (patrz AUDIT-JOURNAL, powód: uniknięcie
duplikowania wzorca "protokół + narzędzia" już reprezentowanego przez
JUR:weryfikacja-przepisow-kanon i shared/tools/ — ten protokół nie jest samodzielnym skillem
wywoływanym intencją użytkownika, tylko modułem ładowanym przez router, dokładnie
jak JUR:weryfikacja-przepisow-kanon)
wywoływane przez: prawny-router-v3 (required_modules), potencjalnie każdy DR-skill
narzędzia: shared/tools/test_mcp_protocol.py, shared/tools/connector_health_check.py

---

## ⛔ ZASADA NADRZĘDNA — MCP UZUPEŁNIA, NIE ZASTĘPUJE HARD GATE

> HARD GATE (`JUR:weryfikacja-przepisow-kanon`) pozostaje aktywny bez wyjątku, niezależnie od
> tego, czy serwer MCP jest podłączony. Ten moduł dodaje **dodatkową, twardszą warstwę**
> przed HARD GATE — nie zwalnia z niej. Jeśli developer kiedykolwiek rozważy usunięcie
> HARD GATE "bo MCP już weryfikuje" — to błąd architektoniczny: MCP-connectory mogą być
> niedostępne, nieaktualne względem najnowszej nowelizacji, albo nie obejmować danej
> dziedziny (np. KIO, TK). System musi działać poprawnie i bezpiecznie także przy MCP=0.

## Cel

Router (`prawny-router-v3`) i wszystkie DR-skille dziś weryfikują przepisy i orzeczenia
wyłącznie przez `web_search`/`web_fetch` sterowane instrukcją tekstową (HARD GATE).
To działa, ale zależy w 100% od tego, czy model *zdecyduje się* wykonać fetch zgodnie
z instrukcją. Konkurencja (MateMatic: 5 serwerów MCP do SAOS/CBOSA/Sejm ELI/KRS/EUR-Lex;
Patron) ma to uziemione **programowo** — model nie może "zapomnieć" wykonać wywołania,
bo bez wyniku narzędzia nie ma z czego zbudować odpowiedzi.

Ten moduł wprowadza protokół: **jeśli serwer MCP dla danego typu zapytania jest
podłączony i dostępny w tej rozmowie → użyj go PRZED web_search. Jeśli nie jest
dostępny → HARD GATE działa jak dotychczas (web_search/web_fetch), z jawnym
oznaczeniem, że weryfikacja była promptowa, a nie deterministyczna.**

---

## KROK 1 — Wykrycie dostępnych narzędzi MCP

Na początku obsługi każdej sprawy (po FAZIE routingu w prawny-router-v3, przed
KROKIEM 1-detekcja), **wypisz faktyczną listę narzędzi dostępnych w tej rozmowie**
i sprawdź, czy któreś pochodzi z serwera MCP.

⛔ **POPRAWKA 2026-09-27h — poprzednia reguła NIE MOGŁA ZADZIAŁAĆ.** Kazała szukać
narzędzi „nazwanych wg wzorca z `KONEKTORY-REKOMENDOWANE.md` (np. `isap_lookup`,
`saos_search`, `cbosa_search`, `krs_lookup`, `eurlex_lookup`)". Zmierzone:

- (a) tych nazw **nie ma w `KONEKTORY-REKOMENDOWANE.md`** — odesłanie prowadziło do
  konwencji, której ten plik nigdy nie zawierał (jego tabela operuje kategoriami
  funkcjonalnymi, nie nazwami narzędzi);
- (b) nazwa `isap_lookup` **istnieje** — to `registerTool("isap_lookup", …)`
  w `prawo-polskie-v2/mcp-servers/` (`isap-eli-example`). ⚠️ Korekta wobec wydania 3.87,
  które twierdziło, że „narzędzia MCP nie nazywają się w ten sposób" — twierdzenie
  było za szerokie i niezmierzone wobec własnych serwerów tego repozytorium;
- (c) **czego brakowało i co jest faktyczną przyczyną awarii wykrywania:** w hoście
  narzędzie serwera nie nazywa się `isap_lookup`, lecz `mcp__<serwer>__isap_lookup`.
  Szukanie samej nazwy własnej nie trafi, choćby nazwa była poprawna.

Skutek, gdyby tego nie wykryto: tryb MCP-FIRST nie włączyłby się nawet przy poprawnie
zainstalowanym konektorze, a system trwale pracowałby w FALLBACK-HARDGATE, nie
wiedząc o tym (bramka samoraportująca — rodzina F-119).

**Reguła wykrywania — po KSZTAŁCIE nazwy, nie po zgadywanej nazwie własnej:**

```
Narzędzie pochodzi z MCP, gdy jego nazwa ma postać:
    mcp__<nazwa-serwera>__<nazwa-narzędzia>
Przykłady zmierzone w środowisku: mcp__memory__memory_list,
    mcp__mcp-isap__search_acts
⛔ NIE zgaduj nazw narzędzi. Wypisz te, które SĄ, i dopasuj po ZDOLNOŚCI
   (co narzędzie robi wg swojego opisu), nie po nazwie własnej.
```

**⭐ Narzędzia Lex Machina (`prawo-polskie-v2/mcp-servers/`, od shared 3.94) — dopasowanie po
SUFIKSIE nazwy.** Prefiks zależy od hosta — zmierzone/udokumentowane:
Claude Code + plugin: `mcp__plugin_prawo-polskie-v2_lex-<serwer>__<narzędzie>` (dokumentacja
plugins-reference); instalator (`--scal-desktop`, `claude mcp add`): `mcp__lex-<serwer>__<narzędzie>`;
rozszerzenie Claude Desktop (`lex-machina.mcpb`, jeden serwer `lex-machina`): prefiks hosta + nazwa
narzędzia. **Rozpoznawaj narzędzie, gdy nazwa KOŃCZY SIĘ nazwą z tabeli** (po `__` albo w całości).

| Narzędzie (sufiks) | Zdolność | Krok HARDGATE | Status → decyzja |
|---|---|---|---|
| `oznaczenie_sprawdz` (`oznaczenie`, opcjonalnie `na_dzien`, `powiazane`) | jedno wejście dla oznaczenia: przepis ze skrótem aktu (41 skrótów, ELI sprawdzone) albo z publikatorem → `isap_tekst`; ELI / Dz.U. / M.P. → `isap_lookup`; sygnatura SN / SP / NSA-WSA / TK / KIO → właściwy konektor; C-/T-, ECLI, CELEX → `eurlex_*`; skarga ETPCz; interpretacja KIS; decyzja UODO; KRS; NIP | punkt wejścia przed konkretnym narzędziem | `wynik` = odpowiedź konektora bez zmian (statusy jak wyżej); `powiazane` → `saos_przepis` / `saos_cytator` / `kio_kontrola_sadowa`; AMBIGUOUS = nie oznaczenie albo nieznany skrót aktu (podaj publikator) |
| `isap_lookup` (`eli`: DU/RRRR/PPP) | akt Dz.U./M.P. po ELI; status; **aktualny t.j.** | ŹRÓDŁO-0 (`JUR:weryfikacja-przepisow-kanon`) | FOUND+`obowiazuje` → MCP-VERIFIED metryki; `tekst_jednolity_nieaktualny` → powołuj `result.aktualny_tekst_jednolity` |
| `isap_tekst` (`eli`, `artykul` / `szukaj`, opcjonalnie `na_dzien` RRRR-MM-DD) | **obowiązujące brzmienie** artykułu z PDF aktualnego t.j. (automatyczne przejście z pozycji pierwotnej), na dziś albo na `na_dzien`; pkt 2 obwieszczenia („t.j. nie obejmuje”); akty zmieniające ogłoszone po t.j. | ŹRÓDŁO-0 — TREŚĆ przepisu | `wersja_tekstu` = `tekst_jednolity` + brak `zmiany_po_tj` + `confidence: deterministic` → brzmienie do cytowania dosłownie; `tekst_ogloszony` → brzmienie z dnia ogłoszenia, nie stan obecny; `brzmienia_przyszle` → podaj datę i treść zmiany, `tresc` to brzmienie na dzień; `confidence: partial` (`nierozstrzygniete`, `strony_bez_tekstu`) → ⛔ nie podawaj jednego brzmienia: pokaż wszystkie z odnośnikami albo sprawdź PDF; OUT_OF_SCOPE + `jeszcze_nie_obowiazuje` → jednostka nie obowiązuje (data w `wchodzi_w_zycie`); OUT_OF_SCOPE przy `na_dzien` sprzed stanu prawnego t.j. → wywołaj z ELI t.j. obowiązującego w tym dniu; numer z literą w indeksie (`131^1a`, `131¹ᵃ`) to INNA jednostka niż `131` — brak trafienia nie upoważnia do podania art. 131; indeksy górne jako `Art. N[k]`; `artykuly` (do 8 przepisów aktu) → `wyniki[]` z własnym statusem, wspólne pola w `akt`; `reguly_zastosowania` → przepisy przejściowe nowel o tej jednostce (stosowanie do zdarzeń, np. wstecz) — zawsze w odpowiedzi; `okres_obowiazywania` (`od` albo `co_najmniej_od`, `do_wylacznie`, `pewny`); `zmiany_obowiazujace` → `tresc` z t.j. NIEAKTUALNA, cytuj `tekst_nadany`; `brzmienie_z_noweli` przy OUT_OF_SCOPE → jednostka dodana z późniejszą datą; `odeslania` → pierwsze zdanie przepisów tego aktu, do których odsyła tekst; `historia: true` (`historia_strona`) → `historia.zmiany` (nowele zmieniające ten przepis, z datą wejścia w życie) i `historia.okresy`; brzmienie z okresu czytaj z `na_dzien`; `dalej_strona` = starsze nowele niesprawdzone |
| `isap_lookup` (`query`: tytuł) | identyfikacja aktu po tytule | ŹRÓDŁO-1 (zamiast web_search) | AMBIGUOUS → wybierz kandydata po tytule i statusie, potem `eli` |
| `saos_search` (`sygnatura`) | istnienie sygnatury: SP (bieżąco), SN do 2016, TK do 2015, KIO do 2018 | `JUR:weryfikacja-orzeczen-kanon` KROK 0 (SAOS) | kontrakt SYGNATURY; NSA/WSA oraz SN/TK/KIO spoza zasięgu → OUT_OF_SCOPE (nie „zmyślona”) |
| `saos_cytator` (`sygnatura`) | późniejsze orzeczenia cytujące (fraza w cudzysłowie, pełne treści) + sygnały odstąpienia w TYM SAMYM zdaniu, z kierunkiem (cytowane orzeczenie jako przedmiot vs aktor odstąpienia) | ocena aktualności linii orzeczniczej | KANDYDACI; próba 27t: 6/6 trafień z sygnałem prawdziwych; ⚠️ SN po 2016 i TK po 2015 niewidoczne — brak sygnału nie wyklucza zmiany linii |
| `saos_przepis` (`akt`: publikacja pierwotna np. 1997/553, `przepis`: 190a § 1) | orzeczenia powołujące przepis, od najnowszych; pełny tekst sprawdzony (`przepis_w_tresci`: pelne / sam_artykul / brak) z fragmentem | orzecznictwo do przepisu (wzór Leksio get_provision_materials) | KANDYDAT; powołanie nie mówi, jak sąd przepis wyłożył; bez NSA/WSA |
| `saos_pobierz` (`id` z `saos_search`; `sekcja`, `akapity`, `szukaj`) | treść orzeczenia SAOS; sąd powszechny: wyrok i osobne uzasadnienie (REASONS, ten sam sąd, wydział i sygnatura) w jednym odczycie, lista `dokumenty` | odczyt orzeczenia SP, gdy portal sądu blokuje | KANDYDAT; `saos_search` po sygnaturze daje FOUND z `uzasadnienie_osobne` zamiast AMBIGUOUS dla pary wyrok+uzasadnienie |
| `cbosa_sprawdz_sygnature` | istnienie sygnatury NSA/WSA (exact-match, fail-closed) | KROK 0A pkt 1 (MCP-FIRST) | FOUND = snapshot 🟨 bez awansu; OUT_OF_SCOPE → KROK 0A pkt 2 |
| `cbosa_szukaj`, `cbosa_pobierz` (`sekcja`, `akapity`, `szukaj`) | research NSA/WSA, treść orzeczenia albo jej wybór (frazy z sąsiednimi akapitami, `luka_przed`); `zakres_rozstrzygniecia` | research, nie weryfikacja | KANDYDAT; tezę sądu cytuj z `sekcja: wlasne_rozwazania` (po jawnej granicy „Sąd zważył”); `relacja_innej_instancji`, `argumenty_stron`, `bez_granicy` ≠ stanowisko sądu orzekającego; `zakres_rozstrzygniecia.granice` → nie powołuj orzeczenia na kwestię poza granicami rozpoznania |
| `eureka_sprawdz_sygnature` | istnienie i AKTUALNOŚĆ interpretacji podatkowej | weryfikacja interpretacji | FOUND+`uchylony` → nie powołuj jako aktualnego stanowiska |
| `eureka_szukaj`, `eureka_pobierz` | research interpretacji, treść | research | KANDYDAT ze statusem |
| `eurlex_tsue` (sygnatura C-/T-/F-, ECLI, CELEX, fraza) | orzeczenia TSUE: wyrok + opinia RG/postanowienia, tytuł PL, strony | powołanie orzecznictwa TSUE | FOUND = identyfikacja sprawy; treść: `eurlex_tekst(celex)` — spis z numerami punktów i sentencja; `punkty: "48-60"` lub `szukaj` cytuje urzędowe punkty (nie łącz przez `luka_przed`; pytania prejudycjalne, argumenty stron i opinia RG ≠ stanowisko TSUE) |
| `eurlex_lookup` (CELEX) | akt UE: status obowiązywania, data końca | ŹRÓDŁO-0 dla prawa UE | FOUND+`uchylony` → nie powołuj jako obowiązującego |
| `krs_lookup` | podmiot w KRS — rejestr P **i S** (fundacje, stowarzyszenia) | KROK 0D / PODMIOT-GATE | NOT_FOUND dopiero po P i S |
| `krs_reprezentacja` | organ, sposób reprezentacji, skład (z zawieszeniem), prokurenci, organ nadzoru, stan rejestru | umocowanie osób podpisujących | nazwiska zamaskowane przez rejestr — tożsamość osoby potwierdza odpis/dokument; wnioski w toku niewidoczne |
| `nbp_kurs_waluty` | kurs średni tabeli A | przeliczenia walutowe | `przesuniecie_dni` > 0 → podstawę tabeli ustal z przepisu |
| `uodo_sprawdz_sygnature` | istnienie decyzji Prezesa UODO (post-check — wyszukiwarka prefiksowa) i AKTUALNA prawomocność | weryfikacja decyzji UODO (RODO) | `prawomocnosc` ≠ „prawomocna” → nie powołuj jako utrwalonego stanowiska; prawomocność z metryki, nie z daty ogłoszenia |
| `uodo_szukaj`, `uodo_pobierz` | research decyzji UODO (filtr prawomocności, daty), treść | research RODO | KANDYDAT z prawomocnością |
| `wl_sprawdz_nip` | biała lista VAT: status (Czynny / Zwolniony / Niezarejestrowany), rachunki, `dowod_sprawdzenia.requestId` | PODMIOT-GATE; weryfikacja kontrahenta | NIP spoza wykazu → NOT_FOUND **z** requestId (dowód sprawdzenia negatywnego); `ma_rachunki_wirtualne` → rachunek tylko przez `wl_sprawdz_rachunek` |
| `wl_sprawdz_rachunek` | czy rachunek jest przypisany do NIP na dzień | weryfikacja rachunku przed płatnością | TAK → FOUND, NIE → NOT_FOUND; requestId do akt; NIP/NRB walidowane lokalnie (mod 11 / mod 97) |
| `sudop_szukaj_pomocy` / `sudop_odbierz_wynik` | pomoc publiczna / de minimis | analiza pomocy | ERROR/`PENDING` ≠ brak pomocy |
| `ceidg_szukaj_firmy` | JDG w CEIDG (wymaga klucza) | PODMIOT-GATE | bez klucza ERROR = kanał niedostępny |
| `sn_sprawdz_sygnature`, `sn_szukaj`, `sn_pobierz` (`sekcja`, `akapity`, `szukaj`) | orzeczenia SN z API repozytorium SN (zapasowo sn.pl): karta orzeczenia, research, treść; `zakres_rozstrzygniecia` | `JUR:weryfikacja-orzeczen-kanon` KROK 0 (SN) | FOUND = karta sn.pl; blokada ochrony (captcha) → ERROR, nie NOT_FOUND (`sn_sesja_status`); teza SN tylko z `wlasne_rozwazania` (od „Sąd Najwyższy zważył”), nie z relacji sądu niższej instancji ani zarzutów skargi |
| `zrodlo_okno_otworz`, `zrodlo_okno_odczytaj` (konektor `sn`) | urzędowa strona `gov.pl` / `sn.pl` w oknie przeglądarki użytkownika, tekst i linki po weryfikacji człowieka | `shared/DOSTEP-MASZYNOWY-API.md` §0A (RPO, Rzecznik Finansowy, UOKiK) | tylko po zgodzie użytkownika; `PENDING` = weryfikacja trwa, nie brak danych; sprawdź sygnaturę i datę na stronie |
| `sp_sprawdz_sygnature` (`sygnatura`, `sad`: miasto.so / miasto.sr / miasto.sa) | sądy powszechne w Portalu Orzeczeń (urzędowym), stały link | KROK 0 dla SR/SO/SA (przed SAOS) | FOUND = orzeczenie urzędowe; sygnatura powtarza się w różnych sądach → podaj `sad`; awaria portalu → SAOS z linkiem urzędowym |
| `sp_szukaj`, `sp_pobierz` | research SR/SO/SA po treści, treść orzeczenia | research | KANDYDAT |
| `tk_sprawdz_sygnature`, `tk_pobierz` | orzeczenie TK (K, P, SK, U, Kp) z IPO i OTK ZU, bez SAOS | weryfikacja orzeczeń TK (`dr-01`) | FOUND + `tk_pobierz` → treść; brak trafienia → OUT_OF_SCOPE z linkami urzędowymi, nie „nie istnieje” |
| `kio_szukaj`, `kio_sprawdz_sygnature`, `kio_pobierz` | orzeczenia KIO i sądów zamówień (wyszukiwarka UZP): metryka, przepisy Pzp, treść | weryfikacja i research KIO (`dr-07`) | materiał orzeczniczy R2A, nie źródło prawa; Pzp przez ELI |
| `kio_kontrola_sadowa` | czy wyrok KIO był zaskarżony i jak rozstrzygnął sąd zamówień (SO, SA, SN) | aktualność orzeczenia KIO | brak trafienia nie dowodzi braku skargi ani prawomocności |
| `etpcz_szukaj`, `etpcz_pobierz` | orzeczenia ETPCz w bazie MS (tłumaczenia PL, numer skargi) | prawa człowieka (`dr-14`) | KANDYDAT; wersja wiążąca: HUDOC (EN/FR) |
| `umowy_szukaj`, `umowy_pobierz` | Centralny Rejestr Umów JSFP (od 1.07.2026): strony, przedmiot, wartość, aneksy | finanse publiczne, zamówienia (`dr-06`, `dr-07`, `dr-08`) | wartość bez waluty i netto/brutto; strony po NIP/REGON |
| `dzu_szukaj`, `dzu_akt` | dzienniki urzędowe województw: uchwały, zarządzenia, data ogłoszenia | prawo miejscowe (`dr-08`) | vacatio legis od ogłoszenia; status aktu z metryki |
| `bzp_szukaj` | ogłoszenia BZP (e-Zamówienia, od 2021) | zamówienia (`dr-07`) | ogłoszenie ≠ umowa; umowę sprawdzaj w `umowy_*` |
| `zus_szukaj`, `zus_pobierz` | pisemne interpretacje ZUS z BIP: sygnatura (dokładna), kategoria, daty, fraza w krótkim opisie; decyzja-skan jako obrazy stron | składki i podleganie (`dr-04`) | interpretacja wiąże organ wobec wnioskodawcy (art. 35 Prawa przedsiębiorców), nie jest orzeczeniem; fraza nie przeszukuje treści decyzji → pełny tekst: aplikacja `BAZA` `bases=[ZUS]` albo Leksio |
| `knf_szukaj`, `knf_pobierz` | stanowiska, komunikaty, wytyczne KNF/UKNF, wykazy kar; treść artykułu i PDF | rynek finansowy (`dr-06`, `dr-15`, `analizator-umow-v1`) | praktyka nadzorcza, nie źródło prawa; wyszukiwarka w pełnym zakresie dat (domyślny zakres strony KNF to ostatni rok) |
| `uokik_klauzule` | rejestr klauzul niedozwolonych (eksport CSV, cały rejestr): numer, sygnatura, fraza, branża, uwagi | klauzule konsumenckie (`dr-02`, `dr-15`, `analizator-umow-v1`) | czytaj `uwagi` (zmiana w II instancji/kasacji); strony zanonimizowane; decyzje Prezesa UOKiK tylko w aplikacji albo Leksio (zapora serwisu) |

Konektory obce (`mcp-isap`, `mcp-nsa`, `legal-cite-pl`, …) — dopasowanie po zdolności jak wyżej;
nazwy z tabeli mają pierwszeństwo, bo ich zachowanie jest zmierzone (`test_na_zywo.mjs`, walidator
schematu).

**Zmierzone 2026-09-27g/h — serwery ELI/ISAP** (`@matematicsolutions/mcp-isap` 1.3.0,
protokół MCP 2024-11-05, `initialize` + `tools/list` + `tools/call` wykonane
realnie, źródło danych: api.sejm.gov.pl/eli — ten sam publikator, co RZĄD 1):

| Narzędzie | Wymagane argumenty | Zdolność |
|---|---|---|
| `search_acts` | — (np. `title`, `limit`) | wyszukanie aktu po tytule; zwraca ELI, pozycję Dz.U., typ, status, daty |
| `get_act` | `eli` (np. `DU/2018/1000`) | metryka aktu po identyfikatorze ELI |
| `get_act_text` | `eli` | tekst aktu stronami po 5000 znaków |

**Serwer własny repozytorium** (`prawo-polskie-v2/mcp-servers/isap-eli-example/`,
zmierzony 2026-09-27h): jedno narzędzie `isap_lookup` (arg `query`), zwraca schemat
FOUND / NOT_FOUND / AMBIGUOUS / ERROR wg `SCHEMAT-ODPOWIEDZI-MCP.md` (wzorzec cienkiej warstwy
normalizującej dla dewelopera: `shared/tools/przyklad-adapter-normalizujacy.md` — ilustracja, nie serwer). W hoście:
`mcp__<nazwa-serwera-z-konfiguracji>__isap_lookup`.

⚠️ Tabela jest **przykładem zmierzonym**, nie kontraktem: inny serwer ELI wystawi
inne nazwy. Reguła obowiązująca to dopasowanie po zdolności, tabela służy do
rozpoznania tego konkretnego serwera.

- Znaleziono ≥1 pasujący konektor → tryb **MCP-FIRST** dla tej dziedziny zapytania.
- Nie znaleziono żadnego → tryb **FALLBACK-HARDGATE** (obecny stan systemu, bez zmian).

Nie proponuj instalacji tych connectorów przez `suggest_connectors` przy każdej sprawie —
to infrastruktura developerska, konfigurowana raz przy wdrożeniu portalu, nie wybór
użytkownika końcowego per rozmowa.

## Narzędzia i źródła aplikacji Lex Machina (2026-12-08)

W aplikacji narzędzia mają nazwy bez prefiksu `mcp__` (wywołuje je runtime aplikacji, a nie host MCP).
Poza aplikacją ich nie ma: wtedy użyj konektora z tabeli wyżej albo HARD GATE. Nie zgaduj nazw:
wypisz dostępne narzędzia i dopasuj je według tej tabeli.

| Narzędzie aplikacji | Do czego | Skille |
|---|---|---|
| `verify_legal_reference` | przepis na dzień zdarzenia (ELI, nowele po t.j.) | wszystkie DR, `analizator-przepisow-v2`, pisma |
| `verify_case_reference`, `verify_case_quote`, `verify_case_proposition` | sygnatura, cytat i teza orzeczenia u źródła | `orzeczenia-sadowe-v2`, `pisma-procesowe-v3`, `weryfikator-orzeczen` |
| `search_case_law` (`source`: `SN`, `SAOS`, `CBOSA`, `BAZA`) | research orzeczeń; `BAZA` = pobrane w całości bazy urzędowe (tabela niżej), trafienia z kartą urzędową, treść przez `read_case_law_text` | `orzeczenia-sadowe-v2`, `dr-16` i skille z tabeli niżej |
| `search_case_law_library`, `read_case_law_text` | lokalna baza orzeczeń użytkownika (paczki, kopie z okna sn.pl) | `orzeczenia-sadowe-v2`, `analiza-sadowa-v6` |
| `check_case_law_currency` | czy przepisy stosowane w orzeczeniu mają dziś tę samą treść | `orzeczenia-sadowe-v2` (`references/AKTUALNOSC-ORZECZEN.md`) |
| `verify_interpretation` | interpretacja indywidualna KIS (EUREKA): istnienie i aktualność | `dr-06` |
| `court_for_address` | sąd właściwy miejscowo dla adresu z akt (bez ujawniania adresu) | `dr-12`, `pisma-proste-v2`, `pisma-procesowe-v3` |
| `read_national_legislation` | prawo innego państwa (ELI krajowe) | `dr-14`, `prawny-router-v3` (jurysdykcja ≠ PL) |
| `list_federated_legal_sources`, `search_federated_legal_sources`, `get_federated_legal_document`, `call_federated_legal_source`, `federated_legal_coverage` | konektory aplikacji (te same serwery co w tabeli wyżej: isap, sn, sp, tk, kio, etpcz, cbosa, eureka, uodo, krs, wl, ceidg, nbp, sudop, umowy) i stan ich pokrycia | wszystkie; `federated_legal_coverage` przy pustym wyniku |
| `fetch_auxiliary_legal_source`, `assess_legal_source` | dokument z domeny organu (UOKiK, KNF, PIP, URE, UKE, RPO, MF, ZUS) jako źródło pomocnicze | `dr-15`, `dr-04`, `dr-06`, `dr-10`, `dr-11` |
| `search_case_files`, `read_case_file`, `list_case_files` | akta sprawy w aplikacji | `analiza-sadowa-v6`, `analizator-dowodow-v3`, `chronologia-sprawy-v1` |
| `search_core_law`, `read_core_law_article`, `list_core_law_acts` | lokalny korpus podstawowych kodeksów (bez sieci) | wszystkie; brzmienie potwierdź `verify_legal_reference` |
| `independent_review` | niezależna recenzja projektu pisma | `pisma-procesowe-v3` (W3.7) |

**`search_case_law` `source=BAZA`, parametr `bases`** — źródła, które ma tylko aplikacja (poza nią: domena organu
przez `web_fetch`, z oznaczeniem weryfikacji promptowej). Dla decyzji organów `BAZA` to jedyna droga w aplikacji.

| `bases` | Zawartość | Skille |
|---|---|---|
| `SP` | Portal Orzeczeń sądów powszechnych | `orzeczenia-sadowe-v2`, `dr-02`, `dr-03`, `dr-04` |
| `CBOSA`, `SN`, `TK`, `KIO` | NSA/WSA (🟨 bez awansu), SN, TK, KIO | `orzeczenia-sadowe-v2`, `dr-05`, `dr-01` (TK), `dr-07` (KIO) |
| `EUREKA` | interpretacje podatkowe KIS | `dr-06` |
| `ZUS` | pisemne interpretacje ZUS (składki) | `dr-04` |
| `UODO` | decyzje Prezesa UODO | `dr-11` |
| `UOKIK` | rejestr klauzul niedozwolonych, decyzje Prezesa UOKiK | `dr-02`, `analizator-umow-v1`, `dr-15` |
| `KNF` | listy kar i stanowiska KNF/UKNF | `dr-15`, `dr-06` |
| `RF` | stanowiska Rzecznika Finansowego | `dr-02`, `dr-15` |
| `URE` | decyzje i stanowiska Prezesa URE | `dr-09` |
| `UKE`, `KRRIT` | decyzje i stanowiska UKE, KRRiT | `dr-11` |
| `RPO` | wystąpienia i stanowiska RPO | `dr-01`, `dr-14` |
| `RIO` | uchwały regionalnych izb obrachunkowych i ich krajowej rady | `dr-08`, `dr-06` |
| `DZU` | prawo miejscowe i rozstrzygnięcia nadzorcze z 16 dzienników urzędowych | `dr-08` |
| `WSD`, `OSD`, `NIL` | sądy dyscyplinarne adwokatury, radców prawnych, izb lekarskich | `dr-12`, `dr-10` (NIL) |
| `SEJM` | druki sejmowe (projekt, uzasadnienie) | `analizator-przepisow-v2`, `dr-01` |

Status: decyzje i stanowiska organów (UOKiK, KNF, RF, URE, UKE, KRRiT, RPO, RIO) to stanowisko organu, nie prawo
powszechnie obowiązujące; orzeczenia sądów dyscyplinarnych wiążą w sprawie, nie ogólnie.

Rodzaje źródeł w aplikacji (mapa runtime `SOURCES_BY_KIND`): SN → `sn`; sądy powszechne → `sp`, potem SAOS;
NSA/WSA → `cbosa` (snapshot 🟨 bez awansu, brak trafień = OUT_OF_SCOPE); TK → `tk`; KIO → `kio`; TSUE → `eurlex`;
ETPCz → `etpcz`; interpretacje KIS → `eureka`; ZUS → `search_case_law` `BAZA` + `bases=[ZUS]` (we wtyczce: `zus_*`);
KNF → `BAZA` `bases=[KNF]` (we wtyczce: `knf_*`); UOKiK → `BAZA` `bases=[UOKIK]` (we wtyczce: `uokik_klauzule`, bez decyzji);
RF, URE, UKE, KRRiT, RPO, RIO → najpierw `BAZA` z właściwym `bases`, potem dokument z domeny organu
(`fetch_auxiliary_legal_source`); PIP i organy spoza listy → tylko domena organu.

## KROK 2 — Zapytanie do MCP zamiast/przed web_search

Gdy tryb MCP-FIRST aktywny, dla każdego powołania (akt prawny, artykuł, sygnatura
orzeczenia):

1. Wywołaj odpowiedni konektor MCP z jak najbardziej precyzyjnym zapytaniem
   (numer aktu jeśli znany, nazwa ustawy, sygnatura sądu).
2. Sklasyfikuj wynik:
   - **FOUND / potwierdzone, z numerem Dz.U. i statusem obowiązywania** → oznacz
     ✅ [MCP-VERIFIED: <źródło>, <data odpowiedzi>] i użyj tego wyniku.
   - **NOT_FOUND** → nie zgaduj. Przejdź do KROK 3 (fallback HARD GATE) — może to
     akt spoza zakresu danego connectora, nie dowód nieistnienia.
   - **AMBIGUOUS** (kilka trafień) → przejdź do KROK 3, doprecyzuj przez web_search.
3. **Nigdy nie łącz wyniku MCP z pamięcią modelu** — jeśli MCP zwraca częściowy
   wynik (np. sam numer bez treści artykułu), treść merytoryczna nadal wymaga
   HARD GATE (web_fetch pełnego tekstu), MCP daje tylko identyfikację/status aktu.

## KROK 3 — Fallback do HARD GATE (bez zmian względem obecnego stanu)

Jeśli MCP niedostępne, zwróciło NOT_FOUND/AMBIGUOUS, lub przekroczyło rozsądny czas
odpowiedzi → standardowa procedura z `JUR:weryfikacja-przepisow-kanon`.

**Wyjątek wykonawczy NSA/WSA — zanim użyjesz ogólnego web_search:** jeżeli sprawa
routuje do CBOSA, uruchom `JUR:sygnatury-repertoria` V-SYG-0.7 DIRECT-CBOSA
(`POST /cbo/search` → kompletna paginacja → `/doc/{ID}` → exact-match),
zgodnie z `shared/DOSTEP-MASZYNOWY-API.md`. Implementacja parsera:
implementacja referencyjna opisana w `shared/CBOSA-ADAPTER.md`. Dopiero jeśli direct CBOSA
jest niedostępna w bieżącym runtime → V-SYG-0.5 RETRIEVAL/SNAPSHOT z obowiązkowym
POST-CHECK HOSTA, exact-match i jawnym `access_mode/content_scope`.

To jest ważne: brak connectora MCP **nie może obniżać systemu z deterministycznego
HTML do luźnego wyszukiwania webowego**, jeśli źródło urzędowe ma odtwarzalny
formularz server-side.

Oznaczenie ⚠️ [NIEWERYFIKOWANE] stosuj dopiero, gdy odpowiedni HARD GATE / kanał
urzędowy także zawiedzie. Nie ma stanu "system nie odpowiada" z powodu braku MCP.

## KROK 4 — Rozbieżność źródeł

Jeśli w tej samej sprawie MCP i web_search dały **różne** odpowiedzi na to samo
pytanie (np. różny aktualny t.j.) → to sytuacja o wyższym priorytecie niż zwykłe
[NIEWERYFIKOWANE]. Oznacz ⛔ [SPRZECZNOŚĆ ŹRÓDEŁ: MCP=<X> vs web=<Y>], zatrzymaj
generowanie treści opartej na tym powołaniu, poinformuj użytkownika wprost i —
jeśli dotyczy mapy centralnej — zgłoś to jako flagę do `audyt-systemu-v4/
references/WARN-OTWARTE.md` przy najbliższej sesji audytowej.

---

## Integracja z prawny-router-v3

Router ładuje ten plik jako `required_modules` **opcjonalnie** — tzn. `view` tego
pliku jest tani (sam protokół), a faktyczne wywołanie narzędzia MCP następuje
tylko, gdy narzędzie jest realnie dostępne (patrz KROK 1). To nie zwiększa
kosztu tokenowego rozmów, w których developer nie podłączył żadnego connectora
— w takim wypadku KROK 1 kończy się natychmiast konkluzją FALLBACK-HARDGATE
i reszta tego pliku nie wpływa na dalszy przebieg.

## Co NIE jest częścią tego modułu

- Kod źródłowy serwerów MCP (ISAP/SAOS/CBOSA) — to osobne projekty infrastrukturalne
  po stronie developera/portalu. **Wyjątek:** Lex Machina utrzymuje własny
  deterministyczny fallback HTML dla CBOSA w `orzeczenia-sadowe-v2`; nie jest
  to serwer MCP ani osobna baza, lecz adapter do urzędowego źródła RZĘDU 2A.
  Patrz `KONEKTORY-REKOMENDOWANE.md` po projekty OSS i priorytet kanałów.
- Gwarancja dostępności zewnętrznych API rządowych — to poza kontrolą silnika.
