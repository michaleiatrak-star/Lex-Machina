# WORKFLOW: Generator Umów
## Analizator Umów v1 · workflows/generator-umowy.md

**Wywołanie:** *„wygeneruj umowę"*, *„stwórz NDA"*, *„napisz umowę B2B/najem/IT/..."*,
*„przygotuj projekt umowy"*.

Przed startem: `view references/generator/rdzen-generowania.md` (R1–R7 trybu
generowania) — jeśli jeszcze nie wczytany w tej sesji.

---

### KROK 1 — ROUTING (BRAMKA 1)

Ustal typ umowy i wczytaj **wyłącznie** właściwy moduł essentialia z tabeli
głównej `SKILL.md` (G, H, I, J1–J10, J20, MA) — dokładnie ta sama tabela, której
używasz w trybie analizy. Essentialia negotii dla generowania i checklisty dla
analizy pochodzą z **tego samego** modułu — nie duplikuj wiedzy w dwóch miejscach.

Jeśli typ niejasny → `view JUR:umowy-j0-routing`, zapytaj o brakujące
sygnały zanim przejdziesz dalej.

### KROK 2 — WYWIAD / INTAKE (BRAMKA 2)

Zbierz dane wg zasad `INTAKE-GAP` (`view shared/INTAKE-GAP.md`):

- strony (pełne dane, sposób reprezentacji, KRS/NIP jeśli osoba prawna),
- przedmiot umowy i essentialia specyficzne dla typu (z modułu z KROKU 1),
- pozycja negocjacyjna klienta (kto go zleca — strona silniejsza/słabsza) →
  wpływa na dobór wariantu klauzul z `mod-shared-fallback-library.md`,
  jeśli klient nie ma własnego `practice-profile.md` (patrz R4).
- ryzyka szczególne zgłoszone przez klienta (np. IP, RODO, kary umowne, FM).

Pola nieznane → oznacz `⬛` i **zatrzymaj się** — nie zgaduj essentialia.
Wyjątek: „tryb express” (patrz R6 w rdzeniu generowania).

### KROK 3 — SZKIELET (BRAMKA 3)

Zbuduj strukturę dokumentu (nagłówki §, bez treści) na podstawie essentialia z
modułu źródłowego + standardowego szkieletu:

```
1. Oznaczenie stron / preambuła
2. Definicje (jeśli >3 pojęcia wymagają precyzji) — brzmienia z `JUR:umowy-slownik-pojec`; brak hasła → zaproponuj brzmienie do akceptacji
3. Przedmiot umowy
4. Essentialia specyficzne dla typu (patrz moduł z KROKU 1)
5. Wynagrodzenie / rozliczenia
6. Odpowiedzialność / kary umowne (jeśli dotyczy)
7. Poufność / RODO (routing do JUR:umowy-shared-rodo jeśli przetwarzanie danych)
8. Czas trwania, wypowiedzenie, skutki ustania
9. Postanowienia końcowe (prawo właściwe, spory, zmiany, załączniki)
10. Podpisy
```

Zatrzymaj się i pokaż szkielet użytkownikowi przed wypełnieniem treścią
(zgodnie z R6), chyba że tryb express.

### KROK 4 — TREŚĆ + STYL/FORMAT (BRAMKA 4)

Wypełnij szkielet pełną treścią. Przy redagowaniu każdej klauzuli:
`view references/generator/style-format-generowania.md` — stosuj S.1–S.4.
Elementy strukturalne (komparycja, preambuła, definicje, postanowienia
końcowe, zwrot materiałów, cesja) — bierz z
`view references/generator/boilerplate-strukturalne.md`, nie pisz od zera.

Jeśli klauzula brzmi niejednoznacznie lub próbuje regulować więcej niż jedną
rzecz naraz — zdiagnozuj ją przez
`view references/generator/kategorie-klauzul-taksonomia.md` (7 kategorii wg
Adams, MSCD) i rozbij na osobne zdania/paragrafy wg kategorii.

Dla klauzul ryzykownych — dobierz wariant z `mod-shared-fallback-library.md`
(poziom A/B/C/D) odpowiedni do pozycji negocjacyjnej klienta ustalonej w KROKU 2.
Dla klauzul finansowych — uruchom `mod-shared-economic.md` automatycznie.
Dla umów IT z komponentami open source, materiałów z wizerunkiem osób, lub
systemami AI — sprawdź, czy dotyczy `references/generator/doktryna-uzupelnienie.md`.

### KROK 5 — BRAMKA WALIDACJI I FINALIZACJA (BRAMKA 5)

Przed zwróceniem finalnej wersji:

1. `view shared/HYBRID-VALIDATION.md` — wykonaj pełną walidację, a przed nią WF-GATE: `view JUR:wymogi-formalne-dokumentow`
   (forma, umocowanie, elementy konieczne, załączniki, droga wprowadzenia dla tego rodzaju dokumentu).
