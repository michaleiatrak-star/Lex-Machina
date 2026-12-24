# Rwanda — szukanie, weryfikacja i hierarchia orzeczeń

**Klucze:** `JUR:sygnatury-repertoria`, `JUR:orzecznictwo-hierarchia`, `JUR:weryfikacja-orzeczen-kanon`, `JUR:umowy-shared-orzecznictwo-umow`

> Stan: 2026-12-23, teksty z Official Gazette (amategeko.gov.rw). Przepis przed użyciem odczytaj: `view prawo-rwandyjskie/krajowe/weryfikacja-przepisow.md`.
> Skill wykonawczy może wskazać polską nazwę sekcji. Szukaj tu odpowiednika według tematu, a gdy go nie ma, obowiązuje wiersz „brak odpowiednika”.

## Akty

| Skrót | Akt | Official Gazette | Status i zmiany | Źródło |
|---|---|---|---|---|
| WS | Law n° 30/2018 of 02/06/2018 determining the jurisdiction of courts | 2018-06-02 | obowiązuje; 47 zmieniony w 2024 r. | https://www.amategeko.gov.rw/view/doc/3999/4177 |
| KPC | Law n° 22/2018 of 29/04/2018 relating to the civil, commercial, labour and administrative procedure | 2018-04-29 | obowiązuje, ze zmianami; w tym zakresie bez zmian | https://www.amategeko.gov.rw/view/doc/4005/4173 |
| US | Law n° 012/2018 of 04/04/2018 determining the organization and functioning of the Judiciary | 2018-05-30 | obowiązuje; rola Supreme Court | https://www.amategeko.gov.rw/view/doc/4006/4175 |

## Źródła i kolejność

1. Aplikacja: narzędzia bazy rwandyjskiej (wyszukiwanie orzeczeń, potem odczyt tekstu). 2. `https://www.amategeko.gov.rw`, zakładki Judgments i Law Reports. 3. Odpis od użytkownika.
RwandaLII: pojedyncze orzeczenie na żądanie użytkownika, przez okno źródła (`portale.md`); nie kopiuj zbioru. Polskie bazy (SAOS, CBOSA, SN) nie zawierają orzeczeń rwandyjskich; ich wynik „brak” nic nie znaczy.

## Wynik sprawdzenia sygnatury

| Wynik | Kiedy | Co wolno napisać |
|---|---|---|
| FOUND | plik otwarty; sygnatura, sąd i data z nagłówka zgodne | cytat z numerem akapitu |
| AMBIGUOUS | kilka plików, różne daty albo indeks niezgodny z plikiem | opisz rozbieżność, użyj daty z pliku |
| NOT_FOUND | portal odpowiedział, sprawy z rodzaju, który publikuje, nie ma | „nie znaleziono na portalu”; bez powołania |
| OUT_OF_SCOPE | sąd niższy, świeży wyrok albo źródło nie odpowiada | „poza zasięgiem”; poproś o odpis |

Większość wyroków niższych sądów nie jest publikowana, więc brak trafienia nie dowodzi, że wyroku nie ma.

## Hierarchia

| Orzeczenie | Moc |
|---|---|
| Supreme Court | wiąże wszystkie sądy; decyzje ostateczne [US art. 50] |
| Court of Appeal | wiąże niższe, dopóki Supreme Court nie orzekł inaczej |
| Wyrok w Rwanda Law Reports | przed nieopublikowanym wyrokiem tego samego szczebla |
| East African Court of Justice, African Court | w granicach traktatów, `rw-14-…` |
| Sąd zagraniczny | argument, gdy nie jest sprzeczny z porządkiem i systemem prawa [KPC art. 9] |

Podstawa mocy precedensu: RS/CLR/SPEC 00001/2021/SC, opis i adres w `rw-16-…/modules/mod-orzecznictwo-rlr.md`. Zmianę linii inicjuje tylko izba adwokacka albo prokuratura [WS art. 65].

## Kontrola przed użyciem

1. Sygnatura: rejestr, instancja A lub AA, numer, rok, sąd (budowa w module RLR). 2. Data i skład z pliku. 3. Teza z części Judgment, nie z „Held”. 4. Czy przepis się zmienił: procedura z 2018 r., dowody z 2024 r., praca z 2018 i 2023 r.
5. Czy późniejszy wyrok (AA, RS/INJUST, RS/REV, RS/INCONST) go nie zmienił. 6. Osoby fizyczne bez nazwisk.

## Umowy: czego szukać

`contract breach`, `penalty clause`, `damages foreseeability`, `interpretation of contract`, `termination of contract`, `fundamental breach`, `mortgage auction`, `insurance subrogation`, `public tender`; rejestry RCOM, RCOMA, RCOMAA. Szukaj też w kinyarwanda i po francusku, bo tytuły bywają tylko w jednym języku.

## Sekcje wywoływane przez narzędzia

Nazwy sekcji są stałe we wszystkich krajach, bo wskazują je narzędzia. „NIE DOTYCZY” oznacza, że instytucji nie ma: napisz to i nie szukaj polskiego przepisu.

### Kontrakt wyniku — FOUND / NOT_FOUND / AMBIGUOUS / OUT_OF_SCOPE

Tabela „Wynik sprawdzenia sygnatury” wyżej.

### §3 — kontrola sygnatury

Sekcja „Kontrola przed użyciem” wyżej; budowa sygnatur w module RLR.

### §4 — sądy szczególne i dyscyplinarne

Sądy wojskowe istnieją i mają apelację do Court of Appeal; ich wyroki rzadko są na portalu: wynik OUT_OF_SCOPE. Dyscyplina zawodowa: `zawiadomienia-krzyzowe.md`.

### KROK 0 — wybór bazy

Jedno źródło: portal urzędowy. SAOS, SN, CBOSA, TK, KIO: NIE DOTYCZY.

### KROK 0A — treść z narzędzia

Tekst odczytany przez aplikację z portalu ma tę samą wagę co strona, jeśli zawiera sygnaturę, sąd i datę.

### KROK 5B — wyroki o spornym statusie publikacji

**NIE DOTYCZY prawa Rwandy.** Dotyczy polskiego Trybunału Konstytucyjnego. W Rwandzie sprawdź, czy przepisu nie uznano za niekonstytucyjny (RS/INCONST).

### KROK DODATKOWY — WERYFIKACJA ROLI CYTOWANEGO FRAGMENTU

Oddziel stanowisko sądu od argumentów stron, opisu faktów i streszczenia redakcji „Held”.
