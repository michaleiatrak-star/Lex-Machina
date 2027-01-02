# SKRYPTY-RĘCZNE — rejestr skryptów poza pełnym przebiegiem

> **Plik:** `audyt-systemu-v4/references/SKRYPTY-RECZNE.md`
> **Wersja:** 1.0 (2026-09-10c) — utworzony przy zamykaniu flagi O-4.
> **Czyta go:** `scripts/test_pokrycie_orkiestratora.py` (T23). Format jest
> kontraktem maszynowym — patrz sekcja „Format".

---

## PO CO ISTNIEJE (O-4)

Rejestracja skryptu w polu `scripts:` **nie gwarantuje, że ktokolwiek go
uruchamia**. Zmierzone 2026-09-01: trzy skrypty żyły poza pełnym przebiegiem —
`test_f108_trade.py` i `mock_eli_server_test.py` były **ZEPSUTE od dni**,
a awaria była niewidoczna, bo nic ich nie wywoływało. Wpięto je wtedy ręcznie
i nic nie pilnowało, żeby następny dodany test też został wpięty.

⛔ Przegląd wzrokowy listy nie zamyka tej luki — to dokładnie ten rodzaj
kontroli, który przepuścił F-147.

Ten plik zamienia „skrypt jest poza przebiegiem" z **milczącego stanu** na
**deklarację z uzasadnieniem**. Nie ma trzeciej możliwości: skrypt albo jest
wywoływany przez orkiestrator, albo stoi tutaj z powodem. Brak w obu miejscach
= FAIL testu T23.

---

## Format (kontrakt dla T23)

Jeden skrypt = jedna linia w tabeli poniżej. Nazwa pliku w backtickach,
w pierwszej kolumnie. Kolumna „Powód" nie może być pusta.

