# mod-UDIP-dostep-informacji-publicznej

**Akt:** KPA — t.j. Dz.U. 2025 poz. 1691 (stan 2025-11-03).
**Akt:** PPSA — t.j. Dz.U. 2026 poz. 143 (zm. 2025/1882 od 2026-03-01 — art. 175 § 3 pkt 1; 2026/846 od 2026-06-26 — art. 53 § 1, 264 § 2; 2023/1860 [OD 2029-10-01: 2023/1860] — art. 66 (doręczenia); 2020/2320 [OD 2029-10-01: 2020/2320] — art. 12b, 37, 37a, 46, 47, 48, 49a, 54, 65, 65a (dodany), 65b (dodany), 67, 70, 74a (uchylony), 75, 77, 83, 156).
**Akt:** UDIP (ustawa o dostępie do informacji publicznej) — t.j. Dz.U. 2022 poz. 902 (zm. 2025/1844 od 2026-07-01 — art. 10).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-11-14 (W-1: terminy i progi porównane z t.j.).
**Stan prawny na dzień:** 2026-11-14 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Status:** moduł klasy kancelaryjnej — poziom DR-03
**Źródło weryfikacji:** UDIP — Dz.U. 2022 poz. 902 t.j. ze zm. | KPA — Dz.U. 2025 poz. 1691 | PPSA — Dz.U. 2026 poz. 143
**Data weryfikacji online:** 2026-06-05
**Zasada:** Każde brzmienie przepisu przed powołaniem → isap.sejm.gov.pl

---

## 1. CORE

### Zakres modułu
Wniosek o udostępnienie informacji publicznej, odmowa udostępnienia (decyzja administracyjna), informacja przetworzona (wymóg szczególnej istotności dla interesu publicznego), bezczynność organu, ponowne rozpatrzenie / skarga do WSA, BIP, re-use informacji sektora publicznego, wyłączenia (prywatność, tajemnica, ochrona danych), udostępnianie informacji przez organy JST i centralne.

### Akty i źródła kontrolne

| Akt | Dz.U. |
|---|---|
| Ustawa o dostępie do informacji publicznej (UDIP) | Dz.U. 2022 poz. 902 t.j. ze zm. — weryfikuj w ELI (RZĄD 1) |
| KPA | Dz.U. 2025 poz. 1691 t.j. |
| PPSA | Dz.U. 2026 poz. 143 t.j. |
| RODO (Rozp. UE 2016/679) | stosowane bezpośrednio |
| Ustawa o re-use (ponowne wykorzystywanie informacji sektora publicznego) | weryfikuj aktualny t.j. w ELI (RZĄD 1) |

---

## 2. INTAKE

```
□ Czy adresat jest podmiotem zobowiązanym (organ władzy publicznej, podmiot
  wykonujący zadania publiczne)?
□ Czy żądana informacja jest informacją publiczną?
□ Czy inna ustawa nie określa odmiennego trybu (art. 1 ust. 2 UDIP)? Wtedy stosuje się ją, nie UDIP, np.:
  informacja o środowisku → ustawa OOŚ (Dz.U. 2026 poz. 670) art. 8–20: miesiąc, do 2 miesięcy
  w sprawie skomplikowanej (art. 14), odmowa decyzją (art. 20) —
  `dr-09` → `mod-ustawa-OOS-oceny-srodowiskowe.md`; strona chce akt swojej sprawy → art. 73 KPA
□ Czy informacja jest prosta czy przetworzona?
□ Czy wystąpiła odmowa, milczenie, czy częściowe udostępnienie?
□ Jaka data złożenia wniosku i jaka data decyzji/milczenia?
□ Czy organ powołał wyłączenie: prywatność / tajemnica / ochrona danych?
□ Czy organ żąda wykazania interesu? Nie wolno (art. 2 ust. 2), poza szczególną istotnością dla interesu
  publicznego przy informacji przetworzonej (art. 3 ust. 1 pkt 1)
□ Termin udzielenia odpowiedzi — czy organ jest w zwłoce?
```

