---
module: ustawa-KRK-rejestr-karny
version: "1.0"
verified_on: "2026-12-24"
coverage: "B — kto figuruje, kto uzyskuje informację, tryb i opłata, usunięcie wpisu, wymiana z UE, pracodawca"
source_policy: "RZĄD 1 only"
---

# Krajowy Rejestr Karny — zaświadczenie o niekaralności

**Akt:** KRK (ustawa z 24.05.2000 o Krajowym Rejestrze Karnym) — t.j. Dz.U. 2024 poz. 276 (zm. po t.j.: 2026/252 od 2026-04-03 — art. 6 ust. 1 pkt 10c; 2026/421 od 2026-04-14 — art. 1a, 2, 4, 4b (dodany), 6, 6a, 7, 11, 12, 12a (uchylony), 12b, 12c (dodany), 13, 14, 19, 20, 23, 24, część [z dniem uruchomienia ECRIS-TCN]; 2026/760 od 2026-06-12 — art. 12 ust. 1a, 12c; 2025/1235 od 2026-07-12 — art. 4, 6, 6a, 19 (w brzmieniu nadanym przez art. 6 ustawy 2026/421)).
**Akt:** KK — t.j. Dz.U. 2026 poz. 1342 (zm. po t.j., w mocy: 2026/1466 od 2026-11-21 — art. 42 § 1b, 1c, 2, art. 84 § 2).
**Akt:** KP — t.j. Dz.U. 2026 poz. 1245.
**Akt:** UPZPS (ustawa o przeciwdziałaniu zagrożeniom przestępczością na tle seksualnym i ochronie małoletnich) — t.j. Dz.U. 2026 poz. 110 (zm. po t.j.: 2026/421 od 2026-04-14 — art. 7, 12; 2026/187 [OD 2028-05-19: 2026/187]).
**Akt:** ustawa z 12.04.2018 o zasadach pozyskiwania informacji o niekaralności osób ubiegających się o zatrudnienie i osób zatrudnionych w podmiotach sektora finansowego — t.j. Dz.U. 2025 poz. 566 (zm. 2026/1206 [OD 2027-01-11: 2026/1206]).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. i ustaw zmieniających w ELI 2026-12-24.
**Stan prawny na dzień:** 2026-12-24 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).
**Hasła spraw:** zaświadczenie o niekaralności, zapytanie o karalność, e-KRK, zatarcie skazania a rejestr, pracodawca żąda niekaralności, błąd w rejestrze, karalność za granicą.

⚠️ T.j. z 2024 r. **nie zawiera** zmian z 2026 r. Przepisy z listy zmian czytaj razem z ustawą zmieniającą.

## 1. FAZA 0 — ustal przed odpowiedzią

```
□ Kto pyta: osoba o sobie / pracodawca / podmiot zbiorowy / organ
□ Po co: jaki przepis ustawy wymaga niekaralności i za jakie przestępstwa?
□ Czy skazanie uległo zatarciu (rodzaj kary, data wykonania, okres próby)?
□ Obywatelstwo i kraje pobytu (inne państwo UE, państwo trzecie)
□ Papier czy droga elektroniczna; do jakiego organu lub kraju trafi dokument
□ Praca z dziećmi albo w sektorze finansowym? (osobne ustawy — sekcja 6)
```

## 2. Kto figuruje w Rejestrze (art. 1)

- Prawomocnie skazani za przestępstwa i przestępstwa skarbowe; warunkowo umorzone postępowania; umorzenia z amnestii; obywatele polscy skazani za granicą; środki zabezpieczające; nieletni ze środkami orzeczonymi prawomocnie (ust. 2 pkt 1–6).
- Wykroczenia **tylko przy karze aresztu** (pkt 7) — mandat, grzywna i nagana za wykroczenie nie trafiają do KRK.
- Poszukiwani listem gończym, tymczasowo aresztowani, nieletni w schroniskach (pkt 8–10).
- Podmioty zbiorowe (ust. 3) → `mod-ustawa-odpowiedzialnosc-podmiotow-zbiorowych`.
- Samo toczące się postępowanie i zarzuty nie są podstawą wpisu, jeżeli nie zastosowano aresztu ani listu gończego.

