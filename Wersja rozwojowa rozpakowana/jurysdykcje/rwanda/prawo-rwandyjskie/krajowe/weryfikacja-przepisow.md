# Rwanda — weryfikacja przepisów i orzeczeń (kanon)

> Stan: 2026-12-23. Ta kolejność obowiązuje we wszystkich modułach RW-01…RW-16. Bez odczytu w tej samej odpowiedzi nie podawaj
> numeru artykułu, brzmienia, terminu, kwoty, kary ani sygnatury.

## Źródła

| Rząd | Źródło | Do czego |
|---|---|---|
| 1 | Portal urzędowy `https://www.amategeko.gov.rw` (Official Gazette, trzy języki) | ustawy, rozporządzenia, umowy międzynarodowe |
| 2A | ten sam portal, zakładki Judgments i Law Reports; `https://www.judiciary.gov.rw`, `https://www.eacj.org` | orzeczenia |
| 1 | `https://www.minijust.gov.rw` | pliki numerów Official Gazette |
| 2A | strona organu, który wydał akt (np. RRA, BNR, RPPA, RURA) | regulacje i formularze organu, gdy portal ich nie ma |
| 1 | `https://www.eac.int` (EAC Gazette) | prawo Wspólnoty Wschodnioafrykańskiej; programom odmawia, tekst z kopii RRA (2A) |
| 2B, 3 | prywatne bazy i opracowania kancelarii | tylko wskazówka, czego szukać; nie podstawa powołania |

RwandaLII: tylko pojedynczy dokument na żądanie użytkownika, przez okno źródła (`portale.md`). To baza spoza urzędu: przepis potwierdź na portalu.

Pełne reguły rzędów i kolejność E-1…E-5: `view prawo-rwandyjskie/krajowe/hierarchia-zrodel.md`.

## Odczyt aktu

1. **Aplikacja:** narzędzie `read_national_legislation` z adresem aktu z tabeli „Akty” modułu i numerem artykułu.
2. **Czat bez aplikacji:** otwórz `https://www.amategeko.gov.rw/view/doc/<dokument>/<plik>`; gdy strona nie oddaje tekstu, poproś
   użytkownika o wklejenie artykułu z tego adresu i oznacz odpowiedź jako niezweryfikowaną do czasu wklejenia.
3. **Akt spoza modułu:** `rw-XX-…/MAPA-AKTOW.md`, potem `prawo-rwandyjskie/INDEKS-AKTOW.md`, na końcu wyszukiwarka portalu
   (tytuł po angielsku, w cudzysłowie).
4. Czytaj cały artykuł, nie wynik wyszukiwania; sprawdź artykuł z definicjami i przepisy końcowe.

## Czy przepis obowiązuje

Portal nie prowadzi tekstów jednolitych: pokazuje ustawę w brzmieniu z dnia ogłoszenia, a zmiany są osobnymi aktami.

1. Sprawdź kolumnę „Status i zmiany” w module oraz ustawy zmieniające wymienione w tabeli.
2. Wyszukaj w portalu tytuł ustawy ze słowami „amending” i „repealing” — moduł mógł powstać przed nowszą zmianą.
3. Zakładka obowiązujących aktów zawiera czasem ustawę uchyloną przez późniejszą. O uchyleniu rozstrzyga przepis uchylający nowej
   ustawy, nie etykieta portalu.
4. Ustal datę wejścia w życie i przepisy przejściowe: `view prawo-rwandyjskie/krajowe/stan-prawny.md`.

## Język

Trzy wersje językowe ogłasza się razem. Przy rozbieżności rozstrzyga język, w którym ustawę uchwalono:
`view prawo-rwandyjskie/krajowe/hierarchia-zrodel.md`. Przepis, od którego zależy wynik sprawy, porównaj w dwóch wersjach;
błąd składu w kolumnie angielskiej (zły numer, ucięte zdanie) wyjaśnij wersją kinyarwanda albo francuską.

## Orzeczenia

1. Sygnatura, sąd, data i teza tylko z odczytanego tekstu orzeczenia: `view rw-16-pisma-dowody-orzecznictwo/modules/mod-orzecznictwo-rlr.md`.
2. Nie podawaj nazwisk osób fizycznych, gdy wystarcza sygnatura.
3. „Ugruntowana linia” wymaga co najmniej dwóch odczytanych orzeczeń i sprawdzenia, czy późniejsze ich nie zmieniło.

## Zapis wyniku

- Odczytano: podaj akt, artykuł, adres i datę odczytu.
- Nie odczytano: „niezweryfikowane” i nazwa źródła, które nie odpowiedziało. Nie podawaj brzmienia z pamięci.

## Sekcje wywoływane przez narzędzia

Nazwy sekcji są stałe we wszystkich krajach, bo wskazują je narzędzia. „NIE DOTYCZY” oznacza, że instytucji nie ma: napisz to i nie szukaj polskiego przepisu.

### ZASADA ABSOLUTNA

Bez odczytu w tej samej odpowiedzi nie ma numeru artykułu, kwoty, terminu ani cytatu.

### KROK 1 — odczyt aktu

Sekcja „Odczyt aktu” wyżej. API ELI i ISAP: NIE DOTYCZY.

### KROK 2B — WERYFIKACJA PRZEDMIOTU AKTU

Tytuł w pliku musi odpowiadać sprawie; sam numer dokumentu portalu nie wystarcza.

### KROK 2C — SPRAWDZENIE AKTUALNOŚCI

Sekcja „Czy przepis obowiązuje” wyżej. Tekst jednolity: NIE DOTYCZY; złóż brzmienie z ustawy i jej zmian.

### KROK 5A — zapis śladu

Akt, artykuł, adres, data odczytu, wersja językowa.

### KROK 5B — status sporny

Orzeczenie o niekonstytucyjności: `orzecznictwo.md`, „KROK 5B”.

### BRAMKA ANTY-FASADOWA

Nie pisz „zweryfikowano”, gdy narzędzie nie zwróciło tekstu. Podaj, co odpowiedziało, a co nie.

### KOTWICA URZĘDOWA

Gdy treści nie da się pobrać, podaj urzędowy adres aktu z modułu i oznacz przepis jako niezweryfikowany.

### KROK G — blokada

Brak odczytu przepisu, od którego zależy wynik: nie wydawaj gotowego pisma; opisz brak i poproś o tekst.

### KROK DODATKOWY — WERYFIKACJA ROLI CYTOWANEGO FRAGMENTU

`orzecznictwo.md`, sekcja o tej samej nazwie.

### §8 — cytaty z dokumentów sprawy

Cytat z dokumentu strony porównuje się z dokumentem, nie z portalem.
