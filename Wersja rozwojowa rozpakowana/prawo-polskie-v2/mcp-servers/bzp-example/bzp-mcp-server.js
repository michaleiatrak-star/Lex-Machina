#!/usr/bin/env node
/**
 * bzp-mcp-server.js — Biuletyn Zamówień Publicznych (platforma e-Zamówienia, ogłoszenia krajowe od 2021).
 *
 * GET https://ezamowienia.gov.pl/mo-board/api/v1/notice — publiczne, bez klucza. Pomiary 2026-12-08:
 *  • wymagane: NoticeType, PublicationDateFrom, PublicationDateTo (RRRR-MM-DD), PageSize (≤ 100);
 *  • filtry DZIAŁAJĄCE po stronie serwera: OrderObject (przedmiot), CpvCode (także kody dodatkowe),
 *    OrganizationName (zamawiający), OrganizationProvince (PL22 itd.);
 *  • IGNOROWANE bez błędu: OrganizationNationalId (NIP), BzpNumber, PageNumber — stronicowania brak:
 *    najwyżej 100 najstarszych ogłoszeń z okresu; dalsze = przesunięcie daty „od” (robimy to sami);
 *  • odpowiedź: tablica; `htmlBody` = pełna treść ogłoszenia (HTML, 20–50 kB);
 *  • przeciążenie: HTTP 503 ze stroną nginx — ponawiamy po 4 i 8 s;
 *  • zła wartość NoticeType/OrderType → HTTP 400 z opisem pola (ProblemDetails).
 * Starsze ogłoszenia (PZP 2004, do 2020) — archiwum bzp.uzp.gov.pl, poza tym konektorem.
 */
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { realpathSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { sygnal, owinSerwer, opisBleduSieci, budzetWyczerpany } from "../wspolne/budzet.mjs";

const HOST = "ezamowienia.gov.pl";
const API = `https://${HOST}/mo-board/api/v1/notice`;
const LIMIT = 100;
export const TYPY = {
  ContractNotice: "ogłoszenie o zamówieniu", TenderResultNotice: "ogłoszenie o wyniku postępowania",
  AgreementIntentionNotice: "ogłoszenie o zamiarze zawarcia umowy", AgreementUpdateNotice: "ogłoszenie o zmianie umowy",
  ContractPerformingNotice: "ogłoszenie o wykonaniu umowy", CompetitionNotice: "ogłoszenie o konkursie",
  CompetitionResultNotice: "ogłoszenie o wynikach konkursu", TenderPlanNotice: "plan postępowań",
};
export const WOJ = { dolnośląskie: "PL02", "kujawsko-pomorskie": "PL04", lubelskie: "PL06", lubuskie: "PL08", łódzkie: "PL10",
  małopolskie: "PL12", mazowieckie: "PL14", opolskie: "PL16", podkarpackie: "PL18", podlaskie: "PL20", pomorskie: "PL22",
  śląskie: "PL24", świętokrzyskie: "PL26", "warmińsko-mazurskie": "PL28", wielkopolskie: "PL30", zachodniopomorskie: "PL32" };
const RODZAJ = { Works: "roboty budowlane", Delivery: "dostawy", Services: "usługi" };
const opoznienie = (ms) => new Promise((ok) => setTimeout(ok, ms));

/** Kod TERYT województwa (PLnn) z nazwy albo kodu. */
export function kodWoj(w) {
  if (!w) return null;
  const t = String(w).trim();
  if (/^PL\d{2}$/i.test(t)) return t.toUpperCase();
  return WOJ[t.toLocaleLowerCase("pl").replace(/^woj(ewództwo|\.)?\s*/, "")] ?? null;
}

/** Parametry zapytania tylko z pól, które serwer rzeczywiście filtruje. */
export function parametry(a, od) {
  const p = new URLSearchParams({ NoticeType: a.typ ?? "ContractNotice", PublicationDateFrom: od, PublicationDateTo: a.dataDo, PageSize: String(LIMIT) });
  if (a.przedmiot?.trim()) p.set("OrderObject", a.przedmiot.trim());
  if (a.cpv?.trim()) p.set("CpvCode", a.cpv.trim().replace(/-\d$/, ""));
  if (a.zamawiajacy?.trim()) p.set("OrganizationName", a.zamawiajacy.trim());
  const w = kodWoj(a.wojewodztwo);
  if (w) p.set("OrganizationProvince", w);
  return p;
}

/** HTML ogłoszenia → zwykły tekst (sekcje w osobnych liniach). */
export function tekstHtml(html) {
  return String(html ?? "").replace(/<(script|style)[\s\S]*?<\/\1>/gi, "").replace(/<br\s*\/?>|<\/(p|div|h\d|li|tr)>/gi, "\n")
    .replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, "\"")
    .replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(Number(n))).replace(/[ \t]+/g, " ").replace(/ *\n */g, "\n").replace(/\n{3,}/g, "\n\n").trim();
}

