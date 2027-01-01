---
name: prawo-polskie-moduly-v1
version: "1.35"
type: library
entrypoint: SKILL.md
compatibility: "wszystkie skille prawne systemu (przez klucze JUR:)"
description: "Moduły prawa polskiego dla narzędzi wykonawczych (pakiet PL, część 2), czytane tylko kluczami JUR: z prawo-polskie-v2/JURYSDYKCJA.md. Nie odpowiada użytkownikowi samodzielnie."
dependencies:
  requires:
    - shared
changelog: |
  Wersja bieżąca: 1.35 (2027-01-01): Jeden wykaz wniosków dowodowych zamiast tez powtarzanych na końcu pisma (PNP-16); wyrok częściowy tylko przy dłuższym postępowaniu dowodowym; źródło stopy i kursu; oznaczenie obu stron jednakowe. Próba przed/po na dwóch pozwach, ocena w ciemno
  1.34 (2026-12-30): Przeglad ELI 2026-12-30: 2026/1785, 1790, 1791, 1797, 1799, 1801 (SIGIIF, CRBR, progi ESG, zabytki od 2028); UPol 2026/1781; daty zmian z obu zrodel ELI
  1.33 (2026-12-30): kalkulatory: odsetki za zwłokę (podatki, ZUS), umowy handlowe sprzed 2020, limit stopy umownej, alimenty (wpłata przed terminem i ze wskazaniem raty, termin w dzień wolny), kwoty ogłaszane okresowo (ELI, NBP 2026-12-30)
  1.32 (2026-12-29): Przegląd ELI 2026-12-29: 2026/846 (KKS), 2026/1669 (UKAS, PrBank) i 2026/1746 w mocy od 2026-12-26; 2026/1775 (KW, UWL, opłata skarbowa), 2026/1780 (PrEn), t.j. PrStow 2026/1772
  1.31 (2026-12-29): Wymogi formalne każdego dokumentu: odwołania do macierzy niezależne od kraju
  1.30 (2026-12-29): Wymogi formalne każdego dokumentu: macierz umów, regulaminów, spółek, pełnomocnictw, HR i RODO (WF-GATE) oraz wiersze i bramka dla każdego wzoru pisma prostego
  1.29 (2026-12-29): Wymogi formalne każdego pisma: macierz § 2b (środki zaskarżenia KPC/PPSA/KPK, komornik, urzędy, organy podatkowe, wypowiedzenie umowy o pracę), ELI 2026-12-29
  1.28 (2026-12-29): Dane pierwszego pisma: kontrola osoba po osobie, adres i numer wpisu pełnomocnika w bloku stron, PESEL tylko powoda/wnioskodawcy, PPSA art. 46 i KPK art. 119 (ELI 2026-12-29)
  1.27 (2026-12-29): PESEL w piśmie tylko, gdy wymaga go przepis lub formularz; bez PESEL w pismach do organów i funduszy, wezwaniach i dalszych pismach w sprawie (KPC, PPSA, KPA, POŚ; ELI 2026-12-29)
  1.26 (2026-12-29): Indeks górny w numerze przepisu zawsze jako ¹²³ (np. art. 385¹, § 1¹) zamiast ^1, [1], (1); bez zmian treści
  1.25 (2026-12-27): Uwagi z ocen pism: najem w interesie wynajmującego, korekta umowy IT, numer rachunku i rekompensata w wezwaniu, sprzeciw SPA-7 (KC, KPC, PrAut, UTH, charakterystyka energetyczna; ELI 2026-12-27)
  1.24 (2026-12-27): SPA-sprzeciw: reguły układania zarzutów SPA-1…SPA-6 (zarzut do każdej części żądania, zarzuty ewentualne bez przyznania, fakty sporne, przedawnienie od rodzaju umowy, wykazany termin; KC, KPC; ELI 2026-12-27)
  1.23 (2026-12-27): ZADANIA-UBOCZNE: wymagalność każdego roszczenia, dokument w posiadaniu pozwanego, zarzuty przeciwnika uprzedzane w pozwie, termin 60 dni zamiast umownego (KC, KPC, UTH; ELI 2026-12-27)
  1.18 (2026-12-27): Sprzeciw od nakazu zapłaty: koncentracja dowodów przedsiębiorcy w sporze z konsumentem (art. 458¹⁴–458¹⁵ KPC), stwierdzenie utraty mocy nakazu (art. 505 § 3); najem komercyjny w interesie wynajmującego: podstawy KC, KPC, KRO
---

> **Universal runtime:** przed wykonaniem zastosuj kanoniczny `shared/UNIVERSAL-RUNTIME-ADAPTER.md` z osobnego skilla `shared`.

# Prawo polskie — moduły narzędzi wykonawczych

Część pakietu jurysdykcji PL. Manifest i klucze: `prawo-polskie-v2/JURYSDYKCJA.md` (jedyne źródło ścieżek).
Pliki tego pakietu czyta się wyłącznie przez `view JUR:<klucz>` z narzędzia wykonawczego; nie aktywuj go
samodzielnie i nie odpowiadaj z niego użytkownikowi. Zmiana prawa = zmiana pliku tutaj, nie w narzędziu.

Układ: `krajowe/<narzędzie-wykonawcze>/<plik>.md` — treść prawa PL wydzielona z tego narzędzia (metoda zostaje w narzędziu).
Zasady weryfikacji (ELI, t.j., nowelizacje po t.j.): `audyt-systemu-v4/references/METODYKA-MODULY-DR.md`.
