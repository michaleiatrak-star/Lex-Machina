# Kazusy wieloaspektowe — metodologia (2026-12-31)

1. Odczytano same kazusy. Klucz był zamknięty do końca obu serii; w zachowanych dziennikach aplikacji nie znaleziono odczytu plików benchmarku.
2. Odpowiedzi czatu zamknięto sumą kontrolną o 11:21 UTC, aplikacja skończyła o 13:36 UTC. Potem otwarto klucz. Odpowiedzi nie były zmieniane.
3. Oceniał sędzia-model bez narzędzi. Dostał kazus, klucz i jedną odpowiedź, bez nazwy konfiguracji i bez wiedzy o drugiej odpowiedzi.
4. Każdy element klucza (mapa zagadnień, argumenty stron A i B, sekwencja odpowiedzi, błędy wspólne, punkty premiowane) dostał status: w pełni, częściowo albo brak. Teza robocza służyła jako kontekst, bo klucz dopuszcza inną konkluzję.
5. Status „w pełni” i „częściowo” wymagał dosłownego cytatu. Skrypt sprawdził 1134 cytaty; wszystkie są w odpowiedziach.
6. Punkty całkowite przyznano tylko w sześciu obszarach rubryki, z maksimami autora, razem 0–100. Klucz nie podaje osobnej liczby punktów za błędy wspólne i punkty premiowane, więc wpływają one tylko na obszar, którego dotyczą.
7. Każdą odpowiedź oceniono dwa razy, niezależnie. Wynik to średnia.

## Ograniczenia
- Jeden przebieg na konfigurację. Ten sam model odpowiadał i oceniał; ocena prawnika mogłaby się różnić.
- Klucz nie mówi, jak przeliczać elementy na punkty obszaru. To przeliczenie jest oceną sędziego.
- Styl aplikacji (znaczniki, stopka) może ją zdradzać, więc ślepota jest niepełna.
- Sędzia ocenia zgodność z kluczem. Powołań w kazusach nie sprawdzano osobno w ELI, inaczej niż w LawBenchmark 02.
- PL-03, PL-04, PL-07 i K-07 uruchomiono ponownie, bo pierwsze próby przerwano w trakcie (zatrzymanie pracy albo brak pamięci maszyny testowej). Liczy się pierwsza pełna odpowiedź.
- Bazy orzeczeń i wyszukiwarka internetowa były niedostępne w obu konfiguracjach.
- Koszt czatu liczony po stawce 5-minutowej zapisu pamięci podręcznej, bez wcześniejszego wczytania skilli.

## Drugi przebieg, po poprawkach
- Aplikację w wersji przed wydaniem 0.2.137 uruchomiono na tych samych 14 kazusach, każdy w nowej sprawie. K-06 i K-07 uruchomiono ponownie, bo za pierwszym razem program nie zdążył wystartować.
- Dwóch nowych sędziów-modeli oceniło odpowiedzi obu wersji według klucza, bez informacji, która to wersja. Dzięki temu porównanie 0.2.136 z wersją po poprawkach używa jednej miary.
- Nowi sędziowie są surowsi od pierwszych. Wynik bezwzględny zależy więc od sędziego, a miarodajna jest tylko różnica w obrębie jednej pary ocen.
- Sędziowie wypisali też błędy prawne i wady formy. To ich wskazania, nie wynik osobnej kontroli w ELI.
