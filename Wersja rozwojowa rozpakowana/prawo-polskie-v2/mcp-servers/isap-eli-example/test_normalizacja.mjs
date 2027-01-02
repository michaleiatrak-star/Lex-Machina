// Fixture'y: PRAWDZIWE odpowiedzi Sejm ELI z 2026-09-27 (fixtures.json). AUDYT-2026-09-27o.
import { normalizujOdpowiedzELI, mapujStatusEli, eliFetch, eliNaZapasowym, _resetEliZapasowy, ELI_ZAPASOWY_URL } from "./isap-eli-mcp-server.js";
import assert from "node:assert";
import { readFileSync } from "node:fs";
// Wszystkie fixture'y w jednym pliku fixtures.json (klucz = dawna nazwa pliku; limit plików T41).
const FX = JSON.parse(readFileSync(new URL("./fixtures.json", import.meta.url), "utf8"));
const fx = (n) => structuredClone(FX[n]);
const kc = fx("eli_DU_1964_93"), tj = fx("eli_DU_2026_795"), tjStary = fx("eli_DU_2025_1071");

{ assert.match(tj.title, /jednolitego tekstu ustawy\s*[–-]\s*Kodeks cywilny/, "fixture t.j. dotyczy KC");
  const w = normalizujOdpowiedzELI([kc], "DU/1964/93", { identyfikator: "DU 2026 poz. 795", eli: "DU/2026/795" });
  assert.strictEqual(w.status, "FOUND");
  assert.strictEqual(w.result.status_obowiazywania, "tekst_jednolity_nieaktualny", "KC pierwotny NIE może być 'obowiazuje'");
  assert.strictEqual(w.result.status_eli, "akt posiada tekst jednolity");
  assert.match(w.uwaga, /Powołuj aktualny tekst jednolity: DU 2026 poz\. 795/);
  console.log("OK: KC DU/1964/93 → tekst_jednolity_nieaktualny + wskazanie aktualnego t.j."); }

{ assert.strictEqual(normalizujOdpowiedzELI([tj]).result.status_obowiazywania, "obowiazuje");
  assert.strictEqual(normalizujOdpowiedzELI([tjStary]).result.status_obowiazywania, "tekst_jednolity_nieaktualny",
    "t.j. z „wygaśnięcie aktu” = zastąpiony nowszym t.j., nie akt uchylony");
  console.log("OK: t.j. aktualny → obowiazuje; t.j. wygasły → tekst_jednolity_nieaktualny"); }

{ const m = { "obowiązujący": "obowiazuje", "akt objęty tekstem jednolitym": "tekst_jednolity_nieaktualny",
    "akt posiada tekst jednolity": "tekst_jednolity_nieaktualny", "wygaśnięcie aktu": "uchylony",
    "uznany za uchylony": "uchylony", "uchylony": "uchylony", "nieobowiązujący - uchylona podstawa prawna": "uchylony",
    "akt jednorazowy": "obowiazuje", "bez statusu": "nieznany" };
  for (const [k, v] of Object.entries(m)) assert.strictEqual(mapujStatusEli(k), v, k);
  console.log("OK: wszystkie 9 statusów ELI (zmierzone) → schemat 4 wartości"); }

{ const w = normalizujOdpowiedzELI(fx("eli_szukaj_kc"), "Kodeks cywilny");
  assert.strictEqual(w.status, "AMBIGUOUS");
  assert.ok(w.kandydaci.every((k) => k.tytul_lub_nazwa && k.status_obowiazywania && k.eli), "kandydat = tytuł + status + ELI");
  assert.ok(w.kandydaci.every((k) => ["obowiazuje", "uchylony", "tekst_jednolity_nieaktualny", "nieznany"].includes(k.status_obowiazywania)));
  console.log(`OK: wyszukiwanie „Kodeks cywilny” → AMBIGUOUS, ${w.kandydaci.length} kandydatów z tytułem i statusem`); }

{ assert.strictEqual(normalizujOdpowiedzELI([]).status, "NOT_FOUND");
  console.log("OK: brak pozycji → NOT_FOUND z zastrzeżeniem"); }
import { eliZCytatu } from "./isap-eli-mcp-server.js";
{ const m = { "Dz.U. 2024 poz. 100": "DU/2024/100", "Dz. U. z 2024 r. poz. 100": "DU/2024/100", "Dz.U.2026 poz.1579": "DU/2026/1579",
    "Dz.U. 2002 Nr 75 poz. 690": "DU/2002/690", "M.P. 2024 poz. 5": "MP/2024/5", "du/2024/0100": "DU/2024/100",
    "Kodeks cywilny": null, "I CSK 123/23": null, "Dz.U. 2024": null };
  for (const [k, v] of Object.entries(m)) assert.strictEqual(eliZCytatu(k), v, k);
  console.log("OK: powołanie Dz.U./M.P. w query → ELI (deterministycznie), tytuł i sygnatura → null"); }
console.log("\nWSZYSTKIE TESTY JEDNOSTKOWE (bez sieci) PRZESZŁY");

// ── isap_tekst: wycinek PRAWDZIWEGO tekstu PDF t.j. KC (DU 2026 poz. 795, pdfjs, 2026-09-28) ─────
import { podzielObwieszczenie, artykulObowiazujacy, normalizujNumerArt } from "./isap-eli-mcp-server.js";
const wytnijArtykul = (z, n) => artykulObowiazujacy({ zalacznik: z, przypisy: {} }, n)?.tresc ?? null;
{ const t = FX["tj_kc_2026_795_wycinek.txt"];
  const o = podzielObwieszczenie(t);
  assert.strictEqual(o.stan_prawny_na, "19 maja 2026");
  assert.match(o.nie_obejmuje, /^2\. Podany w załączniku/); assert.match(o.nie_obejmuje, /Dz\. U\. poz\. 1172/);
  const a118 = wytnijArtykul(o.zalacznik, "118");
  assert.match(a118, /^Art\. 118\. Jeżeli przepis szczególny nie stanowi inaczej, termin przedawnienia wynosi sześć lat/);
  assert.match(a118, /ostatni dzień roku kalendarzowego/); assert.doesNotMatch(a118, /Art\. 119\./, "artykuł kończy się przed następnym");
  const a3851 = wytnijArtykul(o.zalacznik, "385¹");
  assert.match(a3851, /^Art\. 385\[1\]\. § 1\. Postanowienia umowy zawieranej z konsumentem/); assert.doesNotMatch(a3851, /Art\. 385\[2\]\./);
  assert.strictEqual(wytnijArtykul(o.zalacznik, "13"), null, "cytat „Art. 13.” z pkt 2 preambuły NIE jest artykułem KC");
  for (const w of ["385^1", "385(1)", "385¹", "art. 385^1"]) assert.strictEqual(normalizujNumerArt(w), "385[1]", w);
  console.log("OK: isap_tekst — stan prawny, pkt 2, cały art. 118 i 385[1], preambuła wyłączona, indeksy górne");
}

