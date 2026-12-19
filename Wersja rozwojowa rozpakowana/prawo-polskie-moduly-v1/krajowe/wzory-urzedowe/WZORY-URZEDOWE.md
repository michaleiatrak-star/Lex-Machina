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

## Rodzaje (pole `rodzaj`)

`strony` — dokument składany przez stronę (wniosek, deklaracja, zgłoszenie, umowa, pełnomocnictwo); `organu` — dokument wydawany przez organ (decyzja, zaświadczenie, tytuł wykonawczy); `inny` — statuty, regulaminy; `nie-dokument` — wzory znaków, tablic, ubiorów (nie trafiają do indeksów dziedzin).

## Kontrola zmian

- `audyt-systemu-v4/scripts/wzory_urzedowe.py sprawdz` — integralność rejestrów i kopii, wiek ostatniego sprawdzenia (> 31 dni = ostrzeżenie); test regresji T54.
- `sprawdz --online` — ELI: zmiana metryki aktu (odcisk), uchylenie, nowe rozporządzenia ze wzorem; urzędy: crawlery `--sprawdz`. Workflow tygodniowy w repozytorium skilli.
- `aktualizuj-du`, `indeksy` — odświeżenie rejestru i indeksów dziedzin po zmianie.
