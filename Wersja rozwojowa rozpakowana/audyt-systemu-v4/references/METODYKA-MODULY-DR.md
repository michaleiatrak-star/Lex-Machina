# METODYKA-MODULY-DR — wdrażanie i utrzymanie modułów DR (wskazanie + kwalifikator)

> **Plik:** `audyt-systemu-v4/references/METODYKA-MODULY-DR.md` · **Od:** 2026-11-13
> Obowiązuje przy każdej konwersji modułu DR na format wskazań, przy każdej jego edycji
> i przy obsłudze zmiany wykrytej przez monitoring. Źródło: wyłącznie ELI (RZĄD 1);
> pamięć modelu nie jest źródłem żadnego kwalifikatora, daty ani numeru.

## Kroki W-1…W-11 (każdy obowiązkowy, kolejność wiążąca)

| Krok | Co | Źródło w ELI | Kontrola |
|---|---|---|---|
| W-1 | **Tekst jednolity**: najnowszy t.j., stan prawny (`legalStatusDate`); kwalifikatory z brzmienia t.j., nie z dotychczasowego modułu | `/eli/acts/DU/R/P` (metadane), `/struct` (struktura, identyfikatory jednostek), `text.html` (brzmienie jednostek z `id`) | `audit_tj_inventory.py` (NEWER_TJ) |
| W-2 | **Nowelizacje po t.j.**: wszystkie akty zmieniające ogłoszone po stanie t.j. (unia: metoda datowa + sekcja API, F-155); każdą odnotuj w nagłówku z zakresem jednostek | `/references` aktu bazowego („Akty zmieniające”) i obwieszczenia | `check_nowelizacje.py` (BRAK_NOWELIZACJI) |
| W-3 | **Jednostki uchylone**: kwalifikator mówi, co obowiązuje po uchyleniu; uchylonej jednostki nie powołuj jako obowiązującej | `text.html` / `/struct` t.j. + treść nowelizacji uchylających | `check_uchylone.py` |
| W-4 | **Przepisy przejściowe i daty wejścia** każdej nowelizacji: przepis o wejściu w życie (z wyjątkami dla jednostek), przepisy przejściowe i intertemporalne — odczyt treści nowelizacji | `text.pdf` / `text.html` nowelizacji (ELI nie oznacza przepisów przejściowych w danych) | ręcznie; wynik w kwalifikatorze („… sprzed RRRR-MM-DD — przepisy dotychczasowe, art. N ust. M”) |
| W-5 | **Zmiany z datą przyszłą**: znacznik `[OD RRRR-MM-DD: RRRR/poz]` przy nagłówku i przy każdej zmienianej jednostce; obok dotychczasowe brzmienie „do RRRR-MM-DD” | data z `/references` („Akty zmieniające”, pole daty wobec tego aktu) zweryfikowana z przepisem końcowym nowelizacji | `check_nowelizacje.py` (BEZ_ZNACZNIKA). Zmiana przyszła **już wliczona do t.j.** (data wobec aktu > dziś, wydanie przed t.j.) też wymaga wpisu w nagłówku: `(…; przyszłe ujęte w t.j.: RRRR/poz [OD RRRR-MM-DD: RRRR/poz] — jednostki)`; brak wpisu = BRAK_ZMIANY_PRZYSZLEJ_W_TJ |
| W-6 | **Wejście zmiany w życie**: gdy data minie — brzmienie po zmianie staje się podstawowym kwalifikatorem z adnotacją „w brzmieniu od RRRR-MM-DD (RRRR/poz)”; dawne brzmienie zostaje jako „do RRRR-MM-DD”, gdy przepisy przejściowe każą je stosować; znacznik `[OD …]` usuwany; dopuszczalna konwersja z wyprzedzeniem (dzień przed wejściem, po sprawdzeniu tekstu nowelizacji w ELI) — „RRRR/poz od DATA” kontrola uznaje za ujęte; moduł metodyczny bez aktu: „**Akt:** brak — moduł metodyczny …” | jw. | `check_nowelizacje.py` (ZMIANA_WESZLA, WESZLA_PO_PRZEGLADZIE) |
| W-7 | **Kontrola mechaniczna i data przeglądu**: każde powołanie istnieje w t.j. i nie jest uchylone; nagłówek „Kwalifikatory sprawdzone z t.j. w ELI RRRR-MM-DD” aktualizowany przy każdym przeglądzie | `/struct` | `check_uchylone.py`, `check_nowelizacje.py` dla zmienionych plików; regresja |
| W-8 | **Migawka stanu prawnego (zasada audytowa)**: po każdej pracy nad modułami dziedziny zamknij stan na datę — `migawka_stanu.py --zamknij --skill dr-XX`; sekcja „Migawka stanu prawnego” w `dr-XX/MAPA-AKTOW.md` (data, t.j. i akty pierwotne z nagłówków, nowelizacje po nich znane w ELI w tym dniu, otwarte pozycje) i wiersz dziedziny w migawce systemu (`prawo-polskie-v2/ROUTING-MAP.md`). Kolejne sprawdzenie bada tylko akty ogłoszone po dacie migawki (`--od-migawki`); znalezisko obsługuj W-1…W-7, potem zamknij migawkę ponownie | `/references` t.j. i aktu bazowego | `migawka_stanu.py --sprawdz` (regresja T52: FAIL, gdy nagłówki modułów i migawka się rozjechały; WARN po 31 dniach i przy otwartych pozycjach) |
| W-9 | **Kontrola treści**: każdy termin, kwota, procent i skutek prawny (nieważność, z mocy prawa…) przy powołaniu porównany z brzmieniem artykułu w t.j. i nowelizacjach; znalezisko czyta się w ELI: błąd → poprawka modułu, fałszywy sygnał → `--potwierdz` (decyzja traci ważność ze zmianą wiersza albo artykułu). Rejestr artykułów i decyzji: `references/KONTROLA-TRESCI.json` | `text.html` / `text.pdf` t.j. | `kontrola_tresci.py --sprawdz-eli --zapisz` (T59r: otwarte = FAIL, moduł zmieniony po kontroli = WARN) |
| W-10 | **Test różnicowy przy zmianie t.j.**: poprzedni t.j. ↔ nowy, ustęp po ustępie; czyta się tylko wiersze modułów powołujące zmienioną jednostkę. Rejestr: `references/ROZNICE-TJ.json` | oba t.j. („Inf. o tekście jednolitym” aktu bazowego) | `roznice_artykulow.py --sprawdz-eli`, po odczycie `--zapisz` (T60: t.j. bez testu = FAIL) |
| W-11 | **Nowy akt: każda data wejścia w życie**: przy dodaniu aktu do skilli moduł podaje datę całości i osobno datę każdej jednostki, która wchodzi kiedy indziej (data dzienna, nie „po 12 miesiącach”; dnia ogłoszenia albo wejścia nie licz — art. 111 § 2 KC). Nowa samodzielna ustawa dostaje omówienie w module; akt albo etap bez znaczenia dla skilli → `--poza-zakresem RRRR/poz[@RRRR-MM-DD] "powód"`. Kwota z obwieszczenia: publikator i okres, którego dotyczy. Rejestr: `references/WEJSCIA-W-ZYCIE.json`; widoki `JUR:kalendarz-wejsc`, `JUR:wartosci-roczne` i stałe zgłoszenie na GitHubie odświeżane codziennie. Prawo UE osobno: każdy akt UE powołany w skillach sprawdzany w Cellar, zmiana zapisana w module z datą (`[OD RRRR-MM-DD: RRRR/nr]`); rejestr `references/WEJSCIA-UE.json`, widok `JUR:kalendarz-wejsc-ue` | przepis końcowy aktu (`text.html` / `text.pdf`), listy roczne DU i MP | `wejscia_w_zycie.py --zapisz` (codziennie), `--sprawdz` (T62r, offline); UE: `wejscia_ue.py --zapisz` (codziennie), `--sprawdz` (T63r, offline) |

