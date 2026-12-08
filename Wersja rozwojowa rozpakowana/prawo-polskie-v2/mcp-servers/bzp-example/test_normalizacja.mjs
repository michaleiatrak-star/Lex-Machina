// Testy offline konektora BZP (e-Zamówienia). Zachowanie API zmierzone 2026-12-08.
import assert from "node:assert";
import { parametry, kodWoj, karta, szukaj, tekstHtml } from "./bzp-mcp-server.js";

{ const p = parametry({ przedmiot: " termomodernizacja ", cpv: "45321000-3", zamawiajacy: "Gmina", wojewodztwo: "pomorskie", nip: "123", dataDo: "2026-12-05" }, "2026-11-01");
  assert.strictEqual(p.get("NoticeType"), "ContractNotice"); assert.strictEqual(p.get("OrderObject"), "termomodernizacja");
  assert.strictEqual(p.get("CpvCode"), "45321000"); assert.strictEqual(p.get("OrganizationProvince"), "PL22");
  assert.strictEqual(p.get("PageSize"), "100"); assert.ok(!p.has("OrganizationNationalId") && !p.has("PageNumber"), "pola ignorowane przez API nie są wysyłane");
  assert.strictEqual(kodWoj("Województwo śląskie"), "PL24"); assert.strictEqual(kodWoj("pl14"), "PL14"); assert.strictEqual(kodWoj("xx"), null);
  console.log("OK: parametry tylko z filtrów działających po stronie serwera; CPV bez cyfry kontrolnej; województwo → PLnn"); }

{ const ogl = (n, d) => ({ noticeNumber: `2026/BZP 0000${n}/01`, bzpNumber: `2026/BZP 0000${n}`, publicationDate: `${d}T10:00:00Z`, orderObject: `Zamówienie ${n}` });
  const odp = [Array.from({ length: 100 }, (_, i) => ogl(i, i < 50 ? "2026-11-02" : "2026-11-03")), [ogl(99, "2026-11-03"), ogl(100, "2026-11-04")]];
  let i = 0; const zapytania = [];
  const fetcher = async (url) => { zapytania.push(url); const d = odp[Math.min(i++, 1)]; return { status: 200, text: async () => JSON.stringify(d) }; };
  const r = await szukaj({ dataOd: "2026-11-01", dataDo: "2026-11-30" }, { fetcher, czekaj: async () => {} });
  assert.strictEqual(r.lista.length, 101, "duplikat z nakładającego się okna usunięty"); assert.strictEqual(r.obciete, false);
  assert.match(zapytania[1], /PublicationDateFrom=2026-11-03/);
  let n = 0;
  const f503 = async () => (n++ < 1 ? { status: 503, text: async () => "<html>503</html>" } : { status: 200, text: async () => "[]" });
  assert.deepStrictEqual((await szukaj({ dataOd: "2026-11-01", dataDo: "2026-11-02" }, { fetcher: f503, czekaj: async () => {} })).lista, []);
  console.log("OK: brak stronicowania obchodzony przesunięciem daty, duplikaty usunięte; 503 ponowione"); }

{ const k = karta({ bzpNumber: "2026/BZP 00552341", noticeNumber: "2026/BZP 00552341/01", noticeType: "ContractNotice", orderType: "Works",
    orderObject: "Termomodernizacja  budynku", objectId: "08df4721-cbf1-31e3-7343-eb000163b7d3", publicationDate: "2026-11-20T08:00:00Z",
    htmlBody: "<h2>SEKCJA I</h2><p>Zamawiający&nbsp;Gmina</p>" }, true);
  assert.strictEqual(k.rodzaj_ogloszenia, "ogłoszenie o zamówieniu"); assert.strictEqual(k.rodzaj_zamowienia, "roboty budowlane");
  assert.strictEqual(k.tytul_lub_nazwa, "Termomodernizacja budynku"); assert.match(k.url_zrodlowy, /notice-details\/id\/08df4721/);
  assert.strictEqual(k.tresc, "SEKCJA I\nZamawiający Gmina"); assert.strictEqual(tekstHtml("a&amp;b&#8211;c"), "a&b–c");
  console.log("OK: karta ogłoszenia, adres szczegółów, treść HTML → tekst"); }
console.log("\nWSZYSTKIE TESTY bzp PRZESZŁY");
