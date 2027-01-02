#!/usr/bin/env node
/**
 * isap-eli-mcp-server.js — REALNY, uruchamialny serwer MCP dla Sejm ELI API
 * (Dziennik Ustaw / Monitor Polski), zgodny z protokołem opisanym w
 * shared/MCP-INTEGRACJA.md i schematem odpowiedzi z
 * shared/SCHEMAT-ODPOWIEDZI-MCP.md.
 *
 * ⚠️ STATUS UCZCIWY: ten serwer POPRAWNIE implementuje protokół MCP (uruchamia
 * się, odpowiada na `tools/list`, `tools/call` — zweryfikowane w tej sesji
 * realnym klientem MCP, patrz self-test poniżej). Samo zapytanie sieciowe do
 * `api.sejm.gov.pl` ✅ PRZETESTOWANE wobec żywego API 2026-09-27g (poprzednio nie było —
 * w którym to piszę, ma dostęp sieciowy ograniczony do listy dozwolonych
 * domen (npm/pypi/github i pokrewne), NIE obejmuje domen .gov.pl. Kształt
 * odpowiedzi Sejm ELI API (pola JSON) trzeba zweryfikować przy pierwszym
 * uruchomieniu w środowisku z realnym dostępem sieciowym.
 *
 * Narzędzie udostępniane: `isap_lookup` — nazwa zgodna z konwencją z
 * shared/KONEKTORY-REKOMENDOWANE.md ("np. isap_lookup, saos_search, ...").
 *
 * Uruchomienie:
 *   node isap-eli-mcp-server.js
 * (komunikacja przez stdio — tak podłącza się serwery MCP lokalne w Claude
 * Desktop / Claude Code; do zdalnego użycia potrzebny wariant Streamable HTTP,
 * poza zakresem tego pliku)
 *
 * Konfiguracja w kliencie MCP (przykład dla Claude Desktop/Code,
 * claude_desktop_config.json):
 *   {
 *     "mcpServers": {
 *       "isap-eli": {
 *         "command": "node",
 *         "args": ["/sciezka/do/isap-eli-mcp-server.js"]
 *       }
 *     }
 *   }
 */

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { realpathSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { createHash } from "node:crypto";
import dnsP from "node:dns/promises";
import net from "node:net";
import tls from "node:tls";
import { sygnal, owinSerwer, budzetWyczerpany, pozostalyBudzet } from "../wspolne/budzet.mjs";
import { KOLIZJE } from "./kolizje-dane.mjs";
import {
  articleFootnotes, articleWording, documentBodySize, documentWords, extractPageFootnotes, joinLineItems, normalizeArticleId,
  repairDzuPdfEncoding, splitArticles, splitParagraphs, stripPdfPageHeaders, stripTrailingHeadings,
} from "../wspolne/akt-pdf.mjs";

const ELI_BASE_URL = "https://api.sejm.gov.pl/eli/acts"; // ✅ zweryfikowane wobec żywego API 2026-09-27g
// Drugi urzędowy host tego samego API (portal ELI, eli.gov.pl/api): ten sam JSON i te same pliki,
// sprawdzone 2026-12-08 (metryka, /references, /search, text.pdf, text/U/<plik>). Używany, gdy
// api.sejm.gov.pl odpowiada odmową zapory (F5 „Request Rejected”), stroną ochrony albo 5xx.
// Zwykłe zapytanie z tym samym User-Agentem: to nie jest obejście zapory, tylko drugi publikator.
export const ELI_ZAPASOWY_URL = "https://eli.gov.pl/api/acts";
const ELI_HOSTY = [ELI_BASE_URL, ELI_ZAPASOWY_URL];
let eliZapasowyDo = 0; // po odmowie głównego hosta przez 10 min pytamy od razu zapasowy
let eliZapasowyLicznik = 0; // odpowiedzi z zapasowego hosta (do pola zrodlo_zastepcze, zgł. #180)

/** Ta sama ścieżka na zapasowym hoście ELI albo null dla adresu spoza API ELI. */
export function eliNaZapasowym(url) {
  return String(url).startsWith(`${ELI_BASE_URL}/`) ? ELI_ZAPASOWY_URL + String(url).slice(ELI_BASE_URL.length) : null;
}

/** Czy odpowiedź głównego hosta jest odmową (a nie danymi ani brakiem aktu). */
export function eliOdmowa(resp, json) {
  if (!resp) return true;
  if (resp.status === 403 || resp.status === 429 || resp.status >= 500) return true;
  if (!resp.ok) return false;
  const typ = resp.headers?.get?.("content-type") ?? "";
  return json ? !/json/i.test(typ) : /text\/html/i.test(typ);
}

/** fetch po API ELI: najpierw główny host, przy odmowie zapory zapasowy (eli.gov.pl/api).
 * `ms` = limit czasu każdej próby osobno (wspólny sygnał zerwałby też próbę zapasową). */
export async function eliFetch(url, ms, { json = false, fetchFn = (u, o) => fetch(u, o), teraz = Date.now } = {}) {
  const zapasowy = eliNaZapasowym(url);
  if (!zapasowy) return fetchFn(url, { signal: sygnal(ms) });
  const kolejnosc = teraz() < eliZapasowyDo ? [zapasowy, url] : [url, zapasowy];
  let blad, ostatnia = null;
  // Jeden z serwerów api.sejm.gov.pl odpowiada „Act not found” o akcie, który pozostałe mają (DU/1997/517,
  // 2026-12-27: co trzecie zapytanie). Brak aktu jest brakiem dopiero, gdy potwierdzi go drugi host.
  let brak = null;
  for (const u of kolejnosc) {
    let resp = null;
    try {
      resp = await fetchFn(u, { signal: sygnal(ms) });
    } catch (e) {
      if (/budżet czasu/i.test(String(e?.message ?? ""))) throw e;
      blad = e;
    }
    if (resp?.status === 404) {
      if (brak) return brak;
      brak = resp;
      continue;
    }
    if (resp && !eliOdmowa(resp, json)) {
      if (brak) return resp;
      if (u === zapasowy) { eliZapasowyDo = teraz() + 600_000; eliZapasowyLicznik++; }
      else if (kolejnosc[0] === zapasowy) eliZapasowyDo = 0; // główny znowu odpowiada
      return resp;
    }
    ostatnia = resp ?? ostatnia;
  }
  if (brak ?? ostatnia) return brak ?? ostatnia;
  throw blad;
}
export function _resetEliZapasowy() { eliZapasowyDo = 0; }

const server = owinSerwer(globalThis.__LEX_MCP_WSPOLNY ?? new McpServer({
  name: "isap-eli-connector",
  version: "1.0.0",
}));

// Zgł. #180: odpowiedź oparta (choćby częściowo) na eli.gov.pl niesie jawne pole zrodlo_zastepcze.
export function oznaczZastepcze(wynik, uzyto) {
  if (!uzyto || !wynik || typeof wynik !== "object") return wynik;
  return { ...wynik, zrodlo_zastepcze: { host: "eli.gov.pl/api", powod: "api.sejm.gov.pl odmówił (zapora F5, 403/429/5xx albo HTML zamiast JSON)",
    uwaga: "Ten sam urzędowy zbiór ELI i te same identyfikatory; url_zrodlowy pozostaje adresem kanonicznym api.sejm.gov.pl." } };
}
const rejestrujIsap = server.registerTool.bind(server);
const registerTool = (nazwa, meta, handler) => rejestrujIsap(nazwa, meta, async (...a) => {
  const przed = eliZapasowyLicznik;
  const odp = await handler(...a);
  if (eliZapasowyLicznik === przed) return odp;
  try {
    const tekst = odp?.content?.[0]?.text;
    return { ...odp, content: [{ type: "text", text: JSON.stringify(oznaczZastepcze(JSON.parse(tekst), true), null, 2) }, ...odp.content.slice(1)] };
  } catch { return odp; }
});

// ⛔ POPRAWKA 2026-09-27o (AUDYT-2026-09-27o) — zmierzone na żywym ELI:
//  (1) status ELI przepuszczany bez mapowania poza schemat 4 wartości: „akt posiada tekst jednolity”
//      (Kodeks cywilny DU/1964/93) wychodził jako surowy tekst. Mapowanie niżej; naprawa z 27h
//      trafiła tylko do pluginu spoza repozytorium (F-211).
//  (2) kandydaci AMBIGUOUS bez tytułu i statusu („DU 2018 poz. 1000”) — nie do wyboru.
//  (3) brak odczytu po identyfikatorze (`eli`: DU/1964/93) — ŹRÓDŁO-0 HARDGATE nie miało narzędzia MCP.
//  (4) przy „akt posiada tekst jednolity” — ustalenie AKTUALNEGO t.j.: /references → „Inf. o tekście
//      jednolitym” → od najnowszego pierwszy „obowiązujący” (DU/2025/1071 „wygaśnięcie aktu” = t.j.
//      zastąpiony, nie akt uchylony).
// Statusy ELI (zmierzone 27o na 2009 pozycjach): obowiązujący, akt objęty tekstem jednolitym,
// wygaśnięcie aktu, akt jednorazowy, uznany za uchylony, uchylony, nieobowiązujący - uchylona
// podstawa prawna, akt posiada tekst jednolity, bez statusu.
// „akt jednorazowy” (zgł. 2026-12-21, wzór legal-cite-pl 11.11.2026): ELI ma go jako obowiązujący (IN_FORCE);
// to akt jednego zdarzenia (ratyfikacja, utworzenie uczelni, obszar Natura 2000), którego przepisy mogły zostać
// wykonane. Dawniej „nieznany” — brzmienie podajemy jako obowiązujące z flagą akt_jednorazowy i ostrzeżeniem.
export function mapujStatusEli(status, tytul = "") {
  const s = String(status ?? "").toLowerCase();
  if (s === "obowiązujący" || s === "akt jednorazowy") return "obowiazuje";
  if (s.includes("tekst jednolity") || s.includes("tekstem jednolitym")) return "tekst_jednolity_nieaktualny";
  if (s.includes("wygaśnięcie") && /jednolitego tekstu/i.test(tytul)) return "tekst_jednolity_nieaktualny";
  if (/uchyl|wygaśnięcie|nieobowiązując|utrat/.test(s)) return "uchylony";
  return "nieznany";
}

export const jestAktemJednorazowym = (status) => String(status ?? "").toLowerCase() === "akt jednorazowy";
export const OSTRZEZENIE_JEDNORAZOWY = "⚠️ Akt jednorazowy (status w ELI): dotyczy jednego zdarzenia, a jego przepisy mogły " +
  "zostać wykonane (skonsumowane) — sprawdź, czy norma ma jeszcze zastosowanie.";

// Umowy międzynarodowe ELI publikuje jako PDF drukowany dwujęzycznie w dwóch kolumnach: konwersja na tekst
// przeplata kolumny PL i obcą (zmierzone w legal-cite-pl na EKPCz), więc odczyt nie jest wiarygodny.
const TYPY_UMOWY_MIEDZYNARODOWEJ = ["konwencja", "umowa międzynarodowa", "umowa", "protokół", "traktat", "porozumienie", "karta"];
/** Powód odmowy odczytu treści dla umowy międzynarodowej albo null. */
export function odmowaUmowyMiedzynarodowej(meta, urlPdf) {
  const typ = String(meta?.type ?? "").toLowerCase().trim();
  if (!TYPY_UMOWY_MIEDZYNARODOWEJ.includes(typ)) return null;
  return `${meta.type} (${String(meta.title ?? "").slice(0, 120)}): umowy międzynarodowe są w ELI tylko jako PDF drukowany ` +
    "dwujęzycznie w dwóch kolumnach — konwersja na tekst przeplata kolumny, więc treści nie podaję. " +
    `Wiążący jest PDF: ${urlPdf} (odczyt wzrokowy, oznaczony jako niedeterministyczny).`;
}

/** Ustalenie brzmienia na dzień z listy aktów zmieniających po t.j. (już ograniczonej do ogłoszonych do dnia).
 *  Wołać tylko z pełną listą: zmianyPoTj czyta najwyżej 40 pozycji (zmianyUciete). */
export function ustalenieNaDzien(zmiany, naDzien, tjIdentyfikator, tjData) {
  if (!Array.isArray(zmiany)) return null;
  const wZyciu = zmiany.filter((z) => !z.wejscie_w_zycie || z.wejscie_w_zycie <= naDzien);
  if (!wZyciu.length) {
    return { kod: zmiany.length ? "ustalone_brak_nowelizacji_w_zyciu" : "potwierdzone_brak_nowelizacji", pewne: !zmiany.length,
      opis: `Bez zmian — od t.j. ${tjIdentyfikator}${tjData ? ` (ogłoszony ${tjData})` : ""} do ${naDzien} nie weszła w życie ` +
        "żadna nowelizacja ustawy (wykaz „Akty zmieniające” w ELI)" +
        (zmiany.length ? `; ${zmiany.length} ogłoszona wcześniej wchodzi w życie później (data całej ustawy — sprawdź przepis o wejściu w życie).` : ".") };
  }
  return null;
}

const pozycja = (p) => ({
  identyfikator: `${p.publisher ?? "DU"} ${p.year} poz. ${p.pos}`,
  eli: p.ELI ?? `${p.publisher ?? "DU"}/${p.year}/${p.pos}`,
  tytul_lub_nazwa: p.title ?? null,
  status_obowiazywania: mapujStatusEli(p.status, p.title),
  status_eli: p.status ?? null,
  ...(jestAktemJednorazowym(p.status) ? { akt_jednorazowy: true } : {}),
  data_publikacji_lub_wyroku: p.announcementDate ?? p.promulgation ?? null,
  url_zrodlowy: `https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=W${p.publisher ?? "DU"}${p.year}${String(p.pos).padStart(7, "0")}`,
});

const nazwaAktu = (t) => String(t ?? "").toLowerCase().replace(/[–—]/g, "-").replace(/\s+/g, " ").replace(/[.\s]+$/, "").trim();
const NOWELIZACJA = /\bo zmianie\b|\bzmieniając|\bw sprawie zmiany\b|\bo uzupełnieniu\b/i;

/** 0 akt bazowy (tytuł = zapytanie), 1 aktualny t.j. tego aktu, 2 inne, 3 bazowy uchylony, 4 nowelizacja, 5 t.j. zastąpiony. */
export function rangaKandydata(p, zapytanie) {
  // „ustawa o transporcie drogowym” — tytuł aktu to „Ustawa z dnia … o transporcie drogowym”: rodzaj aktu
  // z początku zapytania nie jest częścią nazwy (zgł. 2026-11-13: akt bazowy nie był rozpoznany).
  const q = nazwaAktu(zapytanie).replace(/^(?:ustaw[aęyą]|rozporządzeni[eua])\s+(?=o\b|w\b|dotycząc)/u, "");
  const t = nazwaAktu(p.title);
  // „Ustawa z dnia … 1964 r. - Kodeks …” albo bez myślnika („… 2000 r. Kodeks spółek handlowych”).
  const nazwa = t.replace(/^.*?\b\d{4} r\.(?: -)? /, "");
  const tj = /jednolitego tekstu/.test(t);
  if (q && tj && (t.endsWith(`- ${q}`) || t.endsWith(`ustawy ${q}`))) return p.status === "obowiązujący" ? 1 : 5;
  if (tj) return 5;
  if (q && nazwa === q && !NOWELIZACJA.test(t)) return /uchyl|wygaśnięcie|nieobowiązując/.test(String(p.status ?? "").toLowerCase()) ? 3 : 0;
  if (NOWELIZACJA.test(t)) return 4;
  return 2;
}

/** Kandydaci AMBIGUOUS w kolejności rangi; w obrębie rangi kolejność ELI (od najnowszych). */
export function uporzadkujKandydatow(rawItems, zapytanie) {
  return rawItems.map((p, i) => ({ p, i, r: rangaKandydata(p, zapytanie) })).sort((a, b) => a.r - b.r || a.i - b.i).map((x) => x.p);
}

/** Wynik wyszukiwania po tytule albo odczytu po ELI → SCHEMAT-ODPOWIEDZI-MCP. */
export function normalizujOdpowiedzELI(rawItems, queryLabel, aktualnyTj = null) {
  const baza = { query_type: "akt_prawny", source: "sejm-eli" };
  if (!Array.isArray(rawItems) || rawItems.length === 0) {
    return { status: "NOT_FOUND", ...baza, uwaga: "Brak pozycji w ELI dla zapytania — nie jest to dowód, że akt nie istnieje (sprawdź tytuł/ELI)." };
  }
  if (rawItems.length > 1) {
    // ⛔ POPRAWKA 2026-10-20 (porównanie z LexAgento): ELI zwraca od najnowszych, więc dla
    // „Kodeks postępowania cywilnego” pierwszym kandydatem była nowelizacja DU/2026/1046 (KP i KPC).
    // Konsument biorący kandydaci[0] weryfikował przepis w nowelizacji. Teraz: akt bazowy, aktualny
    // t.j., inne akty, nowelizacje; osobno pola akt_bazowy i tekst_jednolity_aktualny.
    const uporzadkowane = uporzadkujKandydatow(rawItems, queryLabel);
    const bazowy = uporzadkowane[0] && rangaKandydata(uporzadkowane[0], queryLabel) === 0 ? pozycja(uporzadkowane[0]) : null;
    const tjAktualny = aktualnyTj ?? (() => {
      const tj = rawItems.find((p) => rangaKandydata(p, queryLabel) === 1);
      return tj ? pozycja(tj) : null;
    })();
    return { status: "AMBIGUOUS", ...baza, liczba_trafien: rawItems.length,
      ...(bazowy ? { akt_bazowy: bazowy } : {}),
      ...(tjAktualny ? { tekst_jednolity_aktualny: tjAktualny } : {}),
      kandydaci: uporzadkowane.slice(0, 25).map(pozycja),
      uwaga: [
        bazowy ? `Akt bazowy: ${bazowy.identyfikator}${tjAktualny ? `; powołuj aktualny t.j. ${tjAktualny.identyfikator}` : ""}. Nowelizacje są na końcu listy.` : null,
        rawItems.length > 25 ? `Pokazano 25 z ${rawItems.length} — zawęź tytuł albo podaj eli.` : null
      ].filter(Boolean).join(" ") || undefined };
  }
  const r = pozycja(rawItems[0]);
  const w = { status: "FOUND", ...baza, result: r, retrieved_at: new Date().toISOString(), confidence: "deterministic" };
  if (r.status_obowiazywania === "tekst_jednolity_nieaktualny") {
    if (aktualnyTj) {
      r.aktualny_tekst_jednolity = aktualnyTj;
      w.uwaga = `⚠️ ${r.identyfikator} to pozycja pierwotna/zastąpiona. Powołuj aktualny tekst jednolity: ` +
        `${aktualnyTj.identyfikator} (${aktualnyTj.eli}).`;
    } else {
      w.uwaga = `⚠️ ${r.identyfikator}: ELI „${r.status_eli}” — nie powołuj tej pozycji; ustal aktualny t.j. (HARDGATE ŹRÓDŁO-0, /references).`;
    }
  } else if (r.status_obowiazywania === "uchylony") {
    w.uwaga = `⛔ ${r.identyfikator}: ELI „${r.status_eli}” — akt nie obowiązuje.`;
  }
  return w;
}

// Limit jednej próby 8 s (dawniej 20 s): ELI odpowiada zwykle w 0,2–0,8 s, ale potrafi zawiesić zapytanie
// na 15 s i odpowiedzieć 503 (pomiar 2026-12-03: 3 takie zawieszenia w jednym isap_tekst = 47 s z 50 s
// budżetu). Krótsza próba = szybsze ponowienie (wzorzec numikel/law-scrapper-mcp: ponowienia w budżecie czasu).
const ELI_PROBA_MS = Math.max(2000, Number(process.env.LEX_ELI_PROBA_MS) || 8000);
// Metryka aktu (DU|MP/rok/poz) jest w jednym isap_tekst czytana do ~45 razy (5 kandydatów t.j., do 40 aktów
// zmieniających, akt bazowy), a w serii przepisów z tego samego aktu za każdym razem od nowa. Pamięć 10 min
// (jak /references): ta sama obietnica dla równoległych zapytań, błąd nie zostaje w pamięci.
const pamiecMetryki = new Map();
async function eliGet(sciezka) {
  if (/^(DU|MP)\/\d{4}\/\d+$/.test(sciezka)) {
    const hit = pamiecMetryki.get(sciezka);
    if (hit && Date.now() - hit.czas < 600_000) return hit.dane;
    const dane = eliGetSiec(sciezka);
    pamiecMetryki.set(sciezka, { dane, czas: Date.now() });
    dane.catch(() => { if (pamiecMetryki.get(sciezka)?.dane === dane) pamiecMetryki.delete(sciezka); });
    if (pamiecMetryki.size > 500) pamiecMetryki.delete(pamiecMetryki.keys().next().value);
    return dane;
  }
  return eliGetSiec(sciezka);
}
async function eliGetSiec(sciezka) {
  let ostatni;
  for (let proba = 1; proba <= 3; proba++) {
    try {
      const resp = await eliFetch(`${ELI_BASE_URL}/${sciezka}`, ELI_PROBA_MS, { json: true });
      if (resp.status === 404 || resp.status === 410) return null;
      if (!resp.ok) {
        // 4xx (poza 429, który ponawia warstwa wspólna) nie zmieni się przy ponowieniu: od razu błąd.
        const e = new Error(`Sejm ELI API zwróciło HTTP ${resp.status}`);
        if (resp.status >= 400 && resp.status < 500) { e.bezPonowienia = true; throw e; }
        throw e;
      }
      return await resp.json();
    } catch (e) { ostatni = e; if (e?.bezPonowienia || /LAW_SOURCE_VERIFICATION_REQUIRED|ochrona przed botami|budżet czasu/i.test(String(e?.message ?? ""))) break; }
  }
  throw ostatni;
}

// /references aktu w jednym wywołaniu czytane bywa dwa razy (aktualny t.j., zmiany po t.j.): pamięć 10 min.
// Pomiar 2026-12-03: isap_tekst art. 118 KC = 47,5 s przy budżecie 50 s (ok. 25 kolejnych zapytań po ~750 ms).
const pamiecReferencji = new Map();
async function referencje(eli) {
  const hit = pamiecReferencji.get(eli);
  if (hit && Date.now() - hit.czas < 600_000) return hit.dane;
  const dane = await eliGet(`${eli}/references`);
  pamiecReferencji.set(eli, { dane, czas: Date.now() });
  if (pamiecReferencji.size > 50) pamiecReferencji.delete(pamiecReferencji.keys().next().value);
  return dane;
}

/** Aktualny t.j.: /references → „Inf. o tekście jednolitym” → od najnowszego pierwszy „obowiązujący”. */
async function aktualnyTekstJednolity(eli) {
  const ref = await referencje(eli);
  const wpisy = (ref?.["Inf. o tekście jednolitym"] ?? []).map((x) => x.act).filter(Boolean)
    .sort((a, b) => b.year - a.year || b.pos - a.pos);
  // Pięć najnowszych równolegle, wybór w kolejności od najnowszego (jak wcześniej po kolei).
  const meta = await Promise.all(wpisy.slice(0, 5).map((act) => eliGet(`${act.publisher ?? "DU"}/${act.year}/${act.pos}`)));
  const d = meta.find((m) => m?.status === "obowiązujący");
  return d ? pozycja(d) : null;
}

/** Ostatni t.j. ogłoszony w Dz.U. najpóźniej w `dzien` (brzmienie historyczne: raport 29.11.2026, art. 17 uoop na 2015 r.). */
export function wybierzTjNaDzien(kandydaci, dzien) {
  return kandydaci.filter((k) => k.ogloszono && k.ogloszono <= dzien)
    .sort((a, b) => (a.ogloszono < b.ogloszono ? 1 : -1))[0] ?? null;
}

async function tekstJednolityNaDzien(eli, dzien) {
  // Wpisy /references niosą już daty ogłoszenia: bez zapytania o każdy t.j. (budżet wywołania 50 s).
  const ref = await referencje(eli);
  const kandydaci = (ref?.["Inf. o tekście jednolitym"] ?? []).map((x) => x.act).filter(Boolean)
    .map((a) => ({ ...pozycja(a), ogloszono: a.promulgation ?? a.announcementDate ?? null }));
  return wybierzTjNaDzien(kandydaci, dzien);
}

/** Wpisy „Akty zmienione” z /references → lista do wyniku (raport 29.11.2026: Dz.U. 2026 poz. 875). */
export function aktyZmienione(wpisy) {
  return wpisy.filter((w) => w?.act).map((w) => ({
    eli: w.act.ELI ?? `${w.act.publisher ?? "DU"}/${w.act.year}/${w.act.pos}`,
    tytul: w.act.title ?? null,
    wejscie_zmiany_w_zycie: w.date ?? null,
  })).sort((a, b) => String(a.wejscie_zmiany_w_zycie).localeCompare(String(b.wejscie_zmiany_w_zycie)) || a.eli.localeCompare(b.eli));
}

async function pobierzZEli(query) {
  // ⛔ POPRAWKA 2026-09-27g: poprzednio `${ELI_BASE_URL}/DU/search?title=…` → HTTP 404.
  const dane = await eliGet(`search?publisher=DU&title=${encodeURIComponent(query)}&limit=500`);
  if (dane && !Array.isArray(dane.items)) throw new Error("Sejm ELI: odpowiedź wyszukiwania w nieznanym układzie (brak items) — to nie jest brak wyników.");
  if (dane?.items?.length) return dane.items;
  // Uchwały, zarządzenia i obwieszczenia organów bywają tylko w Monitorze Polskim (porównanie 2026-12-03:
  // numikel/law-scrapper-mcp i mcp-isap szukają w DU i MP; tu dotąd wyłącznie DU = fałszywe NOT_FOUND).
  const mp = await eliGet(`search?publisher=MP&title=${encodeURIComponent(query)}&limit=500`);
  return mp?.items ?? [];
}

/**
 * ELI zostawia „obowiązujący” aktowi wykonawczemu, którego ustawa upoważniająca została uchylona (Dz.U. 2018 poz. 287:
 * podstawa uchylona 2018-02-01). Zwraca uchylone podstawy, gdy na `dzien` nie obowiązywała ŻADNA; inaczej null.
 */
export async function uchylonaPodstawa(meta, dzien, pobierz = eliGet) {
  if (!/^(Rozporządzenie|Zarządzenie|Uchwała)/i.test(meta?.type ?? "")) return null;
  const podstawy = [...new Set((meta.references?.["Podstawa prawna"] ?? []).map((p) => p?.id ?? p?.act?.ELI).filter(Boolean))].slice(0, 6);
  if (!podstawy.length) return null;
  const stan = await Promise.all(podstawy.map(async (eli) => {
    const m = await pobierz(eli).catch(() => null);
    const od = m?.repealDate ?? m?.expirationDate ?? null;
    return m?.inForce === "NOT_IN_FORCE" && od && od <= dzien ? { eli, tytul: m.title ?? null, uchylona_od: od } : null;
  }));
  return stan.every(Boolean) ? stan : null;
}
const UWAGA_PODSTAWA = (p) => `⛔ Ustawa upoważniająca nie obowiązuje (${p.map((x) => `${x.eli} od ${x.uchylona_od}`).join(", ")}): akt wykonawczy ` +
  "traci wtedy moc, chyba że przepis przejściowy utrzymał go na czas określony. Status „obowiązujący” w ELI tego nie rozstrzyga — " +
  "sprawdź przepisy przejściowe ustawy, która uchyliła podstawę, zanim podasz ten akt jako obowiązujący.";

// Powołanie publikatora w `query` ("Dz.U. 2024 poz. 100", "Dz. U. z 2024 r. poz. 100", "Dz.U. 2002 Nr 75 poz. 690",
// "M.P. 2024 poz. 5", "DU/2024/100") → ELI. Porównanie z jurisatlas/pl-legal-mcp (2026-12-08): tam taki napis szedł
// do wyszukiwania pełnotekstowego i dawał fałszywe „zweryfikowano”; tu odczyt deterministyczny po ELI.
export function eliZCytatu(q) {
  const t = String(q ?? "").trim();
  let m = t.match(/^(DU|MP)\/(\d{4})\/(\d{1,5})$/i);
  if (m) return `${m[1].toUpperCase()}/${m[2]}/${Number(m[3])}`;
  m = t.match(/^(?:(Dz\.?\s*U\.?)|(M\.?\s*P\.?))\s*(?:z\s*)?(\d{4})\s*(?:r\.?)?\s*,?\s*(?:Nr\s*\d+\s*,?\s*)?poz\.?\s*(\d{1,5})\.?$/i);
  if (!m) return null;
  return `${m[1] ? "DU" : "MP"}/${m[3]}/${Number(m[4])}`;
}

registerTool(
  "isap_lookup",
  {
    title: "Akt prawny w Sejm ELI (Dz.U.) — po identyfikatorze albo tytule, ze statusem",
    description:
      "Podaj `eli` (np. DU/1964/93) dla odczytu deterministycznego albo `query` (tytuł). Zwraca status " +
      "obowiązywania w schemacie (obowiazuje / uchylony / tekst_jednolity_nieaktualny / nieznany) i surowy " +
      "status ELI; przy pozycji pierwotnej wskazuje AKTUALNY tekst jednolity. FOUND/NOT_FOUND/AMBIGUOUS/ERROR.",
    inputSchema: {
      eli: z.string().regex(/^(DU|MP)\/\d{4}\/\d{1,5}$/).optional().describe("Identyfikator ELI, np. DU/1964/93"),
      query: z.string().min(3).optional().describe("Tytuł lub fraza, np. 'Kodeks cywilny', albo powołanie 'Dz.U. 2024 poz. 100' (odczyt po ELI)"),
    },
  },
  async ({ eli, query }) => {
    let wynik;
    try {
      if (!eli && !query) throw new Error("Podaj `eli` albo `query`.");
      if (!eli && eliZCytatu(query)) eli = eliZCytatu(query);
      if (eli) {
        const d = await eliGet(eli);
        const st = d ? mapujStatusEli(d.status, d.title) : null;
        const tj = st === "tekst_jednolity_nieaktualny" && d.status !== "wygaśnięcie aktu" ? await aktualnyTekstJednolity(eli) : null;
        wynik = normalizujOdpowiedzELI(d ? [d] : [], eli, tj);
        const podstawa = wynik.status === "FOUND" && st === "obowiazuje" ? await uchylonaPodstawa(d, dzisWarszawa()) : null;
        if (podstawa) {
          wynik.result.podstawa_prawna_uchylona = podstawa;
          wynik.uwaga = `${UWAGA_PODSTAWA(podstawa)}${wynik.uwaga ? " " + wynik.uwaga : ""}`;
        }
        // Akt zmieniający (sam numer Dz.U. z pisma organu): lista aktów, które zmienia, z datą wejścia zmiany w życie.
        if (d && wynik.status === "FOUND" && NOWELIZACJA.test(d.title ?? "")) {
          const zmienione = await referencje(eli).then((r) => r?.["Akty zmienione"] ?? []).catch(() => []);
          if (zmienione.length) {
            wynik.result.zmienia = aktyZmienione(zmienione);
            wynik.uwaga = `${wynik.uwaga ? wynik.uwaga + " " : ""}Akt zmieniający: zmienia ${zmienione.length} akt(ów) (pole zmienia). ` +
              "Brzmienie zmienionego przepisu: isap_tekst z ELI aktu zmienianego (i na_dzien od daty wejścia zmiany w życie).";
          }
        }
      } else {
        const pozycje = await pobierzZEli(query);
        // Akt bazowy z t.j.: aktualny t.j. z /references (pewniejszy niż tytuł obwieszczenia w wynikach).
        const bazowy = pozycje.length > 1 ? uporzadkujKandydatow(pozycje, query)[0] : null;
        let tjNiesprawdzony = false;
        const tj = bazowy && rangaKandydata(bazowy, query) === 0 && mapujStatusEli(bazowy.status, bazowy.title) === "tekst_jednolity_nieaktualny"
          ? await aktualnyTekstJednolity(bazowy.ELI ?? `${bazowy.publisher ?? "DU"}/${bazowy.year}/${bazowy.pos}`).catch(() => { tjNiesprawdzony = true; return null; })
          : null;
        wynik = normalizujOdpowiedzELI(pozycje, query, tj);
        // Nieudane sprawdzenie aktualnego t.j. nie może wyglądać jak „brak t.j.” (wzorzec mcp-isap 1.4.0).
        if (tjNiesprawdzony) {
          wynik.tj_sprawdzenie = "niedostepne";
          wynik.uwaga = `${wynik.uwaga ? wynik.uwaga + " " : ""}⚠️ Nie udało się sprawdzić aktualnego tekstu jednolitego (błąd ELI /references) — ` +
            "brak t.j. w wyniku NIE znaczy, że go nie ma; ponów isap_lookup z eli aktu bazowego.";
        }
      }
    } catch (err) {
      wynik = { status: "ERROR", query_type: "akt_prawny", source: "sejm-eli", detail: String(err?.message ?? err), retrieved_at: new Date().toISOString() };
    }
    return { content: [{ type: "text", text: JSON.stringify(wynik, null, 2) }] };
  }
);

// ── isap_tekst (AUDYT-2026-09-27q; luka F-212 wobec mcp-isap `get_act_text`) ─────────────────────
// Zmierzone 27q: `text.html` obwieszczenia t.j. jest PUSTY (0 B) — obowiązujące brzmienie jest WYŁĄCZNIE
// w PDF. mcp-isap zwraca dla t.j. tylko link do PDF, a tekst podaje z `text.html` aktu bazowego = brzmienie
// OGŁOSZONE (KC z 1964 r.). Tu: automatyczne przejście do aktualnego t.j., tekst z PDF (pdfjs),
// cały artykuł (od „Art. N.” do następnego), punkt 2 obwieszczenia („tekst jednolity nie obejmuje”)
// i akty zmieniające ogłoszone PO obwieszczeniu (F-156). Indeksy górne w treści: `Art. 385[1].`
// ⛔ Status „obowiązujący” aktu zmieniającego NIE oznacza zmiany nieujętej w t.j. (zmierzone: 65 takich
//    dla KC, w tym z 1982 r.) — sygnałem jest wyłącznie data ogłoszenia po obwieszczeniu.

const pamiecTekstu = new Map();

// ── WYJĄTEK RZĄD 1: czysty tekst jednolity (ujednolicony, type "U") ważniejszy od text.pdf.
// Zmierzone 2026-10-07 na żywym ELI: Konstytucja DU/1997/483 ma textHTML:false, więc isap_tekst
// czyta `text.pdf` — a to skan z ukrytą warstwą OCR, w którym numery 12 artykułów są zniekształcone
// (np. „Art. ISO.” zamiast „Art. 150.”), co dawało NOT_FOUND dla art. 150. Plik ujednolicony
// (texts[].type === "U", D19970483Lj.pdf, 294 KB born-digital) jest czysty: wszystkie 12 numerów
// (108, 138, 141, 145, 146, 150–154, 156, 176) są poprawne. Dlatego dla tych ELI pobieramy
// wersję "U" zamiast text.pdf. Klucz = ELI aktu; typ = kod z `texts`.
const WYJATKI_TEKST_CZYSTY = {
  "DU/1997/483": { typ: "U", plik: "D19970483Lj.pdf", powod: "skan OCR z 1997 r. zniekształca numery artykułów (np. „Art. ISO.” zamiast „Art. 150.”)" },
};

/** Zwraca URL czystego tekstu ujednoliconego dla wyjątku RZĄD 1 albo null. `plik` z żywych
 * metadanych (`texts`), z fallbackiem na wartość zapisaną w mapie, gdy metadanych brak. */
export function wybierzTekstCzysty(eli, meta = null) {
  const w = WYJATKI_TEKST_CZYSTY[eli];
  if (!w) return null;
  const plik = (meta?.texts ?? []).find((t) => t.type === w.typ)?.fileName ?? w.plik;
  return { url: `${ELI_BASE_URL}/${eli}/text/${w.typ}/${encodeURIComponent(plik)}`, powod: w.powod };
}

// ── Dz.U./M.P. z lat 2000–2009: polskie litery w fontach QuarkXPress „…PL” są zapisane
// w kodach Mac Central European, a PDF deklaruje je jako Mac Roman („Za∏àcznik” zamiast
// „Załącznik”). Dotyczy pdfjs tak samo jak pdftotext, pdfplumber, pypdf i PyMuPDF.
// Mapa WYPROWADZONA, nie przepisana: litera.encode("mac_latin2").decode("mac_roman");
// Ó i ó mapują się na siebie, więc nie ma ich w tabeli (16 pozycji, nie 18).
const MAC_CE_NA_PL = Object.fromEntries(
  [..."Ñàåç¢´¸∏¡ƒÂÊèê˚˝"].map((c, i) => [c, "ĄąĆćĘęŁłŃńŚśŹźŻż"[i]]),
);
// ⛔ Bramką NIE jest rocznik, tylko wykrycie usterki: à, ç, è, ê, Ñ i å są prawdziwymi literami
// w tekstach francuskich, hiszpańskich i skandynawskich (umowy międzynarodowe w Dz.U.), więc
// przeliczenie po samym roczniku psułoby je. Sygnałem usterki są znaki, które w tekście
// urzędowym nie występują poza nią (¢ ´ ¸ ∏ ¡ ƒ Â Ê ˚ ˝), przy JEDNOCZESNYM braku prawidłowych
// polskich znaków diakrytycznych — przy tej usterce font psuje je wszystkie, więc licznik = 0.
const MARKERY_MAC_CE = /[¢´¸∏¡ƒÂÊ˚˝]/;        // bez flagi /g — używane też przez .test()
const DIAKRYTYKI_PL = /[ąćęłńśźżĄĆĘŁŃŚŹŻ]/;  // bez flagi /g — j.w.

/** Czy strona ma polskie litery w kodach Mac CE odczytanych jako Mac Roman. */
export function zepsuteMacCE(tekst) {
  return (tekst.match(/[¢´¸∏¡ƒÂÊ˚˝]/g) ?? []).length >= 2 && !DIAKRYTYKI_PL.test(tekst);
}
/** Przelicza litery TYLKO na stronach, na których usterka została wykryta. */
export function naprawMacCE(tekst) {
  return zepsuteMacCE(tekst) ? tekst.replace(/[Ñàåç¢´¸∏¡ƒÂÊèê˚˝]/g, (c) => MAC_CE_NA_PL[c]) : tekst;
}

/** Naprawa całego dokumentu: rozpoznanie na JEDNEJ stronie przenosi się na pozostałe.
 * Font jest własnością zeszytu, nie strony, a strona złożona niemal bez polskiego tekstu
 * (wykaz substancji, tabela liczb) ma za mało markerów, by przejść próg samodzielnie —
 * zmierzone na DU/2000/1097 str. 10: jeden marker w słowie „Za∏àcznik” i zero polskich liter.
 * Strona dziedziczy rozpoznanie, gdy ma CHOĆ JEDEN marker i zero polskich znaków
 * diakrytycznych; strona bez markerów (np. wyłącznie obcojęzyczna) pozostaje nietknięta. */
export function naprawMacCEDokument(strony) {
  const dokumentZepsuty = strony.some(zepsuteMacCE);
  return strony.map((s) => (
    zepsuteMacCE(s) || (dokumentZepsuty && MARKERY_MAC_CE.test(s) && !DIAKRYTYKI_PL.test(s))
      ? s.replace(/[Ñàåç¢´¸∏¡ƒÂÊèê˚˝]/g, (c) => MAC_CE_NA_PL[c])
      : s));
}

// Żywa pagina. Pierwszy wzorzec — format bieżący („Dziennik Ustaw – 12 – Poz. 345”), drugi —
// format z lat 2000–2009 („Dziennik Ustaw Nr 105 — 7006 — Poz. 990 i 991”), też dla M.P.
// ⛔ Klasy znaków celowo bez `\s`: `\s` obejmuje koniec wiersza, więc wzorzec zjadałby numer
// pozycji stojący w następnym wierszu jako nagłówek treści (zmierzone na DU/2000/649).
const PAGINA_2000_2009 = /^[^\S\n]*(?:Dziennik Ustaw|Monitor Polski)(?:[^\S\n]+Nr[^\S\n]*\d+)?[^\S\n]*(?:\n[^\S\n]*){0,2}[—–-][^\S\n]*\d+[^\S\n]*[—–-][^\S\n]*(?:\n[^\S\n]*){0,2}(?:Poz\.[^\S\n]*\d+(?:[^\S\n]*(?:,|i)[^\S\n]*\d+)*[^\S\n]*)?$/gm;

// Indeks górny z literą („131¹ᵃ”): litery w indeksie górnym → zwykłe, żeby numer nie spadł do „131”.
const LITERY_GORNE = { "ᵃ": "a", "ᵇ": "b", "ᶜ": "c", "ᵈ": "d", "ᵉ": "e", "ᶠ": "f", "ᵍ": "g", "ʰ": "h", "ⁱ": "i" };
export function normalizujNumerArt(a) {
  return String(a).trim().replace(/[ᵃᵇᶜᵈᵉᶠᵍʰⁱ]/g, (c) => LITERY_GORNE[c])
    .replace(/([¹²³⁴⁵⁶⁷⁸⁹⁰]+)([a-z]+)$/, (m, g, l) => "[" + [...g].map((c) => "⁰¹²³⁴⁵⁶⁷⁸⁹".indexOf(c)).join("") + l + "]").replace(/^art\.?\s*/i, "").replace(/\s+/g, "")
    .replace(/[\^(]\s*(\d+[a-z]*)\s*\)?$/, "[$1]").replace(/([¹²³⁴⁵⁶⁷⁸⁹⁰]+)$/, (m) => "[" + [...m].map((c) => "⁰¹²³⁴⁵⁶⁷⁸⁹".indexOf(c)).join("") + "]");
}

// ── Skany sprzed 2000 r. (zgł. #86): nagłówek „Art. N.” zniekształcony przez warstwę OCR
// (Konstytucja DU/1997/483 text.pdf: „Art. ISO.”, „Art.1S1.”, „Art. lOB.”, „Arł.138.”), więc artykuł
// nie jest znajdowany, a poprzedni wchłania następne. Poprawiamy tylko nagłówek na początku wiersza,
// gdy po zamianie I/l→1, S→5, O→0, B→8 numer jest liczbą; token bez cyfry i bez S/O/B zostaje
// („Art. I.”, „Art. II.” to numery rzymskie w aktach zmieniających).
const OCR_CYFRY = { I: "1", l: "1", S: "5", O: "0", B: "8" };
export function naprawNumeryArtOcr(tekst) {
  const poprawki = [];
  const t = tekst.replace(/(^|\n)([^\S\n]*)Ar([tł])(\.[^\S\n]*)([0-9IlSOB]{1,4})([^\S\n]*\.)/g, (m, p, wc, lit, kr, nr, kropka) => {
    if (!/\d/.test(nr) && !/[SOB]/.test(nr)) return m;
    const cyfry = nr.replace(/[IlSOB]/g, (c) => OCR_CYFRY[c]);
    if (cyfry === nr && lit === "t") return m;
    poprawki.push(`${lit === "t" ? "" : "Arł."}${nr}→${cyfry}`);
    return `${p}${wc}Art${kr}${cyfry}${kropka}`;
  });
  return { tekst: t, poprawki };
}

/** Podział obwieszczenia: preambuła (pkt 1–2) i załącznik (tekst ustawy). */
export function podzielObwieszczenie(tekst) {
  const m = tekst.search(/\n\s*Załącznik do obwieszczenia/i);
  const preambula = m > 0 ? tekst.slice(0, m) : "";
  const zalacznik = m > 0 ? tekst.slice(m) : tekst;
  const p2 = preambula.match(/\n2\.\s*Podany w załączniku[\s\S]*$/);
  const stan = preambula.match(/stanu prawnego na dzień\s*\n?\s*(\d{1,2} \p{L}+ \d{4}) r\./u);
  return { preambula, zalacznik, nie_obejmuje: p2 ? p2[0].trim() : null, stan_prawny_na: stan ? stan[1] : null };
}

export const stronaBezTekstu = (t) => (t.match(/\p{L}/gu) ?? []).length < 3;

/** PDF → tekst aktu tym samym odczytem co RAG aplikacji (wspolne/akt-pdf.mjs): wiersze składane
 * z geometrii pozycji, przypisy z dołu strony (drobny druk) wyjęte z treści, paginy usunięte.
 * Zwraca { tekst, strony, przypisy, sha256, strony_bez_tekstu, liczba_stron }. Czysta funkcja na bajtach — testowalna offline. */
export async function tekstZPdf(dane) {
  const sha256 = createHash("sha256").update(dane).digest("hex");
  const pdfjs = await import("pdfjs-dist/legacy/build/pdf.mjs");
  if (!globalThis.pdfjsWorker) globalThis.pdfjsWorker = await import("pdfjs-dist/legacy/build/pdf.worker.mjs");
  const doc = await pdfjs.getDocument({ data: dane, isEvalSupported: false, disableFontFace: true, verbosity: 0 }).promise;
  // Czcionka treści z całego dokumentu: strona, na której przypis jest dłuższy od treści (KP t.j.
  // 2026/1245 s. 5), nie bierze przypisu za treść (wspolne/akt-pdf.mjs: documentBodySize).
  const elementyStron = [];
  for (let i = 1; i <= doc.numPages; i++) elementyStron.push((await (await doc.getPage(i)).getTextContent()).items);
  const trescDokumentu = documentBodySize(elementyStron);
  const surowe = elementyStron.map((elementy) =>
    joinLineItems(elementy, true, trescDokumentu).replace(/[ \t]+/g, " ").replace(/ *\n */g, "\n").trim());
  // Strona bez warstwy tekstowej (skan bez OCR, zgł. #86) dostaje znacznik zamiast cichej luki.
  // Próg: mniej niż 3 litery — DU/1998/875 zwracał 1 znak na cały dokument.
  const bezTekstu = surowe.flatMap((t, i) => (stronaBezTekstu(t) ? [i + 1] : []));
  const naprawione = naprawMacCEDokument(surowe.map((t) => repairDzuPdfEncoding(t))).map((t) => t.replace(PAGINA_2000_2009, ""));
  // Słownik całego dokumentu rozstrzyga przeniesienia złożeń („cywilno-/prawnych”, u.r.p. art. 36²).
  const slowa = documentWords(naprawione);
  const strony = naprawione
    .map((t, i) => (!stronaBezTekstu(t) ? stripPdfPageHeaders(t, slowa).trim()
      : `[strona ${i + 1}: brak warstwy tekstowej]`));
  const { pages, footnotes } = extractPageFootnotes(strony);
  return { tekst: pages.filter(Boolean).join("\n"), strony: pages, przypisy: footnotes, sha256,
    strony_bez_tekstu: bezTekstu, liczba_stron: surowe.length };
}

// ── Brzmienie i wejście w życie pojedynczego przepisu z ogłoszonej nowelizacji (wzór: Leksio
// get_act_wording, porównanie 2026-12-08; zgł. #180 pkt 5). Metryka ELI podaje datę CAŁEJ ustawy;
// przepis końcowy noweli bywa wyjątkowy: Dz.U. 2019 poz. 870 art. 5 „Ustawa wchodzi w życie z dniem
// 1 stycznia 2020 r., z wyjątkiem art. 2, który wchodzi w życie po upływie 14 dni od dnia ogłoszenia”
// → art. 306a KK od 2019-05-25. Liczymy tylko formuły jednoznaczne; reszta = „do_sprawdzenia” z cytatem.
const dzienISO = (d) => d.toISOString().slice(0, 10);
function plusDni(iso, n) { const d = new Date(`${iso}T00:00:00Z`); d.setUTCDate(d.getUTCDate() + n); return dzienISO(d); }
function plusMiesiecy(iso, n) {
  const [r, m, d] = iso.split("-").map(Number);
  const cel = new Date(Date.UTC(r, m - 1 + n, 1));
  const ost = new Date(Date.UTC(cel.getUTCFullYear(), cel.getUTCMonth() + 1, 0)).getUTCDate();
  cel.setUTCDate(Math.min(d, ost));
  return dzienISO(cel);
}
/** Data wejścia z formuły („po upływie 14 dni od dnia ogłoszenia”, „z dniem 1 stycznia 2020 r.”) albo null. */
export function dataZFormuly(formula, ogloszono) {
  const f = String(formula).replace(/\s+/g, " ");
  let m;
  if ((m = f.match(/z dniem (\d{1,2} [a-ząćęłńóśźż]+ \d{4})/i)) && dataIso(m[1])) return dataIso(m[1]);
  if (!ogloszono) return null;
  if (/z dniem następującym po dniu ogłoszenia/i.test(f)) return plusDni(ogloszono, 1);
  if (/z dniem ogłoszenia/i.test(f)) return ogloszono;
  if ((m = f.match(/po upływie (\d+) dni od dnia ogłoszenia/i))) return plusDni(ogloszono, Number(m[1]) + 1);
  if ((m = f.match(/po upływie (\d+|jednego|dwóch|trzech|sześciu) (miesiąca|miesięcy) od dnia ogłoszenia/i))) {
    const n = { jednego: 1, dwóch: 2, trzech: 3, sześciu: 6 }[m[1]] ?? Number(m[1]);
    return plusDni(plusMiesiecy(ogloszono, n), 1);
  }
  return null;
}
/** Rdzeń tytułu aktu zmienianego do rozpoznania go w noweli: „Kodeks karny”, „o podatku od towarów i usług”. */
export function rdzenTytulu(tytul) {
  return String(tytul ?? "").replace(/^\s*(?:Ustawa|Rozporządzenie[^-–]*?)\s+z dnia\s+\d{1,2}\s+\p{L}+\s+\d{4}\s*r\.\s*[-–]?\s*/u, "")
    .replace(/[.\s]+$/u, "").replace(/\s+/g, " ").trim();
}
const bezOdstepow = (x) => String(x).toLocaleLowerCase("pl").replace(/[\s­–-]+/g, "");
// ── Indeks górny i zmiany całych jednostek systematyzacyjnych (2026-12-25; legal-cite-pl #19). PDF noweli drukuje
// „art. 561 1 uchyla się § 3”, a „w tytule XI uchyla się dział II 1” nie wymienia żadnego artykułu (Dz.U. 2022
// poz. 2337 pkt 6 i 9): art. 561¹ i 576¹ k.c. dostawały odpowiedź „żaden nie zmienia”.
const ZN_ART = "\\d+[a-z]*";
const INDEKS_PDF = "(?:\\s*\\[\\s*\\d{1,3}[a-z]*\\s*\\]|\\^\\d{1,3}[a-z]*|[ \\t]+\\d{1,3}(?:[a-z]{1,2}|[ \\t]+a(?=\\s+(?:w\\s|§|ust\\.|uchyla|otrzymuj|skreśla|dodaje)|$))?(?![\\d\\p{L}]|\\s*[)/]|\\.\\s+\\p{Lu}))";
const JEDEN_ART = `${ZN_ART}(?:${INDEKS_PDF})?`;
const GRUPA_ART = `art\\.\\s*${JEDEN_ART}(?:\\s*(?:,|–|-|\\bi\\b|\\boraz\\b|\\bdo\\b)\\s*(?:art\\.\\s*)?${JEDEN_ART})*`;
const RE_GRUPA_ART = new RegExp(`(?<!\\p{L})${GRUPA_ART}`, "giu");
/** „art. 561 1”, „art. 385^1” → „art. 561[1]”; znacznik odnośnika „art. 5 1)” i „art. 5 2. Ustawa” bez zmian. */
export function zapiszIndeksy(tekst) {
  return String(tekst ?? "").replace(RE_GRUPA_ART, (g) => g.replace(new RegExp(`(${ZN_ART})(${INDEKS_PDF})`, "giu"), (_, a, k) => `${a}[${k.replace(/[\s[\]^]/gu, "")}]`));
}
const kluczArt = (nr) => { const m = /^(\d+)([a-z]*)(?:\[(\d+)([a-z]*)\])?$/i.exec(nr); return m ? [Number(m[1]), m[2].toLowerCase(), Number(m[3] ?? 0), (m[4] ?? "").toLowerCase()] : null; };
const porownajArt = (a, b) => { for (let i = 0; i < 4; i++) if (a[i] !== b[i]) return a[i] < b[i] ? -1 : 1; return 0; };
/** Czy grupa „art. 14, 15 i 17–19” obejmuje artykuł `numer` (tekst po zapiszIndeksy). */
export function grupaObejmuje(grupa, numer) {
  const cel = kluczArt(normalizujNumerArt(numer));
  if (!cel) return false;
  let poprz = null, zakres = false;
  for (const x of String(grupa).matchAll(/(\d+[a-z]*(?:\[\d+[a-z]*\])?)|([–-]|\bdo\b)/giu)) {
    if (x[2]) { zakres = true; continue; }
    const k = kluczArt(x[1]);
    if (!porownajArt(k, cel) || (zakres && poprz && porownajArt(poprz, cel) < 0 && porownajArt(cel, k) < 0)) return true;
    poprz = k; zakres = false;
  }
  return false;
}
const wymieniaArtykul = (tekst, numer) => [...String(tekst).matchAll(RE_GRUPA_ART)].some((g) => grupaObejmuje(g[0], numer));

const POZIOMY_JEDN = ["część", "księga", "tytuł", "dział", "rozdział", "oddział", "pododdział"];
const LICZEBNIKI = [["jedenast", 11], ["dwunast", 12], ["trzynast", 13], ["czternast", 14], ["piętnast", 15], ["szesnast", 16], ["pierwsz", 1], ["drug", 2], ["trzec", 3],
  ["czwart", 4], ["piąt", 5], ["szóst", 6], ["siódm", 7], ["ósm", 8], ["dziewiąt", 9], ["dziesiąt", 10]];
const RDZENIE = LICZEBNIKI.map(([r]) => r).join("|"), KONCOWKI = "iej|ia|ią|im|ej|ym|a|ą|i|y";
const LICZEBNIK = `(?:(?:${RDZENIE})(?:${KONCOWKI})|(?:${RDZENIE.toLocaleUpperCase("pl")})(?:${KONCOWKI.toLocaleUpperCase("pl")}))`;
const NUMER_JEDN = `(?:${LICZEBNIK}|(?:[IVXLC]+[a-z]{0,2}|\\d{1,3}[a-z]{0,2})(?:\\s*\\[\\s*\\d{1,2}[a-z]*\\s*\\]|\\^\\d{1,2}[a-z]*|[ \\t]+\\d{1,2}(?![\\d\\p{L}]|\\s*[).]))?)(?![\\p{L}\\d])`;
const NUMERY_JEDN = `${NUMER_JEDN}(?:\\s*(?:,|–|-|\\bi\\b|\\boraz\\b)\\s*${NUMER_JEDN})*`;
const NAZWA_JEDN = "(?:część|części|księgę|księga|księgi|tytuły?|działy?|rozdziały?|podrozdziały?|pododdziały?|oddziały?)";
function poziomJednostki(slowo) {
  const s = slowo.toLocaleLowerCase("pl");
  return /^częś/u.test(s) ? "część" : /^księ[gd]/u.test(s) ? "księga" : /^tytu/u.test(s) ? "tytuł" : /^(?:pododdzia|podrozdzia)/u.test(s) ? "pododdział"
    : /^dzia/u.test(s) ? "dział" : /^rozdzia/u.test(s) ? "rozdział" : /^oddzia/u.test(s) ? "oddział" : null;
}
/** „II 1”, „II[1]”, „drugi”, „IIb” → „2^1”, „2^1”, „2”, „2b”. */
export function numerJednostki(napis) {
  const s = String(napis).trim(), l = LICZEBNIKI.find(([r]) => s.toLocaleLowerCase("pl").startsWith(r));
  if (l) return String(l[1]);
  const m = /^([IVXLC]+|\d+)([a-z]*)(?:\s*\[\s*(\w+)\s*\]|\^(\w+)|\s+(\w+))?$/u.exec(s);
  if (!m) return null;
  const W = { I: 1, V: 5, X: 10, L: 50, C: 100 }, k = m[3] ?? m[4] ?? m[5];
  const n = /^\d/.test(m[1]) ? Number(m[1]) : [...m[1]].reduce((suma, z, i) => suma + ((W[m[1][i + 1]] ?? 0) > W[z] ? -W[z] : W[z]), 0);
  return `${n}${m[2]}${k ? `^${k}` : ""}`;
}
function numeryJednostek(lista) {
  const wynik = []; let zakres = false;
  for (const x of lista.matchAll(new RegExp(`(${NUMER_JEDN})|([–-])`, "gu"))) {
    if (x[2]) { zakres = true; continue; }
    const k = numerJednostki(x[1]); if (!k) continue;
    const od = Number(wynik.at(-1));
    if (zakres && Number.isInteger(od) && /^\d+$/.test(k)) for (let i = od + 1; i < Number(k); i++) wynik.push(String(i));
    wynik.push(k); zakres = false;
  }
  return wynik;
}
/** Uchylenie albo nowe brzmienie CAŁEJ jednostki w punkcie noweli: [{ rodzaj, poziom, numery, w: [[poziom, numer]] }].
 * Tekst w cudzysłowie, załączniki i sama zmiana tytułu jednostki pominięte. */
export function zmianyJednostek(punkt) {
  const t = String(punkt).replace(/„[^]*?”/gu, "„…”").replace(/\s+/gu, " ");
  if (/załącznik/iu.test(t)) return [];
  const wynik = [];
  const dodaj = (rodzaj, slowo, lista, poz) => {
    const poziom = poziomJednostki(slowo), numery = numeryJednostek(lista);
    if (!poziom || !numery.length) return;
    const w = new Map();
    for (const m of t.slice(0, poz).matchAll(new RegExp(`(?<!\\p{L})[Ww]\\s+(części|księdze|tytule|dziale|rozdziale|oddziale)\\s+(${NUMER_JEDN})`, "gu"))) {
      const p = poziomJednostki(m[1]), n = numerJednostki(m[2]);
      if (p && n && POZIOMY_JEDN.indexOf(p) < POZIOMY_JEDN.indexOf(poziom)) w.set(p, n);
    }
    wynik.push({ rodzaj, poziom, numery, w: [...w] });
  };
  for (const m of t.matchAll(new RegExp(`(?:[Uu]chyla|[Ss]kreśla)\\s+się\\s+(${NAZWA_JEDN})\\s+(${NUMERY_JEDN})`, "gu"))) dodaj("uchylenie", m[1], m[2], m.index);
  for (const m of t.matchAll(new RegExp(`(?<!\\p{L})(${NAZWA_JEDN})\\s+(${NUMERY_JEDN})\\s+(uchyla|skreśla|otrzymuj[eą])(?=\\s+(?:się|brzmienie))`, "gu")))
    dodaj(/^otrzym/.test(m[3]) ? "nowe_brzmienie" : "uchylenie", m[1], m[2], m.index);
  return wynik;
}
const RE_NAGLOWEK_JEDN = new RegExp(`^(KSIĘGA|Księga|CZĘŚĆ|Część|TYTUŁ|Tytuł|DZIAŁ|Dział|ROZDZIAŁ|Rozdział|ODDZIAŁ|Oddział|PODODDZIAŁ|Pododdział|Podrozdział)\\s+(${NUMER_JEDN})(?=\\s*$|\\s*[.:–-]|\\s+[\\p{Lu}(„\\d])`, "u");
/** Jednostki systematyzacyjne, w których stoi artykuł w t.j.: [Map(poziom → numer)]; [] = nie znaleziono nagłówka. */
export function miejscaArtykulu(tekstTj, numer) {
  const cel = normalizujNumerArt(numer), stos = new Map(), miejsca = [];
  for (const w0 of String(tekstTj ?? "").split("\n")) {
    const w = w0.trim(), h = RE_NAGLOWEK_JEDN.exec(w), p = h ? poziomJednostki(h[1]) : null, n = p ? numerJednostki(h[2]) : null;
    if (p && n) { for (const g of POZIOMY_JEDN.slice(POZIOMY_JEDN.indexOf(p))) stos.delete(g); stos.set(p, n); continue; }
    const a = /^Art\.\s*(\d+[a-z]*)(?:\s*\[\s*(\d+[a-z]*)\s*\]|\s+(\d{1,2}[a-z]*)(?=\s*\.))?\s*\./u.exec(w);
    if (a && `${a[1]}${a[2] ?? a[3] ? `[${a[2] ?? a[3]}]` : ""}` === cel) miejsca.push(new Map(stos));
  }
  const wJedn = miejsca.filter((m) => m.size);
  return wJedn.length ? wJedn : miejsca;
}
/** true/false = zmiana jednostki obejmuje (nie obejmuje) artykuł; null = nie wiadomo, gdzie artykuł stoi. */
export function jednostkaObejmuje(zmiana, miejsca) {
  const w = miejsca.map((m) => {
    if (!m.size) return null;
    if (!m.has(zmiana.poziom) || !zmiana.numery.includes(m.get(zmiana.poziom))) return false;
    const z = zmiana.w.map(([p, n]) => (m.has(p) ? m.get(p) === n : null));
    return z.includes(false) ? false : z.includes(null) ? null : true;
  });
  return w.length && w.every((x) => x === w[0]) ? w[0] : null;
}
/** Punkty artykułu noweli zmieniające całą jednostkę z artykułem `numer`; `mozliwa` = położenia nie ustalono. */
function zmianyPrzezJednostke(cialo, numer, tekstTj) {
  let glebokosc = 0;
  const punkty = [{ pkt: null, t: "" }];
  for (const l of String(cialo).split("\n").map((x) => x.trim())) {
    const m = glebokosc <= 0 ? /^(\d+[a-z]*)\)\s+/.exec(l) : null;
    if (m) punkty.push({ pkt: m[1], t: "" });
    punkty.at(-1).t += `${l}\n`;
    glebokosc = Math.max(0, glebokosc + (l.match(/„/g) ?? []).length - (l.match(/”/g) ?? []).length);
  }
  const trafne = punkty.flatMap((p) => zmianyJednostek(p.t).map((z) => ({ p, z })));
  if (!trafne.length) return [];
  const miejsca = miejscaArtykulu(tekstTj, numer);
  // Ta sama nowela uchyla dział i nadaje artykuł na nowo („dodaje się dział II w brzmieniu: „… Art. 5. …”): nie „uchylony”.
  const nr = reN(normalizujNumerArt(numer));
  const naNowo = (p) => punkty.some((q) => q !== p && new RegExp(`(?:^|[\\n„])\\s*Art\\.\\s*${nr}\\s*\\.\\s`, "u").test(q.t));
  return trafne.map(({ p, z }) => ({ p, z, o: jednostkaObejmuje(z, miejsca) })).filter((x) => x.o !== false).map(({ p, z, o }) => ({
    pkt: p.pkt, lit: null, opis: p.t.split("„")[0].replace(/^\d+[a-z]*\)\s+/, "").replace(/\s+/g, " ").replace(/[;.,]\s*$/, "").trim().slice(0, 200),
    cala_jednostka: z.rodzaj === "uchylenie" && naNowo(p) ? "nowe_brzmienie" : z.rodzaj, ...(o === null ? { mozliwa: true } : {}) }));
}

