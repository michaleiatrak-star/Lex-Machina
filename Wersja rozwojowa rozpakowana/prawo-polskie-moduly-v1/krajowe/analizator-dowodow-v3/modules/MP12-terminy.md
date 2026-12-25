# M12 — Terminy procesowe, terminy zawite i kalendarz sprawy

## Cel

Zidentyfikować wszystkie terminy mające wpływ na sprawę, ocenić ich status,
wygenerować alerty krytyczne i kalendarz operacyjny.

**Reguła bezwzględna:** terminy zawite i przedawnienia są weryfikowane
przez `shared/HYBRID-VALIDATION` oraz moduł `JUR:terminy-procesowe` przed podaniem
użytkownikowi. Przy każdym terminie wskaż podstawę prawną i zweryfikuj
ją w ISAP. Nie podawaj terminów z pamięci jako pewnych — zawsze wskaż
potrzebę weryfikacji gdy zachodzi ryzyko nowelizacji.

---

## 12.1 Klasyfikacja terminów

### Terminologia operacyjna

| Typ | Definicja | Skutek przekroczenia |
|-----|-----------|---------------------|
| **Zawity** | Termin prawa materialnego lub procesowego, po upływie którego uprawnienie wygasa | Wygaśnięcie roszczenia / uprawnienia |
| **Przedawnienie** | Termin po upływie którego zobowiązany może uchylić się od zaspokojenia roszczenia | Możliwość podniesienia zarzutu; wobec konsumenta roszczenia nie można dochodzić, sąd uwzględnia to bez zarzutu (art. 117 § 2¹ KC; wyjątek: art. 117¹ KC) |
| **Procesowy (dla strony)** | Termin ustawowy albo wyznaczony przez sąd lub przewodniczącego; skutek określa przepis | Bezskuteczność czynności / odrzucenie / pominięcie twierdzeń i dowodów; możliwy wniosek o przywrócenie terminu, gdy przepisy go przewidują |
| **Instrukcyjny (dla organu)** | Termin, w którym sąd albo organ ma podjąć czynność | Czynność po terminie jest co do zasady ważna; zwłoka → skarga na przewlekłość albo ponaglenie |
| **Urzędowy** | Termin wyznaczony przez organ administracji | Decyzja / bezskuteczność / milczące załatwienie |
| **Umowny** | Termin wynikający z umowy lub ugody | Skutki kontraktowe |

---

## 12.2 Rejestr terminów sprawy

```text
[TERM-001]
Nazwa terminu:
Typ: zawity / przedawnienie / procesowy / urzędowy / umowny
Podstawa prawna (weryfikacja w ELI (RZĄD 1)):
Data zdarzenia rozpoczynającego bieg:
Długość terminu:
Data upływu:
Status: aktywny / upłynął / zawieszony / przerwany / nieustalony
Przeszkody (zawieszenie / przerwanie):
  Podstawa zawieszenia / przerwania:
  Skutek:
Odpowiedzialny za dotrzymanie: strona / pełnomocnik
Alert: KRYTYCZNY (< 14 dni) / PILNY (< 30 dni) / MONITOROWANY / UPŁYNĄŁ
Skutek przekroczenia:
Czy można przywrócić: tak / nie / zależy od okoliczności
  Podstawa przywrócenia:
  Termin na wniosek o przywrócenie:
```

---

## 12.3 Terminy według dziedziny — przewodnik

### Postępowanie cywilne (KPC)