2. Jeśli umowa > 15 stron / > 15 § / > 10 odesłań → uruchom dodatkowo
   `workflows/weryfikacja-spojnosci-odeslan.md` (dwuetapowa: inwentaryzacja →
   weryfikacja) — OBOWIĄZKOWE przy tych progach, nie opcjonalne.
3. Wyświetl bramkę potwierdzenia (dostosowana do architektury tego systemu):

```
⛔ BRAMKA — zanim wygeneruję finalną wersję:
1. Essentialia z modułu [X] — kompletne, brak ⬛?
2. Przepisy/progi cytowane w umowie zweryfikowane (✅ [VER] lub ⚠️ [NIEWERYFIKOWANE])?
3. Dane stron zweryfikowane (KRS/NIP aktualne)?
4. WF-GATE: forma, umocowanie, elementy i załączniki — bez ⛔?
5. Prawnik prowadzący sprawę widział draft?
Potwierdź: „tak, generuj" — lub wskaż co poprawić.
```

4. Po potwierdzeniu → finalna wersja, ZERO meta-tekstu w treści (S.4).
5. Przed eksportem do `.docx` → zastosuj standard typografii/layoutu z
   `view references/generator/legal-design-produkcyjny.md` (v1.17 — czcionka,
   bordery, ew. tabela „Kluczowe warunki" i spis treści wg progów LD-P.4),
   następnie `view shared/POST-VALIDATION.md`: znalezione wady popraw w tekście, zanim powstanie plik,
   potem `view shared/WERYFIKACJA-SLAD.md § STRIP-VER-GATE`
   oraz uruchom skill `docx` do formatowania pliku wynikowego.
6. Po wygenerowaniu otwórz plik i sprawdź, czy są w nim wszystkie poprawki z pkt 5.

Wyjątek: „tryb express" / „zrób bez pytania" → generuj, ale dodaj nagłówek
`[DRAFT — DO WERYFIKACJI]`.

### KROK 6 — NOTATKA DO PROJEKTU (osobny dokument wewnętrzny)

Gdy klient podał założenia lub życzenia, do umowy dołącz krótką notatkę (1–2 strony), której nie
przekazuje się drugiej stronie. Pisz językiem klienta: bez nazw kroków, bramek i modułów, bez wyników kontroli aplikacji i bez odsyłania
do „poprzedniej wiadomości”. Podstawę prawną podaj przy powodzie, którego dotyczy. Rejestr kroków i ślad
weryfikacji stoją osobno, pod notatką.

1. **Życzenia klienta:** tabela `Życzenie | Co jest w umowie | Dlaczego i podstawa prawna`. Wiersz dla KAŻDEGO życzenia,
   także spełnionego dosłownie. Życzenia, którego prawo nie pozwala zapisać, nie wpisuj do umowy
   i nie pomijaj milcząco: wpisz **skuteczny odpowiednik o tym samym celu** i w jednym–dwóch
   zdaniach wyjaśnij, dlaczego dosłowny zapis nie zadziała.
2. **Założenia do potwierdzenia:** wartości i rozwiązania, których klient nie podał, a które stoją
   w umowie.
3. **Przed podpisaniem:** dane do uzupełnienia, wymagana forma i załączniki, zgody osób trzecich
   (np. małżonka, właściciela, organu spółki), zabezpieczenia do ustanowienia, kwestie podatkowe.

Zanim zamkniesz umowę, sprawdź sześć miejsc, w których projekty najczęściej mają lukę:
- **Koniec z winy drugiej strony:** co klient dostaje poza samym rozwiązaniem (np. czynsz do czasu ponownego wynajęcia).
- **Zmiana właściciela albo strony:** kto przejmuje uprawnienia z umowy, zabezpieczenie i podstawy wypowiedzenia.
- **Zabezpieczenie w czasie:** czy rośnie razem z ceną i czy obejmuje każdy sposób zakończenia umowy.
- **Wymagany dokument lub zgoda bez skutku:** gdy umowa czegoś żąda, wskaż, co się dzieje przy braku (np. brak wydania).
- **Wypowiedzenie oparte na samym zamiarze:** opisz zdarzenie, które da się wykazać dokumentem.
- **Ustępstwo, o które nikt nie prosił:** limit odszkodowania, dodatkowe dni, obowiązek dołączania dowodów, krótki termin
  na skorzystanie z prawa. Nie wpisuj ich przeciw klientowi; możliwe ustępstwo opisz w notatce.

W treści umowy nie ma śladu notatki: żadnych uzasadnień, wariantów ani uwag dla klienta. Wynik CAL-GATE wpisz
w punkty notatki, bez osobnej tabeli relacji. Rejestr kroków i ślad weryfikacji stoją pod notatką, pod nagłówkiem
`# KONTROLA (dla prawnika)`.

### Disclaimer

Na końcu wiadomości (nie w treści umowy!) — jedna linijka:
> *Projekt umowy ma charakter roboczy i wymaga weryfikacji przez radcę prawnego
> lub adwokata prowadzącego sprawę przed podpisaniem.*
