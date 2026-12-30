# KOREKTY-ELI — błędne powiązania aktów w API ELI Sejmu

Klucz `JUR:korekty-eli`. Gdy relacja „Akty zmienione” / „Akty zmieniające” w ELI wskazuje inny akt niż tekst
aktu zmieniającego w Dz.U., liczenie nowelizacji po t.j. (`check_nowelizacje.changes_after`: monitoring,
rejestr zmian, migawka, `mapy_tj.py`) przenosi nowelizację z aktu „W ELI” do aktu „Poprawnie” z datą
wejścia w życie z tekstu. Wiersz tylko po odczycie tekstu aktu zmieniającego (cytat w kolumnie „Dowód”).
„W ELI” = „Poprawnie”: powiązanie dobre, błędna sama data zmiany w `/references` — liczy się data z tekstu.

Utrzymanie: `audyt-systemu-v4/scripts/korekty_eli.py --eli` — KOREKTA_ZBEDNA (ELI poprawiło dane: usunąć
wiersz), PODEJRZANE_POWIAZANIE (tytuł rozporządzenia zmieniającego nie pasuje do aktu zmienionego:
odczytać tekst i dopisać wiersz), DATA_ROZBIEZNA (data w `/references` ≠ `entryIntoForce` aktu zmieniającego:
odczytać przepis o wejściu w życie). Format sprawdza regresja T53 (offline).

| Akt zmieniający | W ELI | Poprawnie | Wejście w życie | Dowód | Stwierdzono |
|---|---|---|---|---|---|
| DU/2026/1662 | DU/2002/1377 | DU/2016/312 | 2027-01-01 | § 1: „W rozporządzeniu Ministra Sprawiedliwości z dnia 15 lutego 2016 r. w sprawie zakładania i prowadzenia ksiąg wieczystych w systemie teleinformatycznym (Dz. U. z 2026 r. poz. 1512)”; § 2: „wchodzi w życie z dniem 1 stycznia 2027 r.” (ELI: 2026-12-27) | 2026-12-16 |
| DU/2021/2461 | DU/1982/214 | DU/2020/1846 | 2021-12-30 | § 1: „W rozporządzeniu Prezesa Rady Ministrów z dnia 20 października 2020 r. w sprawie zasad wynagradzania pracowników Kancelarii Prezesa Rady Ministrów (Dz. U. poz. 1846 oraz z 2021 r. poz. 1652)”; ustawa 1982/214 to podstawa prawna (art. 21 ust. 3a) | 2026-12-16 |
| DU/2026/1412 | DU/2016/1372 | DU/2016/1372 | 2026-10-28 | § 3: „Rozporządzenie wchodzi w życie z dniem następującym po dniu ogłoszenia, z wyjątkiem § 1 pkt 2 lit. a tiret pierwsze i trzecie, które wchodzą w życie z dniem 1 stycznia 2029 r.” (ogłoszone 2026-10-27; /references aktu zmienionego: 2026-11-28; tiret pierwsze i trzecie § 1 pkt 2 lit. a: [OD 2029-01-01]) | 2026-12-21 |
| DU/2026/1733 | DU/2022/655 | DU/2022/655 | 2027-01-02 | art. 39: „Ustawa wchodzi w życie po upływie 14 dni od dnia ogłoszenia, z wyjątkiem: […] 2) […] art. 36 pkt 2 i 3, które wchodzą w życie po upływie 6 miesięcy od dnia ogłoszenia.” (ogłoszona 2026-12-18: art. 36 pkt 1 — UOO art. 48b — od 2027-01-02; pkt 2–3 — art. 70, 71 — od 2027-06-19; /references: 2027-02-01, brak takiej daty w tekście) | 2026-12-21 |
| DU/2026/1733 | DU/1991/350 | DU/1991/350 | 2027-06-19 | art. 39 pkt 2: „art. 27 […] które wchodzą w życie po upływie 6 miesięcy od dnia ogłoszenia” (ogłoszona 2026-12-18; art. 27 — PIT art. 21 ust. 1 pkt 140a) | 2026-12-22 |
| DU/2023/1904 | DU/2003/1568 | DU/2003/1568 | 2028-01-01 | 2026/1799 art. 1 (zmiana ustawy 2023/1904): „Art. 3. Ustawa wchodzi w życie z dniem 1 stycznia 2028 r.” (wcześniej 2027-01-01 w brzm. 2025/537; /references: 2027-01-01) | 2026-12-30 |
| DU/2026/1799 | DU/2003/1568 | DU/2003/1568 | 2028-01-01 | zmienia ustawę 2023/1904, nie UOZ wprost; sama wchodzi 2027-01-01 (art. 3), a jej skutek dla UOZ — z ustawą 2023/1904: „Art. 3. Ustawa wchodzi w życie z dniem 1 stycznia 2028 r.” (/references: 2027-01-01) | 2026-12-30 |
