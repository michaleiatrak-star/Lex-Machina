#!/usr/bin/env node
/**
 * dzu-mcp-server.js — wojewódzkie dzienniki urzędowe (prawo miejscowe, rozstrzygnięcia nadzorcze).
 *
 * Hosty jak w aplikacji (app/lex-runtime/src/case-law-sync.ts, VOIVODESHIP_JOURNALS) i na liście RCL
 * (dziennikiurzedowe.gov.pl/dzienniki-wojewodztw.html, 2026-12-08). Kontrakt API za jamarpl21/prawo-pl-eli
 * (prawo-pl-edzienniki, references/api.md, MIT), sprawdzony na żywo 2026-12-08:
 *  • /api/eli/acts/POL_WOJ_{KOD}/{rok} — cały rocznik; BRAK wyszukiwania, filtry serwera ignorowane →
 *    filtr lokalny po tytule; NIGDY limit=100000 (nieaktualna kopia listy): bez limitu, a gdy
 *    len(items) < totalCount — ponowienie z limit=totalCount+500; nadal krócej = wynik niepełny;
 *  • KP, LS, LD, PL odpowiadają PascalCase — klucze normalizowane do małych liter;
 *  • pozycje techniczne (pos 0, title null) pomijane; nieistniejąca pozycja: 404 albo 204 (KP);
 *  • rekord aktu: announcementDate = data AKTU, promulgation = data OGŁOSZENIA (na liście odwrotnie);
 *  • text.html to zwykle tylko 1. strona — treść wyłącznie z text.pdf;
 *  • /api/legalact?year&journal=0&position — powiązania (uchylenia, sprostowania, rozstrzygnięcia
 *    nadzorcze); kierunek relacji z Description, nie z RelationType; ActStatus.IsInvalid ≠ „nieważny”;
 *  • mazowieckie: bez Accept-Language i z URL w User-Agent żądanie wisi — wysyłamy oba nagłówki „jak
 *    przeglądarka”, bez adresu w UA; opolskie: WAF (403) na gołe klienty.
 * Prawo krajowe (Dz.U./M.P.) — isap_lookup / isap_tekst, nie ten konektor.
 */
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { realpathSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { sygnal, owinSerwer, opisBleduSieci, opisNieJson, budzetWyczerpany } from "../wspolne/budzet.mjs";
import { joinLineItems, stripPdfPageHeaders } from "../wspolne/akt-pdf.mjs";

export const DZIENNIKI = {
  DS: ["dolnośląskie", "edzienniki.duw.pl", "Dolnośląskiego"], KP: ["kujawsko-pomorskie", "edzienniki.bydgoszcz.uw.gov.pl", "Kujawsko-Pomorskiego"],
  LB: ["lubelskie", "edziennik.lublin.uw.gov.pl", "Lubelskiego"], LS: ["lubuskie", "dzienniki.luw.pl", "Lubuskiego"],
  LD: ["łódzkie", "dziennik.lodzkie.eu", "Łódzkiego"], MP: ["małopolskie", "edziennik.malopolska.uw.gov.pl", "Małopolskiego"],
  MZ: ["mazowieckie", "edziennik.mazowieckie.pl", "Mazowieckiego"], OP: ["opolskie", "duwo.opole.uw.gov.pl", "Opolskiego"],
  PK: ["podkarpackie", "edziennik.rzeszow.uw.gov.pl", "Podkarpackiego"], PL: ["podlaskie", "edziennik.bialystok.uw.gov.pl", "Podlaskiego"],
  PM: ["pomorskie", "edziennik.gdansk.uw.gov.pl", "Pomorskiego"], SL: ["śląskie", "dzienniki.slask.eu", "Śląskiego"],
  SK: ["świętokrzyskie", "edziennik.kielce.uw.gov.pl", "Świętokrzyskiego"], WM: ["warmińsko-mazurskie", "edzienniki.olsztyn.uw.gov.pl", "Warmińsko-Mazurskiego"],
  WP: ["wielkopolskie", "edziennik.poznan.uw.gov.pl", "Wielkopolskiego"], ZP: ["zachodniopomorskie", "e-dziennik.szczecin.uw.gov.pl", "Zachodniopomorskiego"],
};
const NAGLOWKI = { accept: "application/json", "accept-language": "pl-PL,pl;q=0.9", "user-agent": "Mozilla/5.0 LexMachina/1.0" };
const zwin = (s) => String(s ?? "").toLocaleLowerCase("pl").normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/ł/g, "l").replace(/\s+/g, " ").trim();

