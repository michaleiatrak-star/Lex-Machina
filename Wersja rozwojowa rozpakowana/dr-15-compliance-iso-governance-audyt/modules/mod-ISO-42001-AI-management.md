# mod-ISO-42001-AI-management.md — ISO 42001 / AI Act: Zarządzanie Systemami AI i Compliance

**Akt:** KSC (ustawa o krajowym systemie cyberbezpieczeństwa) — t.j. Dz.U. 2026 poz. 20 (zm. po t.j.: 2026/252 od 2026-04-03 — art. 1, 2, 2a (dodany), 3, 3a (dodany), 4, 5, 5a (dodany), 6 (uchylony), 7, 7a–7m (dodane), 8, 8a–8j (dodane), 9, 10, 11, 12, 12a–12c (dodane), 13, 14, 15, 16, 16a (uchylony), 16b–16h (dodane, rozdz. 3a–3b), 17–25 (uchylone, rozdz. 4–5), 26, 26a–26d (dodane), 28, 29 (uchylony), 30, 31, 32, 33, 34, 35, 35a (dodany), 36, 36a–36d (dodane, rozdz. 6a), 37, 39, 40, 40a (dodany), 41, 41a (dodany), 42, 43, 44, 44a–44f (dodane), 45, 45a, 45b, 45c (dodane), 46, 46a, 46b (dodane), 47, 48, 49, 50, 51, 52, 52a–52h (dodane, rozdz. 10a–10c), 53, 53a–53f (dodane), 54, 56, 58, 59, 59a–59c (dodane), 61, 62, 62a (dodany), 64, 65, 65a (dodany), 66, 67a–67l (dodane, rozdz. 12a), 69, 70, 70a (dodany), 71, 72a–72f (dodane, rozdz. 13a), 73, 73a–73c (dodane), 74, 75–76 (uchylone), 76a–76e (dodane), 83, 93, załączniki nr 1–4; 2026/815 od 2026-07-04 — art. 15, 26, 46; 2026/1003 od 2026-10-28 — art. 26; 2026/1206 [OD 2027-01-11: 2026/1206] — zakres: tekst nowelizacji w ELI).
**Akt:** UODO (ustawa o ochronie danych osobowych) — t.j. Dz.U. 2019 poz. 1781 (zm. po t.j.: 2026/252 od 2026-04-03 — art. 104; 2026/548 od 2026-07-23 — art. 34; 2026/1003 od 2026-10-28 — art. 59a (dodany)).
**Moduł wskazuje przepis i jego funkcję (kwalifikator), nie zastępuje brzmienia.** Kwalifikatory sprawdzone z t.j. w ELI 2026-11-14 (W-1: terminy, progi i kwoty porównane z t.j.).
**Stan prawny na dzień:** 2026-11-14 (weryfikacja kwalifikatorów w ELI; zmiany późniejsze sprawdź w ELI).

Status: moduł norm ISO i regulacji UE klasy wzorcowej. Stan metodyczny: 2026-06-07.
ISO 42001 jest normą dobrowolną — weryfikuj aktualność na iso.org lub PKN (pkn.pl).
AI Act (Rozp. UE 2024/1689) jest aktem obowiązkowym — stosowany etapami od 02.2025.
Weryfikuj aktualne wymagania AI Act w eur-lex.europa.eu oraz wytycznych Urzędu ds. AI (AI Office) w Komisji Europejskiej.

## 1. Akty i źródła do weryfikacji

- AI Act — Rozporządzenie (UE) 2024/1689 z 13.06.2024
  [VER: eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:32024R1689]
  Stosowanie etapami:
  → 02.02.2025: zakazy systemów AI o niedopuszczalnym ryzyku (Rozdz. II) i środki wspierające kompetencje AI
    personelu — każdy dostawca i podmiot stosujący (art. 4)
  → 02.08.2025: obowiązki dla GPAI (modeli ogólnego przeznaczenia) + organy nadzorcze
  → 02.08.2026: ogólna data stosowania (pozostałe przepisy)
  → 02.12.2027: systemy wysokiego ryzyka z zał. III; 02.08.2028: z zał. I
  (art. 113 po zmianie rozp. (UE) 2026/1744) ✅ [VER: https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:02024R1689-20260727, 2026-11-27]
- ISO/IEC 42001:2023 — Artificial intelligence. Management system
  [VER: iso.org/standard/81230.html — norma obowiązująca od 18.12.2023]
  Certyfikacja przez jednostki akredytowane przy PCA (pca.gov.pl)
