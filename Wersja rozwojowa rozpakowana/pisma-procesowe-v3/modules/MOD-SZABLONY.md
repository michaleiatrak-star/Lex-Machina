# MOD-SZABLONY — Nagłówki i Struktury Pism

*Ładuj gdy: piszemy konkretne pismo (nie tylko plan lub analizę)*

---

## SZ0 — Reguła generowania nagłówka

Przed napisaniem pisma:
1. Zidentyfikuj typ pisma → wybierz szablon SZ1–SZ8
2. Jeśli brakuje danych → zapytaj max. 3 pytaniami:
   - Pełne dane strony powodowej i pozwanej (imię, nazwisko/nazwa, adres, PESEL/NIP)
   - Sygnatura akt (jeśli sprawa w toku)
   - Wartość przedmiotu sporu (jeśli pismo majątkowe)
3. Sprawdź właściwość sądu (SR/SO + miejscowość)
4. Oblicz opłatę lub wskaż zwolnienie (patrz MOD-OPLATY)

### SZ0a — NAGŁÓWEK I STYL OBOWIĄZKOWE (F-242, 2026-11-20)

Każde pismo (w czacie i w aplikacji) ma, bez wyjątku:
- miejscowość i datę (data dzisiejsza);
- sąd/organ z wydziałem i adresem;
- `Sygn. akt` — z akt sprawy lub karty sprawy (w aplikacji: sygnatura sprawy);
- uczestnika/nadawcę: imię i nazwisko albo nazwę oraz adres — z dokumentów sprawy albo z papieru
  firmowego (w aplikacji: Ustawienia > Papier firmowy, wstawiane do nagłówka pliku z logo);
- pozostałe strony z adresami i pełnomocnikami, jak w aktach;
- podpis: imię i nazwisko nadawcy.
Dane obecne w aktach lub na papierze firmowym wpisuj — nigdy ⬛. Luka tylko na dane, których nie ma
nigdzie, z pytaniem w uwagach poza pismem.
Styl profesjonalny, kancelaryjny: rzeczowo, terminologia procesowa, bez publicystyki i ocen
emocjonalnych; objętość według sprawy (bez stałego limitu stron); plik na papierze firmowym z
numeracją stron.

---

## SZ-NAGŁÓWEK UNIWERSALNY

```
                        [Miejscowość], dnia [DD miesiąc słownie RRRR] r.

[Pełna nazwa sądu / prokuratury / organu]
[Wydział — numer + rodzaj]
ul. [Adres]
[Kod] [Miejscowość]

Sygn. akt: [sygnatura lub „—" jeśli nowe postępowanie]

Powód / Wnioskodawca / Oskarżyciel prywatny / Zawiadamiający:
[Imię Nazwisko / Pełna nazwa]
[Adres zamieszkania / siedziby]
[PESEL / NIP / KRS / REGON]
[Pełnomocnik: dane — jeśli dotyczy]

Pozwany / Uczestnik / Oskarżony / Podejrzany:
[Imię Nazwisko / Pełna nazwa]
[Adres]
[PESEL / NIP / KRS — jeśli znane]
```

---

## SZ1 — POZEW CYWILNY

> Szablon ekspercki (WPS, petitum, teoria sprawy, matryca przesłanek): `view references/templates/pozew-expert-template.md`