---

## 3. PROCEDURA

### Terminy — ABSOLUTNY PRIORYTET

```
Udostępnienie informacji:        niezwłocznie, nie później niż w 14 dniach
                                  (art. 13 ust. 1 UDIP — weryfikuj w ELI (RZĄD 1))
Przedłużenie do 2 miesięcy:      gdy organ nie może udostępnić w 14 dni (z każdego powodu, nie tylko
                                  przetworzenia) → w tym terminie musi podać powody opóźnienia i nowy
                                  termin; liczy się 2 miesiące od ZŁOŻENIA wniosku (art. 13 ust. 2)
Odwołanie od decyzji odmownej:   do organu wyższego stopnia (np. SKO) — KPA, 14 dni
                                  od doręczenia; organ odwoławczy rozpoznaje je w 14 dni
                                  (art. 16 ust. 2 pkt 1 UDIP)
Wniosek o ponowne rozpatrzenie:  do tego samego podmiotu — gdy odmówił podmiot NIEBĘDĄCY organem władzy
                                  publicznej, np. spółka komunalna (art. 17 ust. 2 UDIP), albo gdy decyzję
                                  w I instancji wydał minister lub SKO (art. 127 § 3 KPA)
Skarga do WSA na decyzję:        30 dni od doręczenia decyzji ostatecznej (art. 53 § 1 PPSA)
Skarga do WSA na bezczynność:    BEZ ponaglenia — UDIP go nie przewiduje, a KPA stosuje się tylko do
                                  decyzji (NSA III OSK 2753/24, 19.03.2025; pełny tekst: dlajurysty.pl, 2026-12-23); (bez terminu końcowego;
                                  dopuszczalna po upływie 14 dni albo terminu wskazanego według art. 13 ust. 2)
```

> ⚠️ Weryfikuj aktualne terminy w UDIP w ISAP — przepisy były nowelizowane.

### Mapa proceduralna

```
Wniosek (pisemny / e-mail / platforma ePUAP)
  ↓
Udostępnienie niezwłocznie lub w 14 dniach
  ↓ [ODMOWA]
Decyzja administracyjna (art. 16 UDIP) — musi mieć formę decyzji z uzasadnieniem
  ↓ [14 dni] ODWOŁANIE do organu wyższego stopnia (KPA; rozpoznanie w 14 dni —
     art. 16 ust. 2 pkt 1 UDIP). Wniosek o ponowne rozpatrzenie zamiast odwołania — gdy
     odmówił podmiot niebędący organem władzy publicznej (art. 17 ust. 2 UDIP) albo minister
     lub SKO w I instancji (art. 127 § 3 KPA).
  ↓ [30 dni od doręczenia decyzji ostatecznej] SKARGA DO WSA (art. 53 § 1 PPSA).
     Art. 52 § 3 PPSA pozwala pominąć WNIOSEK O PONOWNE ROZPATRZENIE (gdy to on
     przysługuje), ale NIE zwalnia z ODWOŁANIA do organu wyższego stopnia
     (art. 52 § 1–2: wyczerpanie środków zaskarżenia).
     ⛔ Także pominięcia wniosku nie ma przy decyzjach MSZ (sprawy cudzoziemców)
     i konsula (art. 52 § 3 zd. 2).
     ⚠️ art. 52 § 4 PPSA UCHYLONY. (Poprawione 2026-12-03, zgł. #168.)

  ↓ [MILCZENIE / BEZCZYNNOŚĆ]
  ↓ [po upływie terminu z art. 13 UDIP; bez ponaglenia z art. 37 KPA]
Skarga do WSA na bezczynność (art. 3 §2 pkt 8 PPSA)
  → WSA może: zobowiązać organ do udostępnienia + stwierdzić bezczynność +
    nałożyć grzywnę + przyznać sumę pieniężną wnioskodawcy

KASACJA do NSA: 30 dni od doręczenia stronie odpisu orzeczenia z uzasadnieniem (art. 177 § 1 PPSA;
  przymus radcowski/adwokacki)
```