/**
 * Z tekstu ogłoszonej noweli: który jej artykuł zmienia art. `numer` aktu o tytule `tytul`, kiedy ten
 * artykuł noweli wchodzi w życie i (gdy przytoczony w całości) jakie brzmienie nadaje. null = nowela
 * tego artykułu tego aktu nie zmienia. Nagłówki noweli = kolejne „Art. 1.”, „Art. 2.” …, więc artykuły
 * przytoczone w cudzysłowie nie są brane za artykuły noweli.
 */
export function zmianaArtykuluZNoweli(tekst, numer, ogloszono, tytul = "", tekstTj = "") {
  const t = zapiszIndeksy(String(tekst ?? "").replace(/\r/g, ""));
  numer = normalizujNumerArt(numer);
  const n = String(numer).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const naglowki = [];
  for (const h of t.matchAll(/(?:^|\n)[ \t]*Art\.\s*(\d+)\.\s/g)) {
    if (Number(h[1]) === naglowki.length + 1) naglowki.push({ nr: h[1], od: h.index });
  }
  const rdzen = bezOdstepow(rdzenTytulu(tytul));
  let artNoweli = null, cialo = "", przezJednostke = [];
  for (const [i, h] of naglowki.entries()) {
    // Bez własnego nagłówka: „Art. 109.” ustawy, która odsyła do KPC, to jej przepis, a nie zmiana art. 109 KPC
    // (DU/2026/1003, 2026-12-26: fałszywe „tresc NIEAKTUALNA”).
    const c = t.slice(h.od, naglowki[i + 1]?.od ?? t.length).replace(/^\s*Art\.\s*\d+\.\s/, "");
    if (rdzen && !bezOdstepow(c.slice(0, 600)).includes(rdzen)) continue;
    // Rozpoznany akt (tytuł w pierwszym zdaniu): także zmiana całego działu, która nie wymienia artykułu.
    przezJednostke = rdzen ? zmianyPrzezJednostke(c, numer, tekstTj) : [];
    if (!przezJednostke.length && !wymieniaArtykul(c, numer)) continue;
    artNoweli = h.nr; cialo = c; break;
  }
  if (!artNoweli) return null;
  const pelne = new RegExp(`„\\s*Art\\.\\s*${n}\\s*\\.\\s([\\s\\S]*?)”\\s*(?:;|\\.|,|\\n|$)`, "i").exec(cialo);
  const brzmienie = pelne ? `Art. ${numer}. ${pelne[1].replace(/\s+/g, " ").trim()}` : null;
  // Przepis końcowy: ostatnie zdanie „… wchodzi w życie …” w noweli.
  const klauzule = [...t.matchAll(/(?:Ustawa|Rozporządzenie) wchodzi w życie[\s\S]*?(?=\n\s*(?:Art\.\s*\d|Prezydent|Marszałek|Prezes Rady|Minister|$))/g)];
  const klauzula = klauzule.length ? klauzule[klauzule.length - 1][0].replace(/\s+/g, " ").trim() : null;
  // Każdy punkt (litera) noweli zmieniający artykuł osobno: przepis końcowy bywa wyjątkowy dla części
  // punktów (Dz.U. 2026 poz. 1585 art. 6: „z wyjątkiem … art. 2 pkt 5 lit. a …, które wchodzą w życie z dniem
  // ogłoszenia” → art. 16 CIT ust. 1 pkt 4 od 2026-11-30, ust. 1d i 1e od 2027-01-01; tak samo Leksio).
  const ogolna = klauzula ? klauzula.split(/,?\s*z wyjątkiem\s*/i)[0] : null;
  const dataOgolna = ogolna ? dataZFormuly(ogolna, ogloszono) : null;
  const wyjatki = klauzula ? wyjatkiPrzepisuKoncowego(klauzula, ogloszono).filter((w) => w.art === artNoweli) : [];
  const zmiany = [...zmianyWArtykuleNoweli(cialo, numer), ...przezJednostke].map((z) => {
    const pas = wyjatki.filter((w) => w.pkt === null || z.pkt === null || (w.pkt === z.pkt && (w.lit === null || z.lit === null || w.lit === z.lit)));
    let data = null;
    if (!klauzula) data = null;
    else if (!pas.length) data = dataOgolna;
    else if (pas.length === 1 && !pas[0].czesciowy && (pas[0].pkt === null || (z.pkt !== null && (pas[0].lit === null || pas[0].lit === z.lit)))) data = pas[0].data;
    if (z.mozliwa) data = null;
    return { ...z, wejscie_w_zycie: data, pewnosc: data ? "wyliczona" : "do_sprawdzenia" };
  });
  const daty = [...new Set(zmiany.map((z) => z.wejscie_w_zycie))];
  const data = daty.length === 1 ? daty[0] : null;
  const pewnosc = data && brzmienie ? "wyliczona" : "do_sprawdzenia";
  return { artykul_noweli: artNoweli, wejscie_w_zycie: data, pewnosc, przepis_koncowy: klauzula ? klauzula.slice(0, 600) : null, brzmienie_nadane: brzmienie, zmiany };
}

