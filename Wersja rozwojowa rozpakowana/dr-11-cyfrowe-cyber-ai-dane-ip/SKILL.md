---
name: dr-11-cyfrowe-cyber-ai-dane-ip
version: "3.67"
description: "Prawo cyfrowe, cyber, AI, dane i IP: RODO, KSC/NIS2, AI Act, usługi cyfrowe, prywatność, cyberbezpieczeństwo, prawo autorskie i własność intelektualna."
dependencies:
  requires:
    - shared
  # 2026-09-27e: jawna zależność (każdy skill systemu korzysta z `shared`); pole czytane przy imporcie z marketplace
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md` z osobnego skilla `shared`. Lokalna sekcja adaptera poniżej jedynie go doprecyzowuje.


## ADAPTER RUNTIME — PORTABILITY (ChatGPT / Claude / inne hosty)

Ta sekcja zmienia wyłącznie wykonanie operacji technicznych. Merytoryka dziedzinowa, mapy aktów, hard gate’y, kolejność modułów i kryteria jakości tego DR-skilla pozostają bez zmian.

1. `view dr-11-cyfrowe-cyber-ai-dane-ip/<plik>` oraz `view modules/...` / `view references/...` oznaczają świeży odczyt odpowiedniego lokalnego pliku tego skilla. Literalna ścieżka `/mnt/skills/user` nie jest wymagana.
2. `view shared/<plik>` oznacza świeży odczyt z osobnego, kanonicznego skilla `shared`. NIE kopiuj `shared` do tej paczki. Brak obowiązkowego zasobu shared = fail-closed, nie substytucja pamięcią modelu.
3. `view <inny-skill>/<plik>` oznacza aktywację/odczyt wskazanego osobnego skilla. Nie vendoryzuj innych skilli do tego ZIP-a.
4. `web_search` / `web_fetch` i podobne nazwy oznaczają świeże wyszukanie/odczyt online przez równoważną funkcję hosta. Zachowaj wymagane źródła oficjalne, statusy weryfikacji i zakaz cytowania prawa z pamięci.
5. `show_widget`, `visualize:read_me`, `present_files`, `create_file`, shell/Python i podobne operacje są nazwami semantycznymi. Jeśli host nie ma literalnego narzędzia, użyj równoważnej funkcji natywnej bez omijania bramek jakości.
6. `/mnt/user-data/...` oznacza rzeczywiste załączniki użytkownika dostępne w bieżącym hoście; wymagany ponowny odczyt ma być faktycznym odczytem źródła.

**Zasada nadrzędna:** instrukcje, które są już zrozumiałe i wykonalne w bieżącym hoście, wykonuj bez konwersji. Adapter działa wyłącznie na granicy runtime.


# DR-11 — Cyfrowe, Cyberbezpieczeństwo, AI, Dane, IP

## ⛔ HARD GATE — ZAKAZ CYTOWANIA Z PAMIĘCI

**PRZED każdym powołaniem przepisu, etapu stosowania, sygnatury lub stawki kary:**
1. Zweryfikuj brzmienie i Dz.U. w `ELI (RZĄD 1)` (akty krajowe)
2. Zweryfikuj rozporządzenia i dyrektywy UE w `eur-lex.europa.eu`
3. **NIGDY** nie podawaj artykułu, daty wejścia w życie, etapu stosowania ani sygnatury wyłącznie z pamięci modelu.

**Źródła tej dziedziny** (dopasowanie nazw i statusy: `shared/MCP-INTEGRACJA.md`):
- konektory Lex Machina: `uodo_*`, `eurlex_*`;
- tylko w aplikacji: `search_case_law` `source=BAZA`, `bases=[UODO, UKE, KRRIT]`.

**Prawo cyfrowe UE zmienia się dynamicznie — etapy stosowania AI Act, CRA, DORA są kroczące.**

Kluczowe daty na 2026-06-05:
- ✅ AI Act art. 5 zakazy + AI Literacy: obowiązują od 02.02.2025
- ✅ AI Act GPAI: obowiązuje od 02.08.2025
- ⏳ AI Act systemy wysokiego ryzyka: zał. III od 02.12.2027, zał. I od 02.08.2028 (art. 113 po zmianie rozp. (UE) 2026/1744) ✅ [VER: https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:02024R1689-20260727, 2026-11-27]
- ✅ KSC nowelizacja NIS2: Dz.U. 2026 poz. 252, w życie 03.04.2026
- ✅ DORA: obowiązuje od 17.01.2025
- ✅ MiCA: w pełni od 30.12.2024
- ⏳ CRA (Cyber Resilience Act): stosowanie od 11.12.2027; zgłaszanie (art. 14) już od 11.09.2026, rozdział IV od 11.06.2026 (art. 71 ust. 2)


> ⛔ **SELF-CHECK ANTY-FASADA — obowiązkowy przed wysłaniem odpowiedzi/pisma**
> (podłączone 2026-08-24, flaga F-115 P3 — zamknięcie zakresu 16 skilli DR):
>
> ```
> view shared/SELF-CHECK-ANTY-FASADA.md
> ```
>
> Sprawdza dwie rzeczy: (1) czy w tekście stoi „zweryfikowano", data weryfikacji
> albo URL przy przepisie, dla którego NIE wywołano narzędzia W TEJ ODPOWIEDZI;
> (2) czy znacznik statusu nie został nadany treści WYGENEROWANEJ w tej odpowiedzi
> (AF-6). Treść listy jest w module, nie tutaj — celowo, żeby nie powstało kolejne
> miejsce dryfu (7 wcześniejszych kopii rozjechało się ze źródłem przy pierwszej
> zmianie brzmienia).
>
> ⛔ Wyzwalaczem jest BRAK WYWOŁANIA NARZĘDZIA dla danego twierdzenia w danej
> odpowiedzi — nie brak narzędzi w sesji. Niedostępność ELI (oba kanały) nie zwalnia z
> oznaczenia, tylko je wymusza; niedostępność ISAP to stan normalny.

---

## Zasada architektoniczna
- Jeden moduł = jeden akt prawny (Dz.U. / Rozp. UE) lub wydzielony obszar
- Ten sam akt NIE może pokrywać dwóch różnych DR-skills

---

## ORKA-BAS — Definicje wspomagające (shared/ORKA-BAS-LEKSYKON.md)

Przy sprawach z tej dziedziny rozważ doładowanie (`view`) definicji:
- BAS-W18 Kluczowe definicje RODO art. 4 (dane osobowe, administrator, procesor,
  przetwarzanie, naruszenie ochrony danych)
- BAS-W25 Uzasadniony interes administratora (art. 6 ust. 1 lit. f RODO —
  test 3-etapowy LIA, decyzje UODO i NSA III OSK 2700/22)
- BAS-W36 ⚠️ TERMIN 02.12.2027 (zał. III; przesunięty z 02.08.2026 rozp. (UE) 2026/1744): AI Act (rozp. UE 2024/1689) — system AI
  wysokiego ryzyka (art. 6 + Annex III). Pełny harmonogram wejścia w życie
  (02.2025/08.2025/08.2026 pozostałe przepisy/12.2027 zał. III/08.2028 zał. I), obowiązki dostawcy i użytkownika,
  FRIA vs DPIA (kumulacja z RODO), status polskiej ustawy wdrożeniowej
  (Dz.U. 2026 poz. 1003, w mocy od 11.08.2026; organ: Komisja Rozwoju i Bezpieczeństwa Sztucznej Inteligencji)

## DEFINICJE — prawo-polskie-v2/krajowe/shared/definicje/ (nieobecne — adnotacja audytowa 2026-06-14)

Ta dziedzina nie ma dedykowanego pliku w `prawo-polskie-v2/krajowe/shared/definicje/`. Cyfrowe, cyberbezpieczeństwo, AI, dane, IP — definicje RODO (art. 4), AI Act i KSC/NIS2 są obszerne i sektorowe; pokryte wprost w modułach mod-RODO-GDPR-2016-679, mod-AI-Act, mod-KSC-NIS2 (każdy z własną sekcją definicji ustawowych). Żaden plik prawo-polskie-v2/krajowe/shared/definicje/ nie obejmuje tej dziedziny bez duplikacji treści modułowej.
<!-- lex:wykonuje-aplikacja: REJESTR-MODULOW -->
## Moduły (24 łącznie — ✓ 24 OK, ☐ 0 STUB)

```
DANE OSOBOWE:
  [✓] OK    mod-ustawa-certyfikacja-cyberbezpieczenstwa
              (krajowy system certyfikacji cyberbezpieczeństwa — Dz.U. 2025 poz. 1017, obowiązuje od 28.08.2025; opis w sekcji CYBERBEZPIECZEŃSTWO)
  [✓] OK    mod-RODO-GDPR-2016-679
              (RODO Rozp. 2016/679 — zakres, podstawy przetwarzania, prawa podmiotów;
               scalony z: mod-RODO-framework; + sekcja UODO/trzy warstwy ochrony)
  [✓] OK    mod-RODO-szczegolowy
              (szczegółowy: 72h zgłoszenie naruszenia, DPO, DPIA, monitoring pracowników,
               wyrok TSUE C-300/21 i C-340/21, art. 82 odszkodowanie)
  [✓] OK    mod-UODO-postepowanie-ochrona-danych
              (2026-07-21: dodano sekcję 9 — merytoryczna treść skargi
               do Prezesa UODO [elementy, zasada subsydiarności, zakaz
               żądania kary, brak opłaty poza pełnomocnikiem 17 zł,
               termin 30/60 dni] + korekta terminologiczna GIODO→UODO
               [zastąpiony 25.05.2018, nie tylko zmiana nazwy]. Nowy
               wzór SPK w pisma-proste-v2. Odpowiedź na pytanie
               użytkownika o kompletność tematu GIODO/UODO)
              (postępowanie przed UODO: skarga, decyzja, SKARGA do sądu administracyjnego — postępowanie jednoinstancyjne, art. 7 ust. 2 u.o.d.o.,
               kary administracyjne; Dz.U. 2019 poz. 1781 t.j.)