/** Kod województwa z kodu (DS), nazwy (dolnośląskie) albo dawnego ISO (LU→LB? nie: ISO LB = lubuskie). */
export function kodWojewodztwa(w) {
  const t = String(w ?? "").trim();
  if (DZIENNIKI[t.toUpperCase()]) return t.toUpperCase();
  const z = zwin(t).replace(/^woj(ewodztwo|\.)?\s*/, "");
  for (const [kod, [nazwa]] of Object.entries(DZIENNIKI)) if (zwin(nazwa) === z) return kod;
  return null;
}

/** Klucze odpowiedzi do małych liter (KP, LS, LD, PL odpowiadają PascalCase). */
export function male(v) {
  if (Array.isArray(v)) return v.map(male);
  if (v && typeof v === "object") return Object.fromEntries(Object.entries(v).map(([k, x]) => [k.toLowerCase(), male(x)]));
  return v;
}
const data = (s) => { const d = String(s ?? "").slice(0, 10); return d && !d.startsWith("0001") ? d : null; };
export const cytat = (kod, rok, poz) => `Dz. Urz. Woj. ${DZIENNIKI[kod][2]} z ${rok} r. poz. ${poz}`;
const adres = (kod, rok, poz) => `https://${DZIENNIKI[kod][1]}/api/eli/acts/POL_WOJ_${kod}/${rok}/${poz}`;

/** Trafienia rocznika: lokalny filtr wszystkich słów frazy w tytule (bez diakrytyków), bez pozycji technicznych. */
export function filtruj(lista, fraza, kod, rok) {
  const slowa = zwin(fraza).split(" ").filter(Boolean);
  let techniczne = 0;
  const trafienia = [];
  for (const it of lista) {
    const pos = Number(it.pos);
    if (!pos || !it.title) { techniczne += 1; continue; }
    const t = zwin(it.title);
    if (slowa.every((s) => t.includes(s))) trafienia.push({ identyfikator: cytat(kod, rok, pos), rok, pozycja: pos, rodzaj: it.type ?? null,
      tytul_lub_nazwa: String(it.title).replace(/\s+/g, " ").trim(), status: it.status ?? null,
      data_aktu: data(it.promulgation), data_ogloszenia: data(it.announcementdate), url_pdf: `${adres(kod, rok, pos)}/text.pdf` });
  }
  return { trafienia, techniczne };
}

async function get(url, host) {
  let r;
  try { r = await fetch(url, { headers: NAGLOWKI, signal: sygnal(40000) }); }
  catch (e) { throw new Error(opisBleduSieci(e, host)); }
  return r;
}
async function json(url, host) {
  const r = await get(url, host);
  if (r.status === 404 || r.status === 204) return { status: r.status, dane: null };
  const t = await r.text();
  if (r.status >= 400) throw new Error(`${host}: HTTP ${r.status}${r.status >= 500 ? " — awaria po stronie serwera dziennika (to nie brak aktu); spróbuj później" : r.status === 403 ? " — zapora serwera odrzuca zapytanie automatyczne" : ""}.`);
  try { return { status: r.status, dane: male(JSON.parse(t)) }; } catch { throw opisNieJson(t, r.status, host).blad; }
}

/** Cały rocznik: bez limitu; przy liście krótszej niż totalCount — ponowienie z limit=totalCount+500. */
export async function rocznik(kod, rok, pobierz = json) {
  const host = DZIENNIKI[kod][1];
  const baza = `https://${host}/api/eli/acts/POL_WOJ_${kod}/${rok}`;
  let { dane } = await pobierz(baza, host);
  let items = dane?.items ?? [];
  const total = Number(dane?.totalcount ?? items.length);
  if (items.length < total) {
    ({ dane } = await pobierz(`${baza}?limit=${total + 500}&offset=0`, host));
    items = dane?.items ?? items;
  }
  return { items, total, pelny: items.length >= total };
}