const reN = (x) => String(x).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
/** Lista numerów „5, 10, 15 i 16”, „b i c”, „2–4” → ["5","10","15","16"]; null przy zakresie nieliczbowym. */
function listaNumerow(t) {
  const wynik = [];
  for (const x of String(t).split(/\s*(?:,|\bi\b|\boraz\b)\s*/).filter(Boolean)) {
    const z = /^(\d+)\s*[–-]\s*(\d+)$/.exec(x);
    if (z) { for (let i = Number(z[1]); i <= Number(z[2]); i++) wynik.push(String(i)); continue; }
    if (/[–-]/.test(x)) return null;
    wynik.push(x);
  }
  return wynik;
}
const LISTA = "([0-9a-z]+(?:\\s*[–-]\\s*\\d+)?(?:\\s*(?:,|\\bi\\b|\\boraz\\b)\\s*(?!§|ust|pkt|lit|art|tiret)[0-9a-z]+(?:\\s*[–-]\\s*\\d+)?)*)";
/** Wyjątki przepisu końcowego: [{ art, pkt, lit, czesciowy, data }] (pkt/lit null = cały artykuł/punkt noweli;
 * czesciowy = „w zakresie …”, „tiret …”, ustęp — wtedy bez wyliczania daty). */
export function wyjatkiPrzepisuKoncowego(klauzula, ogloszono) {
  const tekst = String(klauzula ?? "").replace(/\s+/g, " ").split(/,?\s*z wyjątkiem\s*/i).slice(1).join(", ");
  if (!tekst) return [];
  const wynik = [];
  let poprz = 0;
  for (const m of tekst.matchAll(/\b(?:któr[yae]|co)\s+wchodz\p{L}*\s+w\s+życie\s+/giu)) {
    const po = m.index + m[0].length;
    const k = tekst.slice(po).search(/;|,\s*(?:a\s+|oraz\s+)?art\.\s*\d|\.\s*$/);
    const formula = tekst.slice(po, k < 0 ? undefined : po + k);
    const data = dataZFormuly(formula, ogloszono);
    const zakres = tekst.slice(poprz, m.index).replace(/w zakresie[^,;]*/giu, " ~CZ~ ").replace(/tiret\s+\p{L}+/giu, " ~CZ~ ");
    poprz = k < 0 ? tekst.length : po + k;
    for (const seg of zakres.split(/(?=\bart\.\s*\d)/)) {
      const ma = /^art\.\s*(\d+[a-z]*)/.exec(seg.trim());
      if (!ma) continue;
      const reszta = seg.trim().slice(ma[0].length);
      if (/\bust\.|§/.test(reszta)) { wynik.push({ art: ma[1], pkt: null, lit: null, czesciowy: true, data }); continue; }
      let ost = [], byl = false;
      for (const x of reszta.matchAll(new RegExp(`(pkt|lit\\.)\\s*${LISTA}|~CZ~`, "g"))) {
        byl = true;
        if (x[0] === "~CZ~") { ost.forEach((o) => { o.czesciowy = true; }); continue; }
        const nr = listaNumerow(x[2]);
        if (!nr) { wynik.push({ art: ma[1], pkt: null, lit: null, czesciowy: true, data }); ost = []; continue; }
        if (x[1] === "pkt") { ost = nr.map((p) => ({ art: ma[1], pkt: p, lit: null, czesciowy: false, data })); wynik.push(...ost); continue; }
        if (ost.length !== 1) { ost.forEach((o) => { o.czesciowy = true; }); continue; }
        wynik.splice(wynik.indexOf(ost[0]), 1);
        ost = nr.map((l) => ({ ...ost[0], lit: l }));
        wynik.push(...ost);
      }
      if (!byl) wynik.push({ art: ma[1], pkt: null, lit: null, czesciowy: false, data });
    }
  }
  return wynik;
}
// ── Reguły zastosowania (wzór Leksio applicationRules, 2026-12-08). Leksio podaje przepisy przejściowe WSZYSTKICH
// nowel aktu (dla art. 16 CIT 29 pozycji, w tym o związku metropolitalnym); tu tylko te z noweli zmieniającej
// artykuł, odnoszące się do ustawy zmienianej w jej artykule i — gdy wymieniają przepis — do tego przepisu.
// Dz.U. 2026 poz. 1585 art. 4 ust. 2 pkt 2: art. 16 ust. 1 pkt 4 lit. b i c CIT „stosuje się do dochodów
// (przychodów) uzyskanych od dnia 1 stycznia 2026 r.” — wstecz, mimo wejścia w życie 2026-11-30.
const SLOWA_PRZEJSCIOWE = /stosuje się|mają zastosowanie|ma zastosowanie|zachowuj\p{L}* moc|dotychczasow|tracą moc/iu;
/** „w art. 1 i art. 3”, „w art. 1–3” → czy obejmuje artykuł noweli `art`. */
function odnosiDoArtykuluNoweli(tekst, art) {
  for (const m of String(tekst).matchAll(/zmienian\p{L}*\s+w\s+(art\.\s*\d+[a-z]*(?:\s*(?:,|\bi\b|\boraz\b|–|-)\s*(?:art\.\s*)?\d+[a-z]*)*)/giu)) {
    const lista = m[1].replace(/art\.\s*/g, "");
    for (const x of lista.split(/\s*(?:,|\bi\b|\boraz\b)\s*/)) {
      const z = /^(\d+)\s*[–-]\s*(\d+)$/.exec(x.trim());
      if (z ? Number(art) >= Number(z[1]) && Number(art) <= Number(z[2]) : x.trim() === String(art)) return true;
    }
  }
  return false;
}
/** Przepisy przejściowe noweli o art. `numer` ustawy zmienianej w art. `artNoweli`:
 * [{ artykul, ust, pkt, zakres: "ustawa"|"przepis", opis, tekst }]. */