- ISO/IEC 23894:2023 — AI. Guidance on risk management (wytyczne niecertyfikowalne)
- ISO/IEC TR 24368 — AI. Overview of ethical and societal concerns
- Rozporządzenie RODO — Rozp. (UE) 2016/679 (systemy AI przetwarzające dane osobowe)
  [WYMAGA WERYFIKACJI: eur-lex.europa.eu]
- Dyrektywa o odpowiedzialności za AI — projekt COM(2022) 496 WYCOFANY przez KE (C/2025/5423, 6.10.2025), nie powołuj; odpowiedzialność za produkt: dyrektywa (UE) 2024/2853 — tylko produkty wprowadzone do obrotu po 8.12.2026 (art. 2 ust. 1 po sprostowaniu), starsze: dotychczasowe przepisy KC
- Krajowa implementacja — ustawa o systemach sztucznej inteligencji, Dz.U. 2026 poz. 1003: organem nadzoru
  rynku jest Komisja Rozwoju i Bezpieczeństwa Sztucznej Inteligencji (art. 5)

Nie cytuj literalnego brzmienia przepisu ani klauzuli normy bez aktualnego sprawdzenia źródła.
AI Act stosowany etapami — zawsze weryfikuj, które przepisy już obowiązują na dzień sprawy.

## 2. Zakres spraw

- Ocena zgodności z AI Act — klasyfikacja systemu AI wg poziomu ryzyka
- Zakazy systemów AI — weryfikacja czy system podlega zakazowi (od 02.02.2025)
- Systemy AI wysokiego ryzyka (Aneks III AI Act) — obowiązki dostawcy i deployera
- GPAI (General Purpose AI) — obowiązki dostawców modeli ogólnego przeznaczenia (od 08.2025)
- Rejestracja systemów AI wysokiego ryzyka w unijnej bazie danych (EU AI database)
- Budowanie AIMS (AI Management System) wg ISO 42001:2023
- Certyfikacja ISO 42001 — przygotowanie, audyt, nadzory
- Ocena wpływu na prawa podstawowe (Fundamental Rights Impact Assessment — FRIA)
- Ocena zgodności AI z RODO (Data Protection Impact Assessment — DPIA)
- Postępowania nadzorcze dot. naruszenia AI Act
- Odpowiedzialność za szkody wyrządzone przez systemy AI (AI Liability)
- Wdrożenie systemu AI wysokiego ryzyka przez deployers (użytkowników)
- Nadzór ludzki nad systemami AI (human oversight)

## 3. Intake — ustal obowiązkowo

1. Jaki system AI jest przedmiotem sprawy? Opisz funkcję i zastosowanie.
2. Kto jest dostawcą (provider) a kto deployerem (użytkownikiem) systemu AI?
3. Jaka jest klasyfikacja ryzyka: niedopuszczalne / wysokie / ograniczone / minimalne?
4. Czy system jest GPAI (model ogólnego przeznaczenia, np. LLM)?
5. Czy system wchodzi w zakres zakazów AI (art. 5 AI Act) — czy zakaz już obowiązuje?
6. Czy system jest wymieniony w Aneksie III AI Act (systemy wysokiego ryzyka) i czy nie działa wyjątek z art. 6 ust. 3?
7. Jakie dane osobowe przetwarza system — czy wymagane DPIA (RODO)?
8. Czy toczy się lub grozi postępowanie nadzorcze krajowego organu ds. AI / KE?
9. Jaki jest cel: compliance gap analysis / certyfikacja ISO 42001 / obrona w postępowaniu
   / ocena przed wdrożeniem / spór o szkody AI?

## 4. Klasyfikacja ryzyka AI Act

