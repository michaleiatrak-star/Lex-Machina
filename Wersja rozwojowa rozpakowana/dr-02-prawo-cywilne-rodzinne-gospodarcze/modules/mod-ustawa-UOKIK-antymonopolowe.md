# mod-ustawa-UOKIK-antymonopolowe

**Akt:** UOKiK (ustawa o ochronie konkurencji i konsumentów) — t.j. Dz.U. 2025 poz. 1714 (zm. 2026/1296 od 2026-11-06 — art. 29, 31).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-11-14 (W-1).
**Stan prawny na dzień:** 2026-11-14 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

**Stan operacyjny:** 2026-08-28  
**Źródło kanoniczne:** ELI — ustawa z 16.02.2007 r. o ochronie konkurencji i konsumentów, Dz.U. 2025 poz. 1714 t.j., status obowiązujący.

## Zakres

Moduł obejmuje publicznoprawną ochronę konkurencji i zbiorowych interesów konsumentów: praktyki ograniczające konkurencję, koncentracje, niedozwolone postanowienia wzorców umów, praktyki naruszające zbiorowe interesy konsumentów, organizację ochrony, postępowanie przed Prezesem UOKiK oraz sankcje.

Nie zastępuje ustawy o zwalczaniu nieuczciwej konkurencji ani indywidualnych roszczeń konsumenta z KC/ustawy o prawach konsumenta.

## Mapa ustawy

| Dział | Zakres | Status |
|---|---|---|
| I | przepisy ogólne | 🟢 B+ / COV |
| II | praktyki ograniczające konkurencję | 🟢 B+ / COV |
| III | koncentracje przedsiębiorców | 🟢 B+ / COV |
| IIIa | niedozwolone postanowienia wzorców umów | 🟢 B+ / COV |
| IV | praktyki naruszające zbiorowe interesy konsumentów | 🟢 B+ / COV |
| V | organizacja ochrony konkurencji i konsumentów | 🟢 B+ / COV |
| VI | postępowanie przed Prezesem UOKiK | 🟢/🟡 B+ |
| VII | kary pieniężne | 🟢/🟡 B+; każda sankcja wymaga fresh gate |
| VIII i przepisy końcowe | przepis karny — wykroczenie z art. 114; dział IX — przepisy końcowe — kontrola aktualnego tekstu i temporalności |

## Kwalifikator sprawy

```text
1. Czy sprawa dotyczy interesu publicznego/struktury rynku czy indywidualnego sporu?
2. Jeżeli konkurencja: porozumienie, pozycja dominująca czy koncentracja?
3. Jeżeli konsumenci: zbiorowy interes konsumentów / wzorzec umowy czy indywidualne roszczenie B2C?
4. Zdefiniuj rynek właściwy produktowo i geograficznie, jeżeli jest relewantny.
5. Ustal właściwe postępowanie Prezesa UOKiK, środek dowodowy i etap proceduralny.
6. Sankcje, progi obrotowe, terminy i warunki leniency/settlement pobierz z aktualnego tekstu — bez stałych wartości z pamięci.
```

## Praktyki ograniczające konkurencję

Oddziel porozumienia ograniczające konkurencję od nadużywania pozycji dominującej. Samo posiadanie silnej pozycji rynkowej nie jest automatycznie zakazane; ocena naruszenia wymaga zastosowania ustawowych definicji i zakazów do konkretnego rynku i zachowania.

Przy porozumieniu ustal co najmniej: strony, formę koordynacji, cel/skutek, rynek, udział w rynku, możliwe wyłączenie ustawowe oraz dowody kontaktu/uzgodnienia. Przy zmowie przetargowej dodatkowo sprawdź DR-03 i art. 305 KK w aktualnym brzmieniu.

## Koncentracje

Przed zgłoszeniem lub oceną koncentracji ustal:

```text
□ rodzaj koncentracji według ustawy
□ przedsiębiorców uczestniczących
□ aktualne obroty obliczone według ustawowych reguł
□ aktualne progi zgłoszeniowe i wyłączenia
□ moment, przed którym koncentracja nie może zostać dokonana
□ możliwe decyzje: zgoda / zgoda warunkowa / zakaz / inne skutki ustawowe
```

Art. 13 ust. 1 — zgłoszeniu podlega zamiar koncentracji, gdy łączny obrót światowy uczestników w roku poprzedzającym przekracza równowartość **1 000 000 000 euro** albo obrót w Polsce — **50 000 000 euro**; ust. 2 — rodzaje koncentracji (połączenie, przejęcie kontroli, wspólny przedsiębiorca, nabycie mienia); wyłączenia — art. 14.

## Zbiorowe interesy konsumentów i wzorce

Nie utożsamiaj decyzji Prezesa UOKiK z rozstrzygnięciem indywidualnego sporu konsumenta. Ta sama praktyka może rodzić równolegle publicznoprawne postępowanie UOKiK oraz indywidualne roszczenia cywilne.

## Postępowanie i dowody

Przy postępowaniu przed Prezesem UOKiK ustal dokładnie tryb wszczęcia, stronę, dostęp do akt, zobowiązania przedsiębiorcy, kontrolę/przeszukanie, tajemnicę przedsiębiorstwa, decyzję i właściwy środek zaskarżenia. KPA stosuje się tylko w sprawach nieuregulowanych (art. 83), a do dowodów odpowiednio art. 227–315 KPC (art. 84).

## Sankcje

Kary pieniężne zależą od rodzaju naruszenia, podmiotu, podstawy ustawowej i aktualnych reguł obliczania. Przed podaniem procentu, maksymalnej kwoty, kary dla osoby zarządzającej lub warunków obniżenia kary pobierz właściwe przepisy Działu VII.

## Routing

- nieuczciwa konkurencja między przedsiębiorcami → `mod-ustawa-UZNK-nieuczciwa-konkurencja.md`;
- indywidualny konsument → `mod-ustawa-prawa-konsumenta.md` + `mod-KC-konsumenckie.md`;
- szkoda wyrządzona naruszeniem prawa konkurencji (kartel, nadużycie pozycji) → ustawa z 21.04.2017 r. (Dz.U. 2017 poz. 1132), przed ogólnymi regułami KC: przedawnienie 5 lat, bieg nie rusza w czasie naruszenia (art. 9), domniemanie szkody (art. 7), sąd okręgowy (art. 11), związanie prawomocną decyzją Prezesa UOKiK (art. 30);
- zmowa przetargowa / odpowiedzialność karna → DR-03;
- prawo konkurencji UE → art. 101/102 TFUE i właściwe akty UE w DR-14;
- odwołanie od decyzji Prezesa UOKiK → sąd ochrony konkurencji i konsumentów (SO w Warszawie), miesiąc od doręczenia, wnoszone za pośrednictwem Prezesa UOKiK (art. 479²⁸ § 2 KPC); zażalenie na postanowienie: tydzień, też za jego pośrednictwem (art. 81 ust. 1 i 5; art. 479³² KPC) — nie skarga do WSA; pismo: DR-16.

## Fresh gate

Przed podaniem definicji, progu, terminu, kary, warunku koncentracji albo środka zaskarżenia pobierz aktualny tekst ELI/ISAP dla Dz.U. 2025 poz. 1714 i sprawdź późniejsze zmiany. Przy prawie konkurencji UE użyj EUR-Lex.