// ── Brzmienie obowiązujące wg odnośników (zapis pdf.js 4.x: „8)” sklejone z etykietą) ──────────
{ const przypisy = {
    "3": "Ze zmianą wprowadzoną przez art. 26 pkt 1 lit. a ustawy z dnia 12 lipca 2024 r. (Dz. U. poz. 1222), która wejdzie w życie z dniem 10 listopada 2024 r.",
    "8": "Obowiązuje do wejścia w życie zmiany, o której mowa w odnośniku 9.",
    "9": "Przez art. 26 pkt 3 ustawy, o której mowa w odnośniku 3.",
    "2": "W tym brzmieniu obowiązuje do wejścia w życie zmiany, o której mowa w odnośniku 4.",
    "4": "W brzmieniu ustalonym przez art. 1 pkt 1 ustawy z dnia 25 lipca 2025 r. (Dz. U. poz. 1157), która wejdzie w życie z dniem 23 września 2025 r.",
    "6": "Dodany przez art. 1 pkt 2 ustawy z dnia 1 lipca 2026 r. (Dz. U. poz. 900), która wejdzie w życie z dniem 5 listopada 2026 r." };
  const dok = { zalacznik: [
    "Art. 10. 8) 1. Zakazane jest przesyłanie niezamówionej informacji handlowej.", "2. Informację handlową uważa się za zamówioną.",
    "Art. 10. (uchylony) 9 )",
    "Art. 13. 1. W sprawach o prawa majątkowe pobiera się opłatę stałą.", "2. 2 ) W sprawach ponad 20 000 złotych nie więcej niż 200 000 złotych.",
    "2. 4 ) W sprawach ponad 20 000 złotych nie więcej niż 100 000 złotych.",
    "Art. 14. 1. Pracodawca jest obowiązany:", "1) przestrzegać przepisów;", "2) 6 ) przeciwdziałać naruszaniu godności;", "3) (uchylony)",
    "Art. 15. Dalej." ].join("\n"), przypisy };
  const a10 = artykulObowiazujacy(dok, "10", "2026-10-12");
  assert.strictEqual(a10.tresc.trim(), "Art. 10. (uchylony)", "drugi wydruk obowiązuje od 10.11.2024 (odnośnik 9 → 3)");
  assert.match(artykulObowiazujacy(dok, "10", "2024-10-01").tresc, /Zakazane jest przesyłanie/, "przed zmianą — pierwszy wydruk");
  const a13 = artykulObowiazujacy(dok, "13", "2026-10-12");
  assert.match(a13.tresc, /100 000 złotych/); assert.doesNotMatch(a13.tresc, /200 000/);
  const a14 = artykulObowiazujacy(dok, "14", "2026-10-12");
  assert.doesNotMatch(a14.tresc, /godności/, "punkt dodany, wchodzi 5.11.2026 — poza brzmieniem obowiązującym");
  assert.strictEqual(a14.brzmienia_przyszle[0].from, "2026-11-05");
  assert.deepStrictEqual(Object.keys(a14.odnosniki), ["6"]);
  console.log("OK: isap_tekst — brzmienie obowiązujące wg odnośników, punkt jeszcze nieobowiązujący, znacznik sklejony");
  console.log("\nWSZYSTKIE TESTY isap_tekst PRZESZŁY"); }

// ── AMBIGUOUS: akt bazowy przed nowelizacjami (2026-10-20; PRAWDZIWE wyniki ELI dla KPC i KC) ──
import { uporzadkujKandydatow, rangaKandydata } from "./isap-eli-mcp-server.js";
{ const kpc = fx("eli_szukaj_kpc");
  assert.match(kpc[0].title, /o zmianie ustawy - Kodeks pracy oraz ustawy - Kodeks postępowania cywilnego/, "fixture: ELI podaje nowelizację pierwszą");
  const w = normalizujOdpowiedzELI(kpc, "Kodeks postępowania cywilnego");
  assert.strictEqual(w.status, "AMBIGUOUS");
  assert.strictEqual(w.kandydaci[0].eli, "DU/1964/296", "pierwszy kandydat = akt bazowy KPC");
  assert.strictEqual(w.akt_bazowy.eli, "DU/1964/296");
  assert.strictEqual(w.tekst_jednolity_aktualny.eli, "DU/2026/468", "aktualny t.j. KPC z wyników (obwieszczenie obowiązujące)");
  assert.strictEqual(w.kandydaci[1].eli, "DU/2026/468");
  assert.ok(!w.kandydaci.slice(0, 2).some((k) => /o zmianie/.test(k.tytul_lub_nazwa)), "nowelizacje nie na początku");
  assert.strictEqual(rangaKandydata(kpc.find((p) => p.ELI === "DU/1930/651"), "Kodeks postępowania cywilnego"), 3, "KPC z 1930 r. (uchylony) za bazowym");
  assert.notStrictEqual(rangaKandydata(kpc.find((p) => p.ELI === "DU/1964/297"), "Kodeks postępowania cywilnego"), 0, "przepisy wprowadzające ≠ akt bazowy");
  const t = normalizujOdpowiedzELI(kpc, "Kodeks postępowania cywilnego", { identyfikator: "DU 2026 poz. 468", eli: "DU/2026/468" });
  assert.match(t.uwaga, /Akt bazowy: DU 1964 poz\. 296; powołuj aktualny t\.j\. DU 2026 poz\. 468/);
  console.log("OK: KPC — akt bazowy DU/1964/296 i t.j. DU/2026/468 przed nowelizacjami");
}
{ const w = normalizujOdpowiedzELI(fx("eli_szukaj_kc"), "Kodeks cywilny");
  const pierwszy = w.kandydaci[0];
  assert.ok(!/o zmianie/.test(pierwszy.tytul_lub_nazwa), `KC: pierwszy kandydat nie jest nowelizacją (${pierwszy.eli})`);
  console.log(`OK: KC — pierwszy kandydat ${pierwszy.eli}${w.akt_bazowy ? ", akt bazowy " + w.akt_bazowy.eli : ""}`);
}

// ── Skany sprzed 2000 r. (zgł. #86): numery artykułów z OCR i strony bez warstwy tekstowej ──
import { naprawNumeryArtOcr, stronaBezTekstu } from "./isap-eli-mcp-server.js";
{ const z = ["Art. 149. 1. Minister kieruje działem.", "Art. ISO. 1. Członek Rady Ministrów.", "Art.1S1. Wnioski.",
    "Art. lO. Dziesiąty.", "Art. lOB. Sto ósmy.", "Arł.138. Sto trzydziesty ósmy.", "Art. I. W ustawie z dnia...", "Art. II. Ustawa wchodzi w życie.", "zob. Art. ISO. w tekście"].join("\n");
  const { tekst, poprawki } = naprawNumeryArtOcr(z);
  assert.deepStrictEqual(poprawki, ["ISO→150", "1S1→151", "lO→10", "lOB→108", "Arł.138→138"]);
  assert.match(tekst, /^Art\.138\. Sto/m); assert.match(tekst, /^Art\. 108\. Sto/m);
  assert.match(tekst, /^Art\. 150\. 1\. Członek/m); assert.match(tekst, /^Art\.151\. Wnioski/m);
  assert.match(tekst, /^Art\. I\. W ustawie/m, "rzymskie I zostaje"); assert.match(tekst, /^Art\. II\. Ustawa/m, "rzymskie II zostaje");
  assert.match(tekst, /zob\. Art\. ISO\./, "odesłanie w środku wiersza bez zmian");
  assert.strictEqual(artykulObowiazujacy({ zalacznik: tekst, przypisy: {} }, "150").tresc.split("\n").length, 1, "art. 150 bez wchłoniętych następnych");
  assert.ok(stronaBezTekstu("") && stronaBezTekstu(" 7 ") && stronaBezTekstu("—"));
  assert.ok(!stronaBezTekstu("§ 86. Uchyla się"));
  console.log("OK: #86 — numery artykułów z OCR (ISO→150, 1S1→151, lOB→108, Arł.→Art.), rzymskie bez zmian; strona bez liter = brak warstwy tekstowej"); }

// ── legal-cite-pl #11: numer z literą w indeksie nie spada do numeru bazowego; data stanu prawnego t.j. ──
import { dataIso } from "./isap-eli-mcp-server.js";
{ for (const a of ["131¹ᵃ", "131^1a", "131[1a]", "art. 131 ^1a"]) assert.strictEqual(normalizujNumerArt(a), "131[1a]", a);
  assert.strictEqual(normalizujNumerArt("479^45"), "479[45]");
  const z = ["Art. 131. § 1. Pisma doręcza się.", "Art. 131 [ 1a ] . § 1. W razie niemożności doręczenia.", "Art. 132. Dalej."].join("\n");
  assert.match(artykulObowiazujacy({ zalacznik: z, przypisy: {} }, normalizujNumerArt("131¹ᵃ")).tresc, /niemożności/);
  assert.strictEqual(dataIso("24 marca 2026"), "2026-03-24"); assert.strictEqual(dataIso(null), null);
  console.log("OK: 131¹ᵃ = 131^1a = 131[1a] (nie art. 131); stan prawny t.j. → ISO"); }

