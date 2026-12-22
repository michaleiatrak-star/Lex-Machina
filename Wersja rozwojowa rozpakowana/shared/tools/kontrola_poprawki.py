#!/usr/bin/env python3
"""KM-9: kontrola proponowanej poprawki pisma przed pokazaniem jej uzytkownikowi.

  poprawka PISMO --kotwica TEKST --nowy TEKST [--tryb zamien|wstaw] [--wczesniej PLIK ...]
      PISMO: .docx albo .txt. Kotwica = fragment, ktory poprawka zastepuje (zamien)
      albo po ktorym wstawia (wstaw). Drukuje PELNY akapit kotwicy z sasiadami
      (nigdy wycinka), akapity powiazane tematycznie, powtorzenia i spojnosc podmiotow.
  slepota A.docx B.docx
      Przed slepym testem: dane zdradzajace kolejnosc wersji (data pisma, metadane).

Exit 1 = BLAD (powtorzenie w akapicie kotwicy lub powiazanym, niespojne podmioty,
niezgodnosc dat/metadanych). Exit 2 = blad wejscia.
"""
import argparse
import re
import sys
import zipfile

STOP = set("""ponieważ również jednak natomiast przypadku zakresie dotyczy dotyczące
dotyczącej którego której których którym wyłącznie powodem powoda powodowi pozwanej
pozwanych pozwanego pozwanemu pozwana pozwani pozwany sprawie sprawy sprawach pismo
pisma piśmie wezwanie wezwania wezwaniu postępowaniu postępowania sądowym sądowego
również sądowe""".split())

PODMIOT = re.compile(r"pozwan\w*\s+(\d(?:\s*(?:[–-]|i|,)\s*\d)*)|pozwan(?:i|ych|ym|ymi)\b(?!\s*\d)", re.I)
ART = re.compile(r"art\.\s*\d+[a-z]?[¹²³⁴⁵⁶⁷⁸⁹⁰]*(?:\s*§\s*\d+[¹²³]*)?(?:\s*(?:k\.k\.|k\.c\.|k\.p\.c\.|k\.p\.|RODO))?")
SYGN = re.compile(r"\b[IVX]+\s+[A-Za-z]{1,5}\s+\d+/\d{2}\b")
CYT = re.compile(r"„([^”]{3,})”")
DATA_PISMA = re.compile(r"dnia\s+\d{1,2}\s+\w+\s+\d{4}\s*r\.")


def akapity(sciezka):
    if sciezka.endswith(".docx"):
        xml = zipfile.ZipFile(sciezka).read("word/document.xml").decode("utf-8")
        out = []
        for p in re.findall(r"<w:p[ >].*?</w:p>", xml, flags=re.S):
            t = "".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", p))
            t = t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").strip()
            if t:
                out.append(t)
        return out
    tekst = open(sciezka, encoding="utf-8").read()
    return [a.replace("\n", " ").strip() for a in re.split(r"\n\s*\n", tekst) if a.strip()]


def rdzenie(tekst):
    slowa = re.findall(r"[a-ząćęłńóśźż]{6,}", tekst.lower())
    return {s[:7] for s in slowa if s not in STOP}


def podmioty(tekst):
    out = set()
    for m in PODMIOT.finditer(tekst):
        if m.group(1):
            nums = re.findall(r"\d", m.group(1))
            if re.search(r"[–-]", m.group(1)) and len(nums) == 2:
                nums = [str(n) for n in range(int(nums[0]), int(nums[1]) + 1)]
            out.update(nums)
        else:
            out.add("*")
    return out


SPRAWY = {"P", "Pa", "Ko", "Kp", "K", "C", "Nc", "Ds", "Co"}


def znaczniki(tekst):
    """Powolania przepisow, sygnatury orzeczen (bez sygnatur spraw stron) i cytaty."""
    return ({re.sub(r"\s+", " ", a) for a in ART.findall(tekst)}
            | {s for s in SYGN.findall(tekst) if s.split()[1] not in SPRAWY}
            | {c.strip() for c in CYT.findall(tekst) if len(c.split()) >= 2})


