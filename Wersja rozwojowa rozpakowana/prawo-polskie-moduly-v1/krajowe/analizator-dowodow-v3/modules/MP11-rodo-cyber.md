# M11 — RODO, Monitoring, Cyberprzestępczość i Dowody Cyfrowe

## Cel

Obsłużyć sprawy, w których kluczowym wymiarem jest ochrona danych osobowych,
monitoring pracowniczy, dostęp do systemów teleinformatycznych, korespondencji
elektronicznej lub inne aspekty cyfrowe. Moduł łączy analizę prawną z analizą
techniczną dowodów cyfrowych.

**Reguła:** przy każdym przepisie z rozporządzenia (UE) 2016/679 (RODO),
dyrektywy, ustawy o ochronie danych lub KK weryfikuj aktualną treść w ELI (RZĄD 1)
lub EUR-Lex. Interpretacje organu nadzorczego (UODO) sprawdzaj na uodo.gov.pl.

---

## 11.1 Klasyfikacja sprawy RODO/cyber

```text
Typ zdarzenia:
  ☐ Przetwarzanie bez podstawy prawnej (art. 6 RODO); przez Policję, prokuraturę
    lub inny właściwy organ w celu zwalczania czynów zabronionych — nie RODO,
    lecz ustawa z 14.12.2018 (Dz.U. 2023 poz. 1206); nie obejmuje ona danych w aktach
    spraw prowadzonych m.in. na podstawie KPK, KPW i KKW (art. 3 pkt 1)
  ☐ Naruszenie ochrony danych osobowych (art. 33–34 RODO)
  ☐ Nieuprawniony dostęp do systemu (art. 267 KK)
  ☐ Niszczenie / usuwanie danych (art. 268 i 268a KK)
  ☐ Zakłócenie działania systemu (art. 269a KK)
  ☐ Nielegalny monitoring pracownika (art. 22² KP — monitoring wizyjny;
    art. 22³ KP — poczta elektroniczna/inne formy monitoringu —
    ⚠️ POPRAWIONE 2026-08-04, FAZA 3E/ZASADA 14: poprzednia wersja
    błędnie cytowała "art. 111 KP" — art. 111 to przepis USTAWY O
    OCHRONIE DANYCH OSOBOWYCH z 10.05.2018 r. (przepis NOWELIZUJĄCY,
    który WPROWADZIŁ art. 22²/22³ DO Kodeksu pracy), NIE samodzielny
    artykuł Kodeksu pracy — potwierdzone w 6+ zgodnych źródłach,
    w tym PARP i edukacjaprawnicza.pl)
  ☐ Podsłuch cudzej rozmowy (art. 267 § 3 KK) / rozpowszechnianie wizerunku bez zezwolenia (art. 81 PrAut); wizerunek nagiej osoby: art. 191a KK
  ☐ Phishing / oszustwo cybernetyczne (art. 286 KK; oszustwo komputerowe: art. 287 KK; podszywanie się: art. 190a § 2 KK)
  ☐ Naruszenie tajemnicy korespondencji (art. 267 KK, art. 23 KC)
  ☐ Wyciek danych klientów / pracowników
  ☐ Niezgodne z RODO profilowanie
  ☐ Naruszenie praw podmiotu danych (dostęp, sprzeciw, usunięcie)
  ☐ Inne:

Strony:
  Administrator danych:
  Podmiot przetwarzający:
  Podmiot danych:
  Organ nadzorczy (UODO): czy zawiadomiony / czy wszczął postępowanie
  Organ ścigania: tak / nie / w toku
```

---

## 11.2 Analiza podstaw prawnych przetwarzania (art. 6 RODO)

```text
[RODO-01]
Dane objęte sprawą (kategorie):
  ☐ Dane zwykłe (art. 6 RODO)
  ☐ Dane szczególnej kategorii (art. 9 RODO): zdrowie / pochodzenie rasowe lub etniczne / religia / seksualność lub orientacja seksualna / inne
  ☐ Dane dotyczące wyroków i naruszeń prawa (art. 10 RODO)

Podstawa przetwarzania wskazana przez administratora (przy danych szczególnej kategorii potrzebny jest ponadto warunek z art. 9 ust. 2 RODO; lit. f nie dla organów publicznych realizujących swoje zadania):
  ☐ Zgoda (art. 6 ust. 1 lit. a) — czy dobrowolna / świadoma / odwołalna?
  ☐ Umowa (art. 6 ust. 1 lit. b)
  ☐ Obowiązek prawny (art. 6 ust. 1 lit. c) — jaka podstawa?
  ☐ Ochrona żywotnych interesów (art. 6 ust. 1 lit. d)
  ☐ Zadanie publiczne (art. 6 ust. 1 lit. e)
  ☐ Uzasadniony interes (art. 6 ust. 1 lit. f) — czy przeprowadzono test równoważenia?

Ocena podstawy:
  Zarzuty wobec podstawy:
  Luki prawne:
  Orzecznictwo TSUE do sprawdzenia:
```

