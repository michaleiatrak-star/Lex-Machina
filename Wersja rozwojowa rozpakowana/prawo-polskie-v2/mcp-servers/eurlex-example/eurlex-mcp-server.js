#!/usr/bin/env node
/**
 * eurlex-mcp-server.js — serwer MCP dla CELLAR SPARQL endpoint (EUR-Lex),
 * potwierdzonego jako w pełni publiczne API bez autoryzacji — najczęściej
 * referencjonowane źródło w skillach DR tego systemu (32 odwołania,
 * sesja 2026-07-13j).
 *
 * ⚠️ STATUS UCZCIWY — NAJWYŻSZA NIEPEWNOŚĆ CO DO KSZTAŁTU ZAPYTANIA ZE
 * WSZYSTKICH 6 SERWERÓW Z TEJ SESJI: CELLAR to endpoint SPARQL (semantyczny,
 * RDF/CDM ontology), nie prosty REST z płaskim JSON jak KRS/NBP/SUDOP.
 * Poniższe zapytanie SPARQL jest uproszczonym przybliżeniem na podstawie
 * publicznej dokumentacji (szukanie dokumentu po numerze CELEX) — realna
 * ontologia CDM ma dziesiątki predykatów, a dokładna struktura zapytania
 * wymaga weryfikacji względem aktualnego schematu CDM (eur-lex.europa.eu
 * /content/help/data-reuse/reuse-contents-eurlex-details.html) przez
 * developera ZNAJĄCEGO SPARQL, zanim trafi to na produkcję.
 *
 * Limity endpointu (z dokumentacji, sesja 2026-07-13j): timeout zapytania 60s,
 * max 5 równoległych połączeń per IP, wyniki >10 000 wierszy wymagają paginacji.
 *
 * Narzędzie: `eurlex_lookup`.
 */

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { realpathSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { sygnal, owinSerwer, budzetWyczerpany, opisBleduSieci } from "../wspolne/budzet.mjs";
import { WYBOR_MAX, zakresyAkapitow, normalizuj } from "../wspolne/wybor-tekstu.mjs";

// ⛔ POPRAWKA 2026-09-27j (AUDYT-2026-09-27j) — diagnoza z 27h była BŁĘDNA.
//    27h: „SPARQL zwraca 406 przy Accept: application/json”. Zmierzone 27j: SPARQL zwraca
//    200 przy KAŻDYM z nagłówków (application/json, application/sparql-results+json),
//    GET i POST. Rzeczywiste przyczyny:
//    (1) 406: `format=application/sparql-results+json` doklejone BEZ kodowania — `+` w
//        query stringu to spacja, serwer dostawał „sparql-results json”.
//    (2) UKRYTY błąd pod spodem: literał bez typu ("32016R0679") zwraca PUSTE wyniki.
//        Sama naprawa (1) dałaby NOT_FOUND dla RODO — ciche fałszywe „akt nie istnieje”.
//        Wymagany literał typowany ^^xsd:string.
//    (3) CELEX był wklejany do zapytania bez walidacji (wstrzyknięcie SPARQL).
//    (4) Zapytanie nie pobierało statusu obowiązywania ani tytułu PL; zwracało zawsze
//        „obowiazuje”. Teraz: cdm:resource_legal_in-force + data końca + tytuł POL.
//    Kontrola: 32016R0679 → true; 31995L0046 → false, koniec 2018-05-24; fikcyjny → 0 wyników.
//    Pełny TEKST aktu: Cellar REST (Accept: application/xhtml+xml + Accept-Language: pol),
//    nie ten konektor — F-135: strona EUR-Lex ucina długie akty.
const CELLAR_SPARQL_URL = "https://publications.europa.eu/webapi/rdf/sparql";
const CELLAR_TEXT_URL = "https://publications.europa.eu/resource/celex/";
const CELEX_RE = /^[0-9CE][0-9]{4}[A-Z]{1,2}[0-9A-Z()_.\-]{1,20}$/;
// Traktaty i Karta (wzór legal-cite-pl): wersje z 2016 r. mają CELEX z „/TXT”, a konsolidacje „02016E/TXT-RRRRMMDD”.
const CELEX_TRAKTATU_RE = /^[01]2016[EMP]\/TXT(?:-\d{8})?$/;
const TRAKTATY_UE = [
  [/^(?:tfue|tfeu|traktat\w*\s+o\s+funkcjonowaniu\s+unii(?:\s+europejskiej)?)$/u, "12016E/TXT", "Traktat o funkcjonowaniu Unii Europejskiej"],
  [/^(?:tue|teu|traktat\w*\s+o\s+unii\s+europejskiej)$/u, "12016M/TXT", "Traktat o Unii Europejskiej"],
  [/^(?:kpp(?:\s*ue)?|kart\w*\s+praw\s+podstawowych(?:\s+unii(?:\s+europejskiej)?|\s+ue)?)$/u, "12016P/TXT", "Karta praw podstawowych Unii Europejskiej"],
];
/** Nazwa traktatu albo Karty → { celex, nazwa }; null, gdy to nie traktat. */
export function celexTraktatu(q) {
  const t = String(q ?? "").toLowerCase().replace(/\s+/g, " ").trim().replace(/[.\s]+$/, "");
  const x = TRAKTATY_UE.find(([re]) => re.test(t));
  return x ? { celex: x[1], nazwa: x[2] } : null;
}
export const celexPoprawny = (c) => CELEX_RE.test(c) || CELEX_TRAKTATU_RE.test(c);
/** Najnowsza konsolidacja z datą „stan na” <= dzień (RRRRMMDD); lista CELEX konsolidacji w dowolnej kolejności. */
// Cellar wiąże z aktem także konsolidacje innych aktów (zmierzone 2026-12-21: 32016R0679 → 01995L0046-20180525,
// konsolidacja uchylonej dyrektywy 95/46). Konsolidacja tego aktu ma CELEX "0" + numer bez sektora + "-RRRRMMDD".
export function konsolidacjaAktu(cx, celex) {
  return !celex || (typeof cx === "string" && cx.startsWith(`0${celex.slice(1)}-`));
}

export function wybierzKonsolidacje(lista, dzien, celex = null) {
  return [...lista].filter((v) => konsolidacjaAktu(v, celex))
    .filter((v) => { const d = /-(\d{8})$/.exec(v ?? "")?.[1]; return d && d <= dzien; })
    .sort((a, b) => b.slice(-8).localeCompare(a.slice(-8)))[0] ?? null;
}

const server = owinSerwer(globalThis.__LEX_MCP_WSPOLNY ?? new McpServer({ name: "eurlex-connector", version: "1.1.0" }));

export function budujZapytanieSparql(celex) {
  if (!celexPoprawny(celex)) throw new Error(`Niepoprawny numer CELEX: ${celex}`);
  return `
PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT ?work (SAMPLE(?t) AS ?title) (SAMPLE(?d) AS ?date) (SAMPLE(?f) AS ?inforce) (MAX(STR(?e)) AS ?end) (GROUP_CONCAT(DISTINCT STR(?ef); separator=",") AS ?wejscia)
WHERE {
  ?work cdm:resource_legal_id_celex "${celex}"^^xsd:string .
  OPTIONAL { ?work cdm:work_date_document ?d . }
  OPTIONAL { ?work cdm:resource_legal_in-force ?f . }
  OPTIONAL { ?work cdm:resource_legal_date_end-of-validity ?e . }
  OPTIONAL { ?work cdm:resource_legal_date_entry-into-force ?ef . }
  OPTIONAL { ?x cdm:expression_belongs_to_work ?work ;
                cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/POL> ;
                cdm:expression_title ?t . }
} GROUP BY ?work LIMIT 5`.trim();
}

function statusObowiazywania(v) {
  if (v === "1" || v === "true") return "obowiazuje";
  if (v === "0" || v === "false") return "uchylony";
  return "nieznany";
}

/** Normalizuje wynik SPARQL ({"results":{"bindings":[...]}}) do SCHEMAT-ODPOWIEDZI-MCP. */
export function normalizujOdpowiedzEURLEX(rawBindings, celex) {
  if (!Array.isArray(rawBindings) || rawBindings.length === 0) {
    return { status: "NOT_FOUND", query_type: "akt_prawny_ue", source: "eur-lex",
      uwaga: "Brak dzieła o tym numerze CELEX w Cellar. Sprawdź format numeru." };
  }
  // CELEX jest identyfikatorem JEDNOZNACZNYM. Cellar potrafi jednak zwrócić dla jednego
  // CELEX kilka ?work: obok dzieła z tytułem PL także powiązany zasób bez tytułu (np. inna
  // manifestacja wyroku TSUE). Zwijamy do dzieł z tytułem — dopiero gdy kilka z nich NADAL ma
  // tytuł, jest to realna wieloznaczność (AMBIGUOUS). Wcześniej jeden bez tytułu psuł FOUND.
  const tytulowane = rawBindings.filter((b) => b.title?.value);
  const efektywne = tytulowane.length ? tytulowane : rawBindings;
  if (efektywne.length > 1) {
    return { status: "AMBIGUOUS", query_type: "akt_prawny_ue", source: "eur-lex",
      kandydaci: efektywne.map((b) => ({ work: b.work?.value, tytul: b.title?.value ?? null })) };
  }
  const b = efektywne[0];
  const pominiete = rawBindings.length - efektywne.length;
  let status = statusObowiazywania(b.inforce?.value);
  const koniec = b.end?.value && !b.end.value.startsWith("9999") ? b.end.value : null;
  // Zgł. 2026-12-25 (32026R2648: w życie 2026-12-23, stosowane od 2028-12-24): Cellar ma in-force = 0 także
  // dla aktu, który dopiero wchodzi w życie. Bez daty końca to nie jest akt uchylony — obsługa narzędzia
  // potwierdza jeszcze brak aktu uchylającego.
  const wejscia = [...new Set((b.wejscia?.value ?? "").split(",").map((x) => x.slice(0, 10)).filter((x) => /^\d{4}-\d{2}-\d{2}$/.test(x)))].sort();
  const dzisIso = new Date().toISOString().slice(0, 10);
  const doSprawdzenia = status === "uchylony" && !koniec && wejscia.length > 0;
  if (doSprawdzenia) status = wejscia[0] > dzisIso ? "jeszcze_nie_wszedl_w_zycie" : "wszedl_w_zycie_sprawdz_stosowanie";
  const wynik = {
    status: "FOUND",
    query_type: "akt_prawny_ue",
    source: "eur-lex",
    result: {
      identyfikator: `CELEX:${celex}`,
      tytul_lub_nazwa: b.title?.value ?? null,
      status_obowiazywania: status,
      data_publikacji_lub_wyroku: b.date?.value ?? null,
      koniec_obowiazywania: koniec,
      daty_wejscia_w_zycie_i_stosowania: wejscia,
      url_zrodlowy: `https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:${celex}`,
      // Treść aktu: eurlex_tekst (Cellar REST); strona eur-lex.europa.eu w kanale kodu daje HTTP 202 i 0 B.
      tekst_url_cellar: `${CELLAR_TEXT_URL}${celex}`,
      cellar_work: b.work?.value ?? null,
    },
    retrieved_at: new Date().toISOString(),
    confidence: "deterministic",
  };
  if (!b.title?.value) wynik.uwaga = "Brak tytułu w wersji polskiej w Cellar.";
  // „… (Tekst mający znaczenie dla EOG) - Deklaracja”: polski tytuł w Cellar obejmuje deklarację
  // opublikowaną razem z aktem (zgł. 2026-11-13, 561/2006) — to ten sam akt, nie osobne dzieło.
  if (/\s[-–]\s*(?:Deklaracj\w*|Oświadczeni\w*)\s*$/u.test(b.title?.value ?? "")) {
    wynik.result.tytul_aktu = b.title.value.replace(/\s[-–]\s*(?:Deklaracj\w*|Oświadczeni\w*)\s*$/u, "").trim();
    wynik.uwaga_tytul = "Tytuł w Cellar kończy się nazwą dołączonej do aktu deklaracji/oświadczenia; tytul_aktu = tytuł samego aktu.";
  }
  // Cellar potrafi trzymać dla aktu obowiązującego kilka dat końca (561/2006: 2014-02-28 i 9999-12-31,
  // zgł. 2026-11-13): bierzemy najpóźniejszą; data przeszła przy statusie „obowiązuje” jest sprzeczna.
  if (status === "obowiazuje" && koniec && koniec < new Date().toISOString().slice(0, 10)) {
    wynik.result.koniec_obowiazywania = null;
    wynik.uwaga_daty = `Cellar podaje datę końca ${koniec} sprzeczną ze statusem „obowiązuje” — pominięto; sprawdź w tekście skonsolidowanym.`;
  }
  if (doSprawdzenia) {
    wynik.uwaga = `⚠️ Cellar nie oznacza aktu jako obowiązującego i nie podaje daty końca. Daty wejścia w życie lub stosowania: ` +
      `${wejscia.join(", ")}. Zakres stosowania na dzień sprawy ustal z ostatniego artykułu aktu (eurlex_tekst); akt poprzedni może być nadal stosowany.`;
  }
  if (status === "uchylony") {
    wynik.uwaga = `⛔ Akt nie obowiązuje${koniec ? ` od dnia następnego po ${koniec}` : ""} ` +
      `(uchylony lub wygasły). Nie powołuj jako prawa obowiązującego.`;
  }
  if (pominiete > 0) {
    wynik.uwaga = `${wynik.uwaga ? wynik.uwaga + " " : ""}` +
      `Cellar zwrócił też ${pominiete} powiązany zasób bez tytułu PL dla tego CELEX — pominięto.`;
  }
  return wynik;
}

export async function zapytajSparql(query, ms = 40000) {
  const body = new URLSearchParams({ query });
  let ostatni;
  for (let proba = 1; proba <= 3; proba++) {
    try {
      const resp = await fetch(CELLAR_SPARQL_URL, { method: "POST", headers: { Accept: "application/sparql-results+json" }, body, signal: sygnal(ms) });
      if (!resp.ok) throw new Error(`CELLAR SPARQL zwrócił HTTP ${resp.status}`);
      return (await resp.json())?.results?.bindings ?? [];
    } catch (e) { ostatni = e; }
  }
  throw ostatni;
}

/** Suma wierszy z kilku odpowiedzi SPARQL, bez powtórzeń. */
export function sumaWierszy(odpowiedzi) {
  const m = new Map();
  for (const wiersze of odpowiedzi) for (const w of wiersze) {
    m.set(JSON.stringify(Object.keys(w).sort().map((k) => [k, w[k]?.value])), w);
  }
  return [...m.values()];
}

// Zmierzone 2026-12-25 (32014R0536): Cellar odpowiada na przemian z kopii o różnej świeżości — konsolidacja
// 2022-12-05 była w 5 z 10 odpowiedzi, w pozostałych „najnowszą” okazywała się starsza. Jedno pytanie nie
// wystarcza do ustalenia „najnowszej” ani „braku”: pytamy kilka razy równolegle i sumujemy wiersze.
const PYTANIA_O_SWIEZOSC = 5;
export async function zapytajSparqlZeWszystkichKopii(query, ms = 40000, ile = PYTANIA_O_SWIEZOSC) {
  const w = await Promise.allSettled(Array.from({ length: ile }, () => zapytajSparql(query, ms)));
  const ok = w.filter((x) => x.status === "fulfilled").map((x) => x.value);
  if (!ok.length) throw w[0].reason;
  return sumaWierszy(ok);
}

/** Najnowszy tekst skonsolidowany aktu (CELEX 0…-RRRRMMDD) albo null. */
export async function najnowszaKonsolidacja(celex, naDzien = null) {
  if (!celexPoprawny(celex) || !/^[13]/.test(celex)) return null;
  const rows = await zapytajSparqlZeWszystkichKopii(`PREFIX cdm: <http://publications.europa.eu/ontology/cdm#> PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT ?cx WHERE { ?w cdm:resource_legal_id_celex "${celex}"^^xsd:string . ?c cdm:act_consolidated_consolidates_resource_legal ?w ; cdm:resource_legal_id_celex ?cx . } ORDER BY DESC(?cx) LIMIT 50`);
  // Wersje z PRZYSZŁĄ datą „stan na” (CRR 02013R0575-20270101) stoją na liście obok obowiązującej:
  // bierzemy najnowszą z datą <= dziś (jamarpl21/prawo-pl-eli, eurlex api.md).
  const dzis = (naDzien ?? new Date().toISOString().slice(0, 10)).replace(/-/g, "");
  const cx = wybierzKonsolidacje(rows.map((r) => r.cx?.value).filter(Boolean), dzis, celex);
  const m = /-(\d{4})(\d{2})(\d{2})$/.exec(cx ?? "");
  return cx ? { celex: cx, data: m ? `${m[1]}-${m[2]}-${m[3]}` : null, tekst_url_cellar: `${CELLAR_TEXT_URL}${cx}` } : null;
}

// ── Akt uchylający i zmiany po konsolidacji (2026-12-03, porównanie z cyanheads/eur-lex-mcp-server) ──
// Predykaty CDM w kierunku naturalnym: ?uchylajacy cdm:resource_legal_repeals_resource_legal ?akt
// (i _implicitly_repeals_), ?zmieniajacy cdm:resource_legal_amends_resource_legal ?akt. Zmierzone
// 2026-12-03: 31995L0046 ← 32016R0679 (wprost); 32013R0575 ← 32025R1496, 32025R1215, 32026R1221.
/** Akty uchylające akt `celex`: [{ celex, sposob: "wprost" | "dorozumiane", od: RRRR-MM-DD | null }]. */
export async function aktyUchylajace(celex) {
  if (!CELEX_RE.test(celex)) return [];
  const rows = await zapytajSparqlZeWszystkichKopii(`PREFIX cdm: <http://publications.europa.eu/ontology/cdm#> PREFIX xsd: <http://www.w3.org/2001/XMLSchema#> PREFIX owl: <http://www.w3.org/2002/07/owl#> PREFIX ann: <http://publications.europa.eu/ontology/annotation#>
SELECT DISTINCT ?cx ?typ ?od WHERE { ?w cdm:resource_legal_id_celex "${celex}"^^xsd:string .
{ ?r cdm:resource_legal_repeals_resource_legal ?w . BIND("wprost" AS ?typ)
  OPTIONAL { ?x owl:annotatedSource ?r ; owl:annotatedTarget ?w ; owl:annotatedProperty cdm:resource_legal_repeals_resource_legal ; ann:start_of_validity ?od . } } UNION
{ ?r cdm:resource_legal_implicitly_repeals_resource_legal ?w . BIND("dorozumiane" AS ?typ) }
?r cdm:resource_legal_id_celex ?cx . } LIMIT 50`);
  return zwinUchylenia(rows);
}

/** Jeden wiersz na akt i sposób uchylenia, z najwcześniejszą datą skutku. */
export function zwinUchylenia(rows) {
  const po = new Map();
  for (const r of rows) {
    if (!r.cx?.value) continue;
    const k = `${r.cx.value}|${r.typ?.value}`, od = /^\d{4}-\d{2}-\d{2}/.exec(r.od?.value ?? "")?.[0] ?? null;
    const byl = po.get(k);
    if (!byl) po.set(k, { celex: r.cx.value, sposob: r.typ?.value, od });
    else if (od && (!byl.od || od < byl.od)) byl.od = od;
  }
  return [...po.values()];
}

/** Uchylenie wprost, którego Cellar nie przeniósł do statusu aktu (2008/48/WE: „in-force” = 1 i koniec
 * 9999-12-31 także po 2026-11-20, od kiedy uchyla ją 2023/2225; pomiar 2026-12-25 na 177 aktach w mocy
 * wymienionych w skillach: 9 z uchyleniem wprost, w tym 5 z datą przyszłą). Konsolidacja późniejsza niż data uchylenia dowodzi,
 * że akt żyje, a uchylenie było częściowe (2658/87). Data z Cellar bywa błędna (2005/60/WE: 2015 zamiast
 * 2017), dlatego wynik odsyła do przepisu uchylającego i nie orzeka o utracie mocy. */
export function uchylenieMimoStatusu(uchylenia, dzien, dataKonsolidacji = null) {
  const wprost = (uchylenia ?? []).filter((u) => u.sposob === "wprost" && !(u.od && dataKonsolidacji && dataKonsolidacji > u.od));
  if (!wprost.length) return null;
  const opis = (l) => l.map((u) => `${u.celex}${u.od ? ` od ${u.od}` : " (bez daty)"}`).join(", ");
  const juz = wprost.filter((u) => !u.od || u.od <= dzien);
  if (juz.length) return { stan: "uchylony_sprawdz_zakres", uwaga: `⛔ Cellar oznacza akt jako obowiązujący, ale podaje jego uchylenie: ${opis(juz)}. ` +
    "Przeczytaj w tym akcie artykuł o uchyleniu i przepisy przejściowe (eurlex_tekst): ustal datę, zakres i czy stary akt stosuje się jeszcze do tej sprawy. Do tego czasu nie powołuj go jako prawa obowiązującego." };
  return { stan: null, uwaga: `Uchylenie w przyszłości: ${opis(wprost)} — przy terminach i umowach po tej dacie sprawdź nowy akt.` };
}

/** Akty zmieniające `celex` przyjęte albo wchodzące w życie po `dataIso` (RRRR-MM-DD):
 * [{ celex, data, wejscie_w_zycie }]. Zmierzone 2026-12-03: CRR, konsolidacja 2026-06-26, a 32026R1221
 * (przyjęte 2026-06-04) wchodzi w życie 2027-01-01 — przyjęte przed konsolidacją, a jej nieobjęte. */
export async function zmianyPoDacie(celex, dataIso) {
  if (!celexPoprawny(celex) || !/^\d{4}-\d{2}-\d{2}$/.test(dataIso ?? "")) return [];
  const rows = await zapytajSparqlZeWszystkichKopii(`PREFIX cdm: <http://publications.europa.eu/ontology/cdm#> PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT ?cx (STR(?d) AS ?data) (MIN(STR(?f)) AS ?pierwsze) (MAX(STR(?f)) AS ?wejscie) WHERE { ?w cdm:resource_legal_id_celex "${celex}"^^xsd:string .
?a cdm:resource_legal_amends_resource_legal ?w ; cdm:resource_legal_id_celex ?cx ; cdm:work_date_document ?d .
OPTIONAL { ?a cdm:resource_legal_date_entry-into-force ?f . } }
GROUP BY ?cx ?d HAVING (STR(?d) > "${dataIso}" || MAX(STR(?f)) > "${dataIso}") ORDER BY ?d LIMIT 50`);
  // Kopie Cellar różnią się datami tego samego aktu — zostaje wiersz z najdalszą datą.
  const jeden = new Map();
  for (const r of rows) {
    const k = r.cx?.value, byl = jeden.get(k);
    if (!byl || (r.wejscie?.value ?? "") > (byl.wejscie?.value ?? "")) jeden.set(k, r);
  }
  return [...jeden.values()].map((r) => {
    const ostatnia = r.wejscie?.value?.slice(0, 10) || null, pierwsza = r.pierwsze?.value?.slice(0, 10) || ostatnia;
    return { celex: r.cx?.value, data: r.data?.value?.slice(0, 10) ?? null, wejscie_w_zycie: pierwsza,
      ...(ostatnia && ostatnia !== pierwsza ? { stosowanie_etapami_do: ostatnia } : {}) };
  }).filter((x) => x.celex);
}

/** Przy brzmieniu na dzień liczą się tylko zmiany, które weszły w życie (albo, bez daty, zostały przyjęte) najpóźniej tego dnia. */
export function zmianyDoDnia(zmiany, naDzien) {
  return naDzien ? zmiany.filter((z) => (z.wejscie_w_zycie ?? z.data ?? "") <= naDzien) : zmiany;
}

/** Pola o konsolidacji do wyniku: najnowsza, czy ją sprawdzono, zmiany ogłoszone po jej dacie. */
export async function stanKonsolidacji(celex, naDzien = null) {
  let konsolidacja;
  try { konsolidacja = await najnowszaKonsolidacja(celex, naDzien); }
  catch (e) {
    return { konsolidacja: null, pola: { konsolidacja_najnowsza: null, konsolidacja_sprawdzenie: "niedostepne",
      uwaga_konsolidacja: `Nie udało się sprawdzić konsolidacji w Cellar (${String(e?.message ?? e)}) — brak konsolidacji w wyniku NIE znaczy, że jej nie ma.` } };
  }
  const pola = { konsolidacja_najnowsza: konsolidacja, konsolidacja_sprawdzenie: "ok" };
  if (konsolidacja?.data) {
    try {
      const zmiany = zmianyDoDnia(await zmianyPoDacie(celex, konsolidacja.data), naDzien);
      pola.zmiany_po_konsolidacji = zmiany;
      if (zmiany.length) {
        pola.uwaga_konsolidacja = `⚠️ ${zmiany.length} akt(ów) zmieniających przyjętych albo wchodzących w życie po konsolidacji z ${konsolidacja.data} ` +
          `(${zmiany.map((z) => `${z.celex}${z.wejscie_w_zycie ? `, w życie ${z.wejscie_w_zycie}${z.stosowanie_etapami_do ? `, stosowanie etapami do ${z.stosowanie_etapami_do} — daty dla poszczególnych przepisów w jego ostatnim artykule` : ""}` : ""}`).join("; ")}) — tekst skonsolidowany ich nie obejmuje; ` +
          "brzmienie na dzień sprawy ustal z aktów zmieniających (eurlex_tekst z ich CELEX).";
      }
    } catch (e) {
      pola.zmiany_po_konsolidacji = null;
      pola.uwaga_konsolidacja = `Nie sprawdzono zmian po konsolidacji z ${konsolidacja.data} (${String(e?.message ?? e)}).`;
    }
  }
  return { konsolidacja, pola };
}

/** Ostrzeżenie o mocy aktu do odczytu tekstu: tekst uchylonego aktu nie może wyjść bez niego.
 * Zwraca funkcję daty konsolidacji (ustalanej równolegle) → uwaga albo null. */
async function stanMocy(celex, dzien) {
  try {
    const [meta, uchylenia] = await Promise.all([pobierzZCellar(celex), aktyUchylajace(celex)]);
    const w = normalizujOdpowiedzEURLEX(meta, celex), r = w.result;
    if (r?.status_obowiazywania === "uchylony") {
      const koniec = r.koniec_obowiazywania;
      return () => koniec && dzien <= koniec ? null : w.uwaga;
    }
    return (konsolidacja) => r?.status_obowiazywania === "obowiazuje" ? uchylenieMimoStatusu(uchylenia, dzien, konsolidacja)?.uwaga ?? null : w.uwaga ?? null;
  } catch (e) {
    return () => `Nie sprawdzono, czy akt obowiązuje (${String(e?.message ?? e)}) — sprawdź w eurlex_lookup.`;
  }
}

async function pobierzZCellar(celex) {
  const zapytanie = budujZapytanieSparql(celex);
  const wiersze = await zapytajSparql(zapytanie);
  // Pusta odpowiedź jednej kopii Cellar nie znaczy „nie ma aktu” (akt świeżo ogłoszony).
  return wiersze.length ? wiersze : zapytajSparqlZeWszystkichKopii(zapytanie);
}

server.registerTool(
  "eurlex_lookup",
  {
    title: "Akt prawa UE w Cellar po numerze CELEX — metadane i status obowiązywania",
    description:
      "Tytuł (PL), data, status obowiązywania i data końca obowiązywania aktu UE z Cellar " +
      "(SPARQL) po numerze CELEX, np. 32016R0679 (RODO). FOUND/NOT_FOUND/AMBIGUOUS/ERROR. " +
      "Podaje też najnowszą konsolidację (CELEX 0…-RRRRMMDD). Treść artykułu: eurlex_tekst.",
    inputSchema: {
      celex: z.string().max(60).refine((c) => celexPoprawny(c) || !!celexTraktatu(c), "CELEX albo nazwa traktatu")
        .describe("Numer CELEX, np. '32016R0679' (RODO), albo traktat: 'TFUE', 'TUE', 'Karta praw podstawowych'"),
    },
  },
  async ({ celex }) => {
    celex = celexTraktatu(celex)?.celex ?? celex;
    let wynik;
    try {
      wynik = normalizujOdpowiedzEURLEX(await pobierzZCellar(celex), celex);
      if (wynik.status === "FOUND") {
        Object.assign(wynik.result, (await stanKonsolidacji(celex)).pola);
        const wMocy = wynik.result.status_obowiazywania === "obowiazuje" && /^3/.test(celex);
        const niepewny = /^(jeszcze_nie_wszedl|wszedl_w_zycie_sprawdz)/.test(wynik.result.status_obowiazywania);
        if (niepewny || wMocy || wynik.result.status_obowiazywania === "uchylony") {
          try {
            const przez = await aktyUchylajace(celex);
            const mimo = wMocy ? uchylenieMimoStatusu(przez, new Date().toISOString().slice(0, 10), wynik.result.konsolidacja_najnowsza?.data) : null;
            if (mimo) {
              wynik.uwaga = [wynik.uwaga, mimo.uwaga].filter(Boolean).join(" ");
              if (mimo.stan) { wynik.result.status_obowiazywania = mimo.stan; wynik.confidence = "partial"; }
            }
            if (!wMocy || mimo) wynik.result.uchylony_przez = przez;
            if (niepewny && przez.length) {
              wynik.result.status_obowiazywania = "uchylony";
              wynik.uwaga = "⛔ Akt nie obowiązuje (uchylony lub wygasły). Nie powołuj jako prawa obowiązującego.";
            }
            if (!wMocy && przez.length) wynik.uwaga += ` Uchylony przez: ${przez.map((x) => `${x.celex}${x.sposob === "dorozumiane" ? " (dorozumianie)" : ""}`).join(", ")} — sprawdź, czy ten akt reguluje sprawę.`;
          } catch (e) {
            wynik.result.uchylony_przez = null;
            wynik.uwaga = `${wynik.uwaga ?? ""} Nie ustalono aktu uchylającego (${String(e?.message ?? e)}).`.trim();
          }
        }
      }
    } catch (err) {
      wynik = { status: "ERROR", query_type: "akt_prawny_ue", source: "eur-lex",
        detail: String(err?.message ?? err), retrieved_at: new Date().toISOString() };
    }
    return { content: [{ type: "text", text: JSON.stringify(wynik, null, 2) }] };
  }
);

// ── eurlex_tsue (AUDYT-2026-09-27q; luka F-212 wobec mcp-eu-sparql `search_cjeu*`) ─────────────────
// Zmierzone 27q: (1) ECLI jako literał BEZ typu → 0 wyników, z ^^xsd:string → trafienie (ta sama pułapka co
// CELEX); konkurencja omija ją porównaniem tekstowym FILTER (wolniej). (2) SYGNATURA SPRAWY — tak powołują
// prawnicy („C-131/12”) — nie jest wyszukiwaniem u konkurencji; tu przeliczana deterministycznie na CELEX:
// sektor 6 + rok + rodzaj + numer (C-131/12 → 62012CJ0131 wyrok, 62012CC0131 opinia RG; 380 ms).
// (3) fraza w polskim tytule: „93/13”, wyroki od 2019 → 1,3 s.
const RODZAJE = { J: "wyrok", O: "postanowienie", C: "opinia rzecznika generalnego", V: "opinia Trybunału", P: "stanowisko rzecznika generalnego" };
const SYG_RE = /^\s*(?:([CTF])\s*[-–]\s*)?(\d{1,4})\s*\/\s*(\d{2}|\d{4})\s*(P)?\s*$/i;

/** „C-131/12” → kandydaci CELEX (wyrok, postanowienie, opinia RG…). null, gdy format nie pasuje. */
export function sygnaturaNaCelex(syg) {
  const m = String(syg).match(SYG_RE);
  if (!m) return null;
  const sad = (m[1] ?? "C").toUpperCase();
  let rok = Number(m[3]); if (rok < 100) rok += rok >= 50 ? 1900 : 2000;
  const nr = String(m[2]).padStart(4, "0");
  const litery = sad === "C" ? ["J", "O", "C", "V", "P"] : ["J", "O"];
  return litery.map((l) => `6${rok}${sad}${l}${nr}`);
}

// Tytuł PL w Cellar: „opis#strony#przedmiot…” (liczba części zmienna — zmierzone 27q).
const tytulPl = (t) => { const [opis, strony, ...reszta] = String(t ?? "").split("#").map((x) => x.trim()); return { opis: opis || null, strony: strony || null, przedmiot: reszta.filter(Boolean).join(" ") || null }; };
/** 62012CJ0131 → „C-131/12”; orzeczenia sprzed 1989 (bez sądu pierwszej instancji) też z literą C. */
export function celexNaSygnature(c) {
  const m = String(c).match(/^6(\d{4})([CTF])[A-Z](\d{4})$/);
  return m ? `${m[2]}-${Number(m[3])}/${m[1].slice(2)}` : null;
}

export function normalizujTsue(bindings, zapytanie) {
  const baza = { query_type: "orzeczenie_tsue", source: "eur-lex" };
  const po = new Map();
  for (const b of bindings) {
    const c = b.celex?.value; if (!c || po.has(c)) continue;
    const t = tytulPl(b.title?.value);
    po.set(c, { identyfikator: celexNaSygnature(c) ?? c, celex: c, ecli: b.ecli?.value ?? null,
      rodzaj: RODZAJE[c.charAt(6)] ?? c.slice(5, 7), data_publikacji_lub_wyroku: b.date?.value ?? null,
      tytul_lub_nazwa: t.opis, strony: t.strony, przedmiot: t.przedmiot,
      url_zrodlowy: `https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:${c}` });
  }
  const lista = [...po.values()].sort((a, b) => String(b.data_publikacji_lub_wyroku).localeCompare(String(a.data_publikacji_lub_wyroku)));
  // Zapytanie to obiekt parametrów: w komunikacie jego wartości, nie „[object Object]” (test konektorów 01.11.2026).
  const opis = typeof zapytanie === "object" && zapytanie ? ["sygnatura", "ecli", "celex", "fraza"].map((k) => zapytanie[k]).filter(Boolean).join(", ") || "podane kryteria" : String(zapytanie);
  if (!lista.length) return { status: "NOT_FOUND", ...baza, uwaga: `Brak orzeczeń TSUE dla: ${opis}.` };
  if (zapytanie.tryb === "fraza") return { status: lista.length > 1 ? "AMBIGUOUS" : "FOUND", ...baza, liczba_trafien: lista.length, kandydaci: lista.map((k) => ({ ...k, rola: "KANDYDAT" })) };
  const glowny = lista.find((k) => k.celex.charAt(6) === "J") ?? lista[0];
  return { status: "FOUND", ...baza, result: glowny, powiazane: lista.filter((k) => k !== glowny),
    retrieved_at: new Date().toISOString(), confidence: "deterministic" };
}

const TYT = `OPTIONAL { ?x cdm:expression_belongs_to_work ?w ; cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/POL> ; cdm:expression_title ?title . }`;
export function zapytanieTsue({ sygnatura, ecli, celex, fraza, dataOd, limit }) {
  const P = "PREFIX cdm: <http://publications.europa.eu/ontology/cdm#> PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>\n";
  const pola = "SELECT ?celex ?ecli ?date ?title WHERE {";
  const reszta = `OPTIONAL { ?w cdm:case-law_ecli ?ecli } OPTIONAL { ?w cdm:work_date_document ?date } ${TYT} }`;
  if (sygnatura || celex) {
    const lista = celex ? [celex] : sygnaturaNaCelex(sygnatura);
    if (!lista) throw new Error(`Nierozpoznany format sygnatury: ${sygnatura} (oczekiwane np. C-131/12, T-604/18, 131/85)`);
    for (const c of lista) if (!/^6\d{4}[A-Z]{2}\d{4}$/.test(c)) throw new Error(`Niepoprawny CELEX orzeczenia: ${c}`);
    return P + pola + ` VALUES ?celex { ${lista.map((c) => `"${c}"^^xsd:string`).join(" ")} } ?w cdm:resource_legal_id_celex ?celex . ` + reszta;
  }
  if (ecli) {
    if (!/^ECLI:EU:[CTF]:\d{4}:\d{1,6}$/i.test(ecli)) throw new Error(`Niepoprawny ECLI: ${ecli}`);
    return P + pola + ` ?w cdm:case-law_ecli "${ecli.toUpperCase()}"^^xsd:string ; cdm:resource_legal_id_celex ?celex . BIND("${ecli.toUpperCase()}" AS ?ecli) OPTIONAL { ?w cdm:work_date_document ?date } ${TYT} }`;
  }
  const f = String(fraza).toLowerCase().replace(/["\\]/g, "");
  return P + `SELECT DISTINCT ?celex ?ecli ?date ?title WHERE { ?w cdm:work_has_resource-type <http://publications.europa.eu/resource/authority/resource-type/JUDG> ; cdm:resource_legal_id_celex ?celex ; cdm:work_date_document ?date . FILTER(?date >= "${dataOd ?? "2015-01-01"}"^^xsd:date) ?x cdm:expression_belongs_to_work ?w ; cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/POL> ; cdm:expression_title ?title . FILTER(CONTAINS(LCASE(STR(?title)), "${f}")) OPTIONAL { ?w cdm:case-law_ecli ?ecli } } ORDER BY DESC(?date) LIMIT ${Math.min(limit ?? 20, 50) * 2}`;
}

server.registerTool("eurlex_tsue", {
  title: "Orzecznictwo TSUE — po sygnaturze sprawy, ECLI, CELEX albo frazie",
  description: "Sygnatura („C-131/12”, „T-604/18”) przeliczana na CELEX; ECLI; CELEX (6…); fraza w polskim tytule " +
    "(wyroki od `dataOd`, domyślnie 2015). Wynik: wyrok jako result, opinia RG/postanowienia jako powiązane.",
  inputSchema: {
    sygnatura: z.string().max(20).optional(), ecli: z.string().max(40).optional(),
    celex: z.string().regex(/^6\d{4}[A-Z]{2}\d{4}$/).optional(), fraza: z.string().min(3).max(80).optional(),
    dataOd: z.string().regex(/^\d{4}-\d{2}-\d{2}$/).optional(), limit: z.number().int().min(1).max(50).optional(),
  },
}, async (a) => {
  const baza = { query_type: "orzeczenie_tsue", source: "eur-lex" };
  try {
    if (!a.sygnatura && !a.ecli && !a.celex && !a.fraza) throw new Error("Podaj sygnatura, ecli, celex albo fraza.");
    const zapytanie = zapytanieTsue(a);
    let wiersze = await zapytajSparql(zapytanie, 60000);
    if (!wiersze.length) wiersze = await zapytajSparqlZeWszystkichKopii(zapytanie, 60000);
    const w = normalizujTsue(wiersze, { ...a, tryb: a.fraza && !a.sygnatura && !a.ecli && !a.celex ? "fraza" : "id" });
    if (w.kandydaci) w.kandydaci = w.kandydaci.slice(0, a.limit ?? 20);
    return { content: [{ type: "text", text: JSON.stringify(w, null, 2) }] };
  } catch (e) {
    return { content: [{ type: "text", text: JSON.stringify({ status: "ERROR", ...baza, detail: String(e?.message ?? e), retrieved_at: new Date().toISOString() }, null, 2) }] };
  }
});

// ── eurlex_tekst (zgł. 2026-11-13: router wymaga brzmienia artykułu, eurlex_lookup daje tylko metrykę) ──
// Cellar REST: Accept application/xhtml+xml + Accept-Language pol (kanał z DOSTEP-MASZYNOWY-API §3,
// ten sam co w aplikacji: eu-law-verifier). Artykuł: element id="art_N" albo od tytułu „Artykuł N”
// do następnego artykułu lub załącznika.
const ARTYKUL_TYTUL = /<p\b[^>]*class="(?:title-article-norm|ti-art|oj-ti-art)"[^>]*>\s*Artykuł\s+(\d+[a-z]*)\s*<\/p>/giu;
export function czytelny(html) {
  return String(html)
    .replace(/<sup\b[^>]*>([\s\S]*?)<\/sup>/giu, "^$1")
    .replace(/<script\b[\s\S]*?<\/script>|<style\b[\s\S]*?<\/style>/giu, " ")
    .replace(/<\s*(?:br\b[^>]*|\/?(?:p|div|li|tr|td|th|h[1-6]|table)\b[^>]*)>/giu, "\n")
    .replace(/<[^>]+>/gu, " ")
    .replace(/&nbsp;|&#160;/gu, " ").replace(/&amp;/gu, "&").replace(/&lt;/gu, "<").replace(/&gt;/gu, ">").replace(/&quot;/gu, '"')
    .normalize("NFKC").replace(/[ \t\f\v]+/gu, " ").replace(/ *\n */gu, "\n").replace(/\n{2,}/gu, "\n").trim();
}
// ── Orzeczenia TSUE i opinie RG po numerowanych punktach (wzór Leksio read_document_text paragraphs; 2026-12-09).
// Cellar oznacza punkt kotwicą <p class="count" id="pointN">. Numery są urzędowe: wybór „48-60” daje punkty 48–60
// wyroku, nie wiersze. Bez kotwic nie zgadujemy numeracji: punkty_lacznie = 0 i ostrzeżenie.
export const ORZECZENIE_UE_RE = /^6\d{4}[A-Z]{2}\d{4}/u;
const PUNKT_RE = /<p\b[^>]*\bid="point(\d+)"[^>]*>[\s\S]*?<\/p>/giu;
const NAGLOWEK_RE = /<p\b[^>]*class="title-grseq-\d+"[^>]*>([\s\S]*?)<\/p>/giu;
const RZYMSKI_NAGLOWEK = /^(?:[IVXLC]+|[A-Z]|\d+)\s*[–-]\s+\S/u;

/** Kawałek po kotwicy punktu (wnętrze tabeli punktu) → { tresc, naglowki }: tekst poza tabelą to nagłówek sekcji. */
function rozdzielKawalek(kawalek) {
  let glebokosc = 1, od = 0, tresc = "";
  const poza = [];
  for (const t of kawalek.matchAll(/<\/?table\b[^>]*>/giu)) {
    const zamkniecie = t[0][1] === "/";
    if (glebokosc === 0 && !zamkniecie) { poza.push(kawalek.slice(od, t.index)); od = t.index; }
    glebokosc += zamkniecie ? -1 : 1;
    if (glebokosc === 0) { tresc += kawalek.slice(od, t.index + t[0].length); od = t.index + t[0].length; }
  }
  if (glebokosc === 0) poza.push(kawalek.slice(od)); else tresc += kawalek.slice(od);
  const naglowki = poza.flatMap((h) => [...h.matchAll(/<p\b[^>]*>([\s\S]*?)<\/p>/giu)].map((m) => tekstPunktu(m[1]))).filter(Boolean);
  return { tresc, naglowki };
}
const SENTENCJA_RE = /(?:orzeka|postanawia)\s*,?\s*co\s+następuje\s*:?/iu;
const tekstPunktu = (html) => czytelny(String(html)
  .replace(/<span\b[^>]*class="note"[^>]*>\s*<a\b[^>]*>\s*([^<]*?)\s*<\/a>\s*<\/span>/giu, "[przyp. $1]"))
  .replace(/\s*\n\s*/gu, " ").trim();

/** Wyrok/postanowienie/opinia z Cellar → { naglowek, punkty: [{nr, tekst}], naglowki: [{przed_punktem, tekst}], sentencja, przypisy }. */
export function punktyOrzeczeniaUe(html) {
  let tresc = String(html);
  const iPrzypisy = tresc.search(/<hr\b[^>]*class="note"/iu);
  const przypisy = iPrzypisy >= 0 ? tekstPunktu(tresc.slice(iPrzypisy)) : null;
  if (iPrzypisy >= 0) tresc = tresc.slice(0, iPrzypisy);
  const iPodpisy = tresc.search(/<div\b[^>]*class="signaturecase"/iu);
  if (iPodpisy >= 0) tresc = tresc.slice(0, iPodpisy);
  const kotwice = [...tresc.matchAll(PUNKT_RE)];
  if (!kotwice.length) return { naglowek: tekstPunktu(tresc).slice(0, 3000), punkty: [], naglowki: [], sentencja: null, przypisy };
  const punkty = [], naglowki = [];
  let sentencja = null;
  kotwice.forEach((k, i) => {
    let kawalek = tresc.slice(k.index + k[0].length, kotwice[i + 1]?.index ?? tresc.length);
    if (i === kotwice.length - 1) {
      // Akapit z formułą „orzeka, co następuje” zaczyna sentencję; jego <p> otwiera granicę.
      const m = SENTENCJA_RE.exec(kawalek);
      if (m) {
        // Sąd UE: „Z powyższych względów SĄD (…)” w osobnym akapicie przed „orzeka, co następuje”.
        const wstep = kawalek.lastIndexOf("Z powyższych względów", m.index);
        const p = kawalek.lastIndexOf("<p", wstep >= 0 && m.index - wstep < 600 ? wstep : m.index);
        sentencja = czytelny(kawalek.slice(p >= 0 ? p : m.index)) || null;
        kawalek = kawalek.slice(0, p >= 0 ? p : m.index);
      }
    }
    const nr = Number(k[1]), r = rozdzielKawalek(kawalek);
    for (const tekst of r.naglowki) naglowki.push({ przed_punktem: nr + 1, tekst });
    punkty.push({ nr, tekst: tekstPunktu(r.tresc) });
  });
  // Ostatni nagłówek przed pierwszym punktem tytułuje jego sekcję; wcześniejsze należą do metryki (naglowek).
  const przed = tresc.slice(0, kotwice[0].index);
  const pierwszy = [...przed.matchAll(/<p\b[^>]*>([\s\S]*?)<\/p>/giu)].map((m) => ({ m, t: tekstPunktu(m[1]) })).at(-1);
  if (pierwszy && (/title-grseq/.test(pierwszy.m[0]) || RZYMSKI_NAGLOWEK.test(pierwszy.t))) naglowki.unshift({ przed_punktem: Number(kotwice[0][1]), tekst: pierwszy.t });
  return { naglowek: czytelny(przed).slice(0, 3000), punkty, naglowki: naglowki.filter((n) => n.tekst), sentencja, przypisy };
}

/** Wybór punktów: { punkty: "48-60,84", szukaj, tryb, otoczenie } po numerach urzędowych. */
export function wybierzPunkty(punkty, { punkty: zakres, szukaj = [], tryb = "exact", otoczenie = 1, max = WYBOR_MAX } = {}) {
  const numery = punkty.map((p) => p.nr), poNr = new Map(punkty.map((p, i) => [p.nr, i]));
  const wybrane = new Set();
  let blad = null, brakujace = [];
  if (zakres) {
    const nr = zakresyAkapitow(zakres, Math.max(0, ...numery));
    if (!nr) blad = `Błędny zapis punktów: ${zakres} (np. 48-60,84)`;
    else for (const n of nr) (poNr.has(n) ? wybrane.add(poNr.get(n)) : brakujace.push(n));
  }
  const frazy = szukaj.map((fraza) => {
    const idx = [];
    let dopasowanie = null;
    punkty.forEach((p, i) => { if (p.tekst.toLowerCase().includes(fraza.toLowerCase())) idx.push(i); });
    if (idx.length) dopasowanie = "exact";
    else if (tryb === "normalized") {
      const f = normalizuj(fraza);
      punkty.forEach((p, i) => { if (normalizuj(p.tekst).includes(f)) idx.push(i); });
      if (idx.length) dopasowanie = "normalized";
    }
    for (const i of idx) for (let k = i - otoczenie; k <= i + otoczenie; k++) if (k >= 0 && k < punkty.length) wybrane.add(k);
    return { fraza, punkty: idx.map((i) => punkty[i].nr), dopasowanie };
  });
  const wyjatki = [];
  let dlugosc = 0, ma_wiecej = false;
  for (const i of [...wybrane].sort((a, b) => a - b)) {
    const p = punkty[i];
    if (dlugosc + p.tekst.length > max) { ma_wiecej = true; break; }
    dlugosc += p.tekst.length;
    const ost = wyjatki.at(-1), linia = `${p.nr}. ${p.tekst}`;
    // Ciągłość według numerów urzędowych: brak punktu pośrodku to luka, nie sąsiedztwo.
    if (ost && ost.do === p.nr - 1) { ost.do = p.nr; ost.tekst += "\n" + linia; }
    else wyjatki.push({ od: p.nr, do: p.nr, luka_przed: p.nr > numery[0] && (!ost || ost.do < p.nr - 1), tekst: linia });
  }
  // Punkty są numerowane od 1 bez przerw; luka w numeracji oznacza niepełny tekst źródła.
  const luki_numeracji = numery.filter((n, i) => i > 0 && n !== numery[i - 1] + 1);
  return { punktow_lacznie: punkty.length, ostatni_punkt: numery.at(-1) ?? null, ...(blad ? { blad } : {}), ...(brakujace.length ? { brak_punktow: brakujace.slice(0, 50) } : {}),
    ...(luki_numeracji.length ? { numeracja_z_lukami: true } : {}), ...(szukaj.length ? { frazy } : {}), wyjatki, ma_wiecej };
}

export const UWAGA_TSUE = "Wybór punktów nie jest streszczeniem: nie łącz cytatu przez lukę (luka_przed), sprawdź frazy bez trafień, ma_wiecej i sentencję. " +
  "Punkty o pytaniach prejudycjalnych, stanie faktycznym i argumentach stron lub rządów nie są stanowiskiem TSUE; stanowisko Trybunału to jego rozważania i sentencja. " +
  "Opinia rzecznika generalnego nie wiąże i nie jest orzeczeniem.";

export function artykulUe(html, artykul) {
  const nr = String(artykul).toLowerCase().replace(/^art\.?\s*/u, "").match(/^\d+[a-z]*/u)?.[0];
  if (!nr) return null;
  const start = html.search(new RegExp(`<div\\b[^>]*\\bid="art_${nr}"`, "u"));
  if (start >= 0) {
    let depth = 0; const tags = /<\/?div\b[^>]*>/giu; tags.lastIndex = start;
    for (let t = tags.exec(html); t; t = tags.exec(html)) {
      depth += t[0].startsWith("</") ? -1 : 1;
      if (depth === 0) return czytelny(html.slice(start, t.index + t[0].length));
    }
  }
  const tytuly = [...html.matchAll(ARTYKUL_TYTUL)];
  const i = tytuly.findIndex((m) => m[1].toLowerCase() === nr);
  if (i < 0) return null;
  const od = tytuly[i].index, doK = tytuly[i + 1]?.index ?? html.length;
  const zal = html.slice(od, doK).search(/<p\b[^>]*class="(?:title-annex-1|doc-ti|oj-doc-ti)"/u);
  return czytelny(html.slice(od, zal > 0 ? od + zal : doK));
}
export function artykulyUe(html) {
  const ids = [...html.matchAll(/<div\b[^>]*class="eli-subdivision"[^>]*\bid="art_(\d+[a-z]*)"/gu)].map((m) => m[1]);
  return ids.length ? ids : [...html.matchAll(ARTYKUL_TYTUL)].map((m) => m[1]);
}
async function pobierzTekstCellar(celex) {
  const url = `${CELLAR_TEXT_URL}${encodeURIComponent(celex)}`;
  let ostatni;
  for (let proba = 1; proba <= 3; proba++) {
    try {
      // Cellar odpowiada 303 z „Location: http://…” także na https — każdy skok podnosimy do HTTPS.
      // Starsze akty (31995L0046) mają tylko manifestację html: samo xhtml daje 404.
      let r, adres = url;
      for (let skok = 0; skok < 6; skok++) {
        r = await fetch(adres.replace(/^http:\/\//, "https://"), { headers: { Accept: "application/xhtml+xml, text/html;q=0.9", "Accept-Language": "pol" }, redirect: "manual", signal: sygnal(60000) });
        const loc = r.headers.get("location");
        if (r.status < 300 || r.status >= 400 || !loc) break;
        adres = new URL(loc, adres).toString();
      }
      if (r.status >= 500 && proba < 3) { ostatni = new Error(`Cellar HTTP ${r.status} (${(await r.text()).slice(0, 120)})`); await new Promise((ok) => setTimeout(ok, 1500 * proba)); continue; }
      if (!r.ok) throw Object.assign(new Error(`Cellar HTTP ${r.status}`), { http: r.status });
      return { url, html: await r.text() };
    } catch (e) { ostatni = e.http ? e : new Error(opisBleduSieci(e, "publications.europa.eu"), { cause: e }); if (e.http) break; }
  }
  throw ostatni;
}
server.registerTool("eurlex_tekst", {
  title: "Treść aktu UE z Cellar — cały tekst porcjami albo jeden artykuł",
  description: "Brzmienie aktu UE po CELEX (także konsolidacji 0…-RRRRMMDD) z Cellar REST. Z `artykul` (np. \"10\") — tekst artykułu; " +
    "bez — porcja tekstu (offset) i lista artykułów. Domyślnie najnowsza konsolidacja, gdy istnieje (pole wersja). " +
    "Orzeczenie lub opinia TSUE (CELEX 6…, np. 62012CJ0131 z eurlex_tsue): spis sekcji z numerami punktów, sentencja, a z `punkty` (\"48-60,84-92\") " +
    "albo `szukaj` — wybrane punkty urzędowej numeracji z lukami (luka_przed). FOUND/NOT_FOUND/ERROR.",
  inputSchema: {
    celex: z.string().max(60).refine((c) => celexPoprawny(c) || !!celexTraktatu(c), "CELEX albo nazwa traktatu (TFUE, TUE, Karta praw podstawowych)")
      .describe("CELEX aktu, np. 32006R0561, konsolidacji 02006R0561-20241231, albo traktat: 'TFUE', 'TUE', 'Karta praw podstawowych'"),
    na_dzien: z.string().regex(/^\d{4}-\d{2}-\d{2}$/).optional().describe("RRRR-MM-DD: konsolidacja obowiązująca w tym dniu (ostatnia z datą stanu na nie późniejszą)"),
    artykul: z.string().max(20).optional().describe("Numer artykułu, np. \"10\" albo \"6a\""),
    wersja: z.enum(["najnowsza", "pierwotna"]).optional().describe("najnowsza (domyślnie) = ostatnia konsolidacja; pierwotna = tekst z Dz.Urz."),
    offset: z.number().int().min(0).optional(),
    punkty: z.string().max(200).optional().describe("Tylko orzeczenia/opinie TSUE (CELEX 6…): numery punktów, np. '48-60,84-92'"),
    szukaj: z.array(z.string().min(2).max(200)).max(8).optional().describe("Tylko orzeczenia/opinie TSUE: dosłowne frazy; zwraca punkty z trafieniem i sąsiednie"),
    tryb: z.enum(["exact", "normalized"]).optional().describe("normalized pomija odstępy, cudzysłowy, łączniki i interpunkcję"),
    otoczenie: z.number().int().min(0).max(5).optional().describe("Sąsiednie punkty przy trafieniu (domyślnie 1)"),
  },
}, async ({ celex, artykul, wersja, offset, punkty, szukaj, tryb, otoczenie, na_dzien }) => {
  const baza = { query_type: "tekst_aktu_ue", source: "cellar" };
  const traktat = celexTraktatu(celex);
  if (traktat) celex = traktat.celex;
  try {
    let cel = celex, konsolidacja = null, polaKonsolidacji = {};
    const moc = /^3/.test(celex) ? stanMocy(celex, na_dzien ?? new Date().toISOString().slice(0, 10)) : null;
    if ((wersja ?? "najnowsza") === "najnowsza" && /^[13]/.test(celex)) {
      // Nieudane ustalenie konsolidacji nie może po cichu dać tekstu pierwotnego jako „najnowszego”.
      ({ konsolidacja, pola: polaKonsolidacji } = await stanKonsolidacji(celex, na_dzien ?? null));
      if (konsolidacja) cel = konsolidacja.celex;
    }
    // Cellar bywa bez polskiego tekstu najnowszej konsolidacji (404; 2023/2831, 2026-12-03): tekst
    // pierwotny z Dz.Urz. UE z ostrzeżeniem zamiast błędu całego wywołania.
    let bezKonsolidacji = null;
    const { url, html } = await pobierzTekstCellar(cel).catch(async (e) => {
      if (cel === celex || !/404/.test(String(e?.message ?? e))) throw e;
      bezKonsolidacji = cel;
      cel = celex;
      return pobierzTekstCellar(celex);
    });
    const wynik = { status: "FOUND", ...baza, celex: cel, akt: celex, wersja: cel === celex ? "tekst wskazany" : `konsolidacja ${konsolidacja.data}`, url_zrodlowy: url, retrieved_at: new Date().toISOString(),
      uwaga: "Tekst skonsolidowany UE to dokument dokumentacyjny; moc prawną ma wersja z Dz.Urz. UE.", ...polaKonsolidacji };
    if (moc) { const m = (await moc)(konsolidacja?.data ?? null); if (m) wynik.uwaga_obowiazywanie = m; }
    if (traktat) wynik.nazwa = traktat.nazwa;
    if (na_dzien) {
      wynik.na_dzien = na_dzien;
      if (cel === celex && polaKonsolidacji.konsolidacja_sprawdzenie === "ok") {
        wynik.wersja = `tekst pierwotny (brak konsolidacji ze stanem na ${na_dzien} albo wcześniejszym)`;
        wynik.uwaga += ` ⚠️ Na ${na_dzien} nie ma konsolidacji — podano tekst pierwotny; sprawdź w eurlex_lookup, czy akt wtedy już obowiązywał, i akty zmieniające przyjęte do tego dnia.`;
      }
    }
    if (bezKonsolidacji) {
      wynik.wersja = `tekst pierwotny (Cellar nie ma tekstu konsolidacji ${bezKonsolidacji})`;
      wynik.uwaga += ` ⚠️ Tekst skonsolidowany ${bezKonsolidacji} niedostępny w Cellar (HTTP 404) — podano tekst pierwotny z Dz.Urz. UE; późniejsze zmiany (pole zmiany_po_konsolidacji i akty zmieniające) czytaj osobno.`;
    }
    if (polaKonsolidacji.konsolidacja_sprawdzenie === "niedostepne") {
      wynik.wersja = "tekst pierwotny (konsolidacji nie sprawdzono)";
      wynik.uwaga += " ⚠️ To tekst pierwotny z Dz.Urz. UE, bez późniejszych zmian — może nie być aktualnym brzmieniem.";
    }
    if (ORZECZENIE_UE_RE.test(cel)) {
      const o = punktyOrzeczeniaUe(html);
      const typ = cel.slice(5, 7);
      Object.assign(wynik, { rodzaj: { CC: "opinia rzecznika generalnego", CP: "stanowisko rzecznika generalnego", CV: "opinia Trybunału" }[typ] ?? (/O$/.test(typ) ? "postanowienie" : "wyrok"),
        punktow_lacznie: o.punkty.length, ostatni_punkt: o.punkty.at(-1)?.nr ?? null, spis: o.naglowki.slice(0, 120),
        sentencja: o.sentencja ? o.sentencja.slice(0, 8000) : null });
      wynik.uwaga = UWAGA_TSUE;
      if (!o.punkty.length) wynik.ostrzezenie = "Tekst w Cellar nie ma oznaczonych punktów: nie podawaj numerów punktów z domysłu; czytaj porcjami (offset).";
      if (artykul) wynik.ostrzezenie = [wynik.ostrzezenie, "Parametr artykul dotyczy aktów, nie orzeczeń: pominięty."].filter(Boolean).join(" ");
      if (o.punkty.length && (punkty || szukaj?.length)) {
        wynik.wybor = wybierzPunkty(o.punkty, { punkty, szukaj: szukaj ?? [], tryb, otoczenie });
        if (wynik.wybor.blad) return { content: [{ type: "text", text: JSON.stringify({ status: "ERROR", ...baza, celex: cel, retryable: false, detail: wynik.wybor.blad }, null, 2) }] };
      } else {
        const caly = czytelny(html), od = Math.min(offset ?? 0, caly.length);
        Object.assign(wynik, { offset: od, nastepny_offset: od + 15000 < caly.length ? od + 15000 : null, dlugosc: caly.length, tekst: caly.slice(od, od + 15000) });
      }
    } else if (artykul) {
      const t = artykulUe(html, artykul);
      if (!t) return { content: [{ type: "text", text: JSON.stringify({ status: "NOT_FOUND", ...baza, celex: cel, artykul, uwaga: `Brak artykułu ${artykul} w tym tekście.`, artykuly: artykulyUe(html).slice(0, 200) }, null, 2) }] };
      wynik.artykul = artykul; wynik.tekst = t.slice(0, 15000); if (t.length > 15000) wynik.uwaga += " Artykuł ucięty do 15 000 znaków.";
    } else {
      const caly = czytelny(html), od = Math.min(offset ?? 0, caly.length);
      Object.assign(wynik, { offset: od, nastepny_offset: od + 15000 < caly.length ? od + 15000 : null, dlugosc: caly.length, artykuly: artykulyUe(html).slice(0, 400), tekst: caly.slice(od, od + 15000) });
    }
    return { content: [{ type: "text", text: JSON.stringify(wynik, null, 2) }] };
  } catch (e) {
    return { content: [{ type: "text", text: JSON.stringify({ status: "ERROR", ...baza, celex, retryable: !e?.http || e.http >= 500, detail: String(e?.message ?? e),
      uwaga: "Cellar niedostępny — to awaria źródła, nie dowód nieistnienia aktu; ponów później.", retrieved_at: new Date().toISOString() }, null, 2) }] };
  }
});

// ⛔ POPRAWKA 2026-09-27m: `import.meta.url === \`file://${process.argv[1]}\`` był fałszywy na Windows
//    (ukośniki, litera dysku) i dla każdej ścieżki ze spacją (URL koduje %20) — serwer się wczytywał,
//    ale NIE otwierał transportu, więc host nie widział narzędzi. Porównanie po normalizacji ścieżek.
if (!globalThis.__LEX_MCP_WSPOLNY && process.argv[1] && fileURLToPath(import.meta.url) === realpathSync(process.argv[1])) {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error("eurlex-mcp-server: nasłuchuję na stdio (MCP)");
}
