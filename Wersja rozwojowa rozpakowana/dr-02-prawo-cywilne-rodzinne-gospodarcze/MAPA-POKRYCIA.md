# DR-02 — Mapa Pokrycia Treściowego

**Stan operacyjny:** 2026-10-04 (aktualizacja PrUp; pozostałe zakresy wg wcześniejszych audytów)

Mapa pokazuje wyłącznie bieżący stan pokrycia używany przez system. Historia napraw i wcześniejsze statusy pozostają poza mapą runtime.

## Legenda

- 🟢 B+ / COV — aktualna struktura aktu zmapowana do rzeczywistych modułów i fresh gate;
- 🟡 B/B+ — pokrycie operacyjne, ale niepełne strukturalnie;
- `FULL` — wyłącznie po audycie artykuł-po-artykule.

## Kodeks cywilny / KRO / konsument

| Zakres | Status bieżący | Główny moduł |
|---|---|---|
| KC — Dz.U. 2026 poz. 795 | 🟢 B+ / COV | `mod-KC-current-state-COV.md` + moduły tematyczne |
| KRO — Dz.U. 2026 poz. 236 | 🟢 B+ / COV | `mod-KRO-rodzinne.md` + moduły tematyczne |
| prawa konsumenta — Dz.U. 2026 poz. 1244 ze zm. | 🟢 B+ / COV | `mod-ustawa-prawa-konsumenta.md` |
| UOKiK — Dz.U. 2025 poz. 1714 | 🟢 B+ / COV | `mod-ustawa-UOKIK-antymonopolowe.md` |

## KPC / KSH / niewypłacalność

| Zakres | Status bieżący | Główny nośnik |
|---|---|---|
| KPC — Dz.U. 2026 poz. 468, postępowanie rozpoznawcze, zabezpieczające/egzekucyjne i międzynarodowe | 🟢 B+ / COV | `mod-KPC-current-state-COV.md` + rodzina modułów KPC |
| KSH — wszystkie tytuły co najmniej operacyjnie pokryte | 🟢 B+ / COV | rodzina KSH + `mod-KSH-uzupelnienie-pokrycia-2026.md` |
| Prawo upadłościowe | Pełne źródło + workflow B; komentarz częściowy | `mod-PrUpad-zrodla-i-wersje.md`; rejestr `references/prup/coverage.json` |
| Prawo restrukturyzacyjne | 🟢 B+ / COV | moduły PrRestr + pomoc publiczna |

## Nieruchomości / zabezpieczenia / spółdzielczość

| Akt / zakres | Status bieżący | Główny moduł |
|---|---|---|
| własność lokali — Dz.U. 2026 poz. 232 | 🟢 B+ / COV | `mod-ustawa-spoldzielnie-wlasnosc-lokali.md` |
| spółdzielnie mieszkaniowe — Dz.U. 2026 poz. 889 | 🟢 B+ / COV | `mod-ustawa-spoldzielnie-mieszkaniowe.md`; rozdz. 1, 1¹, 2, 2¹, 3, 3¹ oraz przepisy temporalne zmapowane |
| Prawo spółdzielcze — Dz.U. 2026 poz. 521 | 🟢 B+ / COV | `mod-prawo-spoldzielcze.md` |
| ochrona praw lokatorów — Dz.U. 2023 poz. 725 | 🟢 B+ / COV | `mod-ustawa-ochrona-praw-lokatorow-najem-eksmisja.md` |
| księgi wieczyste i hipoteka — Dz.U. 2026 poz. 1066 | 🟢 B+ / COV | `mod-KW-ksiega-wieczysta-zakup-nieruchomosci.md` |
| gospodarka nieruchomościami — Dz.U. 2026 poz. 399 | 🟢 B+ / COV | `dr-09-budownictwo-srodowisko-energia-transport/modules/mod-UGN-gospodarka-nieruchomosciami.md` |
| zastaw rejestrowy — Dz.U. 2018 poz. 2017 ze zm. | 🟢 B+ / COV | `mod-ustawa-zastaw-rejestrowy.md` |
| KRS — Dz.U. 2026 poz. 1505 t.j. | 🟢 B+ / COV | `mod-ustawa-KRS-rejestr-sadowy.md` |

