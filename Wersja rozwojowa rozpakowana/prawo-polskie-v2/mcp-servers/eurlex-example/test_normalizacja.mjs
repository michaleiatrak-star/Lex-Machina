// ⛔ 2026-09-27j: fixture'y to PRAWDZIWE odpowiedzi Cellar SPARQL z 2026-09-27 (fixtures.json).
import { normalizujOdpowiedzEURLEX, budujZapytanieSparql, zwinUchylenia, uchylenieMimoStatusu, artykulUe, artykulyUe, punktyOrzeczeniaUe, wybierzPunkty, ORZECZENIE_UE_RE } from "./eurlex-mcp-server.js";
import assert from "node:assert";
import { readFileSync } from "node:fs";
const FX = JSON.parse(readFileSync(new URL("./fixtures.json", import.meta.url))); // 2026-12-08: dawne fixtures/cellar_*.json w jednym pliku (limit plików skilla)
const fx = (c) => FX[c];

{ const w = normalizujOdpowiedzEURLEX(fx("32016R0679"), "32016R0679");
  assert.strictEqual(w.status, "FOUND");
  assert.strictEqual(w.result.status_obowiazywania, "obowiazuje");
  assert.match(w.result.tytul_lub_nazwa, /^Rozporządzenie Parlamentu Europejskiego i Rady \(UE\) 2016\/679/);
  assert.strictEqual(w.result.koniec_obowiazywania, null);
  console.log("OK: RODO — obowiązuje, tytuł po polsku"); }

{ const w = normalizujOdpowiedzEURLEX(fx("31995L0046"), "31995L0046");
  assert.strictEqual(w.result.status_obowiazywania, "uchylony");
  assert.strictEqual(w.result.koniec_obowiazywania, "2018-05-24");
  assert.match(w.uwaga, /Nie powołuj jako prawa obowiązującego/);
  console.log("OK: dyrektywa 95/46 — uchylona, data końca, ostrzeżenie"); }

{ // Zgł. 2026-12-25: 32026R2648 — in-force 0, bez daty końca, daty wejścia/stosowania 2026-12-23…2029-06-24.
  const akt = (wejscia, end = "9999-12-31") => normalizujOdpowiedzEURLEX([{ title: { value: "Rozporządzenie X" }, inforce: { value: "0" },
    end: { value: end }, wejscia: { value: wejscia } }], "32026R2648");
  const nowy = akt("2028-12-24,2026-12-23,2029-06-24");
  assert.strictEqual(nowy.result.status_obowiazywania, "wszedl_w_zycie_sprawdz_stosowanie");
  assert.deepStrictEqual(nowy.result.daty_wejscia_w_zycie_i_stosowania, ["2026-12-23", "2028-12-24", "2029-06-24"]);
  assert.doesNotMatch(nowy.uwaga, /Nie powołuj/); assert.match(nowy.uwaga, /2028-12-24/);
  assert.strictEqual(akt("2999-01-01").result.status_obowiazywania, "jeszcze_nie_wszedl_w_zycie");
  assert.strictEqual(akt("1995-12-13", "2018-05-24").result.status_obowiazywania, "uchylony");
  console.log("OK: akt świeżo ogłoszony nie jest „uchylony”; z datą końca — jest"); }

{ const w = normalizujOdpowiedzEURLEX(fx("39999R9999"), "39999R9999");
  assert.strictEqual(w.status, "NOT_FOUND");
  console.log("OK: fikcyjny CELEX → NOT_FOUND"); }

{ // Regresja (zgł. 2026-10-07): jeden CELEX wyroku TSUE zwraca z Cellar dwa ?work — jeden
  // z tytułem PL, drugi bez. CELEX jest jednoznaczny → FOUND z wersji tytułowanej, nie AMBIGUOUS.
  const dwaWorki = [
    { work: { value: "http://publications.europa.eu/resource/cellar/4a1837dd" },
      title: { value: "Wyrok Trybunału (druga izba) z dnia 3 września 2026 r.#BdM Banca SpA przeciwko Komisji Europejskiej.#Sprawa C-145/24 P." },
      inforce: { value: "true" } },
    { work: { value: "http://publications.europa.eu/resource/cellar/507eb501" } }
  ];
  const w = normalizujOdpowiedzEURLEX(dwaWorki, "62024CJ0145");
  assert.strictEqual(w.status, "FOUND");
  assert.match(w.result.tytul_lub_nazwa, /BdM Banca/);
  assert.match(w.uwaga, /pominięto/);
  const amb = normalizujOdpowiedzEURLEX([
    { work: { value: "x" }, title: { value: "Akt A" } },
    { work: { value: "y" }, title: { value: "Akt B" } }
  ], "62024CJ0145");
  assert.strictEqual(amb.status, "AMBIGUOUS");
  assert.strictEqual(amb.kandydaci.length, 2);
  console.log("OK: CELEX z duplikatem bez tytułu → FOUND; dwa tytułowane → AMBIGUOUS"); }

