# MD3b — WALIDACJA PRAWNA (DOPUSZCZALNOŚĆ + SPRZECZNOŚĆ Z PRAWEM)

```
□ NAGRANIA bez wiedzy nagrywanej + miejsce prywatne
  → podsłuch cudzej rozmowy: ryzyko art. 267 §3 KK; nagranie własnej rozmowy przez jej uczestnika: informacja uzyskana legalnie; sąd cywilny może dopuścić, ocenia treść i sposób uzyskania (SN II CSK 478/15, 22.04.2016)
  → sąd karny: art. 168a KPK — sama bezprawność uzyskania NIE wyklucza dowodu;
    wyjątek: funkcjonariusz publiczny i zabójstwo, umyślny uszczerbek na zdrowiu
    lub pozbawienie wolności
  → aktualizuj M2: nielegalne=-4.0 / wątpliwe=-1.5

□ DANE OSOBOWE: art. 5–6 RODO; dane pracownika art. 22¹ KP

□ TAJEMNICE ZAWODOWE:
  adwokacka (art. 6 PrAdw) · lekarska (art. 40 UZL) · obrończa (art. 178 pkt 1 KPK) i spowiedzi (art. 178 pkt 2 KPK) — zakaz bezwzględny; notarialna, adwokacka, radcowska, doradcy podatkowego, lekarska, dziennikarska, statystyczna i Prokuratorii Generalnej: przesłuchanie tylko za zgodą sądu, art. 180 §2 KPK; pozostałe zawodowe i funkcyjne: prawo odmowy zeznań, chyba że sąd lub prokurator zwolni z tajemnicy, art. 180 §1 KPK

□ PREKLUZJA: ⛔ **art. 207 §6 KPC UCHYLONY 7.11.2019** — aktualna podstawa ogólna: **art. 205¹² KPC** (§1 gdy wyznaczono posiedzenie przygotowawcze — do zatwierdzenia planu rozprawy; §2 gdy nie wyznaczono — do zamknięcia rozprawy); sprawy z udziałem konsumentów: przedsiębiorca — wszystko w pozwie albo odpowiedzi na pozew (**art. 458¹⁵ KPC**); postęp. gosp.: **art. 458⁵ KPC** (NIE 458¹ — 458¹ definiuje sprawę gospodarczą, 458¹¹ dotyczy wykazywania czynności dokumentem). ✅ VER 2026-08-22

□ OGRANICZENIE art. 246–247 KPC: zeznania świadków lub stron zamiast / przeciw dokumentowi, między uczestnikami czynności — z wyjątkami (dokument zagubiony, zniszczony lub zabrany; art. 74 §2–4 KC, w tym obrót między przedsiębiorcami; art. 247 — szczególne okoliczności). NIE stosuje się w sprawach z zakresu prawa pracy i ubezpieczeń społecznych (art. 473 §1 KPC)
```

### ► SKANOWANIE SPRZECZNOŚCI Z PRAWEM (obowiązkowe dla każdego dokumentu)

Dla każdego analizowanego dokumentu sprawdź aktywnie, czy jego treść jest sprzeczna
z obowiązującym przepisem prawa. Weryfikuj online w ELI (RZĄD 1) przed wystawieniem alertu.

**Lista kontrolna:**
```
□ Klauzule umowne sprzeczne z przepisami bezwzględnie obowiązującymi (ius cogens)?
  → np. wyłączenie odpowiedzialności wbrew art. 473 §2 KC, kara umowna rażąco wygórowana (nie nieważność, lecz zmniejszenie na żądanie dłużnika, art. 484 §2 KC; wobec konsumenta — klauzula niewiążąca, art. 385¹ §1 i art. 385³ pkt 17 KC)
□ Postanowienia naruszające przepisy ochronne (art. 385¹ KC — klauzule abuzywne)?
□ Treść niezgodna z normą wynikającą z przepisu KP / KPC / KPK / KPA?
□ Opis zdarzenia sprzeczny z definicją ustawową (np. „wypowiedzenie" bez zachowania formy z art. 30 §3 KP)?
□ Data / termin naruszający normy obliczania terminów (art. 111–115 KC)?
□ Zapis naruszający RODO (art. 5 ust. 1, art. 6 RODO)?
```

**Dla każdej wykrytej sprzeczności z prawem — format obowiązkowy:**
```
[⚡ LEG-CONTRA-N] STATUS: DO SPRAWDZENIA / KRYTYCZNE
DOKUMENT: [nazwa] · STRONA/LOK.: [np. str. 3 / §4 pkt 2 / akapit 2]
CYTAT:    „[dosłowny fragment max 100 zn. powodujący wątpliwość]"
PROBLEM:  [opis sprzeczności]
PRZEPIS:  [art. X ustawy Y — zweryfikowany w ISAP]
SKUTEK:   [nieważność / dopuszczalność / wykluczenie dowodu / sankcja]
REKOMENDACJA: [co zrobić: zmień / usuń / zwróć uwagę sądu / uzyskaj opinię]
```

**Alert walidacyjny do dashboardu:**
```
alerts_data.crit.push({code:'LEG-CONTRA-N', dowod:'[nazwa]',
  ryzyko:'[opis]', rek:'[rekomendacja]', podstawa:'[art.]'})
```

---