### Podmiot zobowiązany — kwalifikator

```
ZAWSZE zobowiązany:
  □ Organ władzy publicznej (ministry, urzędy, sądy, prokuratura, ZUS, NFZ, ABW itd.)
  □ Organ samorządu terytorialnego
  □ Podmiot wykonujący zadania publiczne LUB dysponujący majątkiem publicznym (art. 4 ust. 1 pkt 5)
  □ Osoba prawna, w której Skarb Państwa, JST albo samorząd gospodarczy lub zawodowy ma pozycję
    dominującą (art. 4 ust. 1 pkt 5)
  □ Partia polityczna oraz reprezentatywna organizacja związkowa i pracodawców (art. 4 ust. 2)

UWAGA — nie każdy podmiot to organ władzy:
  □ Prywatna spółka handlowa — NIE (chyba że wykonuje zadania publiczne lub dysponuje majątkiem
    publicznym)
  □ Stowarzyszenie — NIE (co do zasady)
  □ Kościoły — NIE w sprawach wyznaniowych; TAK w zakresie majątku publicznego
```

### Informacja publiczna — kwalifikator

```
JEST informacją publiczną:
  □ Treść decyzji administracyjnych (w tym dane stron, gdy uzasadnia to interes publiczny)
  □ Dokumenty urzędowe — każdy sporządzony przez organ w zakresie jego zadań
  □ Dane o wydatkach publicznych
  □ Umowy zawarte przez organ z podmiotami zewnętrznymi (od 1.07.2026 umowy udostępnionej w Centralnym
    Rejestrze Umów JSFP szukaj w rejestrze — wniosek służy, gdy jej tam nie ma, art. 10 ust. 1)
  □ Wynagrodzenia urzędników (imiennie — kontrowersyjne; weryfikuj orzecznictwo NSA)
  □ Dane o działalności organów (struktura, majątek, polityki)

NIE jest informacją publiczną:
  □ Informacje wewnętrzne robocze (notatki służbowe bez waloru decyzyjnego)
  □ Prywatna korespondencja urzędnika (prywatna, nie służbowa)

JEST informacją publiczną, ale z OGRANICZONYM dostępem (art. 5) — odmowa wymaga DECYZJI (art. 16 ust. 1),
nie zwykłego pisma:
  □ Informacje niejawne i objęte tajemnicą ustawową (skarbowa, bankowa, lekarska, adwokacka,
    notarialna)
  □ Prywatność osoby fizycznej i tajemnica przedsiębiorcy (nie dotyczy osób pełniących funkcje
    publiczne w związku z tą funkcją)
```

### Informacja przetworzona

```
Definicja: informacja, której udzielenie wymaga znacznego nakładu pracy organu
  (tworzenie nowych zestawień, analiz, wyciągów z danych)

Warunek udostępnienia informacji przetworzonej:
  → Wnioskodawca musi wykazać SZCZEGÓLNĄ ISTOTNOŚĆ dla interesu publicznego
  → Samo powołanie się na „kontrolę obywatelską" nie wystarczy
  → Orzecznictwo NSA: weryfikuj pod kątem konkretnej sprawy

Procedura:
  Organ może wezwać do uzupełnienia wniosku o wykazanie interesu
  → Brak wykazania → odmowa w drodze decyzji
```

---

## 4. WYŁĄCZENIA — KWALIFIKATOR

| Podstawa wyłączenia | Przepis | Tryb |
|---|---|---|
| Prywatność osoby fizycznej | art. 5 ust. 2 UDIP | Decyzja z uzasadnieniem |
| Tajemnica przedsiębiorcy | art. 5 ust. 2 UDIP | Decyzja z uzasadnieniem |
| Informacja niejawna | art. 5 ust. 1 UDIP | Decyzja z uzasadnieniem |
| Ochrona danych osobowych (RODO) | art. 5 ust. 2 UDIP + RODO | Decyzja lub anonimizacja |
| Tajemnica skarbowa / bankowa / lekarska | przepisy szczególne | Decyzja |

