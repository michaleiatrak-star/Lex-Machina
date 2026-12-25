# mod-KC-ubezpieczenia

**Akt:** KC — t.j. Dz.U. 2026 poz. 795 (zm. 2026/507 [OD 2028-11-01: 2026/507] — art. 860 § 3–4, umowa spółki cywilnej przez CEIDG; nie dotyczy przepisów modułu).
**Akt:** UbezpObow (ustawa o ubezpieczeniach obowiązkowych) — t.j. Dz.U. 2026 poz. 783.
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-11-14 (terminy i progi: W-1).
**Stan prawny na dzień:** 2026-11-14 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Status:** moduł klasy kancelaryjnej — poziom DR-03

**Źródło weryfikacji:** KC art. 805–834 — Dz.U. 2026 poz. 795 t.j. | Ustawa o ubezpieczeniach obowiązkowych — Dz.U. 2026 poz. 783 t.j.
**Data weryfikacji online:** 2026-06-05
**Korekta 2026-10-03:** STRATEGIA, pkt 5 — usunięto błędny jednolity 3-letni termin „z art. 819 KC” dla pozwu poszkodowanego (sprzeczny z tabelą TERMIN PRZEDAWNIENIA tego modułu: roszczenie z OC podlega art. 819 § 3, nie § 1) oraz błędny moment rozpoczęcia biegu („zakończenie postępowania likwidacyjnego” — ustawa wiąże go z otrzymaniem pisemnego oświadczenia ubezpieczyciela, art. 819 § 4). ✅ [VER: api.sejm.gov.pl ELI DU/2026/795, 2026-10-03]
**ZASADA:** Każde brzmienie przepisu przed powołaniem → isap.sejm.gov.pl

---

## FAZA 0 — INTAKE

```
□ Jaki rodzaj ubezpieczenia: OC komunikacyjne / OC ogólne / AC / majątkowe / na życie?
□ Czy zdarzenie jest objęte ochroną według polisy?
□ Data zdarzenia — czy w okresie ubezpieczenia?
□ Czy zgłoszono szkodę? Kiedy? Jaka decyzja ubezpieczyciela?
□ Czy odwołano się od decyzji?
□ Jakie jest roszczenie: odszkodowanie / zadośćuczynienie / renta?
□ Termin przedawnienia — kiedy upływa?
```

---

## UMOWA UBEZPIECZENIA — PODSTAWY (art. 805 KC)

> ⚠️ Brzmienie — weryfikuj w aktualnym KC w ELI (RZĄD 1).

```
Obowiązki ubezpieczyciela: zapłata świadczenia (odszkodowanie / suma ubezpieczenia)
  w razie zajścia wypadku ubezpieczeniowego objętego zakresem ochrony

Obowiązki ubezpieczającego: zapłata składki

ZASADA INDEMNIZACJI: odszkodowanie nie może przekroczyć szkody (nie źródło zysku)
  → w ubezpieczeniu szkody strony mogą umówić się inaczej (art. 824¹ § 1 KC); ubezpieczenia na życie — suma
    ubezpieczenia, nie odszkodowanie
```

---

## OC KOMUNIKACYJNE — QUICK CHECK

> **Podstawa:** Ustawa o ubezpieczeniach obowiązkowych — Dz.U. 2026 poz. 783 t.j.
> ⚠️ Weryfikuj aktualne przepisy w ELI (RZĄD 1) przed każdą sprawą.