```text
TERMINY PROCESOWE — do weryfikacji w aktualnym KPC (ISAP):

Sprzeciw od nakazu zapłaty (postępowanie upominawcze):
  ⛔ art. 503 KPC UCHYLONY. Dopuszczalność: art. 505 § 1 KPC.
  Termin: art. 480[2] § 2 pkt 1 KPC — 2 tygodnie (doręczenie w kraju);
          pkt 2 — miesiąc (doręczenie poza krajem na terytorium UE); pkt 4 — 3 miesiące (poza UE)
  [ALERT: brak sprzeciwu = prawomocność nakazu]

Zarzuty od nakazu zapłaty (postępowanie nakazowe):
  Dopuszczalność: art. 493 § 1 KPC (przepis NIE zawiera terminu).
  ⛔ Termin: art. 480[2] § 2 pkt 3 KPC — MIESIĄC przy doręczeniu na
     terytorium UE, a więc także w Polsce; pkt 4 — 3 miesiące poza UE
  [ALERT: po upływie nie można kwestionować nakazu co do meritum]

Odpowiedź na pozew:
  **art. 205¹ §1 KPC** — termin sądowy wyznaczony przez przewodniczącego,
  nie krótszy niż 2 tygodnie (⛔ art. 207 §2 UCHYLONY 7.11.2019, poprawione 2026-08-22)
  [ALERT: przekroczenie → **art. 205¹ §2 — przewodniczący zarządza ZWROT** odpowiedzi;
   skutek jak gdyby nie złożono jej wcale, co otwiera drogę do wyroku zaocznego
   (art. 339 §1 KPC). To DALEJ IDĄCY skutek niż sama prekluzja twierdzeń]

Apelacja:
  art. 369 § 1 KPC — 2 tygodnie od doręczenia wyroku z uzasadnieniem; 3 tygodnie, gdy przedłużono termin sporządzenia uzasadnienia (§ 1¹)
  [ALERT: przywrócenie tylko przy braku winy strony — art. 168 § 1 KPC; wniosek w ciągu tygodnia, art. 169 § 1]

Wniosek o uzasadnienie wyroku:
  art. 328 § 1 KPC — tydzień od ogłoszenia wyroku; gdy wyrok doręcza się
  z urzędu — od doręczenia (§ 2). ⛔ Jednostka 328[1] NIE ISTNIEJE
  [ALERT: warunek konieczny do wniesienia apelacji]

Zażalenie:
  art. 394 § 2 KPC — 1 tydzień od doręczenia postanowienia Z UZASADNIENIEM; gdy sąd odstąpił
  od uzasadnienia — od ogłoszenia, a jeżeli podlegało doręczeniu, od doręczenia
  [ALERT: najpierw wniosek o uzasadnienie — tydzień od ogłoszenia (art. 357 § 1 KPC) albo od
   doręczenia postanowienia z posiedzenia niejawnego (§ 2¹), chyba że uzasadnienie doręczono z urzędu]
  Uwaga: weryfikuj art. 394, 394¹ᵃ i 394² — zakres zażalenia był wielokrotnie nowelizowany

Skarga kasacyjna:
  art. 398⁵ § 1 KPC — 2 miesiące od doręczenia wyroku z uzasadnieniem
  Uwaga: przez adwokata / radcę prawnego, a w sprawach własności intelektualnej także rzecznika patentowego (art. 87¹ § 1 KPC); PG, RPO i RPD — 6 miesięcy od uprawomocnienia się orzeczenia (art. 398⁵ § 2)

Skarga o wznowienie postępowania:
  art. 407–408 KPC — 3 miesiące od dowiedzenia się o podstawie; po orzeczeniu TK (art. 401¹) — 3 miesiące od wejścia w życie tego orzeczenia (art. 407 § 2); 10 lat od uprawomocnienia (wyjątek: pozbawienie możności działania lub brak należytej reprezentacji)

Skarga na czynności komornika:
  art. 767 § 4 KPC — 1 tydzień od dokonania czynności, gdy skarżący był obecny lub zawiadomiony o jej terminie; w innych wypadkach od zawiadomienia o dokonaniu, a w braku zawiadomienia od powzięcia wiadomości; wnosi się do komornika (§ 5)

Wniosek o zabezpieczenie roszczenia:
  art. 730–730¹ KPC — przed lub w toku postępowania

Wniosek o przywrócenie terminu:
  art. 168–172 KPC — 1 tydzień od ustania przyczyny uchybienia
```

### Prawo pracy (KP + KPC)