## Pozostałe akty F-108 i organizacje

| Akt / zakres | Status bieżący | Główny moduł |
|---|---|---|
| Prawo wekslowe — Dz.U. 2022 poz. 282 | 🟢 B+ / COV | `mod-prawo-wekslowe-czekowe.md` |
| Prawo czekowe — Dz.U. 2016 poz. 462 | 🟢 B+ / COV | `mod-prawo-wekslowe-czekowe.md` |
| fundacje | 🟢 B+ / COV | `mod-ustawa-fundacje-stowarzyszenia.md` |
| stowarzyszenia | 🟢 B+ / COV | `mod-ustawa-fundacje-stowarzyszenia.md` |
| ubezpieczenia obowiązkowe, UFG i PBUK | 🟢 B+ / COV | `mod-ustawa-ubezpieczenia-obowiazkowe-UFG-PBUK.md` |
| fundacja rodzinna | 🟢 B+ / COV | `mod-ustawa-fundacja-rodzinna.md` |
| opóźnienia w transakcjach handlowych | 🟢 B+ / COV | `mod-transakcje-handlowe-opoznienia.md` |
| Prawo przedsiębiorców — Dz.U. 2026 poz. 1484 t.j. | 🟢 B+ / COV | `mod-Prawo-przedsiebiorcow-current-state-COV.md` |

## Akty spoza map — uzupełnienie 2026-12

| Zakres | Status bieżący | Główny moduł |
|---|---|---|
| Anty-SLAPP — ochrona uczestników debaty publicznej w postępowaniu cywilnym | 🟢 B (cała ustawa) | `mod-ustawa-anty-SLAPP-debata-publiczna.md` |
| Ogólne bezpieczeństwo produktów (GPSR) — nadzór, kontrola IH, kary | 🟢 B (struktura całej ustawy) | `mod-ustawa-ogolne-bezpieczenstwo-produktow.md` |
| Renta z UFG po wyczerpaniu sumy gwarancyjnej (umowy OC sprzed 2006 r.) | 🟢 FULL (art. 1–8) | `mod-ustawa-renta-UFG-wyczerpanie-sumy-gwarancyjnej.md` |
| Zwrot korzyści uzyskanych niesłusznie kosztem Skarbu Państwa (1990) — historyczna | 🟢 FULL (art. 1–4) | `mod-ustawa-zwrot-korzysci-Skarb-Panstwa-1990.md` |
| Podmioty obsługujące kredyty i nabywcy kredytów (NPL) | 🟢 B (struktura całej ustawy) | `mod-ustawa-podmioty-obslugujace-kredyty-nabywcy.md` |
| OIPE / PEPP — ogólnoeuropejski indywidualny produkt emerytalny | 🟢 B (art. 1–27) | `mod-ustawa-OIPE-PEPP.md` |
| Przepisy wprowadzające ustawę - Prawo przedsiębiorców oraz inne ustawy dotyczące działalności gospodarczej | B (przepisy własne ustaw wprowadzających) | `mod-przepisy-wprowadzajace-DR02.md` |

## Aktywne luki

1. F-108 w DR-02 ma aktualne COV dla wszystkich przypisanych aktów.
2. KPC ma osobny current-state COV spinający rozproszone moduły procesowe; dalsza praca dotyczy głębokości konkretnych działów, nie braku mapy strukturalnej.
3. Dalsza praca dotyczy głębokości poszczególnych artykułów i niszowych wariantów, nie braku routingu.
4. `COV` nie oznacza `FULL`; każda konkretna jednostka wymaga fresh gate do ELI/ISAP.

## PrUp — stan po rozszerzeniu 2026-10-04

