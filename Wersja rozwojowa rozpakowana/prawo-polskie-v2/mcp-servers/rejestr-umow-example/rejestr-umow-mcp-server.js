#!/usr/bin/env node
/**
 * rejestr-umow-mcp-server.js — Centralny Rejestr Umów JSFP (rejestrumow.gov.pl, art. 34a u.f.p.).
 *
 * Kontrakt API za jamarpl21/prawo-pl-eli (prawo-pl-rejestr-umow, api.md, MIT; pomiary 2026-07..11-13):
 *  • POST /agreements/search?offset&limit&sortKey z body sekcji; GET /agreement/{uuid}; brak Swaggera;
 *  • nieznane sekcje/pola są IGNOROWANE PO CICHU (literówka = brak filtra) — dlatego body budujemy
 *    tylko z pól znanych, a wynik porównujemy z totalem całego rejestru (`{}`), gdy filtr nic nie zawęził;
 *  • `limit` obcinany serwerowo do 50; okno 10 000: offset >= 10 000 → pusta lista i total zaniżony;
 *  • realna liczba trafień = `totalMatchingElements` (`totalElements` obcięte do 10 000);
 *  • `statusUmowy` dokładnie „Aktywna” / „Nieaktywna” (inna pisownia → HTTP 500);
 *  • `zmianyUmowy.rodzajZmiany` przyjmuje KOD (TSU02 aneks, TSU05 rozwiązanie, TSU06 wypowiedzenie,
 *    TSU07 odstąpienie, TSU10 wygaśnięcie, TSU11 cesja, inne); w szczegółach jest NAZWA;
 *  • NIP/REGON porównywane dosłownie (same cyfry); nazwa bez zwijania polskich znaków;
 *  • nieistniejący UUID → HTTP 400; identyfikator nie-UUID → HTTP 500 (walidujemy lokalnie);
 *  • nieznana ścieżka → 200 z HTML SPA; za Imperva bywa nie-JSON także na dobrej ścieżce;
 *  • HTTP 429 bez Retry-After — ponawiamy po 2, 4, 8… s, łącznie najwyżej 60 s;
 *  • wartość umowy to sama liczba: bez waluty i bez informacji netto/brutto; po aneksie jedna wartość;
 *  • status „Aktywna” bywa sprzeczny ze zmianą kończącą umowę (rozwiązanie, wygaśnięcie…);
 *  • rejestr działa od 1.07.2026 i rośnie o kilkanaście tysięcy umów dziennie.
 */
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { realpathSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { sygnal, owinSerwer, BlokadaBotow, opisNieJson } from "../wspolne/budzet.mjs";

const HOST = "rejestrumow.gov.pl";
const API = `https://${HOST}/api-dp/v1`;
export const UMOWA_URL = (id) => `https://${HOST}/umowa/${id}`;
const LIMIT_MAX = 50;
const OKNO = 10_000;
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
export const RODZAJE_ZMIAN = { TSU02: "Aneks do umowy", TSU03: "Zmiana w zakresie wyłączenia jawności", TSU04: "Zmiana danych strony",
  TSU05: "Rozwiązanie", TSU06: "Wypowiedzenie", TSU07: "Odstąpienie", TSU10: "Wygaśnięcie", TSU11: "Cesja", inne: "inne" };
const KONCZACE = /rozwiązanie|wypowiedzenie|odstąpienie|wygaśnięcie/i;
const SEKCJA_ROLI = { zamawiajacy: "jsfp", wykonawca: "inneStronyUmowy", dowolna: "menuGlowne" };

/** Body wyszukiwania tylko z pól znanych API (nieznane pole = brak filtra bez błędu). */
export function budujZapytanie(a) {
  const body = {};
  const dodaj = (sekcja, pole, wartosc) => {
    if (wartosc === undefined || wartosc === null || wartosc === "") return;
    (body[sekcja] ??= {})[pole] = wartosc;
  };
  const rola = SEKCJA_ROLI[a.rola ?? "zamawiajacy"];
  dodaj("menuGlowne", "przedmiotUmowy", a.fraza?.trim());
  dodaj(rola, "nazwa", a.nazwa?.trim());
  dodaj(rola, "nip", a.nip?.replace(/\D/g, ""));
  dodaj(rola, "regon", a.regon?.replace(/\D/g, ""));
  dodaj("inneStronyUmowy", "nazwa", a.wykonawca?.trim());
  dodaj("inneStronyUmowy", "nip", a.wykonawcaNip?.replace(/\D/g, ""));
  dodaj("jsfp", "wojewodztwo", a.wojewodztwo?.trim());
  dodaj("jsfp", "miejscowosc", a.miejscowosc?.trim());
  dodaj("menuGlowne", "dataZawarciaOd", a.dataZawarciaOd);
  dodaj("menuGlowne", "dataZawarciaDo", a.dataZawarciaDo);
  dodaj("menuGlowne", "dataPublikacjiOd", a.dataPublikacjiOd);
  dodaj("menuGlowne", "dataPublikacjiDo", a.dataPublikacjiDo);
  dodaj("menuGlowne", "wartoscOd", a.wartoscOd);
  dodaj("menuGlowne", "wartoscDo", a.wartoscDo);
  dodaj("menuGlowne", "statusUmowy", a.status);
  dodaj("zmianyUmowy", "rodzajZmiany", a.rodzajZmiany);
  return body;
}

const opoznienie = (ms) => new Promise((ok) => setTimeout(ok, ms));

/** Jedno zapytanie z ponawianiem 429 (bez Retry-After: 2, 4, 8… s, razem najwyżej 60 s). */
export async function zapytaj(sciezka, init = {}, { fetcher = fetch, czekaj = opoznienie } = {}) {
  let czekano = 0;
  for (let krok = 0; ; krok += 1) {
    const r = await fetcher(`${API}${sciezka}`, { ...init, headers: { accept: "application/json", ...(init.body ? { "content-type": "application/json" } : {}) }, signal: sygnal(30000) });
    if (r.status === 429) {
      const po = Number(r.headers.get("retry-after")) * 1000 || 2000 * 2 ** krok;
      if (czekano + po > 60000) throw new Error("rejestrumow.gov.pl: HTTP 429 — API rejestru ogranicza liczbę zapytań; spróbuj za minutę.");
      czekano += po;
      await czekaj(po);
      continue;
    }
    const tekst = await r.text();
    let dane;
    try { dane = JSON.parse(tekst); } catch { throw opisNieJson(tekst, r.status, HOST).blad; }
    return { status: r.status, dane };
  }
}

const kwota = (v) => (v === null || v === undefined ? null : Number(v));

export function normalizujListe(dane, { strona, limit, filtr }) {
  const lista = Array.isArray(dane?.content) ? dane.content : [];
  const total = Number(dane?.totalMatchingElements ?? dane?.totalElements ?? 0);
  const baza = { query_type: "umowa_jsfp", source: "rejestr-umow", retrieved_at: new Date().toISOString() };
  if (!lista.length) {
    if (total === 0) return { status: "NOT_FOUND", ...baza, liczba_trafien: 0,
      uwaga: "Brak umów dla tych kryteriów. NIP/REGON porównywane są dosłownie (same cyfry, z poprawną sumą kontrolną); nazwa wymaga polskich znaków." };
    return { status: "OUT_OF_SCOPE", ...baza, liczba_trafien: total,
      uwaga: (strona - 1) * limit >= OKNO ? `Strona poza oknem API (10 000 wyników): zawęź datami zawarcia lub publikacji.` : `Strona ${strona} poza zbiorem (${total} trafień).` };
  }
  const uwagi = [];
  if (!filtr) uwagi.push("Bez rozpoznanego kryterium — to najnowsze umowy całego rejestru.");
  if (total > OKNO) uwagi.push(`Trafień ${total}: API pokazuje najwyżej pierwsze 10 000 — zawęź datami, żeby przejrzeć resztę.`);
  uwagi.push("Wartość to liczba wpisana przez jednostkę: API nie podaje waluty ani tego, czy to netto czy brutto. Dane wpisują jednostki — identyfikuj strony po NIP/REGON. Rejestr działa od 1.07.2026.");
  return { status: "FOUND", ...baza, liczba_trafien: total, strona, uwaga: uwagi.join(" "),
    kandydaci: lista.map((u) => ({ id_umowy: u.idUmowy, tytul_lub_nazwa: u.przedmiotUmowy ?? null, zamawiajacy: u.nazwa ?? null, regon_zamawiajacego: u.regon ?? null,
      wartosc: kwota(u.wartoscPrzedmiotuUmowy), data_zawarcia: u.dataZawarciaUmowy ?? null,
      data_zakonczenia: u.dataZakonczeniaUmowy ?? null, status: u.statusUmowy ?? null, url_zrodlowy: UMOWA_URL(u.idUmowy),
      fragment: [u.nazwa && `Zamawiający: ${u.nazwa}`, u.wartoscPrzedmiotuUmowy != null && `wartość: ${u.wartoscPrzedmiotuUmowy}`,
        u.dataZawarciaUmowy && `zawarta ${u.dataZawarciaUmowy}`, u.statusUmowy && `status: ${u.statusUmowy}`].filter(Boolean).join("; ") || null })) };
}

const niejawnosc = (n) => (n && Object.values(n).some((v) => v)
  ? [n.zakres && `zakres: ${n.zakres}`, n.podstawa && `podstawa: ${n.podstawa}`, n.organLubOsobaWylaczajaca && `wyłączający: ${n.organLubOsobaWylaczajaca}`, n.komentarz && `komentarz: ${n.komentarz}`].filter(Boolean).join("; ")
  : null);

export function normalizujUmowe(d) {
  const p = d?.podstawoweDane ?? {}, s = d?.szczegolyUmowy ?? {};
  const strony = (d?.stronyUmowy ?? []).map((x) => ({ rodzaj: x.rodzaj ?? null, nazwa: x.nazwa || [x.imie, x.nazwisko].filter(Boolean).join(" ") || null,
    nip: x.nip ?? null, regon: x.regon ?? null, kraj: x.kraj ?? null, konsorcjum: x.czyKonsorcjum ?? null,
    miejscowosc: x.daneAdresowe?.miejscowosc ?? null, wylaczenie_jawnosci: niejawnosc(x.niejawnoscStrony) }));
  // Strona 1 = zamawiający (JSFP); kolejność pozostałych zmienia się między odczytami — sortujemy.
  const [zamawiajacy, ...inne] = strony;
  inne.sort((a, b) => String(a.nazwa).localeCompare(String(b.nazwa), "pl"));
  const zmiany = (d?.zmianyUmowy ?? []).map((z) => ({ rodzaj: z.rodzajZmiany ?? null, data: z.dataZmiany ?? null, komentarz: z.komentarz ?? null }));
  const uwagi = [];
  const konczaca = zmiany.find((z) => KONCZACE.test(String(z.rodzaj)));
  if (p.statusUmowy === "Aktywna" && konczaca) uwagi.push(`UWAGA: status „Aktywna”, choć wpisano zmianę „${konczaca.rodzaj}” (${konczaca.data ?? "bez daty"}) — rejestr bywa niespójny; sprawdź u jednostki.`);
  if (zmiany.some((z) => /aneks/i.test(String(z.rodzaj)) && /warto/i.test(String(z.komentarz)))) uwagi.push("Aneks zmieniał wartość: rejestr ma jedno pole wartości (bez wartości pierwotnej) — porównaj z komentarzem zmiany.");
  uwagi.push("Wartość bez waluty i bez informacji netto/brutto (API ich nie podaje).");
  return { status: "FOUND", query_type: "umowa_jsfp", source: "rejestr-umow", retrieved_at: new Date().toISOString(),
    result: { identyfikator: d.idUmowy, tytul_lub_nazwa: s.przedmiotUmowy ?? null, numer_umowy: p.numerUmowy ?? null, status: p.statusUmowy ?? null,
      data_zawarcia: p.dataZawarciaUmowy ?? null, data_zakonczenia: p.dataZakonczeniaUmowy ?? null,
      czas_nieoznaczony: d?.okresObowiazywania?.umowaNaCzasNieoznaczony ?? null, okres: d?.okresObowiazywania?.okres ?? null,
      przedmiot: s.przedmiotUmowy ?? null, wartosc: kwota(s.wartoscPrzedmiotu), opis_wartosci: s.opisWartosciPrzedmiotu ?? null,
      wylaczenie_jawnosci_przedmiotu: niejawnosc(s.niejawnoscPrzedmiotu), wylaczenie_jawnosci_wartosci: niejawnosc(s.niejawnoscWartosciPrzedmiotu),
      srodki_ufp_art5: d?.finansowanaZeSrodkow ?? null, zamawiajacy: zamawiajacy ?? null, pozostale_strony: inne, zmiany,
      data_publikacji: d?.dataPublikacji ?? null, data_modyfikacji: d?.dataModyfikacji ?? null, url_zrodlowy: UMOWA_URL(d.idUmowy) },
    uwaga: uwagi.join(" ") };
}

const blad = (m, e) => ({ status: "ERROR", query_type: "umowa_jsfp", source: "rejestr-umow", detail: m,
  ...(e instanceof BlokadaBotow ? { url_wyszukiwarki: `https://${HOST}/` } : {}), retrieved_at: new Date().toISOString() });
const odp = (w) => ({ content: [{ type: "text", text: JSON.stringify(w, null, 2) }] });
const DATA = z.string().regex(/^\d{4}-\d{2}-\d{2}$/).optional();
const server = owinSerwer(globalThis.__LEX_MCP_WSPOLNY ?? new McpServer({ name: "rejestr-umow-connector", version: "1.0.0" }));

server.registerTool("umowy_szukaj", {
  title: "Centralny Rejestr Umów JSFP — wyszukiwanie umów",
  description: "Umowy jednostek sektora finansów publicznych (od 1.07.2026): przedmiot (fraza), strona po nazwie/NIP/REGON " +
    "(rola: zamawiajacy = JSFP, wykonawca, dowolna), daty zawarcia/publikacji, wartość, status, rodzaj zmiany (kod TSU). " +
    "Najwyżej 50 na stronę, okno 10 000 wyników. FOUND/NOT_FOUND/OUT_OF_SCOPE/ERROR. Szczegóły i strony umowy: umowy_pobierz.",
  inputSchema: {
    fraza: z.string().max(300).optional().describe("słowa z przedmiotu umowy"),
    nazwa: z.string().max(300).optional().describe("nazwa strony (z polskimi znakami; każde słowo musi wystąpić)"),
    nip: z.string().max(13).optional(), regon: z.string().max(14).optional(),
    rola: z.enum(["zamawiajacy", "wykonawca", "dowolna"]).optional().describe("czyje nazwa/NIP/REGON (domyślnie zamawiający)"),
    wykonawca: z.string().max(300).optional(), wykonawcaNip: z.string().max(13).optional(),
    wojewodztwo: z.string().max(40).optional(), miejscowosc: z.string().max(80).optional(),
    dataZawarciaOd: DATA, dataZawarciaDo: DATA, dataPublikacjiOd: DATA, dataPublikacjiDo: DATA,
    wartoscOd: z.number().nonnegative().optional(), wartoscDo: z.number().nonnegative().optional(),
    status: z.enum(["Aktywna", "Nieaktywna"]).optional(),
    rodzajZmiany: z.enum(Object.keys(RODZAJE_ZMIAN)).optional().describe("TSU02 aneks, TSU05 rozwiązanie, TSU06 wypowiedzenie, TSU07 odstąpienie, TSU10 wygaśnięcie, TSU11 cesja"),
    sortuj: z.enum(["publicationDateDesc", "executionDateDesc", "priceDesc", "priceAsc"]).optional(),
    strona: z.number().int().min(1).optional(), limit: z.number().int().min(1).max(LIMIT_MAX).optional(),
  },
}, async (a) => {
  const strona = a.strona ?? 1, limit = Math.min(a.limit ?? 20, LIMIT_MAX);
  const body = budujZapytanie(a);
  const offset = (strona - 1) * limit;
  if (offset >= OKNO) return odp({ status: "OUT_OF_SCOPE", query_type: "umowa_jsfp", source: "rejestr-umow",
    uwaga: "Strona poza oknem API (10 000 wyników) — zawęź datami zawarcia lub publikacji." });
  try {
    const { status, dane } = await zapytaj(`/agreements/search?offset=${offset}&limit=${limit}&sortKey=${a.sortuj ?? "publicationDateDesc"}`, { method: "POST", body: JSON.stringify(body) });
    if (status >= 400) return odp(blad(`rejestrumow.gov.pl HTTP ${status}: ${dane?.message ?? dane?.error ?? "błąd zapytania"}`));
    return odp(normalizujListe(dane, { strona, limit, filtr: Object.keys(body).length > 0 }));
  } catch (e) { return odp(blad(String(e?.message ?? e), e)); }
});

server.registerTool("umowy_pobierz", {
  title: "Centralny Rejestr Umów JSFP — umowa po identyfikatorze",
  description: "Pełne dane umowy po UUID z umowy_szukaj: strony (zamawiający pierwszy), przedmiot, wartość, okres, zmiany (aneksy, rozwiązanie), wyłączenia jawności.",
  inputSchema: { id: z.string().describe("UUID umowy (idUmowy)") },
}, async ({ id }) => {
  const uuid = id.trim();
  if (!UUID.test(uuid)) return odp(blad(`„${id}” nie jest identyfikatorem UUID umowy — nie wysłano zapytania (API odpowiada na to HTTP 500).`));
  try {
    const { status, dane } = await zapytaj(`/agreement/${uuid}`);
    if (status === 400) return odp({ status: "NOT_FOUND", query_type: "umowa_jsfp", source: "rejestr-umow", uwaga: `Rejestr nie ma umowy ${uuid}.`, retrieved_at: new Date().toISOString() });
    if (status >= 400) return odp(blad(`rejestrumow.gov.pl HTTP ${status}`));
    return odp(normalizujUmowe(dane));
  } catch (e) { return odp(blad(String(e?.message ?? e), e)); }
});

if (!globalThis.__LEX_MCP_WSPOLNY && process.argv[1] && fileURLToPath(import.meta.url) === realpathSync(process.argv[1])) {
  await server.connect(new StdioServerTransport());
  console.error("rejestr-umow-mcp-server: nasłuchuję na stdio (MCP)");
}
