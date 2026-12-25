# mod-PZP-wykonanie-umowy-compliance

**Akt:** PZP (Prawo zamówień publicznych) — t.j. Dz.U. 2026 poz. 793 (zm. po t.j.: 2026/1347 od 2026-12-01 — art. 214, 364; 2026/1542 [OD 2027-01-01: 2026/1542] — art. 11).
**Akt:** UCW (ustawa o certyfikacji wykonawców zamówień publicznych) — akt pierwotny, bez t.j.: Dz.U. 2025 poz. 1235 (zm.: 2026/421 od 2026-07-12 — art. 37).
**Akt:** KC (Kodeks cywilny) — t.j. Dz.U. 2026 poz. 795 (przyszłe ujęte w t.j.: 2026/507 [OD 2028-11-01: 2026/507] — art. 860 § 3 (dodany), art. 860 § 4 (dodany)).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-16 (W-1: terminy, progi i kwoty porównane z t.j.).
**Stan prawny na dzień:** 2026-12-16 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Hasła spraw:** kary umowne w zamówieniu publicznym, waloryzacja wynagrodzenia, zmiana umowy o zamówienie, nienależyte wykonanie umowy, podwykonawca

**Status:** moduł uzupełniający do `mod-PZP-zamowienia-publiczne-KIO.md`
**Wydzielony:** 2026-06-14 (audyt — moduł nadrzędny >400 linii, podział tematyczny)
**Źródło weryfikacji:** PZP — Dz.U. 2026 poz. 793 t.j. (obwieszczenie 27.05.2026; zastępuje t.j. 2024.1320) ✅ VER: 2026-08-15
**Zasada:** Każde brzmienie przepisu i kwota → weryfikuj w ELI (RZĄD 1) / uzp.gov.pl przed powołaniem

---

## Zakres modułu

Trzy zagadnienia dotyczące **etapu wykonania zamówienia** (po wyborze wykonawcy),
wydzielone z modułu głównego dla przejrzystości:

1. Compliance SWZ/OPZ (art. 99 PZP) — kontrola opisu przedmiotu zamówienia
2. Podwykonawstwo (art. 462–465 PZP)
3. Zabezpieczenie należytego wykonania (art. 449–453 PZP)

Moduł główny (`mod-PZP-zamowienia-publiczne-KIO.md`) pokrywa: progi, terminy,
tryby, wykluczenie, odrzucenie oferty, środki ochrony prawnej (KIO), zmianę
umowy (art. 454–455), certyfikację wykonawców.

---

## 1. SUB-MODUŁ COMPLIANCE SWZ / OPZ (art. 99 PZP)

*Stosuj gdy: SWZ dostarczona do weryfikacji / pytanie o art. 99 ust. 4–5 PZP / parametry techniczne / zarzut preferowania produktu*

### Podstawa prawna (weryfikuj w ELI (RZĄD 1))

| Przepis | Treść (skrót) |
|---|---|
| art. 99 ust. 1 PZP | Opis jednoznaczny i wyczerpujący |
| art. 99 ust. 4 PZP | **Zakaz** wskazania znaków towarowych, patentów, specyficznego pochodzenia |
| art. 99 ust. 5 PZP | Wyjątek: tylko gdy zamawiający nie może opisać przedmiotu wystarczająco precyzyjnie i zrozumiale + klauzula „**lub równoważny**" |
| art. 99 ust. 6 PZP | Obowiązek określenia **kryteriów równoważności** |

### Sekwencja weryfikacji SWZ

