#!/usr/bin/env node
/**
 * organy-mcp-server.js - konektory organów: ZUS (zus_*), KNF/UKNF (knf_*), UOKiK (uokik_klauzule). 2026-12-08.
 * Jeden plik dla trzech konektorów (limit plików skilla < 200); wybór: lex-mcp.mjs zus|knf|uokik
 * albo `node organy-mcp-server.js zus,knf` (bez argumentu - wszystkie trzy). Dostęp jak w aplikacji
 * Lex Machina (case-law-zus.ts, case-law-sync.ts: knfAdapter, UOKIK_REGISTER_CSV), sprawdzony na żywo.
 */
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { realpathSync, readFileSync, writeFileSync, statSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { deflateSync } from "node:zlib";
import { sygnal, owinSerwer, pozostalyBudzet, opisBleduSieci } from "../wspolne/budzet.mjs";
import { joinLineItems } from "../wspolne/akt-pdf.mjs";
import { wybierz } from "../wspolne/wybor-tekstu.mjs";

const odp = (w) => ({ content: [{ type: "text", text: JSON.stringify(w, null, 2) }] });
const blad = (zrodlo, e) => odp({ status: "ERROR", ...zrodlo, detail: String(e?.message ?? e), retrieved_at: new Date().toISOString() });
const DATA = z.string().regex(/^\d{4}-\d{2}-\d{2}$/);

// ══ Skan PDF jako obrazy stron ══
// Strony skanu PDF jako obrazy PNG (odcienie szarości) do odczytu przez model, bez OCR i bez zależności
// natywnych: pdfjs dekoduje obraz strony (największy na stronie), node:zlib koduje PNG.
// Dla PDF bez warstwy tekstowej (decyzje ZUS na BIP są skanami - sprawdzone 2026-12-08 na 6 plikach).

const CRC = (() => {
  const t = new Uint32Array(256);
  for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; }
  return t;
})();
function crc32(buf) {
  let c = 0xffffffff;
  for (const b of buf) c = CRC[(c ^ b) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}
function chunk(typ, dane) {
  const out = Buffer.alloc(12 + dane.length);
  out.writeUInt32BE(dane.length, 0);
  out.write(typ, 4, "ascii");
  dane.copy(out, 8);
  out.writeUInt32BE(crc32(out.subarray(4, 8 + dane.length)), 8 + dane.length);
  return out;
}

/** PNG 8-bit w odcieniach szarości z tablicy jasności (szer*wys). */
export function pngSzary(jasnosc, szer, wys) {
  const surowe = Buffer.alloc((szer + 1) * wys);
  for (let y = 0; y < wys; y++) {
    surowe[y * (szer + 1)] = 0;
    for (let x = 0; x < szer; x++) surowe[y * (szer + 1) + 1 + x] = jasnosc[y * szer + x];
  }
  const ihdr = Buffer.alloc(13);
  ihdr.writeUInt32BE(szer, 0); ihdr.writeUInt32BE(wys, 4); ihdr[8] = 8; ihdr[9] = 0; ihdr[10] = 0; ihdr[11] = 0; ihdr[12] = 0;
  return Buffer.concat([Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]), chunk("IHDR", ihdr), chunk("IDAT", deflateSync(surowe, { level: 9 })), chunk("IEND", Buffer.alloc(0))]);
}

/** Obraz pdfjs (kind 1: 1 bit, 2: RGB, 3: RGBA) do jasności, z pomniejszeniem do maxSzer. */
export function jasnoscObrazu(img, maxSzer = 1400) {
  const { width: w, height: h, kind, data } = img;
  const skala = Math.min(1, maxSzer / w);
  const sw = Math.max(1, Math.round(w * skala)), sh = Math.max(1, Math.round(h * skala));
  const px = (x, y) => {
    if (kind === 1) { const wiersz = Math.ceil(w / 8); return (data[y * wiersz + (x >> 3)] >> (7 - (x & 7))) & 1 ? 255 : 0; }
    const k = kind === 2 ? 3 : 4, i = (y * w + x) * k;
    return Math.round(0.299 * data[i] + 0.587 * data[i + 1] + 0.114 * data[i + 2]);
  };
  const out = new Uint8Array(sw * sh);
  for (let y = 0; y < sh; y++) for (let x = 0; x < sw; x++) out[y * sw + x] = px(Math.min(w - 1, Math.floor(x / skala)), Math.min(h - 1, Math.floor(y / skala)));
  return { jasnosc: out, szer: sw, wys: sh };
}

/** Strony od..do (1-based) jako PNG; null dla strony bez obrazu. Zwraca też liczbę stron i długość warstwy tekstowej. */
export async function stronySkanu(bajty, { od = 1, do: doStrony = od + 2, maxSzer = 1400 } = {}) {
  const pdfjs = await import("pdfjs-dist/legacy/build/pdf.mjs");
  if (!globalThis.pdfjsWorker) globalThis.pdfjsWorker = await import("pdfjs-dist/legacy/build/pdf.worker.mjs");
  const doc = await pdfjs.getDocument({ data: new Uint8Array(bajty), isEvalSupported: false, disableFontFace: true, verbosity: 0 }).promise;
  const strony = [];
  let tekst = "";
  for (let n = 1; n <= doc.numPages; n++) {
    const strona = await doc.getPage(n);
    tekst += (await strona.getTextContent()).items.map((x) => (x.str ?? "") + (x.hasEOL ? "\n" : "")).join("") + "\n";
    if (n < od || n > doStrony) continue;
    const ops = await strona.getOperatorList();
    let najwiekszy = null;
    for (let i = 0; i < ops.fnArray.length; i++) {
      if (ops.fnArray[i] !== pdfjs.OPS.paintImageXObject) continue;
      const img = await new Promise((r) => strona.objs.get(ops.argsArray[i][0], r));
      if (img?.data && (!najwiekszy || img.width * img.height > najwiekszy.width * najwiekszy.height)) najwiekszy = img;
    }
    if (!najwiekszy) { strony.push({ strona: n, png: null }); continue; }
    const j = jasnoscObrazu(najwiekszy, maxSzer);
    strony.push({ strona: n, png: pngSzary(j.jasnosc, j.szer, j.wys), szer: j.szer, wys: j.wys });
  }
  return { liczba_stron: doc.numPages, tekst: tekst.replace(/[ \t]+/g, " ").trim(), strony };
}