export function regulyZastosowania(tekst, artNoweli, numer) {
  const t = String(tekst ?? "").replace(/\r/g, "");
  const nag = [];
  for (const h of t.matchAll(/(?:^|\n)[ \t]*Art\.\s*(\d+)\.\s/g)) if (Number(h[1]) === nag.length + 1) nag.push({ nr: h[1], od: h.index });
  const reArt = new RegExp(`art\\.\\s*${reN(numer)}(?![0-9a-z])`, "i");
  const wynik = [];
  for (const [i, h] of nag.entries()) {
    if (h.nr === String(artNoweli)) continue;
    const cialo = t.slice(h.od, nag[i + 1]?.od ?? t.length).replace(/^\s*Art\.\s*\d+\.\s*/, "");
    if (/wprowadza się (?:następując|zmian)|wchodzi w życie/i.test(cialo.slice(0, 400)) || !odnosiDoArtykuluNoweli(cialo, artNoweli)) continue;
    // Bloki: ustęp „N.” z wstępem i punktami „N)”; wiersze zawinięte doklejane spacją.
    const bloki = [];
    for (const w of cialo.split("\n")) {
      const l = w.trim(); let m;
      if (!l) continue;
      if ((m = /^(\d+[a-z]*)\.\s+(.*)$/.exec(l)) && (!bloki.length || poNumerze(m[1], bloki.at(-1).ust ?? "0") > 0)) bloki.push({ ust: m[1], wstep: m[2], pkt: [] });
      else if (!bloki.length) bloki.push({ ust: null, wstep: l, pkt: [] });
      else if ((m = /^(\d+[a-z]*)\)\s+(.*)$/.exec(l))) bloki.at(-1).pkt.push({ nr: m[1], tekst: m[2] });
      else if (bloki.at(-1).pkt.length) bloki.at(-1).pkt.at(-1).tekst += ` ${l}`;
      else bloki.at(-1).wstep += ` ${l}`;
    }
    const opisArt = (x) => { const j = x.search(reArt); return j < 0 ? null : x.slice(j).split(/\s+ustaw\p{L}*\s|,\s|\s+(?:oraz\s+)?art\.\s*\d/u)[0].slice(0, 160); };
    for (const b of bloki) {
      const caly = [b.wstep, ...b.pkt.map((x) => x.tekst)].join(" ");
      // Reguła ogólna wymaga formuły przejściowej; wzmianka o konkretnym przepisie ustawy zmienianej wystarcza
      // („warunek … art. 28j ust. 5 ustawy zmienianej w art. 2 … uznaje się za spełniony”).
      if (!odnosiDoArtykuluNoweli(caly, artNoweli) || !(SLOWA_PRZEJSCIOWE.test(caly) || reArt.test(caly))) continue;
      const wstep = b.wstep.replace(/\s+/g, " ").trim();
      if (/^Przepis\p{L}*\s+ustaw\p{L}*\s+zmienian/u.test(wstep) && SLOWA_PRZEJSCIOWE.test(wstep) && odnosiDoArtykuluNoweli(wstep, artNoweli))
        wynik.push({ artykul: h.nr, ust: b.ust, pkt: null, zakres: "ustawa", opis: null, tekst: wstep.slice(0, 700) });
      else if (reArt.test(wstep) && odnosiDoArtykuluNoweli(wstep, artNoweli))
        wynik.push({ artykul: h.nr, ust: b.ust, pkt: null, zakres: "przepis", opis: opisArt(wstep), tekst: wstep.slice(0, 700) });
      for (const x of b.pkt) {
        const tx = x.tekst.replace(/\s+/g, " ").trim();
        if (!reArt.test(tx) || !(odnosiDoArtykuluNoweli(tx, artNoweli) || (!/zmienian/i.test(tx) && odnosiDoArtykuluNoweli(wstep, artNoweli)))) continue;
        wynik.push({ artykul: h.nr, ust: b.ust, pkt: x.nr, zakres: "przepis", opis: opisArt(tx), tekst: tx.slice(0, 700) });
      }
    }
  }
  return wynik;
}
/** Punkty (litery) artykułu noweli zmieniające art. `numer`: [{ pkt, lit, opis }]; tekst w cudzysłowie
 * (brzmienie nadawane) pomijany. Artykuł noweli bez punktów: jeden wpis z pkt null. */
export function zmianyWArtykuleNoweli(cialo, numer) {
  cialo = zapiszIndeksy(cialo);
  const grupa = new RegExp(`^(?:w\\s+)?(${GRUPA_ART})`, "iu");
  const doArt = { test: (x) => { const g = grupa.exec(x); return Boolean(g) && grupaObejmuje(g[1], numer); } };
  const wynik = [];
  let glebokosc = 0, pkt = null, pktOpis = "", trafiony = false, punkty = false;
  for (const w of String(cialo).split("\n")) {
    const l = w.trim();
    let m;
    // Tekst nadawany przez zmianę (w cudzysłowie) dopisywany do ostatniego wpisu.
    const cytat = glebokosc > 0 || l.startsWith("„");
    if (cytat && trafiony && wynik.length && wynik.at(-1).pkt === pkt) wynik.at(-1).tekst = `${wynik.at(-1).tekst ?? ""}${l}\n`;
    else if (glebokosc <= 0 && trafiony && wynik.length && !/^(?:\d+[a-z]*|[a-z]{1,2})\)\s/.test(l) && /„/.test(l))
      wynik.at(-1).tekst = `${wynik.at(-1).tekst ?? ""}${l.slice(l.indexOf("„"))}\n`;
    if (glebokosc <= 0) {
      if ((m = /^(\d+[a-z]*)\)\s+(.*)$/.exec(l))) {
        punkty = true; pkt = m[1]; pktOpis = m[2].split("„")[0].trim(); trafiony = doArt.test(m[2]);
        if (trafiony) wynik.push({ pkt, lit: null, opis: pktOpis });
        if (trafiony && m[2].includes("„")) wynik.at(-1).tekst = `${m[2].slice(m[2].indexOf("„"))}\n`;
      } else if (trafiony && (m = /^([a-z]{1,2})\)\s+(.*)$/.exec(l))) {
        if (wynik.at(-1)?.pkt === pkt && wynik.at(-1).lit === null) wynik.pop();
        wynik.push({ pkt, lit: m[1], opis: `${pktOpis} ${m[2].split("„")[0].trim()}`, ...(m[2].includes("„") ? { tekst: `${m[2].slice(m[2].indexOf("„"))}\n` } : {}) });
      }
    }
    glebokosc = Math.max(0, glebokosc + (l.match(/„/g) ?? []).length - (l.match(/”/g) ?? []).length);
  }
  if (!wynik.length && !punkty) {
    const i = [...cialo.matchAll(RE_GRUPA_ART)].find((g) => grupaObejmuje(g[0], numer))?.index ?? -1;
    if (i >= 0) wynik.push({ pkt: null, lit: null, opis: String(cialo).slice(i, i + 200).split("„")[0].replace(/\s+/g, " ").trim() });
  }
  return wynik.map((z) => ({ ...z, opis: z.opis.slice(0, 200), ...(z.tekst ? { tekst: z.tekst.trim().slice(0, 4000) } : {}) }));
}
/** Czy zmiana („w art. 16 w ust. 1 w pkt 4 lit. b i c otrzymują brzmienie”) dotyczy jednostki `sciezka`
 * ([["ust","1"],["pkt","11"]]): true / false / null (nie da się ustalić). */
export function zmianaDotyczyJednostki(opis, numer, sciezka) {
  if (!sciezka?.length) return true;
  let t = String(opis ?? "").split("„")[0].replace(new RegExp(`^(?:w\\s+)?art\\.\\s*${reN(numer)}(?![0-9a-z])\\s*:?`, "i"), " ");
  if (/\bart\.\s*\d/i.test(t)) return null;
  t = t.replace(/\bpo\s+(?:§|ust\.|pkt|lit\.)\s*[0-9a-z]+/gi, " ");
  const poziomy = {};
  for (const x of t.matchAll(new RegExp(`(§|ust\\.|pkt|lit\\.)\\s*${LISTA}`, "g"))) {
    const typ = x[1] === "§" ? "par" : x[1].replace(".", "");
    const nr = listaNumerow(x[2]);
    if (!nr) return null;
    (poziomy[typ] ??= []).push(...nr);
  }
  for (const [typ, nr] of sciezka) if (poziomy[typ] && !poziomy[typ].includes(nr)) return false;
  return true;
}

