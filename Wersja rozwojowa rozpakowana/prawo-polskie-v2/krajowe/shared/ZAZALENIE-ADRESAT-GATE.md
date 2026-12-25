# ZAZALENIE-ADRESAT-GATE — Obowiązkowa weryfikacja adresata środka zaskarżenia

> **Geneza (2026-07-25):** audyt wykazał, że w całym systemie (69 plików
> wspominających "zażalenie") tylko garstka miała kiedykolwiek wskazany
> adresat — reszta wymieniała "zażalenie"/"odwołanie"/"skargę" WYŁĄCZNIE
> jako nazwę środka na liście, bez informacji DO KOGO. Zamiast ręcznie
> anotować dziesiątki plików (ryzyko: i tak nie objąć wszystkich, i tak
> popełnić błędy przy zgadywaniu specyfiki każdej z 16 dziedzin), ten plik
> jest **twardą bramką** ładowaną przy KAŻDYM sporządzaniu pisma zawierającego
> środek zaskarżenia — wymusza weryfikację adresata NA BIEŻĄCO, niezależnie
> od tego, czy konkretny moduł dziedzinowy go wymienia.

---

> 📌 **Mechanizm siostrzany (dodano 2026-07-27):** ten plik pokrywa
> adresata przy ZASKARŻANIU już wydanego rozstrzygnięcia. Dla
> właściwości sądu/organu przy WNOSZENIU sprawy OD PODSTAW (pozew,
> wniosek) — zob. `prawo-polskie-v2/krajowe/shared/WLASCIWOSC-GATE.md`.

## ZASADA

Nazwa środka zaskarżenia (zażalenie/odwołanie/skarga/sprzeciw/zarzuty)
**nigdy nie przesądza adresata**. Przed wydaniem JAKIEGOKOLWIEK pisma
zawierającego taki środek, ustal i wskaż w piśmie:

```
□ Do KOGO wnosi się środek (organ/sąd rozpoznający)
□ ZA POŚREDNICTWEM kogo się go wnosi (jeśli dotyczy — większość
  systemów administracyjnych i część KPC wymaga pośrednictwa organu
  I instancji, mimo że rozpoznaje go inny podmiot)
□ Czy to środek DEWOLUTYWNY (do organu/sądu WYŻSZEGO/ZEWNĘTRZNEGO)
  czy NIEDEWOLUTYWNY / "poziomy" (do innego składu/organu TEGO SAMEGO
  szczebla, albo do tego samego organu który wydał rozstrzygnięcie)
```

**NIE zakładaj domyślnie "instancji wyższej"** — to najczęstszy błąd
wykryty w audycie. Poniższa tabela to PUNKT STARTOWY (nie wyczerpujący
katalog) rozpoznanych dotąd wzorców — każdy WYMAGA potwierdzenia
aktualnym brzmieniem ustawy dla konkretnego postanowienia/decyzji,
którego dotyczy sprawa.

## ROZPOZNANE DOTĄD WZORCE (uzupełniaj w miarę audytu kolejnych dziedzin)