```
⚠️ UWAGA — osoby pełniące funkcje publiczne:
  Prywatność ustępuje wobec przejrzystości ich działania w sferze publicznej.
  → Wynagrodzenia prezesów spółek z udziałem Skarbu Państwa — info publiczna
  → Imiona i nazwiska urzędników decydujących — info publiczna
  → Dane prywatne tych osób (adres zamieszkania, dane rodziny) — nie-info publiczna
```

---

## 5. DOWODY

| Teza | Dowód | Źródło | Siła | Luka | Działanie |
|---|---|---|---|---|---|
| Złożenie wniosku w terminie | Potwierdzenie doręczenia / e-mail z datą | wnioskodawca | wysoka | brak potwierdzenia | ePUAP / list polecony |
| Bezczynność organu | Daty: wniosek vs brak odpowiedzi | korespondencja | wysoka | — | po upływie 14 dni (lub terminu z art. 13 ust. 2) → skarga do WSA |
| Odmowa bez formy decyzji | Pismo odmowne bez oznaczenia „decyzja" | organ | wysoka | — | zarzut braku formy → skarga do WSA |
| Informacja jest publiczna | Charakter dokumentu / zakres zadań organu | charakter prawny | wysoka | spór o charakter | orzecznictwo NSA |
| Wykazanie interesu (inf. przetworzona) | Działalność wnioskodawcy, cel publiczny | wnioskodawca | średnia | subiektywność | konkretne uzasadnienie |

---

## 6. STRATEGIA

### Perspektywa wnioskodawcy

1. Wniosek sformułuj precyzyjnie — dokumenty zidentyfikowane, zakres określony.
2. Przy bezczynności — skarga do WSA po bezskutecznym upływie terminu, bez ponaglenia (art. 21 UDIP: akta w 15 dni, rozpoznanie w 30 dni).
3. Odmowa bez formy decyzji to wadliwość procesowa — żądaj decyzji na piśmie.
4. Wyłączenie prywatności lub tajemnicy — kwestionuj zakres (czy wszystkie dane są objęte?).
5. Przy informacji przetworzonej — uzasadnij interes publiczny konkretnie i szczegółowo.

### Perspektywa organu

1. Odmowa wymaga formy decyzji z pełnym uzasadnieniem — brak formy = wadliwość.
2. Przy wątpliwości co do zakresu wyłączenia — anonimizacja jest bezpieczniejsza niż odmowa.
3. Termin 14 dni jest bezwzględny — przy potrzebie przedłużenia powiadom w terminie.

### Ryzyka

| Ryzyko | Opis | Działanie zaradcze |
|---|---|---|
| Odmowa bez decyzji | WSA uzna to za bezczynność | Żądaj decyzji pisemnie |
| Przekroczenie terminu skargi | Skarga niedopuszczalna | Pilnuj 30 dni od doręczenia decyzji po odwołaniu albo ponownym rozpatrzeniu |
| Brak wykazania interesu (inf. przetworzona) | Odmowa udostępnienia | Uzasadnij szczegółowo działalność i cel publiczny |
| Wyłączenie zbyt szerokie | Anonimizacja zamiast odmowy | Kwestionuj zakres wyłączenia |

---

## 7. ORZECZNICTWO

```
web_search: "dostęp informacja publiczna bezczynność NSA orzeczenia.nsa.gov.pl 2025 2026"
web_search: "informacja przetworzona szczególna istotność interes publiczny NSA"
web_search: "odmowa informacji publicznej prywatność funkcjonariusz publiczny NSA"
web_search: "UDIP BIP ustawa dostęp informacja Dz.U. 2022 poz. 902 isap"
```

---

## 8. QUALITY GATE