```
                                    [Miejscowość], dnia [DD miesiąc słownie RRRR] r.

Do
Sądu Rejonowego / Okręgowego w [Miejscowość]
Wydział [numer] Cywilny / Pracy i Ubezpieczeń Społecznych / Gospodarczy
ul. [Adres sądu]
[Kod pocztowy] [Miejscowość]

Powód:    [Imię Nazwisko / Nazwa spółki]
          [Adres zamieszkania / siedziby]
          PESEL: [numer] / NIP: [numer] / KRS: [numer]
          Tel.: [numer] | e-mail: [adres]

Pozwany:  [Imię Nazwisko / Nazwa spółki]
          [Adres zamieszkania / siedziby]
          PESEL / NIP / KRS: [numer — jeśli znany]

Wartość przedmiotu sporu: [kwota cyframi] zł
(słownie: [kwota słownie] złotych)

Opłata sądowa: [kwota] zł — ⛔ najpierw sprawdź ZWOLNIENIA (art. 94–103 KSCU),
  potem kwotę z `JUR:oplaty-sadowe`; cap opłaty stosunkowej z art. 13 ust. 2
  to 100 000 zł od 23.09.2025, nie 200 000 zł
               / wniosek o zwolnienie od kosztów w odrębnym piśmie

                              P O Z E W
o [zapłatę / ochronę dóbr osobistych / ustalenie / wydanie rzeczy / inne]
```