| Skrypt | Powód wyłączenia z pełnego przebiegu | Kto i kiedy uruchamia |
|---|---|---|
| `test_header_snapshot.py` | **T4 — test z natury ręczny.** Porównuje nagłówki z migawką zatwierdzoną przez człowieka; automatyczne „zaliczenie" oznaczałoby przyjęcie bieżącego stanu za wzorzec, czyli zniesienie testu. | Sesja audytowa przed wydaniem, wynik wpisywany do dziennika. |
| `check_archiwa_repo.py --archiwa <katalog wydań>` | **Po każdym pakowaniu poza repozytorium** (sesja z katalogiem `outputs/`): T34 na paczkach sesji — bajtowa zgodność ZIP ↔ drzewo; rozjazd = drzewo zmieniło się po wydaniu (AUDYT-2026-09-17p). Zastąpił T33 (`check_wydanie.py`, ta sama kontrola). | Po `zip`; przed zgłoszeniem wydania jako zakończonego. |
| `check_podmiana_aktu.py` | **T31 — wymaga sieci (API ELI).** Wynik zależy od dostępności ELI, nie tylko od repozytorium; kandydaci wymagają oceny (nazwa potoczna → wpis do `ALIASY-NAZW-AKTOW.md` po odczycie tytułu, podmiana → korekta numeru). Dodany 2026-09-16d. | Koniec sesji zmieniającej ROUTING-MAP lub MAPA-AKTOW; razem z T15. |
| `check_widmowe_pokrycie.py` | **T5 — wynik to lista kandydatów, nie błędów.** Wiersze meta (rejestracja current-state, moduły przekrojowe) wychodzą zawsze; rozstrzygnięcie wymaga odczytu modułu i numeru w ELI. Dodany 2026-09-16b. | Koniec sesji zmieniającej ROUTING-MAP lub moduły; `--selftest` przed użyciem. |
| `weryfikator_sygnatur.py` | **V-SYG-0 — narzędzie wykonawcze, nie test regresyjny.** Wymaga sieci (kanały maszynowe orzecznictwa); wynik zależy od dostępności portali, nie od repozytorium. Zarejestrowany 2026-09-16 (F-189, T22). | Sesja z weryfikacją sygnatur; `prawo-polskie-v2/krajowe/shared/SYGNATURY.md`. |
| `check_uchylone.py` | **Wymaga sieci (t.j. z ELI: `text.html`, a gdy go nie ma — PDF) i oceny wyniku.** UCHYLONY, NIEISTNIEJACY, NIEISTNIEJACA_JEDNOSTKA (kontrola istnienia tylko z HTML i przy jednoznacznym akcie); trafienia to kandydaci — 2026-11-13 DR-02: 3 kandydatury na 102 pliki, 1 prawdziwa (KC art. 172 § 3). Dodany 2026-11-13. | Konwersja modułu DR (obowiązkowo dla zmienionych plików) oraz przegląd kwartalny całości. |
| `check_nowelizacje.py` | **Wymaga sieci (API ELI) i oceny wyniku.** Nowelizacje po t.j. nieodnotowane w nagłówku modułu DR, znaczniki `[OD …]` po dacie wejścia, brak znacznika przy zmianie z datą przyszłą, nowszy t.j.; liczenie nowelizacji z `check_wyjatek_gate_eli.py` (unia F-155). Dodany 2026-11-13 (METODYKA-MODULY-DR W-2, W-5, W-6). | Codziennie w `tj-eli-codziennie.yml` (podgląd w otwartych PR); obowiązkowo dla plików zmienianych przy konwersji modułu DR. |
| `kontrola_odwrotna.py` | **Wymaga ŻYWEGO API ELI.** Od aktów ogłoszonych w ostatnich 120 dniach (metadane i tekst) do modułów DR: `ODWROTNA_BRAK`. | Codziennie w workflow `tj-eli-codziennie.yml`; ręcznie po pracy nad modułami (METODYKA W-2). |
| `wejscia_ue.py --zapisz` | **Wymaga sieci (Cellar) i oceny wyniku.** Zmiany i uchylenia aktów UE powołanych w skillach, z datami (W-11). Dodany 2027-01-02. | Codziennie (`tj-eli-codziennie.yml`); ręcznie po wprowadzeniu aktu UE. |
| `wejscia_w_zycie.py --zapisz` | **Wymaga sieci (API ELI) i oceny wyniku.** Każda nowa ustawa i rozporządzenie: daty wejścia w życie wszystkich jednostek, brak omówienia w modułach, kwoty ogłaszane okresowo (W-11). Dodany 2027-01-02. | Codziennie (`tj-eli-codziennie.yml`); ręcznie po wprowadzeniu aktu. |
| `check_procedowane.py` | **Wymaga sieci (API Sejmu i ELI) i oceny wyniku.** Projekty ustaw w toku i uchwalone zmieniające akty z KATALOG-TJ; zmiany od daty ostatniej aktualizacji systemu (`STAN-AKTUALIZACJI.json`). Dodany 2026-11-15. | Codziennie w `tj-eli-codziennie.yml` (`--zapisz`); `--zatwierdz` po wprowadzeniu zmian do modułów i map. |
| `check_status_podstaw.py` | **T27 — wymaga ŻYWEGO API ELI** (338 numerów na przebieg) oraz **ludzkiego przeglądu wyniku**. Raportuje „DO PRZEGLĄDU", nie FAIL, bo heurystyka tego badania dwukrotnie zawyżyła wynik; automatyczne traktowanie listy jako błędów powielałoby fałszywe alarmy. Tryb `--offline` z cache pozwala powtórzyć przebieg bez sieci. | Sesja audytowa przed wydaniem oraz po każdej większej edycji podstaw prawnych. |
| `check_wyjatek_gate_eli.py` | **Wymaga ŻYWEGO API ELI.** W przebiegu bez sieci dawałby FAIL środowiskowy nieodróżnialny od merytorycznego — ta sama klasa problemu co O-5. | Sesja audytowa z potwierdzonym dostępem do `api.sejm.gov.pl`. |
| `check_nowelizacje_po_tj.py` | **Wymaga ŻYWEGO API ELI.** Jw. | Jw., zwykle razem z generacją nowej mapy Dz.U. |
| `check_domeny_allowlist.py` | **Wymaga sieci** — sprawdza osiągalność domen z listy dozwolonej. Wynik zmienia się niezależnie od repozytorium, więc w przebiegu strukturalnym byłby szumem. | Sesja audytowa, przy podejrzeniu regresji dostępu (por. F-171). |
| `check_checksums.py` | **T21 — uruchamiany OSOBNO, po przeliczeniu sum.** W pełnym przebiegu przed przeliczeniem zawsze zgłaszałby rozjazd dla właśnie edytowanych plików. Wpięty jako osobny krok w `.github/workflows/f138-structural-audit.yml` (od 2026-12-23; wcześniej krok nie działał i 10 skilli miało nieaktualne sumy). | CI (osobny krok) oraz `dostarcz_skill.sh` przed wydaniem. |
| `check_frontmatter_yaml.py` | **Nadzbiór T14/T22 uruchamiany diagnostycznie.** Kontrola parsowalności frontmatteru jest wykonywana wewnątrz T14 i T22; ten skrypt służy do szczegółowej diagnozy po ich FAIL. ⚠️ Kandydat do wpięcia — patrz „Do rozstrzygnięcia" niżej. | Sesja audytowa po FAIL T14/T22. |
| `check_rejestracja_modulow.py` | **Poprzednik T1/T22**, zachowany do porównań historycznych przy analizie starych wpisów dziennika. ⚠️ Kandydat do usunięcia z rejestru, nie do wpięcia. | Rzadko, przy pracy z archiwalnymi wpisami. |

---

## Do rozstrzygnięcia w kolejnej sesji audytowej

⚠️ `check_frontmatter_yaml.py` — po F-179, gdzie awaria parsowalności
frontmatteru wystąpiła po raz **trzeci** w historii systemu (3.37, 3.38 i przy
edycji 2026-09-10), jego wpięcie do pełnego przebiegu wygląda na uzasadnione.
Warunek: sprawdzić, czy nie dubluje kontroli już wykonywanych przez T14/T22 —
duplikat testu jest gorszy niż jego brak, bo mnoży sygnał bez mnożenia pokrycia.

⚠️ `check_rejestracja_modulow.py` — jeśli T1 i T22 pokrywają jego zakres
w całości, właściwym ruchem jest **usunięcie z rejestru `scripts:`**, a nie
trzymanie go tutaj. Skrypt, którego nikt nie uruchamia i który niczego nie
pokrywa, jest długiem, nie zasobem.

---

## Czego ten plik NIE zapewnia

⛔ Nie mówi, że skrypty ręczne **zostały** uruchomione — tylko dlaczego nie ma
ich w automacie. Odnotowanie faktycznego przebiegu należy do
`AUDIT-JOURNAL.md`, jak dotąd.

⛔ Nie sprawdza, czy skrypt działa. Skrypt może stać tutaj z dobrym powodem
i być zepsuty od miesięcy — dokładnie tak jak `test_f108_trade.py` przed
2026-09-01. T23 pilnuje kompletności deklaracji, nie sprawności kodu.
