# SEKCJA SPE-OSTATECZNE — Ostateczne Wezwanie Przedsądowe do Zapłaty

*Ładuj gdy: użytkownik wysłał już zwykłe wezwanie do zapłaty (SPE) i dłużnik
nie zapłacił, LUB gdy użytkownik chce od razu wysłać wezwanie ostateczne
z zapowiedzią natychmiastowego skierowania do sądu i egzekucji komorniczej.*

> **Różnice wobec SPE (zwykłe wezwanie):**
> - Krótszy termin płatności: 3–5 dni roboczych
> - Ostrzejszy ton — jawna zapowiedź egzekucji komorniczej i wpisu do rejestru BIG/KRD
> - Ryczałt windykacyjny (B2B) — rekompensata z ustawy o transakcjach handlowych (`JUR:pisma-proste-spe-ostateczne-podstawy`)
> - Wyraźne sformułowanie "ostateczne" / "bezpośrednio przed sądem"
> - Opcjonalne: wzmianka o kosztach zastępstwa adwokackiego/radcowskiego

---

**Wymogi formalne (bramka przed wydaniem):** `JUR:wymogi-formalne-pism`, wiersz „Wezwanie do zapłaty”. Każdy element z wiersza ma wartość albo `⬛ [UZUPEŁNIJ: …]`; brak wpisz do raportu.

## PODSTAWA PRAWNA — `view JUR:pisma-proste-spe-ostateczne-podstawy` (sekcja „SPE-OSTATECZNE — Ostateczne Wezwanie Przedsądowe do Zapłaty — podstawa prawna (prawo polskie)”)

Przepisy, terminy i organy dla tego pisma — w module klucza (pakiet jurysdykcji). Wczytaj go przed redakcją;
brzmienie cytuj z ELI, nie z modułu.


---

## DANE WYMAGANE

```
□ Dane wierzyciela (imię i nazwisko / firma, adres, NIP firmy)
□ Dane dłużnika (imię i nazwisko / firma, adres, NIP firmy)
□ Podstawa zobowiązania (umowa, faktura, data)
□ Kwota należności głównej + odsetki narosłe do dnia wezwania
□ [B2B] Kwota ryczałtu windykacyjnego, osobno dla każdej transakcji, z podaną podstawą takiego liczenia (progi i kurs przeliczenia: `JUR:pisma-proste-spe-ostateczne-rekompensata`)
□ Termin do zapłaty (3–5 dni roboczych)
□ Numer rachunku bankowego do zapłaty (sprawdź cyfry kontrolne; przy błędzie pole do uzupełnienia,
  a w piśmie przewodnim zdanie dla klienta: numer nie przechodzi kontroli cyfr kontrolnych, pewnie jest w nim pomyłka,
  trzeba go porównać z umową rachunku lub bankiem przed wysłaniem wezwania)
□ Co dłużnik odpowiedział dotychczas: uznanie długu i każdy powód zwłoki (np. „zapłacimy, gdy wpłyną
  środki od odbiorcy”, reklamacja, potrącenie)
□ Czy wierzyciel jest abonentem BIG/KRD? (wpis po bezskutecznym upływie terminu)
□ Forma doręczenia (list polecony za potwierdzeniem odbioru — obowiązkowe)
```

---

## SZABLON PISMA SPE-OSTATECZNE

