# OCR: PaddleOCR 3.8.0, OpenVINO i karty na trudnych stronach

Data: 2026-12-30. Aplikacja: `lex-machina-aplikacja`, 0.2.136 (`d674ac505`), modele PP-OCRv6_medium. Pomiar w GitHub Actions.

## Wnioski

1. **OpenVINO czyta dokładnie to samo co Paddle, 1,8–2 razy szybciej** na tym samym procesorze.
2. **Jakość nie zależy od silnika**: Paddle, OpenVINO, DirectML i CoreML dały na każdej stronie te same trafienia.
3. **Słabe miejsca są wspólne dla wszystkich silników**: tekst pod niebieską pieczęcią (86% słów) i blada kserokopia (87%).
4. **Słownik jest potrzebny**: bez niego polskie słowa spadają z 91,7% do 89,1%.

## Jakość: 7 zmyślonych stron ze znanym tekstem

| Strona | Słowa | Słowa z polskimi znakami | Liczby |
|---|---:|---:|---:|
| Niebieska pieczęć na tekście | 113/132 | 34/42 | 14/18 |
| Tabela faktury | 91/96 | 16/18 | 45/47 |
| Blada kserokopia z kropkami | 110/126 | 37/41 | 13/16 |
| Skos 2,5 stopnia | 121/126 | 37/41 | 16/16 |
| Drobny druk | 144/144 | 47/47 | 17/17 |
| Zdjęcie telefonem | 124/126 | 40/41 | 16/16 |
| Pusta strona | nic nie dopisano | | |
| **Razem** | **93,7%** | **91,7%** | **93,1%** |

Na pieczęci i kserokopii giną też kwoty i daty, więc takie strony trzeba sprawdzić z obrazem.

## Szybkość (sekundy na stronę)

| Maszyna | Silnik | Trudne strony | Strony wzorcowe aplikacji |
|---|---|---:|---:|
| Windows A, 4 wątki | Paddle | 7,1 | 19,7–26,8 |
| Windows A, 4 wątki | **OpenVINO** | **3,9** | **10,8–13,8** |
| Windows B, 4 wątki | Paddle | 38,2 | 109–127 |
| Windows B, 4 wątki | DirectML | 55,3 | 154–157 |
| macOS, 3 wątki | Paddle | 47,3 | 101–113 |
| macOS, 3 wątki | **CoreML** | **14,6** | **57–68** |

Porównywać można tylko wiersze tej samej maszyny. Maszyny Windows w GitHubie nie mają karty graficznej, więc wynik DirectML potwierdza zgodność tekstu, a nie szybkość karty.

## PaddleOCR 3.7.0 a 3.8.0

Tekst bez zmian, czas podobny. PaddlePaddle zostaje w wersji 3.2.2, bo 3.3.1 nie działa z przyspieszeniem oneDNN.

## Powtórzenie

W repozytorium aplikacji: `python app/ocr/ocr_quality.py openvino`. Strony: `app/ocr/fixtures/ocr-trudne.pdf`, wzorzec: `ocr-trudne.json`. Progi w CI: słowa 92%, polskie 88%, liczby 91%, silnik najwyżej 1,5 pkt proc. gorszy od Paddle.

Ograniczenia: strony są generowane, jedna seria, bez pisma ręcznego.
