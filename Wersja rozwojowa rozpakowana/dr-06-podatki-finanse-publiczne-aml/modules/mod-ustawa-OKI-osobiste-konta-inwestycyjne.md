---
module: ustawa-OKI-osobiste-konta-inwestycyjne
version: "1.0"
verified_on: "2026-12-02"
coverage: "B — cała ustawa (rozdziały 1–6), podatek od wartości aktywów"
source_policy: "RZĄD 1 only"
---

# Osobiste konta inwestycyjne (OKI) i podatek od wartości aktywów

**Akt:** ustawa o osobistych kontach inwestycyjnych — Dz.U. 2026 poz. 1098 (akt pierwotny, bez t.j.; w życie 1.01.2027 (art. 46); bez zmian, ELI 2026-12-02). Akty wykonawcze: rozporządzenia MFiG — Dz.U. 2026 poz. 1569 (informacja o prowadzeniu OKI) i poz. 1578 (zeznanie o średniej wartości aktywów OKI).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z tekstem ELI DU/2026/1098 (2026-12-02).
**Stan prawny na dzień:** 2026-12-02 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

Ustawa wchodzi w życie 1.01.2027 — do tego dnia OKI nie istnieje; pytania o 2026 r. rozstrzygaj według dotychczasowych przepisów PIT.

## 1. Konto (rozdział 2)

- Jeden inwestujący na koncie; umowę zawiera osoba fizyczna, która ukończyła 18 lat; można mieć więcej niż jedno OKI (art. 3).
- Aktywa OKI — katalog zamknięty w art. 2 ust. 1 pkt 1 (m.in. środki na rachunku bankowym, rachunek pieniężny w domu maklerskim, obligacje skarbowe oszczędnościowe, jednostki UFK, funduszy inwestycyjnych i DFE, papiery na rynku regulowanym lub w ASO).
- Umowa parasolowa i koordynator (art. 4); treść umowy (art. 5); rejestracja aktywów wyłącznie na OKI (art. 8); waluta (art. 14); wypłata transferowa (art. 15–16); likwidacja lub upadłość instytucji (art. 17); nadzór KNF (art. 19).
- Nazwa „osobiste konto inwestycyjne” / „OKI” zastrzeżona (art. 20); bezprawne użycie — grzywna do 1 000 000 zł albo pozbawienie wolności do lat 3, albo obie kary (art. 31).

## 2. Podatek od wartości aktywów (rozdział 3)

| Element | Reguła | Przepis |
|---|---|---|
| Podatnik | inwestujący, niezależnie od rezydencji | art. 21 |
| Przedmiot | wartość aktywów OKI, niezależnie od państwa inwestycji | art. 22 |
| Podstawa | suma średnich wartości aktywów na wszystkich OKI (suma dziennych wycen powiększona o wpłaty i podzielona przez dni posiadania; wpłat z dnia bez wypłat ani nadwyżki wpłat nad wypłatami z tego samego dnia nie dolicza się — art. 23 ust. 4) | art. 23–24 |
| Stawka | 19% stopy referencyjnej NBP z 31 października roku poprzedniego, nie mniej niż 0,1%; obwieszczenie MF w M.P. do 30 listopada | art. 25 |
| Stawka 2027 | 0,85% | art. 43 |
| Zwolnienie | do 25 000 zł średniej wartości aktywów niskiego ryzyka (m.in. rachunek w złotych, obligacje skarbowe oszczędnościowe, bony skarbowe, wskazane fundusze) i do 100 000 zł pozostałych wskazanych aktywów (fundusze z co najmniej 70% kwalifikowanych aktywów, obligacje i listy zastawne w złotych, akcje, prawa do akcji i prawa poboru spółek z kapitałem w złotych, środki na rachunku pieniężnym); łącznie z obu grup nie więcej niż 100 000 zł | art. 26 ust. 1–2 |
| Informacje | instytucja finansowa — informacja imienna; e-Urząd Skarbowy | art. 27–28 |
| Zeznanie i zapłata | zeznanie przez e-Urząd Skarbowy od 15 marca do 31 maja roku następnego; zapłata do 31 maja | art. 29 |
| Organ właściwy | miejsce zamieszkania inwestującego (przy zmianie — w ostatnim dniu roku); bez zamieszkania w Polsce — Naczelnik Trzeciego US Warszawa-Śródmieście | § 2b i 12a rozp. o właściwości, t.j. Dz.U. 2026 poz. 152 zm. Dz.U. 2026 poz. 1800 (od 1.01.2027) |

Wysokość stawki na rok podatkowy po 2027 r. — wyłącznie z obwieszczenia w M.P. (art. 25 ust. 2); nie licz z pamięci.

## 3. Zmiany (rozdział 5)

PIT: przychody (dochody) z aktywów OKI wyłączone z ustawy o PIT (art. 32 pkt 1 — art. 2 ust. 1 pkt 10 ustawy o PIT); zmiany Ordynacji podatkowej, ustawy o KAS (pisma akceptowane automatycznie, art. 35ca–35cc), obrocie instrumentami, funduszach i nadzorze (art. 33–42).

## 4. Powiązania

PIT od kapitałów — moduły PIT DR-06; IKE/IKZE/OIPE — `mod-ustawa-OIPE-PEPP` (DR-02); stopa referencyjna NBP — `shared/tools/dane_kalkulatory.json`.
