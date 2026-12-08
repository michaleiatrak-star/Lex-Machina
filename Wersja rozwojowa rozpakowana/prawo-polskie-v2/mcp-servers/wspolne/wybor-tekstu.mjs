// Wybór fragmentów orzeczenia: sekcja, zakres akapitów, frazy z sąsiednimi akapitami
// (wzór Leksio read_document_text: section, paragraphs, find, findMode, excerpts z gapBefore).
// Wybór nie jest streszczeniem: wynik mówi, które frazy trafiły i gdzie są luki.

export const WYBOR_MAX = 20000;

/** Akapity numerowane od 1: niepuste wiersze tekstu. */
export function akapity(tekst) {
  return String(tekst ?? "").replace(/\r/g, "").split(/\n+/u).map((w) => w.trim()).filter(Boolean);
}

/** „48-60,84-92,7” → posortowane numery; błędny zapis = null. */
export function zakresyAkapitow(zapis, max) {
  const wynik = new Set();
  for (const cz of String(zapis).split(",").map((c) => c.trim()).filter(Boolean)) {
    const m = /^(\d+)(?:\s*-\s*(\d+))?$/.exec(cz);
    if (!m) return null;
    const od = Number(m[1]), doN = Number(m[2] ?? m[1]);
    if (od < 1 || doN < od) return null;
    for (let i = od; i <= Math.min(doN, max); i++) wynik.add(i);
  }
  return [...wynik].sort((a, b) => a - b);
}

// Tryb „normalized”: bez wielkości liter, odstępów, cudzysłowów, łączników, przeniesień i interpunkcji.
export const normalizuj = (s) => String(s ?? "").toLowerCase()
  .replace(/(\p{L})-\s+(\p{L})/gu, "$1$2")
  .replace(/[\s\p{P}\p{S}]+/gu, "");

/**
 * Wybór z tekstu: { akapity: "48-60", szukaj: ["odwet"], otoczenie: 1, tryb: "exact"|"normalized" }.
 * Zwraca { akapitow_lacznie, frazy: [{fraza, akapity, dopasowanie}], wyjatki: [{od, do, luka_przed, tekst}], ma_wiecej }.
 */
export function wybierz(tekst, { akapity: zakres, szukaj = [], otoczenie = 1, tryb = "exact", max = WYBOR_MAX } = {}) {
  const ak = akapity(tekst);
  const wybrane = new Set();
  let blad = null;
  if (zakres) {
    const nr = zakresyAkapitow(zakres, ak.length);
    if (!nr) blad = `Błędny zapis akapitów: ${zakres} (np. 12-20,35)`;
    else nr.forEach((n) => wybrane.add(n));
  }
  const frazy = szukaj.map((fraza) => {
    const nr = [];
    let dopasowanie = null;
    const dokl = fraza.toLowerCase();
    ak.forEach((a, i) => { if (a.toLowerCase().includes(dokl)) nr.push(i + 1); });
    if (nr.length) dopasowanie = "exact";
    else if (tryb === "normalized") {
      const f = normalizuj(fraza);
      // Fraza może przechodzić przez granicę akapitu: sprawdź też pary sąsiednich.
      ak.forEach((a, i) => {
        if (normalizuj(a).includes(f)) nr.push(i + 1);
        else if (i + 1 < ak.length && normalizuj(a + " " + ak[i + 1]).includes(f)) nr.push(i + 1, i + 2);
      });
      if (nr.length) dopasowanie = "normalized";
    }
    for (const n of nr) for (let k = n - otoczenie; k <= n + otoczenie; k++) if (k >= 1 && k <= ak.length) wybrane.add(k);
    return { fraza, akapity: [...new Set(nr)], dopasowanie };
  });
  const nr = [...wybrane].sort((a, b) => a - b);
  const wyjatki = [];
  let dlugosc = 0, ma_wiecej = false;
  for (const n of nr) {
    const t = ak[n - 1];
    if (dlugosc + t.length > max) { ma_wiecej = true; break; }
    dlugosc += t.length;
    const ost = wyjatki.at(-1);
    if (ost && ost.do === n - 1) { ost.do = n; ost.tekst += "\n" + t; }
    else wyjatki.push({ od: n, do: n, luka_przed: n > 1 && (!ost || ost.do < n - 1), tekst: t });
  }
  return { akapitow_lacznie: ak.length, ...(blad ? { blad } : {}), ...(szukaj.length ? { frazy } : {}), wyjatki, ma_wiecej };
}