## 3. Kto uzyskuje informację

| Uprawniony | Zakres | Przepis |
|---|---|---|
| każdy o sobie | czy figuruje i treść wszystkich zapisów o nim | art. 7 ust. 1 |
| osoba związana z innym państwem UE (obywatelstwo lub zamieszkanie, także dawne) | wniosek, aby polski Rejestr wystąpił o informację z rejestru tego państwa | art. 7 ust. 1a (od 14.04.2026 nowe brzmienie) |
| obywatel innego państwa UE | informacja obejmuje także dane z rejestru państwa obywatelstwa | art. 20 ust. 1d |
| sądy, prokuratura, Policja, służby, organy administracji | w związku z postępowaniem lub zadaniem ustawowym | art. 6 ust. 1 pkt 1–9 |
| **pracodawca** | tylko w zakresie niezbędnym do zatrudnienia, **gdy z ustawy wynika** wymóg niekaralności, pełni praw publicznych lub uprawnienia do stanowiska, zawodu albo działalności | art. 6 ust. 1 pkt 10 |
| osoba prawna, spółka osobowa | członkowie organów, wspólnicy, prokurenci i kandydaci — gdy ustawa wymaga niekaralności | art. 6 ust. 1 pkt 10a |
| podmiot certyfikujący wykonawców zamówień publicznych | od 12.07.2026 | art. 6 ust. 1 pkt 10b |
| podmioty kluczowe i ważne (cyberbezpieczeństwo) | od 3.04.2026, w granicach zadań z ustawy o KSC | art. 6 ust. 1 pkt 10c |
| organy państw trzecich i UE | umowa lub wzajemność; organy centralne UE: 10 albo 20 dni roboczych | art. 6 ust. 1 pkt 11–13 |

- Informacje uzyskane z rejestru innego państwa UE (art. 4 ust. 1 pkt 5) wolno wykorzystać tylko w postępowaniu, w związku z którym o nie wystąpiono (art. 6a ust. 1; wyjątek dla organów — ust. 2).
- Uzyskanie informacji bez uprawnienia: przestępstwo zagrożone grzywną, ograniczeniem wolności albo pozbawieniem wolności do 2 lat (art. 25).

## 4. Zapytanie, zaświadczenie, opłata

**Tryb (art. 19, 20 i 23):**
1. Wniosek osoby (o sobie) albo zapytanie podmiotu — na piśmie lub elektronicznie.
2. Wskazanie podstawy i zakresu; brak zakresu → informacja o wszystkich zapisach.
3. Braki: 14 dni na uzupełnienie, potem pozostawienie bez rozpoznania.
4. Informacja jest **zaświadczeniem** w rozumieniu działu VII KPA (art. 23).
5. Informacja wydana niezgodnie z zakresem zapytania: żądanie ponownej informacji, bez opłaty; gdy powtarza kwestionowane dane — w formie postanowienia (art. 21b, 24 ust. 2a).

| Sposób | Opłata | Uwagi |
|---|---|---|
| papierowo | **30 zł** | Biuro Informacyjne KRK albo punkt informacyjny przy sądzie; formularz; wydanie po okazaniu dokumentu tożsamości; pełnomocnik z pełnomocnictwem |
| elektronicznie | **20 zł** | konto w systemie; podpis kwalifikowany, zaufany lub osobisty |