**Właściwość sądu — reguły:**
- SR: prawa majątkowe o WPS ≤ 100 000 zł (art. 16 i 17 pkt 4 KPC); sprawy pracownicze — sprawdź właściwość sądu pracy
- SO: WPS > 100 000 zł (art. 17 pkt 4 KPC; wyjątki: alimenty, naruszenie posiadania, rozdzielność majątkowa, EPU); prawa niemajątkowe (pkt 1); roszczenia z naruszenia ochrony danych osobowych — ZAWSZE SO (pkt 4^5)
  (ELI t.j. Dz.U. 2026 poz. 468, 2026-12-03; wcześniej błędnie 75 000 zł — zgł. #168)
- Właściwość miejscowa ogólna: miejsce zamieszkania / siedziba pozwanego (art. 27 KPC)
- Właściwość przemienna (art. 33 KPC): miejsce wykonania umowy / miejsce zdarzenia szkody
- Sąd pracy: właściwy dla miejsca pracy lub siedziby pracodawcy (art. 461 §1 KPC)

**Termin:** brak terminu zawitego (z wyjątkiem terminów przedawnienia roszczenia)

---

## SZ2 — APELACJA CYWILNA

```
                                    [Miejscowość], dnia [DD miesiąc słownie RRRR] r.

Do
Sądu Okręgowego / Apelacyjnego w [Miejscowość]
Wydział [numer] Cywilny / Pracy
(za pośrednictwem Sądu Rejonowego / Okręgowego w [Miejscowość],
 Wydział [numer], sygn. akt [numer])

Apelujący (Powód / Pozwany): [Imię Nazwisko]
                              [Adres]

Przeciwnik apelacji:          [Imię Nazwisko]
                              [Adres]

Wartość przedmiotu zaskarżenia: [kwota] zł
Opłata od apelacji: [kwota] zł (jak od pozwu: art. 18 ust. 2 w zw. z art. 13 KSCU — wg wartości przedmiotu zaskarżenia)

                              A P E L A C J A
od wyroku [Sądu Rejonowego/Okręgowego] w [miejscowości]
z dnia [data] r., sygn. akt [sygnatura],
doręczonego z uzasadnieniem dnia [data] r.
```

**Reguły apelacji — obowiązkowo sprawdź:**
- Termin: 14 dni od doręczenia wyroku z uzasadnieniem (art. 369 §1 KPC) — TERMIN ZAWITY
- Wniosek o uzasadnienie: tydzień od ogłoszenia wyroku, a gdy wyrok doręcza się z urzędu — od doręczenia (**art. 328 § 1 i § 2 KPC**; ⛔ jednostka 328[1] nie istnieje) — TERMIN ZAWITY (najpierw!)
- Apelacja składana ZAWSZE za pośrednictwem sądu I instancji (art. 369 §3 KPC)
- WPZ nie może przekraczać WPS z pozwu (art. 368 §2 KPC)

---

## SZ3 — ODPOWIEDŹ NA POZEW / PISMO PRZYGOTOWAWCZE

> Szablon ekspercki (teoria obrony, matryca zaprzeczeń, zarzuty, audyt): `view references/templates/odpowiedz-na-pozew-expert-template.md`

```
                                    [Miejscowość], dnia [DD miesiąc słownie RRRR] r.

[Sąd Rejonowy / Okręgowy] w [Miejscowość]
Wydział [numer] Cywilny / Pracy
ul. [Adres]
[Kod] [Miejscowość]

                                    Sygn. akt: [XX C / P / GC ...numer/rok]

Pozwany / Powód:  [Imię Nazwisko]
                  [Adres]

Powód / Pozwany:  [Imię Nazwisko]
                  [Adres]

                    O D P O W I E D Ź   N A   P O Z E W
              / P I S M O   P R Z Y G O T O W A W C Z E   P O Z W A N E G O
złożone w terminie wyznaczonym przez Sąd
```

**Termin:** wskazany przez sąd w zarządzeniu (art. 205¹ KPC)
**Uwagi do pisma przygotowawczego:**
- Wymaga zezwolenia sądu (art. 127 §3 KPC) lub złożenia w terminie wyznaczonym przez sąd
- Spóźnione twierdzenia i dowody sąd może pominąć (**art. 205¹² KPC**; w sprawach gospodarczych ostrzej — art. 458⁵. ⛔ art. 207 §6 UCHYLONY 7.11.2019, poprawione 2026-08-22 — ten sam plik dwa wiersze wyżej poprawnie powoływał już art. 205¹) — zaznacz, że składasz
  w terminie lub że twierdzenia są nowe (powstały po doręczeniu pozwu)

---

## SZ4 — ZAŻALENIE

```
                                    [Miejscowość], dnia [DD miesiąc słownie RRRR] r.

Do
Sądu Okręgowego w [Miejscowość]
Wydział [numer] Cywilny
(za pośrednictwem Sądu Rejonowego w [Miejscowość],
 Wydział [numer], sygn. akt [numer])

Skarżący:  [Imię Nazwisko]
           [Adres]

Uczestnik: [Imię Nazwisko]
           [Adres]

Wartość przedmiotu zaskarżenia: [kwota] zł / nie dotyczy
Opłata: [100 zł / 5% WPZ] (art. 25 KSCU)

                              Z A Ż A L E N I E
na postanowienie [Sądu Rejonowego] w [Miejscowość]
z dnia [data] r., sygn. akt [sygnatura],
doręczonego dnia [data] r.,
w przedmiocie [zabezpieczenia / kosztów / odrzucenia pozwu / inne]
```

**Termin:** 7 dni od doręczenia postanowienia (art. 394 §2 KPC) — TERMIN ZAWITY

---

## SZ5 — SPRZECIW OD NAKAZU ZAPŁATY

```
                              S P R Z E C I W
od nakazu zapłaty wydanego w postępowaniu upominawczym
przez [Sąd] dnia [data] r., sygn. akt [sygnatura],
doręczonego pozwanemu dnia [data] r.
```

**Termin:** **2 tygodnie** od doręczenia nakazu przy doręczeniu w kraju,
**miesiąc** przy doręczeniu poza krajem na terytorium UE — **art. 480² § 2 pkt 1–2 KPC**.
⛔ art. 503 KPC jest UCHYLONY; dopuszczalność sprzeciwu — art. 505 § 1 KPC,
tryb — art. 480³ KPC.
**Skutek:** nakaz traci moc w części zaskarżonej (art. 505 § 2 KPC)

---

## SZ6 — POZEW PRACOWNICZY / ODWOŁANIE DO SĄDU PRACY

```
Powód (Pracownik): [Imię Nazwisko], [Adres], PESEL: [nr]
Pozwany (Pracodawca): [Pełna nazwa], [Adres], NIP: [nr]

Wartość przedmiotu sporu: [kwota] zł
(Sprawy pracownicze — pracownik zwolniony z kosztów sądowych **niezależnie od WPS**, art. 96 ust. 1 pkt 4 KSCU; próg 50 000 zł z art. 35 ust. 1 zd. 2 KSCU uruchamia opłatę dopiero od **apelacji**, nie od pozwu)

                              P O Z E W
o [przywrócenie do pracy / odszkodowanie / zapłatę wynagrodzenia /
   ustalenie stosunku pracy / inne]
```

**Terminy zawite (art. 264 KP):**
- Wypowiedzenie: 21 dni od doręczenia
- Rozwiązanie bez wypowiedzenia: 21 dni od dnia rozwiązania
- Odmowa zawarcia umowy: 21 dni od odmowy
- Przywrócenie terminu: art. 265 KP — niezwłoczny wniosek + uprawdopodobnienie

---

## SZ7 — ZAWIADOMIENIE O PRZESTĘPSTWIE

```
                    ZAWIADOMIENIE O PODEJRZENIU POPEŁNIENIA PRZESTĘPSTWA
                             z art. [X] KK [w zb. z art. Y KK]
```

**Uwaga:** zawiadomienie ≠ akt oskarżenia — prokuratura bada, czy wszcząć dochodzenie.
Na odmowę/umorzenie: zażalenie do sądu (art. 306 §1a KPK, termin 7 dni).
**Opłata:** 0 zł

---

## SZ8 — WNIOSEK NIEPROCESOWY

```
Wnioskodawca: [Imię Nazwisko], [Adres]
Uczestnik/cy postępowania: [Imię Nazwisko], [Adres]
Wartość przedmiotu wniosku: [kwota] zł / nie dotyczy
Opłata: [stała 100–500 zł / stosunkowa 5%] (art. 23–39 KSCU)

                              W N I O S E K
o [stwierdzenie nabycia spadku / zasiedzenie / zniesienie współwłasności /
   ubezwłasnowolnienie / wpis do KW / inne]
```

---

## SZ-STRUKTURA MERYTORYCZNA (wszystkie pisma złożone)

```
I. STAN FAKTYCZNY
   [Tylko fakty z dowodów A/B lub bezsporne. Każdy fakt z źródłem.]
   [Styl: twierdzący, konkretny, bez ocen moralnych.]
   [Daty: zawsze pełne (DD.MM.RRRR)]

II. PODSTAWA PRAWNA
   [Przepis ogólny → przepis szczególny → przepisy wykonawcze]
   [Format: "Podstawę prawną niniejszego żądania stanowi art. X § Y
    ustawy z dnia [...] r. o [...] (Dz. U. z RRRR r. poz. N), zgodnie z którym [istota]."
    Zapis powołania: JUR:format-cytowania]

III. ANALIZA PRAWNA
    III.1 [Nazwa roszczenia/zarzutu]
    Podstawa prawna: [przepis]
    Stan faktyczny wykazany dowodem: [dowód A/B, str./data]
    Orzecznictwo: [Sąd, data, sygnatura, URL, podobieństwo X/5]
    "Teza własnymi słowami (max 14 słów)."
    Obalenie twierdzenia przeciwnika: [jeśli dotyczy — z MOD-OBAL]
    Wniosek: [konkretna konkluzja]

IV. ŻĄDANIA
    [Format: "Wnoszę o [czynność sądu] z uwagi na [podstawa],
     co wynika z [dowód + orzecznictwo]."]

V. NA DOWÓD
   [Patrz: MOD-DOWODY, sekcja D4]

VI. WNIOSKI KOŃCOWE
    [3–5 zdań. Końcowe: "Mając na uwadze powyższe, wnoszę jak na wstępie."]
```

---

## SZ-ARCH — ARCHITEKTURA UZASADNIENIA (obowiązkowa od v5.6)

### SZ-ARCH-1: Numerowanie tez

Każda teza główna w uzasadnieniu MUSI być numerowana:

```
1. [Tytuł tezy głównej]

[Blok 7-elementowy wg MOD-BUDOWA-ARGUMENTU]

Na dowód:
  Dowód 1. ...  na okoliczność: ...
  Dowód 2. ...  na okoliczność: ...

2. [Kolejna teza]
[...]
```

### SZ-ARCH-2: Zamknięcie furtki (obowiązkowe dla tez klasy 🔴/🟠)

Po każdej głównej tezie o ryzyku prawnym >30%:

```
Nawet gdyby Sąd nie podzielił powyższego stanowiska co do [teza 1],
to [alternatywna podstawa prawna lub kwalifikacja] prowadzi do tożsamego
skutku prawnego, bowiem [argumentacja alternatywna].
```

### SZ-ARCH-3: Sekcja TEZY DOWODOWE na końcu pisma (obowiązkowa)

Po uzasadnieniu, przed podpisem:

```
══════════════════════════════════════════════════════
TEZY DOWODOWE I WSKAZANIE DOWODÓW

Teza 1: [Treść — jedno zdanie]
Podstawa: art. X § Y [ustawa] (Dz. U. z RRRR r. poz. N) — zapis: JUR:format-cytowania
Klasyfikacja: A / B / C / D
Dowody:
  • [Nazwa dowodu] (str. X akt / zał. nr Y)
    na okoliczność: [co wykazuje]
  • [Kolejny dowód]
    na okoliczność: [...]
Skutek prawny: [co Sąd winien ustalić/zasądzić]
Koszt odpowiedzi: [co musi złożyć/wykazać pozwany]

Teza 2: [...]
[...]
══════════════════════════════════════════════════════
```

⛔ ZAKAZ: brak sekcji TEZY DOWODOWE = ⬛ LUKA krytyczna — nie generuj .docx.
⛔ ZAKAZ: teza bez podstawy prawnej = twierdzenie poziom D.
⛔ ZAKAZ: dowód bez "na okoliczność" = dowód nieaktywny procesowo.

### SZ-ARCH-4: Wywołanie modułów do W2

```
Przed redakcją (W2.1) wczytaj DODATKOWO:
  view modules/MOD-BUDOWA-ARGUMENTU.md     (schemat 7-el.)
  view modules/MOD-KOSZT-ODPOWIEDZI.md     (KO-2/KO-6 inline)
  view modules/MOD-SKUTEK-PROCESOWY.md     (SP-1 — nowe)
  view modules/MOD-MIKROPODSUMOWANIA.md    (MK-1 — nowe)
  view shared/STRATEGIA-PROCESOWA.md

Po W2 (przed W3):
  view modules/MOD-STRESS-TEST.md          (ST-1 — OBOWIĄZKOWY)
  → Wykonaj ST-1. Wyświetl raport ST-2 użytkownikowi.
  → STATUS PASS → kontynuuj do W3/AUDYT-KOŃCOWY
  → STATUS FAIL → wróć do W2.2 + ST-FIX + ponów ST-1
```

### SZ-ARCH-5: Schemat pełnego bloku uzasadnienia (architektura v5.7)

```
Per każdy numerowany rozdział (Teza 1, Teza 2...):

  [1] FAKT                        (konkretny, z datą i podmiotem)
  [2] DOWÓD                       (z lokalizatorem SD-LOC)
  [3] PODSTAWA PRAWNA             (zweryfikowana online, Dz.U.)
  ─── SKUTEK PROCESOWY ───        (SP-1 z MOD-SKUTEK-PROCESOWY) ← NOWE
  [4] ANTYCYPACJA ZARZUTU         (KO-6 inline per twierdzenie) ← wzmocnione
  [5] ZAMKNIĘCIE FURTKI           (dla klasy 🔴/🟠)
  [6] KO-2 (jeżeli pozwany...)    (dla twierdzeń o dokumentach pozwanego)
  [7] WNIOSEK CZĄSTKOWY

  ═══ MIKROPODSUMOWANIE ═══       (MK-1 z MOD-MIKROPODSUMOWANIA) ← NOWE
  (3-4 zdania: co wykazano / skutek / ciężar / synergia)

  ────────────────────────────────────────────────────────────────

⛔ BLOKADA: Brak SKUTEK PROCESOWY = LUKA-SP
⛔ BLOKADA: Brak MIKROPODSUMOWANIA = LUKA-MK
⛔ BLOKADA: Brak STRESS-TEST przed .docx = BLOKADA-ST
```
