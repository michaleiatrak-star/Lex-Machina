---
name: mod-AD-akcyza-clo

**Standard jakości:** stosuj `prawo-polskie-v2/krajowe/shared/MODULE-STANDARD-POLISH-LAW.md` oraz `prawo-polskie-v2/krajowe/shared/POLISH-LAW-COMPLETENESS-MATRIX.md`.
description: |
  Moduł podatku akcyzowego. Stosuj ZAWSZE gdy użytkownik pyta o:
  - podatek akcyzowy (wyroby energetyczne, alkohol, tytoń, energia elektryczna,
    samochody osobowe) — stawki, zwolnienia, procedury, składy podatkowe
  - wiążącą informację akcyzową (WIA)
  - naruszenia celno-akcyzowe (KKS — kwalifikator karny-skarbowy)
  Cło, UCC, Nomenklatura Scalona (CN), WIT, wartość celna, FTA/GSP →
  `mod-UCC-clo-taryfa-celna.md` (wydzielony 2026-06-14).
  Powiązane: `mod-PIT-podatek-dochodowy-fizyczne.md` / `mod-CIT-podatek-dochodowy-prawne.md` / `mod-VAT-podatek-od-towarow-i-uslug.md` według podatku, `dr-10-zdrowie-farmacja-zywnosc-rolnictwo/modules/mod-REACH-CLP-chemikalia.md`, `dr-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-KSH-spolki-handlowe.md`.
compatibility:
  tools:
    - web_search
    - web_fetch
---

# mod-AD — Akcyza: Podatek Akcyzowy / WIA / KKS

