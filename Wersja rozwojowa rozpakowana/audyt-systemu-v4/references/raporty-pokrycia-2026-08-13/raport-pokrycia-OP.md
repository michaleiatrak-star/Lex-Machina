# Raport pokrycia — Ordynacja podatkowa (Op)

*Archiwum audytu — stan na 2026-08-13; nie jest źródłem prawa ani stanem bieżącym (bieżący: `prawo-polskie-v2/krajowe/shared/KATALOG-TJ.md` / mapy DR).*

**Data analizy:** 2026-08-13
**Zakres skilla:** `dr-06-podatki-finanse-publiczne-aml`
**Stan prawny bazowy w modułach:** Dz.U. 2026 poz. 622 t.j. (publ. 11.05.2026)
**Metodologia:** inwentaryzacja treści rzeczywiście obecnej w module głównym `mod-OP-ordynacja-podatkowa.md` (554 linie) oraz w module powiązanym `mod-interpretacje-definicje-podatkowe.md`. Struktura oficjalna aktu we współczesnym brzmieniu: 9 działów podstawowych znacznie rozbudowanych o działy pochodne (IIa–IIc, IIIa–IIIb, VIIa, VIIIa), łącznie ok. 18 jednostek działowych — stąd zbieżność z wewnętrzną notatką w mapie centralnej ("mapa pokrycia 🟢 4→9/18"). Każdy przepis wymaga weryfikacji ISAP przed użyciem w piśmie (HARD GATE), niezależnie od statusu w tym raporcie.

**Uwaga wstępna — jedyny dotąd zbadany akt z własną, wewnętrzną samooceną pokrycia.** W przeciwieństwie do KW, KK, KP, KPW, KRO i KSH, twórcy tego modułu sami odnotowali w mapie centralnej postęp prac w formie ułamka ("4→9/18", czyli wzrost z 4 do 9 pokrytych jednostek na 18 zidentyfikowanych). To świadczy o większej samoświadomości luk niż przy pozostałych aktach, ale sama frakcja nie mówi, **które konkretnie** 9 jednostek jest pokryte ani jak głęboko — to ustala dopiero niniejszy raport.

---

## 1. Pokrycie wg oficjalnej struktury Ordynacji podatkowej (współczesne brzmienie)