### Poziom 1 — Ryzyko niedopuszczalne (ZAKAZ od 02.02.2025)
```
⛔ ZAKAZANE bezwzględnie:
- Scoring społeczny — także podmiotów prywatnych (lit. c)
- Wnioskowanie o emocjach w miejscu pracy i edukacji (wyjątek: względy medyczne lub bezpieczeństwa, lit. f)
- Kategoryzacja biometryczna w celu wywnioskowania rasy, poglądów politycznych, przynależności związkowej,
  religii, światopoglądu lub seksualności (lit. g; poza etykietowaniem zbiorów i ściganiem przestępstw)
- Przewidywanie przestępczości wyłącznie z profilowania (lit. d); bazy twarzy z nieukierunkowanego
  scrapingu (lit. e); intymne deepfake'i bez zgody i materiały z art. 2 dyr. 2011/93 (lit. ba, bb — 2026/1744; dopiero od 02.12.2026,
  zakres w ust. 1a)
- Manipulacja podprogowa lub techniki eksploatujące podatności
- Biometria zdalna w czasie rzeczywistym w przestrzeni publicznej
  do ścigania przestępstw (lit. h; wyjątki: poszukiwanie ofiar uprowadzeń, handlu ludźmi, wykorzystywania
  seksualnego i osób zaginionych, zagrożenie życia lub zamach, podejrzani o przestępstwa z zał. II zagrożone
  co najmniej 4 latami — za uprzednim zezwoleniem i na podstawie prawa krajowego, ust. 2–5)

✅ [VER] RZĄD 1 2026-12-23, CELEX 02024R1689-20260727, art. 5. Profilowanie reklam dzieci — DSA, nie AI Act
Kara: do 35 mln EUR lub 7% rocznego obrotu globalnego — kwota wyższa, a dla MŚP niższa (art. 99 ust. 3, 6)
```

### Poziom 2 — Wysokie ryzyko (Aneks III — obowiązki od 02.12.2027, art. 113 po zmianie 2026/1744)
```
⚠️ Wyjątek (art. 6 ust. 3): system z zał. III bez znaczącego ryzyka (wąskie zadanie proceduralne, poprawa wyniku
pracy człowieka, wykrywanie wzorców, zadanie przygotowawcze) nie jest systemem wysokiego ryzyka, chyba że
profiluje osoby; ocenę trzeba udokumentować przed wprowadzeniem i system zarejestrować (art. 6 ust. 4)
Sektory wysokiego ryzyka (Aneks III AI Act):
0. Biometria (w Aneksie III jako pkt 1; dalsza numeracja modułu jest skrótowa)
1. Infrastruktura krytyczna
2. Edukacja i kształcenie zawodowe
3. Zatrudnienie, zarządzanie pracownikami, dostęp do samozatrudnienia
4. Dostęp do usług prywatnych i publicznych (scoring kredytowy, ubezpieczenia)
5. Egzekwowanie prawa
6. Zarządzanie migracją, azylem, kontrola graniczna
7. Wymiar sprawiedliwości i procesy demokratyczne
Poza Aneksem III: produkty objęte Aneksem I (np. wyroby medyczne) — art. 6 ust. 1, obowiązki od 02.08.2028

Obowiązki DOSTAWCY (Provider) — art. 16 AI Act:
→ System zarządzania ryzykiem (art. 9)
→ Zarządzanie danymi treningowymi (art. 10)
→ Dokumentacja techniczna (art. 11, Aneks IV)
→ Rejestrowanie zdarzeń (logi) — art. 12
→ Transparentność i informacje dla deployerów (art. 13)
→ Nadzór ludzki (art. 14)
→ Dokładność, solidność, cyberbezpieczeństwo (art. 15)
→ Ocena zgodności przed wprowadzeniem na rynek (art. 43)
→ Rejestracja w EU AI database (art. 49, baza: art. 71; infrastruktura krytyczna — rejestracja krajowa)

Obowiązki DEPLOYERA (Deployer/User) — art. 26 AI Act:
→ Środki techniczne i organizacyjne dla nadzoru ludzkiego
→ Monitorowanie działania systemu; poważny incydent — natychmiast dostawcy, potem importerowi lub dystrybutorowi
  i organowi nadzoru rynku (ust. 5); logi co najmniej 6 miesięcy (ust. 6)
→ FRIA (art. 27) — podmioty prawa publicznego, prywatne świadczące usługi publiczne oraz
  zał. III pkt 5 lit. b i c (scoring kredytowy, ubezpieczenia); wyjątek: infrastruktura krytyczna
→ Informowanie pracowników i osób dotkniętych systemem
```

### Poziom 3 — Ograniczone ryzyko (obowiązki transparentności)
```
Chatboty: obowiązek informowania, że użytkownik rozmawia z AI
Deepfake: oznaczanie treści generowanych przez AI (art. 50, od 02.08.2026; systemy generujące wprowadzone
  wcześniej — art. 50 ust. 2 od 02.12.2026)
Systemy emocji: obowiązek informowania
```

### Poziom 4 — Minimalne ryzyko
```
Brak szczególnych obowiązków AI Act poza kompetencjami AI personelu (art. 4)
(np. filtry antyspamowe, gry AI)
```

