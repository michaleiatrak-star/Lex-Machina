#!/usr/bin/env python3
"""Kalkulatory prawne (shared): terminy z dniami wolnymi, odsetki, należności okresowe
(wynagrodzenie, alimenty, czynsz), podział alimentów, opłata sądowa, przedawnienie, zachowek.

Zasady:
- liczy kod, nigdy model; każdy krok ma podstawę prawną, każda stopa ma źródło urzędowe
  (dane_kalkulatory.json: archiwum stóp NBP, obwieszczenia w M.P., t.j. w ELI);
- poza zakresem danych (np. odsetki przed 1.01.2016, daty przed 28.04.1990) wynik OUT_OF_SCOPE,
  nie przybliżenie;
- wynik jest pomocą rachunkową: ocena prawna (wymagalność, przerwanie biegu przedawnienia,
  zaliczenie wpłat wskazane przez dłużnika, miarkowanie alimentów) należy do prawnika.

Użycie: python3 kalkulatory.py <rodzaj> '<json z parametrami>'  |  --self-test
Rodzaje: termin, odsetki, okresowe, wynagrodzenie, alimenty_zalegle, alimenty_podzial,
         oplata, przedawnienie, zachowek, stopa
"""

from __future__ import annotations

import json
import os
import sys
from calendar import monthrange
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
DANE = json.load(open(os.path.join(HERE, "dane_kalkulatory.json"), encoding="utf-8"))

GR = Decimal("0.01")


def zl(value) -> Decimal:
    return Decimal(str(value)).quantize(GR, rounding=ROUND_HALF_UP)


def d(value: str) -> date:
    return date.fromisoformat(value)


class PozaZakresem(Exception):
    """Poza zakresem danych urzędowych: wynik OUT_OF_SCOPE."""


# ---------------------------------------------------------------- dni wolne

def _wielkanoc(rok: int) -> date:
    a, b, c = rok % 19, rok // 100, rok % 100
    dd, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - dd - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    miesiac = (h + l - 7 * m + 114) // 31
    dzien = (h + l - 7 * m + 114) % 31 + 1
    return date(rok, miesiac, dzien)


def dni_wolne(rok: int, dodatkowe: tuple[str, ...] = ()) -> dict[date, str]:
    """Dni ustawowo wolne od pracy w roku (art. 1 pkt 1 ustawy o dniach wolnych od pracy),
    z historią: Trzech Króli od 2011 r., Wigilia od 2025 r.; niedziele osobno (art. 1 pkt 2)."""
    if date(rok, 12, 31) < d(DANE["dni_wolne"]["obslugiwane_od"]):
        raise PozaZakresem(f"dni wolne przed {DANE['dni_wolne']['obslugiwane_od']}")
    w = _wielkanoc(rok)
    dni = {
        date(rok, 1, 1): "Nowy Rok",
        w: "pierwszy dzień Wielkiej Nocy",
        w + timedelta(days=1): "drugi dzień Wielkiej Nocy",
        date(rok, 5, 1): "Święto Państwowe",
        date(rok, 5, 3): "Święto Narodowe Trzeciego Maja",
        w + timedelta(days=49): "pierwszy dzień Zielonych Świątek",
        w + timedelta(days=60): "Boże Ciało",
        date(rok, 8, 15): "Wniebowzięcie Najświętszej Maryi Panny",
        date(rok, 11, 1): "Wszystkich Świętych",
        date(rok, 11, 11): "Narodowe Święto Niepodległości",
        date(rok, 12, 25): "pierwszy dzień Bożego Narodzenia",
        date(rok, 12, 26): "drugi dzień Bożego Narodzenia",
    }
    if rok >= 2011:
        dni[date(rok, 1, 6)] = "Święto Trzech Króli"
    if rok >= 2025:
        dni[date(rok, 12, 24)] = "Wigilia Bożego Narodzenia"
    for extra in dodatkowe:
        if d(extra).year == rok:
            dni[d(extra)] = "dzień wolny ustalony na podstawie art. 1a ustawy o dniach wolnych od pracy"
    return dni


def powod_wolnego(dzien: date, dodatkowe: tuple[str, ...] = (), soboty: bool = True) -> str | None:
    swieta = dni_wolne(dzien.year, dodatkowe)
    if dzien in swieta:
        return swieta[dzien]
    if dzien.weekday() == 6:
        return "niedziela"
    if soboty and dzien.weekday() == 5:
        return "sobota"
    return None