/** Powiązania z rejestru dziennika; kierunek z opisu. */
export function powiazania(rej) {
  return (rej?.actrelations ?? []).flatMap((r) => (r.legalactsrelated ?? []).map((a) => ({
    relacja: r.description ?? r.relationtype ?? null, rok: a.year ?? null, pozycja: a.position ?? null, rodzaj: a.legalacttype ?? null,
    data_aktu: data(a.actdate), opis: a.description ?? null })));
}

async function tekstPdf(url, host) {
  const r = await get(url, host);
  if (!r.ok) throw new Error(`${host}: PDF HTTP ${r.status}.`);
  const dane = new Uint8Array(await r.arrayBuffer());
  const pdfjs = await import("pdfjs-dist/legacy/build/pdf.mjs");
  if (!globalThis.pdfjsWorker) globalThis.pdfjsWorker = await import("pdfjs-dist/legacy/build/pdf.worker.mjs");
  const doc = await pdfjs.getDocument({ data: dane, isEvalSupported: false, disableFontFace: true, verbosity: 0 }).promise;
  const strony = [], bez = [];
  for (let i = 1; i <= doc.numPages; i++) {
    const s = joinLineItems((await (await doc.getPage(i)).getTextContent()).items).replace(/[ \t]+/g, " ").trim();
    if ((s.match(/\p{L}/gu) ?? []).length < 40) bez.push(i);
    strony.push(s);
  }
  // Nagłówki stron dziennika i stopki podpisu elektronicznego (jak w prawo-pl-edzienniki).
  let tekst = strony.join("\n").split("\n").filter((l) => !/^\s*Dziennik Urzędowy Województwa .*[–—-]\s*\d+\s*[–—-]\s*Poz\.\s*\d+\s*$/iu.test(l)
    && !/^\s*Id:\s*[0-9A-F-]{20,}.*Podpisany\s*$/iu.test(l) && !/^\s*Strona\s+\d+\s*$/iu.test(l)).join("\n");
  try { tekst = stripPdfPageHeaders(tekst) ?? tekst; } catch { /* nagłówki zostają */ }
  return { tekst, liczba_stron: doc.numPages, strony_bez_tekstu: bez };
}

/** Fragment: cała jednostka „§ N” do następnej albo okno ~600 znaków wokół frazy. */
export function fragment(tekst, f) {
  const jedn = /^\s*§\s*(\d+\w*)\s*$/.exec(f);
  if (jedn) {
    const re = new RegExp(`(^|\\n)\\s*§\\s*${jedn[1]}\\.[\\s\\S]*?(?=\\n\\s*§\\s*\\d+\\w*\\.|$)`);
    const m = re.exec(tekst);
    return m ? m[0].trim() : null;
  }
  const i = zwin(tekst).indexOf(zwin(f));
  return i < 0 ? null : tekst.slice(Math.max(0, i - 300), i + f.length + 300).trim();
}

const odp = (w) => ({ content: [{ type: "text", text: JSON.stringify(w, null, 2) }] });
const baza = { query_type: "akt_prawa_miejscowego", source: "dzienniki-wojewodzkie" };
const bladW = (detail, kod) => ({ status: "ERROR", ...baza, detail, ...(kod ? { wyszukiwarka: `https://${DZIENNIKI[kod][1]}/` } : {}),
  uwaga: "Brak odpowiedzi dziennika ≠ brak aktu — sprawdź w wyszukiwarce dziennika (adres wyżej).", retrieved_at: new Date().toISOString() });
const WOJ = z.string().min(2).max(40).describe("kod (DS, KP, LB=lubelskie, LS=lubuskie, LD, MP, MZ, OP, PK, PL=podlaskie, PM, SL, SK, WM, WP, ZP) albo nazwa województwa");
const server = owinSerwer(globalThis.__LEX_MCP_WSPOLNY ?? new McpServer({ name: "dzu-connector", version: "1.0.0" }));