{ assert.match(budujZapytanieSparql("32016R0679"), /"32016R0679"\^\^xsd:string/);
  assert.throws(() => budujZapytanieSparql('3" } ; DROP'), /Niepoprawny numer CELEX/);
  console.log("OK: literał typowany; wstrzyknięcie odrzucone"); }

{ // Zgł. 2026-11-13: 561/2006 — tytuł PL w Cellar kończy się „- Deklaracja”, a dzieło ma dwie daty końca
  // (2014-02-28 i 9999-12-31). MAX(?e) daje 9999 → brak końca; tytul_aktu bez deklaracji.
  const w = normalizujOdpowiedzEURLEX(fx("32006R0561"), "32006R0561");
  assert.strictEqual(w.status, "FOUND");
  assert.strictEqual(w.result.status_obowiazywania, "obowiazuje");
  assert.strictEqual(w.result.koniec_obowiazywania, null);
  assert.match(w.result.tytul_aktu, /561\/2006/); assert.doesNotMatch(w.result.tytul_aktu, /Deklaracja/);
  assert.match(w.result.tekst_url_cellar, /resource\/celex\/32006R0561$/);
  const sprzeczny = normalizujOdpowiedzEURLEX([{ ...fx("32006R0561")[0], end: { value: "2014-02-28" } }], "32006R0561");
  assert.strictEqual(sprzeczny.result.koniec_obowiazywania, null); assert.match(sprzeczny.uwaga_daty, /2014-02-28/);
  console.log("OK: 561/2006 — obowiązuje, bez fałszywej daty końca, tytuł bez deklaracji"); }

{ // eurlex_tekst: artykuł z elementu id="art_N" i (starsze teksty) od tytułu do następnego artykułu / załącznika.
  const nowy = '<div class="eli-subdivision" id="art_10"><p class="title-article-norm">Artykuł 10</p><div><p>4. Przedsiębiorstwa, nadawcy, spedytorzy … zapewniają, że uzgodnione harmonogramy są zgodne z niniejszym rozporządzeniem.</p></div></div><div class="eli-subdivision" id="art_11"><p>Artykuł 11</p></div>';
  assert.match(artykulUe(nowy, "10"), /^Artykuł 10\n4\. Przedsiębiorstwa, nadawcy, spedytorzy/);
  assert.deepStrictEqual(artykulyUe(nowy), ["10", "11"]);
  const stary = '<p class="ti-art">Artykuł 28</p><p>1. Jeżeli przetwarzanie ma być dokonywane w imieniu administratora…</p><p class="ti-art">Artykuł 29</p><p>Inny.</p>';
  assert.match(artykulUe(stary, "art. 28"), /^Artykuł 28\n1\. Jeżeli przetwarzanie/); assert.doesNotMatch(artykulUe(stary, "28"), /Inny/);
  assert.strictEqual(artykulUe(stary, "99"), null);
  console.log("OK: eurlex_tekst — wycięcie artykułu (nowy i stary układ), brak artykułu → null"); }

console.log("\nWSZYSTKIE TESTY JEDNOSTKOWE (bez sieci) PRZESZŁY");