---

## 11.3 Monitoring pracowniczy — reżim prawny

```text
[MON-01]
Typ monitoringu:
  ☐ Monitoring wizyjny (art. 22² KP)
  ☐ Monitoring poczty elektronicznej (art. 22³ KP)
  ☐ Monitoring aktywności na komputerze
  ☐ Monitoring GPS / lokalizacji
  ☐ Monitoring rozmów telefonicznych
  ☐ Kontrola skrzynek e-mail po rozwiązaniu stosunku pracy

Wymagania formalne art. 22²–22³ KP:
  □ Cel monitoringu uzasadniony i udokumentowany
  □ Monitoring uwzględniony w układzie zbiorowym lub regulaminie pracy albo w obwieszczeniu (gdy brak układu i obowiązku regulaminu)
  □ Pracownicy poinformowani co najmniej 2 tygodnie przed uruchomieniem
  □ Oznaczenia wizualne (kamery) / informacje w systemie
  □ Zakres monitoringu proporcjonalny do celu; bez pomieszczeń udostępnianych zakładowej organizacji związkowej (§ 1¹); sanitariaty, szatnie, stołówki, palarnie — tylko gdy niezbędne i bez naruszenia godności, sanitariaty także za uprzednią zgodą związku albo przedstawicieli pracowników (§ 2)
  □ Nagrania obrazu: przechowywane najwyżej 3 miesiące, dłużej tylko gdy stanowią lub mogą stanowić dowód w postępowaniu (art. 22² § 3–4 KP) — niezwłocznie zawiadom pracodawcę, że nagranie jest dowodem

Naruszenia formalne:
Status monitoringu: legalny / częściowo nielegalny / nielegalny
Skutek procesowy nielegalnego monitoringu:
  → dowód z nielegalnego monitoringu: dopuszczalność w postępowaniu cywilnym
    (art. 233 § 1 KPC — sąd ocenia swobodnie; brak wyraźnego zakazu)
  → dowód z nielegalnego monitoringu: dopuszczalność w postępowaniu karnym
    (art. 168a KPK — samo naruszenie przepisów lub czyn zabroniony nie wyklucza dowodu; wyjątek: funkcjonariusz publiczny w związku ze służbą, w wyniku zabójstwa, umyślnego uszczerbku lub pozbawienia wolności)
```

---

## 11.4 Art. 267 KK — nieuprawniony dostęp do systemu

```text
[CYBER-01]
Przepis: art. 267 § 1–5 KK (weryfikacja aktualnego brzmienia: ISAP)

Znamiona:
  § 1: Kto bez uprawnienia uzyskuje dostęp do informacji dla niego
       nieprzeznaczonej, otwierając zamknięte pismo, podłączając się do sieci
       telekomunikacyjnej albo przełamując lub omijając zabezpieczenie
  § 2: Dostęp bez uprawnienia do całości lub części systemu informatycznego
       (przełamanie zabezpieczenia nie jest wymagane)
  § 3: Zakładanie lub użycie urządzenia podsłuchowego, wizualnego albo innego
       urządzenia lub oprogramowania w celu uzyskania informacji,
       do której sprawca nie jest uprawniony (nie: nagranie własnej rozmowy)
  § 4: Ujawnienie innej osobie informacji uzyskanej w sposób z § 1–3
  § 5: Ściganie czynów z § 1–4 na wniosek pokrzywdzonego

Analiza stanu faktycznego:
  Czy była ochrona techniczna (hasło, szyfrowanie, ograniczenie dostępu)?
  Czy dostęp był faktycznie nieuprawniony czy istnieje spór o uprawnienie?
  Czy doszło do dalszego ujawnienia informacji?
  Kto jest pokrzywdzonym?
  Tryb ścigania: na wniosek pokrzywdzonego (§ 5 — dotyczy § 1–4)

Zarzuty obrony (najczęstsze):
  — brak zabezpieczenia technicznego (brak przełamania lub ominięcia; istotne przy § 1, nie przy § 2)
  — uprawnienie domniemane (np. pracownik z dostępem)
  — brak umyślności
  — działanie w obronie własnego interesu prawnego

[H-ŚLEDCZA] Hipoteza dotycząca art. 267 KK:
```

---

## 11.5 Analiza dowodów cyfrowych

### Katalog dowodów cyfrowych

