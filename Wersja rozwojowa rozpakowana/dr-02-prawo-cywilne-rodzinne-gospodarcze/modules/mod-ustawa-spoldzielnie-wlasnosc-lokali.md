# mod-ustawa-spoldzielnie-wlasnosc-lokali

**Akt:** UWL (ustawa o własności lokali) — t.j. Dz.U. 2026 poz. 232 (zm. po t.j.: 2026/1775 [OD 2028-01-01: 2026/1775] — art. 22 ust. 3 pkt 11 (dodany)).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-29 (nowelizacje po t.j. — W-2/W-4–W-6: UWL — 2026/1775; wcześniej 2026-11-14: W-1).
**Stan prawny na dzień:** 2026-12-29 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Stan operacyjny:** 2026-08-28  
**Źródło kanoniczne dla tego modułu:** ELI — ustawa z 24.06.1994 r. o własności lokali, Dz.U. 2026 poz. 232 t.j., status obowiązujący.

> Ten moduł obsługuje przede wszystkim **odrębną własność lokali i wspólnoty mieszkaniowe**. Prawo spółdzielcze i ustawa o spółdzielniach mieszkaniowych mają własne moduły i nie są tu odtwarzane.

## Struktura ustawy o własności lokali

| Rozdział | Zakres | Status |
|---|---|---|
| 1 | przepisy ogólne | 🟢 B+ / COV |
| 2 | ustanowienie własności lokalu | 🟢 B+ / COV |
| 3 | prawa i obowiązki właścicieli lokali | 🟢 B+ / COV |
| 4 | zarząd nieruchomością wspólną | 🟢 B+ / COV |
| 5 | przepisy przejściowe i końcowe | kontrola temporalna |

## Kwalifikator prawa do lokalu

```text
□ odrębna własność lokalu → ustawa o własności lokali + KC + KW/H
□ odrębna własność lokalu w budynku spółdzielni mieszkaniowej → najpierw art. 27 ustawy o spółdzielniach mieszkaniowych
  (Dz.U. 2026 poz. 889): zarząd wykonuje spółdzielnia, przepisów o wspólnocie mieszkaniowej i zebraniu właścicieli nie stosuje się,
  chyba że właściciele podjęli uchwałę z art. 24¹ albo wyodrębniono wszystkie lokale (art. 26; możliwa uchwała z art. 26 ust. 2)
□ spółdzielcze własnościowe prawo do lokalu → ustawa o spółdzielniach mieszkaniowych
□ spółdzielcze lokatorskie prawo do lokalu → ustawa o spółdzielniach mieszkaniowych
□ najem → KC + ustawa o ochronie praw lokatorów
```

Nie mieszaj odrębnej własności lokalu ze spółdzielczym prawem do lokalu tylko dlatego, że dotyczą tego samego budynku.

## Samodzielność lokalu i ustanowienie własności

Przed oceną wyodrębnienia lokalu sprawdź aktualne art. 2 i nast. Ustal samodzielność lokalu, dokumenty techniczno-administracyjne, sposób ustanowienia odrębnej własności, udział w nieruchomości wspólnej i wpis do księgi wieczystej.

## Wspólnota mieszkaniowa

Art. 6 określa wspólnotę jako ogół właścicieli lokali wchodzących w skład danej nieruchomości; wspólnota może nabywać prawa, zaciągać zobowiązania, pozywać i być pozwana.

Przy każdym sporze ustal:

```text
□ kto jest właścicielem lokalu i jaki ma udział
□ co jest częścią lokalu, a co nieruchomością wspólną
□ jaki model zarządu obowiązuje (umowa z art. 18; do trzech lokali łącznie, wyodrębnionych i niewyodrębnionych — art. 19: przepisy KC i KPC o współwłasności; powyżej trzech — zarząd z art. 20)
□ czy dana czynność jest zwykłym zarządem czy przekracza jego zakres
□ jak obliczana jest większość w konkretnej uchwale
□ czy uchwała została skutecznie podjęta i zakomunikowana
□ najem krótkoterminowy: [OD 2028-01-01: 2026/1775] zakaz usług hotelarskich w obiektach z art. 35 ust. 2 ustawy
  o usługach hotelarskich = czynność przekraczająca zwykły zarząd (UWL art. 22 ust. 3 pkt 11), uchwała właścicieli
  (art. 39b tamtej ustawy); prowadzący może świadczyć usługi najdłużej 6 miesięcy od podjęcia uchwały
□ czy istnieją podstawy i termin jej zaskarżenia
```

## Prawa i obowiązki właścicieli

Rozdział 3 obejmuje korzystanie z lokalu i nieruchomości wspólnej oraz partycypację w kosztach. Nie wpisuj z pamięci stawek, zaliczek ani reguł funduszu remontowego; ich źródłem może być uchwała wspólnoty, plan gospodarczy i właściwe przepisy.

## Zarząd nieruchomością wspólną

Rozdział 4 jest główną podstawą sporów o zarząd, uchwały, reprezentację i kontrolę. Przed oceną konkretnej uchwały pobierz aktualne przepisy dotyczące sposobu zarządu, czynności zwykłego zarządu, czynności przekraczających zwykły zarząd i trybu podejmowania uchwał.

### Zaskarżenie uchwały

Art. 25 ust. 1 — zaskarżenie przez właściciela lokalu: niezgodność z prawem lub umową właścicieli, naruszenie zasad prawidłowego zarządzania albo interesów; ust. 1a — powództwo przeciwko wspólnocie w **6 tygodni** od podjęcia uchwały na zebraniu albo od powiadomienia o uchwale podjętej w trybie indywidualnego zbierania głosów; ust. 2 — uchwała podlega wykonaniu, chyba że sąd wstrzyma. Nie traktuj każdego konfliktu we wspólnocie jako powództwa z art. 25 — czasem właściwa jest inna podstawa cywilna lub żądanie dotyczące zarządu.

## Powiązania

- księga wieczysta / udział / hipoteka → `mod-KW-ksiega-wieczysta-zakup-nieruchomosci.md`;
- spółdzielnia mieszkaniowa → `mod-ustawa-spoldzielnie-mieszkaniowe.md`;
- Prawo spółdzielcze → `mod-prawo-spoldzielcze.md`;
- najem / eksmisja → `mod-ustawa-ochrona-praw-lokatorow-najem-eksmisja.md`;
- deweloper → `mod-ustawa-deweloperska.md`;
- proces cywilny → aktualny KPC.

## Fresh gate

Przed powołaniem konkretnego artykułu pobierz aktualny tekst ELI/ISAP dla Dz.U. 2026 poz. 232 i sprawdź późniejsze nowelizacje. Uchwały wspólnoty i dokumenty zarządu są źródłami faktycznymi — muszą być odczytane w aktualnej wersji.