async function tekstPdf(eli, url = null) {
  if (pamiecTekstu.has(eli)) return pamiecTekstu.get(eli);
  const resp = await eliFetch(url ?? `${ELI_BASE_URL}/${eli}/text.pdf`, 90000);
  if (!resp.ok) throw new Error(`PDF ${eli}: HTTP ${resp.status}`);
  const bajty = new Uint8Array(await resp.arrayBuffer());
  // Zapora albo strona błędu z HTTP 200 zamiast PDF (numikel/law-scrapper-mcp 2.1.0: „No /Root object”):
  // jawny komunikat zamiast błędu parsera PDF, a strona błędu nigdy nie trafia do treści aktu.
  if (!bajty.length) throw new Error(`PDF ${eli}: pusta odpowiedź (0 B) — brak tekstu w ELI, nie brak przepisu.`);
  if (new TextDecoder().decode(bajty.subarray(0, 1024)).indexOf("%PDF") === -1) {
    const typ = resp.headers.get("content-type") ?? "brak typu";
    throw new Error(`PDF ${eli}: ELI zwróciło ${typ} zamiast PDF (${bajty.length} B; zapora, przerwa techniczna albo zmiana API) — to nie jest treść aktu.`);
  }
  const t = await tekstZPdf(bajty);
  pamiecTekstu.set(eli, t);
  return t;
}

const MIESIACE = { stycznia: 1, lutego: 2, marca: 3, kwietnia: 4, maja: 5, czerwca: 6, lipca: 7, sierpnia: 8, "września": 9, "października": 10, listopada: 11, grudnia: 12 };
/** „24 marca 2026” → „2026-03-24”; null, gdy nie da się odczytać. */
export function dataIso(tekst) {
  const m = /^(\d{1,2}) (\p{L}+) (\d{4})/u.exec(String(tekst ?? "").trim());
  const mies = m ? MIESIACE[m[2].toLocaleLowerCase("pl")] : null;
  return mies ? `${m[3]}-${String(mies).padStart(2, "0")}-${m[1].padStart(2, "0")}` : null;
}
const dzisWarszawa = () => new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Warsaw" }).format(new Date());

/** Podział załącznika na artykuły (raz na dokument). Nagłówki: „Art. 11[1].”, „Art. 6 1 .”, zakresy
 * „Art. 133–142.”; artykuł drukowany kilkakrotnie (brzmienie obecne i przyszłe) zostaje z wydrukami. */
function artykulyDokumentu(dok) {
  if (!dok.podzial) {
    const art = splitArticles(dok.zalacznik);
    // Rozporządzenie: jednostką główną jest paragraf („§ 5.”), a załączniki osobno (zgłoszenie
    // legal-cite-pl 2026-10-28; w kopii aplikacji 2440 z 2444 rozporządzeń było bez jednostek).
    dok.podzial = art.order.length ? art : { ...splitParagraphs(dok.zalacznik), repeats: {}, paragrafy: true };
  }
  return dok.podzial;
}

/** Indeks górny tak, jak drukuje go t.j. („§ 1[1].”, „Art. 479[45].”): bez spacji, które odczyt
 * wierszy z geometrii PDF wstawia między elementami tekstu („§ 1 [ 1 ] .”; legal-cite-pl #16 pkt 2). */
export const zwartyIndeks = (t) => String(t ?? "").replace(/\s*\[\s*(\d+[a-z]{0,4})\s*\](\s+\.(?=\s|$))?/gu, (m, n, kropka) => `[${n}]${kropka ? "." : ""}`)
  // Część t.j. drukuje indeks samą małą czcionką, więc odczyt daje „art. 77 5 § 2 ustawy – Kodeks pracy”, „5 m 3 na dobę”
  // (167 aktów, ok. 1030 miejsc, 2027-01-02). W akcie dwie liczby po „art.” bez przecinka to zawsze indeks; data („art. 9 1 stycznia”) nie.
  .replace(/((?<!\p{L})art\.\s*\d{1,4}[a-z]{0,4}) (\d{1,3})(?: ?([a-z]{1,2})(?= ?\.)|([a-z]))?(?= ?[.,;]| (?!stycz|lut|mar[cz]|kwiet|maj|czerw|lip|sierp|wrze|paźd|listop|grud)[\p{L}§–-]|–|\n)/giu,
    (m, nr, n, l1, l2) => `${nr}[${n}${l1 ?? l2 ?? ""}]`)
  .replace(/(?<=\d\s(?:m|cm|dm|km|mm)) ([23])(?= ?[.,;:/–-]| \)| [\p{Ll}\d]|\s*$|\n)/gu, (m, n) => (n === "2" ? "²" : "³"));

/** Cały artykuł w brzmieniu obowiązującym w dniu `dzis`, rozstrzygniętym z odnośników
 * („Obowiązuje do wejścia w życie zmiany…”, „Dodany … wejdzie w życie z dniem …”). null = brak. */
export function artykulObowiazujacy(dok, numer, dzis = dzisWarszawa()) {
  const { articles, repeats, paragrafy } = artykulyDokumentu(dok);
  let id = normalizeArticleId(String(numer).replace(/^art\.?\s*/i, ""))
    .replace(/^§(\d+[a-z]{0,4})\[(\d+)\]$/u, (_, n, d) => `§${n}${[...d].map((c) => "⁰¹²³⁴⁵⁶⁷⁸⁹"[Number(c)]).join("")}`);
  // W rozporządzeniu „5” to § 5.
  if (paragrafy && !articles[id] && articles[`§${id}`]) id = `§${id}`;
  if (!articles[id]) return null;
  const wydruki = [articles[id], ...(repeats[id] ?? [])].map(stripTrailingHeadings);
  const oznaczony = wydruki.join("\n");
  const przypisy = dok.przypisy ?? {};
  const z = articleFootnotes(oznaczony, przypisy);
  const brzmienie = articleWording(oznaczony, przypisy, dzis);
  const wynik = { id, tresc: z.text, odnosniki: Object.fromEntries(z.notes.map((n) => [n, przypisy[n]]).filter(([, t]) => t)) };
  // Jednostka drukowana dwukrotnie także wewnątrz jednego artykułu („2. … 200 000 złotych.” obok
  // „2. … 100 000 złotych.”): brzmienie wybiera się zawsze, gdy artykuł ma odnośniki.
  if (z.notes.length || wydruki.length > 1) {
    if (brzmienie.unresolved) wynik.nierozstrzygniete = true;
    else wynik.tresc = brzmienie.text;
    if (brzmienie.pending.length) wynik.brzmienia_przyszle = brzmienie.pending;
  }
  wynik.tresc = zwartyIndeks(wynik.tresc.trim());
  if (wynik.brzmienia_przyszle) wynik.brzmienia_przyszle = wynik.brzmienia_przyszle.map((b) => (typeof b?.text === "string" ? { ...b, text: zwartyIndeks(b.text) } : b));
  return wynik;
}

async function zmianyPoTj(eliBazowy, tj, doDnia = null) {
  const ref = await referencje(eliBazowy);
  const rokTj = Number(tj.eli.split("/")[1]);
  // Przy brzmieniu historycznym tylko nowelizacje z lat do dnia z pytania.
  const doRoku = doDnia ? Number(doDnia.slice(0, 4)) : Infinity;
  // Wpisy /references niosą tytuł i datę ogłoszenia: wybór bez zapytania o każdy akt (dawniej do 15 kolejnych
  // zapytań i ucięcie listy do 15 kandydatów — przy wielu nowelizacjach z tych lat właściwa mogła wypaść).
  const ogloszenie = (a) => a.promulgation ?? a.announcementDate ?? null;
  const po = (ref?.["Akty zmieniające"] ?? []).map((x) => x.act)
    .filter((a) => a && a.year >= rokTj - 1 && a.year <= doRoku && ogloszenie(a) && tj.data_publikacji_lub_wyroku && ogloszenie(a) > tj.data_publikacji_lub_wyroku);
  // Data wejścia w życie jest tylko w metadanych aktu: równolegle i tylko dla aktów ogłoszonych po t.j.
  const meta = await Promise.all(po.slice(0, 40).map((a) => eliGet(`${a.publisher ?? "DU"}/${a.year}/${a.pos}`).catch(() => null)));
  const lista = po.slice(0, 40).map((a, i) => ({ eli: a.ELI ?? `${a.publisher ?? "DU"}/${a.year}/${a.pos}`, tytul: a.title ?? meta[i]?.title ?? null,
    ogloszono: ogloszenie(a), wejscie_w_zycie: meta[i]?.entryIntoForce ?? null }))
    .sort((x, y) => String(x.ogloszono).localeCompare(String(y.ogloszono)) || x.eli.localeCompare(y.eli));
  // Lista niepełna: ucięta do 40 albo wpis bez daty ogłoszenia (nie wiadomo, czy jest po t.j.).
  const bezDaty = (ref?.["Akty zmieniające"] ?? []).some((x) => x.act && x.act.year >= rokTj && x.act.year <= doRoku && !ogloszenie(x.act));
  zmianyUciete.set(lista, po.length > 40 || bezDaty || !tj.data_publikacji_lub_wyroku);
  return lista;
}
const zmianyUciete = new WeakMap();

// ── Jednostka poniżej artykułu (wzór Leksio get_act_wording unitPath, 2026-12-08): „16 ust. 1 pkt 11”,
// „148 § 2 pkt 1”. Drzewo z wierszy tekstu artykułu: § / ustęp „N.” / punkt „N)” / litera „a)”. Numer
// jednostki musi rosnąć w obrębie rodzica, więc zawinięty wiersz zaczynający się liczbą nie tworzy jednostki.
const POZIOMY = [
  { typ: "par", re: /^§\s*(\d+[a-z]*)\.\s*/u, nazwa: (n) => `§ ${n}` },
  { typ: "ust", re: /^(\d+[a-z]*)\.\s+(?=[A-ZĄĆĘŁŃÓŚŹŻ(„])/u, nazwa: (n) => `ust. ${n}` },
  { typ: "pkt", re: /^(\d+[a-z]*)\)\s*/u, nazwa: (n) => `pkt ${n}` },
  { typ: "lit", re: /^([a-z]{1,2})\)\s*/u, nazwa: (n) => `lit. ${n}` },
];
const kluczNumeru = (n) => { const m = /^(\d*)([a-z]*)$/.exec(n) ?? []; return [m[1] ? Number(m[1]) : 0, m[2] ?? ""]; };
const poNumerze = (a, b) => { const [x, y] = [kluczNumeru(a), kluczNumeru(b)]; return x[0] !== y[0] ? x[0] - y[0] : x[1].localeCompare(y[1]); };
/** „art. 16 ust. 1 pkt 11 lit. a” → { artykul: "16", sciezka: [["ust","1"],["pkt","11"],["lit","a"]] }. */
export function parsujPowolanie(tekst) {
  let t = String(tekst ?? "").trim().replace(/^art\.?\s*/i, "");
  // „§ 5 ust. 2 pkt 1” rozporządzenia: paragraf jest jednostką główną („§5”), dalej jak w artykule.
  const par = /^§\s*(\d+[a-z]{0,4}(?:\s*\[\d+\]|[¹²³⁴⁵⁶⁷⁸⁹⁰]+)?)/u.exec(t);
  if (par) {
    const reszta = t.slice(par[0].length);
    const sciezka = [];
    for (const x of reszta.matchAll(/(ust\.?|pkt|lit\.?)\s*(\d+[a-z]*|[a-z]{1,2})/giu)) sciezka.push([x[1].toLowerCase().replace(".", ""), x[2]]);
    return { artykul: `§${par[1].replace(/\s+/gu, "")}`, sciezka };
  }
  const m = /^(\S+?)(?=\s|§|$)/u.exec(t);
  const artykul = m ? m[1] : t;
  t = t.slice(artykul.length);
  const sciezka = [];
  for (const x of t.matchAll(/(§|ust\.?|pkt|lit\.?)\s*(\d+[a-z]*|[a-z]{1,2})/giu)) {
    const typ = x[1].startsWith("§") ? "par" : x[1].toLowerCase().replace(".", "");
    sciezka.push([typ, x[2]]);
  }
  return { artykul, sciezka };
}
function drzewoArtykulu(tresc) {
  const korzen = { typ: "art", nr: null, wiersze: [], dzieci: [], koniec: [] };
  const stos = [korzen];
  const wiersze = String(tresc ?? "").split("\n");
  // Nagłówek jednostki głównej: „Art. 5.” albo w rozporządzeniu „§ 5.” (dalej ustępy tego paragrafu).
  wiersze[0] = wiersze[0].replace(/^(?:Art\.\s*\S+?\.|§\s*\d+[a-z]*(?:\s*\[\d+\]|[¹²³⁴⁵⁶⁷⁸⁹⁰]+)?\s?\.)\s*/u, "");
  for (const w of wiersze) {
    const linia = w.trim();
    let wezel = null;
    for (const [poz, p] of POZIOMY.entries()) {
      const m = p.re.exec(linia);
      if (!m) continue;
      // Rodzic: najbliższy na stosie o poziomie wyższym; rodzeństwo musi mieć większy numer.
      let i = stos.length - 1;
      while (i > 0 && POZIOMY.findIndex((x) => x.typ === stos[i].typ) >= poz) i--;
      const rodzic = stos[i];
      const ostatni = rodzic.dzieci.filter((d) => d.typ === p.typ).at(-1);
      if (ostatni && poNumerze(m[1], ostatni.nr) <= 0) continue;
      if (!ostatni && rodzic.dzieci.length && rodzic.dzieci[0].typ !== p.typ) continue;
      wezel = { typ: p.typ, nr: m[1], wiersze: [linia], dzieci: [], koniec: [] };
      rodzic.dzieci.push(wezel);
      stos.length = i + 1;
      stos.push(wezel);
      break;
    }
    if (wezel) continue;
    // Część wspólna po wyliczeniu („– wydatki te …”) należy do jednostki nadrzędnej nad wyliczeniem.
    if (/^[–—-]\s/u.test(linia) && stos.length > 2) { stos.pop(); stos[stos.length - 1].koniec.push(linia); continue; }
    const biezacy = stos[stos.length - 1];
    (biezacy.koniec.length ? biezacy.koniec : biezacy.dzieci.length ? biezacy.koniec : biezacy.wiersze).push(linia);
  }
  return korzen;
}
const tekstWezla = (w) => [w.wiersze.join("\n"), ...w.dzieci.map(tekstWezla), w.koniec.join("\n")].filter(Boolean).join("\n");
/** Tekst jednostki z dziećmi i wstępy rodziców jako kontekst; null, gdy jednostki nie ma. */
export function jednostkaZArtykulu(tresc, sciezka) {
  let wezel = drzewoArtykulu(tresc);
  const kontekst = [];
  for (const [typ, nr] of sciezka) {
    const nast = wezel.dzieci.find((d) => d.typ === typ && d.nr === nr);
    if (!nast) return null;
    if (wezel.wiersze.length) kontekst.push(wezel.wiersze.join(" "));
    wezel = nast;
  }
  return { tresc: tekstWezla(wezel), kontekst: kontekst.filter(Boolean) };
}
function zawezDoJednostki(result, sciezka, baza) {
  const j = jednostkaZArtykulu(result.tresc, sciezka);
  const nazwa = `art. ${result.artykul} ${nazwaSciezki(sciezka)}`;
  if (!j) return { status: "NOT_FOUND", ...baza, result: { ...result, tresc: undefined, tresc_artykulu: result.tresc },
    uwaga: `Art. ${result.artykul} jest, ale nie ma w nim jednostki „${nazwaSciezki(sciezka)}” (tresc_artykulu: cały artykuł).` };
  result.jednostka = nazwa; result.kontekst = j.kontekst; result.tresc = j.tresc;
  return null;
}
const nazwaSciezki = (sciezka) => sciezka.map(([t, n]) => POZIOMY.find((p) => p.typ === t).nazwa(n)).join(" ");

// ── Spis aktu i klucze jednostek (wzór Leksio get_document_outline; 2026-12-09) ─────────────────────────────
// Klucz jednostki to wartość, którą wprost przyjmuje `artykul` („16 ust. 1 pkt 4”, „479^45”), więc spis prowadzi
// do odczytu bez zgadywania numeracji. Nagłówki z t.j.: KSIĘGA/CZĘŚĆ/TYTUŁ/DZIAŁ/Rozdział/Oddział w osobnym wierszu.
const POZIOMY_AKTU = ["KSIĘGA", "CZĘŚĆ", "TYTUŁ", "DZIAŁ", "ROZDZIAŁ", "ODDZIAŁ"];
const NUMER_NAGLOWKA = "[IVXLCDM]+[a-z]*|\\d+[a-z]*|PIERWSZA|DRUGA|TRZECIA|CZWARTA|PIĄTA|SZÓSTA|SIÓDMA|ÓSMA|DZIEWIĄTA|DZIESIĄTA|OGÓLNA|SZCZEGÓLNA|WOJSKOWA|SZCZEGÓŁOWA";
const NAGLOWEK_AKTU = new RegExp(`^(KSIĘGA|CZĘŚĆ|TYTUŁ|DZIAŁ|Rozdział|ROZDZIAŁ|Oddział|ODDZIAŁ)\\s+(${NUMER_NAGLOWKA})(?:\\s+([A-ZĄĆĘŁŃÓŚŹŻ(„].*))?$`, "u");
const ARTYKUL_WIERSZ = /^Art\.\s*(\d+)([a-z]*)(?:\s*\[\s*(\d+[a-z]*)\s*\])?\s*\./u;

/** Tekst t.j. → { naglowki: [{poziom, oznaczenie, tytul, od_art, do_art}], artykulow, pierwszy, ostatni }. */
export function spisAktu(tekst) {
  const naglowki = [], artykuly = [];
  let ostatniNr = -1, czekaNaTytul = null;
  for (const w of String(tekst ?? "").split("\n").map((x) => x.trim())) {
    const a = ARTYKUL_WIERSZ.exec(w);
    if (a) {
      // Numeracja artykułów nie maleje; niższy numer dalej w tekście (cytat, odnośnik) to nie nowy artykuł.
      if (Number(a[1]) >= ostatniNr) { ostatniNr = Number(a[1]); artykuly.push(`${a[1]}${a[2]}${a[3] ? `^${a[3]}` : ""}`); }
      czekaNaTytul = null;
      continue;
    }
    const n = NAGLOWEK_AKTU.exec(w);
    // „KSIĘGA PIERWSZA” + „CZĘŚĆ OGÓLNA” w następnym wierszu (KC): to tytuł księgi, nie osobna część.
    const tytulKsiegi = n && czekaNaTytul?.poziom === 0 && n[1] === "CZĘŚĆ" && !/^[IVXLCDM\d]/u.test(n[2]);
    if (n && !tytulKsiegi) {
      const nowy = { poziom: POZIOMY_AKTU.indexOf(n[1].toUpperCase()), oznaczenie: `${n[1]} ${n[2]}`, tytul: n[3] ?? "", start: artykuly.length };
      naglowki.push(nowy);
      czekaNaTytul = n[3] ? null : nowy;
    } else if (czekaNaTytul && w) {
      czekaNaTytul.tytul = `${czekaNaTytul.tytul} ${w}`.trim();
      if (czekaNaTytul.tytul.length > 150) czekaNaTytul = null;
    }
  }
  return {
    naglowki: naglowki.map((h, i) => {
      const nast = naglowki.slice(i + 1).find((x) => x.poziom <= h.poziom);
      const koniec = (nast ? nast.start : artykuly.length) - 1;
      return { poziom: POZIOMY_AKTU[h.poziom].toLowerCase(), oznaczenie: h.oznaczenie, tytul: h.tytul.replace(/\s+\d+\s*\)$/u, "").trim() || null,
        ...(koniec >= h.start ? { od_art: artykuly[h.start], do_art: artykuly[koniec] } : { bez_artykulow: true }) };
    }),
    artykulow: artykuly.length, pierwszy: artykuly[0] ?? null, ostatni: artykuly.at(-1) ?? null,
  };
}

/** Klucze jednostek artykułu (§/ust./pkt/lit.) z początkiem tekstu: każdy klucz przyjmuje `artykul`. */
export function kluczeJednostek(tresc, artykul, prefiks = []) {
  const wynik = [];
  const odwiedz = (wezel, sciezka) => {
    for (const d of wezel.dzieci) {
      const s = [...sciezka, [d.typ, d.nr]];
      if (wynik.length < 400) wynik.push({ klucz: `${artykul} ${nazwaSciezki(s)}`, poczatek: d.wiersze.join(" ").replace(/\s+/gu, " ").slice(0, 120) });
      odwiedz(d, s);
    }
  };
  let wezel = drzewoArtykulu(tresc);
  for (const [typ, nr] of prefiks) { wezel = wezel.dzieci.find((d) => d.typ === typ && d.nr === nr); if (!wezel) return []; }
  odwiedz(wezel, prefiks);
  return wynik;
}