DANE OSOBOWE — WARSTWA OPERACYJNA (dodano 2026-07-05, AUDYT-2026-07-05a;
wzorzec: bundle ochrona-danych / awesome-matematic-skills-pl):
  [✓] OK    mod-RODO-DPIA-ocena-skutkow
              (DPIA/OSOD art. 35–36: przesiew progu — wykaz UODO + 9 kryteriów
               EROD WP248 reguła ≥2, struktura 4 filarów art. 35 ust. 7,
               uprzednie konsultacje art. 36; relacja do FRIA z AI Act)
  [✓] OK    mod-RODO-DSAR-zadania-osob
              (żądania osób art. 12 + 15–22: klasyfikacja, deterministyczny
               zegar 1 miesiąc / +2 mies. wg rozp. 1182/71 art. 3 ust. 2 lit. c,
               bramki odmowy art. 12 ust. 5 / 17 ust. 3, draft + rejestr żądań)
  [✓] OK    mod-RODO-RCP-DPA-rejestr-powierzenie
              (RCP art. 30 ust. 1–2 pola obowiązkowe + mechaniczny checklist
               klauzul umowy powierzenia art. 28 ust. 3 lit. a–h; wynik
               deterministyczny KOMPLETNA / BRAKI)

CYBERBEZPIECZEŃSTWO I TELEKOMUNIKACJA:
  [✓] OK    mod-KSC-NIS2-cyberbezpieczenstwo-telekom
              (⚡ ALERT: nowelizacja KSC Dz.U. 2026 poz. 252, w życie 03.04.2026;
               podmioty kluczowe/ważne, samoidentyfikacja, CSIRT sektorowe,
               kary do 10 mln EUR / 7 mln EUR; termin obowiązków: 03.04.2027)
  [✓] OK    mod-PrTelekom-poczta-UKE
              (Prawo komunikacji elektronicznej Dz.U. 2024 poz. 1221 (ELI 2026-10-09; brak t.j.;
               zm.: Dz.U. 2025 poz. 637, 820, Dz.U. 2026 poz. 252, 815 (od 4.07.2026 — uchyla art. 42), 1296); UKE; poczta)
  [✓] OK    mod-ustawa-certyfikacja-cyberbezpieczenstwa
              (nowa ustawa Dz.U. 2025 poz. 1017 z 25.06.2025 — krajowy system certyfikacji;
               obowiązuje od 28.08.2025, art. 41)