- [ ] Podmiot zobowiązany ustalony (organ władzy / podmiot publiczny)?
- [ ] Charakter informacji: publiczna / przetworzona / wyłączona?
- [ ] Termin udzielenia odpowiedzi — czy organ jest w zwłoce?
- [ ] Forma odmowy: decyzja administracyjna (czy tylko pismo)?
- [ ] Termin skargi do WSA obliczony?
- [ ] Aktualne brzmienie UDIP zweryfikowane w ISAP?

---

## 9. OUTPUT

1. Stan faktyczny; 2. Kwalifikacja (podmiot zobowiązany / charakter informacji); 3. Stan prawny (Dz.U. z ISAP); 4. Terminy; 5. Matryca dowodowa; 6. Zarzuty i kontrargumenty; 7. Analiza ryzyk; 8. Strategia; 9. Rekomendacja (odwołanie albo wniosek o ponowne / skarga do WSA); 10. Kontrola ISAP/temporalności.

---

## POWIĄZANIA

| Sytuacja | Skill / Moduł |
|---|---|
| KPA (postępowanie administracyjne ogólnie) | `dr-05` → `mod-KPA-postepowanie-administracyjne` |
| RODO / ochrona danych osobowych | `dr-11` → moduł RODO |
| Pismo: wniosek / skarga na bezczynność | `pisma-procesowe-v3` |
| Orzecznictwo NSA | `orzeczenia-sadowe-v2` |
| Samorząd terytorialny (BIP gminny) | `dr-08` |

---

## ŹRÓDŁA ONLINE

- UDIP: https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20220000902
- NSA (orzeczenia UDIP): https://orzeczenia.nsa.gov.pl
- CBOSA: https://orzeczenia.nsa.gov.pl

---

## ANEKS — RE-USE: PONOWNE WYKORZYSTYWANIE INFORMACJI SEKTORA PUBLICZNEGO

**Akt:** Ustawa o otwartych danych i ponownym wykorzystywaniu informacji sektora publicznego — Dz.U. 2023 poz. 1524 t.j. ✅ VER: isap.sejm.gov.pl 2026-06-05

```
Re-use ≠ UDIP:
  UDIP: prawo dostępu do informacji (treść)
  Re-use: prawo do ponownego wykorzystywania (dane, zbiory danych otwartych)

Warunki re-use:
  → Informacje udostępnione w BIP lub na wniosek
  → Podmiot zobowiązany może nałożyć warunki (licencja standardowa lub szczególna)
  → Opłata: zasadą jest brak opłaty (art. 17); wyjątkowo dodatkowe koszty przygotowania lub przekazania
    informacji w żądany sposób (art. 18); muzea mogą więcej (art. 19)

Wniosek o re-use:
  → Termin rozpatrzenia: 14 dni od otrzymania wniosku; przy opóźnieniu najwyżej 2 miesiące od jego
    złożenia (art. 40)
  → Oferta z warunkami lub opłatą: w 14 dni sprzeciw albo zawiadomienie o przyjęciu; milczenie =
    wycofanie wniosku (art. 41 ust. 2); po sprzeciwie podmiot wydaje decyzję (art. 41 ust. 3)
  → Odmowa: decyzja administracyjna; odwołanie od niej i od decyzji o warunkach lub opłacie do
    ministra właściwego do spraw informatyzacji (art. 43 ust. 1), potem WSA
```

**Źródła:** https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20230001524

---

## UWAGA DOTYCZĄCA Dz.U. UDIP

```
Ostatni t.j. UDIP: Dz.U. 2022 poz. 902 (obwieszczenie z 23.03.2022)
  ✅ VER: isap.sejm.gov.pl 2026-06-05
Nowszy t.j. NIE ZOSTAŁ ogłoszony — Dz.U. 2022 poz. 902 jest aktualnym t.j.
  → Sprawdź zmiany po t.j. bezpośrednio w ELI (RZĄD 1): isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20220000902
```