```
[Miejscowość], dnia [DD miesiąc RRRR] r.

[Imię i nazwisko / Nazwa firmy Wierzyciela]
[Adres]
[firma: NIP: XXX-XXX-XX-XX]
[e-mail: XXXXXXXXX]

[Imię i nazwisko / Nazwa firmy Dłużnika]
[Adres]
[firma: NIP: XXX-XXX-XX-XX]

        OSTATECZNE PRZEDSĄDOWE WEZWANIE DO ZAPŁATY

Wzywam Państwa do zapłaty zaległej należności w łącznej kwocie:

  Należność główna:              [kwota] zł
  Odsetki [ustawowe za opóźnienie / umowne] od [data] do [data]:
                                 [kwota] zł
  [B2B] Ryczałt windykacyjny
  (art. 10 ustawy z 8.03.2013 r.): [40/70/100] EUR = [kwota po kursie NBP] zł
                                 ────────────────
  ŁĄCZNIE:                       [SUMA] zł

w nieprzekraczalnym terminie [3/5] dni roboczych od dnia doręczenia
niniejszego pisma, na rachunek bankowy:

  [numer rachunku IBAN]
  [nazwa banku]
  z dopiskiem: „[tytuł płatności]"

                    PODSTAWA ROSZCZENIA

Powyższe wymagalne wierzytelności wynikają z [umowy nr [numer] zawartej
dnia [data] / faktury VAT nr [numer] z dnia [data] / innej podstawy].
Termin płatności upłynął dnia [data]. Wezwanie do zapłaty z dnia [data
poprzedniego wezwania] pozostało bez odpowiedzi / zostało zignorowane.

[Gdy dłużnik podał powód zwłoki lub odmowy: przytocz go i odpowiedz na niego wprost, jednym lub
dwoma zdaniami, osobno na każdy powód. Uznanie długu przytocz dosłownie, z datą.]

                    KONSEKWENCJE BRAKU ZAPŁATY

Niniejsze pismo stanowi ostateczne wezwanie przedsądowe. W przypadku
nieuregulowania należności w wyznaczonym terminie:

1. Sprawa zostanie niezwłocznie skierowana do sądu. Koszty postępowania
   sądowego i egzekucyjnego obciążą w całości Państwa.

2. [Opcjonalnie B2B] Wierzytelność zostanie zgłoszona do biura informacji
   gospodarczej — BIG InfoMonitor S.A. / Krajowego Rejestru Długów BIG S.A.,
   co może negatywnie wpłynąć na Państwa zdolność kredytową i wiarygodność
   handlową (art. 14 ustawy o udostępnianiu informacji gospodarczych).

3. Koszty zastępstwa procesowego oraz egzekucji komorniczej znacząco
   zwiększą ostateczne zobowiązanie.

Wzywamy do niezwłocznego uregulowania zadłużenia lub kontaktu pod:
[e-mail / telefon] celem ewentualnego uzgodnienia warunków ugody.

Załączniki:
1. Kopia [faktury / umowy / wezwania poprzedniego].
2. [Opcjonalnie: zestawienie odsetek].

                        [Miejscowość], dnia [data]
                        ___________________________
                        [Imię i nazwisko / podpis]
                        [Stanowisko / pełnomocnictwo]
```

---

## UWAGI SPE-OSTATECZNE

**Termin:**
- Standardowo **3–5 dni roboczych** (nie kalendarzowych) — krótszy niż w zwykłym
  wezwaniu (7–14 dni), ale nadal wystarczający w rozumieniu art. 455 KC.
- Zbyt krótki termin (np. 24h) może być kwestionowany przez sąd jako niezgodny
  z dobrymi obyczajami. Minimum 3 dni robocze jest bezpieczne.

**Ryczałt windykacyjny (B2B):**
→ `view JUR:pisma-proste-spe-ostateczne-rekompensata` (sekcja „references/SPE-ostateczne.md — rekompensata za koszty odzyskiwania, BIG, doręczenie”)

**BIG / KRD:**
- Warunki wpisu (konsument / B2B): → `view JUR:pisma-proste-spe-ostateczne-rekompensata` (sekcja „references/SPE-ostateczne.md — rekompensata za koszty odzyskiwania, BIG, doręczenie”).
- W ostatecznym wezwaniu wystarczy sama zapowiedź — faktyczny wpis następuje
  po bezskutecznym upływie terminu.
- Zgoda dłużnika, podstawa przetwarzania: → `view JUR:pisma-proste-spe-ostateczne-rekompensata` (sekcja „references/SPE-ostateczne.md — rekompensata za koszty odzyskiwania, BIG, doręczenie”).

**Doręczenie:**
- Wyłącznie **list polecony za zwrotnym potwierdzeniem odbioru** lub kurier
  z potwierdzeniem. Zachowaj dowód nadania i odpis pisma.
- Doręczenie przez komornika: → `view JUR:pisma-proste-spe-ostateczne-rekompensata` (sekcja „references/SPE-ostateczne.md — rekompensata za koszty odzyskiwania, BIG, doręczenie”).

**Jeśli dłużnik nie reaguje po ostatecznym wezwaniu:**
→ pisma-procesowe-v3 ([3] PISMO ZŁOŻONE) — pozew o zapłatę
→ pisma-proste-v2 ([4] PISMO PROSTE) — elektroniczne postępowanie upominawcze (EPU)

---

*SPE-OSTATECZNE · v1.0 · 2026-05*
*Moduł: pisma-proste-v2/references/SPE-ostateczne.md*
*Powiązane: SPE (wezwanie zwykłe), dr-02-prawo-cywilne-rodzinne-gospodarcze/modules/mod-KPC-egzekucja-windykacja.md, dr-06-podatki-finanse-publiczne-aml/modules/mod-OP-ordynacja-podatkowa.md*
*Weryfikacja: ELI (RZĄD 1) · nbp.pl (kurs EUR)*