```
KROK C1 — Identyfikacja przedmiotu zamówienia (OPZ):
  □ Kody CPV
  □ Parametry techniczne / funkcjonalne
  □ Czy wskazano markę / model / patent / certyfikat producenta?
  □ Czy jest klauzula „lub równoważny"?
  □ Czy określono kryteria równoważności?

KROK C2 — Test jedynego produktu:
  □ Czy parametry tworzą kombinację cech pasującą tylko do jednego produktu?
  □ Czy wymagania opisano wartościami równymi zamiast min/max?
  □ Czy kilka pozornie neutralnych parametrów łącznie wskazuje jeden model?
  □ Czy użyto nazw własnych / numerów katalogowych / technologii własnościowej?
  Wynik: RYZYKO WYSOKIE / ŚREDNIE / NISKIE

KROK C3 — Porównanie parametrów produktu z SWZ:
  Tabela: [parametr | wymagana wartość | oferowana wartość | wynik ✅/❌/⚠️]
  Przy ❌ lub ⚠️ → pytanie do zamawiającego (art. 135 PZP)

KROK C4 — Pytanie do zamawiającego; obowiązek odpowiedzi tylko, gdy wniosek wpłynie najpóźniej
  14 dni (7 dni przy skróconym terminie z art. 138 ust. 2 pkt 2) przed upływem terminu składania
  ofert — art. 135 ust. 2 PZP; w trybie podstawowym 4 dni — art. 284 ust. 2 PZP:
  Wzór: "Dot. [nr postępowania], SWZ rozdział [X], pkt [Y]:
  Prosimy o wyjaśnienie czy wymóg [opis] jest bezwzględny, czy możliwe jest
  zaoferowanie urządzenia o parametrach [opis alternatywny] spełniającego tę samą funkcję.
  Jeśli tak — jakie kryteria równoważności zostaną zastosowane?"

KROK C5 — Podstawa odwołania (gdy naruszenie art. 99 ust. 4 PZP):
  Zarzut: naruszenie art. 99 ust. 4 w zw. z art. 16 pkt 1–2 PZP
  Żądanie: zmiana OPZ poprzez usunięcie preferowania + dodanie klauzuli równoważności
           z mierzalnymi kryteriami (art. 99 ust. 5–6 PZP)

Orzecznictwo KIO — zasada neutralności opisu: weryfikuj na orzeczenia.uzp.gov.pl (Faza 1-K, orzeczenia-sadowe-v2; kio.gov.pl nie hostuje wyszukiwarki)
```

> Odwołanie wynikające z naruszenia art. 99 PZP — procedura, terminy i treść
> odwołania → `mod-PZP-zamowienia-publiczne-KIO.md` sekcja 8 (Środki ochrony prawnej).

---

## 2. PODWYKONAWSTWO (art. 462–465 PZP)