**Akt:** VAT (ustawa o podatku od towarów i usług) — t.j. Dz.U. 2026 poz. 1263 (zm. po t.j.: 2026/1446 od 2026-11-18 — art. 2, 33, 33a, 33b, 41 (art. 34, 52, 138i od 2026-11-04, art. 7 noweli); 2026/1556 od 2026-12-10 — art. 43; 2026/1270 od 2026-12-01 — art. 41 ust. 14i; 2026/1745 [OD 2026-12-31: 2026/1745] — art. 106nd ust. 2 pkt 8, 106nh ust. 4, 145e ust. 1 (do 2030-06-30); 2026/1270 [OD 2027-01-01: 2026/1270] — art. 12, 13, 14, 15, 15a, 17, 19a, 22, 29a, 33, 33a, 37, 41 ust. 1, 43, 45, 83, 88, 89a, 96, 96b, 99, 103, 105a, 106b, 108c, 109, 111, 112c, 113, 113a, 117, 120, 128 ust. 3, 130 ust. 1, 138k–138za (dodane, rozdział 11 w dziale XII), 145a ust. 10a, 11, 145e, załącznik nr 3, 15, 16–17 (dodane); 2026/1270 [OD 2027-07-01: 2026/1270] — art. 145a ust. 5; 2026/1270 [OD 2028-01-01: 2026/1270] — art. 111b; 2026/1270 [OD 2028-07-01: 2026/1270] — art. 2, 128 ust. 3a, 130 ust. 5; 2026/1509 [OD 2027-01-01: 2026/1509] — art. 2, 7a, 19a, 21, 22a, 28k, 132, 138b, 138e, 145o (dodany); 2026/1509 [OD 2028-07-01: 2026/1509] — art. 13a–13l (rozdz. 3a i 3b uchylone), 97, 100, 109; przyszłe ujęte w t.j.: 2026/507 [OD 2028-11-01: 2026/507] — art. 96 ust. 3e (dodany), art. 96 ust. 3f (dodany), art. 96 ust. 8a część wspólna; 2023/1598 [OD 2027-01-01: 2023/1598] — art. 111 ust. 3a pkt 1).
**Akt:** PIT (ustawa o podatku dochodowym od osób fizycznych) — t.j. Dz.U. 2026 poz. 592 (zm. po t.j.: 2026/779 od 2026-07-01 — art. 24a; 2026/1079 od 2026-09-10 — art. 21; 2026/846 od 2026-10-01 — art. 25b, 30f, 31d; 2026/1287 od 2026-11-01 — art. 52zt, 52zu; 2026/1371 od 2026-11-05 — art. 23q, 23zf; 2026/1371 [OD 2027-01-01: 2026/1371] — art. 14, 22p; 2026/1585 od 2026-11-30 — art. 17 ust. 1 pkt 3a, 21 ust. 1 pkt 130–130d, 23 ust. 1 pkt 4 lit. b–c, 41 ust. 24, 24b, 52a; 2026/1347 od 2026-12-01 — art. 14 (ust. 2 pkt 14 lit. b uchylona); 2026/1556 od 2026-12-10 — art. 21 ust. 1 pkt 114a; 2026/1609 od 2026-12-18 — art. 21 ust. 1 pkt 161; 2026/1541 [OD 2026-12-31: 2026/1541] — art. 52jb ust. 5; 2026/1098 [OD 2027-01-01: 2026/1098] — art. 2, 45ba, 45c, 45cd, 45ce, 45cf; 2026/1354 [OD 2027-01-01: 2026/1354] — art. 14; 2026/1541 [OD 2027-01-01: 2026/1541] — art. 26, 26gb (uchylony), 26i, 52jb ust. 2a, 5a; 2026/1542 [OD 2027-01-01: 2026/1542] — art. 21, 23b, 23z, 26e, 26ga; 2026/1585 [OD 2027-01-01: 2026/1585] — art. 2, 11, 17 ust. 1 pkt 2, ust. 1j, 19, 22, 22b, 22h, 22i, 23s, 24, 30a, 30h; 2026/1586 [OD 2027-01-01: 2026/1586] — art. 21 ust. 1 pkt 157, ust. 49; 2026/1733 [OD 2027-06-19: 2026/1733] — art. 21 ust. 1 pkt 140a (dodany); 2026/1123 [OD 2028-01-01: 2026/1123] — art. 21, 22).
**Akt:** CIT (ustawa o podatku dochodowym od osób prawnych) — t.j. Dz.U. 2026 poz. 554 (zm. po t.j.: 2026/779 od 2026-07-01 — art. 9, 38ab; 2026/912 od 2026-07-31 — art. 17; 2026/846 od 2026-10-01 — art. 24a, 24aa, 24m; 2026/1287 od 2026-11-01 — art. 38za, 38zb; 2026/1371 od 2026-11-05 — art. 11e, 11t; 2026/1371 [OD 2027-01-01: 2026/1371] — art. 12, 15d; 2026/1585 od 2026-11-30 — art. 16 ust. 1 pkt 4 lit. b–c, 24ca ust. 14 pkt 5 lit. f; 2026/1541 [OD 2026-12-31: 2026/1541] — art. 38eb ust. 5; 2026/1541 [OD 2027-01-01: 2026/1541] — art. 18eb (uchylony), 38eb ust. 2a, 5a; 2026/1542 [OD 2027-01-01: 2026/1542] — art. 1a, 11n, 17, 17b, 18d, 18ea, 24ca, 24m, 28k; 2026/1584 [OD 2027-01-01: 2026/1584] — art. 38ae; 2026/1585 [OD 2027-01-01: 2026/1585] — art. 8, 11g, 12, 15, 16 ust. 1d–1e, 16b, 16h, 16i, 17, 24aa, 24ca ust. 14 pkt 5 lit. e, 27a, 28e, 28h, 28j, 28m; 2026/1586 [OD 2027-01-01: 2026/1586] — art. 6, 24a, 24f, 24q, 24r; 2026/1762 [OD 2027-01-01: 2026/1762] — art. 17 ust. 1 pkt 26, ust. 14 (dodany); 2026/1123 [OD 2028-01-01: 2026/1123] — art. 15).
**Akt:** Akcyza (UPA, ustawa o podatku akcyzowym) — t.j. Dz.U. 2026 poz. 412 (zm. po t.j.: 2026/414 od 2026-03-29 — art. 164c (dodany; upoważnienie do 2026-06-30); 2026/846 od 2026-10-01 — art. 82 ust. 6a–6b, 107 ust. 5d–5e; 2026/1398 od 2026-11-07, stosowana od 2027-02-08 (art. 2 ust. 1) — art. 2, 99b ust. 4a, 99ca, 99cb, 122, 129, 137, 138 (uchylone), 123, 125, 126, 131, 132, 137a–137b (dodane) [OD 2027-02-08: 2026/1398]; 2026/1398 [OD 2027-01-01: 2026/1398] — art. 99b ust. 4; 2026/1540 [OD 2027-01-01: 2026/1540] — art. 93–97: stawki na alkohol; 2026/1206 [OD 2027-01-11: 2026/1206] — art. 67, 69).
**Akt:** UWT (ustawa o wychowaniu w trzeźwości i przeciwdziałaniu alkoholizmowi) — t.j. Dz.U. 2023 poz. 2151 (zm. po t.j.: 2026/875 [OD 2027-01-01: 2026/875] — art. 18; 2026/1703 [OD 2027-06-01: 2026/1703] — art. 2¹, 9², 9³, 9⁶, 9⁷, 12, 13, 13¹, 13¹ᵃ, 13¹ᵇ, 13², 13³, 14, 14¹, 15, 21, 45², 45⁴, 45⁵, 46 (art. 13 ust. 1d — po upływie 18 mies., art. 13 ust. 1c i 45⁵ pkt 2 — po upływie 24 mies. od ogłoszenia 2026-12-15, art. 9 noweli); 2026/1703 [OD 2028-01-01: 2026/1703] — art. 11¹).
**Akt:** UTyt (ustawa o ochronie zdrowia przed następstwami używania tytoniu) — t.j. Dz.U. 2026 poz. 1214.
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-24 (W-1: terminy, progi i kwoty porównane z t.j. 2026-11-14; W-2/W-4–W-6: nowelizacje po t.j. i ich przepisy przejściowe — 2026-12-24).
**Stan prawny na dzień:** 2026-12-24 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Wersja:** 1.7 | **Rozbudowano:** 2026-08-13 — ETAP audytu pokrycia
per dział ustawy (pierwszy systematyczny audyt akcyzy, analogiczny do
wielokrotnie już przeprowadzanego dla VAT). Domknięto Działy II
(rejestracja CRPA, deklaracje/terminy, zwolnienia), III (składy
podatkowe, zabezpieczenie akcyzowe), V (samochody osobowe), VI (znaki
akcyzy — podatkowe/legalizacyjne), VIA (ewidencje), VIb (kary
pieniężne) — patrz nowa Sekcja 1a. Rozbudowano też Dział IA (WIA) —
✅ ISTOTNA KOREKTA: organ właściwy zmienił się 1.07.2023 r. z
Dyrektora IAS we Wrocławiu na Dyrektora KIS, poprzednia wersja
sekcji WIA była nieaktualna. Dotąd moduł był silny w stawkach i
kilku tematach szczegółowych (węgiel/gaz, olej opałowy, e-papierosy),
ale miał poważne luki w rdzeniu proceduralnym ustawy.