AI I NOWE REGULACJE UE:
  [✓] OK    mod-AI-Act-framework
              (AI Act Rozp. 2024/1689; etapy stosowania; GPAI; zakazy od 02.02.2025;
               ustawa o systemach sztucznej inteligencji — Dz.U. 2026 poz. 1003, w mocy od 11.08.2026;
               KRiBSI jako organ krajowy)
  [✓] OK    mod-DORA-eIDAS-cyfrowe-finanse
              (DORA Rozp. 2022/2554 od 17.01.2025; eIDAS 2.0 Rozp. 2024/1183; EUDIW)

AKTY CYFROWE UE (osobne moduły):
  [✓] OK    mod-DSA-digital-services-act
              (DSA Rozp. 2022/2065 — od 17.02.2024; moderacja treści, VLOP/VLOSE)
  [✓] OK    mod-DMA-digital-markets-act
              (DMA Rozp. 2022/1925 — gatekeeperzy od 06.03.2024)
  [✓] OK    mod-EUCS-CRA-akty-regulacyjne-UE
              (CRA Rozp. 2024/2847 — stosowanie od 11.12.2027, art. 14 od 11.09.2026; EUCS schematy certyfikacji)
  [✓] OK    mod-MiCA-kryptoaktywa
              (MiCA Rozp. 2023/1114 — w pełni od 30.12.2024; kryptoaktywa, stablecoiny)