```
Ubezpieczenie obowiązkowe: każdy posiadacz pojazdu

Szkoda rzeczowa (mienie):
  Ubezpieczyciel sprawcy zobowiązany do naprawienia szkody
  Kosztorys vs faktura za naprawę — weryfikuj aktualną linię orzeczniczą SN

Szkoda osobowa (OC komunikacyjne):
  → Odszkodowanie: koszty leczenia, utracone dochody, koszty opieki
  → Zadośćuczynienie: krzywda (ból, cierpienie, trwałe następstwa)
  → Renta: całkowita LUB CZĘŚCIOWA utrata zdolności do pracy zarobkowej albo zwiększone potrzeby, albo zmniejszone
    widoki powodzenia na przyszłość (art. 444 § 2 KC)

Termin na likwidację szkody:
  → 30 dni od zgłoszenia (podstawowy)
  → gdy wyjaśnienie w 30 dni niemożliwe: 14 dni od dnia, w którym przy należytej staranności było możliwe, najpóźniej
    90 dni od zawiadomienia (dłużej tylko, gdy ustalenie zależy od postępowania karnego lub cywilnego);
    bezsporną część i pisemne przyczyny zwłoki — zawsze w 30 dni (art. 14 ust. 2)
  ⚠️ Weryfikuj aktualne terminy w ustawie o ubezpieczeniach obowiązkowych w ELI (RZĄD 1).

Termin przedawnienia roszczeń z OC: jak dla roszczenia wobec sprawcy (art. 819 § 3 KC) —
  3 lata od dowiedzenia się o szkodzie i sprawcy, max 10 lat od zdarzenia (art. 442¹ § 1)
  ⛔ szkoda na osobie — granica 10 lat nie obowiązuje (§ 3), a u małoletniego przedawnienie nie skończy się przed
  upływem 2 lat od pełnoletności (§ 4); 20 lat — zbrodnia lub występek (§ 2)
```

---

## ODMOWA WYPŁATY / ZANIŻONE ODSZKODOWANIE — ŚCIEŻKA

```
Decyzja odmowna / zaniżona
  ↓
Reklamacja do UBEZPIECZYCIELA (30 dni, sprawy skomplikowane 60; brak odpowiedzi — art. 8 ustawy o reklamacjach)
  ↓
Wniosek o interwencję do Rzecznika Finansowego (RF) — klient będący osobą fizyczną:
  https://rf.gov.pl
  ↓ brak satysfakcji
Pozew do sądu — właściwość miejscowa:
  OC posiadaczy pojazdów: WYŁĄCZNIE sąd miejsca zamieszkania/siedziby poszkodowanego albo miejsca zdarzenia;
    ogólna tylko w braku tych podstaw (art. 34a ustawy o ubezpieczeniach obowiązkowych)
  inne obowiązkowe: ogólna albo miejsce zamieszkania/siedziby poszkodowanego lub uprawnionego (art. 20 ust. 1)
  ⚠️ pozew tylko przeciw sprawcy przy obowiązkowym OC: konieczne PRZYPOZWANIE zakładu ubezpieczeń; tak samo UFG i PBUK (art. 20 ust. 2)
  dobrowolne: ogólna albo miejsce zamieszkania/siedziby ubezpieczającego, ubezpieczonego lub uprawnionego
    (art. 10 ustawy o działalności ubezpieczeniowej i reasekuracyjnej)
  LUB
Wniosek o polubowne postępowanie przy RF
```

---

## TASK FORCE — ZANIŻONE ODSZKODOWANIE ZA POJAZD

```
□ Czy ubezpieczyciel naliczył amortyzację części? → sprawdź aktualne orzecznictwo SN
  (zakaz amortyzacji — weryfikuj)
□ Czy wycena oparta na cenach z giełdy złomowej / zaniżonych?
□ Czy koszt najmu pojazdu zastępczego uwzględniony?
□ Czy pokryto koszty holowania i parkingu?
□ Kosztorys vs faktura — ubezpieczyciel musi uwzględnić faktyczny koszt naprawy
  (zasada pełnego odszkodowania — art. 361 §2 KC)
```

---

## TERMIN PRZEDAWNIENIA ROSZCZEŃ Z UBEZPIECZEŃ