| Reżim | Środek | Wzorzec adresata | Źródło/zweryfikowano |
|---|---|---|---|
| KPC | Zażalenie na katalog zamknięty art. 394 §1 (m.in. zwrot pozwu, zawieszenie post., postanowienia kończące sprawę) oraz przepisy szczególne | **Dewolutywne** — sąd II instancji | `prawo-polskie-v2/krajowe/shared/terminy.md`, 2026-07-25 |
| KPC | Zażalenie na odmowę zwolnienia od kosztów, odmowę pełnomocnika z urzędu, oddalenie wniosku o wyłączenie sędziego (strony) | **Poziome** — inny skład tego samego sądu (art. 394¹ᵃ §1 / 394² §1 i §1¹ KPC) | `prawo-polskie-v2/krajowe/shared/terminy.md`, `dr-01/mod-USP`, 2026-07-25 |
| KPC | Oddalenie żądania wyłączenia zgłoszonego przez SAMEGO sędziego | **Niezaskarżalne** — zażalenie nie przysługuje | uchwała SN z 20.06.1969, III CZP 33/69 (tekstu brak w bazie SN; data i teza potwierdzone cytowaniem: I ACa 522/24 (SAOS), 2026-12-23) |
| KPC | Zażalenie na postanowienie SĄDU I INSTANCJI co do nadania klauzuli wykonalności (art. 795 §1) | ⛔ **PUŁAPKA REDAKCYJNA**: literalne brzmienie §2¹ mówi "sąd drugiej instancji", ALE **SN, uchwała 3 sędziów Izby Cywilnej z 20.08.2021, III CZP 58/20** rozstrzygnęła, że to zażalenie jest **POZIOME** — rozpoznaje je INNY SKŁAD TEGO SAMEGO sądu (rejonowego albo okręgowego — tego, który orzekał o klauzuli w I instancji), NIE sąd okręgowy jako II instancja. Uzasadnienie SN: postępowanie klauzulowe jako część postępowania egzekucyjnego zawiera lex specialis (art. 767⁴ §1¹ KPC) względem ogólnych reguł o zażaleniach, a "sąd drugiej instancji" w art. 795 §2¹ (dodanym ustawą z 10.07.2015) to POZOSTAŁOŚĆ, której nowelizacja z lipca 2019 r. nie dostosowała; przepis określa sposób orzekania, nie właściwość. Zażalenie wnosi się ZA POŚREDNICTWEM sądu, który wydał postanowienie (NIE bezpośrednio do adresata). Termin: TYDZIEŃ (7 dni), bieg liczony różnie dla wierzyciela/dłużnika (art. 795 §2 zd. 1-3). WYJĄTEK: gdy postanowienie o klauzuli wydał PIERWSZY RAZ sąd DRUGIEJ instancji (nie I) — zażalenie NIE PRZYSŁUGUJE w ogóle (tak praktyka opisana w uzasadnieniu postanowienia TK z 30.05.2012, SK 17/10; TK umorzył postępowanie i nie orzekł co do istoty — sprawdź wobec aktualnego brzmienia KPC) | zweryfikowano online 2026-08-20 (F-13, dr-02 priorytet — prawo.pl cytujący SN III CZP 58/20, arslege.pl, lexlege.pl, nakaz-zaplaty.pl, sip.lex.pl — 5 źródeł zgodnych) |
| KPC | Skarga na czynności komornika (art. 767) | Wnosi się **do komornika**, który przekazuje do sądu rejonowego (zawsze sąd siedziby kancelarii komornika, także przy wyborze komornika — art. 767 § 1 zd. 3) | `prawo-polskie-moduly-v1/krajowe/pisma-proste-v2/references/SPL-skarga-komornik.md`, 2026-07-25 |
| KPK | Zażalenie na odmowę wszczęcia (art. 306 § 1) / umorzenie (art. 306 § 1a) śledztwa lub dochodzenia | **Dewolutywne do sądu** (umorzenie dochodzenia z wpisem do rejestru przestępstw: do prokuratora nadzorującego, który przy nieuwzględnieniu kieruje je do sądu — art. 325e § 4; ponowne umorzenie lub odmowa po uchyleniu przez sąd: tylko do prokuratora nadrzędnego — art. 330 § 2) — sąd właściwy do rozpoznania sprawy (art. 465 § 2 KPK: zasada dla wszystkich postanowień prokuratora, nie wyjątek); WYJĄTEK: sprawy z oskarżenia prywatnego, odmowa/umorzenie z powodu braku interesu społecznego — prokurator nadrzędny (art. 465 § 2a); postanowienie prowadzącego postępowanie, który nie jest prokuratorem — prokurator nadzorujący (art. 465 § 3); termin 7 dni (art. 460); wnosi się na piśmie za pośrednictwem organu, który wydał postanowienie (art. 428 § 1 w zw. z art. 465 § 1). Art. 306 § 2 KPK jest uchylony — nie powołuj | KPK t.j. Dz.U. 2026 poz. 490 (ELI 2026-12-16; zm. po t.j. nie obejmują art. 306, 460, 465) |
| KPA | Odwołanie / zażalenie na decyzję/postanowienie | **Dewolutywne, ale za pośrednictwem** — do organu wyższego stopnia, ZA POŚREDNICTWEM organu, który wydał rozstrzygnięcie (art. 129 §1 / art. 144 w zw. z art. 129 §1 KPA; zażalenie tylko gdy kodeks tak stanowi — art. 141 §1), chyba że autokontrola (art. 132 KPA). WYJĄTEK **niedewolutywny**: decyzja ministra lub SKO w I instancji → wniosek o ponowne rozpatrzenie sprawy do tego samego organu (art. 127 §3 KPA) | `pisma-procesowe-v3/modules/MOD-ADMIN.md`, 2026-07-25 |
| UPEA | Zażalenie na postanowienie w postępowaniu egzekucyjnym w administracji | **Dewolutywne, za pośrednictwem** — do organu odwoławczego, ZA POŚREDNICTWEM organu, który wydał postanowienie (art. 17 § 1 UPEA); WYJĄTKI: postanowienia wierzyciela w sprawie zarzutów, dla którego organem wyższego stopnia jest minister albo który nie ma organu wyższego stopnia (art. 17 § 1a w brzmieniu od 28.10.2026), oraz postanowienia organów nadzoru i Szefa KAS w I instancji (art. 17 § 1b) — do tego samego organu, odpowiednio art. 127 § 3 KPA, 7 dni; na czynność egzekucyjną służy skarga do organu egzekucyjnego w 7 dni (art. 54); na oszacowanie ruchomości przy zajęciu służy nie zażalenie, lecz skarga do organu egzekucyjnego w terminie 7 dni od doręczenia odpisu protokołu (art. 99 § 2 UPEA) | zweryfikowano online 2026-07-25 (arslege.pl, gov.pl/web/kas) |
| UPEA | Zarzuty w egzekucji (art. 33) | Wnosi się do **wierzyciela za pośrednictwem organu egzekucyjnego** (nie do "sądu" ani wprost do organu odwoławczego) | zweryfikowano online 2026-07-25 |
| Prawo budowlane | Zażalenie na postanowienie organu nadzoru budowlanego (m.in. art. 71a — opłata legalizacyjna; szerzej: postanowienia PINB/WINB, na które zażalenie przewidują KPA lub Prawo budowlane) | **Dewolutywne, za pośrednictwem** — do Wojewódzkiego Inspektora Nadzoru Budowlanego (WINB), jeżeli postanowienie wydał Powiatowy Inspektor Nadzoru Budowlanego (PINB, zwykły przypadek); do Głównego Inspektora Nadzoru Budowlanego (GINB), jeżeli wydał WINB. Za pośrednictwem organu, który wydał postanowienie, termin 7 dni. Wniesienie NIE wstrzymuje wykonania (art. 143 KPA) | zweryfikowano online 2026-08-21 (F-13 — biznes.gov.pl ×2, WINB Wrocław [bip-e.pl], legalnabudowa.pl, budowlaneabc.gov.pl [MRiT], prawo-budowlane.info — 6 źródeł zgodnych) |
| Prawo restrukturyzacyjne (art. 200) | Zażalenie na postanowienie SĘDZIEGO-KOMISARZA w postępowaniu restrukturyzacyjnym | **Dewolutywne** — sąd restrukturyzacyjny jako sąd DRUGIEJ INSTANCJI | zweryfikowano online 2026-08-21 (F-13 — lexlege.pl, arslege.pl) |
| Prawo restrukturyzacyjne (art. 200 ust. 1a) | Zażalenie na postanowienie SĄDU restrukturyzacyjnego (⚠️ zatwierdzenie układu, art. 165 ust. 7 — 2 tygodnie — jest na liście WYJĄTKÓW: sąd II instancji) | ⛔ **PUŁAPKA REDAKCYJNA identyczna z art. 795 KPC**: domyślnie **POZIOME** — rozpoznaje TEN SAM sąd restrukturyzacyjny w INNYM SKŁADZIE, NIE sąd wyższej instancji — WYJĄTEK (wtedy dewolutywne, sąd II instancji w składzie 3 sędziów zawodowych): enumeratywna lista postanowień wskazanych w art. 200 ust. 1a in fine (m.in. art. 30 ust. 5, art. 331 ust. 4, art. 332 ust. 3) — SPRAWDŹ czy konkretne postanowienie jest na tej liście, zanim założysz domyślną regułę | zweryfikowano online 2026-08-21 (F-13 — lexlege.pl, arslege.pl ×2) |
| Prawo upadłościowe (art. 222) | Zażalenie na postanowienie SĘDZIEGO-KOMISARZA w postępowaniu upadłościowym | **Dewolutywne** — sąd upadłościowy jako sąd DRUGIEJ INSTANCJI; WYJĄTEK: upomnienie lub grzywna wobec syndyka (art. 172 ust. 1) — zwykły sąd II instancji, w składzie trzech sędziów (art. 222 ust. 1a) | zweryfikowano online 2026-08-21 (F-13 — lexlege.pl, arslege.pl, standardyprawa.pl) |
| Prawo upadłościowe (art. 222 ust. 1a) | Zażalenie na postanowienie SĄDU upadłościowego wydane po ogłoszeniu upadłości (przed ogłoszeniem stosuje się art. 33 ust. 1a: zażalenia na postanowienia kończące postępowanie, o zatwierdzeniu warunków sprzedaży, o zabezpieczeniu majątku oraz o wynagrodzeniu tymczasowego nadzorcy sądowego i zarządcy przymusowego rozpoznaje sąd drugiej instancji w składzie trzech sędziów zawodowych) | ⛔ **BLIŹNIACZA PUŁAPKA** co przy restrukturyzacyjnym: domyślnie **POZIOME** — inny skład TEGO SAMEGO sądu upadłościowego, NIE sąd wyższej instancji — WYJĄTEK (dewolutywne): enumeratywna lista w art. 222 ust. 1a in fine (m.in. **art. 172** — odwołanie/upomnienie/grzywna na syndyka; art. 163 ust. 4; art. 166 ust. 6; art. 362 ust. 1; art. 368; art. 370a-f) — SPRAWDŹ listę przed założeniem domyślnej reguły | zweryfikowano online 2026-08-21 (F-13 — lexlege.pl, arslege.pl, standardyprawa.pl) |

