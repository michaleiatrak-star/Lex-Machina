// Testy offline konektora SN (bez sieci): rozpoznanie błędu sesji snproxy, koperta com_ajax, rekordy.
// Pełny przebieg po sieci: ../test_poprawnosci.mjs.
import { bladSn, rekordy, ERR_SESJA_SN, normalizujSygnature } from "./sn-mcp-server.js";
import assert from "node:assert";

// 1. „Brak tokenu” i pokrewne = błąd SESJI → kierowane w ścieżkę weryfikacji (BlokadaSn), nie martwy ERROR.
//    Regresja zgł. 2026-10-07: sygnatura dawała ERROR „sn.pl zgłosił błąd: Brak tokenu” bez fallbacku.
for (const msg of ["Brak tokenu", "Brak tokenu sesji", "Sesja wygasła", "Zaloguj się", "Wymagana weryfikacja (captcha)"]) {
  assert.ok(ERR_SESJA_SN.test(msg), `powinno być błędem sesji: ${msg}`);
}
// Błąd merytoryczny zapytania NIE jest błędem sesji → zostaje zwykłym ERROR.
for (const msg of ["Nieprawidłowy parametr sygnatura", "Błąd bazy danych", "Zbyt długie zapytanie"]) {
  assert.ok(!ERR_SESJA_SN.test(msg), `nie powinno być błędem sesji: ${msg}`);
}
console.log("OK: ERR_SESJA_SN — token/sesja/weryfikacja = sesja; błąd zapytania = zwykły ERROR");

// 2. Koperta com_ajax z błędem (różne głębokości) rozpoznawana przez bladSn; rekord nie jest błędem.
assert.strictEqual(bladSn({ error: "Brak tokenu" }), "Brak tokenu");
assert.strictEqual(bladSn({ data: { error: "Brak tokenu" } }), "Brak tokenu");
assert.strictEqual(bladSn([{ error: "Sesja wygasła" }]), "Sesja wygasła");
assert.strictEqual(bladSn({ data: [{ sygnatura_sprawy: "III CZP 25/11" }] }), null);
console.log("OK: bladSn — koperta błędu na różnych głębokościach; rekord nie jest błędem");

// 3. rekordy z różnych kształtów opakowania com_ajax.
const rec = { sygnatura_sprawy: "III CZP 25/11", data_wydania: "2011-05-10T00:00:00", forma_orzeczenia: "uchwała SN", id: "42" };
assert.deepStrictEqual(rekordy({ data: [rec] }), [rec]);
assert.deepStrictEqual(rekordy({ data: { data: [rec] } }), [rec]);
assert.deepStrictEqual(rekordy(rec), [rec]);
assert.strictEqual(normalizujSygnature("iii  czp  25 / 11").toUpperCase(), "III CZP 25/11");
console.log("OK: rekordy — opakowania com_ajax; normalizacja sygnatury");

// 4. Okno źródła: zakres adresów, weryfikacja w toku ≠ brak danych, odczyt po weryfikacji, stronicowanie.
const { dozwolonyAdres, otworzOknoZrodla, odczytajOknoZrodla } = await import("./okno-zrodla.mjs");
for (const u of ["https://bip.brpo.gov.pl/pl", "https://rf.gov.pl/", "https://www.sn.pl/pl"]) assert.ok(dozwolonyAdres(u), u);
for (const u of ["http://rf.gov.pl/", "https://rf.gov.pl.evil.com/", "https://a:b@rf.gov.pl/", "https://evilgov.pl/", "file:///etc/passwd", "https://127.0.0.1/", "x"]) assert.ok(!dozwolonyAdres(u), u);
let strona = { url: "https://rf.gov.pl/", tytul: "", gotowa: true, html: "<title>Just a moment...</title>", tekst: "Sprawdzamy przeglądarkę", linki: [] };
let zamkniete = 0;
const cdp = { wyslij: async (m, p) => m === "Target.getTargets" ? { targetInfos: [{ type: "page", targetId: "1", url: strona.url }] }
  : m === "Runtime.evaluate" ? { result: { value: p.expression.startsWith("void") ? undefined : strona } } : { sessionId: "s" } };
const deps = { znajdz: () => "/usr/bin/chromium", uruchom: async () => ({ cdp, czyDziala: () => zamkniete === 0, zamknij: async () => { zamkniete += 1; } }) };
assert.strictEqual((await odczytajOknoZrodla()).powod, "OKNO_ZAMKNIETE");
assert.strictEqual((await otworzOknoZrodla("https://example.com/")).status, "OUT_OF_SCOPE");
assert.strictEqual((await otworzOknoZrodla("https://rf.gov.pl/", {}, { ...deps, znajdz: () => null })).powod, "BRAK_PRZEGLADARKI");
assert.strictEqual((await otworzOknoZrodla("https://rf.gov.pl/", {}, deps)).powod, "OKNO_OTWARTE");
assert.strictEqual((await odczytajOknoZrodla()).powod, "WERYFIKACJA_NIEUKONCZONA");
strona = { ...strona, html: "<title>Rzecznik</title>", tytul: "Rzecznik", tekst: "Istotny pogląd w sprawie ".repeat(100) };
const w1 = await odczytajOknoZrodla({ limit: 1000 });
assert.deepStrictEqual([w1.status, w1.tresc.length, w1.tresc_kompletna], ["FOUND", 1000, false]);
const w2 = await odczytajOknoZrodla({ offset: 1000, limit: 50000, zamknij: true });
assert.strictEqual(w1.tresc + w2.tresc, strona.tekst);
assert.strictEqual(zamkniete, 1);
console.log("OK: okno źródła — zakres adresów, PENDING w trakcie weryfikacji, odczyt stronicowany");

console.log("\nWSZYSTKIE TESTY SN (offline) PRZESZŁY");