## 5. ISO 42001:2023 — Struktura AIMS

```
Kontekst organizacji (kl. 4):
  → Analiza interesariuszy AI
  → Identyfikacja systemów AI w organizacji
  → Zakres AIMS

Przywództwo (kl. 5):
  → Polityka AI — zatwierdzona przez zarząd
  → Role: AI Officer / AI Ethics Board

Planowanie (kl. 6):
  → Ocena ryzyka AI (ISO 23894)
  → Cele AI i plany działania

Wsparcie (kl. 7):
  → Zasoby, kompetencje, szkolenia z AI
  → Świadomość etyki AI

Działania operacyjne (kl. 8):
  → Cykl życia AI: projektowanie, dane treningowe, testowanie, wdrożenie, monitoring
  → Zarządzanie dostawcami AI
  → Zarządzanie incydentami AI

Ocena i doskonalenie (kl. 9–10):
  → Audyty AIMS
  → Działania korygujące
```

## 6. Mapa proceduralna

### Ścieżka — ocena zgodności przed wdrożeniem systemu AI
```
Identyfikacja systemu AI →
→ Klasyfikacja ryzyka (AI Act + czy zakaz?) →
→ [wysokie ryzyko] Ocena zgodności: dokumentacja techniczna + system zarządzania ryzykiem →
→ [GPAI] Weryfikacja obowiązków dla modeli GPAI →
→ DPIA (przetwarzanie danych osobowych z prawdopodobnym wysokim ryzykiem, art. 35 RODO) →
→ FRIA (podmioty z art. 27 ust. 1) →
→ Rejestracja w EU AI database (systemy wysokiego ryzyka) →
→ Wdrożenie + monitoring + logi
```

### Ścieżka — postępowanie nadzorcze za naruszenie AI Act
```
Wszczęcie przez Komisję Rozwoju i Bezpieczeństwa Sztucznej Inteligencji / KE (modele GPAI) →
→ Żądanie informacji i dokumentacji →
→ Prawo do bycia wysłuchanym →
→ Decyzja + sankcja finansowa →
→ Odwołanie: od decyzji polskiej Komisji do Sądu Okręgowego w Warszawie – SOKiK, za jej pośrednictwem
  (art. 65 ust. 2, art. 109 ustawy Dz.U. 2026 poz. 1003); od decyzji KE — skarga do sądu UE
```

### Ścieżka — szkoda wyrządzona przez system AI
```
Szkoda → Identyfikacja dostawcy i deployera →
→ Ocena odpowiedzialności (krajowe prawo deliktowe / odpowiedzialność za produkt — dyr. (UE) 2024/2853) →
→ Roszczenie cywilne →
→ [jeśli dane osobowe] Równoległa ścieżka RODO / UODO
```

## 7. Matryca dowodowa

| Fakt | Dowód | Źródło | Siła | Luka | Ryzyko |
|---|---|---|---|---|---|
| System AI wysokiego ryzyka wdrożony bez oceny zgodności | Brak dokumentacji technicznej (Aneks IV) | Własna kontrola | Wysoka | — | Naruszenie AI Act art. 43 |
| Zakaz AI naruszony | Opis funkcji systemu vs. art. 5 AI Act | Dokumentacja techniczna | Wysoka | Sporna klasyfikacja | Kara do 35 mln EUR |
| Nadzór ludzki wdrożony | Procedura nadzoru + logi interwencji | System AI + dokumentacja | Średnia | Brak logów | Kwestionowanie przez organ |
| DPIA przeprowadzona | Raport DPIA z datą | Compliance / DPO | Wysoka | Brak DPIA dla danych wrażliwych | Naruszenie RODO |
| Certyfikat ISO 42001 | Certyfikat z datą ważności | Jednostka certyfikująca | Wysoka | Brak certyfikatu | Brak dowodu zarządzania |

## 8. Typowe zarzuty i kontrargumenty

| Zarzut | Kontrargument |
|---|---|
| System objęty zakazem AI Act | Weryfikuj: czy zakaz już obowiązuje (02.02.2025; lit. ba i bb od 02.12.2026); czy wyjątek z art. 5 |
| Brak oceny zgodności (Aneks IV) | Wykazać dokumentację techniczną — jeśli brak, natychmiast opracować |
| GPAI bez wymaganych dokumentacji | Od 08.2025: wykazać compliance lub plan naprawczy; model wprowadzony do obrotu przed 02.08.2025 ma czas do 02.08.2027 (art. 111 ust. 3) |
| Brak rejestracji w EU AI database | Pilna rejestracja; wykazać dobrą wiarę i działania naprawcze |
| System AI wyrządził szkodę | Ocena łańcucha odpowiedzialności: dostawca / deployer / użytkownik |