| Roszczenie | Termin | Podstawa |
|---|---|---|
| Z umowy ubezpieczenia (ogólny) | 3 lata | art. 819 § 1 KC |
| Poszkodowany → ubezpieczyciel OC | termin właściwy dla roszczenia wobec sprawcy (delikt albo kontrakt) | art. 819 § 3 KC |
| — delikt | 3 lata od wiedzy / max 10 lat od zdarzenia | art. 442¹ § 1 KC |
| ⛔ — szkoda na osobie | nie kończy się wcześniej niż 3 lata od wiedzy — **granica 10 lat nie obowiązuje** | art. 442¹ § 3 KC |
| — szkoda ze zbrodni/występku | 20 lat od popełnienia przestępstwa | art. 442¹ § 2 KC |
| Zgłoszenie roszczenia lub zdarzenia ubezpieczycielowi | **przerywa** bieg; biegnie na nowo od doręczenia **pisemnego** oświadczenia ubezpieczyciela o przyznaniu lub odmowie | art. 819 § 4 KC |

✅ [VER] RZĄD 1 2026-09-16f — art. 819 i 442¹ KC (`Dz.U. 2026 poz. 795`).

---

## WERYFIKACJA ONLINE

```
web_search: "OC komunikacyjne ustawa ubezpieczenia obowiązkowe isap.sejm.gov.pl Dz.U. 2026 poz. 783"
web_search: "amortyzacja części OC komunikacyjne orzecznictwo SN 2025 2026"
web_search: "zadośćuczynienie wypadek komunikacyjny kryteria SN orzecznictwo"
web_search: "Rzecznik Finansowy reklamacja ubezpieczenie rf.gov.pl"
```

---

## ŁĄCZ Z

| Sytuacja | Skill / Moduł |
|---|---|
| Pozew o odszkodowanie | `pisma-procesowe-v3` |
| Orzecznictwo SN ubezpieczenia | `orzeczenia-sadowe-v2` |
| Wycena szkody (dowody) | `analizator-dowodow-v3` |
| Odpowiedzialność cywilna sprawcy | `mod-KC-cywilne-zobowiazania-odpowiedzialnosc` |

---

## ŹRÓDŁA ONLINE

- KC: https://eli.gov.pl/eli/DU/2026/795/ogl
- Ustawa o ubezpieczeniach obowiązkowych: https://eli.gov.pl/eli/DU/2026/783/ogl
- Rzecznik Finansowy: https://rf.gov.pl
- UFG (fundusz gwarancyjny): https://www.ufg.pl

---

## ACTIO DIRECTA I REGRES

```
ACTIO DIRECTA (art. 822 §4 KC):
  → Poszkodowany może pozwać ubezpieczyciela sprawcy BEZPOŚREDNIO
  → Bez konieczności pozywania sprawcy
  → Możliwe łączenie: ubezpieczyciel + sprawca jako pozwani, ale NIE solidarnie — brak podstawy z art. 369 KC;
    żądaj zasądzenia z zastrzeżeniem, że spełnienie przez jednego zwalnia drugiego

REGRES UBEZPIECZYCIELA (art. 43 ustawy o ubezpieczeniach obowiązkowych):
  Ubezpieczyciel po wypłacie z OC ppm może żądać zwrotu od KIERUJĄCEGO, gdy:
  → Wyrządził szkodę umyślnie
  → Był w stanie po użyciu alkoholu/środków odurzających
  → Zbiegł z miejsca zdarzenia
  → Wszedł w posiadanie pojazdu wskutek przestępstwa
  → Nie posiadał uprawnień do prowadzenia pojazdu (poza ratowaniem życia lub mienia albo pościgiem bezpośrednio po przestępstwie)
  ⚠️ Weryfikuj aktualny katalog w ustawie o ubezpieczeniach obowiązkowych w ELI (RZĄD 1).
```

---

## AC — WYŁĄCZENIA TYPOWE