# ---------------------------------------------------------------- terminy

PROCEDURY = {
    # pierwszy dzień, koniec (dni / tygodnie-miesiące-lata), przesunięcie z dnia wolnego
    "KC": ("art. 111 § 2 KC", "art. 111 § 1 KC", "art. 112 KC", "art. 115 KC"),
    "KPC": ("art. 111 § 2 KC w zw. z art. 165 § 1 KPC", "art. 111 § 1 KC w zw. z art. 165 § 1 KPC", "art. 112 KC w zw. z art. 165 § 1 KPC", "art. 115 KC w zw. z art. 165 § 1 KPC"),
    "KP": ("art. 111 § 2 KC w zw. z art. 300 KP", "art. 111 § 1 KC w zw. z art. 300 KP", "art. 112 KC w zw. z art. 300 KP", "art. 115 KC w zw. z art. 300 KP"),
    "KPA": ("art. 57 § 1 KPA", "art. 57 § 1 KPA", "art. 57 § 2-3a KPA", "art. 57 § 4 KPA"),
    "PPSA": ("art. 111 § 2 KC w zw. z art. 83 § 1 PPSA", "art. 111 § 1 KC w zw. z art. 83 § 1 PPSA", "art. 112 KC w zw. z art. 83 § 1 PPSA", "art. 83 § 2 PPSA"),
    "KPK": ("art. 123 § 1 KPK", "art. 123 § 1 KPK", "art. 123 § 2 KPK", "art. 123 § 3 KPK"),
}