## AKTY PRAWNE — WERYFIKUJ NA ISAP

| Akt | Oznaczenie | Przedmiot |
|-----|-----------|-----------|
| Ustawa akcyzowa | Dz.U. 2026 poz. 412 t.j. (⚠️ POPRAWIONE 2026-08-11: było przestarzałe "2025 poz. 126" — nowy t.j. obowiązuje od 27.03.2026, potwierdzone w 3+ zgodnych źródłach, w tym inforlex.pl z dosłownym cytatem "Wersja obowiązująca od 2026.03.27") | Podatek akcyzowy PL |
| Dyrektywa akcyzowa | (UE) 2020/262 | Harmonizacja UE — ogólne zasady akcyzy (wszystkie wyroby akcyzowe) |
| Dyrektywa energetyczna | 2003/96/WE (Energy Tax Dir.) | Harmonizacja UE — produkty energetyczne i energia elektryczna |
| Dyrektywa 92/83/EWG | zmieniona 2020/1151/UE | Harmonizacja — alkohol |
| KKS | Dz.U. 2025 poz. 633 t.j. | Kodeks karny skarbowy |

> Cło, UCC, Nomenklatura Scalona (CN), TARIC, WIT, wartość celna, preferencje
> FTA/GSP → `mod-UCC-clo-taryfa-celna.md`.

> ⚠ Stawki akcyzy zmieniają się co roku — weryfikuj zawsze.

---


> ⚡ **ZMIANA STRUKTURALNA 2026-08-20 (F-78, priorytet 5):** ten plik
> był 1493 linie, ze strukturą DWÓCH nakładających się schematów
> numeracji (sekcje "1-5" akcyzowe + osobny szablon "STANDARDOWE
> UZUPEŁNIENIE" z WŁASNYMi sekcjami "1-8", z sekcją "4a" wstawioną
> nietypowo między "5" a "6" tego drugiego schematu — cecha
> ODZIEDZICZONA z oryginału, NIE regresja tego podziału). Treść
> PODZIELONA na 8 plików w podkatalogu `ustawa-akcyzowa-clo/`. TEN plik
> pozostaje pod NIEZMIENIONĄ nazwą jako INDEKSATOR z zachowaną tabelą
> AKTÓW PRAWNYCH. Odesłania wewnętrzne między dawnymi sekcjami
> zaktualizowane o wskazanie pliku docelowego (5 poprawek).

---

## TABELA NAWIGACYJNA — KTÓRY TEMAT, W KTÓRYM PLIKU

| Temat | Plik |
|---|---|
| Wyroby węglowe/gazowe (cele opałowe), wyroby nikotynowe/e-papierosy | `part-01-weglowe-nikotynowe.md` |
| Olej opałowy vs napędowy, automaty do papierosów, opłata paliwowa/emisyjna | `part-02-olej-automaty-oplata.md` |
| Taksonomia technik obchodzenia akcyzy, zakres podatku akcyzowego (Sekcja 1) | `part-03-taksonomia-zakres.md` |
| Audyt pokrycia: rejestracja podmiotów, deklaracje/terminy, zwolnienia, składy podatkowe, zabezpieczenie akcyzowe (1a.1-1a.5) | `part-04-rejestracja-sklady-zabezpieczenie.md` |
| Audyt pokrycia: samochody osobowe, znaki akcyzy, ewidencje, kary pieniężne (1a.6-1a.9) | `part-05-samochody-znaki-ewidencje-kary.md` |
| Cło/UCC (odesłanie), naruszenia KKS, organy i odwołania, ścieżka weryfikacji, intake/mapa proceduralna/warunki/matryca dowodowa/zarzuty (Sekcje 2-5 + standardowe uzupełnienie 1-5) | `part-06-clo-naruszenia-organy-weryfikacja.md` |
| Klasyfikacja taryfowa CN i oszustwa celne, strategia procesowa, quality gate | `part-07-klasyfikacja-CN-strategia.md` |
| Aneks — Wiążąca Informacja Akcyzowa (WIA), Dział IA art. 7d-7k | `part-08-aneks-WIA.md` |