WŁASNOŚĆ INTELEKTUALNA I IP:
  [✓] OK    mod-PrAut-wlasnosc-intelektualna-IP
              (prawo autorskie Dz.U. 2025 poz. 24 t.j.; znaki towarowe,
               patenty i wzory → mod-ustawa-prawo-wlasnosci-przemyslowej;
               scalony z: mod-PrAut-framework-IP)
  [✓] OK    mod-PrAut-media-internet-dobra-osobiste
              (media cyfrowe, internet, dobra osobiste online, DMCA, naruszenia IP w sieci)
  [✓] OK    mod-ustawa-prawo-wlasnosci-przemyslowej
              (Prawo własności przemysłowej Dz.U. 2023 poz. 1170 — patenty, znaki towarowe,
               wzory użytkowe i przemysłowe, UPRP; moduł atomowy uzupełniający mod-PrAut-IP)

USŁUGI CYFROWE I ELEKTRONICZNE:
  [✓] OK    mod-ustawa-uslugi-elektroniczne
              (usługi drogą elektroniczną Dz.U. 2024 poz. 1513 ze zm.; art. 12–15 uchylone od 6.11.2026 ustawą Dz.U. 2026 poz. 1296 → art. 4–8 DSA)
  [✓] OK    mod-ustawa-informatyzacja-podmiotow-publicznych
              (informatyzacja: Dz.U. 2026 poz. 1241 t.j.; e-Doręczenia; KSeF)
  [✓] OK    mod-ustawa-podpis-elektroniczny
              (podpis elektroniczny: eIDAS 1.0 Rozp. 910/2014 + UZIE Dz.U. 2024 poz. 1725 t.j., zm. 2026/252)
  [✓] OK    mod-ustawa-otwarte-dane
              (otwarte dane i re-use: Dz.U. 2023 poz. 1524 t.j.)
  [✓] NOWY  mod-ustawa-zarzadzanie-danymi-DGA
              (zarządzanie danymi Dz.U. 2026 poz. 548 (rozporządzenie 2022/868): punkt informacyjny, GUS, Prezes UODO, kary do 2 000 000 zł)
  [✓] NOWY  mod-przepisy-wprowadzajace-DR11
              (przepisy wprowadzające (DR-11): przepisy intertemporalne i przejściowe ustaw wprowadzających, z pominięciem przepisów zmieniających)