```
Typowe wyłączenia w OWU AC (weryfikuj konkretną polisę!):
  → Umyślne działanie ubezpieczonego
  → Rażące niedbalstwo — wyłącza odszkodowanie z mocy ustawy, chyba że umowa/OWU stanowi inaczej albo zapłata
    odpowiada względom słuszności (art. 827 § 1 KC)
  → Brak ważnego badania technicznego
  → Jazda bez prawa jazdy
  → Alkohol / środki odurzające

⚠️ Klauzule AC mogą być abuzywne — kontrola indywidualna z art. 385¹ KC i decyzje Prezesa UOKiK o uznaniu postanowienia
   za niedozwolone (art. 23a–23d ustawy o ochronie konkurencji i konsumentów); dawny rejestr z art. 479⁴⁵ KPC stosowano
   najdłużej do kwietnia 2026 (10 lat, art. 9 ustawy Dz.U. 2015 poz. 1634) — dziś tylko argument pomocniczy
⚠️ Zawsze czytaj OWU łącznie z polisą — warunki szczególne mogą modyfikować OWU.
```

---

## MAPA POSTĘPOWAŃ UBEZPIECZENIOWYCH

```
1. Zgłoszenie szkody do ubezpieczyciela
   ↓ [30 dni; potem 14 dni od wyjaśnienia okoliczności — OC obowiązkowe najpóźniej 90 dni (art. 14 ustawy),
      ubezpieczenia dobrowolne (AC, mienie, życie): art. 817 KC, bez limitu 90 dni]
2. Decyzja → odmowa / zaniżenie / opóźnienie
   ↓
3. Odwołanie wewnętrzne (30 dni na odpowiedź; 60 dni — złożone sprawy)
   → Obowiązkowe przed wnioskiem do Rzecznika Finansowego
   ↓
4. Rzecznik Finansowy (rf.gov.pl) — BEZPŁATNE postępowanie interwencyjne
   → Rzecznik może zwrócić się o ponowne rozpatrzenie sprawy — stanowisko NIE wiąże zakładu (art. 27 pkt 2 ustawy
     o reklamacjach); postępowanie pozasądowe — odrębny, płatny wniosek (art. 35–38)
   ↓
5. Pozew cywilny do sądu
   → SR do 100 000 zł / SO powyżej
```


---

## QUALITY GATE

- [ ] Aktualny tekst t.j. aktu zweryfikowany w ISAP?
- [ ] Stan prawny właściwy temporalnie (na dzień zdarzenia i na dzień orzekania)?
- [ ] Każda przesłanka ma przypisany dowód?
- [ ] Termin nie upłynął?
- [ ] Właściwy organ / sąd wskazany?
- [ ] Ryzyka formalne i dowodowe ocenione?
- [ ] Brzmienie przepisów pobrane ze źródeł, nie z pamięci modelu?

## OUTPUT

Wynik pracy modułu:
1. Stan faktyczny;
2. Stan prawny i źródła (Dz.U. z ISAP);
3. Kwalifikacja trybu i właściwość;
4. Terminy (obliczone, z datami granicznymi);
5. Przesłanki (spełnione / wątpliwe / niespełnione);
6. Matryca dowodowa (teza → dowód → siła → luka);
7. Zarzuty i kontrargumenty;
8. Analiza ryzyk;
9. Strategia (wariant podstawowy + ewentualny);
10. Rekomendacja + kolejne kroki;
11. Kontrola ISAP/temporalności.

---

## STRATEGIA

### Perspektywa poszkodowanego / ubezpieczonego

