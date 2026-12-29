---
name: prawo-polskie-moduly-v1
version: "1.27"
type: library
entrypoint: SKILL.md
compatibility: "wszystkie skille prawne systemu (przez klucze JUR:)"
description: "Moduły prawa polskiego dla narzędzi wykonawczych (pakiet PL, część 2), czytane tylko kluczami JUR: z prawo-polskie-v2/JURYSDYKCJA.md. Nie odpowiada użytkownikowi samodzielnie."
dependencies:
  requires:
    - shared
changelog: |
  Wersja bieżąca: 1.27 (2026-12-29): PESEL w piśmie tylko, gdy wymaga go przepis lub formularz; bez PESEL w pismach do organów i funduszy, wezwaniach i dalszych pismach w sprawie (KPC, PPSA, KPA, POŚ; ELI 2026-12-29)
  1.26 (2026-12-29): Indeks górny w numerze przepisu zawsze jako ¹²³ (np. art. 385¹, § 1¹) zamiast ^1, [1], (1); bez zmian treści
  1.25 (2026-12-27): Uwagi z ocen pism: najem w interesie wynajmującego, korekta umowy IT, numer rachunku i rekompensata w wezwaniu, sprzeciw SPA-7 (KC, KPC, PrAut, UTH, charakterystyka energetyczna; ELI 2026-12-27)
  1.24 (2026-12-27): SPA-sprzeciw: reguły układania zarzutów SPA-1…SPA-6 (zarzut do każdej części żądania, zarzuty ewentualne bez przyznania, fakty sporne, przedawnienie od rodzaju umowy, wykazany termin; KC, KPC; ELI 2026-12-27)
  1.23 (2026-12-27): ZADANIA-UBOCZNE: wymagalność każdego roszczenia, dokument w posiadaniu pozwanego, zarzuty przeciwnika uprzedzane w pozwie, termin 60 dni zamiast umownego (KC, KPC, UTH; ELI 2026-12-27)
  1.18 (2026-12-27): Sprzeciw od nakazu zapłaty: koncentracja dowodów przedsiębiorcy w sporze z konsumentem (art. 458¹⁴–458¹⁵ KPC), stwierdzenie utraty mocy nakazu (art. 505 § 3); najem komercyjny w interesie wynajmującego: podstawy KC, KPC, KRO
  1.17 (2026-12-26): MOD-FAKTY: założenie zamiast pustego pola przy poleceniu „przyjmij założenia”; ZADANIA-UBOCZNE: art. 5 UTH a status wierzyciela
  1.16 (2026-12-26): ZADANIA-UBOCZNE: zakres porównania KPC z ustawami zmieniającymi
  1.15 (2026-12-26): Kompletność żądań (ET-2K, JUR:pisma-zadania-uboczne), test potrzeby pustego pola, R-18 i R-19, PA-9…PA-11: druga runda recenzji na ostatecznym tekście
  1.14 (2026-12-25): Łącznik ISAP: indeks górny z druku PDF i uchylenie całego działu noweli (art. 576¹ k.c.); art. 385⁵ § 1¹ k.c. w audycie umów
  1.13 (2026-12-25): MOD-OPLATY wczytywany przy pozwie i środkach zaskarżenia; zasada doliczania do WPS odsetek od innej kwoty niż dochodzona (art. 19-21 KPC, SN II CZ 13/10)
  1.12 (2026-12-25): Nowe moduly: badania kliniczne (Dz.U. 2026 poz. 2) oraz egzamin osmoklasisty, matura i egzamin zawodowy; odsetki a wartosc przedmiotu sporu (art. 20 KPC); reforma farmaceutyczna UE 2026/2648 i 2026/2649; lacznik EUR-Lex: akt swiezo ogloszony nie jest uchylony, odczyt ze wszystkich kopii Cellar
  1.11 (2026-12-24): Pełny przegląd przepisów z ELI (moduły, mapy, routing, dobór prawa)
  1.10 (2026-12-23): Inspekcja całości prawa polskiego (umowy, pisma, terminy, opłaty, definicje, przewodniki): przepisy, terminy, kwoty i wzory sprawdzone w ELI i orzeczeniach
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md` z osobnego skilla `shared`.

# Prawo polskie — moduły narzędzi wykonawczych

Część pakietu jurysdykcji PL. Manifest i klucze: `prawo-polskie-v2/JURYSDYKCJA.md` (jedyne źródło ścieżek).
Pliki tego pakietu czyta się wyłącznie przez `view JUR:<klucz>` z narzędzia wykonawczego; nie aktywuj go
samodzielnie i nie odpowiadaj z niego użytkownikowi. Zmiana prawa = zmiana pliku tutaj, nie w narzędziu.

Układ: `krajowe/<narzędzie-wykonawcze>/<plik>.md` — treść prawa PL wydzielona z tego narzędzia (metoda zostaje w narzędziu).
Zasady weryfikacji (ELI, t.j., nowelizacje po t.j.): `audyt-systemu-v4/references/METODYKA-MODULY-DR.md`.