| Dział | Materia | Art. | Status | Moduł |
|---|---|---|---|---|
| I | Przepisy ogólne (definicje, zasada in dubio pro tributario) | 1–12 | 🔴 Brak | nieobecne — brak nawet zasady rozstrzygania wątpliwości na korzyść podatnika (art. 2a), mimo że to fundamentalna zasada interpretacyjna |
| II, Rozdz. 1 | Organy podatkowe | 13–14 | 🔴 Brak | nieobecne |
| II, Rozdz. 1a | **Interpretacje przepisów prawa podatkowego** | 14a–14s | 🟢 Dobrze pokryty | `mod-OP-ordynacja-podatkowa` (sekcja 5 "Interpretacje podatkowe", art. 14a, 14d) + `mod-interpretacje-definicje-podatkowe.md` (system interpretacji — mapa, definicje z orzecznictwa NSA, art. 14a, 14d, 14e, 14la) — najlepiej opracowany fragment poza samym postępowaniem odwoławczym |
| II, Rozdz. 1b–1c | Opinia i Rada ws. opodatkowania wyrównawczego (Pillar 2 / GloBE) | nowe | 🔴 Brak | całkowicie nieobecne — temat bardzo nowy (globalny podatek minimalny), zero treści |
| II, Rozdz. 2 | Właściwość organów podatkowych | 15–20r | 🔴 Brak | nieobecne |
| IIa | (uchylony) | 20a–20r | — | nie dotyczy (przepis uchylony) |
| IIb | Współdziałanie (umowa o współdziałanie, porozumienia podatkowe, audyt podatkowy) | 20s–20zr | 🔴 Brak | całkowicie nieobecne — instytucja dla dużych podatników (compliance), zero treści |
| IIc | Porozumienie inwestycyjne | 20zs–20zze | 🔴 Brak | nieobecne |
| III, Rozdz. 1 | Powstawanie zobowiązania podatkowego | 21–24b | 🔴 Brak | nieobecne |
| III, Rozdz. 2 | Odpowiedzialność podatnika, płatnika, inkasenta | 25–32 | 🔴 Brak | nieobecne |
| III, Rozdz. 3 | **Zabezpieczenie wykonania zobowiązań podatkowych** | 33–46 | 🟡 Częściowo | sekcja 9 modułu głównego — art. 33–33g wzmiankowane jako nagłówek sekcji, ale bez rozbicia na przesłanki i tryb (moduł jest tu najkrótszy ze wszystkich sekcji) |
| III, Rozdz. 4 | Terminy płatności | 47–50 | 🔴 Brak | nieobecne |
| III, Rozdz. 5 | Zaległość podatkowa | 51–52 | 🔴 Brak | nieobecne jako osobna instytucja (pojawia się pośrednio przy odpowiedzialności zarządu) |
| III, Rozdz. 6 | **Odsetki za zwłokę i opłata prolongacyjna** | 53–58 | 🟢 Dobrze pokryty | ANEKS modułu głównego — stawki odsetek, kalkulator odsetek, art. 56a, 56b (obniżone/podwyższone stawki) |
| III, Rozdz. 7 | Wygaśnięcie zobowiązań podatkowych | 59–66a | 🔴 Brak | nieobecne |
| III, Rozdz. 7a | Ulgi w spłacie zobowiązań podatkowych (umorzenie, odroczenie, raty) | 67a–67e | 🔴 Brak | całkowicie nieobecne — praktycznie istotny temat (wnioski o rozłożenie na raty/umorzenie), zero treści |
| III, Rozdz. 8 | Przedawnienie | 68–71 | 🟢 Dobrze pokryty | sekcja 4 modułu głównego — art. 70 (zasada 5 lat, zawieszenie §6, przerwanie §4) z powołaniem wyroku TK SK 40/12; rozbudowana 2026-08-08 o nowelizację dot. przedawnienia w postępowaniach GAAR |
| III, Rozdz. 9 | **Nadpłata** | 72–80 | 🟢 Dobrze pokryty | sekcja 4a modułu głównego, wyraźnie oznaczona jako rozbudowana priorytetowo (⭐⭐⭐) |
| III, Rozdz. 10 | Korekta deklaracji | 81–81b | 🟢 Pokryty | sekcja "Ścieżki odwoławcze" — art. 81 (możliwość korekty), 81b (zawieszenie w trakcie postępowania), z praktycznym mechanizmem obniżonych odsetek |
| III, Rozdz. 11 | Deklaracje | 82–86 | 🔴 Brak | nieobecne |
| III, Rozdz. 11a | **Informacje o schematach podatkowych (MDR)** | 86a–86o | 🟡 Częściowo | `mod-interpretacje-definicje-podatkowe.md` sekcja 3 — definicje i kluczowe interpretacje MDR, art. 86a; ale bez pełnego trybu raportowania (terminy, role promotor/korzystający/wspomagający, sankcje KKS za brak raportowania) |
| III, Rozdz. 12 | Rachunki | 87–90 | 🔴 Brak | nieobecne |
| III, Rozdz. 13 | Odpowiedzialność solidarna | 91–92 | 🔴 Brak | nieobecne |
| III, Rozdz. 14 | Prawa i obowiązki następców prawnych i podmiotów przekształconych | 93–106 | 🔴 Brak | nieobecne — istotne przy fuzjach/przekształceniach (powiązanie z luką w KSH Tytuł IV) |
| III, Rozdz. 15 | **Odpowiedzialność podatkowa osób trzecich** | 107–119 | 🔴 Brak wprost z Op | temat pokrewny (odpowiedzialność zarządu) jest opracowany, ale z perspektywy art. 116 Op — patrz niżej |
| IIIa | Przeciwdziałanie unikaniu opodatkowania (GAAR) | 119a–119zfo | 🟡 Częściowo | sekcja 6 modułu głównego — art. 119a (klauzula ogólna) i 119f (definicje) opisane dobrze; art. 119w (opinie zabezpieczające) wzmiankowany; **Rozdziały 2, 3, 5 (postępowanie GAAR, Rada, cofnięcie skutków) nieopracowane** |
| IIIb | Przeciwdziałanie wykorzystywaniu sektora finansowego do wyłudzeń skarbowych (STIR) | 119zg–119zzk | 🔴 Brak | całkowicie nieobecne — mechanizm blokady rachunku bankowego przez Szefa KAS, zero treści mimo poważnych skutków praktycznych |
| IV, Rozdz. 1–2 | Postępowanie podatkowe — zasady ogólne, wyłączenie pracownika/organu | 120–130 | 🔴 Brak | nieobecne |
| IV, Rozdz. 3, 3a | Strona, pełnomocnictwo | 133–138n | 🔴 Brak | nieobecne |
| IV, Rozdz. 4–10 | Załatwianie spraw, doręczenia, wezwania, terminy, udostępnianie akt, wszczęcie postępowania, protokoły i adnotacje | 139–177 | 🔴 Brak | nieobecne |
| IV, Rozdz. 11 | **Dowody** | 180–200 | 🔴 Brak | całkowicie nieobecne — fundamentalny rozdział dla każdego sporu podatkowego (ciężar dowodu, domniemania, czynności dowodowe), zero treści |
| IV, Rozdz. 11a | Rozprawa | 200a–200d | 🔴 Brak | nieobecne |
| IV, Rozdz. 12 | Zawieszenie postępowania | 201–206 | 🔴 Brak | nieobecne |
| IV, Rozdz. 13 | **Decyzje** | 207–215 | 🟢 Pokryty w kontekście odwoławczym | sekcja "Ścieżki odwoławcze" opisuje decyzję jako punkt wyjścia procedury, ale bez treści o elementach decyzji, rygorze natychmiastowej wykonalności |
| IV, Rozdz. 14 | Postanowienia | 216–219 | 🔴 Brak | nieobecne |
| IV, Rozdz. 15 | **Odwołania** | 220–235 | 🟢 Dobrze pokryty | sekcja 3 modułu — art. 223 (termin 14 dni), pełna ścieżka DIAS → WSA → NSA |
| IV, Rozdz. 16 | Zażalenia | 236–239 | 🔴 Brak | nieobecne |
| IV, Rozdz. 16a | Wykonanie decyzji | 239a–239j | 🔴 Brak | nieobecne |
| IV, Rozdz. 17–20 | Wznowienie postępowania, stwierdzenie nieważności, uchylenie/zmiana decyzji ostatecznej, wygaśnięcie decyzji | 240–259b | 🔴 Brak | całkowicie nieobecne — nadzwyczajne tryby wzruszenia decyzji ostatecznych, zero treści |
| IV, Rozdz. 21–23 | Odpowiedzialność odszkodowawcza, kary porządkowe, koszty postępowania | 260–271 | 🔴 Brak | nieobecne |
| V | Czynności sprawdzające | 272–280 | 🔴 Brak | nieobecne — mimo że to najczęstsza, najmniej sformalizowana forma kontaktu podatnika z organem (np. weryfikacja formalna deklaracji) |
| VI | **Kontrola podatkowa** | 281–292 | 🔴 Brak | całkowicie nieobecne — moduł ma za to dobrze opracowaną odpowiedzialność zarządu (art. 116) i GAAR, ale sama kontrola podatkowa (zawiadomienie, czas trwania, prawa kontrolowanego, protokół) nie ma żadnej treści |
| VII | Tajemnica skarbowa | 293–305 | 🔴 Brak | nieobecne |
| VIIa | (w większości uchylony — wymiana informacji podatkowych) | 305a–305o | — | nie dotyczy (przepis w większości uchylony/przeniesiony do odrębnej ustawy) |
| VIII | Przepisy karne | 305p–306 | 🔴 Brak | nieobecne w Op — temat pokrewny pokryty przez KKS w osobnym module DR-03/DR-06 |
| VIIIa | Zaświadczenia | 306a–306n | 🔴 Brak | nieobecne |
| IX | Przepisy przejściowe i końcowe | 307–344 | 🔴 Brak | nie dotyczy w praktyce bieżącej (przepisy historyczne/techniczne), niski priorytet |