{ // Zgł. 2026-11-13: „ustawa o transporcie drogowym” — rodzaj aktu na początku zapytania; akt bazowy pierwszy.
  const lista = [
    { ELI: "DU/2023/1523", year: 2023, pos: 1523, title: "Ustawa z dnia 28 lipca 2023 r. o delegowaniu kierowców w transporcie drogowym", status: "akt posiada tekst jednolity" },
    { ELI: "DU/2025/100", year: 2025, pos: 100, title: "Ustawa z dnia 5 grudnia 2024 r. o zmianie ustawy o transporcie drogowym", status: "obowiązujący" },
    { ELI: "DU/2001/1371", year: 2001, pos: 1371, title: "Ustawa z dnia 6 września 2001 r. o transporcie drogowym.", status: "akt posiada tekst jednolity" },
    { ELI: "DU/2025/1490", year: 2025, pos: 1490, title: "Obwieszczenie Marszałka Sejmu Rzeczypospolitej Polskiej z dnia 1 października 2025 r. w sprawie ogłoszenia jednolitego tekstu ustawy o transporcie drogowym", status: "obowiązujący" },
  ];
  const w = normalizujOdpowiedzELI(lista, "ustawa o transporcie drogowym");
  assert.strictEqual(w.akt_bazowy?.eli, "DU/2001/1371");
  assert.strictEqual(w.tekst_jednolity_aktualny?.eli, "DU/2025/1490");
  assert.strictEqual(w.kandydaci.at(-1).eli, "DU/2025/100", "nowelizacja na końcu");
  console.log("OK: „ustawa o transporcie drogowym” → akt bazowy DU/2001/1371 i t.j. DU/2025/1490, nowelizacje na końcu"); }

{ const { wybierzTjNaDzien } = await import("./isap-eli-mcp-server.js");
  const k = [{ eli: "DU/2013/627", ogloszono: "2013-05-29" }, { eli: "DU/2015/1651", ogloszono: "2015-10-12" },
    { eli: "DU/2026/1", ogloszono: "2026-01-02" }];
  assert.strictEqual(wybierzTjNaDzien(k, "2015-06-01").eli, "DU/2013/627", "t.j. ogłoszony najpóźniej w dniu z pytania");
  assert.strictEqual(wybierzTjNaDzien(k, "2015-10-12").eli, "DU/2015/1651");
  assert.strictEqual(wybierzTjNaDzien(k, "2010-01-01"), null, "przed pierwszym t.j.: brak (tekst ogłoszony)");
  console.log("OK: wybór t.j. obowiązującego na dzień"); }

{ const { aktyZmienione } = await import("./isap-eli-mcp-server.js");
  const w = aktyZmienione([{ act: { ELI: "DU/2024/1572", title: "o dochodach JST" }, date: "2027-01-01" },
    { act: { publisher: "DU", year: 2001, pos: 1227, title: "o udostępnianiu informacji" }, date: "2026-07-01" }, { date: "2027-01-01" }]);
  assert.deepStrictEqual(w.map((x) => [x.eli, x.wejscie_zmiany_w_zycie]), [["DU/2001/1227", "2026-07-01"], ["DU/2024/1572", "2027-01-01"]]);
  console.log("OK: akt zmieniający → lista aktów zmienianych z datą wejścia zmiany"); }

// Zapasowy host ELI (eli.gov.pl/api) przy odmowie zapory api.sejm.gov.pl (F5 „Request Rejected”, 2026-12-08).
{ const odp = (status, typ, tresc = "") => new Response(tresc, { status, headers: { "content-type": typ } });
  const F5 = "<html><head><title>Request Rejected</title></head><body>The requested URL was rejected. Please consult with your administrator.</body></html>";
  const G = "https://api.sejm.gov.pl/eli/acts/DU/1964/93";
  assert.strictEqual(eliNaZapasowym(G), `${ELI_ZAPASOWY_URL}/DU/1964/93`);
  assert.strictEqual(eliNaZapasowym("https://example.org/x"), null);
  let t = 1_000_000; const teraz = () => t;
  const wolane = [];
  const blokada = async (u) => { wolane.push(u); return u.startsWith("https://api.sejm") ? odp(200, "text/html", F5) : odp(200, "application/json", '{"ELI":"DU/1964/93"}'); };
  _resetEliZapasowy();
  const r = await eliFetch(G, 1000, { json: true, fetchFn: blokada, teraz });
  assert.deepStrictEqual(await r.json(), { ELI: "DU/1964/93" });
  assert.deepStrictEqual(wolane, [G, `${ELI_ZAPASOWY_URL}/DU/1964/93`]);
  wolane.length = 0; await eliFetch(G, 1000, { json: true, fetchFn: blokada, teraz });
  assert.deepStrictEqual(wolane, [`${ELI_ZAPASOWY_URL}/DU/1964/93`], "po odmowie przez 10 min od razu zapasowy");
  t += 601_000; wolane.length = 0; await eliFetch(G, 1000, { json: true, fetchFn: blokada, teraz });
  assert.strictEqual(wolane[0], G, "po 10 min znowu najpierw główny");
  // Wyjątek zapory (BlokadaPrzegladarki z owiniętego fetch) też przechodzi na zapasowy.
  _resetEliZapasowy(); wolane.length = 0;
  const rzuca = async (u) => { wolane.push(u); if (u.startsWith("https://api.sejm")) throw new Error("LAW_SOURCE_VERIFICATION_REQUIRED:api.sejm.gov.pl"); return odp(200, "application/pdf", "%PDF-1.7"); };
  assert.strictEqual(await (await eliFetch(`${G}/text.pdf`, 1000, { fetchFn: rzuca, teraz })).text(), "%PDF-1.7");
  // 404 jest brakiem aktu dopiero, gdy potwierdzi go drugi host; nie przełącza hosta na 10 min.
  _resetEliZapasowy(); wolane.length = 0;
  const brak = async (u) => { wolane.push(u); return odp(404, "application/json", "{}"); };
  assert.strictEqual((await eliFetch(G, 1000, { json: true, fetchFn: brak, teraz })).status, 404);
  assert.strictEqual(wolane.length, 2);
  wolane.length = 0;
  const jeden = async (u) => { wolane.push(u); return u.startsWith("https://api.sejm") ? odp(404, "text/plain", "Act not found") : odp(200, "application/json", '{"ELI":"DU/1997/517"}'); };
  assert.deepStrictEqual(await (await eliFetch(G, 1000, { json: true, fetchFn: jeden, teraz })).json(), { ELI: "DU/1997/517" });
  await eliFetch(G, 1000, { json: true, fetchFn: jeden, teraz });
  assert.strictEqual(wolane[2], G, "po 404 następne zapytanie znowu najpierw do głównego hosta");
  // Oba hosty odmawiają: zwraca ostatnią odpowiedź (warstwa wyżej zgłasza błąd), nie zgaduje treści.
  _resetEliZapasowy();
  const oba = async () => odp(503, "text/html", "<html>przerwa</html>");
  assert.strictEqual((await eliFetch(G, 1000, { json: true, fetchFn: oba, teraz })).status, 503);
  _resetEliZapasowy();
  console.log("OK: ELI przy odmowie api.sejm.gov.pl przechodzi na eli.gov.pl/api (lepko 10 min), 404 dopiero po potwierdzeniu"); }

// Strona wspólna dwóch aktów: nagłówek z dwiema pozycjami nie jest treścią przepisu (DU/2005/825).
{ const { stripPdfPageHeaders } = await import("../wspolne/akt-pdf.mjs");
  assert.strictEqual(stripPdfPageHeaders("§ 1. Przepis\nDziennik Ustaw Nr 98 — 6362 — Poz. 824 i 825\nciąg dalszy (Dz. U. poz. 824 i 825)"), "§ 1. Przepis\nciąg dalszy (Dz. U. poz. 824 i 825)");
  console.log("OK: nagłówek strony dwóch aktów poza treścią przepisu"); }

// Zgł. #180: jawne pole zrodlo_zastepcze; bez okna weryfikacji komunikat go nie obiecuje.
{ const { oznaczZastepcze } = await import("./isap-eli-mcp-server.js");
  const { BlokadaPrzegladarki } = await import("../wspolne/sesja-przegladarki.mjs");
  assert.strictEqual(oznaczZastepcze({ status: "FOUND" }, true).zrodlo_zastepcze.host, "eli.gov.pl/api");
  assert.strictEqual(oznaczZastepcze({ status: "FOUND" }, false).zrodlo_zastepcze, undefined);
  assert.match(new BlokadaPrzegladarki("api.sejm.gov.pl", 200, false).message, /nie obsługuje okna weryfikacji/);
  assert.doesNotMatch(new BlokadaPrzegladarki("api.sejm.gov.pl", 200, false).message, /Aplikacja otworzy okno/);
  assert.match(new BlokadaPrzegladarki("api.sejm.gov.pl", 200, true).message, /Aplikacja otworzy okno/);
  console.log("OK: zrodlo_zastepcze w wyniku; komunikat blokady bez obietnicy okna poza aplikacją"); }

