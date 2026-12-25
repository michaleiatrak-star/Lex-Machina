---
module: KC-dobra-osobiste
version: "1.0"
verified_on: "2026-12-24"
coverage: "B — art. 23, 24, 43, 445, 446–446², 448 KC z przedawnieniem, właściwością, opłatą i zabezpieczeniem"
source_policy: "RZĄD 1 only"
---

# Ochrona dóbr osobistych — roszczenia cywilne

**Akt:** KC — t.j. Dz.U. 2026 poz. 795 (zm. 2026/507 [OD 2028-11-01: 2026/507] — art. 860 § 3–4; nie dotyczy przepisów modułu).
**Akt:** KPC (Kodeks postępowania cywilnego) — t.j. Dz.U. 2026 poz. 468 (zm. po t.j.: 2026/473 od 2026-07-08 — art. 63¹, 63², 398², 460, 461, 465, 476, 477¹ᶜ–477¹ᵈ (dodane), 477⁷ᵇ–477⁷ʲ (dodane), 755⁶ (dodany); 2026/830 od 2026-07-08 — art. 4¹; 2026/1003 od 2026-10-28 — dział IVfa, art. 479⁸⁸ᵃ–479⁸⁸ʲ; 2026/1046 od 2026-11-05 — art. 47, 461, 477⁶ᵃ (dodany); 2026/1296 od 2026-11-06 — art. 17 pkt 4⁶ (dodany); 2026/1608 [OD 2027-01-03: 2026/1608] — art. 477¹⁴; przyszłe ujęte w t.j.: 2026/26 [OD 2027-01-01: 2026/26] — art. 477⁹ § 2¹ i 3¹, 477¹⁴ § 4).
**Akt:** UKSC (ustawa o kosztach sądowych w sprawach cywilnych) — t.j. Dz.U. 2025 poz. 1228 (zm. po t.j.: 2026/473 od 2026-07-08 — art. 35, 36a (dodany), 96; 2026/1003 od 2026-10-28 — art. 3, 32; 2026/346 [OD 2028-09-30: 2026/346] — art. 52, 53, 55).
**Akt:** PrPras (Prawo prasowe) — t.j. Dz.U. 2018 poz. 1914.
**Akt:** UODO (ustawa o ochronie danych osobowych) — t.j. Dz.U. 2019 poz. 1781 (zm. po t.j.: 2026/252 od 2026-04-03 — art. 104; 2026/548 od 2026-07-23 — art. 34; 2026/1003 od 2026-10-28 — art. 59a (dodany)).
**Akt:** RODO — rozporządzenie (UE) 2016/679 (CELEX 32016R0679).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-12-24.
**Stan prawny na dzień:** 2026-12-24 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).
**Hasła spraw:** naruszenie dóbr osobistych, przeprosiny, zniesławienie w internecie (cywilnie), wizerunek, prywatność, cześć, renoma firmy, zadośćuczynienie za krzywdę, cel społeczny, zerwanie więzi z bliskim, śmierć bliskiego.

## 1. FAZA 0 — ustal przed odpowiedzią

```
□ Kto jest naruszony: osoba fizyczna (art. 23) czy prawna (art. 43 — odpowiednio)?
□ Które dobro i jakie działanie; data, miejsce, nośnik (wypowiedź, publikacja, zdjęcie, czyn)?
□ Czy naruszenie trwa, grozi, czy już się skończyło? (zaniechanie / usunięcie skutków)
□ Czego chce klient: zaniechanie, przeprosiny, pieniądze dla siebie, suma na cel społeczny, odszkodowanie?
□ Kiedy klient dowiedział się o szkodzie i o sprawcy? (art. 442¹)
□ Czy naruszenia dokonała prasa? (sekcja 6)  Czy chodzi o dane osobowe? (sekcja 7)
□ Czy pozew uderza w udział w debacie publicznej? (sekcja 8)
□ Czy zdarzenie jest sprzed 15.09.2023? (zmiana art. 24 § 1 i 448 — sekcja 3)
```