## 9. Strategia

Priorytety:

1. Zawsze zaczynaj od klasyfikacji ryzyka — determinuje cały zakres obowiązków,
2. Zakazy AI (art. 5) obowiązują od 02.02.2025 — wszelkie wdrożenia z tym ryzykiem: natychmiast audytuj,
3. Systemy wysokiego ryzyka: pełne obowiązki od 02.12.2027 (zał. III) i 02.08.2028 (zał. I) — przygotuj się wcześniej;
   system wprowadzony przed tą datą podlega im tylko po istotnej zmianie projektu, a przeznaczony dla organów
   publicznych — do 02.08.2030 (art. 111 ust. 2),
4. GPAI (LLM, modele fundamentalne): obowiązki od 08.2025 — monitruj wytyczne EU AI Office,
5. Dla deployerów: FRIA i monitoring są tak samo ważne jak obowiązki dostawcy,
6. ISO 42001 jako rama zarządcza — uzupełnia AI Act, nie zastępuje go,
7. Sprawdź kumulację: AI Act + RODO + ewentualnie DORA (sektor finansowy) + KSC.

## 10. Orzecznictwo i praktyka nadzorcza

AI Act stosowany od 02.2025 — orzecznictwo sądowe w toku kształtowania się.
Szukaj w:
- Wytycznych EU AI Office (ai-office.ec.europa.eu),
- Stanowiskach Europejskiej Rady ds. Sztucznej Inteligencji (art. 65 AI Act),
- Decyzjach krajowych organów ds. AI (Polska — Komisja Rozwoju i Bezpieczeństwa Sztucznej Inteligencji),
- Opiniach UODO dot. AI i RODO,
- TSUE — przy sporach o stosowanie rozporządzenia UE.

**NIGDY nie cytuj sygnatur bez uprzedniej weryfikacji w oficjalnej bazie.**

## 11. Ryzyka

| Ryzyko | Opis | Mitygacja |
|---|---|---|
| System AI zakwalifikowany jako zakazany | Natychmiastowe zaprzestanie + sankcja do 35 mln EUR | Audyt klasyfikacji PRZED wdrożeniem |
| Brak oceny zgodności systemu wysokiego ryzyka | Naruszenie AI Act; blokada rynkowa | Gap analysis + plan naprawczy |
| GPAI bez wymagań od 08.2025 | Naruszenie AI Act; kara KE do 15 mln EUR lub 3% obrotu (art. 101, stosowany od 02.08.2026) | Monitorować wytyczne EU AI Office |
| Biometryczne naruszenie zakazu | Najsurowsza kategoria kar | Sprawdź art. 5 ust. 1 lit. g–h przed wdrożeniem |
| Brak DPIA dla systemu AI przetwarzającego dane os. | Naruszenie RODO | DPIA jako element standardowej oceny AI |
| Odpowiedzialność za szkody AI niejasna | Łańcuch: dostawca → deployer → użytkownik | Klauzule umowne regulujące odpowiedzialność |

## 12. Quality gate

Przed odpowiedzią lub dokumentem stosuj:
- `shared/HYBRID-VALIDATION.md`
- `shared/TEMPORAL-LAW-CHECK.md` — AI Act stosowany etapami; daty obowiązywania krytyczne
- `shared/RISK-ASSESSMENT.md`
- `prawo-polskie-v2/krajowe/shared/FORMAL-CHECK.md` jeśli sporządzane pismo lub raport compliance

## Weryfikacja online

```
web_search: "AI Act Rozp. UE 2024/1689 daty stosowania zakazy wysokie ryzyko GPAI 2025 2026"
web_search: "AI Act systemy wysokiego ryzyka Aneks III obowiązki dostawca deployer"
web_search: "EU AI Office wytyczne GPAI obowiązki 2025"
web_search: "ISO 42001 2023 AI management system certyfikacja Polska PCA"
web_search: "AI Act organ nadzorczy Polska wyznaczenie 2025"
web_search: "AI Act zakazy systemy AI art. 5 social scoring biometria 2025"
web_search: "AI Act odpowiedzialność za AI szkody dyrektywa UE stan legislacyjny 2025 2026"
```