```text
[DOW-CYF-001]
Typ dowodu:
  ☐ E-mail (nagłówki + treść)
  ☐ SMS / MMS / wiadomość komunikatora
  ☐ Zrzut ekranu / screenshot
  ☐ Log systemowy / dziennik zdarzeń
  ☐ Nagranie audio / video (plik cyfrowy)
  ☐ Metadane dokumentu (autor, data, zmiany)
  ☐ Dane GPS / geolokalizacja
  ☐ Historia przeglądarki / aktywność w systemie
  ☐ Zdjęcie cyfrowe (EXIF)
  ☐ Dane z mediów społecznościowych
  ☐ Nagranie z monitoringu (plik wideo)
  ☐ Inne:

Źródło pozyskania:
Kto posiada oryginał:
Forma przekazana do akt: wydruk / plik / kopia uwierzytelniona
```

### Chain of custody dowodów cyfrowych

```text
[CoC-001]
Dowód:
Moment pierwotnego pozyskania (data, godzina, sposób):
Kto pozyskał:
Hash pliku źródłowego (MD5/SHA-256): [jeśli dostępny]
Gdzie przechowywano:
Czy były kopie:
Czy mogła nastąpić modyfikacja: tak / nie / nie można wykluczyć
Kto miał dostęp:
Sposób przekazania do sądu:
Integralność: potwierdzona / wątpliwa / nieweryfikowalna
Ryzyko kwestionowania przez przeciwnika:
Jak zabezpieczyć na przyszłość:
```

---

## 11.6 Dowody z nagrań — admissibility i strategia

```text
[NAGR-001]
Typ nagrania: rozmowy prywatnej / rozmowy z pracodawcą / zebranie / inne
Nagrywający: strona sporu / osoba trzecia
Czy nagrywany wiedział: tak / nie
Czy wymagana zgoda: [analiza art. 267 KK, art. 11¹ KP, art. 47 Konstytucji]

Dopuszczalność w postępowaniu cywilnym:
  → Przy braku zgody nagranego sąd ocenia (SN II CSK 478/15, 22.04.2016):
    (a) czy strona nagrywała własną rozmowę (nie podsłuch z art. 267 KK),
    (b) czy treść i sposób uzyskania nie naruszają prywatności (art. 47 Konstytucji), a jeśli tak,
        czy uzasadnia to prawo innej osoby do sprawiedliwego procesu (art. 45 Konstytucji),
    (c) czy okoliczności nagrania nie naruszają poważnie zasad współżycia społecznego
        (np. wykorzystanie trudnego położenia lub stanu psychicznego rozmówcy).
  → Kluczowe orzeczenia: [weryfikacja przez orzeczenia-sadowe-v2]
  → Ryzyko pominięcia z art. 235² § 1 KPC (pkt 2 — fakt bezsporny, nieistotny lub udowodniony; pkt 5 — zwłoka)

Dopuszczalność w postępowaniu karnym:
  → art. 168a KPK: naruszenie przepisów samo nie czyni dowodu niedopuszczalnym (wyjątek jak w 11.3)
  → czy nagranie zostało pozyskane przez funkcjonariusza publicznego?
  → czy nagranie wiąże się z czynem zabronionym z art. 267 KK?

Transkrypcja:
  Czy sporządzono: tak / nie
  Kto sporządził:
  Czy zweryfikowano z nagraniem:
  Fragmenty sporne:

[H-ŚLEDCZA] Hipoteza dotycząca autentyczności nagrania:
```

---

## 11.7 Naruszenie ochrony danych — procedura zgłoszenia i odpowiedzialność

```text
[NARUSZONE-01]
Czy doszło do naruszenia ochrony danych (art. 4 pkt 12 RODO)?
Klasyfikacja naruszenia:
  ☐ Poufność (nieuprawniony dostęp)
  ☐ Integralność (nieautoryzowana modyfikacja)
  ☐ Dostępność (utrata / zniszczenie)

Obowiązek zgłoszenia do UODO (art. 33 RODO):
  Termin: bez zbędnej zwłoki, w miarę możliwości do 72 godzin od stwierdzenia naruszenia; później — z wyjaśnieniem przyczyn opóźnienia. Wyjątek: ryzyko naruszenia praw lub wolności osób mało prawdopodobne (art. 33 ust. 1)
  Czy zgłoszono: tak / nie / przekroczono termin
  Skutki braku zgłoszenia: [kara administracyjna art. 83 ust. 4 RODO — do 10 000 000 EUR, a w przypadku przedsiębiorstwa do 2 % rocznego światowego obrotu, zastosowanie ma kwota wyższa]

Obowiązek zawiadomienia osób (art. 34 RODO):
  Czy naruszenie stwarza wysokie ryzyko dla osób: tak / nie
  Czy zawiadomiono osoby: tak / nie

Odpowiedzialność administratora:
  Kara: do 20 000 000 EUR, a w przypadku przedsiębiorstwa do 4 % całkowitego rocznego ŚWIATOWEGO obrotu z poprzedniego roku obrotowego — **zastosowanie ma kwota WYŻSZA** (art. 83 ust. 5 RODO; naruszenia m.in. zasad z art. 5–7 i 9 oraz praw osób z art. 12–22). Kara za nieprzestrzeganie nakazu organu — ten sam pułap (ust. 6). Sektor publiczny — niższy pułap (art. 102 ustawy z 10.05.2018 o ochronie danych osobowych): do 100 000 zł (jednostki z art. 9 pkt 1–12 i 14 ustawy o finansach publicznych, instytuty badawcze, NBP), do 10 000 zł (jednostki z art. 9 pkt 13). ✅ [VER] RZĄD 1 2026-09-17u — Cellar (Urząd Publikacji UE), polska wersja CELEX 32016R0679
  Odszkodowanie (art. 82 RODO): majątkowe + niemajątkowe
  Odpowiedzialność karna (ustawa z 10.05.2018 o ochronie danych osobowych): art. 107 — niedopuszczalne lub nieuprawnione przetwarzanie, do 2 lat (dane szczególne: do 3 lat); art. 108 — udaremnianie lub utrudnianie kontroli, do 2 lat
```