server.registerTool("dzu_szukaj", {
  title: "Dziennik urzędowy województwa — wyszukiwanie aktów prawa miejscowego",
  description: "Akty z dziennika urzędowego województwa (uchwały rad gmin/powiatów/sejmików, zarządzenia, rozporządzenia wojewody, " +
    "rozstrzygnięcia nadzorcze, obwieszczenia t.j.). Wszystkie słowa frazy w tytule (bez diakrytyków), rocznik pobierany w całości. " +
    "Bez `rok`: 3 najnowsze roczniki. FOUND/NOT_FOUND (tylko gdy roczniki pobrane w całości)/ERROR. Szczegóły, powiązania i treść: dzu_akt.",
  inputSchema: { wojewodztwo: WOJ, fraza: z.string().min(3).max(200).describe("np. 'stawek podatku od nieruchomości Siemianowic'"),
    rok: z.number().int().min(2009).max(2100).optional(), strona: z.number().int().min(1).optional(), limit: z.number().int().min(1).max(50).optional() },
}, async ({ wojewodztwo, fraza, rok, strona = 1, limit = 20 }) => {
  const kod = kodWojewodztwa(wojewodztwo);
  if (!kod) return odp(bladW(`Nieznane województwo „${wojewodztwo}” — podaj kod (np. DS, LB = lubelskie, LS = lubuskie) albo nazwę.`));
  const biezacy = new Date().getFullYear();
  const lata = rok ? [rok] : [biezacy, biezacy - 1, biezacy - 2];
  const wszystkie = [], niepelne = [], przeszukane = [];
  let techniczne = 0;
  try {
    for (const r of lata) {
      if (budzetWyczerpany()) { niepelne.push(`${r} (budżet czasu)`); continue; }
      const rc = await rocznik(kod, r);
      przeszukane.push(r);
      if (!rc.pelny) niepelne.push(`${r} (${rc.items.length} z ${rc.total})`);
      const f = filtruj(rc.items, fraza, kod, r);
      techniczne += f.techniczne;
      wszystkie.push(...f.trafienia);
    }
  } catch (e) {
    if (!wszystkie.length) return odp(bladW(String(e?.message ?? e), kod));
    niepelne.push(String(e?.message ?? e));
  }
  wszystkie.sort((a, b) => b.rok - a.rok || b.pozycja - a.pozycja);
  const uwagi = [`Dziennik: ${DZIENNIKI[kod][0]} (${DZIENNIKI[kod][1]}); przeszukane roczniki: ${przeszukane.join(", ") || "brak"}.`,
    "Dopasowanie po tytule; status z listy dziennika bywa nieaktualny — przed powołaniem dzu_akt (powiązania: uchylenia, rozstrzygnięcia nadzorcze, sprostowania)."];
  if (niepelne.length) uwagi.push(`NIEPEŁNE: ${niepelne.join("; ")} — brak trafienia nie dowodzi braku aktu.`);
  if (techniczne) uwagi.push(`Pominięte pozycje techniczne: ${techniczne}.`);
  if (!wszystkie.length) return odp({ status: niepelne.length ? "ERROR" : "NOT_FOUND", ...baza, liczba_trafien: 0, uwaga: uwagi.join(" "),
    wyszukiwarka: `https://${DZIENNIKI[kod][1]}/`, retrieved_at: new Date().toISOString() });
  const od = (strona - 1) * limit;
  return odp({ status: "FOUND", ...baza, liczba_trafien: wszystkie.length, strona, stron: Math.ceil(wszystkie.length / limit),
    uwaga: uwagi.join(" "), kandydaci: wszystkie.slice(od, od + limit), retrieved_at: new Date().toISOString() });
});

