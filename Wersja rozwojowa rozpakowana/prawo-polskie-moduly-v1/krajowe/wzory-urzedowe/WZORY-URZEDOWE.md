# Wzory urzędowe — zbiór, źródła pochodzenia, kontrola zmian

*Moduł `JUR:wzory-urzedowe` — dodany 2026-12-19. Rejestry: `rejestr/DU.json` (wzory z rozporządzeń w Dz.U., ELI Sejmu) oraz `rejestr/<URZĄD>.json` (formularze publikowane przez urzędy).*

## Zasada

Pismo na wzorze urzędowym sporządzaj na **aktualnym** wzorze, nigdy z pamięci modelu.
Przed użyciem: (1) znajdź wzór w `WZORY-URZEDOWE.md` dziedziny DR albo w rejestrze; (2) sprawdź aktualność (`isap_lookup` aktu: status, t.j., zmiany po t.j.; formularz urzędu — strona źródłowa z rejestru); (3) treść wzoru weź z indeksu prawa aplikacji (lokalna kopia sprawdzana codziennie) albo z ELI.
Wzór zmieniony, uchylony lub niesprawdzony: **ostrzeżenie** w odpowiedzi z datą i źródłem, nie blokada.

## Hierarchia źródeł

| Rząd | Źródło | Dowód pochodzenia w rejestrze |
|---|---|---|
| 1 | rozporządzenie ze wzorem w Dz.U. (ELI `api.sejm.gov.pl`) | `eli`, `pdf_url`, `pdf_sha256`, `tekst_jednolity`, `zmiany_po_tj`, `odcisk` |
| 2 | formularz urzędu wydany na podstawie przepisu (ZUS, KRUS, KAS/podatki.gov.pl, MS, biznes.gov.pl) | `strona_url`, `pliki[].url`, `pliki[].sha256`, `podstawa_prawna`, `pobrano` |
| 3 | wzór informacyjny urzędu bez podstawy w przepisie | jak rząd 2; w piśmie oznacz jako wzór pomocniczy |

## Zbiory (stan 2026-12-19)

| Rejestr | Źródło | Wpisów | Indeks (nagłówki = kategorie) | Ograniczenia |
|---|---|---|---|---|
| `rejestr/DU.json` | ELI Sejmu, rozporządzenia ze wzorem | 796 | `dr-XX/WZORY-URZEDOWE.md` | — |
| `rejestr/ZUS.json` | zus.pl, formularze | 319 | `indeks-ZUS.md` | 2 PDF bez tekstu |
| `rejestr/KRUS.json` | gov.pl/web/krus | 132 | `indeks-KRUS.md` | brak dat na stronach; 24 pliki bez tekstu (DOC/ODT, skany) |
| `rejestr/KAS.json` | podatki.gov.pl | 365 | `indeks-KAS.md` | 76 wyłącznie e-formularze; 9 PDF dynamicznych (XFA) bez tekstu |
| `rejestr/MS.json` | gov.pl/web/sprawiedliwosc, arch-bip.ms.gov.pl | 251 | `indeks-MS.md` | data „ostatnia modyfikacja” strony, nie pliku |
| `rejestr/BIZNES.json` | biznes.gov.pl (CEIDG i usługi urzędów) | 1487 | `indeks-BIZNES.md` | zaplecze.biznes.gov.pl nie wydało plików przy budowie: większość wpisów bez kopii, tylko adres |
| `rejestr/EJUSTICE.json` | e-justice.europa.eu (formularze UE) | 100 | `indeks-EJUSTICE.md` | formularze PDF tylko on-line (portal odmawia pobrania) |

Wpis urzędu: `strona_url`, `pliki[].url` i `sha256`, `podstawa_prawna` (gdy strona ją podaje), `pobrano`, `dr`, `tekst` (kopia w `dane/wzory-urzedowe/teksty/<URZĄD>/`, poza paczką). `uwaga_pobrania` = serwer nie wydał pliku przy odświeżeniu, zostaje poprzednia kopia.

## Rodzaje (pole `rodzaj`)

`strony` — dokument składany przez stronę (wniosek, deklaracja, zgłoszenie, umowa, pełnomocnictwo); `organu` — dokument wydawany przez organ (decyzja, zaświadczenie, tytuł wykonawczy); `inny` — statuty, regulaminy; `nie-dokument` — wzory znaków, tablic, ubiorów (nie trafiają do indeksów dziedzin).

## Kontrola zmian

- `audyt-systemu-v4/scripts/wzory_urzedowe.py sprawdz` — integralność rejestrów i kopii, wiek ostatniego sprawdzenia (> 31 dni = ostrzeżenie); test regresji T54.
- `sprawdz --online` — ELI: zmiana metryki aktu (odcisk), uchylenie, nowe rozporządzenia ze wzorem; urzędy: crawlery `--sprawdz`. Workflow tygodniowy w repozytorium skilli.
- `aktualizuj-du`, `aktualizuj-urzedy [--zrodla ZUS,...]`, `indeksy` — odświeżenie rejestrów i indeksów po zmianie; crawler pracuje w katalogu tymczasowym usuwanym po przebiegu, a rejestr urzędu, któremu ubyło > 10% wpisów, zostaje bez zmian (ostrzeżenie).
- `wlacz-urzedy KATALOG` — rejestr z wyniku crawlera uruchomionego ręcznie (`audyt-systemu-v4/scripts/wzory/crawl_*.py --out KATALOG`).
