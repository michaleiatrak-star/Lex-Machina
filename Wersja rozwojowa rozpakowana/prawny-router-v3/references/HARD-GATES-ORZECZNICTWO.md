# HARD GATE ORZECZNICZY — SN / NSA / TK / ETPCZ / TSUE

## Cel
Wykluczyć fikcyjne sygnatury i niezweryfikowane tezy.

## Procedura obowiązkowa

1. Ustal, czy orzecznictwo jest potrzebne.
2. Wyszukaj orzeczenia w publicznych źródłach:
   - SN: baza SN (SAOS tylko dla orzeczeń do 2016) / portale sądowe,
   - NSA: CBOSA,
   - TK: trybunal.gov.pl,
   - ETPCz: HUDOC,
   - TSUE: CURIA.
3. Zweryfikuj:
   - sygnaturę,
   - datę,
   - sąd/skład,
   - stan faktyczny,
   - tezę,
   - fragment uzasadnienia.
4. Ustal funkcję orzeczenia:
   - ratio decidendi,
   - obiter dicta,
   - przykład pomocniczy,
   - rozbieżność linii.
5. Dopiero wtedy wolno użyć orzeczenia.

## Standard potwierdzenia istnienia (od routera 3.54)

Orzeczenie **istnieje** dopiero wtedy, gdy sygnatura, sąd i data pochodzą
z **jednego i tego samego rekordu** w źródle RZĘDU 1/2A (portal sądu, karta SN
na sn.pl, CBOSA, UZP) lub z odczytanego pełnego tekstu; SAOS (RZĄD 3) tylko zastępczo
przy awarii bazy urzędowej. Nie wystarcza:

- zbieżność samej daty albo samej sygnatury w wynikach wyszukiwarki,
- skojarzenie sygnatury z jednego wyniku z datą z innego wyniku,
- trafienie w katalogu haseł (np. teza „skatalogowana” w LEX) bez odczytu
  uzasadnienia — to potwierdza istnienie, nie treść.

Statusy (wyłącznie te):
- `✅ ISTNIEJE + TREŚĆ` — rekord i odczytany fragment uzasadnienia;
- `🟧 ISTNIEJE, TREŚĆ NIEODCZYTANA` — rekord bez tekstu; zakaz przypisywania
  tezy i stanu faktycznego;
- `⚠️ NIEPOTWIERDZONE` — wszystko inne.

⛔ Zakazane sformułowania: „prawdopodobnie istnieje”, „wygląda na realne”.
⛔ Dwie sygnatury z tym samym dniem i miesiącem w jednej odpowiedzi → sprawdź
osobno każdą parę sygnatura–data; zbieżność traktuj jako sygnał pomyłki.
⛔ Brak dostępu do tekstu jednym narzędziem (blokada narzędzia)
→ użyj innej dozwolonej drogi: kanały z `shared/DOSTEP-MASZYNOWY-API.md` §3,
przeglądarka użytkownika, inny portal z tym samym orzeczeniem (zasada innej
drogi, §0). Zakaz `robots.txt` serwera, WAF i CAPTCHA respektuj — bez podmiany
UA i automatów do wyzwań (np. `sn.pl` 403: sesja zweryfikowana przez użytkownika).
Gdy wszystkie zawiodą — poproś użytkownika o pobranie orzeczenia i wgranie pliku.

## Format użycia w piśmie

Orzeczenie może być użyte tylko gdy podano:
- sąd,
- data,
- sygnatura,
- konkretna teza,
- związek z przesłanką sprawy.

⛔ Karta orzeczenia przed użyciem w piśmie (F-243, `shared/MOD-REJESTR-TWIERDZEN.md` RT-6):
wynik sprawy (kto wygrał, los apelacji/skargi), czyj pogląd (sąd orzekający / niższej instancji /
referowany), stan faktyczny w 1 zdaniu, teza przeciwna lub ograniczenie w tym samym orzeczeniu,
status odczytu A (pełny tekst bezpośrednio) / B (narzędzie streszczające) / C (źródło wtórne).
Cytat w cudzysłowie tylko przy A. Przemilczany wynik albo teza przeciwna = blokada użycia.

## Blokada
Jeżeli nie zweryfikowano sygnatury:
- nie wolno użyć orzeczenia jako argumentu,
- można napisać wyłącznie: „wymaga weryfikacji”.