// Nowele ogłoszone po t.j. (do dnia z pytania) czytane wprost: czy zmieniają artykuł, od kiedy i jak.
// Pomiar 2026-12-08 (CIT, 11 nowel po t.j.): PDF 0,4–5 s, parsowanie do 0,8 s, ale pojedyncza nowela do 17 s;
// dawniej Promise.all czekał na najwolniejszą i przekraczał budżet 50 s. Teraz każda ma termin w ramach
// pozostałego budżetu, a nieodczytana w nim jest jawnie oznaczona (blad), nie pomijana.
const NOWELE_MAX = 15;
const NOWELE_ZAPAS_MS = 8000;
async function artykulWNowelach(zmiany, artykul, tytul, sciezka = [], tekstTj = "") {
  const lista = (zmiany ?? []).slice(0, NOWELE_MAX);
  const termin = Math.max(0, pozostalyBudzet() - NOWELE_ZAPAS_MS);
  let zegar;
  const limit = new Promise((r) => { zegar = setTimeout(() => r(null), Math.min(termin, 2 ** 31 - 1)); zegar.unref?.(); });
  const trafienia = await Promise.all(lista.map(async (z) => {
    try {
      const t = await Promise.race([tekstPdf(z.eli), limit]);
      if (!t) return { eli: z.eli, ogloszono: z.ogloszono, blad: `nie odczytano w budżecie czasu (${Math.round(termin / 1000)} s) — sprawdź isap_tekst z eli ${z.eli}` };
      const w = zmianaArtykuluZNoweli(t.tekst, artykul, z.ogloszono, tytul, tekstTj);
      if (!w) return null;
      let reguly = regulyZastosowania(t.tekst, w.artykul_noweli, artykul)
        .map((r) => (r.zakres === "przepis" && sciezka.length ? { ...r, dotyczy_jednostki: zmianaDotyczyJednostki(r.opis, artykul, sciezka) } : r))
        .filter((r) => r.dotyczy_jednostki !== false);
      // Reguła szczególna dla jednostki (wyjątek z wyliczenia) wypiera ogólną z tego samego ustępu.
      reguly = reguly.filter((r) => r.zakres !== "ustawa" || !reguly.some((q) => q.dotyczy_jednostki === true && q.artykul === r.artykul && q.ust === r.ust));
      if (reguly.length) w.reguly_zastosowania = reguly;
      if (sciezka.length) {
        for (const x of w.zmiany) x.dotyczy_jednostki = x.cala_jednostka ? (x.mozliwa ? null : true) : zmianaDotyczyJednostki(x.opis, artykul, sciezka);
        w.dotyczy_jednostki = w.zmiany.some((x) => x.dotyczy_jednostki === true) ? true
          : w.zmiany.length && w.zmiany.every((x) => x.dotyczy_jednostki === false) ? false : null;
      }
      return { eli: z.eli, ogloszono: z.ogloszono, ...w };
    } catch (e) { return { eli: z.eli, ogloszono: z.ogloszono, blad: String(e?.message ?? e).slice(0, 160) }; }
  }));
  clearTimeout(zegar);
  return { trafienia: trafienia.filter(Boolean), sprawdzone: lista.length, wszystkie: (zmiany ?? []).length };
}
// ── Historia zmian artykułu (wzór Leksio get_act_wording includeHistory, 2026-12-09): akty zmieniające ten
// artykuł (jednostkę) z datami wejścia w życie, od najnowszych; z nich okresy kolejnych brzmień.
const HISTORIA_MAX = 8;
/** Okresy brzmień z dat wejścia w życie zmian (rosnąco): [{ od, do_wylacznie, eli }]. */
export function okresyHistorii(zmiany) {
  const daty = zmiany.filter((z) => z.wejscie_w_zycie).sort((a, b) => a.wejscie_w_zycie.localeCompare(b.wejscie_w_zycie) || a.eli.localeCompare(b.eli));
  return daty.map((z, i) => ({ od: z.wejscie_w_zycie, do_wylacznie: daty.slice(i + 1).find((n) => n.wejscie_w_zycie > z.wejscie_w_zycie)?.wejscie_w_zycie ?? null, eli: z.eli }));
}
async function historiaArtykulu(eliBazowy, artykul, tytul, sciezka, strona = 1) {
  const ref = await referencje(eliBazowy);
  const ogloszenie = (a) => a.promulgation ?? a.announcementDate ?? null;
  const wszystkie = (ref?.["Akty zmieniające"] ?? []).map((x) => x.act).filter((a) => a && ogloszenie(a))
    .sort((a, b) => String(ogloszenie(b)).localeCompare(String(ogloszenie(a))));
  const lista = wszystkie.slice((strona - 1) * HISTORIA_MAX, strona * HISTORIA_MAX);
  const meta = await Promise.all(lista.map((a) => eliGet(`${a.publisher ?? "DU"}/${a.year}/${a.pos}`).catch(() => null)));
  const kandydaci = lista.map((a, i) => ({ eli: a.ELI ?? `${a.publisher ?? "DU"}/${a.year}/${a.pos}`, ogloszono: ogloszenie(a), wejscie_w_zycie: meta[i]?.entryIntoForce ?? null }));
  const { trafienia, sprawdzone } = await artykulWNowelach(kandydaci, artykul, tytul, sciezka);
  const bledy = trafienia.filter((x) => x.blad).map((x) => ({ eli: x.eli, blad: x.blad }));
  // Każda zmiana (punkt, litera noweli) osobno: z własną datą wejścia w życie; zmiany innych jednostek poza historią.
  const zmiany = trafienia.filter((x) => !x.blad && x.dotyczy_jednostki !== false).flatMap((x) => {
    const wlasne = (x.zmiany?.length ? x.zmiany : [{}]).filter((q) => q.dotyczy_jednostki !== false);
    return wlasne.map((q) => ({
      eli: x.eli, ogloszono: x.ogloszono, wejscie_w_zycie: q.wejscie_w_zycie ?? x.wejscie_w_zycie ?? null,
      pewnosc: q.wejscie_w_zycie || x.pewnosc === "wyliczona" ? "wyliczona" : "do_sprawdzenia",
      przepis_noweli: `art. ${x.artykul_noweli}${q.pkt ? ` pkt ${q.pkt}` : ""}${q.lit ? ` lit. ${q.lit}` : ""}`,
      opis: q.opis ? q.opis.replace(/:$/u, "").slice(0, 300) : null,
      ...(x.reguly_zastosowania?.length ? { reguly_zastosowania: x.reguly_zastosowania.length } : {}) }));
  }).sort((a, b) => String(a.wejscie_w_zycie ?? a.ogloszono).localeCompare(String(b.wejscie_w_zycie ?? b.ogloszono)));
  const dalej = strona * HISTORIA_MAX < wszystkie.length;
  return { zmiany, okresy: okresyHistorii(zmiany), strona, sprawdzone, aktow_zmieniajacych: wszystkie.length, ...(dalej ? { dalej_strona: strona + 1 } : {}),
    ...(bledy.length ? { bledy } : {}),
    uwaga: `Historia z aktów zmieniających ${(strona - 1) * HISTORIA_MAX + 1}–${(strona - 1) * HISTORIA_MAX + sprawdzone} z ${wszystkie.length} (od najnowszych)${dalej ? `; starsze: historia_strona ${strona + 1}` : ""}: ` +
      "okresy to daty wejścia w życie zmian tego przepisu; brzmienie z danego okresu czytaj isap_tekst z na_dzien. " +
      "Data „do_sprawdzenia” (pewnosc) = przepis końcowy noweli różnicuje daty; sprawdź go." };
}

/** „DU/2026/1585 art. 2 pkt 5 lit. a od 2026-11-30 (w ust. 1 w pkt 4 lit. b i c otrzymują brzmienie)” — okresy zmian artykułu. */
const opisZmian = (trafienia) => trafienia.filter((x) => !x.blad).flatMap((x) => (x.zmiany?.length ? x.zmiany : [{}]).map((z) =>
  `${x.eli} art. ${x.artykul_noweli}${z.pkt ? ` pkt ${z.pkt}` : ""}${z.lit ? ` lit. ${z.lit}` : ""} ${z.wejscie_w_zycie ?? x.wejscie_w_zycie ? `od ${z.wejscie_w_zycie ?? x.wejscie_w_zycie}` : "(data do sprawdzenia)"}${z.opis ? ` (${z.opis.replace(/:$/, "")})` : ""}`)).join("; ");
/** Najpóźniejsza zmiana artykułu obowiązująca w dniu `dzien`, gdy da się ją ustalić bez zgadywania. */
export function brzmienieZNowel(trafienia, dzien) {
  const bledy = trafienia.filter((x) => x.blad);
  const niepewne = trafienia.filter((x) => !x.blad && (x.pewnosc !== "wyliczona" || !x.wejscie_w_zycie));
  const obowiazujace = trafienia.filter((x) => x.pewnosc === "wyliczona" && x.wejscie_w_zycie <= dzien)
    .sort((a, b) => a.wejscie_w_zycie.localeCompare(b.wejscie_w_zycie));
  const przyszle = trafienia.filter((x) => x.pewnosc === "wyliczona" && x.wejscie_w_zycie > dzien);
  const ostatnia = obowiazujace[obowiazujace.length - 1] ?? null;
  return { ostatnia: bledy.length || niepewne.length ? null : ostatnia, obowiazujace, przyszle, niepewne, bledy };
}

/** Jednostka, której nie ma w t.j., a którą dodaje (nadaje) zmiana z noweli po t.j. (Dz.U. 2026 poz. 1585: ust. 1d
 * art. 16 CIT od 2027-01-01): tekst z cudzysłowu noweli, data wejścia zmiany. null = żadna zmiana jej nie nadaje. */
export function jednostkaZNowel(trafienia, sciezka) {
  for (const x of [...(trafienia ?? [])].reverse()) {
    for (const q of [...(x.zmiany ?? [])].reverse()) {
      if (q.dotyczy_jednostki !== true || !q.tekst) continue;
      const cytat = q.tekst.replace(/^„/, "").replace(/”[.;,]*\s*$/, "");
      for (let k = 0; k < sciezka.length; k++) {
        const j = jednostkaZArtykulu(`Art. X. ${cytat}`, sciezka.slice(k));
        if (j) return { eli: x.eli, artykul_noweli: x.artykul_noweli, pkt: q.pkt, lit: q.lit, wejscie_w_zycie: q.wejscie_w_zycie, tresc: j.tresc };
      }
    }
  }
  return null;
}
function brakJednostki(brak, noweleCtx, sciezka) {
  const d = noweleCtx?.nowele ? jednostkaZNowel(noweleCtx.nowele.trafienia, sciezka) : null;
  if (!d) return brak;
  const r = { ...brak.result };
  delete r.okres_obowiazywania;
  const { uwaga: _u, ...bez } = brak;
  const zrodlo = { eli: d.eli, artykul_noweli: d.artykul_noweli, pkt: d.pkt, lit: d.lit, wejscie_w_zycie: d.wejscie_w_zycie };
  if (!d.wejscie_w_zycie) return { ...bez, status: "AMBIGUOUS", result: { ...r, brzmienie_z_noweli: d.tresc, zrodlo_brzmienia: zrodlo },
    uwaga: `Jednostki nie ma w t.j.; nadaje ją ${d.eli} (art. ${d.artykul_noweli}${d.pkt ? ` pkt ${d.pkt}` : ""}${d.lit ? ` lit. ${d.lit}` : ""}), ale daty wejścia tej zmiany nie ustalono bez zgadywania — sprawdź przepis końcowy noweli.` };
  if (d.wejscie_w_zycie > noweleCtx.dzien) return { ...bez, status: "OUT_OF_SCOPE", result: { ...r, jeszcze_nie_obowiazuje: true, wchodzi_w_zycie: d.wejscie_w_zycie, brzmienie_z_noweli: d.tresc, zrodlo_brzmienia: zrodlo },
    powod: `Jednostkę dodaje ${d.eli} (art. ${d.artykul_noweli}${d.pkt ? ` pkt ${d.pkt}` : ""}${d.lit ? ` lit. ${d.lit}` : ""}) z dniem ${d.wejscie_w_zycie}: na ${noweleCtx.dzien} jeszcze nie obowiązuje. Nie podawaj jej jako obowiązującej.` };
  return { status: "FOUND", query_type: brak.query_type, source: brak.source, confidence: "partial",
    result: { ...r, tresc: d.tresc, wersja_tekstu: "nowela_ogloszona", zrodlo_brzmienia: zrodlo, okres_obowiazywania: { od: d.wejscie_w_zycie, do_wylacznie: null, pewny: false } },
    uwaga: `⚠️ Jednostki nie ma w t.j.; brzmienie z ogłoszonej noweli ${d.eli} (w życie ${d.wejscie_w_zycie}) — tekst nadany, nie t.j.; późniejszych zmian tej jednostki nie sprawdzono osobno. Tekst urzędowy integralny — nie parafrazuj.` };
}
/** Okres obowiązywania brzmienia na `dzien` (wzór Leksio validFrom/validUntilExclusive), z nowel po t.j.:
 * od = ostatnia zmiana jednostki w życie do `dzien` (albo `odNoweli`); bez niej „co najmniej od” stanu prawnego t.j.;
 * do_wylacznie = najbliższa późniejsza zmiana. pewny = wszystkie nowele przeczytane i z datami. */
function okresBrzmienia(nowele, dzien, stanTj, odNoweli = null, przyszleTj = []) {
  const daty = (nowele?.trafienia ?? []).filter((x) => !x.blad && x.dotyczy_jednostki !== false)
    .flatMap((x) => (x.zmiany?.length ? x.zmiany.filter((q) => q.dotyczy_jednostki !== false).map((q) => q.wejscie_w_zycie) : [x.wejscie_w_zycie]));
  const minione = daty.filter((d) => d && d <= dzien).sort();
  const przyszle = [...daty.filter((d) => d && d > dzien), ...przyszleTj.filter((d) => d > dzien)].sort();
  const niepewny = daty.some((d) => !d) || (nowele?.trafienia ?? []).some((x) => x.blad) || (nowele && nowele.sprawdzone < nowele.wszystkie);
  const od = odNoweli ?? minione.at(-1) ?? null;
  return { od, ...(od ? {} : { co_najmniej_od: stanTj }), do_wylacznie: przyszle[0] ?? null, pewny: !niepewny,
    uwaga: od ? `Brzmienie od ${od}` + (przyszle[0] ? ` do ${przyszle[0]} (bez tego dnia).` : " — kolejnej zmiany nie stwierdzono w przeczytanych nowelach.")
      : `Brzmienie z t.j. obowiązuje co najmniej od stanu prawnego t.j.${stanTj ? ` (${stanTj})` : ""}; wcześniejszej daty t.j. nie podaje` + (przyszle[0] ? `; do ${przyszle[0]} (bez tego dnia).` : ".") };
}
/** Odesłania w tekście do przepisów TEGO aktu („art. 16g ust. 13”, „o których mowa w ust. 2”) z pierwszym zdaniem
 * z tego samego t.j. (wzór Leksio references). Odesłania do innych aktów i zakresy („art. 16a–16m”) pomijane. */
export function odeslania(tresc, obw, artykul, sciezka, dzien, max = 10) {
  const lista = [], pominiete = [], byly = new Set();
  const t = String(tresc ?? "").replace(/\s+/g, " ");
  const re = /\b(art\.\s*(\d+[a-z]*(?:\[\d+[a-z]*\])?)|(?:mowa|wymienion\p{L}*|określon\p{L}*|zgodnie z)\s+w?\s*(?=(?:ust\.|§)\s*\d))((?:\s*(?:ust\.|§|pkt|lit\.)\s*\d*[a-z]*\d*[a-z]*)*)/giu;
  for (const m of t.matchAll(re)) {
    if (lista.length >= max) break;
    const po = t.slice(m.index + m[0].length, m.index + m[0].length + 60);
    const zakres = /^\s*[–-]\s*\d/.test(po);
    if (/^\s*(?:[–-]\s*\d+[a-z]*\s*)?(?:,\s*)?(?:ustaw|rozporządz|Kodeks|k\.\s?\p{L}|Dz\.|z dnia|dyrektyw|Traktat|Konstytuc|tej ustawy|tego rozporządzenia|tego kodeksu)/iu.test(po)) continue;
    const art = m[2] ? normalizujNumerArt(m[2]) : artykul;
    const sc = parsujPowolanie(`${art} ${m[3] ?? ""}`).sciezka;
    if (!m[2] && !sc.length) continue;
    const etykieta = `art. ${art}${sc.length ? ` ${nazwaSciezki(sc)}` : ""}`;
    if (zakres) { pominiete.push(`${etykieta}${po.match(/^\s*[–-]\s*\d+[a-z]*/)[0]}`); continue; }
    if (art === artykul && sc.length && sciezka.length && sc.every(([x, n], i) => sciezka[i]?.[0] === x && sciezka[i]?.[1] === n)) continue;
    if (byly.has(etykieta)) continue;
    byly.add(etykieta);
    const a = artykulObowiazujacy(obw, art, dzien);
    if (!a?.tresc) { lista.push({ przepis: etykieta, status: "nie_znaleziono" }); continue; }
    const j = sc.length ? jednostkaZArtykulu(a.tresc, sc) : { tresc: a.tresc };
    if (!j) { lista.push({ przepis: etykieta, status: "nie_znaleziono_jednostki" }); continue; }
    const tx = j.tresc.replace(/^Art\.\s*\S+?\.\s*/, "").replace(/\s+/g, " ").trim();
    const kropka = tx.slice(40).search(/[.;:](?=\s|$)/);
    const zdanie = kropka < 0 ? tx : tx.slice(0, 40 + kropka + 1);
    lista.push({ przepis: etykieta, status: "znaleziono", fragment: zdanie.slice(0, 500), ...(zdanie.length < tx.length || zdanie.length > 500 ? { fragment_obciety: true } : {}) });
  }
  return { lista, pominiete };
}

// ── Lex specialis (zgł. 2026-12-21): klauzule kolizyjne innych ustaw wobec czytanego artykułu. Odczyt art. 556 k.c.
// nie mówił nic o art. 43a u.p.k., który dla umów z konsumentem wyłącza „przepisy księgi trzeciej tytułu XI działu II”
// k.c. Wyłączenie siedzi w ustawie szczególnej, więc wykrywa je tylko indeks wszystkich aktów: budowany w aplikacji
// (lex-runtime src/collision-clauses.ts) z kopii ELI i eksportowany tutaj (kolizje-dane.mjs, collision-export.ts).
const RODZAJ_KOLIZJI = { w: "wyłączenie", p: "stosowanie posiłkowe", o: "odesłanie" };
/** „556[1]” (zapis serwera) → „556¹” (zapis indeksu aplikacji). */
export const idArtykuluIndeksu = (n) => String(n).replace(/\[(\d+)([a-z]*)\]$/u, (m, d, l) => [...d].map((c) => "⁰¹²³⁴⁵⁶⁷⁸⁹"[Number(c)]).join("") + l);
/** Klucz tytułu jak w aplikacji: „kodeks cywilny”, „o prawach konsumenta”. */
export function kluczTytulu(tytul) {
  const t = String(tytul ?? "").replace(/\s+/g, " ").trim().replace(/\.$/, "");
  const kodeks = /[–-]\s*(Kodeks\s+[\p{L} ]+?)\s*$/u.exec(t);
  if (kodeks) return kodeks[1].toLowerCase();
  const przedmiot = /tekstu\s+ustawy\s*(?:[–-]\s*)?(.+)$/iu.exec(t);
  return przedmiot ? przedmiot[1].toLowerCase() : null;
}
/** Klauzule innych aktów sięgające artykułu (pierwsze trafienie: ELI źródła tekstu, ELI bazowe, tytuł). */
export function kolizjeArtykulu({ eliZrodla, eliBazowy, tytul, artykul }, dane = KOLIZJE) {
  const id = [eliZrodla, eliBazowy, kluczTytulu(tytul)].map((k) => (k ? dane.keys[k] : undefined)).find((x) => x !== undefined);
  if (id === undefined) return null;
  const cel = dane.targets[id];
  const art = idArtykuluIndeksu(artykul);
  const trafienia = cel.clauses.filter((c) => !c.a || c.a.includes(art)).slice(0, 10);
  if (!trafienia.length) return null;
  return {
    akt_w_indeksie: cel.eli, stan_indeksu: dane.generated,
    z_innych_aktow: trafienia.map((c) => ({ rodzaj: RODZAJ_KOLIZJI[c.k], akt: c.s[1], eli: c.s[0], artykul: c.s[2], siega: c.a ? (c.a.length === 1 ? "artykuł" : "jednostka") : "cały akt", fragment: c.f })),
    klauzul_calego_aktu: cel.wholeAct,
  };
}