```text
TERMINY PRACOWNICZE — do weryfikacji w aktualnym KP i KPC (ISAP):

Odwołanie od wypowiedzenia umowy o pracę:
  art. 264 § 1 KP — 21 dni od doręczenia pisma o wypowiedzeniu
  [ALERT: termin zawity]

Odwołanie od rozwiązania umowy bez wypowiedzenia:
  art. 264 § 2 KP — 21 dni od doręczenia pisma o rozwiązaniu bez wypowiedzenia lub od dnia wygaśnięcia umowy
  [ALERT: termin zawity]

Żądanie nawiązania stosunku pracy (przy odmowie zatrudnienia):
  art. 264 § 3 KP — 21 dni od doręczenia zawiadomienia o odmowie

Przedawnienie roszczeń ze stosunku pracy:
  art. 291 KP — 3 lata od daty wymagalności
  Wyjątki: roszczenia pracodawcy o naprawienie szkody — 1 rok od wiadomości, najpóźniej 3 lata od wyrządzenia (§ 2); szkoda umyślna — KC (§ 3); roszczenie stwierdzone orzeczeniem lub ugodą — 10 lat (§ 5)

Przywrócenie terminu (sprawy pracownicze):
  art. 265 KP — wniosek w ciągu 7 dni od ustania przyczyny uchybienia
```

### Postępowanie karne (KPK)

```text
TERMINY KARNE — do weryfikacji w aktualnym KPK (ISAP):

Prywatny akt oskarżenia do sądu (nie zawiadomienie; można też złożyć skargę na Policji, która przesyła ją sądowi — art. 488 § 1 KPK):
  art. 101 § 2 KK — przedawnienie karalności: 1 rok od dowiedzenia się o sprawcy, nie później niż 3 lata od popełnienia czynu
  (dla czynów z art. 216, 217 KK i inne — weryfikacja szczegółowych przepisów)

Subsydiarny akt oskarżenia:
  art. 55 § 1 i art. 330 § 2 KPK — dopiero po co najmniej dwukrotnym zaskarżeniu; sporządza adwokat lub radca prawny (art. 55 § 2); 1 miesiąc od doręczenia zawiadomienia o postanowieniu prokuratora nadrzędnego o utrzymaniu w mocy zaskarżonego postanowienia

Apelacja od wyroku:
  art. 445 KPK — 14 dni od doręczenia wyroku z uzasadnieniem

Wniosek o uzasadnienie wyroku:
  art. 422 KPK — 7 dni od ogłoszenia wyroku; oskarżony pozbawiony wolności, bez obrońcy, niedoprowadzony mimo wniosku — od doręczenia wyroku (§ 2a)
  [ALERT: warunek do apelacji]

Zażalenie:
  art. 460 KPK — 7 dni od ogłoszenia / doręczenia postanowienia

Kasacja:
  art. 524 § 1 KPK — 30 dni od doręczenia orzeczenia z uzasadnieniem
  [ALERT: najpierw wniosek o doręczenie orzeczenia z uzasadnieniem — 7 dni zawitych od ogłoszenia, a gdy ustawa przewiduje doręczenie, od doręczenia]

Przedawnienie karalności — typy:
  art. 101 § 1 KK — zależy od zagrożenia ustawowego; weryfikacja w ELI (RZĄD 1)
```

### Prawo administracyjne (KPA / PPSA)

