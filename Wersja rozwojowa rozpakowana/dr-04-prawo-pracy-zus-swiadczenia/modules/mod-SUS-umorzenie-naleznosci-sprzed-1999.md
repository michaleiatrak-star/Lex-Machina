---
module: SUS-umorzenie-naleznosci-sprzed-1999
version: "1.0"
verified_on: "2027-01-02"
coverage: "B — cała ustawa (art. 1–11)"
source_policy: "RZĄD 1 only"
---

# Umorzenie z mocy prawa należności ZUS powstałych przed 1.01.1999

**Akt:** ustawa o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. — Dz.U. 2026 poz. 1476 (akt pierwotny, bez t.j.; ogłoszona 9.11.2026; w życie 2027-05-01, a art. 3, art. 4 ust. 2, art. 5 i art. 9 — od 2026-11-24; bez zmian, ELI 2027-01-02).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z tekstem ELI DU/2026/1476 (2027-01-02).
**Stan prawny na dzień:** 2027-01-02 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

## ⚡ TERMIN BIEGNIE PRZED WEJŚCIEM USTAWY W ŻYCIE

| Zdarzenie | Termin | Przepis |
|---|---|---|
| ZUS zawiadamia osobę, która opłacała składki **za siebie** (działalność, współpraca, inny tytuł), o możliwości odstąpienia od umorzenia | 30 dni od 24.11.2026 | art. 3 ust. 1 |
| Oświadczenie o odstąpieniu do ZUS | **30 dni od doręczenia zawiadomienia; termin nie podlega przywróceniu** | art. 3 ust. 3–4 |
| Umorzenie z mocy prawa, jeżeli nie było skutecznego oświadczenia | 1.05.2027 | art. 1, art. 11 |

- Zawiadomienie trafia na profil PUE ZUS, a bez profilu — na ostatni adres zgłoszony w ZUS (art. 3 ust. 2). Nieodebrane pismo na profilu uważa się za doręczone po 14 dniach od umieszczenia; przy adresie do doręczeń elektronicznych w bazie (BAE) doręcza się na ten adres, z datą według art. 42 ustawy o doręczeniach elektronicznych (art. 71ab ust. 1–3 i 6 SUS).
- **Pierwszy krok w sprawie:** profil PUE ZUS i skrzynka e-Doręczeń klienta → data doręczenia zawiadomienia → koniec 30 dni → decyzja, czy odstąpić (tabela „Odstąpić czy nie”).
- Zawiadomienia nie ma, a zadłużenie istnieje: ustal to w ZUS na piśmie; 30-dniowy termin oświadczenia liczy się od doręczenia zawiadomienia, nie od dnia ustawy.

## 1. Co się umarza (art. 1)

- **Nieprzedawnione** należności powstałe przed 1.01.1999 z tytułu składek na: ubezpieczenie społeczne (ustawa z 25.11.1986, także dodatkowe składki za warunki pracy i składki od świadczeń górniczych — ust. 1 pkt 1), ubezpieczenie twórców, agentów i zleceniobiorców, prowadzących działalność gospodarczą, duchownych (pkt 2), Fundusz Pracy (pkt 3), FGŚP (pkt 4).
- Razem z nimi odsetki za zwłokę, dodatkowe opłaty, opłaty prolongacyjne, koszty upomnienia i koszty egzekucyjne (ust. 2).
- ⛔ Należność **przedawniona** nie jest objęta: umorzenie nie zastępuje zarzutu przedawnienia, a oświadczenie o odstąpieniu dotyczy tylko długu nieprzedawnionego. Przedawnienie badaj osobno (`mod-SUS-ZUS-ubezpieczenia-spoleczne`).
- Bez decyzji; informacja na PUE ZUS albo na ostatni adres (art. 2).

## 2. Odstąpić czy nie (art. 3 ust. 3–6, art. 6–8)

| Skutek | Umorzenie (nic nie robię) | Odstąpienie (oświadczenie) |
|---|---|---|
| Dług, odsetki, koszty egzekucyjne | wygasają 1.05.2027 | zostają w całości (art. 1 ust. 3) |
| Kapitał początkowy (art. 173 ust. 1 FUS) | okres umorzonych składek **nie jest uwzględniany** (art. 6 ust. 1 pkt 1) | na zasadach ogólnych |
| Podstawa obliczenia emerytury (art. 25 FUS) | umorzonych składek nie wlicza się (pkt 2) | na zasadach ogólnych |
| Prawo i wysokość emerytur, rent, świadczeń zależnych od stażu | okres nie jest uwzględniany (pkt 3) | na zasadach ogólnych |
| Okres zatrudnienia w prawie pracy (art. 302¹ § 1 KP) | **wlicza się** mimo umorzenia (art. 8) | na zasadach ogólnych |

- Skutki z art. 6 dotyczą prowadzącego działalność, osoby współpracującej i innych opłacających składki **za siebie**; osoby urodzone przed 1.01.1949, dla których ustala się kapitał początkowy — odpowiednio (ust. 2). Świadczenia **innych** ubezpieczonych (np. pracowników płatnika) pozostają bez zmian (art. 7).
- Oświadczenie tylko co do **całości** należności, nieodwołalne i niezmienialne (art. 3 ust. 5); forma i braki według art. 63–66 KPA (ust. 6).
- Przed radą policz obie wersje: kwota długu z odsetkami wobec utraty okresu (staż do emerytury minimalnej, kapitał początkowy). Dane: ZUS — stan rozliczeń i informacja o okresach.

## 3. Postępowania w toku (art. 4–5)

- Egzekucja i zabezpieczenie wszczęte i niezakończone przed 1.05.2027 — umorzenie z mocy prawa (art. 4 ust. 1). Organ egzekucyjny inny niż dyrektor oddziału ZUS dostaje zawiadomienie najwcześniej 60 dni od 24.11.2026 i najpóźniej 30.04.2027 (ust. 2).
- Upadłość: zawiadomienie syndyka, sędziego-komisarza albo sądu o wierzytelnościach podlegających umorzeniu — te same granice (art. 5 ust. 1). Restrukturyzacja: nadzorca, zarządca, sędzia-komisarz albo sąd (ust. 2). Skutek dla listy wierzytelności i planu podziału → moduły PrUpad / PrRestr (DR-02).
- Do 30.04.2027 dług istnieje i może być egzekwowany; ustawa nie wstrzymuje czynności egzekucyjnych przed wejściem w życie.

## 4. Podatki i przepisy uzupełniające

- Umorzenie nie jest przychodem w PIT ani CIT (art. 10).
- W sprawach nieuregulowanych — SUS, t.j. Dz.U. 2026 poz. 1474 (art. 9).

## 5. Czego ustawa nie rozstrzyga

- Środka zaskarżenia odmowy uznania odstąpienia (np. ZUS twierdzi, że termin minął) ustawa nie wskazuje; przez art. 9 wchodzi SUS → żądaj decyzji i odwołuj się jak od decyzji ZUS (art. 83 SUS, `mod-SUS-ZUS-ubezpieczenia-spoleczne`). To wniosek z odesłania, bez orzecznictwa — zaznacz to w piśmie.
- Zwrotu składek już zapłaconych ustawa nie przewiduje.