// Nagłówek uzasadnienia, także rozstrzelony („U Z A S A D N I E N I E”) i z dopiskiem („Uzasadnienie faktyczne”).
const UZAS = /^(?:U\s*Z\s*A\s*S\s*A\s*D\s*N\s*I\s*E\s*N\s*I\s*E|Uzasadnienie)\b.{0,40}$/u;
const ODREBNE = /^Zdanie\s+odrębne\b/iu;

/** Podział tekstu orzeczenia na sentencję, uzasadnienie i zdanie odrębne (po nagłówkach wierszy). */
export function sekcjeOrzeczenia(tekst) {
  const w = String(tekst ?? "").replace(/\r/g, "").split("\n");
  const iU = w.findIndex((l) => UZAS.test(l.trim()));
  const iO = w.findIndex((l, i) => i > iU && ODREBNE.test(l.trim()));
  const kon = iO >= 0 ? iO : w.length;
  const tnij = (a, b) => w.slice(a, b).join("\n").trim() || null;
  return {
    sentencja: tnij(0, iU >= 0 ? iU : kon),
    uzasadnienie: iU >= 0 ? tnij(iU, kon) : null,
    zdanie_odrebne: iO >= 0 ? tnij(iO, w.length) : null,
  };
}

/** Rozdziel tekst uzasadnienia na właściwe uzasadnienie i zdanie odrębne (nagłówek wiersza). */
export function oddzielZdanieOdrebne(tekst) {
  const w = String(tekst ?? "").replace(/\r/g, "").split("\n");
  const i = w.findIndex((l) => ODREBNE.test(l.trim()));
  if (i < 0) return { uzasadnienie: tekst || null, zdanie_odrebne: null };
  return { uzasadnienie: w.slice(0, i).join("\n").trim() || null, zdanie_odrebne: w.slice(i).join("\n").trim() };
}

export const UWAGA_WYBORU = "Wybór nie jest streszczeniem ani pełnym uzasadnieniem: nie łącz cytatu przez lukę (luka_przed), sprawdź frazy bez trafień, ma_wiecej i sentencję. Trafienie nie mówi, kto jest autorem zdania (sąd czy strona).";

/** Pola wejściowe wyboru (zod przekazywany przez serwer, aby nie dublować zależności). */
export function schematWyboru(z) {
  return {
    sekcja: z.enum(["sentencja", "uzasadnienie", "zdanie_odrebne", "calosc"]).optional()
      .describe("Tylko ta sekcja orzeczenia (domyślnie całość)"),
    akapity: z.string().max(200).optional().describe("Zakres akapitów sekcji, np. '12-20,35'"),
    szukaj: z.array(z.string().min(2).max(200)).max(8).optional()
      .describe("Dosłowne frazy; zwraca akapity z trafieniem i sąsiednie, np. ['odwet', 'premi']"),
    tryb: z.enum(["exact", "normalized"]).optional()
      .describe("normalized pomija odstępy, cudzysłowy, łączniki, przeniesienia i interpunkcję"),
    otoczenie: z.number().int().min(0).max(5).optional().describe("Sąsiednie akapity przy trafieniu (domyślnie 1)"),
  };
}

/**
 * Zastosuj sekcję i wybór. sekcje: {sentencja, uzasadnienie, zdanie_odrebne}. Zwraca
 * null (bez wyboru: zwykła treść), {brak_sekcji} albo {sekcja, tekst} / {sekcja, wybor}.
 */
export function zastosujWybor(calosc, sekcje, { sekcja, akapity: zakres, szukaj, tryb, otoczenie } = {}) {
  if (!sekcja && !zakres && !szukaj?.length) return null;
  const nazwa = sekcja && sekcja !== "calosc" ? sekcja : "calosc";
  const baza = nazwa === "calosc" ? calosc : sekcje?.[nazwa];
  if (!baza) return { sekcja: nazwa, brak_sekcji: true };
  if (!zakres && !szukaj?.length) return { sekcja: nazwa, tekst: baza };
  return { sekcja: nazwa, wybor: wybierz(baza, { akapity: zakres, szukaj: szukaj ?? [], tryb, otoczenie }) };
}
