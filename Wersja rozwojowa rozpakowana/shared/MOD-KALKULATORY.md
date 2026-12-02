# MOD-KALKULATORY — obliczenia procesowe i finansowe

⛔ Liczy narzędzie, nie model. Wynik przepisz z JSON-a (kwoty, daty, kroki z podstawą); własnego rachunku nie podawaj.
⛔ `OUT_OF_SCOPE` = brak danych urzędowych dla okresu: napisz to wprost, bez przybliżenia z pamięci.

```
python3 shared/tools/kalkulatory.py <rodzaj> '<json>'
python3 shared/tools/kalkulatory.py --self-test
```

## Rodzaje

| Rodzaj | Parametry (wymagane pogrubione) | Podstawa liczenia |
|---|---|---|
| `termin` | **zdarzenie**, **ile**, jednostka `dni/tygodnie/miesiace/lata`, procedura `KC/KPC/KP/KPA/PPSA/KPK`, dni_wolne_dodatkowe | art. 111–115 KC (KPC: art. 165 § 1; KP: art. 300); art. 57 KPA; art. 83 PPSA; art. 123 KPK |
| `odsetki` | **kwota**, **od**, **do**, rodzaj, stopa_umowna, dni_w_roku, podmiot_leczniczy | art. 359 § 2, 481 § 2 i 2¹ KC; art. 4 pkt 3, art. 7–8 ustawy o przeciwdziałaniu nadmiernym opóźnieniom |
| `okresowe` | **raty** [{kwota, termin}], **do**, wplaty [{data, kwota}], przedawnienie_lat | wpłata najpierw na odsetki, potem na najdawniejszą ratę (art. 451 § 1 zd. 2 i § 3 KC) |
| `wynagrodzenie` | **miesiace** [{miesiac, kwota}], **do**, dzien_wyplaty (10), wplaty | art. 85 § 2–3 KP (dzień wolny: wypłata dzień wcześniej), przedawnienie art. 291 § 1 KP |
| `alimenty_zalegle` | **kwota_miesieczna**, **od_miesiaca**, **do_miesiaca**, **do**, dzien_platnosci, zmiany, wplaty | odsetki za opóźnienie od każdej raty; przedawnienie 3 lata (art. 137 § 1 KRO) |
| `alimenty_podzial` | **potrzeby_miesieczne**, **mozliwosci** {osoba: kwota}, osobiste_starania | art. 135 § 1–2, art. 129 § 2 KRO: proporcja możliwości, starania osobiste odliczane |
| `oplata` | **wps**, pismo `pozew/epu/apelacja/...`, data_wniesienia | art. 13, 18, 19, 21 UKSC; WPS w górę do złotego (art. 126¹ § 3 KPC) |
| `przedawnienie` | **wymagalnosc**, lat, koniec_roku | art. 118, 120 § 1 KC (koniec roku kalendarzowego dla ≥ 2 lat) |
| `zachowek` | **wartosc_udzialu_ustawowego**, maloletni_lub_niezdolny, otrzymane | art. 991 § 1–2 KC |
| `stopa` | **rodzaj**, **dzien** | stopa obowiązująca w dniu z rejestru |

Rodzaje odsetek: `ustawowe`, `za_opoznienie`, `maksymalne`, `maksymalne_za_opoznienie`, `handlowe`. Stopa umowna powyżej maksymalnej jest obniżana do maksymalnej (art. 359 § 2² KC, art. 481 § 2² KC).

## Dni wolne

Niedziele, soboty (art. 115 KC) i święta z ustawy o dniach wolnych od pracy według stanu na rok: 6 stycznia od 2011, Wigilia od 2025, dzień ustanowiony na podstawie art. 1a (`dni_wolne_dodatkowe`). Zakres od 28.04.1990; wcześniej `OUT_OF_SCOPE`.

Przepisy sprawdzone w ELI 2026-12-02: KC (t.j. DU/2026/795, PDF), KPC (t.j. DU/2026/468), KRO (DU/2026/236), ustawa o nadmiernych opóźnieniach (DU/2023/1790); KP (DU/2023/1465), KPA (DU/2024/572), PPSA (DU/2024/935), KPK (DU/2024/37) z HTML starszego t.j., nowszy t.j. tylko w PDF: przed powołaniem w piśmie potwierdź brzmienie.

## Źródła danych (`tools/dane_kalkulatory.json`)

- stopa referencyjna NBP: archiwum XML NBP (zmiany od 9.10.2014);
- odsetki ustawowe i za opóźnienie: obwieszczenia Ministra Sprawiedliwości w M.P. (każde od 2016 = stopa referencyjna + 3,5 albo + 5,5 pp.);
- odsetki handlowe: obwieszczenia Ministra Finansów w M.P. na półrocze (od 2020 osobno dla podmiotu leczniczego);
- opłaty: t.j. UKSC w ELI, górna granica 100 000 zł dla pism wniesionych od 23.09.2025 (Dz.U. 2025 poz. 1157).

Aktualizacja: nowa zmiana stopy NBP albo nowe obwieszczenie → dopisz rekord z identyfikatorem M.P./źródła i uruchom testy (`python3 -m unittest test_kalkulatory` w `shared/tools`).

## Czego narzędzie nie rozstrzyga

Wymagalność, przerwanie lub zawieszenie biegu przedawnienia, zaliczenie wpłaty wskazanej przez dłużnika (art. 451 § 1 zd. 1 KC), skutek doręczenia zastępczego, przywrócenie terminu. Flaga `mozliwie_przedawniona` jest sygnałem do oceny, nie ustaleniem.