export function karta(x, zTrescia = false) {
  const k = { numer: x.bzpNumber ?? x.noticeNumber ?? null, numer_ogloszenia: x.noticeNumber ?? null, rodzaj_ogloszenia: TYPY[x.noticeType] ?? x.noticeType ?? null,
    tytul_lub_nazwa: x.orderObject ? String(x.orderObject).replace(/\s+/g, " ").trim() : null, rodzaj_zamowienia: RODZAJ[x.orderType] ?? x.orderType ?? null,
    zamawiajacy: x.organizationName ?? null, miejscowosc: x.organizationCity ?? null, nip_zamawiajacego: x.organizationNationalId ?? null,
    cpv: x.cpvCode ?? null, data_publikacji: String(x.publicationDate ?? "").slice(0, 10) || null,
    termin_ofert: x.submittingOffersDate ?? null, ponizej_progow_ue: x.isTenderAmountBelowEU ?? null, wynik: x.procedureResult ?? null,
    wykonawcy: x.contractors ?? null, id_postepowania: x.tenderId ?? null,
    url_zrodlowy: x.objectId ? `https://${HOST}/mo-client-board/bzp/notice-details/id/${x.objectId}` : `https://${HOST}/mo-client-board/bzp/list` };
  if (zTrescia) k.tresc = tekstHtml(x.htmlBody).slice(0, 40000);
  return k;
}

async function zapytaj(p, fetcher = fetch, czekaj = opoznienie) {
  for (let proba = 0; ; proba += 1) {
    let r;
    try { r = await fetcher(`${API}?${p}`, { headers: { accept: "application/json" }, signal: sygnal(40000) }); }
    catch (e) { throw new Error(opisBleduSieci(e, HOST)); }
    const t = await r.text();
    if ((r.status === 503 || r.status === 429) && proba < 2 && !budzetWyczerpany()) { await czekaj(4000 * 2 ** proba); continue; }
    let d;
    try { d = JSON.parse(t); } catch { throw new Error(`${HOST}: HTTP ${r.status} — ${r.status >= 500 ? "serwer przeciążony lub przerwa techniczna (to nie brak ogłoszeń); spróbuj za chwilę" : "odpowiedź nie jest JSON"}.`); }
    if (r.status >= 400) throw new Error(`${HOST}: HTTP ${r.status}: ${Object.entries(d?.errors ?? {}).map(([k, v]) => `${k}: ${[].concat(v).join(" ")}`).join("; ") || d?.title || "błąd zapytania"}`);
    return Array.isArray(d) ? d : [];
  }
}

/** Do `okna` zapytań: każde kolejne od daty ostatniego ogłoszenia (serwer nie stronicuje); duplikaty po numerze. */
export async function szukaj(a, { fetcher = fetch, czekaj = opoznienie, okna = 3 } = {}) {
  const widziane = new Map();
  let od = a.dataOd, obciete = false;
  for (let i = 0; i < okna; i += 1) {
    const partia = await zapytaj(parametry(a, od), fetcher, czekaj);
    for (const x of partia) widziane.set(x.noticeNumber ?? x.bzpNumber ?? x.objectId, x);
    if (partia.length < LIMIT) { obciete = false; break; }
    obciete = true;
    const ostatnia = partia.map((x) => String(x.publicationDate ?? "").slice(0, 10)).sort().pop();
    if (!ostatnia || ostatnia <= od || ostatnia > a.dataDo) break;
    od = ostatnia;
    if (budzetWyczerpany()) break;
  }
  return { lista: [...widziane.values()], obciete };
}