## 2. Podstawa i katalog roszczeń

| Przepis | Kwalifikator |
|---|---|
| art. 23 KC | katalog dóbr otwarty („w szczególności”); ochrona niezależna od innych przepisów |
| art. 24 § 1 zd. 1 KC | zagrożenie dobra cudzym działaniem → żądanie zaniechania, chyba że działanie nie jest bezprawne |
| art. 24 § 1 zd. 2 KC | dokonane naruszenie → czynności potrzebne do usunięcia skutków, w szczególności oświadczenie odpowiedniej treści i w odpowiedniej formie |
| art. 24 § 1 zd. 3 KC | zadośćuczynienie pieniężne albo suma na cel społeczny — na zasadach przewidzianych w kodeksie (art. 445, 446 § 4, 446², 448) |
| art. 24 § 2 KC | szkoda majątkowa → naprawienie na zasadach ogólnych (art. 415 i nast.) |
| art. 24 § 3 KC | nie uchyla uprawnień z innych przepisów, w szczególności prawa autorskiego i wynalazczego |
| art. 43 KC | osoby prawne: przepisy o dobrach osobistych osób fizycznych odpowiednio |

- Roszczenia niepieniężne (zaniechanie, przeprosiny) wymagają bezprawności, nie winy — przepis winy nie wymienia.
- Treść, forma, miejsce i czas publikacji oświadczenia: sformułuj w żądaniu wprost; sąd ocenia, czy jest „odpowiednie”.
- Wykonanie przeprosin: od 15.09.2023 do roszczeń o złożenie oświadczenia w związku z naruszeniem dóbr osobistych nie stosuje się art. 480 § 1 i 3 KC (art. 480 § 4) — nie można żądać upoważnienia do opublikowania oświadczenia na koszt dłużnika. Egzekucja → `mod-KPC-egzekucja-windykacja`.

## 3. Pieniądze — art. 445, 446, 446² i 448 KC

| Przepis | Kiedy | Kto |
|---|---|---|
| art. 445 § 1 | uszkodzenie ciała, rozstrój zdrowia (przypadki art. 444) | poszkodowany |
| art. 445 § 2 | pozbawienie wolności; skłonienie do poddania się czynowi nierządnemu podstępem, gwałtem lub nadużyciem zależności | poszkodowany |
| art. 446 § 3–4 | śmierć poszkodowanego: stosowne odszkodowanie (znaczne pogorszenie sytuacji życiowej) i zadośćuczynienie | najbliżsi członkowie rodziny |
| art. 446² | ciężkie i trwałe uszkodzenie ciała lub rozstrój zdrowia → niemożność nawiązania lub kontynuowania więzi rodzinnej | najbliżsi członkowie rodziny |
| art. 448 § 1 | każde naruszenie dobra osobistego: zadośćuczynienie **albo** suma na wskazany cel społeczny | ten, czyje dobro naruszono |
| art. 448 § 2 | przypadki art. 445 § 1 i 2 oraz art. 446² → suma na cel społeczny **obok** zadośćuczynienia | ten, czyje dobro naruszono |
| art. 448 § 3 | art. 445 § 3 stosuje się do roszczeń z § 1 i 2 | spadkobiercy |

- Spadkobiercy: roszczenie przechodzi tylko, gdy zostało uznane na piśmie albo powództwo wytoczono za życia poszkodowanego (art. 445 § 3).
- „Może przyznać” — zasądzenie i wysokość należą do oceny sądu; wskaż rozmiar krzywdy, czas trwania, zasięg, zachowanie sprawcy.
- **Daty:**
  - Obecne brzmienie art. 24 § 1 zd. 3, art. 448 i art. 480 § 4 wprowadziła ustawa Dz.U. 2023 poz. 1615 (art. 1 pkt 1–3; ogłoszona 14.08.2023, te punkty weszły w życie po upływie miesiąca od ogłoszenia — art. 14 pkt 1), czyli od **15.09.2023**. Przepisy przejściowe tej ustawy (art. 11–12) nie wymieniają art. 448 — przy starszych zdarzeniach ustal brzmienie z daty naruszenia i uzasadnij wybór.
  - Art. 446² dodała ustawa Dz.U. 2021 poz. 1509; stosuje się także do zdarzeń sprzed jej wejścia w życie (art. 2 tej ustawy).