// ── eurlex_tsue: PRAWDZIWE odpowiedzi Cellar SPARQL (2026-09-28) ─────────────────────────────────
import { normalizujTsue, sygnaturaNaCelex, celexNaSygnature, zapytanieTsue } from "./eurlex-mcp-server.js";
{ const T = FX.tsue;
  assert.deepStrictEqual(sygnaturaNaCelex("C-131/12").slice(0, 3), ["62012CJ0131", "62012CO0131", "62012CC0131"]);
  assert.deepStrictEqual(sygnaturaNaCelex("T-604/18"), ["62018TJ0604", "62018TO0604"]);
  assert.strictEqual(sygnaturaNaCelex("131/85")[0], "61985CJ0131");
  assert.strictEqual(celexNaSygnature("62012CJ0131"), "C-131/12");
  const w = normalizujTsue(T["C-131/12"], { tryb: "id" });
  assert.strictEqual(w.status, "FOUND"); assert.strictEqual(w.result.identyfikator, "C-131/12");
  assert.strictEqual(w.result.rodzaj, "wyrok"); assert.strictEqual(w.result.ecli, "ECLI:EU:C:2014:317");
  assert.match(w.result.strony, /^Google Spain/); assert.ok(w.powiazane.some((x) => x.rodzaj === "opinia rzecznika generalnego"));
  const d = normalizujTsue(T["C-260/18"], { tryb: "id" });
  assert.match(d.result.strony, /Dziubak/); assert.strictEqual(d.result.data_publikacji_lub_wyroku, "2019-10-03");
  assert.strictEqual(normalizujTsue(T["C-9999/12"], { tryb: "id" }).status, "NOT_FOUND");
  const f = normalizujTsue(T["fraza_93/13_2026"], { tryb: "fraza" });
  assert.ok(f.kandydaci.every((k) => k.rola === "KANDYDAT" && k.identyfikator.startsWith("C-")));
  assert.strictEqual(new Set(f.kandydaci.map((k) => k.celex)).size, f.kandydaci.length, "bez duplikatów");
  assert.match(zapytanieTsue({ ecli: "ECLI:EU:C:2014:317" }), /"ECLI:EU:C:2014:317"\^\^xsd:string/, "ECLI typowany");
  assert.throws(() => zapytanieTsue({ ecli: 'x" } DROP' }), /Niepoprawny ECLI/);
  console.log("OK: TSUE — sygnatura↔CELEX, wyrok + opinia RG, sprawa polska, NOT_FOUND, fraza bez duplikatów, ECLI typowany");
  console.log("\nWSZYSTKIE TESTY eurlex_tsue PRZESZŁY"); }

{ // 2026-12-09: wyrok TSUE po urzędowych punktach. Fixture: prawdziwy tekst Cellar C-131/12, punkty 1-3 i 99-100.
  const o = punktyOrzeczeniaUe(fx("tsue_tekst_62012CJ0131"));
  assert.deepStrictEqual(o.punkty.map((p) => p.nr), [1, 2, 3, 99, 100]);
  assert.match(o.punkty[0].tekst, /^Niniejszy wniosek o wydanie orzeczenia w trybie prejudycjalnym/);
  assert.match(o.naglowek, /wydaje następujący\nWyrok$/);
  assert.ok(o.naglowki.some((n) => n.przed_punktem === 100 && n.tekst === "W przedmiocie kosztów"));
  assert.match(o.sentencja, /^Z powyższych względów Trybunał \(wielka izba\) orzeka, co następuje:/);
  assert.ok(!o.punkty.at(-1).tekst.includes("orzeka, co następuje"), "sentencja poza punktem 100");
  assert.ok(!o.punkty.at(-1).tekst.includes("Podpisy") && !o.punkty.at(-1).tekst.includes("Język postępowania"), "bez podpisów i przypisów");
  const w = wybierzPunkty(o.punkty, { punkty: "2-3,50,99", szukaj: ["koszt"], otoczenie: 0 });
  assert.deepStrictEqual(w.wyjatki.map((x) => [x.od, x.do, x.luka_przed]), [[2, 3, true], [99, 100, true]]);
  assert.deepStrictEqual(w.brak_punktow, [50]); assert.strictEqual(w.numeracja_z_lukami, true);
  assert.deepStrictEqual(w.frazy[0].punkty, [100]);
  assert.match(wybierzPunkty(o.punkty, { punkty: "x" }).blad, /Błędny zapis punktów/);
  assert.strictEqual(punktyOrzeczeniaUe("<p>Bez numeracji</p>").punkty.length, 0);
  assert.ok(ORZECZENIE_UE_RE.test("62012CJ0131") && !ORZECZENIE_UE_RE.test("32016R0679"));
  console.log("OK: TSUE punkty — numeracja urzędowa, luki, nagłówki sekcji, sentencja osobno, bez przypisów"); }

import { celexTraktatu, celexPoprawny, wybierzKonsolidacje, sumaWierszy, zmianyDoDnia } from "./eurlex-mcp-server.js";
{ assert.deepStrictEqual(celexTraktatu("TFUE"), { celex: "12016E/TXT", nazwa: "Traktat o funkcjonowaniu Unii Europejskiej" });
  assert.strictEqual(celexTraktatu("Traktat o Unii Europejskiej").celex, "12016M/TXT");
  assert.strictEqual(celexTraktatu("Karty praw podstawowych UE").celex, "12016P/TXT");
  assert.strictEqual(celexTraktatu("KPP").celex, "12016P/TXT");
  assert.strictEqual(celexTraktatu("32016R0679"), null);
  assert.strictEqual(celexTraktatu("traktat akcesyjny"), null);
  assert.ok(celexPoprawny("12016E/TXT") && celexPoprawny("02016E/TXT-20200301") && celexPoprawny("32016R0679"));
  assert.ok(!celexPoprawny("12016E/TXT/../x"));
  console.log("OK: traktaty i Karta po nazwie → CELEX z /TXT"); }

