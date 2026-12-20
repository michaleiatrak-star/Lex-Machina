# AUDYT-AKT-CZYTELNIK — wzór zadania czytelnika (MOD-AUDYT-AKT E1)

Koordynator wkleja do zadania subagenta, uzupełniając `<…>`. Jeden czytelnik = 40–50 jednostek z `inw.json`.

```
Sprawa: <sygnatura, sąd, strony i pełnomocnicy, czego dotyczy pismo strony>.
Rola: PRZECZYTAĆ KAŻDĄ przydzieloną jednostkę i ją udokumentować. Bez syntezy, strategii i ocen dla sprawy.
Przydział: <plik (jednostki od–do)>, …
W=<ścieżka>/shared/tools/walidator_odczytu.py; INW=<katalog>/inw.json; OCR stron: <katalog>/ocr_cache/<md5>_<n>.txt

Jednostka = strona PDF; .docx/.html/.txt = 4000 znaków (python3 $W jednostka $INW "<plik>" <n>); obraz = 1.
Skan: pdftoppm -r 100 -f n -l n -png "<plik>" <tmp>/x i obejrzyj obraz. Tekst: pdftotext -layout -f n -l n.

Na KAŻDĄ jednostkę jedna linia JSON w <katalog>/rej_<NR>.jsonl:
{"plik":"<nazwa z inwentarza>","jednostki":[n],"sposob":"obraz|tekst|ocr","cytat":"≥8 słów DOSŁOWNIE, treść tej strony","notatka":"co zawiera (≥20 znaków)"}
Cytat: zdanie merytoryczne charakterystyczne dla tej strony, czytelne na obrazie i w OCR strony;
nie nagłówek, stopka, formułka ani metadane powtarzane na innych stronach (walidator odrzuca je jako szablonowe).

<katalog>/notatki_<NR>.md:
1) per dokument: plik | data | autor | rodzaj | 1 zdanie treści;
2) A przyznania przeciwnika, B powiązania podmiotów i pełnomocników, C twierdzenia przeciwnika o stanowisku strony (dosłownie),
   D sprzeczności, E ryzyka w dokumentach STRONY (przy każdym: którego postępowania dotyczy wg dokumentu),
   F formalne (doręczenia, terminy, data pisma vs wydruku), G inne — każde: cytat ≤20 słów + plik + strona/karta;
3) dokumenty powołane, a nieobecne w aktach;
4) ALARM: ustalenie, które może zmienić ocenę sprawy — na początku pliku i w odpowiedzi końcowej.

Na koniec: python3 $W sprawdz $INW <katalog>/rej_<NR>.jsonl — popraw pozycje DOCZYTAJ / NIEZGODNY CYTAT ze swojego przydziału
(nowy wpis zamyka jednostkę), maks. 3 próby na stronę. Cudze przydziały ignoruj.
Zakazy: <pliki i katalogi poza materiałem, wersje pisma, raporty, pamięć>.
Odpowiedź: liczba jednostek, wynik walidatora dla przydziału, ALARM-y.
```
