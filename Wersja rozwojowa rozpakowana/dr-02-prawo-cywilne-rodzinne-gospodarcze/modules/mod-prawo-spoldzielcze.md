---
module: prawo-spoldzielcze
verified_on: "2026-08-28"
coverage: "B+ / COV — pełna mapa głównych części i procedur operacyjnych"
source_policy: "RZĄD 1 only"
---

# Prawo spółdzielcze — F-108/13

**Akt:** PrSpółdz (Prawo spółdzielcze) — t.j. Dz.U. 2026 poz. 521 (po t.j. bez zmian, ELI 2026-11-14).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-11-14 (W-1).
**Stan prawny na dzień:** 2026-11-14 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

## Źródło kanoniczne

Ustawa z 16.09.1982 r. — Prawo spółdzielcze. Aktualny tekst jednolity: **Dz.U. 2026 poz. 521**; ELI oznacza akt jako obowiązujący, data stanu prawnego tekstu jednolitego: 23.03.2026.

Przed zastosowaniem konkretnego przepisu odczytaj aktualny tekst ujednolicony ELI i późniejsze zmiany. Moduł jest mapą operacyjną, nie źródłem prawa.

## Mapa aktu

### Część I — Spółdzielnie

**Tytuł I — przepisy wspólne:**
- spółdzielnia i statut;
- zakładanie i rejestracja;
- członkowie, ich prawa i obowiązki;
- organy spółdzielni i uchwały;
- gospodarka spółdzielni;
- lustracja;
- łączenie i podział;
- likwidacja;
- upadłość;
- zakresy uchylone/historyczne — traktowane wyłącznie temporalnie.

**Tytuł II — przepisy szczególne:** regulacje szczególne dla wybranych typów spółdzielni, w tym rolniczych i pracy.

### Część II
Związki spółdzielcze i Krajowa Rada Spółdzielcza.

### Część IIA
Przepisy karne — routing do DR-03 przy kwalifikacji odpowiedzialności.

### Część III
Zmiany w przepisach oraz przepisy przejściowe i końcowe.

## Bramka ustrojowa

```text
1. Ustal typ spółdzielni i ustawę szczególną, jeżeli istnieje.
2. Pobierz statut w aktualnym brzmieniu i skonfrontuj go z art. 5.
3. Ustal status członka i właściwy tryb wewnątrzspółdzielczy.
4. Ustal właściwy organ: walne zgromadzenie, rada nadzorcza, zarząd albo organ statutowy.
5. Przy uchwale sprawdź kompetencję, tryb podjęcia, legitymację do zaskarżenia i termin.
6. Przy reorganizacji rozdziel łączenie, podział, likwidację i upadłość.
```

## Członkostwo

Analiza członkostwa obejmuje przyjęcie, deklarację, prawa informacyjne i korporacyjne, obowiązki, udziały, ustanie członkostwa, wykluczenie i wykreślenie. Nie przenoś mechanicznie reguł KSH na spółdzielnię.

## Organy i uchwały

Przy każdej uchwale sprawdź:
- kompetencję organu;
- prawidłowość zwołania i zawiadomienia;
- quorum i sposób głosowania według ustawy/statutu;
- podstawę zaskarżenia;
- właściwy sąd i termin.

Uchwały walnego zgromadzenia — art. 42: § 2 sprzeczna z ustawą → nieważna; § 3 sprzeczna ze statutem, dobrymi obyczajami, godząca w interesy spółdzielni albo mająca na celu pokrzywdzenie jej członka → powództwo o uchylenie; § 4 legitymacja: członek lub zarząd (wykluczenie/wykreślenie — tylko ten członek); § 6 termin **6 tygodni** od odbycia WZ (członek nieobecny wskutek wadliwego zwołania — 6 tygodni od wiadomości, najpóźniej rok od WZ); gdy ustawa lub statut wymaga zawiadomienia o uchwale — od zawiadomienia (§ 7); sąd może wyjątkowo nie uwzględnić upływu terminu (§ 8). Wykluczenie/wykreślenie uchwałą rady nadzorczej (nie w spółdzielni mieszkaniowej — USM art. 1 ust. 8) — art. 24 § 6: odwołanie do WZ (termin ze statutu, w braku regulacji miesiąc od doręczenia, § 9) albo pozew w **6 tygodni** od doręczenia uchwały z uzasadnieniem.

## Lustracja

Dział VIII stanowi odrębny blok operacyjny. Ustal podmiot przeprowadzający lustrację, okres objęty badaniem, protokół, wnioski polustracyjne i relację ze związkiem rewizyjnym albo Krajową Radą Spółdzielczą. Art. 91 § 1 — lustracja co najmniej raz na **trzy lata**, w likwidacji corocznie; § 1¹ — warianty dla spółdzielni mieszkaniowych.

## Reorganizacja i niewypłacalność

Łączenie, podział, likwidacja i upadłość są odrębnymi procedurami. Przy podziale i łączeniu dołącz KRS; przy upadłości — Prawo upadłościowe. Nie traktuj uchwały reorganizacyjnej jako samowystarczalnego skutku poza rejestrem.

## Spółdzielnie pracy

Przy spółdzielni pracy odróżnij członkostwo od stosunku pracy. Przepisy szczególne Prawa spółdzielczego mogą modyfikować reguły ogólne prawa pracy — routing do DR-04 jest obowiązkowy przy sporach pracowniczych.

## Rozgraniczenie

- spółdzielnia mieszkaniowa → `mod-ustawa-spoldzielnie-mieszkaniowe.md`;
- własność lokalu → ustawa o własności lokali;
- KRS/rejestr → `mod-ustawa-KRS-rejestr-sadowy.md`;
- upadłość → moduły Prawa upadłościowego;
- stosunki pracownicze → DR-04.

## Status F-108

**B+ / COV** — pełna bieżąca mapa głównych części ustawy i kluczowych procedur operacyjnych. Brak statusu `FULL` artykuł-po-artykule.

## Fresh gate

Przed podaniem konkretnego prawa członka, terminu, quorum, przesłanki zaskarżenia, częstotliwości lustracji lub skutku reorganizacji pobierz aktualne brzmienie z ELI/ISAP dla Dz.U. 2026 poz. 521 i sprawdź późniejsze zmiany.
