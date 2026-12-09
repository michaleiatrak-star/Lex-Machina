#!/usr/bin/env node
// oznaczenie-mcp-server.js — jedno wejście dla każdego oznaczenia (2026-12-08, wzór Leksio lookup_citation).
// Rozpoznaje rodzaj oznaczenia (ELI, publikator Dz.U./M.P., przepis ze skrótem aktu, sygnatura SN / sądu
// powszechnego / NSA-WSA / TK / KIO, interpretacja KIS, decyzja UODO, sprawa TSUE, CELEX, skarga ETPCz,
// KRS, NIP) i wywołuje narzędzie właściwego konektora Lex Machina w tym samym procesie. `powiazane`
// dokłada orzeczenia powołujące przepis (saos_przepis) albo cytujące orzeczenie (saos_cytator).
// Wynik konektora przechodzi bez zmian w polu `wynik`: statusy i zastrzeżenia (np. CBOSA 🟨 bez awansu,
// OUT_OF_SCOPE) pozostają te same co przy bezpośrednim wywołaniu.
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { realpathSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { owinSerwer, pozostalyBudzet } from "../wspolne/budzet.mjs";

// Skróty aktów → ELI publikacji pierwotnej (isap_tekst przechodzi sam do aktualnego t.j.).
// Każda pozycja sprawdzona isap_lookup 2026-12-08 (tytuł zgodny, status FOUND).
export const AKTY = {
  KC: "DU/1964/93", KPC: "DU/1964/296", KRO: "DU/1964/59", KK: "DU/1997/553", KPK: "DU/1997/555",
  KKW: "DU/1997/557", KW: "DU/1971/114", KPW: "DU/2001/1148", KKS: "DU/1999/930", KP: "DU/1974/141",
  KSH: "DU/2000/1037", KPA: "DU/1960/168", PPSA: "DU/2002/1270", OP: "DU/1997/926", PIT: "DU/1991/350",
  CIT: "DU/1992/86", VAT: "DU/2004/535", KONSTYTUCJA: "DU/1997/483", PZP: "DU/2019/2019", PB: "DU/1994/414",
  UODO: "DU/2018/1000", UOKIK: "DU/2007/331", PU: "DU/2003/535", PR: "DU/2015/978", UPK: "DU/2014/827",
  USUS: "DU/1998/887", UWL: "DU/1994/388", UOPL: "DU/2001/733", PRADW: "DU/1982/124", URP: "DU/1982/145",
  UKSC: "DU/2005/1398", UGN: "DU/1997/741", USG: "DU/1990/95", PRAUT: "DU/1994/83", UZNK: "DU/1993/211",
  PRBANK: "DU/1997/939", PRWEKS: "DU/1936/282", PCC: "DU/2000/959", UPOL: "DU/1991/31", AML: "DU/2018/723",
  KSC: "DU/2018/1560",
};
// Warianty zapisu (po usunięciu kropek i spacji, wielkie litery) → klucz AKTY.
const ALIASY = {
  KODEKSCYWILNY: "KC", KODEKSUCYWILNEGO: "KC", KODEKSPOSTEPOWANIACYWILNEGO: "KPC", KODEKSUPOSTEPOWANIACYWILNEGO: "KPC",
  KODEKSKARNY: "KK", KODEKSUKARNEGO: "KK", KODEKSPRACY: "KP", KODEKSUPRACY: "KP", KRIO: "KRO",
  UPDOF: "PIT", USTAWYOPIT: "PIT", UPDOP: "CIT", USTAWYOCIT: "CIT", UPTU: "VAT", USTAWYOVAT: "VAT",
  ORDYNACJIPODATKOWEJ: "OP", KONSTYTUCJI: "KONSTYTUCJA", KONSTYTUCJIRP: "KONSTYTUCJA", KONSTYTUCJARP: "KONSTYTUCJA",
  UPZP: "PZP", PRZAMPUBL: "PZP", PRBUD: "PB", PRAWABUDOWLANEGO: "PB", UOKIK: "UOKIK", UOKK: "UOKIK",
  PRUPADL: "PU", PRRESTR: "PR", UPRAWKONS: "UPK", USUS: "USUS", USUSP: "USUS", UWL: "UWL", UOPL: "UOPL",
  PRADW: "PRADW", URP: "URP", UKSC: "UKSC", UGN: "UGN", USG: "USG", UPRAUT: "PRAUT", PRAUT: "PRAUT",
  UZNK: "UZNK", PRBANK: "PRBANK", PRWEKS: "PRWEKS", UPCC: "PCC", UPOL: "UPOL", UPPPIFT: "AML",
  UVAT: "VAT", UPIT: "PIT", UCIT: "CIT", UPDOFIZ: "PIT", UKSH: "KSH", UODO2018: "UODO", UPZP2019: "PZP",
};
const klucz = (t) => String(t ?? "").normalize("NFKC").replace(/[.\s]/g, "").replace(/^(USTAWY|USTAWA)O/i, "U").toUpperCase()
  .replace(/Ą/g, "A").replace(/Ć/g, "C").replace(/Ę/g, "E").replace(/Ł/g, "L").replace(/Ń/g, "N").replace(/Ó/g, "O")
  .replace(/Ś/g, "S").replace(/[ŹŻ]/g, "Z");
export function eliSkrotu(tekst) {
  const k = klucz(tekst);
  const a = AKTY[k] ? k : ALIASY[k] ?? null;
  return a ? { skrot: a, eli: AKTY[a] } : null;
}

/** ELI z powołania publikatora („Dz.U. 2024 poz. 100”, „Dz. U. z 2004 r. Nr 54, poz. 535”, „M.P. 2023 poz. 5”). */
export function eliPublikatora(t) {
  const m = /\b(Dz\.?\s*U\.?|M\.?\s*P\.?)\s*(?:z\s*)?(\d{4})\s*(?:r\.?)?\s*,?\s*(?:Nr\s*\d+\s*,?\s*)?poz\.?\s*(\d{1,5})\b/iu.exec(t);
  if (!m) return null;
  return `${/^M/i.test(m[1]) ? "MP" : "DU"}/${m[2]}/${Number(m[3])}`;
}

const NIP_WAGI = [6, 5, 7, 2, 3, 4, 5, 6, 7];
const nipPoprawny = (n) => n.length === 10 && NIP_WAGI.reduce((s, w, i) => s + w * Number(n[i]), 0) % 11 === Number(n[9]);

/** Rozpoznanie oznaczenia → { rodzaj, serwer, narzedzie, args, powiazane? } albo null. */
export async function rozpoznaj(oznaczenie, naDzien) {
  const t = String(oznaczenie ?? "").normalize("NFKC").replace(/\s+/g, " ").trim();
  let m;
  if ((m = /^(?:ELI\s*:?\s*)?((?:DU|MP)\/\d{4}\/\d{1,5})$/i.exec(t))) return { rodzaj: "akt (ELI)", serwer: "isap", narzedzie: "isap_lookup", args: { eli: m[1].toUpperCase() } };
  // Przepis: „art. 15 ust. 1 CIT”, „art. 415 k.c.”, „art. 16 ust. 1 pkt 11 Dz.U. 1992 poz. 86”.
  if ((m = /^art\.?\s*(\d+[a-z]{0,3}(?:\^\d+[a-z]?)?(?:\s*(?:§|ust\.|ust(?=\s)|pkt|lit\.|lit(?=\s)|zd\.|zd(?=\s))\s*[\w^]+)*)\s+(.+)$/iu.exec(t))) {
    const artykul = m[1].replace(/\s+/g, " ").replace(/ust(?!\.)/g, "ust.").replace(/lit(?!\.)/g, "lit.");
    const eli = eliPublikatora(m[2]) ?? eliSkrotu(m[2])?.eli;
    if (!eli) return { rodzaj: "przepis", blad: `Nie rozpoznano aktu „${m[2]}”. Podaj skrót z listy (${Object.keys(AKTY).join(", ")}) albo publikator Dz.U.` };
    return { rodzaj: "przepis", serwer: "isap", narzedzie: "isap_tekst", args: { eli, artykul, ...(naDzien ? { na_dzien: naDzien } : {}) },
      powiazane: { serwer: "saos", narzedzie: "saos_przepis", args: { akt: eli, przepis: artykul, pageSize: 10, sprawdz: 5 } } };
  }
  const pub = eliPublikatora(t);
  if (pub && t.length < 60) return { rodzaj: "akt (publikator)", serwer: "isap", narzedzie: "isap_lookup", args: { eli: pub } };
  if (/^ECLI:EU:/i.test(t)) return { rodzaj: "orzeczenie TSUE (ECLI)", serwer: "eurlex", narzedzie: "eurlex_tsue", args: { ecli: t.toUpperCase() } };
  if ((m = /^(?:sprawa\s+)?([CTF])\s*[-‑–]\s*(\d{1,4}\/\d{2})(?:\s*P)?$/i.exec(t))) return { rodzaj: "sprawa TSUE", serwer: "eurlex", narzedzie: "eurlex_tsue", args: { sygnatura: `${m[1].toUpperCase()}-${m[2]}` } };
  if ((m = /^(?:CELEX\s*:?\s*)?(\d{5}[A-Z]{1,2}\d{4})$/i.exec(t))) {
    const celex = m[1].toUpperCase();
    return /^6\d{4}[A-Z]{2}\d{4}$/.test(celex)
      ? { rodzaj: "orzeczenie TSUE (CELEX)", serwer: "eurlex", narzedzie: "eurlex_tsue", args: { celex } }
      : { rodzaj: "akt UE (CELEX)", serwer: "eurlex", narzedzie: "eurlex_lookup", args: { celex } };
  }
  if ((m = /^(?:skarg[aię]\s*(?:nr\.?)?|ETPC[Zh]?\s*,?\s*(?:skarga\s*)?(?:nr\.?)?)\s*(\d{1,6}\/\d{2})$/i.exec(t))) return { rodzaj: "skarga ETPCz", serwer: "etpcz", narzedzie: "etpcz_szukaj", args: { numer_skargi: m[1] } };
  if (/^\d{4}-[A-Z]{3,}[\w-]*\.\d{3,4}\.\d+\.\d{4}\b/i.test(t)) return { rodzaj: "interpretacja podatkowa (KIS)", serwer: "eureka", narzedzie: "eureka_sprawdz_sygnature", args: { sygnatura: t } };
  if (/^(?:DKN|ZSPR|ZSOŚS|ZSOSS|ZSZZS|ZSPU|DOL|DKE|DS)\.\d/i.test(t)) return { rodzaj: "decyzja Prezesa UODO", serwer: "uodo", narzedzie: "uodo_sprawdz_sygnature", args: { sygnatura: t } };
  if ((m = /^(?:KRS\s*:?\s*)?(0{3}\d{7})$/i.exec(t.replace(/[\s-]/g, "")))) return { rodzaj: "podmiot (KRS)", serwer: "krs", narzedzie: "krs_lookup", args: { numerKrs: m[1] } };
  const nip = t.replace(/^NIP\s*:?\s*/i, "").replace(/^PL/i, "").replace(/[\s-]/g, "");
  if (/^\d{10}$/.test(nip) && nipPoprawny(nip)) return { rodzaj: "podmiot (NIP)", serwer: "wl", narzedzie: "wl_sprawdz_nip", args: { nip } };
  const { sadSygnatury, normalizujSygnature } = await zaladuj("sn");
  const sygnatura = normalizujSygnature(t.replace(/^sygn\.?\s*(akt\s*)?:?\s*/i, ""));
  const sad = sadSygnatury(sygnatura);
  const cytator = { serwer: "saos", narzedzie: "saos_cytator", args: { sygnatura } };
  if (sad === "SN") return { rodzaj: "orzeczenie SN", serwer: "sn", narzedzie: "sn_sprawdz_sygnature", args: { sygnatura }, powiazane: cytator };
  if (sad === "sąd powszechny") return { rodzaj: "orzeczenie sądu powszechnego", serwer: "sp", narzedzie: "sp_sprawdz_sygnature", args: { sygnatura }, powiazane: cytator };
  if (sad === "NSA/WSA") return { rodzaj: "orzeczenie NSA/WSA", serwer: "cbosa", narzedzie: "cbosa_sprawdz_sygnature", args: { sygnatura } };
  if (sad === "TK") return { rodzaj: "orzeczenie TK", serwer: "tk", narzedzie: "tk_sprawdz_sygnature", args: { sygnatura }, powiazane: cytator };
  if (sad === "KIO") return { rodzaj: "orzeczenie KIO", serwer: "kio", narzedzie: "kio_sprawdz_sygnature", args: { sygnatura }, powiazane: { serwer: "kio", narzedzie: "kio_kontrola_sadowa", args: { sygnatura } } };
  return null;
}

// Moduły konektorów: ładowane z atrapą serwera, gdy proces ich jeszcze nie ma (tryb jednego konektora);
// atrapa sprawia, że moduł nie łączy się sam z stdio, a owinSerwer zapisuje jego procedury w rejestrze.
const MODULY = {
  isap: () => import("../isap-eli-example/isap-eli-mcp-server.js"),
  saos: () => import("../saos-example/saos-mcp-server.js"),
  sn: () => import("../sn-example/sn-mcp-server.js"),
  sp: () => import("../sp-example/sp-mcp-server.js"),
  cbosa: () => import("../cbosa-example/cbosa-mcp-server.js"),
  tk: () => import("../tk-example/tk-mcp-server.js"),
  kio: () => import("../kio-example/kio-mcp-server.js"),
  eurlex: () => import("../eurlex-example/eurlex-mcp-server.js"),
  etpcz: () => import("../etpcz-example/etpcz-mcp-server.js"),
  eureka: () => import("../eureka-example/eureka-mcp-server.js"),
  uodo: () => import("../uodo-example/uodo-mcp-server.js"),
  krs: () => import("../krs-example/krs-mcp-server.js"),
  wl: () => import("../wl-example/wl-mcp-server.js"),
};
// Także w trybie wspólnym (jeden serwer kilku konektorów): moduł niewybrany przez użytkownika nie
// dopisuje swoich narzędzi do połączenia, które już działa.
async function zaladuj(nazwa) {
  const poprzedni = globalThis.__LEX_MCP_WSPOLNY;
  globalThis.__LEX_MCP_WSPOLNY = { registerTool() {}, connect() {} };
  try {
    return await MODULY[nazwa]();
  } finally {
    if (poprzedni) globalThis.__LEX_MCP_WSPOLNY = poprzedni;
    else delete globalThis.__LEX_MCP_WSPOLNY;
  }
}

async function wywolaj({ serwer, narzedzie, args }) {
  if (!globalThis.__LEX_MCP_HANDLERY?.has(narzedzie)) await zaladuj(serwer);
  const procedura = globalThis.__LEX_MCP_HANDLERY?.get(narzedzie);
  if (!procedura) return { status: "ERROR", detail: `Narzędzie ${narzedzie} niedostępne w tym procesie.` };
  const odp = await procedura(args, {});
  const tekst = odp?.content?.[0]?.text ?? "";
  try {
    return JSON.parse(tekst);
  } catch {
    return { status: odp?.isError ? "ERROR" : "FOUND", tekst };
  }
}

const server = owinSerwer(globalThis.__LEX_MCP_WSPOLNY ?? new McpServer({ name: "oznaczenie-connector", version: "1.0.0" }));
const odpowiedz = (o) => ({ content: [{ type: "text", text: JSON.stringify(o, null, 2) }] });

server.registerTool("oznaczenie_sprawdz", {
  title: "Sprawdź dowolne oznaczenie (sygnatura, przepis, publikator, ELI, interpretacja, KRS/NIP)",
  description: "Jedno wejście dla oznaczenia: rozpoznaje rodzaj i odpytuje właściwe źródło urzędowe. Przepis ze skrótem aktu " +
    "(„art. 15 ust. 1 CIT”, „art. 415 k.c.”) albo z publikatorem → isap_tekst (brzmienie, na `na_dzien`); ELI / „Dz.U. 2024 poz. 100” → " +
    "isap_lookup; sygnatura SN → sn, sądu powszechnego → sp (Portal Orzeczeń), NSA/WSA → cbosa (snapshot, bez awansu), TK → tk, " +
    "KIO → kio; C-/T-123/45, ECLI, CELEX → eurlex; skarga ETPCz („skarga nr 43447/19”) → etpcz; interpretacja KIS → eureka; " +
    "decyzja UODO → uodo; KRS → krs; NIP → biała lista. `powiazane`: orzeczenia powołujące przepis (SAOS) albo cytujące orzeczenie " +
    "(SAOS cytator; KIO: kontrola sądowa). Wynik źródła w `wynik` bez zmian — statusy jak przy bezpośrednim wywołaniu. " +
    "Temat albo pytanie (nie oznaczenie) → narzędzia wyszukiwania konektorów.",
  inputSchema: {
    oznaczenie: z.string().min(3).max(160).describe("np. 'II FSK 123/22', 'art. 16 ust. 1 pkt 11 CIT', 'Dz.U. 2004 nr 54 poz. 535', 'C-311/18', 'KRS 0000123456'"),
    na_dzien: z.string().regex(/^\d{4}-\d{2}-\d{2}$/).optional().describe("Przepis: brzmienie na ten dzień (RRRR-MM-DD)"),
    powiazane: z.boolean().optional().describe("Dołącz powiązane dokumenty (orzeczenia powołujące przepis / cytujące orzeczenie)"),
  },
}, async ({ oznaczenie, na_dzien, powiazane }) => {
  const r = await rozpoznaj(oznaczenie, na_dzien);
  if (!r) {
    return odpowiedz({ status: "AMBIGUOUS", query_type: "oznaczenie", oznaczenie,
      detail: "Nie rozpoznano rodzaju oznaczenia. Dla tematu albo frazy użyj wyszukiwania (isap_lookup query, sn_szukaj, cbosa_szukaj, sp_szukaj, saos_search, eureka_szukaj)." });
  }
  if (r.blad) return odpowiedz({ status: "AMBIGUOUS", query_type: "oznaczenie", oznaczenie, rodzaj: r.rodzaj, detail: r.blad });
  const wynik = await wywolaj(r);
  const out = { status: wynik?.status ?? "ERROR", query_type: "oznaczenie", oznaczenie, rodzaj: r.rodzaj,
    zrodlo: { narzedzie: r.narzedzie, argumenty: r.args }, wynik };
  if (powiazane && r.powiazane) {
    // Powiązane tylko w pozostałym budżecie; brak czasu nie psuje wyniku głównego.
    out.powiazane = pozostalyBudzet() > 12000
      ? { narzedzie: r.powiazane.narzedzie, argumenty: r.powiazane.args, wynik: await wywolaj(r.powiazane).catch((e) => ({ status: "ERROR", detail: String(e?.message ?? e) })) }
      : { status: "ERROR", detail: "Brak czasu w budżecie wywołania; wywołaj osobno " + r.powiazane.narzedzie };
  } else if (powiazane) {
    out.powiazane = { status: "OUT_OF_SCOPE", detail: "Dla tego rodzaju oznaczenia nie ma źródła powiązanych dokumentów." };
  }
  return odpowiedz(out);
});

if (!globalThis.__LEX_MCP_WSPOLNY && process.argv[1] && fileURLToPath(import.meta.url) === realpathSync(process.argv[1])) {
  await server.connect(new StdioServerTransport());
}
