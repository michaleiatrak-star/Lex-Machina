# WORKFLOW: Atak na regulamin (test przed publikacją i przed sporem)
## Analizator Umów v1 · workflows/atak-na-regulamin.md

> **Atrybucja (Apache 2.0):** pomysł i zakres kontroli za `commercial-legal-pl` (© 2026 Kancelaria
> Radców Prawnych Żurawska Piotrowski i Wspólnicy, Apache License 2.0); tekst i podstawy
> **opracowane na nowo** w ramach Lex Machina. Szczegóły: `NOTICE` w katalogu skilla.

Czytanie gotowego regulaminu, OWU albo cennika oczami tych, którzy będą go podważać. Wynik: rejestr
ataków z wagą, dowodem i gotową poprawką, potem ponowna kontrola poprawionego tekstu.

**Triggery:** *„zaatakuj regulamin"*, *„czy ten regulamin się obroni"*, *„co zarzuci urząd"*,
*„co zarzuci UOKiK"*, *„red team regulaminu"*, *„sprawdź regulamin przed publikacją"*,
*„regulamin a polityka prywatności"*.

**Nie mylić:** `workflows/ocena-drugiej-strony.md` czyta umowę negocjowaną oczami jednego kontrahenta;
`workflows/generator-regulaminu.md` pisze regulamin. Ten workflow działa na gotowym tekście — cudzym, własnym
albo świeżo wygenerowanym.

**Podstawy prawne:** `view JUR:umowy-atak-na-regulamin-podstawy`. Numer przepisu podawaj wyłącznie z tego
modułu albo ze źródła odczytanego w tej sprawie (VER-GRAIN); brak modułu kraju → źródło urzędowe.

---

## KROK 0 — MATERIAŁ

Zbierz i nazwij w raporcie, co było do wglądu, a czego zabrakło:

| Dokument | Po co |
|---|---|
| Regulamin z datą i numerem wersji | przedmiot kontroli |
| Poprzednia wersja i sposób zawiadomienia o zmianie | obszar 2 |
| Polityka prywatności, zgody, ustawienia plików cookie | obszar 7 |
| Ścieżka zamówienia: zrzuty ekranów, treść przycisków, wiadomość potwierdzająca | obszary 1, 5, 8 |
| Cennik, strona oferty, reklamy | obszar 8 |
| Dziennik akceptacji (kto, kiedy, jaka wersja) | obszar 9 |

Brak dokumentu nie zatrzymuje pracy: obszar, którego nie dało się sprawdzić, dostaje wynik
**NIESPRAWDZONE — brak [dokumentu]**, nigdy „bez zastrzeżeń".

## KROK 1 — KTO ZAWIERA UMOWĘ I KTO ATAKUJE

1. **Druga strona regulaminu:** konsument / osoba prowadząca jednoosobową działalność, dla której umowa nie
   jest zawodowa / przedsiębiorca. Od tego zależy, które ochrony działają; regulamin adresowany do kilku grup
   sprawdza się osobno dla każdej.
2. **Atakujący** — przejdź tekst w każdej z ról, która jest możliwa:
   - klient w sporze (chce zwrotu pieniędzy albo wyjścia z umowy),
   - przedsiębiorca w sporze (chce odszkodowania mimo ograniczeń),
   - organ ochrony konsumentów (bada wzorzec, nie pojedynczą sprawę),
   - organ ochrony danych i osoba, której dane dotyczą, także niebędąca użytkownikiem,
   - konkurent albo dziennikarz porównujący obietnice z tekstem.

## KROK 2 — DZIEWIĘĆ OBSZARÓW

Każdy obszar sprawdź w całości tekstu, nie na próbce. Cytuj jednostkę regulaminu dosłownie.

1. **Związanie regulaminem** — czy klient dostał tekst przed umową, w postaci do zapisania i odtworzenia; czy
   załączniki i cennik też; czy odesłania prowadzą do istniejących dokumentów.
2. **Zmiana regulaminu i ceny** — przyczyny wymienione konkretnie, a nie „z ważnych powodów"; sposób
   i wyprzedzenie zawiadomienia; prawo odejścia bez kosztów; co z umowami zawartymi wcześniej.