// Brzmienie i wejście w życie pojedynczego przepisu z ogłoszonej noweli (wzór Leksio, 2026-12-08).
{ const { dataZFormuly, zmianaArtykuluZNoweli, brzmienieZNowel, rdzenTytulu } = await import("./isap-eli-mcp-server.js");
  assert.strictEqual(dataZFormuly("po upływie 14 dni od dnia ogłoszenia", "2019-05-10"), "2019-05-25");
  assert.strictEqual(dataZFormuly("z dniem 1 stycznia 2020 r.", "2019-05-10"), "2020-01-01");
  assert.strictEqual(dataZFormuly("z dniem następującym po dniu ogłoszenia", "2026-02-28"), "2026-03-01");
  assert.strictEqual(dataZFormuly("po upływie 3 miesięcy od dnia ogłoszenia", "2025-11-30"), "2026-03-01");
  assert.strictEqual(dataZFormuly("w terminie określonym w odrębnej ustawie", "2026-01-01"), null);
  assert.strictEqual(rdzenTytulu("Ustawa z dnia 6 czerwca 1997 r. - Kodeks karny."), "Kodeks karny");
  const NOWELA = `Art. 1. W ustawie z dnia 20 czerwca 1997 r. – Prawo o ruchu drogowym wprowadza się zmiany:
1) w art. 306a ust. 1 otrzymuje brzmienie: „1. Inna ustawa.”;
Art. 2. W ustawie z dnia 6 czerwca 1997 r. – Kodeks karny po art. 306 dodaje się art. 306a w brzmieniu:
„Art. 306a. § 1. Kto zmienia wskazanie drogomierza, podlega karze.
§ 2. Tej samej karze podlega, kto zleca.”.
Art. 3. Ustawa wchodzi w życie z dniem 1 stycznia 2020 r., z wyjątkiem art. 2, który wchodzi w życie po upływie 14 dni od dnia ogłoszenia.
Prezydent Rzeczypospolitej Polskiej: A. Duda`;
  const kk = zmianaArtykuluZNoweli(NOWELA, "306a", "2019-05-10", "Ustawa z dnia 6 czerwca 1997 r. - Kodeks karny.");
  assert.deepStrictEqual([kk.artykul_noweli, kk.wejscie_w_zycie, kk.pewnosc], ["2", "2019-05-25", "wyliczona"]);
  assert.match(kk.brzmienie_nadane, /^Art\. 306a\. § 1\. Kto zmienia wskazanie drogomierza, podlega karze\. § 2\./);
  const prd = zmianaArtykuluZNoweli(NOWELA, "306a", "2019-05-10", "Ustawa z dnia 20 czerwca 1997 r. - Prawo o ruchu drogowym");
  assert.deepStrictEqual([prd.artykul_noweli, prd.wejscie_w_zycie, prd.pewnosc, prd.brzmienie_nadane], ["1", "2020-01-01", "do_sprawdzenia", null],
    "zmiana ustępu bez pełnego brzmienia artykułu: data tak, brzmienie nie");
  assert.strictEqual(zmianaArtykuluZNoweli(NOWELA, "190a", "2019-05-10", "Kodeks karny"), null);
  const zakres = NOWELA.replace("z wyjątkiem art. 2,", "z wyjątkiem art. 2 pkt 1,");
  assert.strictEqual(zmianaArtykuluZNoweli(zakres, "306a", "2019-05-10", "Kodeks karny").wejscie_w_zycie, null, "wyjątek tylko dla części artykułu noweli: bez zgadywania");
  const b = brzmienieZNowel([{ eli: "DU/2019/870", ...kk }], "2019-06-01");
  assert.strictEqual(b.ostatnia.eli, "DU/2019/870");
  assert.strictEqual(brzmienieZNowel([{ eli: "DU/2019/870", ...kk }], "2019-05-20").ostatnia, null);
  assert.strictEqual(brzmienieZNowel([{ eli: "DU/2019/870", ...kk }, { eli: "X", blad: "HTTP 503" }], "2019-06-01").ostatnia, null, "nieprzeczytana nowela = bez wniosku");
  console.log("OK: wejście w życie przepisu z przepisu końcowego noweli (wyjątki, terminy), brzmienie nadane, akt zmieniany po tytule"); }

// Punkt/litera noweli z osobnym terminem i zakres jednostki (wzór: Dz.U. 2026 poz. 1585, Leksio 2026-12-08).
{ const { zmianaArtykuluZNoweli, wyjatkiPrzepisuKoncowego, zmianaDotyczyJednostki } = await import("./isap-eli-mcp-server.js");
  const N = `Art. 1. W ustawie z dnia 26 lipca 1991 r. o podatku dochodowym od osób fizycznych wprowadza się zmiany:
1) w art. 16 ust. 1 otrzymuje brzmienie: „1. Inny akt.”;
Art. 2. W ustawie z dnia 15 lutego 1992 r. o podatku dochodowym od osób prawnych wprowadza się następujące zmiany:
4) w art. 15 ust. 1 otrzymuje brzmienie:
„1. Kosztami są koszty, z zastrzeżeniem art. 16.”;
5) w art. 16:
a) w ust. 1 w pkt 4 lit. b i c otrzymują brzmienie:
„b) 150 000 zł – jeżeli emisja,
c) 100 000 zł – w przypadku innego;”,
b) po ust. 1c dodaje się ust. 1d i 1e w brzmieniu:
„1d. Przepis.
1e. Inny.”;
6) w art. 16a ust. 2 otrzymuje brzmienie: „2. X.”;
Art. 3. Ustawa wchodzi w życie z dniem 1 stycznia 2027 r., z wyjątkiem art. 1 pkt 3 lit. a tiret drugie i pkt 5, 10, 15 i 16, art. 2 pkt 5 lit. a i pkt 11 w zakresie dodawanego art. 24ca ust. 14 pkt 5 lit. f, art. 4 ust. 1 pkt 1 i 2, które wchodzą w życie z dniem ogłoszenia.
Prezydent Rzeczypospolitej Polskiej: K. Nawrocki`;
  const cit = zmianaArtykuluZNoweli(N, "16", "2026-11-30", "Ustawa z dnia 15 lutego 1992 r. o podatku dochodowym od osób prawnych");
  assert.strictEqual(cit.artykul_noweli, "2");
  assert.deepStrictEqual(cit.zmiany.map((z) => [z.pkt, z.lit, z.wejscie_w_zycie]), [["5", "a", "2026-11-30"], ["5", "b", "2027-01-01"]], "każda litera z własnym terminem; cytat i art. 16a pominięte");
  assert.strictEqual(cit.wejscie_w_zycie, null, "dwie daty: artykuł bez jednej daty");
  assert.strictEqual(cit.zmiany[0].tekst, "„b) 150 000 zł – jeżeli emisja,\nc) 100 000 zł – w przypadku innego;”,", "tekst nadany przez literę a");
  assert.strictEqual(cit.zmiany[1].tekst, "„1d. Przepis.\n1e. Inny.”;");
  const w = wyjatkiPrzepisuKoncowego(cit.przepis_koncowy, "2026-11-30");
  assert.deepStrictEqual(w.filter((x) => x.art === "2").map((x) => [x.pkt, x.lit, x.czesciowy]), [["5", "a", false], ["11", null, true]]);
  assert.ok(w.find((x) => x.art === "1" && x.pkt === "3").czesciowy, "tiret = część punktu");
  assert.deepStrictEqual(w.filter((x) => x.art === "1" && !x.czesciowy).map((x) => x.pkt), ["5", "10", "15", "16"]);
  assert.ok(w.find((x) => x.art === "4").czesciowy, "wyjątek na poziomie ustępu: bez wyliczania");
  const s = (u) => cit.zmiany.map((z) => zmianaDotyczyJednostki(z.opis, "16", u));
  assert.deepStrictEqual(s([["ust", "1"], ["pkt", "11"]]), [false, false]);
  assert.deepStrictEqual(s([["ust", "1"], ["pkt", "4"], ["lit", "b"]]), [true, false]);
  assert.deepStrictEqual(s([["ust", "1"], ["pkt", "4"], ["lit", "a"]]), [false, false]);
  assert.deepStrictEqual(s([["ust", "1e"]]), [false, true]);
  assert.deepStrictEqual(s([["ust", "1"]]), [true, false], "zmiana wewnątrz ust. 1 dotyczy ust. 1");
  assert.strictEqual(zmianaDotyczyJednostki("w art. 16 ust. 1 pkt 2–4 otrzymują brzmienie", "16", [["ust", "1"], ["pkt", "3"]]), true);
  assert.strictEqual(zmianaDotyczyJednostki("w art. 16 ust. 1 pkt 2–4 otrzymują brzmienie", "16", [["ust", "1"], ["pkt", "5"]]), false);
  assert.strictEqual(zmianaDotyczyJednostki("w art. 16 w ust. 1 wyrazy „art. 15” zastępuje się", "16", [["ust", "2"]]), false);
  console.log("OK: nowela per punkt/litera (wyjątki przepisu końcowego, tiret, w zakresie), zmiana a jednostka"); }

