# MOD-KALKULATORY — obliczenia procesowe i finansowe

⛔ Liczy narzędzie, nie model. Wynik przepisz z JSON-a (kwoty, daty, kroki z podstawą); własnego rachunku nie podawaj.
⛔ `OUT_OF_SCOPE` = brak danych urzędowych dla okresu: napisz to wprost, bez przybliżenia z pamięci.

```
python3 shared/tools/kalkulatory.py <rodzaj> '<json>'
python3 shared/tools/kalkulatory.py --self-test
```

## Rodzaje

Podstawa prawna każdego rodzaju (przepisy, stopy, progi): → `view JUR:shared-kalkulatory-podstawy` (sekcja „MOD-KALKULATORY.md — podstawy prawne rodzajów obliczeń”).

| Rodzaj | Parametry (wymagane pogrubione) |
|---|---|
| `termin` | **zdarzenie**, **ile**, jednostka `dni/tygodnie/miesiace/lata`, procedura `KC/KPC/KP/KPA/PPSA/KPK`, dni_wolne_dodatkowe |
| `odsetki` | **kwota**, **od**, **do**, rodzaj, stopa_umowna, dni_w_roku, podmiot_leczniczy, data_umowy (`handlowe`: umowa sprzed 2020 r. → niższa stopa) |
| `okresowe` | **raty** [{kwota, termin}], **do**, wplaty [{data, kwota}], przedawnienie_lat |
| `wynagrodzenie` | **miesiace** [{miesiac, kwota}], **do**, dzien_wyplaty (10), wplaty |
| `alimenty_zalegle` | **kwota_miesieczna**, **od_miesiaca**, **do_miesiaca**, **do**, dzien_platnosci, zmiany, wplaty (`za`: "RRRR-MM", gdy dłużnik wskazał ratę) |
| `alimenty_podzial` | **potrzeby_miesieczne**, **mozliwosci** {osoba: kwota}, osobiste_starania |
| `oplata` | **wps**, pismo `pozew/epu/apelacja/...`, data_wniesienia |
| `przedawnienie` | **wymagalnosc**, lat, koniec_roku |
| `zachowek` | **wartosc_udzialu_ustawowego**, maloletni_lub_niezdolny, otrzymane |
| `stopa` | **rodzaj**, **dzien** |

Rodzaje odsetek: `ustawowe`, `za_opoznienie`, `maksymalne`, `maksymalne_za_opoznienie`, `handlowe`, `za_zwloke` (podatki), `za_zwloke_zus` (składki). Świadczenie wypłacone przez ZUS z opóźnieniem → `za_opoznienie`. Stopa umowna powyżej maksymalnej jest obniżana do maksymalnej (podstawa: ten sam moduł).

## Procenty i kwoty graniczne (składki, zasiłki, świadczenia ZUS)

- Procent, limit i kwota graniczna wyłącznie z przepisu albo obwieszczenia odczytanego w tej sprawie; kwoty zmieniają się co kwartał lub co rok, dlatego modułów i pamięci nie używaj jako źródła kwoty.
- Odczytaj dokument obowiązujący w dniu zdarzenia (data „od dnia …” w treści, nie data ogłoszenia); wykaz dokumentów → `view JUR:shared-kalkulatory-podstawy` (sekcja „Kwoty ogłaszane okresowo”).
- Host z narzędziem obliczeń (odsetki, procent od kwoty) → użyj go; wynik przepisz.

## Dni wolne

Niedziele, soboty i święta ustawowe według stanu na rok (dni dodatkowe: `dni_wolne_dodatkowe`) → `view JUR:shared-kalkulatory-podstawy` (sekcja „MOD-KALKULATORY.md — podstawy prawne rodzajów obliczeń”, pkt „Dni wolne”). Zakres od 28.04.1990; wcześniej `OUT_OF_SCOPE`.

Stan przepisów i t.j. sprawdzonych w ELI: linia „Stan ELI” w module `JUR:shared-kalkulatory-podstawy` (2026-12-16); przed powołaniem w piśmie potwierdź brzmienie.

## Źródła danych (`tools/dane_kalkulatory.json`)

- stopa referencyjna i lombardowa NBP: archiwum XML NBP (zmiany od 9.10.2014);
- odsetki ustawowe i za opóźnienie: obwieszczenia Ministra Sprawiedliwości w M.P. (formuła stopy: `JUR:shared-kalkulatory-podstawy`);
- odsetki handlowe: obwieszczenia Ministra Finansów w M.P. na półrocze (od 2020 osobno dla podmiotu leczniczego);
- opłaty: t.j. UKSC w ELI (progi i górna granica: `JUR:shared-kalkulatory-podstawy`, wiersz `oplata`).

Aktualizacja: nowa zmiana stopy NBP albo nowe obwieszczenie → dopisz rekord z identyfikatorem M.P./źródła i uruchom testy (`python3 -m unittest test_kalkulatory` w `shared/tools`).

## Czego narzędzie nie rozstrzyga

Wymagalność, przerwanie lub zawieszenie biegu przedawnienia, zaliczenie wpłaty wskazanej przez dłużnika (art. 451 § 1 zd. 1 KC), skutek doręczenia zastępczego, przywrócenie terminu. Flaga `mozliwie_przedawniona` jest sygnałem do oceny, nie ustaleniem.