```
OBOWIĄZKI WYKONAWCY:
  □ Wskazanie w ofercie części powierzanych podwykonawcom i ich nazw (jeśli znani) — gdy zamawiający
     tego zażąda (art. 462 ust. 2)
  □ Podanie danych podwykonawców przed przystąpieniem do wykonania: roboty budowlane i usługi w miejscu
     pod bezpośrednim nadzorem zamawiającego (ust. 3); przy pozostałych — na jego żądanie (ust. 4)
  → Podstawy wykluczenia wobec podwykonawcy: zamawiający może je badać, jeżeli
     przewidział to w dokumentach zamówienia; gdy zachodzą — żąda zastąpienia
     podwykonawcy w wyznaczonym terminie (art. 462 ust. 3, 5–6)
  → Roboty budowlane: projekt umowy o podwykonawstwo i kopia zawartej umowy
     (7 dni od zawarcia) przedkładane zamawiającemu; zastrzeżenia / sprzeciw
     zamawiający zgłasza na piśmie pod rygorem nieważności W TERMINIE
     OKREŚLONYM W UMOWIE (art. 464 ust. 3 i 6 w zw. z art. 437 ust. 1 pkt 2);
     brak zastrzeżeń / sprzeciwu w terminie = akceptacja (ust. 4 i 7)
  → Termin zapłaty podwykonawcy w umowie o podwykonawstwo: najwyżej 30 dni od
     doręczenia faktury lub rachunku (art. 464 ust. 2)
  → Roboty budowlane — także umowy o podwykonawstwo na DOSTAWY lub USŁUGI: kopia w 7 dni od
     zawarcia, poza umowami poniżej 0,5 % wartości umowy i o przedmiocie wskazanym w dokumentach
     zamówienia; wyłączenie nie działa powyżej 50 000 zł, a zamawiający może określić niższą wartość
     (art. 464 ust. 8)
  (Poprawione 2026-12-03, zgł. #168: wcześniej „sprzeciw 14 dni (art. 464)”.)

BEZPOŚREDNIA ZAPŁATA ZAMAWIAJĄCEGO NA RZECZ PODWYKONAWCY (art. 465 PZP):
  → Tylko przy umowach na roboty budowlane: wymagalne wynagrodzenie z umowy zaakceptowanej przez
    zamawiającego (roboty) albo mu przedłożonej (dostawy, usługi), gdy zobowiązany uchyla się od
    zapłaty (ust. 1); należności powstałe po akceptacji / przedłożeniu, bez odsetek (ust. 2–3)
  → Zamawiający daje wykonawcy co najmniej 7 dni na pisemne uwagi (ust. 4), po czym płaci, odmawia
    albo składa kwotę do depozytu sądowego (ust. 5)
  → Wypłaconą kwotę potrąca z wynagrodzenia wykonawcy (ust. 6)
  → Obok tego solidarna odpowiedzialność zamawiającego jako inwestora za roboty zgłoszone przed ich
    rozpoczęciem, chyba że złożył sprzeciw (art. 647¹ § 1 KC w zw. z art. 465 ust. 8 PZP)

UDOSTĘPNIENIE ZASOBÓW przez podmioty trzecie (art. 118–123 PZP):
  → Wykonawca może polegać na zdolnościach podmiotu trzeciego
  → Wymaga: zobowiązania podmiotu trzeciego albo innego podmiotowego środka dowodowego, że wykonawca
    będzie dysponował zasobami — składanych z wnioskiem albo ofertą (art. 118 ust. 3)
  → Podmiot trzeci odpowiada solidarnie z wykonawcą za SZKODĘ zamawiającego wskutek
    nieudostępnienia zasobów (sytuacja finansowa lub ekonomiczna), chyba że bez winy (art. 120)
    (KOREKTA 2026-12-23: było „solidarnie za wykonanie”; t.j. 2026/793)
  ⚠️ Weryfikuj aktualne przepisy art. 462–465 PZP w ELI (RZĄD 1)
```

---

## 3. ZABEZPIECZENIE NALEŻYTEGO WYKONANIA (art. 449–453 PZP)

```
CZY ZABEZPIECZENIE JEST WYMAGANE: art. 449–453 nie wiążą go z progami UE
  (dawny zapis „obowiązek ≥ progów UE” błędny — zgł. #168). Zabezpieczenie
  wnosi się przed zawarciem umowy, chyba że ustawa stanowi inaczej lub
  zamawiający określi inny termin w dokumentach zamówienia (art. 449 ust. 3).

WYSOKOŚĆ (art. 452): do 5% ceny całkowitej z oferty albo maksymalnej wartości
  nominalnej zobowiązania (ust. 2); do 10%, gdy uzasadnia to przedmiot lub
  ryzyko, co zamawiający opisał w SWZ / dokumentach zamówienia (ust. 3).
  Umowa > 1 rok: za zgodą zamawiającego tworzenie z potrąceń, przy zawarciu
  min. 30% kwoty, pełna kwota do połowy okresu umowy (ust. 4–7).

FORMY (art. 450): według wyboru wykonawcy (ust. 1) — pieniądz; poręczenia
  bankowe lub SKOK; gwarancje bankowe; gwarancje ubezpieczeniowe; poręczenia
  podmiotów z art. 6b ust. 5 pkt 2 ustawy o PARP. Za zgodą zamawiającego
  (ust. 2) — weksle z poręczeniem wekslowym banku lub SKOK; zastaw na
  papierach wartościowych SP lub JST; zastaw rejestrowy. (Brak w ustawie
  „cesji wierzytelności” i limitu „weksli do 20%” — usunięte, zgł. #168.)

ZWROT (art. 453): w 30 dni od wykonania zamówienia i uznania go za należycie
  wykonane (ust. 1); na roszczenia z rękojmi lub gwarancji można pozostawić
  do 30% zabezpieczenia, zwracane najpóźniej w 15. dniu po upływie okresu
  rękojmi lub gwarancji (ust. 2–3); częściowy zwrot, jeśli przewidziano to w
  dokumentach zamówienia (ust. 4).
(ELI t.j. 2026/793, 2026-12-03)

GWARANCJA JAKOŚCI (różna od zabezpieczenia!):
  → Część oferty — wykonawca określa warunki gwarancji
  → Spory o gwarancję w toku realizacji rozstrzyga sąd powszechny albo mediacja / polubowne
    rozwiązanie sporu (art. 591 PZP); KIO orzeka tylko o czynnościach i zaniechaniach zamawiającego
    w postępowaniu o udzielenie zamówienia (art. 513 PZP)
  ⚠️ Weryfikuj aktualne art. 449–453 PZP w ELI (RZĄD 1)
```