// Reguły zastosowania (przepisy przejściowe noweli), jednostka dodana nowelą, odesłania (wzór Leksio, 2026-12-08).
{ const { regulyZastosowania, jednostkaZNowel, zmianaArtykuluZNoweli, zmianaDotyczyJednostki, odeslania } = await import("./isap-eli-mcp-server.js");
  const N = `Art. 1. W ustawie z dnia 26 lipca 1991 r. o podatku dochodowym od osób fizycznych wprowadza się zmiany:
1) w art. 23 ust. 1 pkt 4 otrzymuje brzmienie: „4) X;”;
Art. 2. W ustawie z dnia 15 lutego 1992 r. o podatku dochodowym od osób prawnych wprowadza się następujące zmiany:
5) w art. 16:
a) w ust. 1 w pkt 4 lit. b i c otrzymują brzmienie:
„b) 150 000 zł,
c) 100 000 zł;”,
b) po ust. 1c dodaje się ust. 1d i 1e w brzmieniu:
„1d. Przepisy ust. 1 pkt 13e stosuje się odpowiednio.
1e. Inny.”;
Art. 3. 1. Przepisy ustaw zmienianych w art. 1, w brzmieniu nadanym niniejszą ustawą, stosuje się do dochodów uzyskanych od dnia 1 stycznia 2027 r., z wyjątkiem:
1) art. 23 ust. 1 pkt 4 ustawy zmienianej w art. 1, który stosuje się od dnia 1 stycznia 2026 r.
2. Przepisy ustawy zmienianej w art. 2, w brzmieniu nadanym niniejszą ustawą, stosuje się do dochodów (przychodów)
uzyskanych w roku podatkowym rozpoczynającym się po dniu 31 grudnia 2026 r., z wyjątkiem:
1) art. 11g ust. 1 pkt 1 ustawy zmienianej w art. 2, który stosuje się do transakcji;
2) art. 16 ust. 1 pkt 4 lit. b i c ustawy zmienianej w art. 2, w brzmieniu nadanym niniejszą ustawą, które stosuje się do
dochodów (przychodów) uzyskanych od dnia 1 stycznia 2026 r.
Art. 4. W przypadku podatnika, który przed dniem wejścia w życie niniejszej ustawy wybrał ryczałt na podstawie art. 28j ust. 5 ustawy zmienianej w art. 2, warunek uznaje się za spełniony.
Art. 5. Ustawa wchodzi w życie z dniem 1 stycznia 2027 r., z wyjątkiem art. 2 pkt 5 lit. a, który wchodzi w życie z dniem ogłoszenia.
Prezydent Rzeczypospolitej Polskiej: K. Nawrocki`;
  const r16 = regulyZastosowania(N, "2", "16");
  assert.deepStrictEqual(r16.map((r) => [r.artykul, r.ust, r.pkt, r.zakres]), [["3", "2", null, "ustawa"], ["3", "2", "2", "przepis"]], "art. 3 ust. 1 dotyczy art. 1 noweli (PIT) — pominięty");
  assert.strictEqual(r16[1].opis, "art. 16 ust. 1 pkt 4 lit. b i c");
  assert.match(r16[1].tekst, /od dnia 1 stycznia 2026 r\.$/);
  assert.strictEqual(zmianaDotyczyJednostki(r16[1].opis, "16", [["ust", "1"], ["pkt", "11"]]), false);
  assert.deepStrictEqual(regulyZastosowania(N, "2", "28j").map((r) => [r.artykul, r.zakres, r.opis]), [["3", "ustawa", null], ["4", "przepis", "art. 28j ust. 5"]]);
  assert.deepStrictEqual(regulyZastosowania(N, "1", "16").map((r) => [r.artykul, r.ust, r.zakres]), [["3", "1", "ustawa"]], "art. 16 PIT niewymieniony: tylko reguła ogólna (wołana, gdy nowela zmienia artykuł)");
  const w = zmianaArtykuluZNoweli(N, "16", "2026-11-30", "o podatku dochodowym od osób prawnych");
  for (const q of w.zmiany) q.dotyczy_jednostki = zmianaDotyczyJednostki(q.opis, "16", [["ust", "1d"]]);
  const d = jednostkaZNowel([{ eli: "DU/2026/1585", ...w }], [["ust", "1d"]]);
  assert.deepStrictEqual([d.eli, d.pkt, d.lit, d.wejscie_w_zycie, d.tresc], ["DU/2026/1585", "5", "b", "2027-01-01", "1d. Przepisy ust. 1 pkt 13e stosuje się odpowiednio."]);
  const obw = { zalacznik: "Art. 16. 1. Nie uważa się:\n1) wydatków, o których mowa w art. 16g ust. 13 oraz w art. 2 pkt 12 ustawy z dnia 11 stycznia 2018 r., art. 16a – 16m i wydatków, o których mowa w ust. 2;\n2. Inny przepis drugi; dalsze.\nArt. 16g. 1. Wartość początkowa.\n13. Jeżeli środki trwałe uległy ulepszeniu, wartość zwiększa się. Zdanie drugie.\n", przypisy: {} };
  const o = odeslania("1) wydatków, o których mowa w art. 16g ust. 13 oraz w art. 2 pkt 12 ustawy z dnia 11 stycznia 2018 r., art. 16a – 16m i wydatków, o których mowa w ust. 2;", obw, "16", [["ust", "1"], ["pkt", "1"]], "2026-12-08");
  assert.deepStrictEqual(o.lista.map((x) => [x.przepis, x.status, x.fragment]), [["art. 16g ust. 13", "znaleziono", "13. Jeżeli środki trwałe uległy ulepszeniu, wartość zwiększa się."], ["art. 16 ust. 2", "znaleziono", "2. Inny przepis drugi; dalsze."]], "inny akt pominięty, odesłanie względne rozwiązane");
  assert.deepStrictEqual(o.pominiete, ["art. 16a – 16m"]);
  console.log("OK: reguły zastosowania noweli dla artykułu/jednostki, jednostka dodana nowelą, odesłania w akcie"); }

