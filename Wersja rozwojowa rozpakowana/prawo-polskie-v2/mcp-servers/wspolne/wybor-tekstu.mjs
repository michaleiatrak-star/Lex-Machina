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

export const UWAGA_WYBORU = "Wybór nie jest streszczeniem ani pełnym uzasadnieniem: nie łącz cytatu przez lukę (luka_przed), sprawdź frazy bez trafień, ma_wiecej i sentencję. Trafienie nie mówi, kto jest autorem zdania (sąd czy strona): tezę sądu cytuj z sekcji wlasne_rozwazania; relacja_innej_instancji, argumenty_stron i bez_granicy nie są stanowiskiem sądu orzekającego.";

/** Pola wejściowe wyboru (zod przekazywany przez serwer, aby nie dublować zależności). */
export function schematWyboru(z) {
  return {
    sekcja: z.enum(["sentencja", "uzasadnienie", "zdanie_odrebne", "wlasne_rozwazania", "relacja_innej_instancji", "argumenty_stron", "bez_granicy", "calosc"]).optional()
      .describe("Tylko ta sekcja orzeczenia (domyślnie całość). Uzasadnienie według autora, po jawnej granicy („Sąd Najwyższy zważył”): " +
        "wlasne_rozwazania (sąd orzekający), relacja_innej_instancji (sąd niższy, organ), argumenty_stron, bez_granicy (autor nierozpoznany)"),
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

// ── Autor zdania w uzasadnieniu (wzór Leksio section: own_reasoning, lower_court_reasoning, party_arguments,
// unattributed_reasoning; 2026-12-09). Granica jawna: „Sąd Najwyższy zważył”, „Skarga kasacyjna nie zasługuje
// na uwzględnienie”. Bez granicy nic nie jest przypisywane sądowi: całość idzie do bez_granicy.

const STRONY = "Skarżąc\\p{L}*|Powod\\p{L}*|Powód|Powódk\\p{L}*|Pozwan\\p{L}*|Wnioskodawc\\p{L}*|Uczestni\\p{L}*|Pełnomocni\\p{L}*|Obrońc\\p{L}*|Prokurator\\p{L}*|Oskarżyciel\\p{L}*|Oskarżon\\p{L}*|Skazan\\p{L}*|Kasator\\p{L}*|Odwołując\\p{L}*|Wnosząc\\p{L}*|Strona skarżąca|Autor\\p{L}* (?:skargi|kasacji|zażalenia|apelacji)";
const PISMA = "skardze kasacyjnej|skardze|kasacji|zażaleniu|apelacji|odwołaniu|odpowiedzi na (?:skargę kasacyjną|skargę|kasację|apelację|zażalenie)|piśmie procesowym|wniosku";
const INNE_SADY = "Sąd(?:u|em)? (?:Rejonow\\p{L}*|Okręgow\\p{L}*|Apelacyjn\\p{L}*|pierwszej instancji|drugiej instancji|I instancji|II instancji|odwoławcz\\p{L}*|meriti)|Wojewódzki\\p{L}* Sąd\\p{L}* Administracyjn\\p{L}*|WSA|Organ\\p{L}* (?:pierwszej|I|drugiej|II|odwoławcz\\p{L}*)|organ\\p{L}*|Samorządow\\p{L}* Kolegi\\p{L}* Odwoławcz\\p{L}*|Dyrektor\\p{L}* (?:Izby|Krajowej)|Prezes\\p{L}* (?:UOKiK|URE|UKE|UODO)";

/** Nazwa sądu orzekającego bez siedziby („Wojewódzki Sąd Administracyjny w Gliwicach” → „Wojewódzki Sąd Administracyjny”). */
const nazwaSadu = (sad) => String(sad ?? "").split(/\s+w\s+/u)[0].trim();

function granicaWlasnych(sad) {
  const nazwa = nazwaSadu(sad).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  return new RegExp(
    `(?:^|\\.\\s)(?:${nazwa ? `${nazwa}|` : ""}Sąd Najwyższy|Naczelny Sąd Administracyjny|Sąd)(?:\\s+w składzie[^.]{0,80}?)?\\s+(?:zważył|rozważył)(?![\\p{L}\\d])` +
    "|^(?:Skarga kasacyjna|Kasacja|Zażalenie|Apelacja|Skarga|Odwołanie|Wniosek|Środek odwoławczy)\\s+(?:nie\\s+)?(?:zasługuj\\p{L}*|jest\\s+(?:zasadn|bezzasadn|niezasadn|oczywiście|pozbawion|nieuzasadnion|uzasadnion)|okazał\\p{L}*\\s+się|ma\\s+uzasadnion|nie\\s+ma\\s+uzasadnion|podlega\\p{L}*\\s+(?:oddaleniu|odrzuceniu|uwzględnieniu))",
    "iu");
}
const reStrony = new RegExp(`^(?:W\\s+(?:${PISMA})(?![\\p{L}\\d])|(?:${STRONY})(?![\\p{L}\\d])[^.]{0,200}?(?<![\\p{L}\\d])(?:zarzuc|wni(?:ósł|osł|esie)|wnosi|podn(?:iósł|iosł|osi)|domaga|twierdzi|wskaza|wskazuje|argument|zakwestionow|kwestionuje)|(?:W ocenie|Zdaniem|Według)\\s+(?:${STRONY}|skarżąc|autora))`, "iu");
const reInnySad = new RegExp(`^(?:(?:${INNE_SADY})(?![\\p{L}\\d])|(?:W\\s+)?uzasadnieni\\p{L}*\\s+(?:zaskarżon|wyroku|postanowienia|decyzji|uchwały)|Zaskarżon\\p{L}*\\s+(?:wyrokiem|postanowieniem|decyzją)|(?:Wyrokiem|Postanowieniem|Decyzją)\\s+z\\s+(?:dnia\\s+)?\\d|(?:W ocenie|Zdaniem|Według)\\s+(?:${INNE_SADY}))`, "iu");

/**
 * Akapity uzasadnienia z autorem według jawnych granic: wlasne_rozwazania (od granicy), relacja_innej_instancji,
 * argumenty_stron, bez_granicy. Zwraca teksty sekcji (null, gdy pusta) i numer akapitu granicy.
 */
export function roleUzasadnienia(uzasadnienie, sad = "") {
  const ak = akapity(uzasadnienie);
  const granica = granicaWlasnych(sad);
  const i = ak.findIndex((a, n) => n > 0 && granica.test(a));
  const role = { wlasne_rozwazania: [], relacja_innej_instancji: [], argumenty_stron: [], bez_granicy: [] };
  let poprzednia = null;
  ak.forEach((a, n) => {
    // Wiersz łamany w środku akapitu (poprzedni bez końca zdania, ten od małej litery) ma rolę swojego akapitu.
    const ciag = n > 0 && poprzednia && !/[.:;]\s*$/u.test(ak[n - 1]) && /^[\p{Ll}\d(„]/u.test(a);
    const rola = i >= 0 && n >= i ? "wlasne_rozwazania" : i < 0 ? "bez_granicy" : ciag ? poprzednia
      : reStrony.test(a) ? "argumenty_stron" : reInnySad.test(a) ? "relacja_innej_instancji" : "bez_granicy";
    role[rola].push(a);
    poprzednia = rola;
  });
  return { ...Object.fromEntries(Object.entries(role).map(([k, v]) => [k, v.length ? v.join("\n") : null])), granica_akapit: i >= 0 ? i + 1 : null };
}

/** Sekcje orzeczenia uzupełnione o role uzasadnienia. */
export function sekcjeZRolami(sekcje, sad = "") {
  if (!sekcje?.uzasadnienie) return sekcje;
  const { granica_akapit: _g, ...role } = roleUzasadnienia(sekcje.uzasadnienie, sad);
  return { ...sekcje, ...role };
}

// ── Zakres rozstrzygnięcia (wzór Leksio decisionScope): sentencja i jawne granice rozpoznania z uzasadnienia.
const GRANICE = /w\s+granicach\s+(?:skargi|zaskarżenia|podstaw|kasacji|zażalenia|apelacji|wniosku)|granic\p{L}*\s+(?:skargi kasacyjnej|zaskarżenia|rozpoznania)|związan\p{L}*\s+(?:podstawami|granicami|zarzutami)|z\s+urzędu\s+bierze\s+pod\s+uwagę|poza\s+(?:zakresem|granicami)\s+(?:rozpoznania|zaskarżenia|kontroli|sprawy|niniejszego)|nie\s+(?:był|jest|było|była)\s+(?:przedmiotem|uprawnion\p{L}*\s+do)|nie\s+(?:podlega|podlegał\p{L}*)\s+(?:ocenie|kontroli|badaniu)|pozostaj\p{L}*\s+poza|nie\s+(?:rozpoznawał|badał|oceniał|odniósł\s+się)|art\.\s*183\s*§\s*1\s*(?:p\.p\.s\.a|ustawy)|art\.\s*398\^?\s*13|art\.\s*536\s*k\.p\.k|art\.\s*378\s*§\s*1\s*k\.p\.c|art\.\s*433\s*§\s*1\s*k\.p\.k/iu;

/** { sentencja, granice: [{akapit, tekst}], uwaga }: zdania uzasadnienia o granicach rozpoznania (najwyżej 8). */
export function zakresRozstrzygniecia(sentencja, uzasadnienie, sad = "") {
  const granice = [];
  // Tylko własne rozważania sądu orzekającego, gdy granica jest jawna: granice kognicji sądu niższego to relacja.
  const { granica_akapit } = roleUzasadnienia(uzasadnienie, sad);
  const ak = akapity(uzasadnienie);
  // Akapity logiczne: wiersze łamane w środku zdania doklejone (numer = pierwszy wiersz).
  const logiczne = [];
  ak.forEach((a, n) => {
    const ost = logiczne.at(-1);
    if (ost && !/[.:;]\s*$/u.test(ak[n - 1]) && /^[\p{Ll}\d(„§]/u.test(a)) ost.tekst += ` ${a}`;
    else logiczne.push({ akapit: n + 1, tekst: a });
  });
  for (const { akapit, tekst } of logiczne) {
    if (granica_akapit && akapit < granica_akapit) continue;
    for (const zd of tekst.split(/(?<=[.;])\s+(?=\p{Lu})/u)) if (GRANICE.test(zd) && granice.length < 8) granice.push({ akapit, tekst: zd.slice(0, 500) });
  }
  return {
    sentencja: sentencja ? String(sentencja).slice(0, 1500) : null,
    granice,
    uwaga: granice.length
      ? "Granice rozpoznania podane w uzasadnieniu: teza orzeczenia nie sięga poza nie. Nie powołuj go na kwestię, której sąd nie rozpoznawał."
      : "Uzasadnienie nie podaje jawnych granic rozpoznania; to nie znaczy, że sąd rozpoznał każdą kwestię sprawy (sprawdź sentencję i zarzuty).",
  };
}