Legenda: 🟢 dobrze pokryty · 🟡 częściowo · 🔴 brak

---

## 2. Co dokładnie jest pokryte — synteza

Rzeczywiście dobrze opracowane fragmenty modułu głównego (odzwierciedlające wysoką częstość praktyczną w kancelarii):

- **Terminy i ścieżka odwoławcza** (art. 223, 14-dniowy termin, DIAS → WSA → NSA) — kompletna, praktyczna
- **Przedawnienie zobowiązania podatkowego** (art. 70, z zawieszeniem/przerwaniem i powołaniem wyroku TK) — solidnie opracowane, aktualizowane o nowelizację GAAR z 2026
- **Nadpłata podatku** (art. 72–80) — sekcja oznaczona jako priorytetowo rozbudowana
- **Korekta deklaracji** (art. 81, 81b) — z praktycznym mechanizmem obniżonych odsetek
- **Interpretacje podatkowe** (art. 14a, 14d + moduł satelicki z definicjami z orzecznictwa NSA)
- **GAAR — klauzula ogólna** (art. 119a) — opisana z przykładami technik manipulacji dokumentacją
- **Odpowiedzialność zarządu za zaległości** (art. 116) — osobna sekcja, powiązana z KSH art. 299 (spójność między modułami)
- **Odsetki za zwłokę** — z kalkulatorem