// ══ ZUS ══
/**
 * zus-mcp-server.js - pisemne interpretacje ZUS (bip.zus.pl/inne/interpretacje). 2026-12-08.
 *
 * Dostęp jak w aplikacji Lex Machina (app/lex-runtime/src/case-law-zus.ts), sprawdzony na żywo:
 *  - lista: portlet Liferay `interpretationsportlet`; filtry sign (DOKŁADNA sygnatura), subject
 *    (kategoria z listy wyboru, nie pełny tekst), dateFrom/dateTo; delta do 1000; porządek rosnący
 *    (najnowsze na końcu), liczba stron w „Strona 1 z N”; ~9 700 pozycji, 1000 pozycji = ~12 s;
 *  - pozycja: sygnatura, opis zagadnienia (krótki, często pusty), PDF wniosku i decyzji;
 *  - link do PDF działa tylko pełny, z listy (skrócony daje 302);
 *  - decyzje są SKANAMI bez warstwy tekstowej (6 z 6 plików, 2011-2026): treść oddajemy jako obrazy
 *    stron (PNG w odcieniach szarości) do odczytu przez model. Wyszukiwanie pełnotekstowe po treści
 *    decyzji jest w aplikacji (BAZA, bases ZUS, OCR) i w Leksio (sourceCodes ZUS).
 * Moc interpretacji: art. 35 Prawa przedsiębiorców (sprawdzone w ELI, UWAGA_MOC) - nie jest orzeczeniem.
 */
const BIP = "https://bip.zus.pl";
const STRONA = `${BIP}/inne/interpretacje`;
const P = "interpretationsportlet_WAR_interpretationsportlet";
const PIERWSZY_DZIEN = "2013-01-01";
export const KATEGORIE = [
  "Podstawa wymiaru składek na ubezpieczenia społeczne",
  "Podstawa wymiaru składek na ubezpieczenie zdrowotne",
  "Podleganie ubezpieczeniom społecznym",
  "Składki na ubezpieczenia społeczne",
  "Składka na ubezpieczenie zdrowotne",
  "Składki na FP i FGŚP",
  "Składka na FEP",
  "Stopa procentowa składki na ubezpieczenie wypadkowe",
  "Inne",
];
const PDF_MAX = 40 * 1024 * 1024;
const ZUS_ZRODLO = { query_type: "interpretacja_zus", source: "zus" };
// Art. 34-35 Prawa przedsiębiorców (DU/2018/646, t.j. DU/2026/1484) - brzmienie sprawdzone isap_tekst 2026-12-08.
const UWAGA_MOC = "Interpretacja indywidualna ZUS (art. 34 Prawa przedsiębiorców, decyzja) wiąże organ wobec wnioskodawcy, nie wiąże przedsiębiorcy (art. 35 ust. 1-2); ochrona z art. 35 ust. 1 dotyczy wnioskodawcy, a z ust. 3-4 - utrwalonej praktyki interpretacyjnej. Nie jest orzeczeniem sądu.";

const dekoduj = (t) => String(t ?? "").replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">");
const czysty = (html) => dekoduj(String(html ?? "").replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim();
export const zwin = (s) => String(s ?? "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/ł/g, "l").replace(/\s+/g, " ").trim();
const dzisiaj = () => new Date().toISOString().slice(0, 10);

export function adresListy({ sygnatura = "", kategoria = "", od = PIERWSZY_DZIEN, do: doDnia = dzisiaj(), strona = 1, naStronie = 100 } = {}) {
  const p = new URLSearchParams({ p_p_id: P, p_p_lifecycle: "0", p_p_state: "normal", p_p_mode: "view" });
  const wlasne = { sign: sygnatura, dateFrom: od, dateTo: doDnia, subject: kategoria, resetCur: "false", delta: String(naStronie), cur: String(strona) };
  for (const [k, v] of Object.entries(wlasne)) p.set(`_${P}_${k}`, v);
  return `${STRONA}?${p}`;
}

/** Pozycje jednej strony listy BIP. */
export function pozycjeListy(html) {
  const out = [];
  for (const blok of String(html ?? "").split(/<li class="b-row b-table-row/u).slice(1)) {
    const el = blok.split("</li>")[0] ?? "";
    const sygnatura = czysty(/Sprawa numer:\s*<span[^>]*>([\s\S]*?)<\/span>/u.exec(el)?.[1]);
    const decyzja = /Decyzja:\s*<a[^>]*href="([^"]+)"/u.exec(el)?.[1];
    if (!sygnatura || !decyzja) continue;
    const url_decyzji = dekoduj(decyzja);
    const wniosek = /Wniosek:\s*<a[^>]*href="([^"]+)"/u.exec(el)?.[1];
    const id = new URL(url_decyzji).searchParams.get(`_${P}_id`) ?? sygnatura;
    const akapity = [...el.matchAll(/<p class="fs-bigger">([\s\S]*?)<\/p>/gu)].map((m) => czysty(m[1]));
    const opis = akapity.find((t) => t && !/^(?:Sprawa numer|Wniosek|Decyzja):/u.test(t)) ?? null;
    const udost = /Udostępnił:\s*([^<]*?)\s*-\s*[^<]*?(\d{2})\.(\d{2})\.(\d{4})/u.exec(el);
    const tworca = /Utworzył\/odpowiada:\s*([^<-]+?)\s*-/u.exec(el)?.[1]?.trim() ?? null;
    out.push({ id, sygnatura, opis_zagadnienia: opis, jednostka: tworca ?? udost?.[1]?.trim() ?? null,
      data_udostepnienia: udost ? `${udost[4]}-${udost[3]}-${udost[2]}` : null,
      url_decyzji, url_wniosku: wniosek ? dekoduj(wniosek) : null });
  }
  return out;
}

