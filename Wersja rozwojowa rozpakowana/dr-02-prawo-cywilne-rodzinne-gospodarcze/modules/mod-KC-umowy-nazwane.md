# mod-KC-umowy-nazwane

**Akt:** KC — t.j. Dz.U. 2026 poz. 795 (zm. 2026/507 [OD 2028-11-01: 2026/507] — art. 860 § 3–4, umowa spółki cywilnej przez CEIDG; nie dotyczy przepisów modułu).
**Brzmienie:** przed powołaniem pobierz z ELI (RZĄD 1): t.j. KC jest tylko w PDF (`textHTML: false`).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory odczytane z t.j. w ELI 2026-12-19 (art. 509–525, 535–626, 693–733, 765–804, 835–859, 876–918; jedyna zmiana po t.j. — 2026/507 — dotyczy art. 860).
**Stan prawny na dzień:** 2026-12-19.

**Wersja:** 1.0 | **Dodano:** 2026-12-19
**Rola w systemie:** umowy nazwane KC poza najmem, zleceniem, dziełem, pożyczką, leasingiem i agencją
(te mają własne moduły). Moduł PODZIELONY na 5 plików w podkatalogu `kc-umowy-nazwane/`; czytaj część właściwą dla typu umowy.

| Typ umowy | Część |
|---|---|
| sprzedaż B2B i ogólna, rękojmia między przedsiębiorcami, gwarancja, sprzedaż na raty, zastrzeżenie własności, prawo odkupu i pierwokupu, zamiana, dostawa | `kc-umowy-nazwane/czesc-01-sprzedaz-rekojmia-zamiana-dostawa.md` |
| dzierżawa, użyczenie, rachunek bankowy | `kc-umowy-nazwane/czesc-02-dzierzawa-uzyczenie-rachunek-bankowy.md` |
| komis, przewóz osób i rzeczy, spedycja, przechowanie, hotel, skład | `kc-umowy-nazwane/czesc-03-komis-przewoz-spedycja-przechowanie-sklad.md` |
| poręczenie, darowizna i jej odwołanie, renta, dożywocie, ugoda | `kc-umowy-nazwane/czesc-04-poreczenie-darowizna-renta-dozywocie-ugoda.md` |
| kontraktacja, przelew (cesja) i subrogacja, przejęcie długu, pośrednictwo w obrocie nieruchomościami (UGN) | `kc-umowy-nazwane/czesc-05-kontraktacja-przelew-przejecie-dlugu-posrednictwo.md` |

Inne moduły (nie powtarzaj):
- najem, kaucja — `mod-kaucja-najem-lokalu.md`, analizator-umow `JUR:umowy-j1-najem-przepisy`;
- zlecenie, usługi (art. 750) — `mod-KC-zlecenie-uslugi.md`; dzieło, roboty budowlane — `JUR:umowy-j5-umowy-wykonawcze`;
- pożyczka — `kc-zobowiazania/czesc-01-przedawnienie-kara-umowna-wady-wzbogacenie-odsetki.md` (Sekcja P);
- leasing, factoring — `JUR:umowy-j4-finansowanie`; agencja, franczyza — `JUR:umowy-j3-agencja-franczyza`;
- sprzedaż konsumencka (niezgodność z umową, UPK) — `mod-KC-konsumenckie.md`; nieruchomości, przedwstępna, deweloperska — `mod-ustawa-deweloperska.md`, `JUR:umowy-j2-nieruchomosci`;
- podatek od czynności (PCC, SD) — DR-06 `mod-ustawa-PCC-i-podatek-spadkow-darowizn`.

## Test kwalifikacji (kolejność)

1. Typ nazwany w KC albo w ustawie szczególnej → ten typ; przepisy ogólne o zobowiązaniach w lukach.
2. Przeniesienie własności za cenę → sprzedaż (art. 535); rzecz za rzecz → zamiana (art. 603–604);
   rzeczy gatunkowe do wytworzenia i dostarczania częściami/periodycznie → dostawa (art. 605).
3. Oddanie rzeczy do używania: z pobieraniem pożytków i czynszem → dzierżawa (art. 693); bez czynszu → najem nie,
   użyczenie (art. 710 — bezpłatność jest cechą istotną).
