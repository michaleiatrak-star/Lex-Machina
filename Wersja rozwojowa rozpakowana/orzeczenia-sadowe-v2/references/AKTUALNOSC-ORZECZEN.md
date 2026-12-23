# Aktualność orzeczenia wobec zmian prawa (Faza 3)

Orzeczenie powołane jako wyraz prawa (teza, wykładnia) wymaga kontroli, czy przepis, który stosowało albo wykładało, ma dziś tę samą treść normatywną. Sama data orzeczenia ani sam alert STARE niczego nie przesądzają.

## Kryterium (źródła sprawdzone w SAOS 2026-12-01)

| Sytuacja | Skutek dla orzeczenia | Źródło |
|---|---|---|
| Przepis bez zmian albo nowy akt powtarza dawną normę | zachowuje aktualność | TK, wyrok z 27.04.1999 r., P 7/98: „Treść tego przepisu odpowiada postanowieniu art. 4 ust. 2 poprzednio obowiązującej ustawy [...], zachowuje więc aktualność orzecznictwo” |
| Materia uregulowana na nowo (nowa przesłanka, termin, wyjątek) | traci aktualność co do tej kwestii | SN, wyrok z 6.11.2013 r., IV CSK 120/13: relacjonowany pogląd Sądu Okręgowego (I instancji), że po wprowadzeniu szczególnego terminu przedawnienia „straciło aktualność orzecznictwo oparte na przepisach obowiązujących przed dniem 1 [s]tycznia 2004 r., nie regulujących kwestii przedawnienia” (to słowa sądu niższej instancji, nie SN; SN uchylił oba wyroki z powodu błędnej wykładni przepisu o tym terminie — przykład, nie autorytet) |
| Zmiana tylko odesłań, numeracji, pisowni | zachowuje aktualność; podaj obecne brzmienie | jak wyżej (tożsamość normy) |
| Przepis uchylony, akt uchylony, utrata mocy wyrokiem TK (art. 190 Konstytucji) | dotyczy dawnego stanu prawnego | — |

Zastrzeżenia:
- zmiana brzmienia może jedynie doprecyzować dawną normę (wykładnia autentyczna); ocenia prawnik, nie liczba zmienionych słów;
- kontekst systemowy (nowe przepisy powiązane, wyrok TK, uchwała SN 7 sędziów) może zmienić znaczenie przy niezmienionym brzmieniu;
- dzień odniesienia to dzień zdarzenia, którego dotyczy sprawa (przepisy intertemporalne), nie zawsze dziś: orzeczenie z dawnego stanu prawnego bywa właściwe dla zdarzeń sprzed zmiany.

## Procedura

1. Z uzasadnienia orzeczenia wypisz przepisy, które sąd stosował albo wykładał w zakresie powoływanej tezy (nie wszystkie powołane).
2. Dla każdego ustal brzmienie na dzień orzeczenia i na dzień odniesienia w ELI (aplikacja: `check_case_law_currency`; poza aplikacją: `isap_tekst` z datą albo historyczny t.j.).
3. Oceń zmianę:
   - `SAME` / `EDITORIAL`: aktualność zachowana co do tej podstawy;
   - `SUBSTANTIVE`: porównaj oba brzmienia i akty zmieniające; napisz wprost, czy zmiana dotyczy kwestii rozstrzygniętej;
   - `REPEALED`: orzeczenie tylko dla zdarzeń sprzed uchylenia albo gdy nowy przepis powtarza normę (sprawdź go);
   - `UNKNOWN`: aktualności nie potwierdzono, oznacz jako nieweryfikowaną.
4. Sprawdź uchwały SN w składzie 7 / Izby / pełnym oraz wyroki TK dotyczące przepisu po dacie orzeczenia.
5. W raporcie wypełnij pole `aktualnosc` według ORZECZENIA-OUTPUT-SCHEMA: aktualna, nieweryfikowana albo zmieniona (przepis, akt zmieniający, na czym polega zmiana).

Potwierdzone w repozytorium SN 2026-12-22 (sygnatura, data, własne rozważania SN):
- wyrok SN z 26.10.2023 r., II CSKP 863/23: czynność w bezpośrednim związku z działalnością gospodarczą nie daje ochrony konsumenckiej; przy umowach o podwójnym celu liczy się, czy cel gospodarczy dominuje;
- wyrok SN z 6.10.2021 r., IV KK 344/21: odpowiedzialność z art. 180a k.k. wymaga obowiązującej decyzji o cofnięciu uprawnień; wyrok nakazowy tylko bez wątpliwości co do czynu i winy (art. 500 § 1 i 3 k.p.k.).