1. Zgłoś szkodę na piśmie z kompletną dokumentacją — od daty zgłoszenia biegnie termin ubezpieczyciela.
2. Odwołaj się wewnętrznie zanim złożysz wniosek do Rzecznika Finansowego (warunek przed RF w sporach konsumenckich).
3. Nie akceptuj propozycji wypłaty bez zastrzeżenia prawa do dochodzenia dalszych roszczeń.
4. Zbierz wszystkie dowody szkody PRZED akceptacją ugody z ubezpieczycielem.
5. Pozew: wnieść przed upływem terminu przedawnienia właściwego dla RODZAJU roszczenia:
   - **umowa własna** (AC, NNW, ubezpieczenie na życie) → 3 lata (art. 819 § 1 KC);
   - **poszkodowany → ubezpieczyciel OC** → termin przewidziany dla roszczenia wobec sprawcy (art. 819 § 3 KC): przy czynie niedozwolonym art. 442¹ KC (3 lata od wiedzy, max 10 lat od zdarzenia; szkoda na osobie — nie wcześniej niż 3 lata od wiedzy, § 3; zbrodnia/występek — 20 lat, § 2), przy odpowiedzialności kontraktowej — termin ogólny (art. 118 KC); szczegóły: tabela TERMIN PRZEDAWNIENIA wyżej;
   - ⛔ **zgłoszenie** roszczenia lub zdarzenia ubezpieczycielowi przerywa bieg; biegnie on na nowo od dnia, w którym zgłaszający **otrzymał na piśmie** oświadczenie ubezpieczyciela o przyznaniu lub odmowie świadczenia (art. 819 § 4 KC) — NIE od „zakończenia postępowania likwidacyjnego”. Po kolejnej pisemnej decyzji (np. po odwołaniu) — liczyć od jej otrzymania.
   ✅ [VER: api.sejm.gov.pl ELI DU/2026/795 — art. 118, 442¹, 819, 2026-10-03]

## UBEZPIECZENIE NA ŻYCIE — PEŁNA ANALIZA (dodano 2026-07-27, na żądanie
użytkownika, zweryfikowane: rankomat.pl, sn.pl [orzeczenia bezpośrednio],
standardyprawa.pl, dobrapolisanazycie.pl, eventum.com.pl — 6+ źródeł)

### Podstawa prawna i konstrukcja
```
Art. 829 KC — przedmiot: życie lub dożycie oznaczonego wieku
Art. 831 KC — świadczenie NIE wchodzi do masy spadkowej, jeśli
  wskazano UPOSAŻONEGO — wypłata NASTĘPUJE BEZPOŚREDNIO do uposażonego,
  z pominięciem procedury spadkowej (ważne: wierzyciele spadkodawcy NIE
  mają dostępu do tych środków, w przeciwieństwie do zwykłego spadku)
Art. 833 KC — SAMOBÓJSTWO ubezpieczonego: zakład ubezpieczeń zwolniony
  z odpowiedzialności, JEŚLI nastąpiło w ciągu 2 LAT od zawarcia umowy
  (karencja ustawowa) — po tym okresie samobójstwo nie zwalnia zakładu ze świadczenia;
  umowa lub OWU mogą SKRÓCIĆ termin, najwyżej do 6 miesięcy — sprawdź OWU
```

### Uposażony — mechanizm
```
Uposażony: osoba wskazana przez ubezpieczającego, otrzymuje świadczenie
  Z POMINIĘCIEM dziedziczenia — może być dowolna osoba, NIE musi być
  spadkobiercą ani członkiem rodziny
Brak wskazania uposażonego / uposażony zmarł przed ubezpieczonym →
  świadczenie dla UPOSAŻONEGO ZASTĘPCZEGO (jeśli wskazany w umowie) →
  w braku obu → NAJBLIŻSZEJ RODZINIE ubezpieczonego w kolejności z OWU, chyba że
  umówiono się inaczej (art. 832 § 2) — NIE wchodzi do masy spadkowej
Wskazanie bezskuteczne także wtedy, gdy uposażony umyślnie przyczynił się do śmierci
  ubezpieczonego (art. 832 § 1)
Możliwość WIELU polis → uposażeni mogą otrzymać PODWÓJNE (lub więcej)
  świadczenie, jeśli ubezpieczony miał kilka niezależnych polis (np.
  grupowa w pracy + indywidualna) — każda wypłacana OSOBNO
```