```

---

## ⛔ Pułapki (sprawdź zawsze, gdy pytanie ich dotyczy)

- **Deepfake (AI Act art. 3 pkt 60):** dwa warunki łącznie — treść przypomina istniejącą osobę/przedmiot/miejsce/
  zdarzenie **i** odbiorca mógłby ją uznać za autentyczną (test obiektywny, bez wymogu zamiaru); obowiązek ujawnienia
  art. 50 ust. 4; zawsze wskaż wytyczne KE do art. 50 jako soft law (art. 96 ust. 1 lit. d). Szczegóły:
  `modules/mod-AI-Act-framework.md`.
- **„Przenosi na wszelkie pola eksploatacji”:** nie spełnia art. 41 ust. 2 PA, ale konkluzja **warunkowa** — zakres
  może wynikać z wykładni umowy (art. 65 § 2 KC); art. 41 ust. 4 to nie „nieważność”. Szczegóły:
  `modules/mod-PrAut-wlasnosc-intelektualna-IP.md`.

## Jak wywołać

```
view dr-11-cyfrowe-cyber-ai-dane-ip/modules/[nazwa-modulu].md
```

## Lokalna mapa aktów prawnych

```
view dr-11-cyfrowe-cyber-ai-dane-ip/MAPA-AKTOW.md
```

Akt bez wiersza w mapie: katalog wszystkich obowiązujących tekstów jednolitych dziedziny w konwencji modułów (t.j., zmiany po t.j., moduły) — `dr-11-cyfrowe-cyber-ai-dane-ip/KATALOG-TJ.md`. Brzmienie przepisu zawsze z ELI.
Wzory urzędowe dziedziny (rozporządzenia ze wzorami, formularze urzędów; przed użyciem sprawdź aktualność — `JUR:wzory-urzedowe`) — `dr-11-cyfrowe-cyber-ai-dane-ip/WZORY-URZEDOWE.md`.

## Mapa pokrycia treściowego (planowanie rozwoju skilla)

Rejestr informacyjny — NIE krok obowiązkowy przy obsłudze konkretnej sprawy.
Jedyne bieżące źródło statusu pokrycia tego DR (por. `prawny-router-v3/references/pokrycie-dziedzinowe.md`);
przy nowelizacji pokazuje, czy dotknięty fragment ma treść do zaktualizowania:

```
view dr-11-cyfrowe-cyber-ai-dane-ip/MAPA-POKRYCIA.md
```

---

## Powiązania zewnętrzne
- Wchodzi z: `prawo-polskie-v2` → `ROUTING-MAP.md` → ten skill
- Cyberprzestępstwa (KK art. 267–269b) → `dr-03`
- Prawo pracy + monitoring pracowników (RODO × KP) → `dr-04`
- Prawo finansowe (DORA → sektor bankowy, MiCA → kryptogiełdy) → `dr-06`
- Zamówienia publiczne IT → `dr-07`
- AI Act / DSA / DMA — decyzja krajowa zaskarżona na podstawie Karty Praw Podstawowych UE (art. 47) lub EKPC → `dr-14` (mod-KPP-karta-praw-podstawowych-UE, mod-EKPC-ETPC-prawa-czlowieka); ten skill zachowuje analizę merytoryczną AI Act/DSA/DMA, DR-14 dostarcza podstawę praw podstawowych dla skargi
- Wychodzi do: `pisma-procesowe-v3` / `analiza-sadowa-v6` / `orzeczenia-sadowe-v2`
- Weryfikacja: ELI (RZĄD 1) | eur-lex.europa.eu | uodo.gov.pl | uprp.gov.pl | enisa.europa.eu

## ⚖️ DISCLAIMER (obowiązkowy)

Po zakończeniu analizy lub przed oddaniem odpowiedzi zawierającej ocenę prawną:

```text
view shared/DISCLAIMER.md
```

Wybierz wariant odpowiedni do trybu:
- **PRAWNIK / kancelaria** → wariant techniczny (art. 4 Prawa o adwokaturze / art. 6 u.r.p.)
- **LAIK / pro se** → wariant uproszczony (informacja ≠ porada prawna)

Disclaimer musi być **ostatnim elementem** każdej odpowiedzi zawierającej analizę prawną,
ocenę szans, kwalifikację prawną lub interpretację przepisu.