{ const l = ["02008L0048-20110611", "02008L0048-20141128", "02008L0048-20080522", "02008L0048-20270101"];
  assert.strictEqual(wybierzKonsolidacje(l, "20120101"), "02008L0048-20110611");
  assert.strictEqual(wybierzKonsolidacje(l, "20261221"), "02008L0048-20141128");
  assert.strictEqual(wybierzKonsolidacje(l, "20080101"), null);
  assert.strictEqual(wybierzKonsolidacje(["02016E/TXT-20200301", "02016E/TXT-20160501"], "20200101"), "02016E/TXT-20160501");
  // Konsolidacja innego aktu (uchylonej dyrektywy 95/46) nie jest konsolidacją RODO.
  assert.strictEqual(wybierzKonsolidacje(["01995L0046-20180525"], "20261221", "32016R0679"), null);
  assert.strictEqual(wybierzKonsolidacje(["01995L0046-20180525", "02016R0679-20160504"], "20261221", "32016R0679"), "02016R0679-20160504");
  assert.strictEqual(wybierzKonsolidacje(["02016E/TXT-20190501"], "20200101", "12016E/TXT"), "02016E/TXT-20190501");
  const z = [{ celex: "A", data: "2025-01-10", wejscie_w_zycie: "2025-03-01" }, { celex: "B", data: "2025-02-01", wejscie_w_zycie: "2026-01-01" }, { celex: "C", data: "2025-04-01", wejscie_w_zycie: null }];
  assert.deepStrictEqual(zmianyDoDnia(z, "2025-06-01").map((x) => x.celex), ["A", "C"]);
  assert.strictEqual(zmianyDoDnia(z, null).length, 3);
  console.log("OK: akt UE na dzień — konsolidacja ze stanem na ten dzień, zmiany w życie do tego dnia"); }

{ const w = (cx) => ({ cx: { type: "literal", value: cx } });
  const suma = sumaWierszy([[w("02014R0536-20220131")], [], [w("02014R0536-20221205"), w("02014R0536-20220131")]]);
  assert.strictEqual(suma.length, 2);
  assert.strictEqual(wybierzKonsolidacje(suma.map((r) => r.cx.value), "20261225", "32014R0536"), "02014R0536-20221205");
  console.log("OK: kopie Cellar o różnej świeżości — suma odpowiedzi, najnowsza konsolidacja"); }

// Zmierzone 2026-12-25: 32008L0048 ma w Cellar in-force = 1, a 32023L2225 uchyla ją od 2026-11-20 (dwie adnotacje).
{ const w = (cx, od, typ = "wprost") => ({ cx: { value: cx }, typ: { value: typ }, ...(od ? { od: { value: od } } : {}) });
  const u = zwinUchylenia([w("32023L2225", null), w("32023L2225", "2026-11-20"), w("32023L2225", null)]);
  assert.deepStrictEqual(u, [{ celex: "32023L2225", sposob: "wprost", od: "2026-11-20" }]);
  const dzis = uchylenieMimoStatusu(u, "2026-12-25", "2023-12-30");
  assert.strictEqual(dzis.stan, "uchylony_sprawdz_zakres"); assert.match(dzis.uwaga, /32023L2225 od 2026-11-20/); assert.match(dzis.uwaga, /przepisy przejściowe/);
  const przed = uchylenieMimoStatusu(u, "2026-11-19", "2023-12-30");
  assert.strictEqual(przed.stan, null); assert.match(przed.uwaga, /^Uchylenie w przyszłości/);
  // 2658/87: konsolidacje po dacie „uchylenia” z 1994 r. — akt obowiązuje, uchylenie było częściowe.
  assert.strictEqual(uchylenieMimoStatusu(zwinUchylenia([w("31992R2913", "1994-01-01")]), "2026-12-25", "2026-01-01"), null);
  assert.strictEqual(uchylenieMimoStatusu(zwinUchylenia([w("32099R0001", null, "dorozumiane")]), "2026-12-25"), null);
  assert.strictEqual(uchylenieMimoStatusu([], "2026-12-25"), null);
  console.log("OK: uchylenie wprost mimo statusu „obowiązuje” w Cellar — ostrzeżenie, daty przyszłe, uchylenie częściowe"); }
