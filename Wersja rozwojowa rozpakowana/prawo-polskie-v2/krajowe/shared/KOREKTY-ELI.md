# KOREKTY-ELI — błędne powiązania aktów w API ELI Sejmu

Klucz `JUR:korekty-eli`. Gdy relacja „Akty zmienione” / „Akty zmieniające” w ELI wskazuje inny akt niż tekst
aktu zmieniającego w Dz.U., liczenie nowelizacji po t.j. (`check_nowelizacje.changes_after`: monitoring,
rejestr zmian, migawka, `mapy_tj.py`) przenosi nowelizację z aktu „W ELI” do aktu „Poprawnie” z datą
wejścia w życie z tekstu. Wiersz tylko po odczycie tekstu aktu zmieniającego (cytat w kolumnie „Dowód”).

Utrzymanie: `audyt-systemu-v4/scripts/korekty_eli.py --eli` — KOREKTA_ZBEDNA (ELI poprawiło dane: usunąć
wiersz), PODEJRZANE_POWIAZANIE (tytuł rozporządzenia zmieniającego nie pasuje do aktu zmienionego:
odczytać tekst i dopisać wiersz). Format sprawdza regresja T53 (offline).

| Akt zmieniający | W ELI | Poprawnie | Wejście w życie | Dowód | Stwierdzono |
|---|---|---|---|---|---|
| DU/2026/1662 | DU/2002/1377 | DU/2016/312 | 2027-01-01 | § 1: „W rozporządzeniu Ministra Sprawiedliwości z dnia 15 lutego 2016 r. w sprawie zakładania i prowadzenia ksiąg wieczystych w systemie teleinformatycznym (Dz. U. z 2026 r. poz. 1512)”; § 2: „wchodzi w życie z dniem 1 stycznia 2027 r.” (ELI: 2026-12-27) | 2026-12-16 |
| DU/2021/2461 | DU/1982/214 | DU/2020/1846 | 2021-12-30 | § 1: „W rozporządzeniu Prezesa Rady Ministrów z dnia 20 października 2020 r. w sprawie zasad wynagradzania pracowników Kancelarii Prezesa Rady Ministrów (Dz. U. poz. 1846 oraz z 2021 r. poz. 1652)”; ustawa 1982/214 to podstawa prawna (art. 21 ust. 3a) | 2026-12-16 |