3. **Pozostałe postanowienia niedozwolone** — odpowiedzialność, reklamacje, zwroty, kary, automatyczne
   przedłużenie, wypowiedzenie tylko po jednej stronie, sąd. Pełny skan: `view JUR:umowy-shared-abusive-clauses`.
4. **Niejasność** — pojęcia bez definicji, dwa znaczenia, „w szczególności" tam, gdzie klient ma znać granicę
   obowiązku. Wskaż wykładnię, którą wybierze przeciwnik.
5. **Przepisy bezwzględne** — obowiązki, których regulamin nie może uchylić, i te, o których milczy.
6. **Sprzeczności wewnętrzne** — terminy, kwoty i definicje różne w dwóch miejscach, martwe odesłania
   (`workflows/weryfikacja-spojnosci-odeslan.md`).
7. **Regulamin a polityka prywatności** — tabela: cel / dane / podstawa / okres / odbiorcy, kolumna
   „regulamin" obok „polityka". Zgoda ukryta w akceptacji regulaminu to osobny atak.
8. **Regulamin a strona, ścieżka zamówienia i reklama** — cena, okres próbny, „bez zobowiązań", „w każdej
   chwili", gwarancje dostępności: co obiecuje strona, a co mówi tekst.
9. **Dowody** — czy przedsiębiorca wykaże treść wersji z dnia umowy, akceptację, zawiadomienie o zmianie
   i odpowiedź na reklamację w terminie.

## KROK 3 — REJESTR ATAKÓW

| Nr | Waga | Jednostka i cytat | Kto atakuje | Atak w jednym zdaniu | Podstawa (zweryfikowana) | Skutek | Obrona, jeśli jest | Poprawka — gotowe brzmienie |
|---|---|---|---|---|---|---|---|---|

Wagi: 🔴 postanowienie nie wiąże, umowa nie dochodzi do skutku, grozi kara albo zwroty na skalę wszystkich
klientów · 🟠 prawdopodobna przegrana w pojedynczym sporze · 🟡 spór o wykładnię, koszt reklamacji ·
🟢 uwaga redakcyjna.

Zasady:
- Atak bez cytatu z regulaminu i bez podstawy nie wchodzi do rejestru. Podejrzenie bez potwierdzenia trafia do
  osobnej listy „do sprawdzenia" z nazwą brakującego dokumentu.
- Dla każdego 🔴 i 🟠 napisz najlepszą obronę. Gdy obrona przekonuje, obniż wagę i powiedz dlaczego.
- Podobieństwo do klauzuli uznanej za niedozwoloną u innego przedsiębiorcy jest argumentem, nie wynikiem.
  Orzeczenie i decyzję powołuj po odczytaniu w źródle.
- Brak ataku w obszarze też jest wynikiem: wpisz „sprawdzono, bez zarzutu" i co sprawdzono.

⛔ **STOP:** przy choćby jednym 🔴 nie pisz, że regulamin nadaje się do publikacji. Napisz, które punkty trzeba
zmienić najpierw i co zrobić z umowami już zawartymi.

## KROK 4 — NAPRAWA I PONOWNA KONTROLA

1. Poprawki 🔴 i 🟠 nanieś w pełnym tekście (`workflows/korekta-umowy.md`), 🟡 i 🟢 zaproponuj.
2. Przejdź dziewięć obszarów jeszcze raz **na tekście po zmianach**: poprawka jednego punktu często tworzy
   sprzeczność w drugim.
3. W wyniku podaj: ile ataków było, ile usunięto, które zostały i dlaczego (decyzja klienta, brak danych).
4. Zmiana regulaminu, który już wiąże klientów, sama podlega obszarowi 2: dołącz projekt zawiadomienia.

Oddanie: najpierw trzy najważniejsze ataki zwykłym językiem, potem rejestr, lista „do sprawdzenia", poprawiony
tekst. Bramki CAL-GATE i WF-GATE (`JUR:wymogi-formalne-dokumentow`, WF-3) obowiązują bez zmian.