### Karencja na samobójstwo — niuanse i SPORNE orzecznictwo
```
⚠️ Zdarzenie z art. 833 KC określane jako "śmierć samobójcza" — sądy
KONSEKWENTNIE stoją po stronie uposażonych: zakład NIE MOŻE
przekwalifikować przyczyny zgonu na "chorobę" (np. depresję) tylko po
to, by ominąć zasadę z art. 833 KC i zastosować inne wyłączenie z OWU
(wyrok SA Białystok, I ACa 696/18) — przyczyną śmierci jest WYŁĄCZNIE
samobójstwo, nie choroba je poprzedzająca.

⚠️ ROZBIEŻNE ORZECZNICTWO SN: LICZENIE 2-LETNIEGO TERMINU przy kolejnych umowach z zachowaniem
ciągłości ochrony (ubezpieczenie grupowe pracownicze):
  - Wyrok SN z 3.11.2022, II CSKP 82/22: termin biegnie od dnia
    następującego po dniu, w którym pracownik PO RAZ PIERWSZY wyraził
    zgodę na objęcie ochroną i nieprzerwanie z niej korzysta — NIE od
    nowa od każdej kolejnej umowy (korzystne dla uposażonych)
  - Wyrok SN z 12.01.2023, II CSKP 704/22: ODMIENNIE — termin „należy
    liczyć od zawarcia umowy ubezpieczenia”, z której wywodzone jest
    roszczenie, a nie od umowy wcześniejszej, choćby potocznie była jej
    kontynuacją (zmiana ubezpieczyciela przez pracodawcę; art. 833 KC
    jako wyjątek wykładany ściśle; niekorzystne dla uposażonych)
  ✅ Oba: [VER] SN (repozytorium2.sn.pl) 2026-12-23, pełne teksty. Zapytanie do bazy nie
  zwróciło późniejszego orzeczenia usuwającego tę ROZBIEŻNOŚĆ — wskaż
  klientowi obie linie i sprawdź NAJNOWSZE orzecznictwo SN przed poradą.
```

---

## UBEZPIECZENIE NIERUCHOMOŚCI/MIENIA — PEŁNA ANALIZA (dodano 2026-07-27,
na żądanie użytkownika, zweryfikowane: 300gospodarka.pl, money.pl/
vademecum, ctu.pl, arbitersa.pl, certumbroker.pl, administrator24.info,
eventum.com.pl — 7+ źródeł)

### Podstawa prawna
```
Art. 824 §1 KC — suma ubezpieczenia stanowi GÓRNĄ GRANICĘ
  odpowiedzialności zakładu ubezpieczeń (o ile nie umówiono inaczej)
Art. 824¹ §1 KC — o ile nie umówiono się inaczej, odszkodowanie NIE MOŻE być wyższe
  niż FAKTYCZNIE poniesiona szkoda (zasada odszkodowania, nie wzbogacenia)
```