def tryb_poprawka(a):
    aks = akapity(a.pismo)
    idx = [i for i, t in enumerate(aks) if a.kotwica in t]
    if len(idx) != 1:
        print(f"BŁĄD WEJŚCIA: kotwica występuje w {len(idx)} akapitach (wymagane 1)")
        return 2
    i = idx[0]
    zdania = re.split(r"(?<=[.;])\s+", aks[i])
    zdanie = next((z for z in zdania if a.kotwica in z), aks[i])
    kontekst = aks[i].replace(a.kotwica, " ") if a.tryb == "zamien" else aks[i]
    sasiedzi = [aks[j] for j in (i - 1, i + 1) if 0 <= j < len(aks)]

    print("=== KONTEKST (pełny akapit kotwicy i sąsiedzi) ===")
    for j in range(max(0, i - 1), min(len(aks), i + 2)):
        print(("[KOTWICA] " if j == i else "[sąsiad] ") + aks[j] + "\n")

    nowy_rdz = rdzenie(a.nowy)
    nowy_zn = znaczniki(a.nowy)
    stare_zn = znaczniki(a.kotwica) if a.tryb == "zamien" else set()
    bledy, uwagi = [], []

    lokalny = kontekst + " " + " ".join(sasiedzi)
    dup_zn = sorted(z for z in nowy_zn - stare_zn if z in lokalny)
    wspolne = nowy_rdz & rdzenie(lokalny)
    udzial = len(wspolne) / max(1, len(nowy_rdz))
    print("=== POWTÓRZENIA LOKALNE ===")
    print(f"powołania/cytaty już w akapicie lub u sąsiada: {dup_zn or 'brak'}")
    print(f"wspólne rdzenie słów: {len(wspolne)}/{len(nowy_rdz)} ({udzial:.0%}): {sorted(wspolne)}")
    if dup_zn:
        bledy.append(f"POWTÓRZENIE-LOKALNE: {dup_zn} już w akapicie kotwicy lub u sąsiada")
    if len(nowy_rdz) >= 4 and udzial >= 0.5:
        uwagi.append("TREŚĆ-ZBIEŻNA: ≥50% rdzeni poprawki jest już w akapicie lub u sąsiada – przeczytaj i potwierdź, że to nie powtórzenie")

    rdz_anch = rdzenie(a.nowy + " " + zdanie)
    pokrewne = sorted(((len(rdz_anch & rdzenie(t)), j) for j, t in enumerate(aks)
                       if abs(j - i) > 1), reverse=True)[:3]
    pokrewne = [(n, j) for n, j in pokrewne if n >= 4]
    print("\n=== AKAPITY POWIĄZANE TEMATYCZNIE (≥4 wspólne rdzenie) ===")
    for n, j in pokrewne:
        print(f"[akapit {j}, {n} wspólnych] {aks[j]}\n")
        dz = sorted(z for z in nowy_zn - stare_zn if z in aks[j])
        if dz:
            uwagi.append(f"W-PIŚMIE: {dz} także w akapicie {j} – odesłanie zamiast powtórzenia, chyba że inna funkcja")

    print("=== PODMIOTY ===")
    p_nowy = podmioty(a.nowy)
    p_kont = podmioty(zdanie.replace(a.kotwica, " ") if a.tryb == "zamien" else zdanie)
    p_pokr = set().union(*[podmioty(aks[j]) for _, j in pokrewne]) if pokrewne else set()
    print(f"poprawka: {sorted(p_nowy) or '-'}; zdanie kotwicy: {sorted(p_kont) or '-'}; "
          f"akapity powiązane: {sorted(p_pokr) or '-'}")
    if "*" in p_nowy:
        bledy.append("PODMIOTY: „pozwani” bez numerów – wskaż, których dotyczy twierdzenie i źródło dla każdego")
    numery = p_nowy - {"*"}
    odniesienie = (p_kont | p_pokr) - {"*"}
    if numery and odniesienie and not numery <= odniesienie:
        bledy.append(f"PODMIOTY: poprawka obejmuje {sorted(numery - odniesienie)}, "
                     f"których nie ma w zdaniu kotwicy ani w akapitach powiązanych ({sorted(odniesienie)})")

    for plik in a.wczesniej or []:
        tekst = " ".join(akapity(plik))
        dz = sorted(z for z in nowy_zn - stare_zn if z in tekst)
        w = nowy_rdz & rdzenie(tekst)
        print(f"\n=== WCZEŚNIEJSZE PISMO {plik} ===\npowołania/cytaty: {dz or 'brak'}; "
              f"rdzenie {len(w)}/{len(nowy_rdz)}")
        if dz:
            uwagi.append(f"WCZEŚNIEJSZE-PISMO: {dz} w {plik} – odesłanie zamiast powtórzenia")

    print("\n=== WYNIK ===")
    for b in bledy:
        print("BŁĄD  " + b)
    for u in uwagi:
        print("UWAGA " + u)
    print(("PASS" if not bledy else f"FAIL – błędy {len(bledy)}") + f", uwagi {len(uwagi)}")
    return 1 if bledy else 0


def tryb_slepota(a):
    bledy = []
    for nazwa, pa, pb in ((a.a, a.a, a.b),):
        za, zb = zipfile.ZipFile(pa), zipfile.ZipFile(pb)
        da = DATA_PISMA.findall(" ".join(akapity(pa))[:600])
        db = DATA_PISMA.findall(" ".join(akapity(pb))[:600])
        print(f"data pisma: A={da[:1]} B={db[:1]}")
        if da[:1] != db[:1]:
            bledy.append("DATA: różne daty pisma – wyrównaj przed testem")
        for meta in ("docProps/core.xml", "docProps/app.xml", "docProps/custom.xml"):
            ma = za.read(meta) if meta in za.namelist() else b""
            mb = zb.read(meta) if meta in zb.namelist() else b""
            if ma != mb:
                bledy.append(f"METADANE: {meta} różni się – skopiuj jeden plik do obu wersji")
    for b in bledy:
        print("BŁĄD  " + b)
    print("PASS" if not bledy else f"FAIL – błędy {len(bledy)}")
    return 1 if bledy else 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("poprawka")
    p.add_argument("pismo")
    p.add_argument("--kotwica", required=True)
    p.add_argument("--nowy", required=True)
    p.add_argument("--tryb", choices=["zamien", "wstaw"], default="zamien")
    p.add_argument("--wczesniej", nargs="*")
    s = sub.add_parser("slepota")
    s.add_argument("a")
    s.add_argument("b")
    a = ap.parse_args()
    sys.exit(tryb_poprawka(a) if a.cmd == "poprawka" else tryb_slepota(a))


if __name__ == "__main__":
    main()