def _dodaj_miesiace(start: date, miesiace: int) -> date:
    rok, mies = divmod(start.month - 1 + miesiace, 12)
    rok += start.year
    mies += 1
    ostatni = (date(rok + (mies // 12), mies % 12 + 1, 1) - timedelta(days=1)).day
    return date(rok, mies, min(start.day, ostatni))


def koniec_nominalny(start: date, ile: int, jednostka: str) -> date:
    if jednostka == "dni":
        return start + timedelta(days=ile)
    if jednostka == "tygodnie":
        return start + timedelta(weeks=ile)
    if jednostka == "miesiace":
        return _dodaj_miesiace(start, ile)
    if jednostka == "lata":
        return _dodaj_miesiace(start, 12 * ile)
    raise ValueError("jednostka: dni | tygodnie | miesiace | lata")


def termin(zdarzenie: str, ile: int, jednostka: str = "dni", procedura: str = "KPC", dni_wolne_dodatkowe: tuple[str, ...] = (), **_) -> dict:
    """Koniec terminu: dzień zdarzenia się nie wlicza, koniec przesuwa się z soboty i dnia
    ustawowo wolnego na następny dzień, który nie jest ani jednym, ani drugim."""
    p = PROCEDURY[procedura]
    start = d(zdarzenie)
    kroki = [{"krok": f"Dnia zdarzenia ({start.isoformat()}) nie wlicza się do terminu.", "podstawa": p[0]}]
    nominalny = koniec_nominalny(start, ile, jednostka)
    kroki.append({"krok": f"Termin {ile} {jednostka}: ostatni dzień {nominalny.isoformat()}.", "podstawa": p[1] if jednostka == "dni" else p[2]})
    koniec = nominalny
    for _ in range(14):
        powod = powod_wolnego(koniec, tuple(dni_wolne_dodatkowe))
        if not powod:
            break
        nastepny = koniec + timedelta(days=1)
        kroki.append({"krok": f"{koniec.isoformat()} to {powod}: koniec terminu przesuwa się na {nastepny.isoformat()}.", "podstawa": p[3]})
        koniec = nastepny
    return {"status": "OK", "koniec": koniec.isoformat(), "nominalny": nominalny.isoformat(), "kroki": kroki,
            "uwaga": "Dni wolne: art. 1 ustawy o dniach wolnych od pracy (z historią zmian). Dzień wolny ustalony rozporządzeniem na podstawie art. 1a podaj w dni_wolne_dodatkowe."}


# ---------------------------------------------------------------- stopy odsetek

OD_2016 = date(2016, 1, 1)


def _referencyjna(dzien: date, klucz: str = "stopa_referencyjna_nbp") -> float:
    stopa = None
    for zmiana in DANE[klucz]["zmiany"]:
        if d(zmiana["od"]) <= dzien:
            stopa = zmiana["stopa"]
    if stopa is None:
        raise PozaZakresem("brak stopy referencyjnej NBP dla tej daty")
    return stopa


def stopa(rodzaj: str, dzien: date, podmiot_leczniczy: bool = False, data_umowy: str | None = None) -> tuple[float, str]:
    """Stopa roczna (%) obowiązująca danego dnia, z podstawą."""
    if dzien < OD_2016:
        raise PozaZakresem("odsetki ustawowe przed 1.01.2016 (inny reżim, art. 359 § 3 KC w dawnym brzmieniu): podaj stopę umowną albo ustal ją osobno")
    m = DANE["marze"]
    if rodzaj in ("ustawowe", "za_opoznienie"):
        return _referencyjna(dzien) + m[rodzaj]["pp"], f"{m[rodzaj]['podstawa']}: stopa referencyjna NBP {_referencyjna(dzien)}% + {m[rodzaj]['pp']} pp"
    if rodzaj in ("maksymalne", "maksymalne_za_opoznienie"):
        baza, opis = stopa(m[rodzaj]["wzgledem"], dzien)
        return 2 * baza, f"{m[rodzaj]['podstawa']}: dwukrotność ({opis})"
    if rodzaj in ("za_zwloke", "za_zwloke_zus"):
        # Zaległości podatkowe oraz składki ZUS (art. 23 ust. 1 ustawy o systemie ubezpieczeń społecznych).
        z = m["za_zwloke"]
        lombard = _referencyjna(dzien, z["wzgledem"])
        zus = " w zw. z art. 23 ust. 1 u.s.u.s." if rodzaj == "za_zwloke_zus" else ""
        return max(z["minimum"], z["mnoznik"] * lombard + z["pp"]), f"{z['podstawa']}{zus}: 200% stopy lombardowej NBP {lombard}% + 2 pp, nie mniej niż 8%"
    if rodzaj == "handlowe":
        wybrana = None
        for polrocze in DANE["handlowe"]["polrocza"]:
            if d(polrocze["od"]) <= dzien:
                wybrana = polrocze
        if wybrana is None:
            raise PozaZakresem("brak obwieszczenia o odsetkach w transakcjach handlowych")
        # Umowa sprzed 1.01.2020: dotychczasowe 8 pp (art. 20 ust. 1, Dz.U. 2019 poz. 1649); sprzed 1.01.2016: dawna ustawa
        # (art. 55 ust. 1, Dz.U. 2015 poz. 1830).
        if data_umowy and d(data_umowy) < OD_2016:
            raise PozaZakresem("transakcja handlowa zawarta przed 1.01.2016 podlega przepisom dotychczasowym (art. 55 ust. 1, Dz.U. 2015 poz. 1830)")
        dawna = bool(data_umowy) and d(data_umowy) < date(2020, 1, 1)
        if dawna and wybrana.get("stopa_podmiot_leczniczy"):
            return wybrana["stopa_podmiot_leczniczy"], f"{DANE['handlowe']['podstawa']}, umowa sprzed 1.01.2020: stopa NBP + 8 pp (art. 20 ust. 1 ustawy z 19.07.2019, Dz.U. 2019 poz. 1649; półrocze od {wybrana['od']})"
        wartosc = wybrana["stopa_podmiot_leczniczy"] if podmiot_leczniczy and wybrana.get("stopa_podmiot_leczniczy") else wybrana["stopa"]
        return wartosc, f"{DANE['handlowe']['podstawa']}; obwieszczenie {wybrana['mp']} (półrocze od {wybrana['od']})"
    raise ValueError("rodzaj: ustawowe | za_opoznienie | maksymalne | maksymalne_za_opoznienie | handlowe | za_zwloke | za_zwloke_zus")


def _zmiany_stop(rodzaj: str) -> list[date]:
    if rodzaj == "handlowe":
        return [d(p["od"]) for p in DANE["handlowe"]["polrocza"]]
    return [d(z["od"]) for z in DANE["stopa_referencyjna_nbp"]["zmiany"]]


# ---------------------------------------------------------------- odsetki

@dataclass
class Okres:
    od: date
    do: date
    stopa: float
    podstawa: str

    @property
    def dni(self) -> int:
        return (self.do - self.od).days + 1


def okresy_odsetek(od: date, do: date, rodzaj: str = "za_opoznienie", stopa_umowna: float | None = None, podmiot_leczniczy: bool = False, data_umowy: str | None = None) -> list[Okres]:
    """Okresy jednej stopy w przedziale [od, do] (oba dni włącznie)."""
    if do < od:
        return []
    if stopa_umowna is not None:
        cap_rodzaj = "maksymalne" if rodzaj == "ustawowe" else "maksymalne_za_opoznienie"
        zmiany = set(_zmiany_stop("za_opoznienie")) | (set(_zmiany_stop("handlowe")) if rodzaj == "handlowe" else set())
        granice = [od] + sorted(x for x in zmiany if od < x <= do)
    else:
        granice = [od] + [x for x in _zmiany_stop(rodzaj) if od < x <= do]
    okresy = []
    for i, poczatek in enumerate(granice):
        koniec = granice[i + 1] - timedelta(days=1) if i + 1 < len(granice) else do
        if stopa_umowna is not None:
            maks, opis = stopa(cap_rodzaj, poczatek)
            wartosc = min(stopa_umowna, maks)
            podstawa = f"stopa umowna {stopa_umowna}%" + (f", obniżona do maksymalnej ({opis}; art. 481 § 2[2] / 359 § 2[2] KC)" if stopa_umowna > maks else "")
            if rodzaj == "handlowe":
                # Strony mogą umówić się tylko na stopę wyższą od ustawowej (art. 7 ust. 1 ustawy o opóźnieniach w transakcjach handlowych).
                ustawowa, opis_ustawowej = stopa(rodzaj, poczatek, podmiot_leczniczy, data_umowy)
                if ustawowa > wartosc:
                    wartosc, podstawa = ustawowa, opis_ustawowej
        else:
            wartosc, podstawa = stopa(rodzaj, poczatek, podmiot_leczniczy, data_umowy)
        # Zmiana terminu bez zmiany stopy nie tworzy osobnego okresu.
        if okresy and okresy[-1].stopa == wartosc:
            okresy[-1].do = koniec
            continue
        okresy.append(Okres(poczatek, koniec, wartosc, podstawa))
    return okresy


def odsetki_od_kwoty(kwota, od: str, do: str, rodzaj: str = "za_opoznienie", stopa_umowna: float | None = None, dni_w_roku: int = 365, podmiot_leczniczy: bool = False, data_umowy: str | None = None, **_) -> dict:
    """Odsetki od kwoty za dni od `od` do `do` włącznie (od = pierwszy dzień opóźnienia,
    czyli dzień po terminie spełnienia świadczenia; do = dzień zapłaty albo dzień wyliczenia)."""
    kapital = zl(kwota)
    if rodzaj.startswith("za_zwloke") and stopa_umowna is not None:
        raise ValueError("odsetki za zwłokę nie mają stopy umownej")
    rozbicie, suma = [], Decimal(0)
    for o in okresy_odsetek(d(od), d(do), rodzaj, stopa_umowna, podmiot_leczniczy, data_umowy):
        wartosc = zl(kapital * Decimal(str(o.stopa)) / 100 * o.dni / dni_w_roku)
        suma += wartosc
        rozbicie.append({"od": o.od.isoformat(), "do": o.do.isoformat(), "dni": o.dni, "stopa": o.stopa, "odsetki": str(wartosc), "podstawa": o.podstawa})
    if rodzaj.startswith("za_zwloke"):
        suma = suma.quantize(Decimal(1), rounding=ROUND_HALF_UP)  # art. 63 § 1 OP: do pełnych złotych
    return {"status": "OK", "kapital": str(kapital), "odsetki": str(zl(suma)), "razem": str(zl(kapital + suma)), "rozbicie": rozbicie,
            "metoda": f"kapitał × stopa × dni / {dni_w_roku}, każdy okres jednej stopy osobno, zaokrąglenie do grosza w okresie",
            "uwaga": "Pierwszy dzień opóźnienia to dzień po terminie spełnienia świadczenia (art. 481 § 1 KC; przy braku terminu: art. 455 KC, po wezwaniu)."}


# ---------------------------------------------------------------- należności okresowe

def okresowe(raty: list[dict], do: str, rodzaj: str = "za_opoznienie", wplaty: list[dict] | None = None, przedawnienie_lat: int | None = 3, stopa_umowna: float | None = None, dni_w_roku: int = 365, wplata_najpierw_na_odsetki: bool = True, podmiot_leczniczy: bool = False, data_umowy: str | None = None, **_) -> dict:
    """Raty (kwota, termin płatności) z odsetkami od dnia po terminie każdej raty do `do`.
    Wpłaty bez wskazania dłużnika zalicza się na najdawniej wymagalną ratę (art. 451 § 3 KC),
    w ramach raty najpierw na zaległe odsetki (art. 451 § 1 zd. 2 KC), chyba że wierzyciel
    tego nie zrobił (wplata_najpierw_na_odsetki=False). Wpłata ze wskazaniem raty ({"za": "2026-03"} -
    końcówka jej opisu) idzie najpierw na nią (art. 451 § 1 zd. 1 KC), a to, co zostaje po ratach
    wymagalnych - na najbliższe raty jeszcze niewymagalne."""
    dzien_wyliczenia = d(do)
    if rodzaj.startswith("za_zwloke"):
        raise PozaZakresem("wpłaty na zaległości podatkowe i składkowe zalicza się proporcjonalnie (art. 55 § 2 OP): policz każdą zaległość rodzajem odsetki")
    pozycje = sorted(({"termin": d(r["termin"]), "kwota": zl(r["kwota"]), "opis": r.get("opis", ""), "pozostalo": zl(r["kwota"]), "odsetki_zaplacone": Decimal(0), "odsetki_naliczone": Decimal(0), "okresy": []} for r in raty), key=lambda x: x["termin"])
    zdarzenia = sorted(((d(w["data"]), zl(w["kwota"]), str(w.get("za") or "")) for w in (wplaty or [])), key=lambda x: x[0])

    def nalicz(poz, od_dnia: date, do_dnia: date):
        if poz["pozostalo"] <= 0 or do_dnia < od_dnia:
            return
        wynik = odsetki_od_kwoty(poz["pozostalo"], od_dnia.isoformat(), do_dnia.isoformat(), rodzaj, stopa_umowna, dni_w_roku, podmiot_leczniczy, data_umowy)
        poz["odsetki_naliczone"] += Decimal(wynik["odsetki"])
        poz["okresy"].extend({**o, "kapital": str(poz["pozostalo"])} for o in wynik["rozbicie"])

    ostatnio = {id(p): p["termin"] + timedelta(days=1) for p in pozycje}
    nadwyzka = Decimal(0)
    for data_wplaty, kwota, za in zdarzenia:
        reszta = kwota
        # Kolejność: rata wskazana przez dłużnika, potem najdawniej wymagalne, na końcu przyszłe.
        for poz in sorted(pozycje, key=lambda p: (not (za and p["opis"].endswith(za)), p["termin"] > data_wplaty, p["termin"])):
            if poz["termin"] > data_wplaty:
                na_kapital = min(reszta, poz["pozostalo"])
                poz["pozostalo"] -= na_kapital
                reszta -= na_kapital
                continue
            nalicz(poz, ostatnio[id(poz)], data_wplaty)
            ostatnio[id(poz)] = data_wplaty + timedelta(days=1)
            if reszta <= 0:
                continue
            zalegle = poz["odsetki_naliczone"] - poz["odsetki_zaplacone"]
            if wplata_najpierw_na_odsetki and zalegle > 0:
                na_odsetki = min(reszta, zalegle)
                poz["odsetki_zaplacone"] += na_odsetki
                reszta -= na_odsetki
            na_kapital = min(reszta, poz["pozostalo"])
            poz["pozostalo"] -= na_kapital
            reszta -= na_kapital
        nadwyzka += reszta
    for poz in pozycje:
        nalicz(poz, ostatnio[id(poz)], dzien_wyliczenia)

    wynik_raty, suma_k, suma_o = [], Decimal(0), Decimal(0)
    for poz in pozycje:
        odsetki_zalegle = zl(poz["odsetki_naliczone"] - poz["odsetki_zaplacone"])
        przedawniona = None
        if przedawnienie_lat:
            koniec = koniec_nominalny(poz["termin"], przedawnienie_lat, "lata")
            przedawniona = dzien_wyliczenia > koniec
        wynik_raty.append({"termin": poz["termin"].isoformat(), "opis": poz["opis"], "kwota": str(poz["kwota"]), "pozostaly_kapital": str(poz["pozostalo"]),
                           "odsetki_zalegle": str(odsetki_zalegle), "mozliwie_przedawniona": przedawniona, "okresy": poz["okresy"]})
        suma_k += poz["pozostalo"]
        suma_o += odsetki_zalegle
    return {"status": "OK", "do": do, "kapital_zalegly": str(zl(suma_k)), "odsetki_zalegle": str(zl(suma_o)), "razem": str(zl(suma_k + suma_o)),
            "nadplata": str(zl(nadwyzka)), "raty": wynik_raty,
            "uwaga": "„mozliwie_przedawniona” liczy bieg od terminu raty bez przerw i zawieszeń (art. 123 KC, art. 121 KC); sprawdź je przed odstąpieniem od dochodzenia."}


def wynagrodzenie(miesiace: list[dict], do: str, dzien_wyplaty: int = 10, wplaty: list[dict] | None = None, dni_wolne_dodatkowe: tuple[str, ...] = (), **_) -> dict:
    """Niewypłacone wynagrodzenie: miesiąc {"miesiac": "2026-03", "kwota": 5000} płatny w
    ustalonym dniu następnego miesiąca, najpóźniej 10. (art. 85 § 2 KP); gdy to dzień wolny od
    pracy, wypłata dnia poprzedniego (art. 85 § 3 KP). Odsetki ustawowe za opóźnienie
    (art. 481 § 1-2 KC w zw. z art. 300 KP); przedawnienie 3 lata od wymagalności (art. 291 § 1 KP)."""
    if not 1 <= dzien_wyplaty <= 10:
        raise ValueError("dzień wypłaty: 1-10 następnego miesiąca (art. 85 § 2 KP)")
    raty = []
    for pozycja in miesiace:
        rok, mies = (int(x) for x in pozycja["miesiac"].split("-"))
        termin_wyplaty = _dodaj_miesiace(date(rok, mies, 1), 1).replace(day=dzien_wyplaty)
        while powod_wolnego(termin_wyplaty, tuple(dni_wolne_dodatkowe)):
            termin_wyplaty -= timedelta(days=1)
        raty.append({"kwota": pozycja["kwota"], "termin": termin_wyplaty.isoformat(), "opis": f"wynagrodzenie za {pozycja['miesiac']}"})
    wynik = okresowe(raty, do, "za_opoznienie", wplaty, 3)
    wynik["podstawy"] = ["art. 85 § 2-3 KP (termin wypłaty)", "art. 481 § 1-2 KC w zw. z art. 300 KP (odsetki)", "art. 291 § 1 KP (przedawnienie)"]
    wynik["uwaga"] += " Sobota liczona jako dzień wolny przy przesuwaniu terminu wypłaty (typowy rozkład pięciodniowy); przy innym rozkładzie podaj terminy jako raty w kalkulatorze okresowe."
    return wynik


def alimenty_zalegle(kwota_miesieczna, od_miesiaca: str, do_miesiaca: str, do: str, dzien_platnosci: int = 10, wplaty: list[dict] | None = None, zmiany: list[dict] | None = None, **_) -> dict:
    """Zaległe alimenty płatne z góry do `dzien_platnosci` każdego miesiąca (jak w orzeczeniu
    lub umowie), z odsetkami ustawowymi za opóźnienie od każdej raty (art. 481 KC) i znacznikiem
    przedawnienia 3 lata (art. 137 § 1 KRO). `zmiany`: [{"od_miesiaca": "2026-01", "kwota": 900}]."""
    rok, mies = (int(x) for x in od_miesiaca.split("-"))
    koniec_rok, koniec_mies = (int(x) for x in do_miesiaca.split("-"))
    kwoty = sorted(((z["od_miesiaca"], z["kwota"]) for z in (zmiany or [])))
    raty = []
    biezacy = date(rok, mies, 1)
    while (biezacy.year, biezacy.month) <= (koniec_rok, koniec_mies):
        klucz = f"{biezacy.year}-{biezacy.month:02d}"
        kwota = kwota_miesieczna
        for od, nowa in kwoty:
            if od <= klucz:
                kwota = nowa
        termin_raty = biezacy.replace(day=min(dzien_platnosci, monthrange(biezacy.year, biezacy.month)[1]))
        while powod_wolnego(termin_raty):  # art. 115 KC
            termin_raty += timedelta(days=1)
        raty.append({"kwota": kwota, "termin": termin_raty.isoformat(), "opis": f"alimenty za {klucz}"})
        biezacy = _dodaj_miesiace(biezacy, 1)
    wynik = okresowe(raty, do, "za_opoznienie", wplaty, 3)
    wynik["podstawy"] = ["art. 481 § 1-2 KC (odsetki od każdej raty)", "art. 137 § 1 KRO (przedawnienie 3 lata)", "art. 451 KC (zaliczanie wpłat)", "art. 115 KC (termin raty w dzień wolny)"]
    return wynik


def alimenty_podzial(potrzeby_miesieczne, mozliwosci: dict, osobiste_starania: dict | None = None, **_) -> dict:
    """Pomoc do art. 135 KRO: usprawiedliwione potrzeby uprawnionego dzielone między
    zobowiązanych w proporcji ich możliwości zarobkowych i majątkowych (§ 1), z uwzględnieniem
    osobistych starań o utrzymanie i wychowanie wycenionych w złotych (§ 2). Sąd ocenia potrzeby
    i możliwości swobodnie; proporcja jest punktem wyjścia, nie wzorem ustawowym."""
    potrzeby = zl(potrzeby_miesieczne)
    starania = {k: zl(v) for k, v in (osobiste_starania or {}).items()}
    suma_mozliwosci = sum(zl(v) for v in mozliwosci.values())
    if suma_mozliwosci <= 0:
        raise ValueError("możliwości zarobkowe muszą być dodatnie")
    wynik = {}
    for osoba, mozliwosc in mozliwosci.items():
        udzial = zl(mozliwosc) / suma_mozliwosci
        nalezne = zl(potrzeby * udzial)
        swiadczenie_pieniezne = max(Decimal(0), nalezne - starania.get(osoba, Decimal(0)))
        wynik[osoba] = {"udzial_procent": str(zl(udzial * 100)), "przypada": str(nalezne), "osobiste_starania": str(starania.get(osoba, Decimal(0))), "swiadczenie_pieniezne": str(zl(swiadczenie_pieniezne))}
    return {"status": "OK", "potrzeby": str(potrzeby), "zobowiazani": wynik, "podstawa": "art. 133 § 1, art. 135 § 1-2 KRO",
            "uwaga": "Świadczenia z pomocy społecznej, funduszu alimentacyjnego i inne wymienione w art. 135 § 3 KRO nie wpływają na zakres alimentów. Brak starań osobistych u jednego rodzica przy staraniach drugiego może uzasadniać wyższy udział pieniężny (art. 135 § 2 KRO)."}


# ---------------------------------------------------------------- koszty, przedawnienie, zachowek

ULAMKI = {"pozew": (1, 1, "art. 18 ust. 1"), "apelacja": (1, 1, "art. 18 ust. 2"), "skarga_kasacyjna": (1, 1, "art. 18 ust. 2"),
          "nakazowe": (1, 4, "art. 19 ust. 2 pkt 1"), "epu": (1, 4, "art. 19 ust. 2 pkt 2"), "sprzeciw_zaoczny": (1, 2, "art. 19 ust. 1"),
          "zazalenie": (1, 5, "art. 19 ust. 3 pkt 2"), "zarzuty_nakaz": (3, 4, "art. 19 ust. 4")}


def oplata(wps, pismo: str = "pozew", data_wniesienia: str | None = None, **_) -> dict:
    """Opłata od pisma w sprawie o prawa majątkowe (art. 13 ust. 1-2 UKSC) z częścią z art. 19."""
    # Wartość przedmiotu sporu podaje się w złotych, zaokrąglając w górę (art. 126¹ § 3 KPC).
    wartosc = Decimal(str(wps)).to_integral_value(rounding="ROUND_CEILING")
    dane = DANE["oplata_sadowa"]
    dzien = d(data_wniesienia) if data_wniesienia else date.today()
    maks = dane["maksimum"][1]["kwota"] if dzien >= d(dane["maksimum"][1]["od"]) else dane["maksimum"][0]["kwota"]
    if wartosc <= 20000:
        cala = next(kwota for prog, kwota in dane["progi"] if wartosc <= prog)
        podstawa = "art. 13 ust. 1 UKSC (opłata stała)"
    else:
        cala = min(int((wartosc * dane["stosunkowa_procent"] / 100).to_integral_value(rounding="ROUND_CEILING")), maks)
        podstawa = f"art. 13 ust. 2 UKSC (5%, nie więcej niż {maks} zł)"
    licznik, mianownik, przepis = ULAMKI[pismo]
    kwota = (Decimal(cala) * licznik / mianownik).to_integral_value(rounding="ROUND_CEILING")
    return {"status": "OK", "wps": str(wartosc), "oplata": str(kwota), "cala_oplata": str(cala), "podstawy": [podstawa, f"{przepis} UKSC ({licznik}/{mianownik} opłaty)"],
            "uwaga": "Końcówkę opłaty zaokrągla się w górę do pełnego złotego (art. 21 UKSC); wartość przedmiotu sporu w górę do pełnego złotego (art. 126¹ § 3 KPC). Opłaty z przepisów szczególnych (np. sprawy z zakresu prawa pracy, art. 35 UKSC; opłaty stałe w innych przepisach) sprawdź osobno."}


def przedawnienie(wymagalnosc: str, lat: int = 6, koniec_roku: bool = True, **_) -> dict:
    """Koniec przedawnienia: termin od wymagalności (art. 120 § 1 KC), koniec na ostatni dzień
    roku kalendarzowego, chyba że termin jest krótszy niż dwa lata (art. 118 zd. 2 KC; nie
    dotyczy terminów z przepisów szczególnych, które tak nie stanowią: koniec_roku=False)."""
    start = d(wymagalnosc)
    nominalny = koniec_nominalny(start, lat, "lata")
    koniec = date(nominalny.year, 12, 31) if koniec_roku and lat >= 2 else nominalny
    return {"status": "OK", "koniec": koniec.isoformat(), "nominalny": nominalny.isoformat(), "podstawy": ["art. 118 KC", "art. 120 § 1 KC"] if koniec_roku else ["art. 120 § 1 KC", "przepis szczególny"],
            "uwaga": "Nie uwzględnia przerwania (art. 123 KC) ani zawieszenia (art. 121 KC). Do roszczeń powstałych przed zmianą art. 118 KC (koniec roku kalendarzowego) stosuje się przepisy przejściowe noweli, która tę zasadę wprowadziła: ustal je w ELI."}


def zachowek(wartosc_udzialu_ustawowego, maloletni_lub_niezdolny: bool = False, otrzymane=0, **_) -> dict:
    """Zachowek: 2/3 udziału ustawowego dla małoletniego zstępnego albo trwale niezdolnego do pracy,
    w innych wypadkach 1/2 (art. 991 § 1 KC); roszczenie o zapłatę lub uzupełnienie (§ 2)."""
    udzial = zl(wartosc_udzialu_ustawowego)
    ulamek = Decimal(2) / 3 if maloletni_lub_niezdolny else Decimal(1) / 2
    zachowek_kwota = zl(udzial * ulamek)
    do_zaplaty = max(Decimal(0), zachowek_kwota - zl(otrzymane))
    return {"status": "OK", "zachowek": str(zachowek_kwota), "do_zaplaty": str(zl(do_zaplaty)), "podstawa": "art. 991 § 1-2 KC",
            "uwaga": "Wartość udziału liczy się od substratu: czysta wartość spadku + darowizny doliczane (art. 993-995 KC, wartość według stanu z chwili darowizny i cen z chwili ustalania zachowku)."}


def stopa_dzien(rodzaj: str, dzien: str, podmiot_leczniczy: bool = False, **_) -> dict:
    wartosc, podstawa = stopa(rodzaj, d(dzien), podmiot_leczniczy)
    return {"status": "OK", "stopa": wartosc, "podstawa": podstawa}


RODZAJE = {"termin": termin, "odsetki": odsetki_od_kwoty, "okresowe": okresowe, "wynagrodzenie": wynagrodzenie, "alimenty_zalegle": alimenty_zalegle,
           "alimenty_podzial": alimenty_podzial, "oplata": oplata, "przedawnienie": przedawnienie, "zachowek": zachowek, "stopa": stopa_dzien}


def oblicz(rodzaj: str, parametry: dict) -> dict:
    try:
        return RODZAJE[rodzaj](**parametry)
    except PozaZakresem as error:
        return {"status": "OUT_OF_SCOPE", "powod": str(error)}
    except (KeyError, ValueError, TypeError) as error:
        return {"status": "INVALID_INPUT", "powod": f"{type(error).__name__}: {error}"}


def main(argv: list[str]) -> int:
    if len(argv) >= 2 and argv[1] == "--self-test":
        import unittest
        sys.path.insert(0, HERE)
        wynik = unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromName("test_kalkulatory"))
        return 0 if wynik.wasSuccessful() else 1
    if len(argv) < 3 or argv[1] not in RODZAJE:
        print(__doc__)
        return 2
    print(json.dumps(oblicz(argv[1], json.loads(argv[2])), ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