## Nagłówek modułu (kontrakt maszynowy)

```
**Akt:** <skrót> — t.j. Dz.U. RRRR poz. N (zm. RRRR/poz — <zakres>; RRRR/poz [OD RRRR-MM-DD: RRRR/poz] — <zakres>).
**Brzmienie:** przed powołaniem pobierz z ELI (RZĄD 1): …
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI RRRR-MM-DD.
```

Bez „t.j. Dz.U. RRRR poz. N” (albo „Tekst jednolity: Dz.U. …”) w 30 pierwszych wierszach moduł jest
niemonitorowalny (`BRAK_NAGLOWKA_TJ`).

## Rejestr zmian w czasie (`JUR:rejestr-zmian-w-czasie`)

`prawo-polskie-v2/krajowe/shared/REJESTR-ZMIAN-W-CZASIE.md`: tabela A (zmiany nadchodzące) generowana
codziennie z ELI i znaczników `[OD …]` — wiersz znika w dniu wejścia w życie; tabela B (przepisy czasowe
z okresem `Od`–`Do`) wpisywana w W-4 — wiersz po terminie usuwa skrypt. Każdy przepis przejściowy
odczytany w W-4 trafia do tabeli B, także gdy moduł opisuje go w kwalifikatorze. Tabela C (odczyt W-4): każda nowelizacja z tabeli A ma
wiersz z datą odczytu i wynikiem (wiersze B albo „brak”) — brak wiersza = `BRAK_W4`.

## Monitoring

Codziennie (`.github/workflows/tj-eli-codziennie.yml`): `check_nowelizacje.py --rejestr … --raport` dla
modułów DR (zmiana rejestru trafia do codziennego PR t.j.) → stałe zgłoszenie „Monitoring
zmian w aktach modułów DR” (`scripts/podglad_inspekcji_pr.py`: osobno nowe od poprzedniego sprawdzenia i nadal otwarte,
wdrożone znikają; zgłoszenia się nie zamyka) i ten sam podgląd w każdym otwartym PR do `main`, z tabelą zmian wchodzących w życie i listą znalezisk (BRAK_NOWELIZACJI, ZMIANA_WESZLA, BEZ_ZNACZNIKA, NOWY_TJ…).
Znalezisko obsługuje się krokami W-2…W-7 dla wskazanych modułów.