### Niedoubezpieczenie i "zasada proporcji" — ⚠️ ZAGADNIENIE SPORNE
```
Niedoubezpieczenie: suma ubezpieczenia WPISANA W POLISIE jest NIŻSZA
  niż rzeczywista wartość mienia/koszt jego odtworzenia — SKALA
  PROBLEMU: wg Polskiej Izby Ubezpieczeń dotyczy ok. 1/3 polis, co
  druga nieruchomość w ogóle NIE JEST ubezpieczona (dane 2025)

"ZASADA PROPORCJI": mechanizm stosowany przez ubezpieczycieli — jeśli
  suma ubezpieczenia < wartość mienia, wypłacane odszkodowanie jest
  PROPORCJONALNIE zmniejszane wg stosunku (suma ubezpieczenia / wartość
  rzeczywista). Przykład: dom wart 1 mln zł, ubezpieczony na 500 tys. zł
  → wypłata tylko 50% wyliczonej szkody, NIEZALEŻNIE od jej rozmiaru.

⚠️ **SPÓR PRAWNY O LEGALNOŚĆ SAMEJ ZASADY:** zasada proporcji NIE
WYNIKA WPROST z Kodeksu cywilnego ani żadnej ustawy — jest to
WYŁĄCZNIE postanowienie OWU konkretnego ubezpieczyciela. Część
komentatorów (money.pl/Vademecum Ubezpieczonego) oraz część
orzecznictwa argumentuje, że stosowanie tej zasady MOŻE NARUSZAĆ
art. 824 §1 KC — obniżenie wypłaty PONIŻEJ umówionej sumy ubezpieczenia
w wyniku "zasady proporcji" oznaczałoby, że odszkodowanie NIGDY nie
mogłoby osiągnąć poziomu sumy ubezpieczenia będącej podstawą kalkulacji
składki, co jest argumentem PRZECIWKO automatycznemu stosowaniu tej
zasady bez dodatkowej analizy. ⚠️ TO NIE JEST ROZSTRZYGNIĘTE
JEDNOZNACZNIE — zależy od KONKRETNEGO zapisu OWU i okoliczności sprawy,
NIE zakładaj automatycznie, że "zasada proporcji" jest bezwzględnie
skuteczna wobec klienta — warto zbadać zapis OWU i ewentualnie
podnieść zarzut niezgodności z art. 824 §1 KC / abuzywności klauzuli
(art. 385¹ KC, patrz tabela ryzyk wyżej).

STRATEGIA PRAKTYCZNA dla klienta z niedoubezpieczeniem:
  1. Sprawdź dokładny zapis OWU — czy w ogóle przewiduje zasadę
     proporcji (nie każda polisa ją stosuje)
  2. Przy szkodzie CZĘŚCIOWEJ (np. zalanie) niższa suma może i tak
     WYSTARCZYĆ na pokrycie kosztów naprawy — zasada proporcji ma
     największe znaczenie przy szkodzie CAŁKOWITEJ
  3. Rozważ podniesienie zarzutu niezgodności z art. 824 §1 KC, jeśli
     wypłata drastycznie odbiega od rzeczywistej szkody
  4. Zalecenie prewencyjne dla klientów: REGULARNA aktualizacja sumy
     ubezpieczenia do aktualnej wartości rynkowej (koszt podniesienia
     sumy jest niewspółmiernie niski względem ryzyka — przykład z
     źródła: podniesienie z 600 tys. do 1 mln zł kosztuje ok. 100 zł/rok)
```



| Ryzyko | Opis | Działanie zaradcze |
|---|---|---|
| Przedawnienie | 3 lata (art. 819 § 1); **zgłoszenie** roszczenia lub zdarzenia ubezpieczycielowi przerywa bieg, który rusza na nowo od doręczenia **pisemnej** decyzji (§ 4) | ⛔ Zwykłe wezwanie do zapłaty NIE przerywa biegu (art. 123 § 1 KC: czynność przed sądem/organem albo uznanie). Po odmowie — liczyć od jej doręczenia. ✅ RZĄD 1 2026-09-16f |
| Wyłączenia OWU | Klauzule wyłączające odpowiedzialność | Analiza OWU przed zawarciem polisy |
| Zaniżone odszkodowanie | Wycena ubezpieczyciela poniżej rzeczywistej szkody | Własna opinia rzeczoznawcy / biegłego |
| Brak dokumentacji | Brak dowodów na zakres szkody | Dokumentuj na bieżąco po zdarzeniu |
| Abuzywne klauzule OWU | Klauzule sprzeczne z dobrymi obyczajami | Art. 385¹ KC + decyzje Prezesa UOKiK (art. 23a–23b ustawy o ochronie konkurencji i konsumentów) |