```text
TERMINY ADMINISTRACYJNE — do weryfikacji w aktualnym KPA (ISAP):

Odwołanie od decyzji administracyjnej:
  art. 129 § 2 KPA — 14 dni od doręczenia decyzji, a przy ogłoszeniu ustnym od ogłoszenia; przepisy szczególne mogą przewidywać inny termin (§ 3)
  [ALERT: termin zawity]

Wniosek o ponowne rozpatrzenie sprawy (decyzja ministra lub SKO w I instancji; skargę do WSA można co do zasady wnieść także bez niego — art. 52 § 3 PPSA):
  art. 127 § 3 KPA — 14 dni od doręczenia decyzji

Skarga do WSA:
  art. 53 § 1 PPSA — 30 dni od doręczenia skarżącemu rozstrzygnięcia
  Bezczynność / przewlekłość — skarga W KAŻDYM CZASIE po wniesieniu ponaglenia
            (art. 53 § 2b PPSA) — ✅ [VER] RZĄD 1 2026-09-16m
  ⛔ KOREKTA: poprzednio „30 dni od odpowiedzi organu lub 60 dni od ponaglenia" — takich
     terminów ustawa nie przewiduje

Skarga kasacyjna do NSA:
  art. 177 PPSA — 30 dni od doręczenia wyroku WSA z uzasadnieniem; sporządza adwokat lub radca prawny (art. 175 § 1 PPSA);
  także doradca podatkowy (obowiązki podatkowe, celne i opłaty z Ordynacji podatkowej oraz ich egzekucja administracyjna) i rzecznik patentowy (własność przemysłowa) — § 3;
  wyjątki od przymusu — § 2–2a
  [ALERT: gdy skargę oddalono — najpierw wniosek o uzasadnienie w 7 dni od ogłoszenia wyroku albo doręczenia odpisu sentencji (art. 141 § 2 PPSA)]

Ponaglenie (bezczynność / przewlekłość):
  art. 37 KPA — brak ustawowego terminu; złóż niezwłocznie po przekroczeniu
```

---

## 12.4 Alerty krytyczne

Automatycznie generowane przy uzupełnieniu rejestru terminów:

```text
🔴 [ALERT-T1] TERMIN UPŁYNĄŁ
   Termin: [nazwa]
   Upłynął: [data]
   Skutek: [automatyczne]
   Możliwość przywrócenia: [ocena]
   Pilne działanie:

🔴 [ALERT-T2] TERMIN KRYTYCZNY — PONIŻEJ 14 DNI
   Termin: [nazwa]
   Upływa: [data]
   Pozostało: [X dni]
   Działanie wymagane:

🟡 [ALERT-T3] TERMIN PILNY — PONIŻEJ 30 DNI
   Termin: [nazwa]
   Upływa: [data]
   Pozostało: [X dni]
   Działanie:

🟢 [ALERT-T4] TERMIN MONITOROWANY
   Termin: [nazwa]
   Upływa: [data]
   Status:
```

---

## 12.5 Kalendarz operacyjny sprawy

```text
Data | Termin / czynność | Typ | Podstawa | Status | Odpowiedzialny
-----|-------------------|-----|----------|--------|---------------
     | [chronologicznie] |     |          |        |
```

**Reguła kalendarza:**
- czerwony = termin zawity lub prekluzja (przywrócenie wyjątkowo, gdy przepis je dopuszcza, np. art. 126 KPK, art. 265 KP)
- pomarańczowy = termin urzędowy z możliwością przywrócenia
- żółty = termin wyznaczony przez sąd / organ
- zielony = termin umowny lub informacyjny

---

## 12.6 Analiza opóźnień i uchybień

```text
[UCH-001]
Termin:
Kiedy upłynął:
Powód uchybienia (wersja strony):
Czy uchybienie niezawinione: tak / nie / wymaga analizy
Podstawa do przywrócenia (art. 168 KPC / art. 265 KP / art. 126 KPK / art. 58 KPA / art. 86–87 PPSA):
  Warunki formalne wniosku:
  Termin na złożenie wniosku o przywrócenie:
  Szansa na uwzględnienie: wysoka / średnia / niska
Alternatywne ścieżki:
Skutek nieusuwalnego uchybienia:
```

---

## 12.7 Integracje M12

| Sytuacja | Działanie |
|----------|-----------|
| Termin < 14 dni | Oznaczenie `🔴 ALERT-T2` + priorytet PILNE w M7 |
| Termin upłynął | Oznaczenie `🔴 ALERT-T1` + analiza przywrócenia (sekcja 12.6) |
| Termin pracowniczy | Połącz z checklistą `analizator-dowodow-v3/checklists/sprawa-pracownicza.md` |
| Termin do doręczenia | Sprawdź efektywność doręczenia z M1 (Warstwa B) |
| Kolizja terminów | Utwórz kartę w M3 + priorytetyzacja w M7 |
| Weryfikacja przepisów | Zawsze ISAP przed podaniem daty granicznej |