Pełny PDF i ekstrakcja t.j. 2026/913; 603 jawne nagłówki artykułów/grup,
70 węzłów struktury. Pominięte i uchylone części są jawnie zaznaczone.
Nie jest to 603 merytorycznie zaudytowanych artykułów ani komentarz `FULL`.

| Procedura | Moduł | Głębokość |
|---|---|---|
| Pełny tekst PrUp, wersje czasowe, indeks artykułów i odczyt ELI | `mod-PrUpad-zrodla-i-wersje.md` | źródło, metryka i odczyt |
| Zgłoszenia, braki, zwrot, sprawdzanie, lista i sprzeciw | `mod-PrUpad-wierzytelnosci-235-266.md` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| Fundusze masy, kategorie, zabezpieczenia i plan podziału | `mod-PrUpad-podzial-335-360.md` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| Czynności syndyka, wynagrodzenie, sprawozdania, plan i sprzedaż | `mod-PrUpad-syndyk-likwidacja.md` | ✅ A / COV-ART (każdy aktywny artykuł omówiony) |
| Tryby konsumenckie, wyłączenia części pierwszej i plan spłaty | `mod-PrUpad-konsument-workflow.md` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |

Rejestr `references/prup/coverage.json` oddziela obecność tekstu, routing,
głębokość procedury i brak pełnego niezależnego audytu jednostki. Ustępy
wykryte w ekstrakcji nie są automatycznie oznaczane jako zweryfikowane.

Do dalszego pogłębienia: komentarze do pozostałych jednostek, historyczne
wersje dla starszych spraw i kazusy oparte na rzeczywistych aktach.


## Pełne korpusy i procedury niewypłacalności

| Zakres | Podstawa | Moduł | Status |
|---|---|---|---|
| PrRestr — Prawo restrukturyzacyjne — pełny korpus i sposób użycia | Dz.U. 2026 poz. 533; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-zrodla-i-wersje` | pełne źródło / procedura tematyczna; fresh gate |
| PrRestr — Restrukturyzacja — kwalifikacja sprawy, plan i test zaspokojenia | Dz.U. 2026 poz. 533; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-wejscie-plan-test` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — Postępowanie o zatwierdzenie układu — pełny przebieg | Dz.U. 2026 poz. 533; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-pzu` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — Przyspieszone postępowanie układowe i postępowanie układowe | Dz.U. 2026 poz. 533; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-ppu-pu` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — Sanacja — zarząd, działania sanacyjne i układ | Dz.U. 2026 poz. 533; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-sanacja` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — Restrukturyzacja — procedura wspólna, zakończenie i upadłość | Dz.U. 2026 poz. 533; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-procedura-zakonczenie` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrRestr — Restrukturyzacja — transgraniczne, odrębne, karne i przejściowe | Dz.U. 2026 poz. 533; metryka i kontrola nowelizacji w korpusie | `mod-PrRestr-odrebne-miedzynarodowe` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrUp — Upadłość — przesłanki, wniosek, zabezpieczenie i pre-pack | Dz.U. 2026 poz. 913; metryka i kontrola nowelizacji w korpusie | `mod-PrUpad-wniosek-ogloszenie` | ✅ A / COV-ART (każdy aktywny art. 1–56h omówiony); fresh gate |
| PrUp — Upadłość — masa, umowy, bezskuteczność i procesy | Dz.U. 2026 poz. 913; metryka i kontrola nowelizacji w korpusie | `mod-PrUpad-skutki-masa-bezskutecznosc` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrUp — Upadłość — organy, wierzyciele i wspólna procedura | Dz.U. 2026 poz. 913; metryka i kontrola nowelizacji w korpusie | `mod-PrUpad-organy-procedura` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
| PrUp — Upadłość — zakończenie, oddłużenie przedsiębiorcy, zakaz i przepisy końcowe | Dz.U. 2026 poz. 913; metryka i kontrola nowelizacji w korpusie | `mod-PrUpad-zakonczenie-zakaz-karne` | ✅ A / COV-ART (każdy aktywny artykuł omówiony); fresh gate |
