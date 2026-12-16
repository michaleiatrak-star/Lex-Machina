# MODUŁ SHARED — NORMY BEZWZGLĘDNIE OBOWIĄZUJĄCE (IUS COGENS) I EFEKT KUMULATYWNY
## Analizator Umów v1 · Moduł Współdzielony

> **Atrybucja (Apache 2.0):** plik pochodny — struktura i część sformułowań zaadaptowane z
> `commercial-legal-pl` (© 2026 Kancelaria Radców Prawnych Żurawska Piotrowski i Wspólnicy,
> Apache License 2.0); **zmieniony** w ramach Lex Machina. Szczegóły: `NOTICE` w katalogu skilla.

> **Wczytaj gdy:** MODUŁ C (ocena zgodności z prawem) w `mod-core-checklist.md`,
> `workflows/ocena-drugiej-strony.md`, lub gdy podejrzewasz, że klauzula nie
> jest tylko niekorzystna, ale **nieważna z mocy prawa**.
>
> **Geneza (2026-08-02):** `JUR:umowy-shared-abusive-clauses` pokrywa wyłącznie
> abuzywność B2C (art. 385¹–385³ KC) i dyrektywy unijne konsumenckie. Nie było
> w systemie skonsolidowanego katalogu **granic swobody umów w B2B** — norm,
> których nie da się wynegocjować, bo prawo tego nie dopuszcza, niezależnie od
> statusu stron. `mod-core-checklist.md` C.2 ma już generyczną hierarchię
> 4 poziomów naruszeń — ten moduł dostarcza do niej konkretny katalog
> (poziom 1) i procedurę dla przypadków granicznych.

---

## IC.1 GRANICE SWOBODY UMÓW (art. 353¹ KC)

→ `view JUR:umowy-ius-cogens-katalog` (sekcja „IC.1 Granice swobody umów (art. 353¹ KC)”)

Klauzula przekraczająca granice swobody umów to inna kategoria wady niż "ryzyko biznesowe"
z Modułu D: nie da się jej wynegocjować ani zaakceptować świadomie, bo prawo na to nie pozwala.

## IC.2 KATALOG TYPOWYCH PRÓB OBEJŚCIA — bramka wstępna

Przeskanuj umowę pod kątem klauzul próbujących wyłączyć lub obejść poniższe
normy. Trafienie = 🔴 automatycznie (naruszenie normy bezwzględnej to
nieważność, nie "ryzyko do rozważenia"). **Każdy artykuł zweryfikuj przez R1
przed umieszczeniem w raporcie — poniższa tabela to mapa robocza, nie źródło
do cytowania z pamięci.**

→ `view JUR:umowy-ius-cogens-katalog` (sekcja „IC.2 Katalog typowych prób obejścia” — tabela i uwaga B2B vs konsument)

## IC.3 PRZEDSIĘBIORCA — OSOBA FIZYCZNA (art. 385⁵ KC)

→ `view JUR:umowy-ius-cogens-katalog` (sekcja „IC.3 Przedsiębiorca — osoba fizyczna (art. 385⁵ KC)” — przesłanki i oświadczenie z § 1¹)

**Kiedy podnieść:** np. software house sprzedaje usługę IT jednoosobowej kancelarii adwokackiej, a z umowy
i CEIDG wynika, że IT nie jest przedmiotem działalności kancelarii. Wtedy uruchom **dodatkowo** skan klauzul
abuzywnych z `JUR:umowy-shared-abusive-clauses`, mimo że formalnie to umowa B2B. Zakres: tylko art. 385¹–385³ KC
(nie cała ochrona konsumencka).

## IC.4 TEST KLAUZULI GRANICZNEJ — efekt kumulatywny

Dla klauzul **granicznych** (nieoczywiste naruszenie, ale podejrzenie
abuzywności / nadużycia prawa / sprzeczności z zasadami współżycia)
przeprowadź test pięciopunktowy. Podstawy do weryfikacji: art. 385¹ KC
(abuzywność), art. 5 KC (nadużycie prawa), art. 58 § 2 KC (sprzeczność
z zasadami współżycia).

1. **Treść obiektywna** — co klauzula realnie znaczy i jaki daje efekt,
   niezależnie od nazwy nadanej jej w umowie?
2. **Sposób wprowadzenia** — wzorzec narzucony (adhezyjny) czy indywidualnie
   negocjowany? Klauzule nienegocjowane oceniaj surowiej.
3. **Asymetria stron** — czy klauzula rażąco faworyzuje jedną stronę bez
   uzasadnienia gospodarczego? Uwzględnij przesłanki art. 385⁵ KC (IC.3).
4. **Praktyka rynkowa** — czy odbiega od standardu rynkowego dla tego typu
   umowy w tej branży?
5. **Efekt kumulatywny** — krok, którego nie daje ocena pojedynczej klauzuli:
   nawet jeśli każda klauzula z osobna jest dopuszczalna, czy ich **suma**
   tworzy niedopuszczalną całość (systemowa asymetria, wydrążenie
   zobowiązania z treści, obejście ochrony przez rozproszenie po kilku
   paragrafach)?

**Jak raportować efekt kumulatywny:** wskaż *zestaw* klauzul, nie pojedynczą,
i opisz, jak razem przechylają umowę — np. „§ 5 (cap) + § 7 (wyłączenie
lucrum cessans) + § 11 (jednostronne prawo do zmiany zakresu) łącznie
pozbawiają Zamawiającego realnego środka ochrony, mimo że każda z osobna
mieści się w granicach dopuszczalności".

## IC.5 Jak używać w audycie (Moduł C i D)

```
1. PRZED oceną per-kategoria (Moduł B) — przebiegnij katalog IC.2.
   Trafienie → 🔴 od razu, bo to nieważność, nie "ryzyko do rozważenia"
   (POZIOM 1 hierarchii z mod-core-checklist.md C.2).
2. Sprawdź przesłanki art. 385⁵ KC (IC.3) — jeśli spełnione, dołącz skan
   abuzywności z JUR:umowy-shared-abusive-clauses, mimo formalnie B2B.
3. Klauzule graniczne → test pięciopunktowy IC.4, z naciskiem na krok 5.
4. Werdykt: klauzula nieważna z mocy prawa ZAWSZE przesuwa ocenę triage do
   🔴 (`workflows/triage-szybki.md`) — nieważność nie podlega miarkowaniu
   przez "kontekst" ani "praktykę rynkową".
```

## Powiązania

- Abuzywność B2C i dyrektywy unijne konsumenckie — `JUR:umowy-shared-abusive-clauses`
  (ten plik jej NIE zastępuje, uzupełnia o B2B i efekt kumulatywny).
- Hierarchia poziomów naruszenia — `mod-core-checklist.md` Moduł C.2 (ten
  plik dostarcza konkretny katalog do POZIOMU 1 tej hierarchii).
- Miarkowanie kar umownych — `mod-shared-fallback-library.md` FL.3.