- Odsetki, wezwanie do zapłaty: art. 455 i 481 KC → `mod-KC-cywilne-zobowiazania-odpowiedzialnosc`. Roszczenie wobec ubezpieczyciela sprawcy → `mod-KC-ubezpieczenia`, `mod-ustawa-ubezpieczenia-obowiazkowe-UFG-PBUK`.

## 4. Bezprawność i ciężar dowodu

| Kto | Co wykazuje | Podstawa |
|---|---|---|
| powód | istnienie dobra, jego zagrożenie lub naruszenie, działanie pozwanego | art. 6, 24 § 1 KC |
| pozwany | że działanie nie było bezprawne (konstrukcja „chyba że”) | art. 24 § 1 KC |
| powód | przy żądaniu pieniężnym: krzywdę i jej rozmiar; przy odszkodowaniu: szkodę, związek przyczynowy, zasadę odpowiedzialności | art. 6, 24 § 2, 415, 448 KC |

- Typowe okoliczności do zbadania po stronie pozwanego: zgoda, działanie w granicach prawa lub wykonywania prawa podmiotowego, prawdziwość faktów i ochrona społecznie uzasadnionego interesu, dozwolona krytyka (rzetelne ujemne oceny — art. 41 PrPras).
- Oddziel **fakty** (podlegają dowodowi prawdy) od **ocen** (ocenia się rzetelność i formę).
- Prasa: Uchwała składu siedmiu sędziów SN z 18.02.2005, III CZP 53/04: „Wykazanie przez dziennikarza, że przy zbieraniu i wykorzystaniu materiałów prasowych działał w obronie społecznie uzasadnionego interesu oraz wypełnił obowiązek zachowania szczególnej staranności i rzetelności, uchyla bezprawność działania dziennikarza. Jeżeli zarzut okaże się nieprawdziwy, dziennikarz zobowiązany jest do jego odwołania.” (sentencja odczytana w SAOS, id 83229; przed powołaniem w piśmie potwierdź w portalu SN).

## 5. Przedawnienie

| Roszczenie | Termin | Podstawa |
|---|---|---|
| zaniechanie, usunięcie skutków, przeprosiny (niemajątkowe) | nie przedawnia się — przedawnieniu ulegają roszczenia majątkowe | art. 117 § 1 KC |
| zadośćuczynienie, suma na cel społeczny, odszkodowanie z czynu niedozwolonego | 3 lata od dowiedzenia się (lub możliwości dowiedzenia się przy należytej staranności) o szkodzie i osobie obowiązanej; najwyżej 10 lat od zdarzenia | art. 442¹ § 1 KC |
| szkoda ze zbrodni lub występku | 20 lat od popełnienia przestępstwa | art. 442¹ § 2 KC |
| szkoda na osobie | nie wcześniej niż 3 lata od dowiedzenia się o szkodzie i osobie obowiązanej | art. 442¹ § 3 KC |
| szkoda na osobie małoletniego | nie wcześniej niż 2 lata od pełnoletności | art. 442¹ § 4 KC |

- Przerwanie i zawieszenie biegu (mediacja, zawezwanie do próby ugodowej): art. 121, 123, 124 KC — zawezwanie i mediacja zawieszają bieg (art. 121 pkt 5–6), nie przerywają go.
- Brak przedawnienia przeprosin nie wyklucza zarzutu nadużycia prawa po długim czasie (art. 5 KC).