/** Liczba stron listy z paginacji („Strona 1 z 3 237”). */
export function liczbaStron(html) {
  const m = /Strona\s+\d+\s+z\s+([\d\s ]+)/u.exec(String(html ?? ""));
  return m ? Number(m[1].replace(/\D/g, "")) : null;
}

/** Wszystkie słowa frazy (bez polskich znaków, prefiksowo) w opisie albo sygnaturze. */
export function pasuje(poz, fraza) {
  const tekst = zwin(`${poz.opis_zagadnienia ?? ""} ${poz.sygnatura}`);
  return zwin(fraza).split(" ").filter(Boolean).every((s) => tekst.includes(s));
}

const pamiecZus = new Map(); // adres -> { at, html }; listy BIP zmieniają się rzadko
async function pobierzZus(url, ms = 45000) {
  let ostatni;
  for (let p = 1; p <= 2; p++) {
    try {
      const r = await fetch(url, { signal: sygnal(ms), headers: { "user-agent": "Mozilla/5.0 (Lex Machina MCP)" }, redirect: "manual" });
      if (r.status >= 300 && r.status < 400) throw new Error(`ZUS: przekierowanie HTTP ${r.status} (link do pliku nieważny - weź go z zus_szukaj).`);
      if (!r.ok) throw new Error(`ZUS HTTP ${r.status}`);
      return r;
    } catch (e) { ostatni = e; if (/HTTP|przekierowanie|budżet/i.test(String(e?.message))) break; }
  }
  throw new Error(opisBleduSieci(ostatni, "bip.zus.pl"));
}
async function lista(param) {
  const url = adresListy(param);
  const w = pamiecZus.get(url);
  if (w && Date.now() - w.at < 6 * 3600_000) return w.html;
  const html = await (await pobierzZus(url)).text();
  if (!/interpretacje/i.test(html)) throw new Error("ZUS: odpowiedź nie jest stroną listy interpretacji (zmiana BIP?).");
  pamiecZus.set(url, { at: Date.now(), html });
  if (pamiecZus.size > 40) pamiecZus.delete(pamiecZus.keys().next().value);
  return html;
}

// ══ KNF ══
/**
 * knf-mcp-server.js - dokumenty KNF i UKNF (knf.gov.pl): stanowiska, komunikaty, wytyczne, wykazy kar. 2026-12-08.
 *
 * Dostęp jak w aplikacji Lex Machina (case-law-sync.ts, knfAdapter), sprawdzony na żywo:
 *  - wyszukiwarka /wyniki_wyszukiwania (Next.js): wyniki jako JSON w stronie (results, totalCount);
 *  - ⛔ domyślny zakres to OSTATNI ROK (defaultSearchRange "lastYearRange"): bez searchRange=allRange
 *    „stanowisko UKNF” daje 167 trafień zamiast 490. Daty: searchRange=customRange&dateFrom&dateTo;
 *  - wynik: artykuł (href względny) z załącznikami (PDF, DOCX) pod /knf/pl/komponenty/img/.
 * Stanowisko UKNF nie jest źródłem prawa ani orzeczeniem: wyraża praktykę nadzorczą organu.
 */
const KNF = "https://www.knf.gov.pl";
const KNF_ZRODLO = { query_type: "dokument_knf", source: "knf" };
const UWAGA_KNF = "Stanowisko, komunikat lub wytyczne KNF/UKNF wyrażają praktykę nadzorczą organu - nie są źródłem prawa powszechnie obowiązującego ani orzeczeniem; przepisy weryfikuj w ELI.";
const MIESIACE = { stycznia: 1, lutego: 2, marca: 3, kwietnia: 4, maja: 5, czerwca: 6, lipca: 7, sierpnia: 8, września: 9, października: 10, listopada: 11, grudnia: 12 };

/** „3 lipca 2026” → 2026-07-03. */
export function dataIso(t) {
  const m = /(\d{1,2})\s+(\p{L}+)\s+(\d{4})/u.exec(String(t ?? ""));
  const mies = m && MIESIACE[m[2].toLowerCase()];
  return mies ? `${m[3]}-${String(mies).padStart(2, "0")}-${m[1].padStart(2, "0")}` : null;
}