- Podstawa opłat: rozporządzenie t.j. Dz.U. 2024 poz. 1339 (§ 3); tryb papierowy: t.j. Dz.U. 2024 poz. 1817; tryb elektroniczny: Dz.U. 2021 poz. 728.
- ⚠️ Nowsze rozporządzenie o trybie elektronicznym (t.j. Dz.U. 2025 poz. 1109) wchodzi w życie dopiero **30.06.2027** (zm. Dz.U. 2026 poz. 716) — nie powołuj go jako obowiązującego.
- ⚠️ Rozporządzenia wydane na podstawie zmienionych art. 12 ust. 3 i art. 21 zachowują moc najdłużej 12 miesięcy od 14.04.2026 (art. 9 ustawy Dz.U. 2026 poz. 421) — od **14.04.2027** sprawdź nowe.
- Zwolnienia: podmioty z art. 6 ust. 1 pkt 1–9 i 11–13; wolontariusze kandydujący na kierowników i wychowawców wypoczynku (art. 24 ust. 1 i 1a). Pracodawca i osoba prywatna płacą.
- Ważność: ustawa o KRK nie ustala terminu ważności zaświadczenia; termin wynika z przepisu lub regulaminu żądającego (np. sektor finansowy: nie starsze niż 3 miesiące).
- Dokument dla zagranicy: osobno sprawdź wymóg apostille lub tłumaczenia.

### Błąd w Rejestrze (art. 18)

- Dane sprzeczne z orzeczeniem lub aktami: postępowanie wyjaśniające zakończone **decyzją** o sprostowaniu; oczywiste omyłki bez postępowania.
- Do wniosku dołącz odpis orzeczenia z klauzulą prawomocności lub postanowienie o zatarciu.

## 5. Usunięcie wpisu

| Podstawa wpisu | Kiedy usunięcie | Przepis |
|---|---|---|
| skazanie | zatarcie z mocy prawa albo zawiadomienie o zatarciu przez sąd, ułaskawieniu, uchyleniu lub stwierdzeniu nieważności orzeczenia | art. 14 ust. 1 KRK |
| warunkowe umorzenie | 6 miesięcy od zakończenia okresu próby | art. 14 ust. 1a KRK, art. 68 § 4 KK |
| środek zabezpieczający | 3 lata od uchylenia lub wykonania | art. 14 ust. 3 KRK |
| areszt, list gończy | po zawiadomieniu o ich ustaniu | art. 14 ust. 4–5 KRK |
| skazanie zagraniczne | po zawiadomieniu od organu państwa skazania | art. 14 ust. 8 KRK |

**Najczęstsze okresy zatarcia (KK):**

| Kara | Okres | Przepis |
|---|---|---|
| pozbawienie wolności | 10 lat od wykonania, darowania lub przedawnienia wykonania; na wniosek po 5 latach, gdy kara nie przekraczała 3 lat | art. 107 § 1–2 |
| ograniczenie wolności | 3 lata | art. 107 § 4 |
| grzywna | rok | art. 107 § 4a |
| odstąpienie od wymierzenia kary | rok od orzeczenia | art. 107 § 5 |
| kara w zawieszeniu | rok od zakończenia okresu próby | art. 76 § 1 |

- Zatarcie nie następuje przed wykonaniem środka karnego, przepadku i środka kompensacyjnego (art. 76 § 2, art. 107 § 6 KK) — **niezapłacona nawiązka lub zakaz w toku blokują zatarcie**.
- Nie zaciera się skazanie na karę pozbawienia wolności bez warunkowego zawieszenia za przestępstwo przeciwko wolności seksualnej i obyczajności, gdy pokrzywdzony miał mniej niż 15 lat (art. 106a KK).
- Po zatarciu skazanie uważa się za niebyłe (art. 106 KK) — można oświadczyć, że nie było się karanym.
- Szczegóły, zbieg skazań (art. 108 KK) i środki karne → `prawo-polskie-v2/krajowe/shared/mod-prawa-obywatelskie-srodki-karne.md`.

## 6. Pracodawca i niekaralność

**Zasada:** bez przepisu ustawy pracodawca nie może żądać zaświadczenia ani oświadczenia o niekaralności.
- Katalog danych kandydata: art. 22¹ § 1–3 KP; inne dane tylko, gdy są niezbędne do uprawnienia lub obowiązku z przepisu prawa (§ 4).
- Dane o skazaniach: tylko pod nadzorem władz publicznych albo gdy pozwala prawo (art. 10 RODO). Zgoda kandydata nie zastępuje podstawy ustawowej: zgoda z art. 22¹ᵃ § 1 KP nie obejmuje danych z art. 10 RODO.
- Naruszenie: skarga do Prezesa UODO, Państwowa Inspekcja Pracy → DR-11 `mod-RODO-szczegolowy`, DR-04 `mod-ustawa-PIP-inspekcja-pracy`.

