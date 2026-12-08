# MODUŁ J9a — KOD TWORZONY Z UDZIAŁEM AI: AUTORSTWO, UMOWA, DOWODY
## Pakiet PL · klucz `JUR:umowy-j9a-kod-ai` (wywołuje analizator-umow-v1 J9a; uzupełnia J9 i mod-shared-ai-act)

**Akt:** PrAut (ustawa o prawie autorskim i prawach pokrewnych) — t.j. Dz.U. 2025 poz. 24 (zm. po t.j.: 2026/1296, 2026/1477 — nie dotyczą art. 1, 8, 41, 53, 74) [VER: ELI DU/1994/83, 2026-12-08].
Moduł wskazuje przepis i jego funkcję (kwalifikator); brzmienie zawsze z ELI, orzeczenia TSUE z EUR-Lex (przeczytaj punkt wyroku przed cytatem).

## 1. Teza robocza (do weryfikacji w sprawie, nie gotowa odpowiedź)

| Przepis / źródło | Funkcja w analizie |
|---|---|
| art. 1 ust. 1 PrAut | utwór = przejaw działalności twórczej o indywidualnym charakterze; brak przejawu działalności człowieka → brak utworu |
| art. 1 ust. 2¹, art. 74 ust. 2 PrAut | chroniony sposób wyrażenia; idee, zasady, metody, koncepcje i idee łączy – nie |
| art. 8 ust. 1 PrAut | prawo przysługuje twórcy (człowiekowi); model AI nie jest twórcą |
| art. 74 ust. 3 PrAut | program pracownika w ramach obowiązków – prawa majątkowe pracodawcy, o ile umowa nie stanowi inaczej (B2B: nie działa, potrzebna umowa) |
| art. 41 ust. 2, art. 53 PrAut | przeniesienie: pola eksploatacji wyraźnie wymienione; forma pisemna pod rygorem nieważności |
| TSUE C-5/08 Infopaq (16.07.2009), C-406/10 SAS Institute (2.05.2012), C-683/17 Cofemel (12.09.2019) | unijne pojęcie utworu: własna twórczość intelektualna autora; funkcjonalność i język programowania poza ochroną (SAS) [VER: EUR-Lex, metadane 2026-12-08; punkty – odczytaj przed cytatem] |

**Wniosek ostrożny:** fragmenty, w których człowiek nie dokonał twórczych wyborów co do sposobu wyrażenia, mogą nie być
utworem. Prompt opisujący funkcję to zwykle idea (art. 74 ust. 2). Brak krajowego orzecznictwa przesądzającego status
kodu GenAI → odpowiedź wariantowa; nie twierdź, że kod jest albo nie jest chroniony, bez analizy udziału człowieka.

## 2. Test wkładu twórczego (per komponent, nie per repozytorium)

| Wkład człowieka | Ocena robocza |
|---|---|
| Kod napisany przez człowieka; AI tylko autouzupełnienie pojedynczych linii | wkład twórczy człowieka zwykle przeważa |
| Człowiek projektuje architekturę (podział na moduły, interfejsy, model danych), AI pisze implementację, człowiek wybiera, przerabia i scala | utwór możliwy co do wyborów człowieka widocznych w kodzie (struktura, selekcja, układ, istotne przeróbki); sama architektura jako idea – poza ochroną (art. 74 ust. 2) |
| Człowiek podaje funkcję w prompcie, AI generuje cały moduł, człowiek akceptuje bez zmian | wysokie ryzyko braku utworu w tym module |
| Kod AI + istotna redakcja człowieka (refaktoryzacja, optymalizacja, łączenie) | ochrona możliwa dla warstwy wkładu człowieka; ustal granicę |

Pytania intake: kto decydował o strukturze; ile kodu przeszło bez zmian; jaki model i konto (warunki licencyjne
dostawcy co do outputu i danych – sprawdź aktualny regulamin, nie z pamięci); czy kod mógł powielić cudzy kod (licencje OSS).

## 3. Dowody udziału człowieka (zbieraj w trakcie projektu)

- historia repozytorium: commity z autorem, opisy zmian, diff między wersją AI a wersją po redakcji;
- oznaczanie commitów z kodem AI (np. trailer w opisie commita) i odsetek kodu przyjętego bez zmian;
- zapis rozmów z modelem (prompty, odpowiedzi, odrzucone warianty) – z oceną poufności i RODO przed archiwizacją;
- dokumenty decyzji architektonicznych (ADR), diagramy, specyfikacje interfejsów z datą i autorem;
- przeglądy kodu (code review) – komentarze człowieka i wymuszone zmiany.

## 4. Klauzule – strona ZAMAWIAJĄCEGO

1. Oświadczenie o użyciu AI: lista narzędzi, zakres użycia, zgodność z ich warunkami (output może być wykorzystywany komercyjnie).
2. Przeniesienie autorskich praw majątkowych do utworów (art. 41 ust. 2, art. 53 – pola eksploatacji, forma pisemna)
   **oraz** przeniesienie / zobowiązanie do wydania wszystkich wyników prac, także niebędących utworami (know-how, kod
   bez ochrony), z zakazem dalszego korzystania przez wykonawcę – na wypadek braku utworu.
3. Gwarancja nienaruszania praw osób trzecich i zgodności z licencjami OSS (skan zależności i fragmentów), zwolnienie z odpowiedzialności.
4. Obowiązek prowadzenia i wydania dokumentacji z pkt 3 (repozytorium, ADR, rejestr użycia AI).
5. Zakaz wprowadzania danych poufnych zamawiającego do narzędzi AI bez zgody; tryby bez trenowania na danych.

## 5. Klauzule – strona WYKONAWCY

1. Wynagrodzenie za wynik prac, nie za „utwór” – brak ochrony nie obniża wynagrodzenia.
2. Gwarancja ograniczona do wiedzy wykonawcy i do kodu dostarczonego; wyłączenie odpowiedzialności za kod pochodzący z modelu w zakresie, w jakim zamawiający narzucił narzędzie.
3. Zastrzeżenie narzędzi i bibliotek własnych wykonawcy (licencja zamiast przeniesienia).
4. Zakres dokumentacji AI proporcjonalny i odpłatny ponad uzgodniony standard.

## 6. Routing

- Prawo autorskie ogólnie, licencje, pola eksploatacji → `analizator-umow-v1/references/mod-J9-ip-prawa-autorskie.md`.
- Obowiązki z AI Act (dostawca/podmiot stosujący, przejrzystość) → `analizator-umow-v1/references/mod-shared-ai-act.md`; DR-11 `mod-AI-Act-framework`.
- Spór o naruszenie, środki ochrony → DR-11 `mod-PrAut-wlasnosc-intelektualna-IP`.
- IP Box: interpretacja podatkowa nie dowodzi ochrony kodu GenAI prawem autorskim (DR-06).