// Jednostka poniżej artykułu (wzór Leksio unitPath, 2026-12-08).
{ const { parsujPowolanie, jednostkaZArtykulu } = await import("./isap-eli-mcp-server.js");
  assert.deepStrictEqual(parsujPowolanie("art. 16 ust. 1 pkt 11 lit. a"), { artykul: "16", sciezka: [["ust", "1"], ["pkt", "11"], ["lit", "a"]] });
  assert.deepStrictEqual(parsujPowolanie("148 § 2 pkt 1"), { artykul: "148", sciezka: [["par", "2"], ["pkt", "1"]] });
  assert.deepStrictEqual(parsujPowolanie("385^1"), { artykul: "385^1", sciezka: [] });
  const ART = "Art. 16. 1. Nie uważa się za koszty:\n1) wydatków na:\na) nabycie gruntów,\nb) nabycie środków trwałych\n– wydatki te są jednak kosztem przy zbyciu;\n2) (uchylony)\n11) odsetek od kredytów, w części\nponad limit;\n2. Przepis ust. 1 pkt 11 stosuje się odpowiednio.\n3. Koszty, o których mowa w ust. 1, obejmują\n2018 r. wydatki.";
  const p11 = jednostkaZArtykulu(ART, [["ust", "1"], ["pkt", "11"]]);
  assert.strictEqual(p11.tresc, "11) odsetek od kredytów, w części\nponad limit;");
  assert.deepStrictEqual(p11.kontekst, ["1. Nie uważa się za koszty:"]);
  assert.strictEqual(jednostkaZArtykulu(ART, [["ust", "1"], ["pkt", "1"], ["lit", "b"]]).tresc, "b) nabycie środków trwałych", "część wspólna nie należy do litery");
  assert.match(jednostkaZArtykulu(ART, [["ust", "1"], ["pkt", "1"]]).tresc, /– wydatki te są jednak kosztem przy zbyciu;$/);
  assert.match(jednostkaZArtykulu(ART, [["ust", "3"]]).tresc, /2018 r\. wydatki\.$/, "zawinięty wiersz z liczbą nie jest ustępem");
  assert.strictEqual(jednostkaZArtykulu(ART, [["ust", "4"]]), null);
  console.log("OK: ustęp/punkt/litera z kontekstem rodziców; część wspólna przy punkcie; zawinięcia nie tworzą jednostek"); }

// Historia zmian artykułu: okresy z dat wejścia w życie (wzór Leksio includeHistory, 2026-12-09).
{ const { okresyHistorii } = await import("./isap-eli-mcp-server.js");
  assert.deepStrictEqual(okresyHistorii([{ eli: "DU/2024/2", wejscie_w_zycie: "2024-01-01" }, { eli: "DU/2022/1", wejscie_w_zycie: "2022-05-01" }, { eli: "DU/2026/3", wejscie_w_zycie: null }]),
    [{ od: "2022-05-01", do_wylacznie: "2024-01-01", eli: "DU/2022/1" }, { od: "2024-01-01", do_wylacznie: null, eli: "DU/2024/2" }], "zmiana bez daty poza okresami");
  assert.deepStrictEqual(okresyHistorii([{ eli: "A", wejscie_w_zycie: "2025-01-01" }, { eli: "B", wejscie_w_zycie: "2025-01-01" }]).map((o) => o.do_wylacznie), [null, null], "dwie nowele tego samego dnia");
  console.log("OK: okresy historii zmian artykułu"); }

{ // 2026-12-09: spis aktu i klucze jednostek (wzór Leksio get_document_outline). Układ wierszy jak w t.j. KC i KK.
  const { spisAktu, kluczeJednostek } = await import("./isap-eli-mcp-server.js");
  const kc = ["KSIĘGA PIERWSZA", "CZĘŚĆ OGÓLNA", "TYTUŁ I", "Przepisy wstępne", "Art. 1. Kodeks niniejszy reguluje.", "Art. 2. (uchylony)",
    "TYTUŁ II", "Osoby", "DZIAŁ I", "Osoby fizyczne", "Rozdział I", "Zdolność prawna i zdolność", "do czynności prawnych",
    "Art. 8. § 1. Każdy człowiek.", "Art. 43 [1] . Przedsiębiorcą jest.", "Art. 5. cytat w odnośniku, nie artykuł",
    "TYTUŁ IV (zawierający art. 397 – 404 – uchylony)", "KSIĘGA DRUGA", "WŁASNOŚĆ I INNE PRAWA RZECZOWE", "Art. 126. (uchylony)"].join("\n");
  const s = spisAktu(kc);
  assert.deepStrictEqual(s.naglowki.map((h) => [h.oznaczenie, h.tytul, h.od_art ?? null, h.do_art ?? null]), [
    ["KSIĘGA PIERWSZA", "CZĘŚĆ OGÓLNA", "1", "43^1"], ["TYTUŁ I", "Przepisy wstępne", "1", "2"], ["TYTUŁ II", "Osoby", "8", "43^1"],
    ["DZIAŁ I", "Osoby fizyczne", "8", "43^1"], ["Rozdział I", "Zdolność prawna i zdolność do czynności prawnych", "8", "43^1"],
    ["TYTUŁ IV", "(zawierający art. 397 – 404 – uchylony)", null, null], ["KSIĘGA DRUGA", "WŁASNOŚĆ I INNE PRAWA RZECZOWE", "126", "126"]]);
  assert.strictEqual(s.artykulow, 5, "niższy numer dalej w tekście nie jest artykułem");
  const kk = spisAktu("CZĘŚĆ OGÓLNA\nRozdział I\nZasady odpowiedzialności karnej\nArt. 1. § 1. Odpowiedzialności karnej podlega.\nRozdział 5 stosuje się odpowiednio.\nArt. 2. Tekst.");
  assert.deepStrictEqual(kk.naglowki.map((h) => [h.oznaczenie, h.tytul]), [["CZĘŚĆ OGÓLNA", null], ["Rozdział I", "Zasady odpowiedzialności karnej"]], "zdanie od „Rozdział 5 stosuje” to nie nagłówek");
  const art = "Art. 16. 1. Nie uważa się za koszty:\n1) wydatków na:\na) nabycie gruntów,\nb) nabycie środków;\n2) (uchylony)\n2. Przepis ust. 1 stosuje się.";
  assert.deepStrictEqual(kluczeJednostek(art, "16").map((j) => j.klucz), ["16 ust. 1", "16 ust. 1 pkt 1", "16 ust. 1 pkt 1 lit. a", "16 ust. 1 pkt 1 lit. b", "16 ust. 1 pkt 2", "16 ust. 2"]);
  assert.deepStrictEqual(kluczeJednostek(art, "16", [["ust", "1"], ["pkt", "1"]]).map((j) => j.klucz), ["16 ust. 1 pkt 1 lit. a", "16 ust. 1 pkt 1 lit. b"]);
  console.log("OK: spis aktu — tytuł księgi, zakresy artykułów z indeksem górnym, uchylony tytuł, klucze jednostek"); }

{ const { rodzajOdpowiedziEli, wniosekDiagnozyEli } = await import("./isap-eli-mcp-server.js");
  assert.strictEqual(rodzajOdpowiedziEli(200, "application/json", "{}"), "DANE");
  assert.strictEqual(rodzajOdpowiedziEli(200, "text/html", "<html><title>Request Rejected</title>The requested URL was rejected. Your support ID is: 123</html>"), "ODMOWA_F5", "F5 z HTTP 200 (zgł. #180)");
  assert.strictEqual(rodzajOdpowiedziEli(404, "application/json", "{}"), "BRAK_AKTU");
  assert.strictEqual(rodzajOdpowiedziEli(503, "text/html", "<html>Service Unavailable</html>"), "BLAD_SERWERA");
  const dane = { dns: { ok: true }, tls_443: { ok: true }, http: { rodzaj: "DANE" } };
  const f5 = { dns: { ok: true }, tls_443: { ok: true }, http: { rodzaj: "ODMOWA_F5" } };
  assert.match(wniosekDiagnozyEli(f5, dane), /eli\.gov\.pl zwraca dane.*zrodlo_zastepcze.*twarde odrzucenie/su);
  assert.match(wniosekDiagnozyEli(dane, dane), /kanał działa/u);
  assert.match(wniosekDiagnozyEli(f5, f5), /Oba hosty odmawiają/u);
  assert.match(wniosekDiagnozyEli({ dns: { ok: false } }, { dns: { ok: false } }), /DNS/u);
  console.log("OK: isap_diagnoza — rozpoznanie odmowy F5 i wniosek z obu hostów (zgł. #180 pkt 3)"); }