## 6. Prasa i media

- Odpowiedzialność cywilna za materiał prasowy: autor, redaktor lub inna osoba, która spowodowała publikację; nie wyłącza odpowiedzialności wydawcy; odpowiedzialność majątkowa solidarna (art. 38 PrPras). Zasady ogólne: art. 37 PrPras.
- Staranność dziennikarza: art. 12 ust. 1 PrPras; ochrona danych i wizerunku podejrzanych, świadków, pokrzywdzonych: art. 13 PrPras; życie prywatne: art. 14 ust. 6 PrPras.
- **Sprostowanie to odrębna ścieżka** z własnymi krótkimi terminami; powództwo o jego publikację wygasa po roku od publikacji materiału (art. 39 ust. 2 PrPras). Szczegóły → DR-16 `mod-ustawa-prawo-prasowe-media`.
- Wizerunek (art. 81 ustawy o prawie autorskim), publikacje w sieci, usunięcie treści → DR-11 `mod-PrAut-media-internet-dobra-osobiste`, `mod-DSA-digital-services-act`.

## 7. Dane osobowe — RODO

| Przepis | Kwalifikator |
|---|---|
| art. 79 RODO | środek ochrony przed sądem niezależnie od skargi do Prezesa UODO; sąd państwa jednostki organizacyjnej administratora albo miejsca zwykłego pobytu osoby |
| art. 82 ust. 1–3 RODO | odszkodowanie za szkodę majątkową lub niemajątkową; administrator zwolniony, jeżeli udowodni, że w żaden sposób nie ponosi winy |
| art. 92, 100 UODO | w zakresie nieuregulowanym KC i KPC |
| art. 93 UODO, art. 17 pkt 4⁵ KPC | właściwy sąd okręgowy |
| art. 97 UODO | prawomocna decyzja Prezesa UODO stwierdzająca naruszenie wiąże sąd co do stwierdzenia naruszenia |

- TSUE C-300/21 (4.05.2023, sentencja): samo naruszenie RODO nie wystarcza do odszkodowania; prawo krajowe nie może wymagać określonego stopnia wagi szkody niemajątkowej; wysokość według przepisów krajowych z poszanowaniem równoważności i skuteczności. Osoba musi wykazać, że skutki stanowią szkodę niemajątkową (pkt 50).
- Roszczenia z RODO i z art. 24/448 KC można oprzeć na tych samych faktach — wskaż obie podstawy i nie dubluj kwoty. Skarga i żądania wobec administratora → DR-11 `mod-RODO-szczegolowy`, `mod-RODO-DSAR-zadania-osob`.

## 8. Pozew uderzający w debatę publiczną (anty-SLAPP)

- Postępowania wszczęte od **8.07.2026**: ustawa Dz.U. 2026 poz. 830 daje pozwanemu m.in. kaucję na koszty, przyspieszone oddalenie, odrzucenie pozwu, grzywnę dla powoda i zwrot kosztów → `mod-ustawa-anty-SLAPP-debata-publiczna`.
- Powód: przed pozwem oceń proporcjonalność żądania i kwoty. Pozwany: sprawdź przesłanki przed odpowiedzią na pozew.

## 9. Sąd, opłata, zabezpieczenie

