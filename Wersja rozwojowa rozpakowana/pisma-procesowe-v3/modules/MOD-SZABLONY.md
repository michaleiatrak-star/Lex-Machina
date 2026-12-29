# MOD-SZABLONY — Nagłówki i Struktury Pism

*Ładuj gdy: piszemy konkretne pismo (nie tylko plan lub analizę)*

---

## SZ0 — Reguła generowania nagłówka

Przed napisaniem pisma:
1. Zidentyfikuj typ pisma → wybierz szablon SZ1–SZ8
2. Jeśli brakuje danych → zapytaj max. 3 pytaniami:
   - Pełne dane strony powodowej i pozwanej (imię, nazwisko/nazwa, adres, NIP lub KRS; PESEL wnoszącego tylko w pierwszym piśmie w sprawie: `JUR:shared-walidacja-wymogi-kpc`)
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
[NIP / KRS / REGON; PESEL osoby fizycznej tylko w pierwszym piśmie wszczynającym sprawę albo gdy żąda go przepis szczególny]
[Pełnomocnik: dane — jeśli dotyczy]

Pozwany / Uczestnik / Oskarżony / Podejrzany:
[Imię Nazwisko / Pełna nazwa]
[Adres]
[NIP / KRS — jeśli znane; PESEL tylko, gdy wymaga go przepis]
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

Opłata sądowa: [kwota] zł — zwolnienia i kwota: view JUR:pisma-szablony-podstawy (sekcja „SZ1”)
               / wniosek o zwolnienie od kosztów w odrębnym piśmie

                              P O Z E W
o [zapłatę / ochronę dóbr osobistych / ustalenie / wydanie rzeczy / inne]
```

**Właściwość sądu — reguły:**
→ `view JUR:pisma-szablony-podstawy` (sekcja „SZ1 — Pozew cywilny”: właściwość rzeczowa, miejscowa, przemienna, sąd pracy, termin)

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
Opłata od apelacji: [kwota] zł (view JUR:pisma-szablony-podstawy, sekcja „SZ2”)

                              A P E L A C J A
od wyroku [Sądu Rejonowego/Okręgowego] w [miejscowości]
z dnia [data] r., sygn. akt [sygnatura],
doręczonego z uzasadnieniem dnia [data] r.
```

**Reguły apelacji — obowiązkowo sprawdź:**
→ `view JUR:pisma-szablony-podstawy` (sekcja „SZ2 — Apelacja cywilna”: termin, wniosek o uzasadnienie, sąd wniesienia, WPZ)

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

**Termin i uwagi do pisma przygotowawczego:**
→ `view JUR:pisma-szablony-podstawy` (sekcja „SZ3 — Odpowiedź na pozew / pismo przygotowawcze”)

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
Opłata: [kwota] zł (view JUR:pisma-szablony-podstawy, sekcja „SZ4”)

                              Z A Ż A L E N I E
na postanowienie [Sądu Rejonowego] w [Miejscowość]
z dnia [data] r., sygn. akt [sygnatura],
doręczonego dnia [data] r.,
w przedmiocie [zabezpieczenia / kosztów / odrzucenia pozwu / inne]
```

**Termin i adresat:** → `view JUR:pisma-szablony-podstawy` (sekcja „SZ4 — Zażalenie”)

---

## SZ5 — SPRZECIW OD NAKAZU ZAPŁATY

```
                              S P R Z E C I W
od nakazu zapłaty wydanego w postępowaniu upominawczym
przez [Sąd] dnia [data] r., sygn. akt [sygnatura],
doręczonego pozwanemu dnia [data] r.
```

**Termin i skutek:** → `view JUR:pisma-szablony-podstawy` (sekcja „SZ5 — Sprzeciw od nakazu zapłaty”)

---

## SZ6 — POZEW PRACOWNICZY / ODWOŁANIE DO SĄDU PRACY

```
Powód (Pracownik): [Imię Nazwisko], [Adres], PESEL: [nr]
Pozwany (Pracodawca): [Pełna nazwa], [Adres], NIP: [nr]

Wartość przedmiotu sporu: [kwota] zł
(Koszty w sprawach pracowniczych: view JUR:pisma-szablony-podstawy, sekcja „SZ6”)

                              P O Z E W
o [przywrócenie do pracy / odszkodowanie / zapłatę wynagrodzenia /
   ustalenie stosunku pracy / inne]
```

**Terminy zawite:**
→ `view JUR:pisma-szablony-podstawy` (sekcja „SZ6 — Pozew pracowniczy / odwołanie do sądu pracy”)

---

## SZ7 — ZAWIADOMIENIE O PRZESTĘPSTWIE

```
                    ZAWIADOMIENIE O PODEJRZENIU POPEŁNIENIA PRZESTĘPSTWA
                             z art. [X] KK [w zb. z art. Y KK]
```

**Uwaga, zażalenie na odmowę/umorzenie, opłata:**
→ `view JUR:pisma-szablony-podstawy` (sekcja „SZ7 — Zawiadomienie o przestępstwie; zażalenie na odmowę wszczęcia i umorzenie (KPK)”)

---

## SZ8 — WNIOSEK NIEPROCESOWY

```
Wnioskodawca: [Imię Nazwisko], [Adres]
Uczestnik/cy postępowania: [Imię Nazwisko], [Adres]
Wartość przedmiotu wniosku: [kwota] zł / nie dotyczy
Opłata: [kwota] zł (view JUR:pisma-szablony-podstawy, sekcja „SZ8”)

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

Każda teza główna w uzasadnieniu MUSI być numerowana i wytłuszczona na początku swojego akapitu
(zasady wyróżnień: `JUR:wymogi-formalne-pism`, „Wyróżnienia w uzasadnieniu”):

```
**1. [Teza główna, 2–8 słów].** [Pierwsze zdanie bloku w tym samym akapicie…]

[Blok 7-elementowy wg MOD-BUDOWA-ARGUMENTU]

Na dowód:
  Dowód 1. ...  na okoliczność: ...
  Dowód 2. ...  na okoliczność: ...

**2. [Kolejna teza].** [...]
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