registerTool("isap_tekst", {
  title: "Treść aktu (obowiązujące brzmienie) — artykuł, wyszukiwanie, strona",
  description: "Treść z PDF AKTUALNEGO tekstu jednolitego (automatyczne przejście z pozycji pierwotnej). `artykul` = artykuł albo jednostka ('16 ust. 1 pkt 11': tylko ona, z kontekstem rodziców); cały " +
    "artykuł (np. '118', '385^1'); `szukaj` = fragmenty; bez nich strona 20 000 znaków od `offset`. Zwraca też, czego " +
    "t.j. nie obejmuje (pkt 2 obwieszczenia) i akty zmieniające ogłoszone po t.j. Z `na_dzien`: `ustalenie_na_dzien` = " +
    "potwierdzone_brak_nowelizacji (bez zmian od t.j. do tego dnia). Akt jednorazowy: brzmienie z flagą `akt_jednorazowy` i ostrzeżeniem. " +
    "Umowa międzynarodowa: OUT_OF_SCOPE (PDF dwujęzyczny w dwóch kolumnach), wiążący PDF pod url_zrodlowy. " +
    "Z `artykul`: `lex_specialis` = przepisy innych ustaw, które ten artykuł wyłączają, stosują posiłkowo albo do niego odsyłają.",
  inputSchema: {
    eli: z.string().regex(/^(DU|MP)\/\d{4}\/\d{1,5}$/).describe("ELI aktu bazowego albo obwieszczenia t.j., np. DU/1964/93"),
    artykul: z.string().max(40).optional().describe("Artykuł albo jednostka: '118', '385^1', '16 ust. 1 pkt 11', '148 § 2 pkt 1'"), szukaj: z.string().min(3).max(120).optional(),
    offset: z.number().int().min(0).optional(),
    wersja: z.enum(["aktualna", "ogloszona"]).optional().describe("domyślnie aktualna (t.j.)"),
    na_dzien: z.string().regex(/^\d{4}-\d{2}-\d{2}$/).optional()
      .describe("RRRR-MM-DD: brzmienie artykułu na ten dzień (wymaga `artykul`); data sprzed aktualnego t.j. = t.j. obowiązujący wtedy (brzmienie_historyczne)"),
    historia: z.boolean().optional()
      .describe("Historia zmian artykułu (jednostki): akty zmieniające z datami wejścia w życie i okresy kolejnych brzmień (po 8 nowel od najnowszych)"),
    historia_strona: z.number().int().min(1).max(100).optional().describe("Kolejna ósemka starszych nowel (dalej_strona z wyniku)"),
    artykuly: z.array(z.string().min(1).max(40)).min(1).max(8).optional()
      .describe("Zamiast `artykul`: do 8 przepisów jednego aktu naraz (np. ['16 ust. 1 pkt 4', '16g ust. 13', '15 ust. 1']); każdy z własnym statusem"),
    spis: z.boolean().optional()
      .describe("Spis aktu: działy/rozdziały z zakresem artykułów (od_art, do_art); z `artykul` — klucze jednostek artykułu (§/ust./pkt/lit.) do odczytu"),
  },
}, async (args) => (args.artykuly?.length ? tekstWielu(args) : tekstAktu(args)));

// Kilka przepisów jednego aktu w jednym wywołaniu (wzór Leksio get_act_wording `articles`, do 8): t.j. i nowele
// czytane raz (pamięć tekstów), każdy przepis z własnym statusem; wspólne pola aktu raz, w `akt`.
const WSPOLNE_AKTU = ["identyfikator", "eli_bazowy", "eli_zrodla_tekstu", "tytul_lub_nazwa", "stan_prawny_na", "url_zrodlowy", "proweniencja", "status_obowiazywania", "tj_nie_obejmuje", "zmiany_po_tj"];
async function tekstWielu({ artykuly, artykul, szukaj, offset, ...reszta }) {
  const baza = { query_type: "tekst_aktu_wiele", source: "sejm-eli" };
  if (artykul || szukaj || offset !== undefined)
    return tekstOdp({ status: "ERROR", ...baza, detail: "`artykuly` nie łączy się z `artykul`, `szukaj` ani `offset`." });
  const wyniki = [];
  let akt = null;
  for (const a of artykuly) {
    if (budzetWyczerpany() || pozostalyBudzet() < 3000) { wyniki.push({ artykul: a, status: "ERROR", detail: "Nie odczytano w budżecie czasu wywołania — wywołaj isap_tekst dla tego przepisu osobno." }); continue; }
    const w = JSON.parse((await tekstAktu({ ...reszta, artykul: a })).content[0].text);
    const r = w.result ?? {};
    if (!akt && r.identyfikator) akt = Object.fromEntries(WSPOLNE_AKTU.filter((k) => r[k] !== undefined).map((k) => [k, r[k]]));
    for (const k of WSPOLNE_AKTU) delete r[k];
    wyniki.push({ artykul: a, status: w.status, ...(w.result ? { result: r } : {}), ...(w.uwaga ? { uwaga: w.uwaga } : {}),
      ...(w.powod ? { powod: w.powod } : {}), ...(w.detail ? { detail: w.detail } : {}), ...(w.confidence ? { confidence: w.confidence } : {}) });
  }
  const statusy = new Set(wyniki.map((w) => w.status));
  return tekstOdp({ status: statusy.size === 1 ? [...statusy][0] : "MIXED", ...baza, akt, wyniki, retrieved_at: new Date().toISOString(),
    uwaga: "Status partii to zbiorczy stan odpowiedzi; rozstrzyga status, uwaga i confidence każdego przepisu." });
}

async function tekstAktu({ eli, artykul, szukaj, offset, wersja, na_dzien, historia, historia_strona, spis }) {
  const powolanie = artykul ? parsujPowolanie(artykul) : null;
  if (powolanie) artykul = powolanie.artykul;
  const sciezka = powolanie?.sciezka ?? [];
  const baza = { query_type: "tekst_aktu", source: "sejm-eli" };
  try {
    const meta = await eliGet(eli);
    if (!meta) return tekstOdp({ status: "NOT_FOUND", ...baza, uwaga: `Brak ${eli} w ELI.` });
    const st = mapujStatusEli(meta.status, meta.title);
    let zrodlo = pozycja(meta), wersjaTekstu = "tekst_ogloszony", tj = null;
    const jestObwieszczeniemTj = /jednolitego tekstu/i.test(meta.title ?? "");
    if (jestObwieszczeniemTj) { wersjaTekstu = "tekst_jednolity"; tj = zrodlo; }
    else if (st === "tekst_jednolity_nieaktualny" && wersja !== "ogloszona") {
      tj = await aktualnyTekstJednolity(eli);
      if (!tj) return tekstOdp({ status: "OUT_OF_SCOPE", ...baza, powod: "Nie ustalono aktualnego t.j. (brak obowiązującego obwieszczenia w /references)." });
      zrodlo = tj; wersjaTekstu = "tekst_jednolity";
    }
    // Brzmienie na dzień sprzed aktualnego t.j.: t.j. obowiązujący w tym dniu (ogłoszony najpóźniej wtedy).
    let historyczny = false;
    if (na_dzien && artykul && !jestObwieszczeniemTj && wersja !== "ogloszona" &&
        (!zrodlo.data_publikacji_lub_wyroku || zrodlo.data_publikacji_lub_wyroku > na_dzien)) {
      const dawny = await tekstJednolityNaDzien(eli, na_dzien);
      if (dawny && dawny.eli !== zrodlo.eli) { zrodlo = dawny; tj = dawny; wersjaTekstu = "tekst_jednolity"; historyczny = true; }
    }
    const odmowaUmowy = odmowaUmowyMiedzynarodowej(meta, `${ELI_BASE_URL}/${eli}/text.pdf`);
    if (odmowaUmowy) return tekstOdp({ status: "OUT_OF_SCOPE", ...baza, result: { identyfikator: zrodlo.identyfikator, typ_aktu: meta.type, url_zrodlowy: `${ELI_BASE_URL}/${eli}/text.pdf` }, powod: odmowaUmowy });
    const czysty = historyczny ? null : wybierzTekstCzysty(zrodlo.eli, meta);
    const pdf = await tekstPdf(zrodlo.eli, czysty?.url ?? null);
    const urlPdf = czysty?.url ?? `${ELI_BASE_URL}/${zrodlo.eli}/text.pdf`;
    if (pdf.liczba_stron && pdf.strony_bez_tekstu.length === pdf.liczba_stron) {
      return tekstOdp({ status: "OUT_OF_SCOPE", ...baza, result: { identyfikator: zrodlo.identyfikator, eli_zrodla_tekstu: zrodlo.eli, url_zrodlowy: urlPdf },
        powod: "PDF bez warstwy tekstowej (skan bez OCR) — treści nie odczytano. Brzmienie wyłącznie z PDF pod url_zrodlowy (odczyt wzrokowy/OCR), oznaczone jako niedeterministyczne." });
    }
    let ocr = { tekst: pdf.tekst, poprawki: [] };
    if (!czysty && Number(zrodlo.eli.split("/")[1]) < 2000) ocr = naprawNumeryArtOcr(pdf.tekst);
    const obw = { ...(wersjaTekstu === "tekst_jednolity" ? podzielObwieszczenie(ocr.tekst) : { zalacznik: ocr.tekst, nie_obejmuje: null, stan_prawny_na: null }), przypisy: pdf.przypisy };
    const result = { identyfikator: zrodlo.identyfikator, eli_bazowy: eli, eli_zrodla_tekstu: zrodlo.eli, wersja_tekstu: czysty ? "tekst_ujednolicony" : wersjaTekstu,
      status_obowiazywania: wersjaTekstu === "tekst_jednolity" ? zrodlo.status_obowiazywania : st,
      tytul_lub_nazwa: zrodlo.tytul_lub_nazwa, stan_prawny_na: obw.stan_prawny_na,
      url_zrodlowy: czysty?.url ?? `${ELI_BASE_URL}/${zrodlo.eli}/text.pdf`,
      proweniencja: { plik_sha256: pdf.sha256, ekstraktor: "pdf.js-lines/2 (wspolne/akt-pdf.mjs)",
        uwaga: "Konwersja PDF → tekst nieurzędowa; urzędowy jest PDF pod url_zrodlowy." } };
    const uw = [];
    if (jestAktemJednorazowym(meta.status)) { result.akt_jednorazowy = true; uw.push(OSTRZEZENIE_JEDNORAZOWY); }
    if (czysty) uw.push(`✅ Tekst ujednolicony (wersja „U”) — ${czysty.powod}; pominięto skan text.pdf.`);
    if (wersjaTekstu === "tekst_ogloszony" && !czysty) uw.push("⚠️ Tekst OGŁOSZONY (brzmienie z dnia ogłoszenia), nie stan obecny.");
    let pewnosc = "deterministic";
    const podstawa = st === "uchylony" ? null : await uchylonaPodstawa(meta, na_dzien ?? dzisWarszawa());
    if (podstawa) { result.podstawa_prawna_uchylona = podstawa; uw.push(UWAGA_PODSTAWA(podstawa)); }
    let noweleCtx = null, zmianyNiepelne = true;
    if (pdf.strony_bez_tekstu?.length) {
      result.strony_bez_tekstu = pdf.strony_bez_tekstu; pewnosc = "partial";
      uw.push(`⚠️ Strony PDF bez warstwy tekstowej: ${pdf.strony_bez_tekstu.join(", ")} z ${pdf.liczba_stron} — ich treści brak w wyniku (znacznik „[strona N: brak warstwy tekstowej]”); brak artykułu lub frazy NIE dowodzi, że ich nie ma — sprawdź PDF.`);
    }
    if (ocr.poprawki.length) {
      result.numery_art_ocr = ocr.poprawki;
      uw.push(`⚠️ Skan z warstwą OCR: poprawiono numery artykułów (${ocr.poprawki.slice(0, 12).join(", ")}${ocr.poprawki.length > 12 ? ", …" : ""}) — przed powołaniem porównaj z PDF.`);
    }
    if (obw.nie_obejmuje) result.tj_nie_obejmuje = obw.nie_obejmuje.slice(0, 4000);
    if (tj && !jestObwieszczeniemTj) {
      result.zmiany_po_tj = await zmianyPoTj(eli, tj, historyczny ? na_dzien : null);
      zmianyNiepelne = zmianyUciete.get(result.zmiany_po_tj) !== false;
      // Historycznie liczą się tylko zmiany, które weszły w życie najpóźniej w dniu z pytania.
      // Zgł. #180 pkt 5: entryIntoForce w metryce ELI to data CAŁEJ ustawy; przepis mógł wejść wcześniej (Dz.U. 2019
      // poz. 870: ustawa 2020-01-01, ogłoszona 2019-05-10). Liczy się więc ogłoszenie do dnia z pytania, a późniejsza
      // data całej ustawy jest tylko oznaczona — dawniej taka nowela wypadała i artykuł dostawał fałszywe NOT_FOUND.
      if (historyczny) result.zmiany_po_tj = result.zmiany_po_tj.filter((z) => z.ogloszono <= na_dzien)
        .map((z) => (z.wejscie_w_zycie && z.wejscie_w_zycie > na_dzien ? { ...z, wejscie_calej_ustawy_po_dniu: true } : z));
      if (result.zmiany_po_tj.length) uw.push(`⚠️ ${result.zmiany_po_tj.length} akt(y) zmieniające ${historyczny ? `w życie między t.j. a ${na_dzien}` : "ogłoszone po t.j."} — brzmienie może być nieaktualne.`);
    }
    if (na_dzien) uw.push("⚠️ Daty wejścia w życie z metryki ELI dotyczą CAŁEGO aktu zmieniającego; przepis z odroczonym " +
      "lub wyjątkowym terminem (np. Dz.U. 2019 poz. 870: art. 306a KK od 25.05.2019, ustawa od 1.01.2020) sprawdź w przepisie " +
      "o wejściu w życie tej ustawy (isap_tekst z jej eli i `szukaj`: 'wchodzi w życie').");
    if (historyczny) {
      result.brzmienie_historyczne = true;
      uw.push(`⚠️ Brzmienie HISTORYCZNE z t.j. ${zrodlo.identyfikator} (ogłoszony ${zrodlo.data_publikacji_lub_wyroku}), obowiązującego na ${na_dzien}; nie jest to brzmienie aktualne.`);
    }
    if (artykul) {
      const dzien = na_dzien ?? dzisWarszawa();
      if (na_dzien) {
        // T.j. scala zmiany sprzed stanu prawnego bez odnośników: wcześniejszego brzmienia z niego nie odczytasz.
        const granica = dataIso(obw.stan_prawny_na) ?? zrodlo.data_publikacji_lub_wyroku ?? null;
        if (wersjaTekstu !== "tekst_jednolity" || !granica || na_dzien < granica) {
          return tekstOdp({ status: "OUT_OF_SCOPE", ...baza, result: { ...result, na_dzien },
            powod: `Brzmienie na ${na_dzien} nie wynika z ${zrodlo.identyfikator}${granica ? ` (stan prawny / ogłoszenie: ${granica})` : ""}. ` +
              "Ustal t.j. obowiązujący w tym dniu (ELI /references) i wywołaj isap_tekst z jego ELI." });
        }
        result.na_dzien = na_dzien;
        if (tj && !jestObwieszczeniemTj) {
          const zmianyDoDnia = (result.zmiany_po_tj ?? []).filter((z) => z.ogloszono <= na_dzien);
          const ust = result.zmiany_po_tj && !zmianyNiepelne ? ustalenieNaDzien(zmianyDoDnia, na_dzien, zrodlo.identyfikator, zrodlo.data_publikacji_lub_wyroku) : null;
          if (ust) { result.ustalenie_na_dzien = ust.kod; uw.push(`${ust.pewne ? "✅" : "⚠️"} ${ust.opis}`); }
        }
      }
      const art = artykulObowiazujacy(obw, normalizujNumerArt(artykul), dzien);
      // Wzór Leksio (brzmienie na dzień dla jednostki): nowele po t.j. czytane wprost z tekstu ogłoszonego.
      const nowele = result.zmiany_po_tj?.length ? await artykulWNowelach(result.zmiany_po_tj, artykul, meta.title, sciezka, obw.zalacznik) : null;
      // Przy jednostce liczą się tylko nowele, które ją zmieniają (albo nie da się wykluczyć, że zmieniają).
      const wJednostce = nowele ? nowele.trafienia.filter((x) => x.dotyczy_jednostki !== false) : [];
      const pozaJednostka = nowele ? nowele.trafienia.filter((x) => x.dotyczy_jednostki === false) : [];
      const zNowel = nowele ? brzmienieZNowel(wJednostce, dzien) : null;
      noweleCtx = { nowele, dzien };
      if (nowele?.trafienia.length) result.zmiany_artykulu = nowele.trafienia;
      if (nowele && nowele.sprawdzone < nowele.wszystkie) uw.push(`⚠️ Przeczytano ${nowele.sprawdzone} z ${nowele.wszystkie} aktów zmieniających po t.j. (limit ${NOWELE_MAX}); pozostałe sprawdź (isap_tekst z ich eli).`);
      if (nowele?.trafienia.some((x) => !x.blad)) uw.push(`Zmiany art. ${normalizujNumerArt(artykul)} w nowelach po t.j.: ${opisZmian(nowele.trafienia)}.`);
      // Zmiana jednostki (części artykułu) już obowiązująca: tekst z t.j. jest nieaktualny — jawnie, z tekstem nadanym.
      const wZyciu = sciezka.length ? wJednostce.flatMap((x) => (x.zmiany ?? []).filter((q) => q.dotyczy_jednostki === true && q.wejscie_w_zycie && q.wejscie_w_zycie <= dzien)
        .map((q) => ({ eli: x.eli, artykul_noweli: x.artykul_noweli, pkt: q.pkt, lit: q.lit, opis: q.opis, wejscie_w_zycie: q.wejscie_w_zycie, tekst_nadany: q.tekst ?? null }))) : [];
      if (wZyciu.length) {
        result.zmiany_obowiazujace = wZyciu; pewnosc = "partial";
        uw.push(`⛔ ${wZyciu.map((q) => `${q.eli} art. ${q.artykul_noweli}${q.pkt ? ` pkt ${q.pkt}` : ""}${q.lit ? ` lit. ${q.lit}` : ""} (od ${q.wejscie_w_zycie})`).join(", ")} zmienia ${nazwaSciezki(sciezka)} i obowiązuje na ${dzien}: \`tresc\` z t.j. jest w tym zakresie NIEAKTUALNA — brzmienie: zmiany_obowiazujace[].tekst_nadany (z noweli ogłoszonej).`);
      }
      // Dział (rozdział) z tym artykułem uchylony albo nadany na nowo w całości: tekst z t.j. już nie obowiązuje.
      const calosc = (nowele?.trafienia ?? []).flatMap((x) => (x.zmiany ?? []).filter((q) => q.cala_jednostka).map((q) => ({ ...q, eli: x.eli, artykul_noweli: x.artykul_noweli })));
      const opisCalosci = (q) => `${q.eli} art. ${q.artykul_noweli}${q.pkt ? ` pkt ${q.pkt}` : ""} („${q.opis}”)`;
      const caloscWZyciu = calosc.filter((q) => q.wejscie_w_zycie && q.wejscie_w_zycie <= dzien);
      const uchylenie = caloscWZyciu.filter((q) => q.cala_jednostka === "uchylenie").at(-1);
      if (uchylenie) {
        result.uchylony_na_dzien = { eli: uchylenie.eli, artykul_noweli: uchylenie.artykul_noweli, pkt: uchylenie.pkt, od: uchylenie.wejscie_w_zycie };
        pewnosc = "partial";
        uw.push(`⛔ Art. ${normalizujNumerArt(artykul)} UCHYLONY na ${dzien}: ${opisCalosci(uchylenie)}, w życie ${uchylenie.wejscie_w_zycie}. \`tresc\` to brzmienie z t.j. sprzed uchylenia — nie podawaj go jako obowiązującego.`);
      } else if (caloscWZyciu.length) {
        pewnosc = "partial";
        uw.push(`⛔ Cała jednostka z art. ${normalizujNumerArt(artykul)} ma nowe brzmienie na ${dzien}: ${caloscWZyciu.map(opisCalosci).join("; ")} — \`tresc\` z t.j. nieaktualna, czytaj nowelę.`);
      }
      const caloscNiepewna = calosc.filter((q) => !q.wejscie_w_zycie);
      if (caloscNiepewna.length) {
        pewnosc = "partial";
        uw.push(`⚠️ ${caloscNiepewna.map(opisCalosci).join("; ")}: ${caloscNiepewna.some((q) => q.mozliwa) ? "może obejmować" : "obejmuje"} art. ${normalizujNumerArt(artykul)}, ${caloscNiepewna.some((q) => q.mozliwa) ? "położenia artykułu w akcie nie ustalono" : "daty wejścia w życie nie ustalono"} — sprawdź.`);
      }
      const reguly = wJednostce.flatMap((x) => (x.reguly_zastosowania ?? []).map((r) => ({ eli: x.eli, ...r })));
      if (reguly.length) {
        result.reguly_zastosowania = reguly;
        uw.push(`⚠️ Przepisy przejściowe nowel (reguly_zastosowania) — o zastosowaniu brzmienia do zdarzeń rozstrzygają one, nie sama data wejścia w życie: ${reguly.map((r) => `${r.eli} art. ${r.artykul}${r.ust ? ` ust. ${r.ust}` : ""}${r.pkt ? ` pkt ${r.pkt}` : ""}`).join(", ")}.`);
      }
      if (pozaJednostka.length) uw.push(`Zmiany w ${pozaJednostka.map((x) => x.eli).join(", ")} nie dotyczą ${nazwaSciezki(sciezka)} (inne jednostki art. ${normalizujNumerArt(artykul)}).`);
      if (zNowel?.ostatnia?.brzmienie_nadane && (!art || art.tresc)) {
        const z = zNowel.ostatnia;
        result.artykul = normalizujNumerArt(artykul);
        if (art?.tresc) result.brzmienie_w_tj = art.tresc;
        result.tresc = z.brzmienie_nadane;
        result.wersja_tekstu = "nowela_ogloszona";
        result.zrodlo_brzmienia = { eli: z.eli, artykul_noweli: z.artykul_noweli, ogloszono: z.ogloszono, wejscie_w_zycie: z.wejscie_w_zycie, przepis_koncowy: z.przepis_koncowy };
        result.okres_obowiazywania = okresBrzmienia(nowele, dzien, null, z.wejscie_w_zycie);
        uw.push(`⚠️ Brzmienie z ogłoszonej noweli ${z.eli} (art. ${z.artykul_noweli}), w życie ${z.wejscie_w_zycie} wg jej przepisu końcowego — nie z t.j. ${zrodlo.identyfikator}.`);
        if (zNowel.przyszle.length) uw.push(`⚠️ Późniejsze zmiany tego artykułu wchodzą po ${dzien}: ${zNowel.przyszle.map((x) => `${x.eli} od ${x.wejscie_w_zycie}`).join(", ")}.`);
        if (sciezka.length) { const brak = zawezDoJednostki(result, sciezka, baza); if (brak) return tekstOdp(brakJednostki(brak, noweleCtx, sciezka)); }
        uw.push("Tekst urzędowy integralny — nie parafrazuj; indeksy górne w zapisie Art. N[k].");
        return tekstOdp({ status: "FOUND", ...baza, result, uwaga: uw.join(" "), retrieved_at: new Date().toISOString(), confidence: pewnosc });
      }
      const wszystkieSprawdzone = nowele && nowele.sprawdzone === nowele.wszystkie && !zNowel.bledy.length;
      if (!art) return tekstOdp(pewnosc === "partial"
        ? { status: "OUT_OF_SCOPE", ...baza, result, powod: `Brak „Art. ${normalizujNumerArt(artykul)}.” w odczytanym tekście, ale strony ${pdf.strony_bez_tekstu.join(", ")} nie mają warstwy tekstowej — sprawdź PDF.` }
        : zNowel?.przyszle.length && !zNowel.obowiazujace.length && !zNowel.niepewne.length
          ? { status: "OUT_OF_SCOPE", ...baza, result: { ...result, jeszcze_nie_obowiazuje: true, wchodzi_w_zycie: zNowel.przyszle[0].wejscie_w_zycie },
              powod: `Art. ${normalizujNumerArt(artykul)} dodaje ${zNowel.przyszle[0].eli} (art. ${zNowel.przyszle[0].artykul_noweli}) z dniem ${zNowel.przyszle[0].wejscie_w_zycie}: na ${dzien} jeszcze nie obowiązuje.` }
        : result.zmiany_po_tj?.length && !(wszystkieSprawdzone && !nowele.trafienia.length)
          // Artykuł mógł dodać akt zmieniający spoza t.j.: brak w t.j. nie jest dowodem braku przepisu.
          ? { status: "AMBIGUOUS", ...baza, result, uwaga: `Brak „Art. ${normalizujNumerArt(artykul)}.” w ${zrodlo.identyfikator}, ale po tym t.j. ` +
              `ogłoszono akty zmieniające (${result.zmiany_po_tj.map((z) => z.eli).join(", ")}) i nie ustalono bez zgadywania, czy go dodały ` +
              `(sprawdzone ${nowele?.sprawdzone ?? 0} z ${result.zmiany_po_tj.length}; zmiany_artykulu). Sprawdź je (isap_tekst z ich eli, \`szukaj\`).` }
          : { status: "NOT_FOUND", ...baza, result, uwaga: `Brak „Art. ${normalizujNumerArt(artykul)}.” w tekście ${zrodlo.identyfikator}` +
              (nowele ? ` ani w ${nowele.sprawdzone} aktach zmieniających ogłoszonych po nim.` : ".") });
      if (wszystkieSprawdzone && nowele.trafienia.length && !wJednostce.length) {
        for (let i = uw.length - 1; i >= 0; i--) if (/akt\(y\) zmieniające/.test(uw[i])) uw.splice(i, 1);
        uw.push(`Sprawdzono ${nowele.sprawdzone} akt(y) zmieniające ogłoszone po t.j.: żaden nie zmienia ${nazwaSciezki(sciezka)} art. ${normalizujNumerArt(artykul)}.`);
      }
      if (wszystkieSprawdzone && !nowele.trafienia.length) {
        // Każda nowela po t.j. przeczytana i żadna nie wymienia artykułu tego aktu: ogólne ostrzeżenie zbędne.
        for (let i = uw.length - 1; i >= 0; i--) if (/akt\(y\) zmieniające/.test(uw[i])) uw.splice(i, 1);
        uw.push(`Sprawdzono ${nowele.sprawdzone} akt(y) zmieniające ogłoszone po t.j. (${result.zmiany_po_tj.map((z) => z.eli).join(", ")}): żaden nie zmienia art. ${normalizujNumerArt(artykul)}.`);
      }
      if (zNowel?.bledy.length) uw.push(`⚠️ Nie odczytano ${zNowel.bledy.length} akt(ów) zmieniających (${zNowel.bledy.map((x) => x.eli).join(", ")}; zmiany_artykulu[].blad): bez wniosku, czy zmieniają ${sciezka.length ? nazwaSciezki(sciezka) + " " : ""}art. ${normalizujNumerArt(artykul)} — sprawdź je.`);
      if (zNowel && (zNowel.niepewne.length || zNowel.obowiazujace.length) && !wZyciu.length)
        uw.push(`⚠️ ${sciezka.length ? "Jednostka zmieniana" : "Artykuł zmieniany"} w nowelach po t.j. (zmiany_artykulu); brzmienie na ${dzien} różni się od t.j., gdy zmiana weszła w życie do tego dnia — sprawdź je.`);
      result.artykul = normalizujNumerArt(artykul); result.tresc = art.tresc;
      result.okres_obowiazywania = okresBrzmienia(nowele, dzien, dataIso(obw.stan_prawny_na) ?? zrodlo.data_publikacji_lub_wyroku ?? null, null,
        sciezka.length ? [] : (art.brzmienia_przyszle ?? []).map((b) => b?.from).filter(Boolean));
      if (result.uchylony_na_dzien) result.okres_obowiazywania = { od: null, do_wylacznie: result.uchylony_na_dzien.od, pewny: false,
        uwaga: `Brzmienie z \`tresc\` obowiązywało do dnia poprzedzającego ${result.uchylony_na_dzien.od} (uchylenie całej jednostki).` };
      // Artykuł dodany z datą późniejszą (KPK art. 100a od 1.10.2029): cała treść w brzmieniach przyszłych.
      if (!art.tresc && art.brzmienia_przyszle?.length) {
        const od = art.brzmienia_przyszle.map((b) => b.from).filter(Boolean).sort()[0] ?? null;
        return tekstOdp({ status: "OUT_OF_SCOPE", ...baza, result: { ...result, jeszcze_nie_obowiazuje: true, wchodzi_w_zycie: od, brzmienia_przyszle: art.brzmienia_przyszle },
          powod: `Art. ${result.artykul} nie obowiązuje na ${dzien}${od ? ` — wchodzi w życie z dniem ${od}` : ""}. Nie podawaj go jako obowiązującego.` });
      }
      if (Object.keys(art.odnosniki).length) result.odnosniki = art.odnosniki;
      if (art.brzmienia_przyszle) {
        result.brzmienia_przyszle = art.brzmienia_przyszle;
        uw.push(`⚠️ T.j. drukuje też brzmienie wchodzące w życie później (brzmienia_przyszle); „tresc” = brzmienie obowiązujące ${na_dzien ? "na " + na_dzien : "dziś"}.`);
      }
      if (art.nierozstrzygniete) pewnosc = "partial";
      if (art.nierozstrzygniete) uw.push("⚠️ Kilka brzmień jednostki bez odczytywalnej daty wejścia w życie: `tresc` zawiera wszystkie — nie podawaj jej jako jednego obowiązującego brzmienia.");
      if (/^Art\.\s*\S+\.\s*\(uchylony\)/.test(art.tresc)) uw.push("⛔ Artykuł uchylony.");
    } else if (szukaj) {
      // Fraza łamie się między wierszami, a druk t.j. bywa z „niedłużej” zamiast „nie dłużej” (Dz.U. 2026 poz. 1761 art. 389).
      const wzor = new RegExp(szukaj.trim().split(/\s+/).map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"))
        .join("\\s+").replace(/(^|\\s\+)(nie)\\s\+/giu, "$1$2\\s*"), "giu");
      const fr = [];
      for (const { index: i } of obw.zalacznik.matchAll(wzor)) if (fr.length < 5) fr.push({ pozycja: i, fragment: zwartyIndeks(obw.zalacznik.slice(Math.max(0, i - 400), i + 400)) });
      if (!fr.length) return tekstOdp(pewnosc === "partial"
        ? { status: "OUT_OF_SCOPE", ...baza, result, powod: `Fraza „${szukaj}” nie występuje w odczytanym tekście, ale strony ${pdf.strony_bez_tekstu.join(", ")} nie mają warstwy tekstowej — sprawdź PDF.` }
        : { status: "NOT_FOUND", ...baza, result, uwaga: `Fraza „${szukaj}” nie występuje w tekście.` });
      result.fragmenty = fr;
    } else if (spis) {
      result.spis = spisAktu(obw.zalacznik);
      uw.push(`Spis z odczytanego t.j.: ${result.spis.naglowki.length} jednostek systematyzacyjnych, ${result.spis.artykulow} artykułów. ` +
        "od_art/do_art to klucze dla `artykul`; spis z PDF jest pomocniczy — przy wątpliwości (np. artykuł poza zakresem) sprawdź treść.");
      if (!result.spis.artykulow) pewnosc = "partial";
    } else {
      const o = offset ?? 0; result.tresc = obw.zalacznik.slice(o, o + 20000);
      result.tresc_offset = o; result.tresc_dlugosc = obw.zalacznik.length;
    }
    if (artykul && sciezka.length) { const brak = zawezDoJednostki(result, sciezka, baza); if (brak) return tekstOdp(brakJednostki(brak, noweleCtx, sciezka)); }
    if (spis && artykul && result.tresc) {
      result.jednostki = kluczeJednostek(result.tresc, result.artykul ?? normalizujNumerArt(artykul), sciezka);
      if (result.jednostki.length >= 400) uw.push("Lista jednostek ucięta do 400 kluczy: zawęź `artykul` do ustępu.");
    }
    if (artykul && result.tresc) {
      const kol = kolizjeArtykulu({ eliZrodla: zrodlo.eli, eliBazowy: eli, tytul: zrodlo.tytul_lub_nazwa ?? meta.title, artykul: result.artykul ?? normalizujNumerArt(artykul) });
      if (kol) {
        result.lex_specialis = kol;
        uw.push(`⚠️ Lex specialis: ${kol.z_innych_aktow.length} przepis(y) innych ustaw wyłączają albo modyfikują ten artykuł w swoim zakresie (lex_specialis; indeks z kopii ELI z ${kol.stan_indeksu}) — ` +
          "przed zastosowaniem przeczytaj je (isap_tekst z ich eli i artykułem) i ustal, czy stan faktyczny mieści się w ich zakresie. Brak wpisu nie dowodzi braku przepisu szczególnego.");
      }
      const ods = odeslania(result.tresc, obw, result.artykul, sciezka, na_dzien ?? dzisWarszawa());
      if (ods.pominiete.length) result.odeslania_pominiete = ods.pominiete;
      if (ods.lista.length) {
        result.odeslania = ods.lista;
        uw.push(`Odesłania do przepisów tego aktu: treść (pierwsze zdanie, z tego samego t.j.) w odeslania${ods.pominiete.length ? `; pominięte zakresy: ${ods.pominiete.join(", ")}` : ""} — pełny tekst przez isap_tekst.`);
      }
    }
    if ((historia || historia_strona) && artykul) {
      if (pozostalyBudzet() < NOWELE_ZAPAS_MS + 4000) uw.push("⚠️ Historii zmian nie odczytano w budżecie czasu wywołania — wywołaj isap_tekst z historia: true osobno.");
      else {
        result.historia = await historiaArtykulu(eli, result.artykul ?? artykul, meta.title, sciezka, historia_strona ?? 1);
        if (result.historia.bledy?.length) pewnosc = "partial";
      }
    }
    uw.push("Tekst urzędowy integralny — nie parafrazuj; indeksy górne w zapisie Art. N[k].");
    return tekstOdp({ status: "FOUND", ...baza, result, uwaga: uw.join(" "), retrieved_at: new Date().toISOString(), confidence: pewnosc });
  } catch (err) {
    return tekstOdp({ status: "ERROR", ...baza, detail: String(err?.message ?? err), retrieved_at: new Date().toISOString() });
  }
}
const tekstOdp = (w) => ({ content: [{ type: "text", text: JSON.stringify(w, null, 2) }] });