/** Obiekt {results, totalCount, ...} z danych strony Next.js (JSON w ciągu JS). */
export function wynikiWyszukiwania(html) {
  const h = String(html ?? "").replace(/\\\\/g, "\u0000").replace(/\\"/g, '"').replace(/\u0000/g, "\\");
  const i = h.indexOf('{"results":');
  if (i < 0) return null;
  let d = 0, j = i, wNapisie = false;
  for (; j < h.length; j++) {
    const c = h[j];
    if (wNapisie) { if (c === "\\") j++; else if (c === '"') wNapisie = false; continue; }
    if (c === '"') wNapisie = true;
    else if (c === "{") d++;
    else if (c === "}" && --d === 0) break;
  }
  try { return JSON.parse(h.slice(i, j + 1).replace(/\\u0026/g, "&")); } catch { return null; }
}

const absolutny = (href) => new URL(href, KNF).toString();
export function pozycjaKnf(r) {
  return { tytul: r.title, data: dataIso(r.date), data_opis: r.date ?? null, kategoria: r.category ?? null, url: absolutny(r.href),
    zajawka: r.excerpt || null,
    zalaczniki: (r.attachments ?? []).map((a) => ({ tytul: a.title, url: absolutny(a.href), typ: a.type ?? null, rozmiar: a.size ?? null })) };
}

export function adresWyszukiwania({ fraza, od, do: doDnia, strona = 1, naStronie = 20 }) {
  const p = new URLSearchParams({ searchText: fraza });
  if (od || doDnia) { p.set("searchRange", "customRange"); p.set("dateFrom", od ?? "2000-01-01"); p.set("dateTo", doDnia ?? new Date().toISOString().slice(0, 10)); }
  else p.set("searchRange", "allRange");
  p.set("perPage", String(naStronie)); p.set("page", String(strona));
  return `${KNF}/wyniki_wyszukiwania?${p}`;
}

export function dozwolonyAdres(url) {
  try { const u = new URL(url); return u.protocol === "https:" && /^(www\.)?knf\.gov\.pl$/.test(u.host); } catch { return false; }
}

/** Tekst artykułu: od nagłówka h1 do stopki, bez skryptów i menu. */
export function tekstArtykulu(html) {
  const h = String(html ?? "");
  const od = h.search(/<h1[\s>]/i);
  const doS = h.search(/<footer[\s>]/i);
  const fragment = h.slice(od < 0 ? 0 : od, doS > od ? doS : undefined);
  return fragment.replace(/<(script|style|button|nav)[\s\S]*?<\/\1>/gi, " ").replace(/<\/(p|div|h\d|li|tr)>/gi, "\n").replace(/<br\s*\/?>/gi, "\n")
    .replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/&lt;/g, "<").replace(/&gt;/g, ">")
    .replace(/[ \t]+/g, " ").replace(/\n\s*\n+/g, "\n").trim();
}

async function pobierzKnf(url, ms = 40000) {
  const r = await fetch(url, { signal: sygnal(ms), headers: { "user-agent": "Mozilla/5.0 (Lex Machina MCP)" } });
  if (!r.ok) throw new Error(`KNF HTTP ${r.status}`);
  return r;
}

async function tekstPdf(bajty) {
  const pdfjs = await import("pdfjs-dist/legacy/build/pdf.mjs");
  if (!globalThis.pdfjsWorker) globalThis.pdfjsWorker = await import("pdfjs-dist/legacy/build/pdf.worker.mjs");
  const doc = await pdfjs.getDocument({ data: bajty, isEvalSupported: false, disableFontFace: true, verbosity: 0 }).promise;
  const strony = [];
  for (let i = 1; i <= doc.numPages; i++) strony.push(joinLineItems((await (await doc.getPage(i)).getTextContent()).items).replace(/[ \t]+/g, " ").trim());
  return { tekst: strony.join("\n"), liczba_stron: doc.numPages };
}

// ══ UOKiK ══
/**
 * uokik-mcp-server.js - rejestr klauzul niedozwolonych UOKiK (rejestr.uokik.gov.pl). 2026-12-08.
 *
 * Źródło jak w aplikacji Lex Machina (case-law-sync.ts, UOKIK_REGISTER_CSV): urzędowy eksport CSV
 * całego rejestru (2026-12-08: ~7 460 postanowień, 3,3 MB, Windows-1250, „;”, pola w cudzysłowach).
 * Jedno pobranie na 24 h w pamięci procesu; filtrowanie lokalne. Kolumna „Uwagi” niesie wynik
 * apelacji lub kasacji (postanowienie zmienione albo oddalone) - podawana zawsze.
 * ⛔ Decyzje Prezesa UOKiK (decyzje.uokik.gov.pl) odrzucają klienta automatycznego (F5 „Request
 *    Rejected”, sprawdzone 2026-12-08) - nie obchodzimy zabezpieczenia: decyzje w aplikacji (okno
 *    przeglądarki do weryfikacji przez użytkownika) albo w Leksio (sourceCodes UOKIK).
 */
export const CSV_UOKIK = "https://rejestr.uokik.gov.pl/csv-archive/uokik-rejestr-klauzul-niedozwolonych-automat.csv";
const UOKIK_ZRODLO = { query_type: "klauzula_niedozwolona", source: "uokik" };
const UWAGA_UOKIK = "Postanowienie wpisane do rejestru na podstawie wyroku sądu (SOKiK albo sądu odwoławczego - sygnatura w wyniku) w sprawie o uznanie postanowień wzorca umowy za niedozwolone. Skutki wpisu wobec innych przedsiębiorców i przepisy przejściowe sprawdź w ELI i orzecznictwie - nie przypisuj ich z pamięci. Sprawdź kolumnę uwagi (zmiana w II instancji lub kasacji).";
const DOBA = 24 * 3600_000;

/** Wiersze CSV_UOKIK z „;” (cudzysłowy podwajane, łamania wierszy w cudzysłowach). */
export function csvSrednik(tekst) {
  const wiersze = [];
  let w = [], pole = "", cyt = false;
  for (let i = 0; i < tekst.length; i++) {
    const c = tekst[i];
    if (cyt) {
      if (c === '"' && tekst[i + 1] === '"') { pole += '"'; i++; }
      else if (c === '"') cyt = false;
      else pole += c;
    } else if (c === '"' && pole === "") cyt = true;
    else if (c === ";") { w.push(pole); pole = ""; }
    else if (c === "\n" || c === "\r") {
      if (c === "\r" && tekst[i + 1] === "\n") i++;
      w.push(pole);
      if (w.some((v) => v !== "")) wiersze.push(w);
      w = []; pole = "";
    } else pole += c;
  }
  w.push(pole);
  if (w.some((v) => v !== "")) wiersze.push(w);
  return wiersze;
}

