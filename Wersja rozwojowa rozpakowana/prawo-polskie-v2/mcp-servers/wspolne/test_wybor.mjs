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

// Autor zdania i zakres rozstrzygnięcia (wzór Leksio, 2026-12-09).
{
  const { roleUzasadnienia, sekcjeZRolami, zakresRozstrzygniecia } = await import("./wybor-tekstu.mjs");
  const u = ["UZASADNIENIE",
    "Wyrokiem z dnia 12 marca 2024 r. Sąd Okręgowy w Krakowie oddalił powództwo.",
    "Sąd Okręgowy ustalił, że umowa została zawarta w formie pisemnej.",
    "W skardze kasacyjnej powód zarzucił naruszenie art. 65 § 2 k.c.",
    "Pozwany wniósł o oddalenie skargi kasacyjnej.",
    "Strony pozostawały w sporze od 2019 r.",
    "Sąd Najwyższy zważył, co następuje:",
    "Skarga kasacyjna nie jest zasadna. Sąd Najwyższy rozpoznaje sprawę w granicach skargi kasacyjnej, z urzędu bierze pod uwagę jedynie nieważność postępowania.",
    "Kwestia przedawnienia nie była przedmiotem rozpoznania."].join("\n");
  const r = roleUzasadnienia(u, "Sąd Najwyższy");
  assert.equal(r.granica_akapit, 7);
  assert.equal(r.relacja_innej_instancji, "Wyrokiem z dnia 12 marca 2024 r. Sąd Okręgowy w Krakowie oddalił powództwo.\nSąd Okręgowy ustalił, że umowa została zawarta w formie pisemnej.");
  assert.equal(r.argumenty_stron, "W skardze kasacyjnej powód zarzucił naruszenie art. 65 § 2 k.c.\nPozwany wniósł o oddalenie skargi kasacyjnej.");
  assert.equal(r.bez_granicy, "UZASADNIENIE\nStrony pozostawały w sporze od 2019 r.");
  assert.ok(r.wlasne_rozwazania.startsWith("Sąd Najwyższy zważył") && r.wlasne_rozwazania.endsWith("przedmiotem rozpoznania."));
  // „Sąd Okręgowy zważył” przed granicą sądu orzekającego to relacja, nie własne rozważania SN.
  const r2 = roleUzasadnienia("UZASADNIENIE\nSąd Okręgowy zważył, że roszczenie jest przedawnione.\nSąd Najwyższy zważył, co następuje:\nTeza.", "Sąd Najwyższy");
  assert.equal(r2.granica_akapit, 3);
  assert.equal(r2.relacja_innej_instancji, "Sąd Okręgowy zważył, że roszczenie jest przedawnione.");
  // Bez jawnej granicy nic nie jest przypisane sądowi.
  const r3 = roleUzasadnienia("UZASADNIENIE\nPowód domagał się zapłaty.\nRoszczenie jest zasadne.", "Sąd Najwyższy");
  assert.equal(r3.wlasne_rozwazania, null);
  assert.equal(r3.bez_granicy, "UZASADNIENIE\nPowód domagał się zapłaty.\nRoszczenie jest zasadne.");
  // NSA i WSA: nazwa sądu orzekającego z karty CBOSA.
  assert.equal(roleUzasadnienia("x\nOrgan odmówił.\nWojewódzki Sąd Administracyjny zważył, co następuje:\nSkarga zasadna.", "Wojewódzki Sąd Administracyjny w Gliwicach").granica_akapit, 3);
  const z = zakresRozstrzygniecia("Sąd Najwyższy oddala skargę kasacyjną.", u);
  assert.deepEqual(z.granice.map((g) => g.akapit), [8, 9]);
  assert.match(z.granice[0].tekst, /w granicach skargi kasacyjnej/);
  assert.equal(zakresRozstrzygniecia("X", "Brak.").granice.length, 0);
  assert.equal(sekcjeZRolami({ sentencja: "S", uzasadnienie: u }, "Sąd Najwyższy").argumenty_stron.split("\n").length, 2);
  console.log("OK: autor zdania w uzasadnieniu i zakres rozstrzygnięcia");
}