## PROCEDURA PRZY KAŻDYM UŻYCIU

1. Zidentyfikuj DOKŁADNIE, jakiego postanowienia/decyzji dotyczy środek
   (nie tylko "zażalenie" ogólnie — art. 394 §1 KPC i art. 394¹ᵃ §1 KPC
   to RÓŻNE katalogi dla RÓŻNYCH postanowień).
2. Sprawdź, czy powyższa tabela już rozpoznała ten dokładny przypadek.
3. Jeśli NIE — `web_search` z konkretnym postanowieniem/decyzją +
   "zażalenie/odwołanie" + "adresat"/"do kogo"/"za pośrednictwem", zamiast
   zgadywać na podstawie ogólnego wzorca z innej dziedziny.
4. W piśmie zawsze wypisz jawnie: adresata w nagłówku ORAZ (jeśli
   dotyczy) instrukcję "za pośrednictwem [organ]".
5. Po weryfikacji, rozważ DOPISANIE nowego wiersza do tabeli powyżej —
   ten plik ma rosnąć wraz z kolejnymi rozpoznanymi dziedzinami zamiast
   pozostać przy stanie z dnia utworzenia.

## REJESTRACJA

Ten plik jest ładowany jako HARD GATE przez:
- `pisma-proste-v2/SKILL.md` (KROK 9d — PROCEDURAL CORE SHARED)
- `pisma-procesowe-v3/SKILL.md` (sekcja PROCEDURAL CORE SHARED)

zawsze, gdy pismo dotyczy zażalenia, odwołania, sprzeciwu, zarzutów lub
skargi — niezależnie od tego, czy moduł dziedzinowy (DR-xx) wymienia
adresata czy nie.