Poza tym moduł zawiera też materiał **spoza samej Op**: sekcja 8 (KKS — czynny żal, art. 16 KKS) to inny akt, podobnie jak część materiału o odpowiedzialności zarządu, która przenika do Prawa upadłościowego.

---

## 3. Podsumowanie i ocena krytyczna

### Co jest mocną stroną
Moduł koncentruje się dokładnie na tych fragmentach Op, które są najczęściej potrzebne w typowej praktyce doradczej i sporowej: terminy, odwołania, przedawnienie, nadpłata, korekta, interpretacje, GAAR, odpowiedzialność zarządu. To rozsądny wybór priorytetów — każdy z tych tematów ma wysoką częstość praktyczną.

### Co jest krytyczną luką
- **Cały Dział IV, Rozdział 11 (dowody, art. 180–200) jest nieobecny.** To fundamentalny brak — właściwie każdy spór podatkowy w toku postępowania rozstrzyga się na etapie dowodowym (ciężar dowodu, dopuszczalność dowodów, domniemania), a system nie ma na ten temat żadnej treści.
- **Kontrola podatkowa (Dział VI, art. 281–292) i czynności sprawdzające (Dział V, art. 272–280) są całkowicie nieopracowane.** To pierwszy kontakt podatnika z organem w zdecydowanej większości spraw — brak treści oznacza, że system nie pomoże np. ocenić, czy kontrola przebiega prawidłowo, jakie są prawa kontrolowanego, czy dotrzymano czasu trwania kontroli.
- **Nadzwyczajne tryby wzruszenia decyzji (wznowienie, nieważność, uchylenie decyzji ostatecznej — art. 240–259b) są nieobecne.** Istotne przy najpoważniejszych sporach, gdy zwykła droga odwoławcza się wyczerpała.
- **Dział IIIb (STIR — blokada rachunku bankowego przez Szefa KAS)** jest całkowicie pominięty mimo poważnych, natychmiastowych skutków praktycznych dla przedsiębiorcy.
- **Ulgi w spłacie zobowiązań (rozłożenie na raty, umorzenie, odroczenie — art. 67a–67e)** — praktyczny temat dla klientów w trudnej sytuacji finansowej, zero treści.
- **GAAR jest pokryty tylko częściowo** — sama klauzula (Rozdział 1) jest opisana, ale procedura jej stosowania (Rozdział 2 — postępowanie), Rada do Spraw Przeciwdziałania Unikaniu Opodatkowania (Rozdział 3) i cofnięcie skutków (Rozdział 5) są nieobecne, mimo że GAAR bez znajomości procedury jest trudny do praktycznego zastosowania.

### Porównanie z innymi zbadanymi aktami
Ordynacja podatkowa plasuje się pomiędzy skrajnościami: nie jest tak fragmentarycznie punktowa jak KPW (gdzie dosłownie 2 przepisy dźwigają cały moduł), ale też nie jest tak dobrze zbalansowana jak KRO. Charakterystyczne jest to, że **pokryte fragmenty są rzeczywiście dobrze opracowane** (nie jednozdaniowe wzmianki jak w KSH) — problem leży w **rozmiarze nieobjętych obszarów**, szczególnie całego postępowania dowodowego i kontrolnego, które w praktyce podatkowej poprzedzają fazę odwoławczą.

---

## 4. Rekomendowana kolejność uzupełniania

1. **Dział IV, Rozdział 11 — dowody (art. 180–200)** — najwyższy priorytet; to etap postępowania decydujący o wyniku sprawy w zdecydowanej większości sporów podatkowych
2. **Dział VI — kontrola podatkowa (art. 281–292)** — pierwszy kontakt z organem, prawa kontrolowanego, przebieg i czas trwania kontroli
3. **Dział V — czynności sprawdzające (art. 272–280)** — najczęstsza, najmniej sformalizowana forma weryfikacji deklaracji
4. **Dział III, Rozdz. 7a — ulgi w spłacie zobowiązań (art. 67a–67e)** — praktyczny temat przy klientach w trudnej sytuacji finansowej
5. **Dział IIIa, Rozdziały 2, 3, 5 — pełna procedura GAAR** — dokończenie już częściowo opracowanej klauzuli ogólnej
6. **Dział IV, Rozdziały 17–20 — nadzwyczajne tryby wzruszenia decyzji** — istotne przy najpoważniejszych sporach po wyczerpaniu zwykłej drogi odwoławczej
7. **Dział IIIb — STIR (blokada rachunku bankowego)** — poważne, natychmiastowe skutki praktyczne, obecnie zero treści
8. **Dział III, Rozdz. 11a — pełny tryb MDR (art. 86a–86o)** — dokończenie definicji o właściwy tryb raportowania i sankcje
