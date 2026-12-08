// Test rozpoznania oznaczeń (bez sieci): node test_oznaczenie.mjs
import assert from "node:assert/strict";
const { rozpoznaj, eliPublikatora } = await import("./oznaczenie-mcp-server.js");
const P = [
  ["DU/1964/93", "isap_lookup", { eli: "DU/1964/93" }],
  ["Dz. U. z 2004 r. Nr 54, poz. 535", "isap_lookup", { eli: "DU/2004/535" }],
  ["M.P. 2023 poz. 5", "isap_lookup", { eli: "MP/2023/5" }],
  ["art. 16 ust 1 pkt 11 u.p.d.o.p.", "isap_tekst", { eli: "DU/1992/86", artykul: "16 ust. 1 pkt 11" }],
  ["art. 7 ustawy o VAT", "isap_tekst", { eli: "DU/2004/535", artykul: "7" }],
  ["art. 148 § 2 pkt 1 KK", "isap_tekst", { eli: "DU/1997/553", artykul: "148 § 2 pkt 1" }],
  ["II CSKP 89/26", "sn_sprawdz_sygnature", { sygnatura: "II CSKP 89/26" }],
  ["V ACa 12/24", "sp_sprawdz_sygnature", { sygnatura: "V ACa 12/24" }],
  ["I SA/Wa 12/20", "cbosa_sprawdz_sygnature", { sygnatura: "I SA/Wa 12/20" }],
  ["SK 3/20", "tk_sprawdz_sygnature", { sygnatura: "SK 3/20" }],
  ["KIO 1/24", "kio_sprawdz_sygnature", { sygnatura: "KIO 1/24" }],
  ["C-311/18", "eurlex_tsue", { sygnatura: "C-311/18" }],
  ["32016R0679", "eurlex_lookup", { celex: "32016R0679" }],
  ["skarga nr 43447/19", "etpcz_szukaj", { numer_skargi: "43447/19" }],
  ["0113-KDIPT2-3.4011.123.2020.1.MK", "eureka_sprawdz_sygnature", { sygnatura: "0113-KDIPT2-3.4011.123.2020.1.MK" }],
  ["KRS 0000123456", "krs_lookup", { numerKrs: "0000123456" }],
  ["NIP 526-104-08-28", "wl_sprawdz_nip", { nip: "5261040828" }],
];
for (const [t, narzedzie, args] of P) {
  const r = await rozpoznaj(t);
  assert.equal(r?.narzedzie, narzedzie, t);
  assert.deepEqual(r.args, args, t);
}
assert.equal(await rozpoznaj("zachowek darowizna"), null);
assert.equal(await rozpoznaj("NIP 5261040829"), null); // zła suma kontrolna
assert.match((await rozpoznaj("art. 1 XYZ")).blad, /Nie rozpoznano aktu/);
assert.equal((await rozpoznaj("art. 415 KC", "2020-01-01")).args.na_dzien, "2020-01-01");
assert.equal(eliPublikatora("Dz.U. 2024 poz. 100"), "DU/2024/100");
console.log(`test_oznaczenie: ${P.length + 5} OK`);
process.exit(0);