const sciesnij = (s) => String(s ?? "").replace(/\s+/g, " ").trim() || null;
const dataCsv = (s) => (/^\d{4}-\d{2}-\d{2}$/.test(String(s ?? "").trim()) ? String(s).trim() : null);

/** Postanowienia z eksportu; null, gdy plik nie jest tym eksportem (nagłówek inny). */
export function klauzule(bajty) {
  const bom = bajty[0] === 0xef && bajty[1] === 0xbb && bajty[2] === 0xbf;
  const tekst = new TextDecoder(bom ? "utf-8" : "windows-1250").decode(bajty).replace(/^﻿/, "");
  const w = csvSrednik(tekst);
  const n = (w[0] ?? []).map((v) => v.trim());
  if (n[0] !== "Nr" || !/Sygnatura/.test(n[2] ?? "") || !/Postanowienie wzorca/.test(n[6] ?? "") || !/Data dokonania wpisu/.test(n[7] ?? "")) return null;
  return w.slice(1).flatMap((r) => {
    const numer = r[0]?.trim() ?? "", tresc = sciesnij(r[6]);
    if (!/^\d+$/.test(numer) || !tresc) return [];
    return [{ numer, sygnatura: sciesnij(r[2]), data_wyroku: dataCsv(r[1]), sad: sciesnij(r[3]), 
      postanowienie: tresc, data_wpisu: dataCsv(r[7]), uwagi: sciesnij(r[8]), branza: sciesnij(r[9]) }];
  });
}

const normSyg = (s) => String(s ?? "").replace(/\s+/g, "").toUpperCase();

/** Filtr: numer (dokładnie), sygnatura (dokładnie, bez spacji), fraza (wszystkie słowa w treści), branża. Strony są w eksporcie zanonimizowane (7463 z 7463, 2026-12-08). */
export function filtruj(lista, { numer, sygnatura, fraza, branza }) {
  const slowa = fraza ? zwin(fraza).split(" ").filter(Boolean) : [];
  return lista.filter((k) => (!numer || k.numer === String(numer))
    && (!sygnatura || normSyg(k.sygnatura) === normSyg(sygnatura))
    && (!branza || zwin(k.branza).includes(zwin(branza)))
    && (!slowa.length || slowa.every((s) => zwin(k.postanowienie).includes(s))));
}

let pamiecUokik = null; // { at, lista }
// Kopia eksportu na dysku (katalog tymczasowy, 24 h): każdy nowy proces nie pobiera 3,3 MB od nowa.
// Częste pobieranie włącza wyzwanie JS rejestru (zmierzone 2026-12-08 po kilku pobraniach w godzinę).
const PLIK_KOPII = join(tmpdir(), "lex-machina-uokik-rejestr.csv");
function kopiaZDysku() {
  try {
    const st = statSync(PLIK_KOPII);
    if (Date.now() - st.mtimeMs >= DOBA) return null;
    const lista = klauzule(new Uint8Array(readFileSync(PLIK_KOPII)));
    return lista ? { at: st.mtimeMs, lista } : null;
  } catch { return null; }
}
async function rejestr() {
  if (pamiecUokik && Date.now() - pamiecUokik.at < DOBA) return pamiecUokik;
  if ((pamiecUokik = kopiaZDysku())) return pamiecUokik;
  const r = await fetch(CSV_UOKIK, { signal: sygnal(45000), headers: { "user-agent": "Mozilla/5.0 (Lex Machina MCP)", accept: "text/csv,*/*" } });
  if (!r.ok) throw new Error(`UOKiK HTTP ${r.status}`);
  const bajty = new Uint8Array(await r.arrayBuffer());
  const lista = klauzule(bajty);
  if (!lista) {
    const poczatek = new TextDecoder("utf-8").decode(bajty.slice(0, 4000));
    if (/Request Rejected|One moment, please|Proszę czekać|throbber/i.test(poczatek)) throw new Error("LAW_SOURCE_VERIFICATION_REQUIRED:rejestr.uokik.gov.pl - rejestr odpowiada wyzwaniem przeglądarki, nie danymi (nie obchodzimy go). W aplikacji Lex Machina: okno weryfikacji, potem ponowienie; poza nią spróbuj później albo użyj Leksio (sourceCodes UOKIK). To nie jest brak klauzuli.");
    throw new Error("UOKiK: plik nie jest eksportem rejestru (zmiana nagłówka CSV_UOKIK?).");
  }
  pamiecUokik = { at: Date.now(), lista };
  try { writeFileSync(PLIK_KOPII, bajty); } catch { /* bez kopii: następny proces pobierze plik */ }
  return pamiecUokik;
}

