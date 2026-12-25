---
name: prawo-polskie-moduly-v1
version: "1.14"
type: library
entrypoint: SKILL.md
compatibility: "wszystkie skille prawne systemu (przez klucze JUR:)"
description: "Moduły prawa polskiego dla narzędzi wykonawczych (pakiet PL, część 2), czytane tylko kluczami JUR: z prawo-polskie-v2/JURYSDYKCJA.md. Nie odpowiada użytkownikowi samodzielnie."
dependencies:
  requires:
    - shared
changelog: |
  Wersja bieżąca: 1.14 (2026-12-25): Łącznik ISAP: indeks górny z druku PDF i uchylenie całego działu noweli (art. 576¹ k.c.); art. 385⁵ § 1¹ k.c. w audycie umów
  1.13 (2026-12-25): MOD-OPLATY wczytywany przy pozwie i środkach zaskarżenia; zasada doliczania do WPS odsetek od innej kwoty niż dochodzona (art. 19-21 KPC, SN II CZ 13/10)
  1.12 (2026-12-25): Nowe moduly: badania kliniczne (Dz.U. 2026 poz. 2) oraz egzamin osmoklasisty, matura i egzamin zawodowy; odsetki a wartosc przedmiotu sporu (art. 20 KPC); reforma farmaceutyczna UE 2026/2648 i 2026/2649; lacznik EUR-Lex: akt swiezo ogloszony nie jest uchylony, odczyt ze wszystkich kopii Cellar
  1.11 (2026-12-24): Pełny przegląd przepisów z ELI (moduły, mapy, routing, dobór prawa)
  1.10 (2026-12-23): Inspekcja całości prawa polskiego (umowy, pisma, terminy, opłaty, definicje, przewodniki): przepisy, terminy, kwoty i wzory sprawdzone w ELI i orzeczeniach
  1.9 (2026-12-23): Weryfikacja sygnatur w źródłach alternatywnych: SN niedostępne w bazie, sądy powszechne, NSA i WSA; sprostowane tezy, daty i sygnatury
  1.8 (2026-12-23): Orzeczenia SN sprawdzone w pełnych tekstach z API SN: poprawione tezy, daty i cytaty
  1.7 (2026-12-23): inspekcja 155 modułów i map z ELI 2026-12-23: poprawki terminów, kar, właściwości, organów, numerów t.j.
  1.6 (2026-12-22): rejestr zmian B2B: kary KSeF od 2028-01-01 (Dz.U. 2026 poz. 1745, dotąd jako projekt — druk 3245)
  1.5 (2026-12-22): KPK 2026/1600 w mocy od 2026-12-18 (znacznik [OD] zdjęty)
  1.3 (2026-12-19): wzory-urzedowe: rejestry urzędów ZUS (319), KRUS (132), KAS (365), MS (251), BIZNES (1487), EJUSTICE (100) z proweniencją (strona, plik, SHA-256), dziedziną DR i indeksami kategorii indeks-<URZĄD>.md; ograniczenia źródeł w WZORY-URZEDOWE.md
  1.2 (2026-12-19): mod-J22-kc-umowy-nazwane (checklista redakcji umów nazwanych KC, t.j. 2026/795); wzory-urzedowe: WZORY-URZEDOWE.md i rejestr DU.json (796 wzorów z rozporządzeń, proweniencja PDF/ELI, odcisk zmian)
  1.1 (2026-12-18): W-6: KPK 2026/1600 w mocy od 2026-12-18 — znaczniki [OD] zamienione w PRAWO-PL-WALIDACJA, przesłuchanie świadków, SZABLONY-PODSTAWY (zmienione artykuły poza zakresem tych plików)
  1.0 (2026-12-16): pakiet utworzony — druga część warstwy prawa polskiego (limit 200 plików na skill w prawo-polskie-v2); moduły wydzielane z narzędzi wykonawczych (migracja jurysdykcji E4).
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md` z osobnego skilla `shared`.

# Prawo polskie — moduły narzędzi wykonawczych

Część pakietu jurysdykcji PL. Manifest i klucze: `prawo-polskie-v2/JURYSDYKCJA.md` (jedyne źródło ścieżek).
Pliki tego pakietu czyta się wyłącznie przez `view JUR:<klucz>` z narzędzia wykonawczego; nie aktywuj go
samodzielnie i nie odpowiadaj z niego użytkownikowi. Zmiana prawa = zmiana pliku tutaj, nie w narzędziu.

Układ: `krajowe/<narzędzie-wykonawcze>/<plik>.md` — treść prawa PL wydzielona z tego narzędzia (metoda zostaje w narzędziu).
Zasady weryfikacji (ELI, t.j., nowelizacje po t.j.): `audyt-systemu-v4/references/METODYKA-MODULY-DR.md`.