4. Działanie w imieniu własnym na cudzy rachunek przy kupnie/sprzedaży ruchomości → komis (art. 765);
   w imieniu cudzym → zlecenie/agencja.
5. Zabezpieczenie cudzego długu osobiście → poręczenie (art. 876; pisemność pod rygorem nieważności).
6. Nieodpłatne przysporzenie kosztem własnego majątku → darowizna (art. 888; art. 889 — wyłączenia).
7. Produkty rolne jeszcze do wytworzenia w gospodarstwie producenta → kontraktacja (art. 613), nie sprzedaż/dostawa.
8. Zmiana wierzyciela → przelew (art. 509, bez zgody dłużnika, chyba że sprzeciwia się ustawa, zastrzeżenie umowne albo właściwość zobowiązania); zmiana dłużnika ze zwolnieniem → przejęcie długu (art. 519, zgoda + forma z art. 522); bez zwolnienia → przystąpienie do długu.

## Formy szczególne (sprawdź przed redakcją)

| Umowa | Forma | Przepis |
|---|---|---|
| poręczenie | pisemna pod rygorem nieważności (oświadczenie poręczyciela) | art. 876 § 2 |
| darowizna | akt notarialny dla oświadczenia darczyńcy; konwalidacja przez spełnienie świadczenia — nie dotyczy nieruchomości i innych przedmiotów wymagających formy szczególnej dla obu stron | art. 890 § 1–2 |
| dostawa, renta | „powinna być stwierdzona pismem” (forma dla celów dowodowych, art. 74; nie działa między przedsiębiorcami — § 4) | art. 606, 903¹ |
| zastrzeżenie własności (rzecz wydana) | pismo; wobec wierzycieli kupującego — data pewna | art. 590 § 1 |
| natychmiastowa wymagalność rat | na piśmie przy zawarciu umowy | art. 586 § 1 |
| odwołanie darowizny | oświadczenie na piśmie | art. 900 |
| przejęcie długu i zgoda wierzyciela | pisemna pod rygorem nieważności | art. 522 |
| przelew wierzytelności stwierdzonej pismem | „powinien być stwierdzony pismem” | art. 511 |
| kontraktacja | „powinna być zawarta na piśmie” | art. 616 |
| pośrednictwo w obrocie nieruchomościami | pisemna lub elektroniczna pod rygorem nieważności | UGN art. 180 ust. 3 |
| dożywocie, zamiana/sprzedaż nieruchomości | akt notarialny (art. 158 KC) | art. 908, 158 |

## Przedawnienie i terminy zawite — skrót

| Roszczenie | Termin | Przepis |
|---|---|---|
| sprzedaż w zakresie działalności przedsiębiorstwa sprzedawcy (cena) | 2 lata, koniec na ostatni dzień roku kalendarzowego (art. 118 zd. 2) | art. 554 |
| rękojmia: stwierdzenie wady | 2 lata ruchomość / 5 lat nieruchomość od wydania | art. 568 § 1 |
| rękojmia: usunięcie wady / wymiana | 1 rok od stwierdzenia wady (konsument: nie przed upływem terminów z § 1) | art. 568 § 2 |
| użyczenie (szkoda, nakłady) | 1 rok od zwrotu rzeczy | art. 719 |
| rachunek bankowy | 2 lata (poza zwrotem wkładów oszczędnościowych) | art. 731 |
| przewóz osób / rzeczy | 1 rok; gdy stosuje się Prawo przewozowe (Dz.U. 2024 poz. 1262): 1 rok, a zwłoka bez ubytku lub uszkodzenia przesyłki — 2 miesiące od wydania; przed pozwem reklamacja lub wezwanie do zapłaty | art. 778, 792; Prawo przewozowe art. 75, 77 |
| kontraktacja | 2 lata od spełnienia (lub terminu) świadczenia producenta | art. 624 |
| spedycja | 1 rok; roszczenia spedytora do przewoźników i dalszych spedytorów — 6 miesięcy od naprawienia szkody albo wytoczenia przeciwko niemu powództwa | art. 803, 804 |
| hotel (rzeczy wniesione) | 6 miesięcy od dowiedzenia się o szkodzie, najpóźniej rok od końca korzystania z usług | art. 848 |
| odwołanie darowizny (niewdzięczność) | 1 rok od dowiedzenia się (zawity) | art. 899 § 3 |