server.registerTool("dzu_akt", {
  title: "Dziennik urzędowy województwa — akt: metadane, powiązania, treść z PDF",
  description: "Akt po województwie, roku i pozycji: tytuł, rodzaj, status, data aktu i data ogłoszenia (vacatio legis liczy się od ogłoszenia), " +
    "cytat urzędowy, powiązania z rejestru dziennika (uchyla / uchylany przez, zmienia, sprostowania, rozstrzygnięcia nadzorcze — nieważność w całości lub w części). " +
    "`tekst: true` — treść z urzędowego PDF (`fragment`: '§ 3' albo fraza). FOUND/NOT_FOUND/ERROR.",
  inputSchema: { wojewodztwo: WOJ, rok: z.number().int().min(2009).max(2100), pozycja: z.number().int().min(1),
    tekst: z.boolean().optional(), fragment: z.string().max(200).optional() },
}, async ({ wojewodztwo, rok, pozycja, tekst, fragment: frag }) => {
  const kod = kodWojewodztwa(wojewodztwo);
  if (!kod) return odp(bladW(`Nieznane województwo „${wojewodztwo}”.`));
  const host = DZIENNIKI[kod][1];
  try {
    const { status, dane } = await json(adres(kod, rok, pozycja), host);
    if (!dane || dane.code === "WDU_D" || (!dane.title && !dane.pos)) return odp({ status: "NOT_FOUND", ...baza,
      uwaga: `${cytat(kod, rok, pozycja)}: brak aktu (HTTP ${status}${status === 204 ? ", KP: luka w numeracji" : ""}) albo pozycja techniczna.`,
      wyszukiwarka: `https://${host}/`, retrieved_at: new Date().toISOString() });
    let rej = null;
    try { rej = (await json(`https://${host}/api/legalact?year=${rok}&journal=0&position=${pozycja}`, host)).dane; } catch { /* best-effort */ }
    const pow = powiazania(rej);
    const uwagi = [];
    if (rej?.istechnicalposition) uwagi.push("Pozycja techniczna — pod tym numerem nie opublikowano aktu.");
    const opisStatusu = rej?.actstatus?.description ?? null;
    if (pow.some((p) => /nieważno/i.test(p.relacja ?? "") && /^ma /i.test(p.relacja ?? ""))) uwagi.push("Akt ma rozstrzygnięcie nadzorcze (nieważność) — sprawdź jego zakres w tytule/treści rozstrzygnięcia (dzu_akt na jego pozycji).");
    const wynik = { status: "FOUND", ...baza, result: { identyfikator: cytat(kod, rok, pozycja), tytul_lub_nazwa: String(dane.title ?? "").replace(/\s+/g, " ").trim(),
      rodzaj: dane.type ?? null, organ: (dane.releasedby ?? []).join("; ") || null, status: dane.status ?? null, status_rejestru: opisStatusu || null,
      data_aktu: data(dane.announcementdate), data_ogloszenia: data(dane.promulgation), obowiazuje_od_rejestr: rej?.bindingdatefrom || null,
      slowa_kluczowe: dane.keywords ?? [], powiazania: pow, url_pdf: `${adres(kod, rok, pozycja)}/text.pdf`, url_zrodlowy: `https://${host}/` },
      retrieved_at: new Date().toISOString() };
    if (tekst || frag) {
      const t = await tekstPdf(`${adres(kod, rok, pozycja)}/text.pdf`, host);
      if (t.strony_bez_tekstu.length) uwagi.push(`Strony bez warstwy tekstowej (skan/rysunek): ${t.strony_bez_tekstu.join(", ")} — ich treści nie odczytano.`);
      if (frag) {
        const f = fragment(t.tekst, frag);
        wynik.result.fragment = f;
        if (!f) uwagi.push(`Nie znaleziono „${frag}” w tekście PDF${t.strony_bez_tekstu.length ? " (część stron bez tekstu)" : ""}.`);
      } else wynik.result.tekst = t.tekst.length > 60000 ? t.tekst.slice(0, 60000) + "\n[…ucięte — użyj `fragment`]" : t.tekst;
      wynik.result.liczba_stron = t.liczba_stron;
    }
    if (uwagi.length) wynik.uwaga = uwagi.join(" ");
    return odp(wynik);
  } catch (e) { return odp(bladW(String(e?.message ?? e), kod)); }
});

if (!globalThis.__LEX_MCP_WSPOLNY && process.argv[1] && fileURLToPath(import.meta.url) === realpathSync(process.argv[1])) {
  await server.connect(new StdioServerTransport());
  console.error("dzu-mcp-server: nasłuchuję na stdio (MCP)");
}
