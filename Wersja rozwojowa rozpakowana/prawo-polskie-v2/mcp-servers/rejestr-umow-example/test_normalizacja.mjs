// Testy offline Centralnego Rejestru Umów JSFP. Kształt odpowiedzi i pułapki wg jamarpl21/prawo-pl-eli
// (prawo-pl-rejestr-umow, api.md, pomiary 2026-07..11-13); bez sieci.
import assert from "node:assert";
import { budujZapytanie, normalizujListe, normalizujUmowe, zapytaj, UMOWA_URL } from "./rejestr-umow-mcp-server.js";

{ const b = budujZapytanie({ fraza: "sprzątanie", nip: "896-000-54-08", rola: "wykonawca", status: "Aktywna", rodzajZmiany: "TSU02", nieznane: "x" });
  assert.deepStrictEqual(b, { menuGlowne: { przedmiotUmowy: "sprzątanie", statusUmowy: "Aktywna" }, inneStronyUmowy: { nip: "8960005408" }, zmianyUmowy: { rodzajZmiany: "TSU02" } });
  assert.deepStrictEqual(budujZapytanie({ regon: "000001301" }), { jsfp: { regon: "000001301" } });
  console.log("OK: body tylko z pól znanych API; NIP same cyfry; rola → sekcja; zmianyUmowy na najwyższym poziomie"); }

{ assert.strictEqual(normalizujListe({ content: [], totalMatchingElements: 0 }, { strona: 1, limit: 20, filtr: true }).status, "NOT_FOUND");
  const okno = normalizujListe({ content: [], totalMatchingElements: 10000 }, { strona: 501, limit: 20, filtr: true });
  assert.strictEqual(okno.status, "OUT_OF_SCOPE"); assert.match(okno.uwaga, /oknem API/);
  assert.strictEqual(normalizujListe({ content: [], totalMatchingElements: 30 }, { strona: 3, limit: 20, filtr: true }).status, "OUT_OF_SCOPE");
  const w = normalizujListe({ content: [{ idUmowy: "a1b2c3d4-0000-4000-8000-000000000001", nazwa: "Uniwersytet Wrocławski", regon: "000001301",
    przedmiotUmowy: "Sprzątanie", wartoscPrzedmiotuUmowy: 4443.09, dataZawarciaUmowy: "01.07.2026", statusUmowy: "Aktywna" }], totalMatchingElements: 11076, totalElements: 10000 },
    { strona: 1, limit: 20, filtr: true });
  assert.strictEqual(w.liczba_trafien, 11076); assert.match(w.uwaga, /10 000/); assert.match(w.uwaga, /waluty/);
  assert.strictEqual(w.kandydaci[0].url_zrodlowy, UMOWA_URL("a1b2c3d4-0000-4000-8000-000000000001"));
  console.log("OK: zero / poza zbiorem / poza oknem rozróżnione; total = totalMatchingElements; wartość bez waluty"); }

{ const u = normalizujUmowe({ idUmowy: "a1b2c3d4-0000-4000-8000-000000000002",
    podstawoweDane: { statusUmowy: "Aktywna", numerUmowy: "12/2026", dataZawarciaUmowy: "02.07.2026" },
    szczegolyUmowy: { przedmiotUmowy: "Dostawa", wartoscPrzedmiotu: 534070 },
    stronyUmowy: [{ rodzaj: "JSFP", nazwa: "PSSE w Radomiu" }, { rodzaj: "Przedsiębiorca", nazwa: "Zeta" }, { rodzaj: "Przedsiębiorca", nazwa: "Alfa" }],
    zmianyUmowy: [{ rodzajZmiany: "Aneks do umowy", dataZmiany: "10.08.2026", komentarz: "zmianie uległa wartość umowy na kwotę 608 667,40 zł" },
      { rodzajZmiany: "Rozwiązanie", dataZmiany: "01.09.2026" }] });
  assert.strictEqual(u.result.zamawiajacy.nazwa, "PSSE w Radomiu");
  assert.deepStrictEqual(u.result.pozostale_strony.map((s) => s.nazwa), ["Alfa", "Zeta"]);
  assert.match(u.uwaga, /status „Aktywna”, choć wpisano zmianę „Rozwiązanie”/); assert.match(u.uwaga, /Aneks zmieniał wartość/);
  console.log("OK: zamawiający pierwszy, pozostałe strony posortowane; status sprzeczny ze zmianą i aneks wartości ostrzeżone"); }

{ let n = 0; const czekania = [];
  const fetcher = async () => (++n < 3 ? new Response("", { status: 429 }) : new Response(JSON.stringify({ content: [], totalMatchingElements: 0 }), { status: 200 }));
  const r = await zapytaj("/agreements/search?offset=0&limit=1", { method: "POST", body: "{}" }, { fetcher, czekaj: async (ms) => czekania.push(ms) });
  assert.strictEqual(r.status, 200); assert.deepStrictEqual(czekania, [2000, 4000]);
  const blok = async () => new Response('<html><script src="/_Incapsula_Resource?x=1"></script>Request unsuccessful. Incapsula incident</html>', { status: 200 });
  await assert.rejects(zapytaj("/agreement/x", {}, { fetcher: blok }), /ochrona przed botami/);
  const spa = async () => new Response("<!doctype html><app-root></app-root>", { status: 200 });
  await assert.rejects(zapytaj("/cokolwiek", {}, { fetcher: spa }), /HTML zamiast danych JSON/);
  console.log("OK: 429 ponawiane po 2 i 4 s; strona Imperva i HTML SPA = błąd, nie wynik"); }

console.log("\nWSZYSTKIE TESTY JEDNOSTKOWE (bez sieci) PRZESZŁY");