| Kwestia | Reguła | Podstawa |
|---|---|---|
| rzeczowa | sąd okręgowy: prawa niemajątkowe i łącznie z nimi dochodzone roszczenia majątkowe | art. 17 pkt 1 KPC |
| rzeczowa, samo żądanie pieniężne | sąd rejonowy, a powyżej 100 000 zł sąd okręgowy; roszczenia z Prawa prasowego — sąd okręgowy | art. 17 pkt 3–4 KPC |
| rzeczowa, odszkodowanie z rozdz. 4e ustawy o usługach elektronicznych | sąd okręgowy, od 6.11.2026 | art. 17 pkt 4⁶ KPC |
| sprawa własności intelektualnej: dobro osobiste użyte do indywidualizacji, reklamy lub promocji przedsiębiorcy, towarów lub usług albo naruszenie w związku z działalnością naukową lub wynalazczą | tylko wyznaczony sąd okręgowy, bez względu na wartość: Gdańsk, Katowice, Lublin, Poznań, Warszawa (Dz.U. 2022 poz. 1398); powyżej 20 000 zł obowiązkowe zastępstwo adwokata, radcy prawnego lub rzecznika patentowego | art. 479⁸⁹ § 2 pkt 2–3, art. 479⁹⁰ § 1, art. 87² KPC |
| miejscowa ogólna | sąd miejsca zamieszkania albo siedziby pozwanego | art. 27, 30 KPC |
| miejscowa przemienna | sąd miejsca zdarzenia (czyn niedozwolony) | art. 35 KPC |
| środki masowego przekazu | także sąd miejsca zamieszkania albo siedziby powoda | art. 35¹ KPC |

- **Opłata:** 600 zł od pozwu o ochronę dóbr osobistych (art. 26 ust. 1 pkt 3 UKSC) **oraz** opłata od żądania pieniężnego: do 20 000 zł stawki stałe 30–1000 zł, powyżej 5 %, najwyżej 100 000 zł (art. 13 UKSC).
- ⚠️ T.j. UKSC pokazuje dwa brzmienia art. 13 ust. 2. Limit 200 000 zł obowiązywał do 22.09.2025; od **23.09.2025** limit wynosi 100 000 zł (Dz.U. 2025 poz. 1157; pisma wniesione wcześniej — przepisy dotychczasowe, art. 2 tej ustawy).
- Pozew: oprócz wymogów art. 187 KPC wskaż dokładną treść i formę oświadczenia, kwotę, cel społeczny (nazwa podmiotu), datę wymagalności i informację o próbie polubownej.
- **Zabezpieczenie:** wystarczy uprawdopodobnienie roszczenia i interesu prawnego (art. 730¹ KPC). Zakaz publikacji tylko, gdy nie sprzeciwia się mu ważny interes publiczny, na czas do roku, z możliwością dalszego zabezpieczenia (art. 755 § 2 KPC).

## 10. Droga karna i zbieg

- Zniesławienie i znieważenie (oskarżenie prywatne) → DR-03 `mod-KK-art212-216-przeciwko-czci`; stalking → DR-03 `mod-KK-art190a-stalking`. Droga karna i cywilna są niezależne.
- Mobbing i dyskryminacja w pracy → `mod-KP-art943-mobbing-dyskryminacja` i DR-04 `mod-KP-mobbing-dyskryminacja` (odrębne przesłanki; dobra osobiste pracownika: podstawa dodatkowa).

## 11. QUALITY GATE

- [ ] Każde żądanie ma własną podstawę: art. 24 § 1 (niepieniężne), art. 448/445/446/446² (krzywda), art. 24 § 2 z art. 415 (szkoda).
- [ ] „Albo” z art. 448 § 1 i „obok” z § 2 nie są pomylone.
- [ ] Sprawdzona data zdarzenia wobec 15.09.2023 i 8.07.2026.
- [ ] Przedawnienie policzone osobno dla żądań majątkowych.
- [ ] Obie opłaty: 600 zł i od żądania pieniężnego.

## 12. Powiązania

`mod-KC-cywilne-zobowiazania-odpowiedzialnosc`, `mod-KC-current-state-COV`, `mod-KPC-current-state-COV`, `mod-ustawa-anty-SLAPP-debata-publiczna`, `mod-ustawa-UZNK-nieuczciwa-konkurencja` (renoma przedsiębiorcy), DR-16 `mod-ustawa-prawo-prasowe-media`, DR-11 `mod-PrAut-media-internet-dobra-osobiste`.