const odp = (w) => ({ content: [{ type: "text", text: JSON.stringify(w, null, 2) }] });
const baza = { query_type: "ogloszenie_bzp", source: "e-zamowienia-bzp" };
const DATA = z.string().regex(/^\d{4}-\d{2}-\d{2}$/);
const server = owinSerwer(globalThis.__LEX_MCP_WSPOLNY ?? new McpServer({ name: "bzp-connector", version: "1.0.0" }));

server.registerTool("bzp_szukaj", {
  title: "BZP (e-Zamówienia) — ogłoszenia krajowe",
  description: "Ogłoszenia Biuletynu Zamówień Publicznych (platforma e-Zamówienia, od 2021): o zamówieniu, o wyniku, o zamiarze zawarcia umowy, " +
    "o zmianie i wykonaniu umowy, konkursy, plany postępowań. Filtry serwera: przedmiot (fraza w tytule), CPV, zamawiający (nazwa), województwo; " +
    "zakres dat publikacji wymagany (do 92 dni). NIP zamawiającego filtrowany lokalnie. `tresc: true` = pełna treść ogłoszeń (najwyżej 5). " +
    "Ogłoszenia unijne (TED) i sprzed 2021 r. — poza zakresem. FOUND/NOT_FOUND/ERROR.",
  inputSchema: {
    przedmiot: z.string().max(200).optional(), cpv: z.string().max(12).optional().describe("np. 45321000 albo 45321000-3"),
    zamawiajacy: z.string().max(200).optional(), nip: z.string().max(13).optional().describe("NIP zamawiającego (filtr lokalny — API go ignoruje)"),
    wojewodztwo: z.string().max(30).optional().describe("nazwa albo kod PLnn"), typ: z.enum(Object.keys(TYPY)).optional().describe("domyślnie ContractNotice"),
    dataOd: DATA, dataDo: DATA, tresc: z.boolean().optional(), limit: z.number().int().min(1).max(100).optional(),
  },
}, async (a) => {
  const dni = (Date.parse(a.dataDo) - Date.parse(a.dataOd)) / 864e5;
  if (!(dni >= 0) || dni > 92) return odp({ status: "ERROR", ...baza, detail: "Zakres dat: dataOd ≤ dataDo, najwyżej 92 dni (API zwraca najwyżej 100 ogłoszeń na zapytanie)." });
  if (a.wojewodztwo && !kodWoj(a.wojewodztwo)) return odp({ status: "ERROR", ...baza, detail: `Nieznane województwo „${a.wojewodztwo}”.` });
  try {
    let { lista, obciete } = await szukaj(a);
    const nip = a.nip?.replace(/\D/g, "");
    if (nip) lista = lista.filter((x) => String(x.organizationNationalId ?? "").replace(/\D/g, "") === nip);
    lista.sort((x, y) => String(y.publicationDate).localeCompare(String(x.publicationDate)));
    const uwagi = ["Dane z ogłoszeń wpisuje zamawiający; termin składania ofert i ewentualne sprostowania sprawdź w ogłoszeniu (url_zrodlowy) i w ogłoszeniach o zmianie."];
    if (obciete) uwagi.unshift("WYNIK NIEPEŁNY: API zwraca najwyżej 100 ogłoszeń na zapytanie i nie stronicuje — zawęź daty albo dodaj filtr.");
    if (!lista.length) return odp({ status: obciete ? "ERROR" : "NOT_FOUND", ...baza, liczba_trafien: 0, uwaga: uwagi.join(" "), retrieved_at: new Date().toISOString() });
    const limit = a.limit ?? 30;
    return odp({ status: "FOUND", ...baza, liczba_trafien: lista.length, uwaga: uwagi.join(" "),
      kandydaci: lista.slice(0, limit).map((x, i) => karta(x, a.tresc && i < 5)), retrieved_at: new Date().toISOString() });
  } catch (e) { return odp({ status: "ERROR", ...baza, detail: String(e?.message ?? e), url_wyszukiwarki: `https://${HOST}/mo-client-board/bzp/list`, retrieved_at: new Date().toISOString() }); }
});

if (!globalThis.__LEX_MCP_WSPOLNY && process.argv[1] && fileURLToPath(import.meta.url) === realpathSync(process.argv[1])) {
  await server.connect(new StdioServerTransport());
  console.error("bzp-mcp-server: nasłuchuję na stdio (MCP)");
}
