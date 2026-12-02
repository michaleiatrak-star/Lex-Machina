# DR-06 — Mapa Pokrycia Treściowego

**Stan operacyjny:** 2026-08-28

Mapa opisuje wyłącznie aktualne pokrycie używane przez system. Historia zmian i dawne oceny pozostają poza mapą runtime.

## Legenda

- 🟢 — pokrycie pogłębione / praktycznie użyteczne;
- 🟡 B/B+ — pokrycie operacyjne, ale niepełne artykuł-po-artykule;
- 🔴 — brak realnej treści;
- ⚪ — zakres techniczny/przejściowy.

## Ordynacja podatkowa

**Baza operacyjna:** Dz.U. 2026 poz. 622 t.j.; przy użyciu obowiązkowa kontrola zmian i dat wejścia w życie.

| Zakres | Status bieżący | Dowód pokrycia |
|---|---|---|
| przepisy ogólne / organy | 🟡 B | `mod-OP-uzupelnienie-pokrycia-2026.md` |
| interpretacje podatkowe | 🟢 | `mod-OP-ordynacja-podatkowa.md` + `mod-interpretacje-definicje-podatkowe.md` |
| właściwość / współdziałanie / porozumienia inwestycyjne | 🟡 B | `mod-OP-uzupelnienie-pokrycia-2026.md` |
| powstawanie zobowiązań / odpowiedzialność / zabezpieczenie | 🟢/🟡 B | moduł główny + uzupełnienie |
| terminy płatności / zaległość / wygaśnięcie | 🟡 B | `mod-OP-uzupelnienie-pokrycia-2026.md` |
| odsetki / opłata prolongacyjna | 🟢 | moduł główny |
| ulgi w spłacie | 🟢 | `mod-OP-ulgi-w-splacie-dzial-III-rozdzial-7a.md` |
| przedawnienie | 🟢 | moduł główny |
| nadpłata / korekta deklaracji | 🟢 | moduł główny |
| MDR | 🟡 | `mod-interpretacje-definicje-podatkowe.md`; brak FULL dla całej procedury |
| GAAR | 🟡 | moduł główny; część procedur wymaga pogłębienia |
| STIR | 🟡 B | `mod-OP-uzupelnienie-pokrycia-2026.md` |
| postępowanie podatkowe — zasady, strony, pełnomocnictwa, terminy | 🟡 B | `mod-OP-uzupelnienie-pokrycia-2026.md` |
| dowody | 🟢 | `mod-OP-dzial-IV-rozdzial-11-dowody.md` |
| czynności sprawdzające | 🟢 | `mod-OP-czynnosci-sprawdzajace-dzial-V.md` |
| kontrola podatkowa | 🟢 | `mod-OP-kontrola-podatkowa-dzial-VI.md` |

## VAT / CIT / PIT / akcyza / cło

| Obszar | Status bieżący |
|---|---|
| VAT | 🟢/🟡 — szerokie pokrycie modułowe; niszowe zakresy ładowane reaktywnie |
| CIT | 🟢/🟡 — moduły tematyczne; fresh gate dla zmian rocznych |
| PIT | 🟢/🟡 — moduły tematyczne; fresh gate dla zmian rocznych |
| akcyza | 🟢 — benchmark tematyczny 27/27; `mod-ustawa-akcyzowa-i-clo-UCC.md` |
| cło / UCC / CN | 🟢/🟡 | `mod-UCC-clo-taryfa-celna.md` + moduły celne |
| finanse publiczne | 🟢/🟡; metryka aktualna w MAPA-AKTOW |
| AML | 🟢/🟡; moduły instytucji obowiązanych i obowiązków AML |
| KKS — warstwa karnoskarbowa | 🟢 B+ / COV — kanoniczny moduł `dr-03-prawo-karne-wykroczenia-egzekucja/modules/mod-KKS-karny-skarbowy-i-AML.md`; DR-06 dostarcza właściwe prawo podatkowe/celne i wartości dynamiczne |

## Routing KKS

KKS jest kanonicznie analizowany w DR-03 jako prawo karne skarbowe. DR-06 należy dołączyć zawsze, gdy kwalifikacja zależy od treści obowiązku podatkowego, celnego, akcyzowego, dewizowego albo od kwoty/progu wyliczanego na podstawie prawa finansowego.

**Baza KKS:** Dz.U. 2025 poz. 633 t.j., z kontrolą późniejszych zmian w ELI. Moduł DR-03 ma bieżący status B+/COV i obejmuje Tytuły I–III, intertemporalność oraz odesłania do KPK/KKW.

## Akty spoza map — uzupełnienie 2026-12

| Zakres | Status bieżący | Główny moduł |
|---|---|---|
| Osobiste konta inwestycyjne (OKI) i podatek od wartości aktywów | 🟢 B (cała ustawa) | `mod-ustawa-OKI-osobiste-konta-inwestycyjne.md` |
| System Informacji Finansowej (SInF) — centralny rejestr rachunków | 🟢 B (cała ustawa) | `mod-ustawa-System-Informacji-Finansowej-SInF.md` |
| Opodatkowanie wyrównawcze grup (Filar II: IIR, QDMTT, UTPR) | 🟢 B/COV (mapa działów) | `mod-ustawa-podatek-wyrownawczy-Filar-2.md` |
| Przepisy wprowadzające ustawę o Krajowej Administracji Skarbowej | B (przepisy własne ustaw wprowadzających) | `mod-przepisy-wprowadzajace-DR06.md` |

## Aktywne luki

1. Ordynacja podatkowa ma pełne pokrycie operacyjne głównych działów, ale część zakresów pozostaje B/B+ zamiast `FULL`.
2. MDR, GAAR, STIR oraz szczególne procedury wymagają pogłębiania przy konkretnych sprawach.
3. Stawki, progi i wartości podatkowe wymagają świeżego źródła urzędowego na datę analizy.
4. KKS ma B+/COV po stronie DR-03; DR-06 nie duplikuje kodeksu, lecz dostarcza warstwę finansowoprawną potrzebną do jego zastosowania.