// Rozporządzenie: paragraf jako jednostka główna (legal-cite-pl 2026-10-28; 2026-12-21).
{ const { parsujPowolanie, jednostkaZArtykulu } = await import("./isap-eli-mcp-server.js");
  assert.deepStrictEqual(parsujPowolanie("§ 5 ust. 2 pkt 1"), { artykul: "§5", sciezka: [["ust", "2"], ["pkt", "1"]] });
  assert.deepStrictEqual(parsujPowolanie("§ 2 [1]"), { artykul: "§2[1]", sciezka: [] });
  const ROZ = "ROZPORZĄDZENIE MINISTRA\nNa podstawie art. 1 ustawy zarządza się, co następuje:\n§ 1. Rozporządzenie określa zakres danych.\n§ 2. 1. Dane sporządza się według wzoru.\n2. Dane obejmują:\n1) informacje ogólne;\n2) wykaz umów.\n§ 2 [1] . Dane przekazuje się elektronicznie.\n§ 3. Rozporządzenie wchodzi w życie po upływie 14 dni od dnia ogłoszenia.\nZałącznik nr 1\nWZÓR\n§ 1. Powtórzony numer w załączniku.";
  assert.strictEqual(wytnijArtykul(ROZ, "§ 1"), "§ 1. Rozporządzenie określa zakres danych.");
  assert.strictEqual(wytnijArtykul(ROZ, "3"), "§ 3. Rozporządzenie wchodzi w życie po upływie 14 dni od dnia ogłoszenia.", "„3” w rozporządzeniu to § 3, bez załącznika");
  assert.strictEqual(wytnijArtykul(ROZ, "§2[1]"), "§ 2[1]. Dane przekazuje się elektronicznie.");
  assert.match(wytnijArtykul(ROZ, "załącznik nr 1"), /^Załącznik nr 1\nWZÓR/u);
  const ust2 = jednostkaZArtykulu(wytnijArtykul(ROZ, "§ 2"), [["ust", "2"], ["pkt", "2"]]);
  assert.strictEqual(ust2.tresc, "2) wykaz umów.");
  console.log("OK: rozporządzenie — § jako jednostka główna, § n¹, „5” = § 5, załącznik osobno, ustęp paragrafu"); }

import { jestAktemJednorazowym, odmowaUmowyMiedzynarodowej, ustalenieNaDzien } from "./isap-eli-mcp-server.js";
{ assert.strictEqual(mapujStatusEli("akt jednorazowy"), "obowiazuje");
  assert.ok(jestAktemJednorazowym("akt jednorazowy") && !jestAktemJednorazowym("obowiązujący"));
  const w = normalizujOdpowiedzELI([{ publisher: "DU", year: 2023, pos: 709, status: "akt jednorazowy", title: "Ustawa z dnia 10 marca 2023 r. o utworzeniu Akademii Piotrkowskiej", announcementDate: "2023-04-14" }], "DU 2023 poz. 709");
  const p = w.result ?? w.kandydaci?.[0];
  assert.strictEqual(p.status_obowiazywania, "obowiazuje");
  assert.strictEqual(p.akt_jednorazowy, true);
  console.log("OK: akt jednorazowy → obowiazuje + akt_jednorazowy (nie „nieznany”)"); }

{ const url = "https://api.sejm.gov.pl/eli/acts/DU/1993/284/text.pdf";
  assert.match(odmowaUmowyMiedzynarodowej({ type: "Konwencja", title: "Konwencja o ochronie praw człowieka" }, url), /dwujęzycznie w dwóch kolumnach.*DU\/1993\/284/s);
  assert.ok(odmowaUmowyMiedzynarodowej({ type: "Umowa międzynarodowa", title: "x" }, url));
  assert.strictEqual(odmowaUmowyMiedzynarodowej({ type: "Ustawa", title: "x" }, url), null);
  assert.strictEqual(odmowaUmowyMiedzynarodowej({ type: "Rozporządzenie", title: "x" }, url), null);
  console.log("OK: umowa międzynarodowa → odmowa odczytu z odesłaniem do PDF; ustawa i rozporządzenie bez odmowy"); }

{ const u = ustalenieNaDzien([], "2025-06-01", "DU 2025 poz. 100", "2025-01-20");
  assert.strictEqual(u.kod, "potwierdzone_brak_nowelizacji");
  assert.match(u.opis, /^Bez zmian — od t\.j\. DU 2025 poz\. 100 .* do 2025-06-01/);
  const pozniej = ustalenieNaDzien([{ eli: "DU/2025/300", ogloszono: "2025-03-01", wejscie_w_zycie: "2025-09-01" }], "2025-06-01", "DU 2025 poz. 100", "2025-01-20");
  assert.strictEqual(pozniej.kod, "ustalone_brak_nowelizacji_w_zyciu");
  assert.strictEqual(pozniej.pewne, false);
  assert.match(pozniej.opis, /wchodzi w życie później/);
  assert.strictEqual(ustalenieNaDzien([{ eli: "DU/2025/200", ogloszono: "2025-02-01", wejscie_w_zycie: "2025-03-01" }], "2025-06-01", "DU 2025 poz. 100", "2025-01-20"), null);
  assert.strictEqual(ustalenieNaDzien(null, "2025-06-01", "x", null), null);
  console.log("OK: na dzień — „bez zmian” tylko bez nowelizacji w życie od t.j. do tego dnia"); }

import { kolizjeArtykulu, idArtykuluIndeksu, kluczTytulu } from "./isap-eli-mcp-server.js";
{ assert.strictEqual(idArtykuluIndeksu("556[1]"), "556¹");
  assert.strictEqual(kluczTytulu("Obwieszczenie Marszałka Sejmu ... w sprawie ogłoszenia jednolitego tekstu ustawy - Kodeks cywilny"), "kodeks cywilny");
  const tytul = "Obwieszczenie Marszałka Sejmu ... w sprawie ogłoszenia jednolitego tekstu ustawy - Kodeks cywilny";
  // KC z innego t.j. niż w indeksie: trafienie po tytule
  const k556 = kolizjeArtykulu({ eliZrodla: "DU/2027/1", eliBazowy: "DU/1964/93", tytul, artykul: "556" });
  assert.ok(k556.z_innych_aktow.some((c) => c.rodzaj === "wyłączenie" && c.artykul === "43a" && /o prawach konsumenta/.test(c.akt)), "art. 556 k.c. ← art. 43a u.p.k.");
  const k535 = kolizjeArtykulu({ eliZrodla: "DU/2026/795", eliBazowy: "DU/2026/795", tytul, artykul: "535" });
  assert.ok(!(k535?.z_innych_aktow ?? []).some((c) => c.artykul === "43a"), "art. 535 k.c. (dział I) bez art. 43a u.p.k.");
  const k720 = kolizjeArtykulu({ eliZrodla: "DU/2026/795", eliBazowy: null, tytul, artykul: "720[3]" });
  assert.ok(k720.z_innych_aktow.some((c) => /kredycie konsumenckim/.test(c.akt) && c.siega === "jednostka"), "art. 720³ k.c. ← u.k.k.");
  console.log("OK: lex specialis — art. 556 k.c. ← art. 43a u.p.k., art. 720³ ← u.k.k., art. 535 bez wpisu"); }