| Obszar | Kto i co | Podstawa |
|---|---|---|
| praca lub działalność z małoletnimi | pracodawca **przed dopuszczeniem** sprawdza Rejestr Sprawców Przestępstw na Tle Seksualnym; kandydat przedkłada informację z KRK o przestępstwach wskazanych w ustawie | art. 21 ust. 1–3 UPZPS |
| obywatel innego państwa, pobyt za granicą w ostatnich 20 latach | informacja z rejestru karnego państw obywatelstwa i pobytu albo oświadczenie, gdy rejestru lub informacji nie ma | art. 21 ust. 4–8 UPZPS |
| kara: brak sprawdzenia w Rejestrze Sprawców, brak przedłożenia informacji, świadome dopuszczenie osoby skazanej lub wpisanej | areszt, ograniczenie wolności albo grzywna nie niższa niż 1000 zł | art. 23 ust. 2–3, 23a UPZPS |
| sektor finansowy | wybrane stanowiska (mienie, informacje chronione, decyzje o wysokim ryzyku), tylko przestępstwa z listy ustawowej; oświadczenie i informacja z KRK nie starsza niż 3 miesiące; zatrudniony ma 14 dni | art. 3–4 ustawy z 12.04.2018 |
| inne zawody (nauczyciel, ochrona, służba publiczna) | wymóg w ustawie branżowej — wskaż konkretny przepis | ustawa branżowa |

- Wydruk lub dokument trafia do akt osobowych albo dokumentacji działalności (art. 21 ust. 9 UPZPS). Wyjątek dla członka rodziny małoletniego i osoby znanej osobiście rodzicowi: art. 21 ust. 10.

## 7. Wymiana z państwami UE (ECRIS)

- Skazanie obywatela innego państwa UE przekazuje się do państwa obywatelstwa; polski Rejestr przyjmuje dane o obywatelach polskich skazanych w UE (art. 4, 4b; decyzja ramowa 2009/315).
- Skazanie zagraniczne może więc być widoczne w polskim zaświadczeniu; poza postępowaniem karnym pomija się je po okresie z art. 76 § 1 albo 107 KK, liczonym od **uprawomocnienia się orzeczenia** (art. 14a).
- Obywatele państw trzecich (ECRIS-TCN): część przepisów z ustawy Dz.U. 2026 poz. 421 stosuje się dopiero od uruchomienia systemu decyzją Komisji — przed powołaniem sprawdź, czy system działa.

## 8. QUALITY GATE

- [ ] Wskazany konkretny przepis ustawy, z którego wynika wymóg niekaralności.
- [ ] Sprawdzone zatarcie i wykonanie środków karnych oraz kompensacyjnych.
- [ ] Kwoty 30 zł i 20 zł sprawdzone w dniu odpowiedzi.
- [ ] Nie pomylono KRK z Rejestrem Sprawców Przestępstw na Tle Seksualnym ani z KRS.
- [ ] Przepisy zmienione w 2026 r. czytane z ustawą zmieniającą.

## 9. Powiązania

`mod-ustawa-odpowiedzialnosc-podmiotow-zbiorowych`, `mod-KPK-zazalenie-umorzenie-subsydiarny-nakazowe-odszkodowanie`, `mod-KK-art10-odpowiedzialnosc-nieletnich`, DR-04 `mod-KP-prawo-pracy`, DR-07 `mod-ustawa-PZP-certyfikacja-wykonawcow`, DR-11 `mod-KSC-NIS2-cyberbezpieczenstwo-telekom`, DR-02 `mod-ustawa-KRS-rejestr-sadowy`.