---

## 4. CERTYFIKACJA WYKONAWCÓW (Dz.U. 2025 poz. 1235 — od 12.07.2026)

```
CO TO JEST:
  Certyfikat = urzędowe potwierdzenie przez akredytowany podmiot certyfikujący że:
  □ Nie zachodzą podstawy wykluczenia (art. 108–109 PZP)
  □ Wykonawca spełnia wskazane w certyfikacie warunki udziału

KORZYŚCI:
  Certyfikat zastępuje podmiotowe środki dowodowe w swoim zakresie (art. 124 ust. 2 PZP),
  nie JEDZ / oświadczenie z art. 125 ust. 1 PZP; co do art. 109 ust. 1 pkt 1 PZP (podatki, składki)
  zamawiający może mimo certyfikatu żądać środków dowodowych (art. 124 ust. 4)
  Wielokrotne użycie w różnych postępowaniach

PODMIOTY CERTYFIKUJĄCE:
  Akredytowane przez PCA (Polskie Centrum Akredytacji)
  Weryfikuj rejestr: pca.gov.pl / uzp.gov.pl

STATUS: Obowiązuje od 12.07.2026; część przepisów wcześniej (art. 14, 19–23, 25, 32–35 oraz zmiana
art. 11 ust. 4 PZP), a poziomy zdolności dla dostaw i usług po 4 latach od ogłoszenia (art. 42)
⚠️ Nowe — weryfikuj aktualną praktykę i interpretacje UZP
web_search: "certyfikacja wykonawców zamówień publicznych Dz.U. 2025 poz. 1235 PCA UZP"
```

> Szczegółowy framework certyfikacji (procedura wniosku, zakres certyfikatu,
> rejestr akredytowanych podmiotów) → `mod-ustawa-PZP-certyfikacja-wykonawcow`.

---

## POWIĄZANIA

| Sytuacja | Skill / Moduł |
|---|---|
| Odwołanie do KIO (procedura, terminy) | `mod-PZP-zamowienia-publiczne-KIO.md` sekcja 8 |
| Zmiana umowy (art. 454–455) | `mod-PZP-zamowienia-publiczne-KIO.md` sekcja 9 |
| Projekt pisma / pytania do zamawiającego | `pisma-procesowe-v3` / `pisma-proste-v2` |
| Analiza umowy / aneksów | `analizator-umow-v1` |

---

## ŹRÓDŁA ONLINE

- PZP: https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000793
- KIO (wyroki, wyszukiwarka): https://orzeczenia.uzp.gov.pl (kio.gov.pl nie hostuje wyszukiwarki od korekty 2026-07-05d)
- UZP (wytyczne): https://uzp.gov.pl

---

## ⚖️ DISCLAIMER

Po zakończeniu analizy: `view shared/DISCLAIMER.md` — wariant wg trybu (PRAWNIK/LAIK).