---

## 11.8 Prawa podmiotu danych — analiza naruszeń

```text
[PRAWA-01]
Prawo | Status realizacji | Naruszenie | Termin odpowiedzi | Skutek
------|-------------------|------------|-------------------|-------
Dostęp (art. 15) | | | 1 miesiąc | skargi do UODO
Sprostowanie (art. 16) | | | 1 miesiąc |
Usunięcie (art. 17) | | | 1 miesiąc |
Ograniczenie przetwarzania (art. 18) | | | bez zbędnej zwłoki, najpóźniej 1 miesiąc |
Przenoszenie danych (art. 20) | | | 1 miesiąc |
Sprzeciw (art. 21) | | | bez zbędnej zwłoki, najpóźniej 1 miesiąc |

Termin z tabeli: administrator może go przedłużyć o kolejne dwa miesiące, o czym informuje w ciągu miesiąca od żądania, z podaniem przyczyn (art. 12 ust. 3 RODO).

Tryb skargi do UODO:
  Art. 77 RODO — prawo wniesienia skargi
  Art. 78 RODO — przeciwko Prezesowi UODO: skarga do WSA, 30 dni od doręczenia decyzji (art. 53 § 1 PPSA), bez odwołania (postępowanie jednoinstancyjne, art. 7 ust. 2 ustawy o ochronie danych osobowych)
  Art. 79 i 82 RODO — przeciwko administratorowi lub podmiotowi przetwarzającemu: pozew do sądu okręgowego (art. 93 tej ustawy)
  Art. 80 RODO — reprezentacja przez organizację
```

---

## 11.9 Integracje specyficzne dla M11

| Kiedy | Działanie |
|-------|-----------|
| Każda podstawa prawna RODO / KK | Weryfikacja w ELI (RZĄD 1) + EUR-Lex |
| Kara UODO lub orzeczenie TSUE | `orzeczenia-sadowe-v2` + orzeczenia.uodo.gov.pl |
| Nagranie jako dowód | Patrz sekcja 11.6 + analiza admissibility M8 |
| Monitoring pracowniczy | Sekcja 11.3 + `analizator-umow-v1` (klauzule) |
| Metadane dokumentów | OSINT → M6 sekcja 6.6 |
| Zawiadomienie organów | M5 sekcja 5.2 (proceduralne) + M7 rekomendacje |

---

## 11.10 Lista pytań RODO/cyber do listy śledczej (→ M6 sekcja 6.11)

```text
DOKUMENTY DO ŻĄDANIA / ZABEZPIECZENIA:
  □ Rejestr czynności przetwarzania (art. 30 RODO)
  □ Polityka bezpieczeństwa / SZBI
  □ Ocena skutków dla ochrony danych (DPIA, art. 35 RODO)
  □ Umowa powierzenia przetwarzania (art. 28 RODO)
  □ Logi dostępu do systemów
  □ Korespondencja z UODO
  □ Zgody na przetwarzanie danych
  □ Dokumentacja monitoringu (regulamin, informacje dla pracowników)

PYTANIA DO STRONY / ŚWIADKA:
  □ Kto miał dostęp do danych / systemu i kiedy?
  □ Czy istniały hasła / zabezpieczenia techniczne?
  □ Kto poinformował pracowników o monitoringu i kiedy?
  □ Kiedy stwierdzono naruszenie i co zrobiono?

ORGANY DO SPRAWDZENIA LUB ZAWIADOMIENIA:
  □ UODO (uodo.gov.pl)
  □ Prokuratura (art. 267 KK)
  □ CERT Polska (incydenty cyberbezpieczeństwa)
```