// ── isap_diagnoza (zgł. #180 pkt 3): oba hosty ELI etap po etapie i rodzaj odpowiedzi ──
/** Rodzaj odpowiedzi API ELI: dane, odmowa zapory F5, inna strona ochrony, brak aktu, błąd. */
export function rodzajOdpowiedziEli(status, typ, tresc) {
  if (status >= 200 && status < 300 && /json/i.test(typ ?? "")) return "DANE";
  if (/The requested URL was rejected|Request Rejected|support ID/i.test(tresc ?? "")) return "ODMOWA_F5";
  if (/captcha|challenge|cf-|just a moment|verify you are human|bot protection/i.test(tresc ?? "")) return "STRONA_OCHRONY";
  if (status === 404) return "BRAK_AKTU";
  if (status === 403 || status === 429) return "ODMOWA_HTTP";
  if (status >= 500) return "BLAD_SERWERA";
  return /html/i.test(typ ?? "") ? "HTML_ZAMIAST_DANYCH" : "INNE";
}

const zLimitem = (p, ms) => Promise.race([p, new Promise((_, nie) => setTimeout(() => nie(Object.assign(new Error("limit czasu"), { code: "ETIMEDOUT" })), ms))]);

async function etapyHosta(baza, eli, fetchFn = (u, o) => fetch(u, o)) {
  const host = new URL(baza).hostname;
  const wynik = { host };
  try { wynik.dns = { ok: true, adresy: (await zLimitem(dnsP.lookup(host, { all: true }), 8000)).map((a) => a.address) }; }
  catch (e) { wynik.dns = { ok: false, kod: e.code ?? String(e.message) }; return wynik; }
  wynik.tls_443 = await new Promise((ok) => {
    const s = tls.connect({ host, port: 443, servername: host, timeout: 10000 }, () => {
      const r = { ok: true, protokol: s.getProtocol(), ip: s.remoteAddress, certyfikat_waznosc_do: s.getPeerCertificate()?.valid_to ?? null };
      s.destroy(); ok(r);
    });
    s.on("timeout", () => { s.destroy(); ok({ ok: false, kod: "ETIMEDOUT" }); });
    s.on("error", (e) => ok({ ok: false, kod: e.code ?? e.message }));
  });
  const url = `${baza}/${eli}`;
  try {
    const r = await fetchFn(url, { signal: sygnal(20000) });
    const typ = r.headers?.get?.("content-type") ?? "";
    const tresc = await r.text();
    wynik.http = { status: r.status, typ, rodzaj: rodzajOdpowiedziEli(r.status, typ, tresc), url };
  } catch (e) {
    wynik.http = { rodzaj: "BLAD_POLACZENIA", kod: e?.cause?.code ?? e?.code ?? null, detail: String(e?.message ?? e), url };
  }
  return wynik;
}

/** Wniosek z obu hostów: kto odmawia i czy narzędzia ELI mają drogę do danych. */
export function wniosekDiagnozyEli(glowny, zapasowy) {
  const g = glowny?.http?.rodzaj, z = zapasowy?.http?.rodzaj;
  if (g === "DANE" && z === "DANE") return "Oba hosty ELI zwracają dane: kanał działa, błąd dotyczył konkretnego zapytania; ponów.";
  if (g !== "DANE" && z === "DANE") return `api.sejm.gov.pl: ${g ?? "brak odpowiedzi"}; eli.gov.pl zwraca dane — isap_lookup i isap_tekst czytają z eli.gov.pl (pole zrodlo_zastepcze). ${g === "ODMOWA_F5" ? "Odmowa F5 to twarde odrzucenie żądania (blokada adresu IP lub odcisku klienta), nie zadanie do rozwiązania w oknie przeglądarki." : ""}`.trim();
  if (g === "DANE") return `api.sejm.gov.pl zwraca dane; eli.gov.pl: ${z ?? "brak odpowiedzi"} — kanał główny działa.`;
  if (!glowny?.dns?.ok && !zapasowy?.dns?.ok) return "Żaden host ELI nie rozwiązuje się w DNS: brak sieci albo DNS po stronie użytkownika.";
  if (!glowny?.tls_443?.ok && !zapasowy?.tls_443?.ok) return "Oba hosty ELI nieosiągalne na 443: zapora sieci użytkownika, proxy albo brak internetu.";
  return `Oba hosty odmawiają danych (api.sejm.gov.pl: ${g}, eli.gov.pl: ${z}) — awaria źródła lub blokada adresu IP po stronie publikatora; narzędzia zwrócą jawny błąd, nigdy treść aktu z pamięci.`;
}

registerTool("isap_diagnoza", {
  title: "ELI — diagnoza połączenia (api.sejm.gov.pl i eli.gov.pl)",
  description: "Gdy isap_lookup lub isap_tekst zwracają ERROR albo LAW_SOURCE_VERIFICATION_REQUIRED: sprawdza oba urzędowe hosty ELI (DNS, TLS 443, HTTP z rozpoznaniem odmowy zapory F5) i mówi, czy to blokada IP/odcisku klienta, awaria źródła, czy sieci użytkownika.",
  inputSchema: { eli: z.string().regex(/^[A-Z]{2}\/\d{4}\/\d+$/).default("DU/1964/93").describe("Akt testowy (domyślnie KC, DU/1964/93)") },
}, async ({ eli = "DU/1964/93" } = {}) => {
  try {
    const [glowny, zapasowy] = await Promise.all([etapyHosta(ELI_BASE_URL, eli), etapyHosta(ELI_ZAPASOWY_URL, eli)]);
    return { content: [{ type: "text", text: JSON.stringify({ status: "OK", query_type: "diagnoza", source: "sejm-eli", czas: new Date().toISOString(), glowny, zapasowy, wniosek: wniosekDiagnozyEli(glowny, zapasowy) }, null, 2) }] };
  } catch (e) {
    return { content: [{ type: "text", text: JSON.stringify({ status: "ERROR", query_type: "diagnoza", source: "sejm-eli", detail: String(e?.message ?? e) }, null, 2) }] };
  }
});

// ⛔ POPRAWKA 2026-09-27m: `import.meta.url === \`file://${process.argv[1]}\`` był fałszywy na Windows
//    (ukośniki, litera dysku) i dla każdej ścieżki ze spacją (URL koduje %20) — serwer się wczytywał,
//    ale NIE otwierał transportu, więc host nie widział narzędzi. Porównanie po normalizacji ścieżek.
if (!globalThis.__LEX_MCP_WSPOLNY && process.argv[1] && fileURLToPath(import.meta.url) === realpathSync(process.argv[1])) {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error("isap-eli-mcp-server: nasłuchuję na stdio (MCP)"); // stderr, nie zaśmieca protokołu na stdout
}
