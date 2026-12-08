# SPP — Zgłoszenie się pełnomocnika (zawiadomienie o udzieleniu pełnomocnictwa)

Pakiet PL · klucz `JUR:pisma-proste-spp-zgloszenie-pelnomocnika` (wywołuje pisma-proste-v2).

*Wczytaj razem z M4 i `JUR:wymogi-formalne-pism` (FORMAL-CHECK § 2a – macierz art. 126 KPC).*
Brzmienie przepisów: KPC t.j. Dz.U. 2026 poz. 468, art. 87–89, 126, 128 – zawsze z ELI przed oddaniem pisma.

## Błąd, którego ten moduł pilnuje

Pismo z właściwymi załącznikami, ale (1) z błędnym oznaczeniem sądu albo bez wydziału, (2) bez bloku stron z rolami
procesowymi, (3) bez danych wymaganych w pierwszym piśmie (art. 126 § 2) i numeru wpisu pełnomocnika (art. 126 § 3).
Każdy z tych elementów jest obowiązkowy w tym typie pisma.

## Intake (z akt, nie z pamięci)

| Pole | Źródło |
|---|---|
| Sąd, wydział, adres, sygnatura | wezwanie / zarządzenie / odpis pozwu (dokładnie jak w nagłówku sądu) |
| Strony i ich role (powód/pozwany, wnioskodawca/uczestnik) | pozew / wniosek / wezwanie sądu |
| Adresy stron, PESEL/NIP/KRS powoda | pozew; dla reprezentowanej strony – od klienta |
| Pełnomocnik: imię, nazwisko, tytuł zawodowy, nr wpisu na listę, adres kancelarii, e-mail/PI | dane kancelarii |
| Przedmiot sporu i WPS | pozew |
| Forma pełnomocnictwa (papier / elektroniczne), opłata skarbowa | pełnomocnictwo |

## Szablon

```
                                                        [Miejscowość], dnia [DD miesiąca RRRR] r.

                                                        [Sąd Rejonowy/Okręgowy w ...]
                                                        [Wydział ... (Cywilny/Gospodarczy/Pracy)]
                                                        [adres sądu]

Powód:     [imię i nazwisko / nazwa]
           [adres zamieszkania / siedziby]
           [PESEL / NIP / KRS]
Pozwany:   [imię i nazwisko / nazwa]
           [adres]
           [identyfikator, jeżeli znany]
           reprezentowany przez: [adw./r.pr. imię i nazwisko], nr wpisu na listę: [...]
           [adres kancelarii, adres do doręczeń elektronicznych]

Przedmiot sporu: [np. zapłata]          Wartość przedmiotu sporu: [kwota] zł

Sygn. akt: [sygnatura]

                         ZGŁOSZENIE SIĘ PEŁNOMOCNIKA

Działając w imieniu [pozwanego / powoda / uczestnika] [imię i nazwisko / nazwa], na podstawie
pełnomocnictwa, które załączam, zgłaszam swój udział w sprawie jako pełnomocnik [strony] i wnoszę
o doręczanie wszelkich pism i korespondencji w sprawie na adres pełnomocnika [przez Portal Informacyjny].

[Opcjonalnie: wniosek o wgląd do akt / o doręczenie odpisów pism dotychczas złożonych.]

                                                        ___________________________
                                                        [imię i nazwisko pełnomocnika, podpis]

Załączniki:
1. pełnomocnictwo [lub odpis uwierzytelniony przez pełnomocnika];
2. dowód uiszczenia opłaty skarbowej od pełnomocnictwa (gdy podlega opłacie);
3. odpis pełnomocnictwa dla strony przeciwnej (art. 89 § 1 KPC);
4. odpis pisma dla strony przeciwnej (gdy pismo jest doręczane stronie przeciwnej, art. 128 KPC – sprawdź w ELI).
```

Rola reprezentowanej strony w bloku stron musi być ta sama co w tytule i w osnowie. Przy wielu stronach – każda
z rolą; „reprezentowany przez” tylko pod stroną, którą pełnomocnik reprezentuje.

## Bramka przed .docx (obowiązkowa)

```
SPP-GATE
□ sąd i wydział zgodne z pismem sądu (nie z opisu użytkownika)
□ blok stron: każda strona z rolą, adresem i identyfikatorem (§ 1 pkt 2, § 2 pkt 1–3)
□ pełnomocnik: dane, adres (§ 2 pkt 1¹), nr wpisu na listę (§ 3)
□ przedmiot sporu (§ 2) i sygnatura akt (§ 2¹)
□ pełnomocnictwo + odpis dla strony przeciwnej (§ 3, art. 89 § 1); opłata skarbowa
□ podpis i lista załączników zgodna z dołączonymi (§ 1 pkt 6–7, § 1¹)
□ e-pismo: podpis kwalifikowany / zaufany / osobisty (§ 5), pełnomocnictwo w postaci elektronicznej
Wynik: GOTOWE / UZUPEŁNIĆ (⬛ z listą) – bez GOTOWE nie generuj pliku.
```