const REJESTRACJA = {
  zus(server) {
  const bladZus = (e) => blad(ZUS_ZRODLO, e);
  server.registerTool("zus_szukaj", {
    title: "ZUS - pisemne interpretacje (BIP ZUS)",
    description: "Lista interpretacji ZUS z BIP: sygnatura (dokładna, np. DI/100000/43/1378/2026), kategoria BIP, daty, " +
      "fraza w KRÓTKIM opisie zagadnienia (nie w treści decyzji; prefiksowo, bez polskich znaków). Z frazą czyta od najnowszych " +
      "partiami po 1000 (zwykle 1 partia na wywołanie, ~15-20 s) i oddaje `dalej_strona`; zawężaj datami. Treść decyzji: zus_pobierz. Pełny tekst decyzji: aplikacja (BAZA ZUS) albo Leksio.",
    inputSchema: {
      sygnatura: z.string().min(5).max(60).optional(),
      kategoria: z.enum(KATEGORIE).optional(),
      fraza: z.string().min(3).max(120).optional(),
      data_od: DATA.optional(), data_do: DATA.optional(),
      strona: z.number().int().min(1).max(5000).optional().describe("Bez frazy: strona po 50 od najstarszych. Z frazą: `dalej_strona` z poprzedniego wyniku."),
    },
  }, async ({ sygnatura, kategoria, fraza, data_od, data_do, strona }) => {
    try {
      const baza = { sygnatura: sygnatura?.trim() ?? "", kategoria: kategoria ?? "", od: data_od ?? PIERWSZY_DZIEN, do: data_do ?? dzisiaj() };
      if (!fraza) {
        const html = await lista({ ...baza, strona: strona ?? 1, naStronie: 50 });
        const poz = pozycjeListy(html);
        const stron = Math.max(1, Math.ceil((liczbaStron(await lista({ ...baza, strona: 1, naStronie: 1 })) ?? 0) / 50));
        if (!poz.length) return odp({ status: "NOT_FOUND", ...ZUS_ZRODLO, uwaga: sygnatura ? "Brak interpretacji o DOKŁADNIE tej sygnaturze w BIP ZUS (filtr nie dopasowuje fragmentu). Starsze interpretacje (archiwa RAR do 2013) są tylko w aplikacji." : "Zero pozycji dla filtrów." });
        return odp({ status: poz.length === 1 ? "FOUND" : "AMBIGUOUS", ...ZUS_ZRODLO, strona: strona ?? 1, stron, porzadek: "od najstarszych",
          wyniki: poz, uwaga: UWAGA_MOC, retrieved_at: new Date().toISOString() });
      }
      // Z frazą: od końca listy (najnowsze), partiami po 500, dopóki starcza budżetu.
      // Licznik „Strona 1 z N” liczy wg domyślnej partii portletu, nie zadanej (zmierzone 2026-12-08):
      // przy jednej pozycji na stronę N = liczba pozycji. Dalekie strony są wolne (~20 s) - stąd budżet.
      const N = 1000;
      const pozycji = liczbaStron(await lista({ ...baza, strona: 1, naStronie: 1 })) ?? 0;
      const stron = Math.max(1, Math.ceil(pozycji / N));
      let s = Math.min(strona ?? stron, stron);
      const trafienia = [];
      let przejrzane = 0, partie = 0;
      while (s >= 1 && trafienia.length < 40 && partie < 4) {
        partie += 1;
        const html = await lista({ ...baza, strona: s, naStronie: N });
        const poz = pozycjeListy(html);
        przejrzane += poz.length;
        trafienia.push(...poz.reverse().filter((p) => pasuje(p, fraza)));
        s -= 1;
        if (pozostalyBudzet() < 22000) break;
      }
      const w = { status: trafienia.length ? (trafienia.length > 1 ? "AMBIGUOUS" : "FOUND") : "NOT_FOUND", ...ZUS_ZRODLO,
        liczba_trafien: trafienia.length, przejrzane_pozycje: przejrzane, pozycji_w_bip: pozycji, porzadek: "od najnowszych", wyniki: trafienia,
        uwaga: `Fraza szukana tylko w krótkim opisie zagadnienia i sygnaturze (wiele pozycji nie ma opisu). ${UWAGA_MOC}`, retrieved_at: new Date().toISOString() };
      if (s >= 1) w.dalej_strona = s;
      if (!trafienia.length) w.uwaga = `Brak frazy w opisach ${przejrzane} najnowszych pozycji${s >= 1 ? ` (dalej: strona=${s})` : ""}. Zero trafień nie znaczy, że interpretacji brak: opis jest krótki albo pusty, treść decyzji jest skanem - pełny tekst w aplikacji (BAZA ZUS) albo Leksio. ${UWAGA_MOC}`;
      return odp(w);
    } catch (e) { return bladZus(e); }
  });

  server.registerTool("zus_pobierz", {
    title: "ZUS - treść interpretacji (decyzja albo wniosek)",
    description: "Pobiera PDF decyzji (albo wniosku) po sygnaturze. Decyzje są skanami: zwraca strony jako obrazy do odczytania " +
      "(domyślnie 1-2, najwyżej 4 na wywołanie); gdy PDF ma warstwę tekstową - tekst. Kolejne strony: `strony` z wyniku.",
    inputSchema: {
      sygnatura: z.string().min(5).max(60),
      id: z.string().regex(/^\d{1,9}$/).optional().describe("Gdy sygnatura ma kilka pozycji: id z zus_szukaj."),
      dokument: z.enum(["decyzja", "wniosek"]).optional(),
      strony: z.string().regex(/^\d{1,3}(-\d{1,3})?$/).optional().describe("np. \"3-4\""),
    },
  }, async ({ sygnatura, id, dokument = "decyzja", strony }) => {
    try {
      const poz = pozycjeListy(await lista({ sygnatura: sygnatura.trim(), naStronie: 50 }));
      const wybrane = id ? poz.filter((p) => p.id === id) : poz;
      const rozne = [...new Map(wybrane.map((p) => [p.id, p])).values()];
      if (!rozne.length) return odp({ status: "NOT_FOUND", ...ZUS_ZRODLO, uwaga: "Brak interpretacji o dokładnie tej sygnaturze (i id) w BIP ZUS." });
      if (rozne.length > 1) return odp({ status: "AMBIGUOUS", ...ZUS_ZRODLO, kandydaci: rozne, uwaga: "Kilka pozycji o tej sygnaturze - podaj id." });
      const p = rozne[0];
      const url = dokument === "wniosek" ? p.url_wniosku : p.url_decyzji;
      if (!url) return odp({ status: "NOT_FOUND", ...ZUS_ZRODLO, result: p, uwaga: `Pozycja nie ma pliku: ${dokument}.` });
      const r = await pobierzZus(url, 60000);
      if (Number(r.headers.get("content-length") ?? 0) > PDF_MAX) throw new Error("ZUS: PDF za duży.");
      const bajty = new Uint8Array(await r.arrayBuffer());
      if (!(bajty[0] === 0x25 && bajty[1] === 0x50)) throw new Error(`ZUS: plik nie jest PDF (${r.headers.get("content-type")}).`);
      const [od, doS] = (strony ?? "1-2").split("-").map(Number);
      const zakres = { od, do: Math.min(doS ?? od, od + 3) };
      const skan = await stronySkanu(bajty, zakres);
      const meta = { status: "FOUND", ...ZUS_ZRODLO, result: { ...p, dokument, liczba_stron: skan.liczba_stron }, retrieved_at: new Date().toISOString(), confidence: "deterministic" };
      if (skan.tekst.length > 300 * skan.liczba_stron) {
        return odp({ ...meta, tresc: skan.tekst.slice(0, 40000), tresc_kompletna: skan.tekst.length <= 40000, uwaga: UWAGA_MOC });
      }
      const obrazy = skan.strony.filter((s) => s.png);
      const dalej = zakres.do < skan.liczba_stron ? `${zakres.do + 1}-${Math.min(zakres.do + 2, skan.liczba_stron)}` : null;
      meta.result.strony_obrazy = obrazy.map((s) => s.strona);
      meta.uwaga = `Skan bez warstwy tekstowej: strony ${zakres.od}-${Math.min(zakres.do, skan.liczba_stron)} z ${skan.liczba_stron} jako obrazy - odczytaj je i cytuj z oznaczeniem strony. ${dalej ? `Dalej: strony="${dalej}". ` : ""}Dane wnioskodawcy są zanonimizowane w źródle. ${UWAGA_MOC}`;
      return { content: [{ type: "text", text: JSON.stringify(meta, null, 2) }, ...obrazy.map((s) => ({ type: "image", data: s.png.toString("base64"), mimeType: "image/png" }))] };
    } catch (e) { return bladZus(e); }
  });
  },
  knf(server) {
  const bladKnf = (e) => blad(KNF_ZRODLO, e);
  server.registerTool("knf_szukaj", {
    title: "KNF/UKNF - stanowiska, komunikaty, wytyczne, wykazy kar",
    description: "Wyszukiwarka knf.gov.pl w PEŁNYM zakresie dat (domyślny zakres strony to ostatni rok - tu wyłączony). " +
      "Wynik: artykuły z datą, kategorią i załącznikami (PDF). Treść: knf_pobierz. Decyzje i kary: fraza np. „Wykaz kar nałożonych przez KNF”.",
    inputSchema: { fraza: z.string().min(3).max(160), data_od: DATA.optional(), data_do: DATA.optional(), strona: z.number().int().min(1).max(100).optional() },
  }, async ({ fraza, data_od, data_do, strona }) => {
    try {
      const html = await (await pobierzKnf(adresWyszukiwania({ fraza, od: data_od, do: data_do, strona: strona ?? 1 }))).text();
      const w = wynikiWyszukiwania(html);
      if (!w) throw new Error("KNF: brak danych wyszukiwarki w stronie (zmiana serwisu?).");
      const wyniki = (w.results ?? []).map(pozycjaKnf);
      if (!wyniki.length) return odp({ status: "NOT_FOUND", ...KNF_ZRODLO, uwaga: "Zero trafień w wyszukiwarce KNF (pełny zakres dat). Zero trafień nie dowodzi braku stanowiska - spróbuj innych słów; pełny tekst załączników przeszukuje aplikacja (BAZA, bases KNF) i Leksio (sourceCodes KNF)." });
      const stron = Math.ceil(Number(w.totalCount ?? wyniki.length) / 20);
      return odp({ status: wyniki.length > 1 ? "AMBIGUOUS" : "FOUND", ...KNF_ZRODLO, liczba_trafien: Number(w.totalCount ?? wyniki.length), strona: strona ?? 1, stron,
        wyniki, uwaga: `Kolejność wg trafności wyszukiwarki KNF. ${UWAGA_KNF}`, retrieved_at: new Date().toISOString() });
    } catch (e) { return bladKnf(e); }
  });

  server.registerTool("knf_pobierz", {
    title: "KNF/UKNF - treść artykułu albo załącznika PDF",
    description: "Treść strony knf.gov.pl (artykuł: tekst i lista załączników) albo PDF z /komponenty/img/ (tekst). " +
      "`szukaj` zwraca akapity z frazami i otoczeniem; bez niego porcja 20 000 znaków od `offset`.",
    inputSchema: { url: z.string().url().max(600), szukaj: z.array(z.string().min(3).max(120)).max(8).optional(), offset: z.number().int().min(0).optional() },
  }, async ({ url, szukaj, offset = 0 }) => {
    try {
      if (!dozwolonyAdres(url)) throw new Error("Dozwolone tylko adresy https://www.knf.gov.pl (z knf_szukaj).");
      const r = await pobierzKnf(url, 60000);
      if (Number(r.headers.get("content-length") ?? 0) > PDF_MAX) throw new Error("KNF: plik za duży.");
      const bajty = new Uint8Array(await r.arrayBuffer());
      const pdf = bajty[0] === 0x25 && bajty[1] === 0x50 && bajty[2] === 0x44;
      let tekst, meta = {};
      if (pdf) {
        const p = await tekstPdf(bajty);
        tekst = p.tekst; meta.liczba_stron = p.liczba_stron;
        if (tekst.replace(/\s/g, "").length < 100 * p.liczba_stron) meta.uwaga_skan = "PDF bez warstwy tekstowej (skan) - treść w aplikacji (BAZA KNF, OCR) albo Leksio.";
      } else if (/text\/html/i.test(r.headers.get("content-type") ?? "")) {
        const html = new TextDecoder("utf-8").decode(bajty);
        tekst = tekstArtykulu(html);
        meta.zalaczniki = [...new Set([...html.matchAll(/href="([^"]*\/komponenty\/img\/[^"]+)"/g)].map((m) => absolutny(m[1].replace(/&amp;/g, "&"))))];
      } else throw new Error(`KNF: nieobsługiwany typ pliku (${r.headers.get("content-type")}); DOCX otwórz z adresu.`);
      const baza = { status: "FOUND", ...KNF_ZRODLO, result: { url, rodzaj: pdf ? "pdf" : "artykul", ...meta }, retrieved_at: new Date().toISOString(), confidence: "deterministic" };
      if (szukaj?.length) return odp({ ...baza, wybor: wybierz(tekst, { szukaj, tryb: "normalized" }), uwaga: UWAGA_KNF });
      return odp({ ...baza, tresc: tekst.slice(offset, offset + 20000), tresc_offset: offset, tresc_dlugosc: tekst.length,
        tresc_kompletna: offset + 20000 >= tekst.length, uwaga: `${offset + 20000 < tekst.length ? `Dalej: offset=${offset + 20000}. ` : ""}${UWAGA_KNF}` });
    } catch (e) { return bladKnf(e); }
  });
  },
  uokik(server) {
  const bladUokik = (e) => blad(UOKIK_ZRODLO, e);
  server.registerTool("uokik_klauzule", {
    title: "UOKiK - rejestr klauzul niedozwolonych",
    description: "Rejestr klauzul niedozwolonych z urzędowego eksportu CSV_UOKIK (cały rejestr, odświeżany co 24 h): numer postanowienia, " +
      "sygnatura wyroku, fraza w treści postanowienia (wszystkie słowa, bez polskich znaków), branża (strony zanonimizowane w źródle). Każdy wynik z uwagami " +
      "(zmiana w apelacji/kasacji). Decyzji Prezesa UOKiK tu nie ma (zabezpieczenie serwisu): aplikacja albo Leksio.",
    inputSchema: {
      numer: z.number().int().min(1).max(99999).optional(),
      sygnatura: z.string().min(4).max(60).optional(),
      fraza: z.string().min(3).max(160).optional(),
      branza: z.string().min(3).max(80).optional().describe("np. USŁUGI BANKOWE, HANDEL ELEKTRONICZNY, TURYSTYKA, NIERUCHOMOŚCI, SPRZEDAŻ KONSUMENCKA, SYSTEM ARGENTYŃSKI"),
      limit: z.number().int().min(1).max(50).optional(),
      offset: z.number().int().min(0).optional(),
    },
  }, async (p) => {
    try {
      if (!p.numer && !p.sygnatura && !p.fraza && !p.branza) throw new Error("Podaj co najmniej jeden filtr: numer, sygnatura, fraza albo branza (strony są w rejestrze zanonimizowane).");
      const { at, lista } = await rejestr();
      const traf = filtruj(lista, p).sort((a, b) => Number(b.numer) - Number(a.numer));
      const limit = p.limit ?? 20, offset = p.offset ?? 0;
      const baza = { ...UOKIK_ZRODLO, liczba_trafien: traf.length, w_rejestrze: lista.length, stan_eksportu_z: new Date(at).toISOString(), url_zrodlowy: CSV_UOKIK };
      if (!traf.length) return odp({ status: "NOT_FOUND", ...baza, uwaga: "Brak postanowienia spełniającego filtry w rejestrze. Brak wpisu nie przesądza o dopuszczalności klauzuli (ocena w konkretnej umowie z konsumentem: art. 385^1 KC, DU/1964/93 - brzmienie sprawdzone w ELI 2026-12-08)." });
      const wyniki = traf.slice(offset, offset + limit).map((k) => ({ ...k, url: `${CSV_UOKIK}#postanowienie-${k.numer}` }));
      const zUwagami = traf.filter((k) => k.uwagi).length;
      return odp({ status: traf.length > 1 ? "AMBIGUOUS" : "FOUND", ...baza, offset, wyniki,
        ...(offset + limit < traf.length ? { dalej_offset: offset + limit } : {}),
        uwaga: `${zUwagami ? `${zUwagami} z ${traf.length} postanowień ma uwagi (zmiana lub oddalenie w wyższej instancji) - czytaj pole uwagi. ` : ""}${UWAGA_UOKIK}`,
        retrieved_at: new Date().toISOString(), confidence: "deterministic" });
    } catch (e) { return bladUokik(e); }
  });
  },
};
export const KONEKTORY = Object.keys(REJESTRACJA);

// Rejestracja raz na konektor; połączenie stdio raz, gdy nie ma serwera wspólnego (lex-mcp.mjs z listą).
const zarejestrowane = new Set();
let polaczony = false;
export async function uruchom(nazwy = KONEKTORY) {
  const wspolny = globalThis.__LEX_MCP_WSPOLNY;
  const server = owinSerwer(wspolny ?? (uruchom.serwer ??= new McpServer({ name: "organy-connector", version: "1.0.0" })));
  for (const n of nazwy) if (REJESTRACJA[n] && !zarejestrowane.has(n)) { REJESTRACJA[n](server); zarejestrowane.add(n); }
  if (!wspolny && !polaczony) {
    polaczony = true;
    await server.connect(new StdioServerTransport());
    console.error(`organy-mcp-server: ${[...zarejestrowane].join(", ")} na stdio (MCP)`);
  }
}

if (!globalThis.__LEX_MCP_WSPOLNY && process.argv[1] && fileURLToPath(import.meta.url) === realpathSync(process.argv[1])) {
  const arg = (process.argv[2] ?? "").split(",").filter((n) => KONEKTORY.includes(n));
  await uruchom(arg.length ? arg : KONEKTORY);
}