// Indeks górny w druku noweli i zmiana całej jednostki systematyzacyjnej (Dz.U. 2022 poz. 2337 art. 2 pkt 6–10; 2026-12-25).
{ const { zapiszIndeksy, grupaObejmuje, numerJednostki, zmianyJednostek, miejscaArtykulu, jednostkaObejmuje, zmianaArtykuluZNoweli } = await import("./isap-eli-mcp-server.js");
  assert.strictEqual(zapiszIndeksy("w art. 561 1 uchyla się § 3, w art. 131 1a § 2, art. 385^1 – 385^3 i 131 1 a w § 1"), "w art. 561[1] uchyla się § 3, w art. 131[1a] § 2, art. 385[1] – 385[3] i 131[1a] w § 1");
  for (const bez of ["w art. 5 1) uchyla się", "art. 10, 11 i 12 otrzymują", "w art. 5 ust. 1 pkt 2", "poz. 1360 i 2337", "art. 5 2. Ustawa", "art. 561[1]"]) assert.strictEqual(zapiszIndeksy(bez), bez);
  assert.ok(grupaObejmuje("art. 14, 15 i 17–19", "18") && grupaObejmuje("art. 385[1]–385[3]", "385^2") && !grupaObejmuje("art. 561[1]", "561") && !grupaObejmuje("art. 561", "561[1]"));
  assert.deepStrictEqual(["II 1", "II[1]", "drugi", "jedenasty", "IIb", "3a", "XIV"].map(numerJednostki), ["2^1", "2^1", "2", "11", "2b", "3a", "14"]);
  assert.deepStrictEqual(zmianyJednostek("uchyla się rozdziały 4–6 i 7a;")[0].numery, ["4", "5", "6", "7a"]);
  for (const nie of ["tytuł rozdziału 3 otrzymuje brzmienie: „Zadania”;", "w załączniku nr 3 uchyla się rozdział 7.", "w rozdziale 3 w art. 5 uchyla się § 2;", "po rozdziale 7 dodaje się rozdział 7a w brzmieniu: „…”;"]) assert.deepStrictEqual(zmianyJednostek(nie), [], nie);
  const KC = "„Art. 9. Do umów …”\nKSIĘGA TRZECIA\nZOBOWIĄZANIA\nTYTUŁ VI\nCzyny niedozwolone\nArt. 445. § 1. Sąd może.\nTYTUŁ XI\nSprzedaż\nDZIAŁ II\nRękojmia za wady\nArt. 561. § 1. Wada.\nArt. 561[1]. § 1. Jeżeli rzecz.\nArt. 576. Do wykonywania.\nDZIAŁ II 1\nRoszczenia sprzedawcy\nArt. 576 1 . § 1. Jeżeli rzecz.\nArt. 576[4]. Roszczenia.\nDZIAŁ III\nGwarancja\nArt. 577. § 1. Udzielenie.\nArt. 577[1]. § 1. Oświadczenie.";
  assert.strictEqual(jednostkaObejmuje(zmianyJednostek("w dziale II uchyla się rozdział 3;")[0], miejscaArtykulu("DZIAŁ I\nRozdział 3 - Zadania\nArt. 5. Jeden.\nDZIAŁ II\nRozdział 3\nArt. 9. Dwa.", "5")), false);
  const N = "USTAWA\nArt. 1. W ustawie z dnia 30 maja 2014 r. o prawach konsumenta wprowadza się zmiany:\n1) uchyla się rozdział 2.\nArt. 2. W ustawie z dnia 23 kwietnia 1964 r. – Kodeks cywilny (Dz. U. z 2022 r. poz. 1360) wprowadza się następujące zmiany:\n6) w art. 561 1 uchyla się § 3;\n9) w księdze trzeciej w tytule XI uchyla się dział II 1 ;\n10) w art. 577 1 § 2 otrzymuje brzmienie:\n„§ 2. Oświadczenie.”.\nArt. 3. Ustawa wchodzi w życie z dniem 1 stycznia 2023 r.\n";
  const z = (a) => zmianaArtykuluZNoweli(N, a, "2022-11-17", "Kodeks cywilny", KC);
  const u = z("576^1").zmiany;
  assert.deepStrictEqual(u.map((x) => [x.pkt, x.cala_jednostka, x.wejscie_w_zycie, x.mozliwa]), [["9", "uchylenie", "2023-01-01", undefined]]);
  assert.strictEqual(z("576[4]").zmiany[0].pkt, "9");
  assert.deepStrictEqual(z("561^1").zmiany.map((x) => x.pkt), ["6"]);
  assert.deepStrictEqual(z("577¹").zmiany.map((x) => x.pkt), ["10"]);
  for (const a of ["445", "561", "576", "577"]) assert.strictEqual(z(a), null, `art. ${a} bez zmian`);
  assert.strictEqual(zmianaArtykuluZNoweli(N, "576^1", "2022-11-17", "Kodeks cywilny").zmiany[0].mozliwa, true, "położenie nieznane: nie „nie zmienia”");
  const NN = N.replace("uchyla się dział II 1 ;", "uchyla się dział II 1 ;\n9a) dodaje się dział II 1 w brzmieniu:\n„DZIAŁ II 1\nRoszczenia\nArt. 576 1 . Nowe.”;");
  assert.strictEqual(zmianaArtykuluZNoweli(NN, "576^1", "2022-11-17", "Kodeks cywilny", KC).zmiany.at(-1).cala_jednostka, "nowe_brzmienie", "uchylony i nadany na nowo: nie „uchylony”");
  assert.strictEqual(zmianaArtykuluZNoweli(NN, "576^4", "2022-11-17", "Kodeks cywilny", KC).zmiany.at(-1).cala_jednostka, "uchylenie");
  console.log("OK: indeks górny z druku PDF, listy i zakresy artykułów, uchylenie całego działu (art. 576¹ k.c.)"); }

// Własny artykuł ustawy ogłoszonej po t.j. o tym samym numerze co pytany, odsyłający do pytanego aktu (DU/2026/1003 a art. 109 k.p.c.).
{ const { zmianaArtykuluZNoweli } = await import("./isap-eli-mcp-server.js");
  const N = "Art. 1. Ustawa określa zasady.\nArt. 2. 1. Do odwołania stosuje się przepisy ustawy z dnia 17 listopada 1964 r. – Kodeks postępowania cywilnego.\nArt. 3. W ustawie z dnia 17 listopada 1964 r. – Kodeks postępowania cywilnego w art. 5 uchyla się § 2.\nArt. 4. Ustawa wchodzi w życie po upływie 14 dni od dnia ogłoszenia.\n";
  assert.strictEqual(zmianaArtykuluZNoweli(N, "2", "2026-07-27", "Kodeks postępowania cywilnego"), null, "własny art. 2 to nie zmiana art. 2 k.p.c.");
  assert.strictEqual(zmianaArtykuluZNoweli(N, "5", "2026-07-27", "Kodeks postępowania cywilnego").artykul_noweli, "3");
  console.log("OK: własny artykuł noweli o numerze pytanego przepisu nie jest jego zmianą"); }

{ const { uchylonaPodstawa } = await import("./isap-eli-mcp-server.js");
  const akty = { "DU/2001/298": { inForce: "NOT_IN_FORCE", repealDate: "2018-02-01", title: "Ustawa o BOR" }, "DU/1990/1": { inForce: "IN_FORCE" } };
  const pobierz = async (eli) => { if (!akty[eli]) throw new Error("ELI"); return akty[eli]; };
  const rozp = (...id) => ({ type: "Rozporządzenie", references: { "Podstawa prawna": id.map((x) => ({ id: x })) } });
  assert.strictEqual((await uchylonaPodstawa(rozp("DU/2001/298"), "2020-01-01", pobierz))?.[0].uchylona_od, "2018-02-01");
  assert.strictEqual(await uchylonaPodstawa(rozp("DU/2001/298"), "2018-01-31", pobierz), null, "przed uchyleniem podstawy");
  assert.strictEqual(await uchylonaPodstawa(rozp("DU/2001/298", "DU/1990/1"), "2020-01-01", pobierz), null, "jedna z podstaw obowiązuje");
  assert.strictEqual(await uchylonaPodstawa(rozp("DU/2001/298", "DU/2000/9"), "2020-01-01", pobierz), null, "stan podstawy nieznany");
  assert.strictEqual(await uchylonaPodstawa({ ...rozp("DU/2001/298"), type: "Ustawa" }, "2020-01-01", pobierz), null);
  console.log("OK: rozporządzenie pod uchyloną ustawą nie uchodzi za obowiązujące"); }

{ const { zwartyIndeks } = await import("./isap-eli-mcp-server.js");
  assert.strictEqual(zwartyIndeks("na podstawie art. 77 5 § 2\nustawy, art. 237 11a § 1, art. 67 18 , art. 237 [3] § 2"), "na podstawie art. 77[5] § 2\nustawy, art. 237[11a] § 1, art. 67[18] , art. 237[3] § 2");
  assert.strictEqual(zwartyIndeks("do 1000 m 3 oraz 0,5 m 3 /s; 15 m 2 ,"), "do 1000 m³ oraz 0,5 m³ /s; 15 m² ,");
  for (const s of ["art. 9 1 stycznia", "20 m 40 m\n3 Droga", "art. 5, 6 i 7", "art. 5 3 ) x"]) assert.strictEqual(zwartyIndeks(s), s);
  console.log("OK: indeks zapisany w PDF tylko ze spacją (art. innej ustawy, m³)"); }