Migawka (W-8): codziennie `migawka_stanu.py --od-migawki` — nowy t.j. (`NOWY_TJ_OD_MIGAWKI`), akt zmieniający
ogłoszony po dacie migawki (`NOWELIZACJA_OD_MIGAWKI`) i nowelizacja z migawki, która weszła w życie po jej dacie
(`WESZLA_OD_MIGAWKI`). Akt pierwotny (bez t.j.): otwarte są nowelizacje nieodnotowane w module i ogłoszone po jego
„Stan prawny na dzień” (bez tej daty — od 2023-01-01); akt pierwotny, którego t.j. jest w migawce, to „akt bazowy”.

Kontrola odwrotna: codziennie `kontrola_odwrotna.py` — od aktów ogłoszonych w ostatnich 120 dniach (metadane i tekst
„W ustawie … (Dz. U. …)”) do modułów; łapie nowelizacje, których ELI nie dopisało jeszcze do aktu bazowego (`ODWROTNA_BRAK`).

## Znane granice

- W-9 i W-10 uzupełniają się: różnicowy wykrywa przeterminowanie (pomiar 2026-12-22: 393 z 393 podstawionych
  dawnych wartości, 0 fałszywych na 572 nowych; kontrola treści tych samych 347 z 393), nie widzi błędu obecnego od początku. Żaden nie
  ocenia opisu słownego bez liczby i skutku, wartości bez powołania w pobliżu ani rozporządzeń z samymi §.
- W-10, przegląd początkowy: 2026-12-22 przeczytano wiersze z wartościami, 2026-12-23 pozostałe ok. 580
  (fragment przy powołaniu; pełny kontekst i ELI tylko dla wierszy podejrzanych). Znalezione błędy opisowe
  (np. art. 30 § 4 KP, art. 767 § 4 KPC) leżały często obok powołania, nie w nim — czytaj cały blok.

- ELI nie podaje tekstu skonsolidowanego po t.j., przepisów przejściowych jako danych ani
  wyjątków od daty wejścia dla pojedynczych jednostek — to zawsze W-4 (odczyt nowelizacji).
- Data w „Akty zmieniające” to jedna data na parę akt–nowelizacja; przy wielu terminach wejścia
  rozstrzyga przepis końcowy nowelizacji. Dalsze etapy trafiają do tabeli A rejestru ze znaczników
  `[OD …]` w wierszu aktu.
- Akt pierwotny bez t.j.: `check_nowelizacje` liczy wszystkie jego nowelizacje z ELI. Nagłówek wymienia je
  w „(zm.: …)” albo zbiorczo „(N zmian; ELI RRRR-MM-DD)”; N musi zgadzać się z ELI na tę datę, a zmiany
  ogłoszone później wymienia się z numeru (T58).
- ELI bywa błędne w powiązaniu akt zmieniający → akt zmieniany (2026/1662: rozp. o KW przypisane
  rozp. o pojazdach uprzywilejowanych, z inną datą). Rozstrzyga tekst w Dz.U.: wiersz w
  `JUR:korekty-eli` z cytatem (§ 1 i przepis o wejściu w życie); `korekty_eli.py --eli` wykrywa
  kolejne i korekty zbędne, `check_nowelizacje` stosuje je przy każdym liczeniu (T53).
- `check_uchylone.py` czyta `text.html` (identyfikatory jednostek, `arti_21_3` ≠ `arti_213`) i z niego
  sprawdza istnienie powołanej jednostki (`NIEISTNIEJACY`, `NIEISTNIEJACA_JEDNOSTKA`). Część t.j. ELI publikuje
  tylko w PDF (`textHTML: false`, KC 2026/795, KPC 2026/468, PrUp 2026/913): wtedy PDF z indeksami „[n]”
  zamienianymi na klucz „n_m”, bez kontroli istnienia.
- W-4 automatycznie: `check_nowelizacje.py` dla nowelizacji bez wiersza w tabeli C czyta jej tekst i dopisuje
  szkic „DO POTWIERDZENIA” (artykuł zmieniający, przepisy przejściowe, wejście i wyjątki, także przedziały
  „art. 2–7”). Szkic potwierdza odczyt treści; do tego czasu `W4_DO_POTWIERDZENIA`.
- Monitoring obejmuje moduły w formacie wskazań i moduły ze znacznikiem „Przegląd METODYKA W-2/W-4/W-6:
  RRRR-MM-DD” (nowelizacje i przepisy przejściowe przejrzane przed pełną konwersją W-1).
- Nagłówek z kilkoma aktami: numer nowelizacji liczy się tylko w wierszu z Dz.U. albo skrótem tego aktu.
- Nagłówek z kilkoma aktami: skrót aktu w wierszu „**Akt:**” w formie z dwiema wielkimi literami (`KSH`, `PrWeksl`, `PrCzek`, `OfPubl`); „pr. weksl.” ani „uoof” skrypt nie rozpozna (`BRAK_NAGLOWKA_TJ`). Tego samego skrótu używaj w tabelach wskazań.
