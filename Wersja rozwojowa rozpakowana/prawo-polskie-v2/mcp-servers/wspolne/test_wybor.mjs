// node wspolne/test_wybor.mjs
import assert from "node:assert/strict";
import { akapity, zakresyAkapitow, wybierz, sekcjeOrzeczenia, oddzielZdanieOdrebne, zastosujWybor, normalizuj } from "./wybor-tekstu.mjs";

const tekst = ["WYROK", "Sąd Najwyższy oddala skargę kasacyjną.", "U Z A S A D N I E N I E",
  "Powód domagał się zapłaty.", "Sąd Okręgowy uwzględnił powództwo.", "Działanie miało charakter odwe-", "tu wobec pracownika.",
  "Skarga kasacyjna nie jest zasadna.", "Zdanie odrębne", "Nie zgadzam się z większością."].join("\n");

assert.equal(akapity(tekst).length, 10);
assert.deepEqual(zakresyAkapitow("2-3,7,2", 10), [2, 3, 7]);
assert.equal(zakresyAkapitow("5-3", 10), null);
assert.equal(normalizuj("„odwe- tu”"), "odwetu");

const s = sekcjeOrzeczenia(tekst);
assert.equal(s.sentencja, "WYROK\nSąd Najwyższy oddala skargę kasacyjną.");
assert.ok(s.uzasadnienie.startsWith("U Z A S A D N I E N I E") && s.uzasadnienie.endsWith("nie jest zasadna."));
assert.equal(s.zdanie_odrebne, "Zdanie odrębne\nNie zgadzam się z większością.");
assert.equal(oddzielZdanieOdrebne("A\nZdanie odrębne sędziego X\nB").zdanie_odrebne, "Zdanie odrębne sędziego X\nB");
assert.equal(oddzielZdanieOdrebne("A").zdanie_odrebne, null);

// exact: brak (przeniesienie), normalized: trafienie przez granicę akapitu
let w = wybierz(tekst, { szukaj: ["odwetu"], otoczenie: 0 });
assert.equal(w.frazy[0].dopasowanie, null);
w = wybierz(tekst, { szukaj: ["odwetu", "zapłaty"], otoczenie: 0, tryb: "normalized" });
assert.deepEqual(w.frazy[0].akapity, [6, 7]);
assert.equal(w.frazy[1].dopasowanie, "exact");
assert.deepEqual(w.wyjatki.map((x) => [x.od, x.do, x.luka_przed]), [[4, 4, true], [6, 7, true]]);

w = wybierz(tekst, { akapity: "1-2" });
assert.deepEqual(w.wyjatki.map((x) => [x.od, x.do, x.luka_przed]), [[1, 2, false]]);
assert.ok(wybierz(tekst, { akapity: "x" }).blad);
assert.ok(wybierz(tekst, { akapity: "1-10", max: 30 }).ma_wiecej);

assert.equal(zastosujWybor(tekst, s, {}), null);
assert.deepEqual(zastosujWybor(tekst, { uzasadnienie: null }, { sekcja: "uzasadnienie" }), { sekcja: "uzasadnienie", brak_sekcji: true });
assert.equal(zastosujWybor(tekst, s, { sekcja: "sentencja" }).tekst, s.sentencja);
assert.deepEqual(zastosujWybor(tekst, s, { sekcja: "uzasadnienie", akapity: "2" }).wybor.wyjatki[0].tekst, "Powód domagał się zapłaty.");
console.log("OK: sekcje, akapity, frazy exact/normalized, luki, limit");
