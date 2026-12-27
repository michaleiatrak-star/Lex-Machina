// WYGENEROWANE z aplikacji Lex Machina (app/lex-runtime/src: pdf-text-extractor.ts, core-law-index.ts,
// core-law-footnotes.ts, source-anchor.ts; commit 3b94e308d) — nie edytować ręcznie.
// Ten sam odczyt PDF t.j. co RAG aplikacji (wiersze z geometrii, przypisy, brzmienie obowiązujące).
// Regeneracja: w aplikacji `npm run build:akt-pdf` (app/lex-runtime/scripts/akt-pdf.entry.ts).

// src/pdf-text-extractor.ts
var DEFAULT_PDF_MAX_BYTES = 16 * 1024 * 1024;
var GLUE_GAP_EM = 0.12;
var SMALL_LINE_MARK = "\u2063";
var SMALL_LINE_RATIO = 0.93;
function sizeWeights(items, into = /* @__PURE__ */ new Map()) {
  for (const raw of items) {
    const item = raw;
    if (typeof item.str !== "string" || !Array.isArray(item.transform)) continue;
    const size = Math.round(Math.hypot(item.transform[2] ?? 0, item.transform[3] ?? 0) * 10) / 10;
    into.set(size, (into.get(size) ?? 0) + item.str.trim().length);
  }
  return into;
}
var heaviest = (weight) => [...weight.entries()].sort((a, b) => b[1] - a[1])[0]?.[0] ?? 0;
function documentBodySize(pages) {
  const weight = /* @__PURE__ */ new Map();
  for (const items of pages) sizeWeights(items, weight);
  return heaviest(weight);
}
var DOCUMENT_BODY_MIN_CHARS = 40;
function joinLineItems(items, markSmall = false, documentBody = 0) {
  if (markSmall) {
    const weight = sizeWeights(items);
    const body = documentBody > 0 && (weight.get(documentBody) ?? 0) >= DOCUMENT_BODY_MIN_CHARS ? documentBody : heaviest(weight);
    const lines = [0];
    for (const raw of items) {
      const item = raw;
      if (typeof item.str !== "string") continue;
      if (item.str.trim() && Array.isArray(item.transform)) {
        const size = Math.hypot(item.transform[2] ?? 0, item.transform[3] ?? 0);
        lines[lines.length - 1] = Math.max(lines[lines.length - 1], size);
      }
      if (item.hasEOL) lines.push(0);
    }
    const joined = joinLineItems(items).split("\n");
    return joined.map((text, index) => {
      const size = lines[index] ?? 0;
      return body > 0 && size > 0 && size < body * SMALL_LINE_RATIO && text.trim() ? SMALL_LINE_MARK + text : text;
    }).join("\n");
  }
  let out = "";
  let previous = null;
  for (const raw of items) {
    const item = raw;
    if (typeof item.str !== "string") continue;
    const transform = Array.isArray(item.transform) ? item.transform : null;
    const x = transform?.[4] ?? 0;
    const y = transform?.[5] ?? 0;
    const size = transform ? Math.hypot(transform[2] ?? 0, transform[3] ?? 0) : 0;
    if (previous) {
      if (previous.eol) {
        out += "\n";
      } else {
        const em = Math.max(previous.size, size);
        const gap = x - previous.end;
        const glue = transform !== null && em > 0 && Math.abs(y - previous.y) < em * 0.5 && gap < em * GLUE_GAP_EM && gap > -em * 0.5 && /\p{L}$/u.test(previous.str) && // Dywiz przeniesienia bywa osobnym elementem innym fontem („przedsię” + „-”).
        /^(?:\p{L}|-$)/u.test(item.str);
        const touching = transform !== null && em > 0 && Math.abs(y - previous.y) < em * 0.1 && Math.abs(size - previous.size) < em * 0.05 && Math.abs(gap) < em * 0.05 && /[\p{L}\d]$/u.test(previous.str) && // Bez nawiasu: znacznik odnośnika „25 )” musi zostać rozdzielony.
        /^[\p{L}\d.]/u.test(item.str);
        out += glue || touching ? "" : " ";
      }
    }
    out += item.str;
    previous = {
      str: item.str,
      x,
      y,
      end: x + (typeof item.width === "number" ? item.width : 0),
      size,
      eol: Boolean(item.hasEOL)
    };
  }
  return out;
}

// src/user-work.ts
import { AsyncLocalStorage } from "node:async_hooks";
import { randomBytes } from "node:crypto";
import { rmSync, writeFileSync } from "node:fs";
import os from "node:os";
import path from "node:path";
var LONGEST_HOLD_MS = 2 * 60 * 6e4;
var UserWork = class {
  constructor(longestHoldMs = LONGEST_HOLD_MS, pauseFile = path.join(os.tmpdir(), `lex-background-pause-${process.pid}-${randomBytes(6).toString("hex")}`)) {
    this.longestHoldMs = longestHoldMs;
    this.pauseFile = pauseFile;
  }
  longestHoldMs;
  pauseFile;
  running = 0;
  waiting = /* @__PURE__ */ new Set();
  context = new AsyncLocalStorage();
  release = null;
  expired = false;
  /** A task of the user starts; the returned function (safe to call twice) ends it. */
  begin() {
    this.running += 1;
    if (this.running === 1) {
      this.writePause(true);
      this.release = setTimeout(() => {
        this.expired = true;
        this.resume();
      }, this.longestHoldMs);
      this.release.unref?.();
    }
    let ended = false;
    return () => {
      if (ended) return;
      ended = true;
      this.running -= 1;
      if (this.running > 0) return;
      if (this.release) clearTimeout(this.release);
      this.release = null;
      this.expired = false;
      this.resume();
    };
  }
  async during(work) {
    const end = this.begin();
    try {
      return await work();
    } finally {
      end();
    }
  }
  /** Whether the application's own work is to wait now. */
  paused() {
    return this.running > 0 && !this.expired;
  }
  /** Marks the application's own work: its steps wait in idle(). */
  background(work) {
    return this.context.run(true, work);
  }
  inBackground() {
    return this.context.getStore() === true;
  }
  /** Between steps of background work: waits while a task runs; at once for anything else. */
  async idle() {
    while (this.inBackground() && this.paused()) await new Promise((resolve) => this.waiting.add(resolve));
  }
  resume() {
    this.writePause(false);
    const waiting = [...this.waiting];
    this.waiting.clear();
    for (const wake of waiting) wake();
  }
  writePause(on) {
    try {
      if (on) writeFileSync(this.pauseFile, "");
      else rmSync(this.pauseFile, { force: true });
    } catch (error) {
      process.stderr.write(`BACKGROUND_PAUSE_FILE_FAILED:${error instanceof Error ? error.message : String(error)}
`);
    }
  }
};
var userWork = new UserWork();
process.once("exit", () => {
  try {
    rmSync(userWork.pauseFile, { force: true });
  } catch {
  }
});

// src/source-anchor.ts
var TO_SUPERSCRIPT = ["\u2070", "\xB9", "\xB2", "\xB3", "\u2074", "\u2075", "\u2076", "\u2077", "\u2078", "\u2079"];
function articleHeadingPattern() {
  return /(?:^|\n)\s*(?:Art\.\s*(?<num>\d+[a-z]{0,4})(?:\s*\[\s*(?<sup>\d+)\s*(?<supIn>[a-z]{0,4})\s*\]\s*(?<supAfter>[a-z]{0,4})|\s+(?<supSpaced>\d{1,3})(?<supSpacedLetters>[a-z]{0,4})(?=\s+\.))?\s*\.|Artykuł\s+(?<treaty>\d+[a-z]{0,4})\.?(?![ \t]+\p{Ll})|Art\.\s*(?<from>\d+)\s*[–—-]\s*(?<to>\d+)\s*\.)(?=\s)/gu;
}
var MAX_RANGE = 500;
function articleIdsFromHeading(match) {
  const group = match.groups ?? {};
  if (group.from && group.to) {
    const from = Number(group.from);
    const to = Number(group.to);
    if (to <= from || to - from > MAX_RANGE) return [`${group.from}\u2013${group.to}`];
    return Array.from({ length: to - from + 1 }, (_, index) => String(from + index));
  }
  if (group.treaty) return [group.treaty];
  const digits = group.sup ?? group.supSpaced ?? "";
  const sup = [...digits].map((digit) => TO_SUPERSCRIPT[Number(digit)]).join("");
  return [`${group.num}${sup}${group.supIn || group.supAfter || group.supSpacedLetters || ""}`];
}
function normalizeArticleId(raw) {
  const value = raw.replace(/^art\.?\s*/iu, "").replace(/\s+/gu, "").toLocaleLowerCase("pl");
  const marked = /^(\d+[a-z]{0,4})(?:\[(\d+)([a-z]{0,4})\]|\^(\d+)([a-z]{0,4}))$/u.exec(value);
  if (!marked) return value;
  const digits = marked[2] ?? marked[4];
  const letters = marked[3] ?? marked[5] ?? "";
  return `${marked[1]}${[...digits].map((digit) => TO_SUPERSCRIPT[Number(digit)]).join("")}${letters}`;
}

// src/rag-location.ts
import path2 from "node:path";
var ROOT_SUBDIR = {
  caseLaw: path2.join("LexMachina", "case-law-db"),
  coreLaw: path2.join("LexMachina", "core-law"),
  training: path2.join("LexMachina", "bielik-training"),
  localAi: path2.join("LexMachina", "local-ai")
};

// src/warsaw-date.ts
var WARSAW_DATE = new Intl.DateTimeFormat("sv-SE", {
  timeZone: "Europe/Warsaw",
  year: "numeric",
  month: "2-digit",
  day: "2-digit"
});

// src/polish-dates.ts
var MONTH_NUMBER = {
  stycznia: 1,
  lutego: 2,
  marca: 3,
  kwietnia: 4,
  maja: 5,
  czerwca: 6,
  lipca: 7,
  sierpnia: 8,
  wrze\u015Bnia: 9,
  wrzesnia: 9,
  pa\u017Adziernika: 10,
  pazdziernika: 10,
  listopada: 11,
  grudnia: 12
};
var MONTH_WORDS = "stycznia|lutego|marca|kwietnia|maja|czerwca|lipca|sierpnia|wrze[s\u015B]nia|pa[z\u017A]dziernika|listopada|grudnia";
function monthNumber(word2) {
  return MONTH_NUMBER[word2.toLocaleLowerCase("pl")] ?? null;
}
function isoDate(year, month, day) {
  const [y, m, d] = [Number(year), Number(month), Number(day)];
  if (!Number.isInteger(y) || !Number.isInteger(m) || !Number.isInteger(d) || y < 1e3 || y > 2999 || m < 1 || m > 12 || d < 1) return null;
  const date = new Date(Date.UTC(y, m - 1, d));
  if (date.getUTCMonth() !== m - 1 || date.getUTCDate() !== d) return null;
  return `${y}-${String(m).padStart(2, "0")}-${String(d).padStart(2, "0")}`;
}
var WORD_DATE = new RegExp(String.raw`(?<!\d)(\d{1,2})\s+(${MONTH_WORDS})\s+(\d{4})(?!\d)`, "giu");

// src/citation-identity.ts
var MONTH = "(?:stycznia|lutego|marca|kwietnia|maja|czerwca|lipca|sierpnia|wrze\u015Bnia|pa\u017Adziernika|listopada|grudnia)";
var DATE = `(?:\\d{1,2}\\s+${MONTH}\\s+\\d{4}|\\d{1,2}\\.\\d{1,2}\\.\\d{4}|\\d{4}-\\d{2}-\\d{2})`;
var word = (body) => `(?<![\\p{L}])(?:${body})(?![\\p{L}])`;
var RULING = word("wyrok\\p{L}*|postanowieni\\p{L}*|uchwa\u0142\\p{L}*|orzeczeni\\p{L}*");
var OTHER_PAPER = word("skarg\\p{L}*|pism\\p{L}*|wnios\\p{L}*|decyzj\\p{L}*|poz(?:ew|w)\\p{L}*|apelacj\\p{L}*|za\u017Caleni\\p{L}*|protok\\p{L}*|rozpraw\\p{L}*|zawiadomieni\\p{L}*|interpretacj\\p{L}*|umow\\p{L}*|ustaw\\p{L}*|rozporz\u0105dzeni\\p{L}*|czyn\\p{L}*");
var COURT = word("SN|NSA|WSA|TK|S\u0105d\\p{L}*\\s+Najwy\u017Csz\\p{L}*|Naczeln\\p{L}*\\s+S\u0105d\\p{L}*\\s+Administracyjn\\p{L}*|Wojew\xF3dzk\\p{L}*\\s+S\u0105d\\p{L}*\\s+Administracyjn\\p{L}*|S\u0105d\\p{L}*\\s+Apelacyjn\\p{L}*|Trybuna\u0142\\p{L}*\\s+Konstytucyjn\\p{L}*");
var JOIN = new RegExp(
  `^(?:[\\s,;:()*_\u2013-]|r\\.|roku|sygn\\.?|sygnatur\\p{L}*|akt|nr|(?:w\\s+)?spraw\\p{L}*|o|${COURT}|w\\s+(?!spraw)\\p{Lu}\\p{L}+(?:\\s+(?:Wielkopolskim|Wlkp\\.|Trybunalskim))?|we\\s+\\p{Lu}\\p{L}+)*$`,
  "u"
);
var VERB = word("wskaza\\p{L}*|wskazuj\\p{L}*|stwierdzi\\p{L}*|stwierdza|podkre\u015Bl\\p{L}*|uzna\\p{L}*|przyj\u0105\\p{L}*|przyj\u0119\\p{L}*|wyja\u015Bni\\p{L}*|orzek\\p{L}*|zauwa\u017Cy\\p{L}*|podni\xF3s\\p{L}*|podnios\\p{L}*|zaakcentowa\\p{L}*");
var SAYS = new RegExp(`(?:${COURT}[^\u201E\u201D"\\r\\n.;]{0,120}?${VERB}|${VERB}[^\u201E\u201D"\\r\\n.;]{0,40}?${COURT})[^\u201E\u201D"\\r\\n;]{0,60}[\u201E"]([^\u201E\u201D"\\r\\n]{30,})[\u201D"]`, "gu");
var COURT_VIEW = new RegExp(
  `${COURT}\\s+(?:\\p{L}+\\s+){0,2}?(?:wielokrotnie|niejednokrotnie|konsekwentnie|stale|zgodnie|jednolicie|od\\s+lat)\\s+(?:\\p{L}+\\s+){0,2}?(?:wskaz|podkre\u015Bl|przyj|stwierdz|uzna|wyja\u015Bni|orzek|zauwa\u017C)\\p{L}*|(?<![\\p{L}])[Ww]\\s+orzecznictwie\\s+(?:[^.;\u201E\u201D]{0,60}?\\s)?(?:przyjmuje|wskazuje|podkre\u015Bla|uznaje|akcentuje)\\s+si\u0119`,
  "gu"
);

// src/legal-act-abbreviations.ts
var DOTTED = [
  ["k.p.c.", "KPC"],
  ["k.p.k.", "KPK"],
  ["k.p.a.", "KPA"],
  ["k.r.o.", "KRO"],
  ["k.s.h.", "KSH"],
  ["k.p.w.", "KPW"],
  ["k.k.w.", "KKW"],
  ["k.k.s.", "KKS"],
  ["k.c.", "KC"],
  ["k.k.", "KK"],
  ["k.p.", "KP"],
  ["k.w.", "KW"]
].map(([dotted, compact]) => [
  new RegExp(`(?<![\\p{L}.])${dotted.replace(/\./g, "\\.\\s?").replace(/\\s\?$/, "")}(?![\\p{L}])`, "giu"),
  compact
]);
var CODE = "kodeks(?:u|owi|em|ie)?\\s+";
var SPELLED_SOURCES = [
  ["post\u0119powania\\s+cywilnego", "KPC"],
  ["post\u0119powania\\s+karnego", "KPK"],
  ["post\u0119powania\\s+administracyjnego", "KPA"],
  ["post\u0119powania\\s+w\\s+sprawach\\s+o\\s+wykroczenia", "KPW"],
  ["karn\\p{L}*\\s+wykonawcz\\p{L}*", "KKW"],
  ["karn\\p{L}*\\s+skarbow\\p{L}*", "KKS"],
  ["rodzinn\\p{L}*\\s+i\\s+opieku\u0144cz\\p{L}*", "KRO"],
  ["sp\xF3\u0142ek\\s+handlowych", "KSH"],
  ["cywiln\\p{L}*", "KC"],
  ["karn\\p{L}*", "KK"],
  ["pracy", "KP"],
  ["wykrocze\u0144", "KW"]
];
var SPELLED = SPELLED_SOURCES.map(([name, compact]) => [
  new RegExp(`(?<![\\p{L}])${CODE}${name}(?![\\p{L}])`, "giu"),
  compact
]);
var SPELLED_ACT_ALTERNATIVES = SPELLED_SOURCES.map(([name]) => `${CODE}${name}`).join("|");
var PROFESSION_ACTS = [
  ["PrAdw|Pr\\.\\s?adw\\.|p\\.\\s?o\\.\\s?a\\.|u\\.\\s?p\\.\\s?a\\.", "Prawa o adwokaturze"],
  ["URP|u\\.\\s?r\\.\\s?p\\.|u\\.\\s?o\\.\\s?r\\.\\s?p\\.", "ustawy o radcach prawnych"],
  ["PrNot|Pr\\.\\s?not\\.|p\\.\\s?o\\.\\s?n\\.", "Prawa o notariacie"],
  ["PrUSP|u\\.\\s?s\\.\\s?p\\.|p\\.\\s?u\\.\\s?s\\.\\s?p\\.", "Prawa o ustroju s\u0105d\xF3w powszechnych"],
  ["u\\.\\s?s\\.\\s?n\\.", "ustawy o S\u0105dzie Najwy\u017Cszym"],
  ["u\\.\\s?k\\.\\s?s\\.", "ustawy o komornikach s\u0105dowych"]
];
var ARTICLE_UNITS = "\\b(?:art\\.?|artyku\u0142\\p{L}*)\\s*\\d+[a-z]*(?:\\^\\d+)?(?:\\s*(?:\xA7|ust\\.?|pkt|lit\\.?|zd\\.?|zdanie)\\s*\\d*[a-z]*(?:\\^\\d+)?\\.?)*";
var PROFESSION_ACT_PATTERNS = PROFESSION_ACTS.map(([abbreviations, title]) => [
  new RegExp(`(${ARTICLE_UNITS}\\s+(?:(?:\u2705|\u26A0\uFE0F|\u{1F7E8})\\s*\\[[^\\]\\n]{0,160}\\]\\s*)?)(?:${abbreviations})(?![\\p{L}])`, "giu"),
  title
]);
var PROFESSION_DOUBLED = PROFESSION_ACTS.map(
  ([abbreviations, title]) => new RegExp(`(${title}(?:\\s*\\(Dz\\.\\s?U\\.[^)\\n]{0,40}\\))?)\\s+(?:${abbreviations})(?![\\p{L}])`, "gu")
);
var UNDOTTED_AFTER_ARTICLE = new RegExp(
  `(${ARTICLE_UNITS}\\s+(?:(?:\u2705|\u26A0\uFE0F|\u{1F7E8})\\s*\\[[^\\]\\n]{0,160}\\]\\s*)?)(kpc|kpk|kpa|kpw|kkw|kks|kro|ksh|kc|kk|kp|kw)(?![\\p{L}])`,
  "giu"
);
var TITLED_CODE_AFTER_ARTICLE = new RegExp(
  `(${ARTICLE_UNITS}\\s+)ustawy\\s+(?:z\\s+(?:dnia\\s+)?\\d{1,2}\\s+\\p{L}+\\s+\\d{4}\\s*(?:r\\.|roku)?\\s*)?[\u2013\u2014-]?\\s*(KPC|KPK|KPA|KPW|KKW|KKS|KRO|KSH|KC|KK|KP|KW)(?![\\p{L}])`,
  "gu"
);
var STATUTE_TITLES = [
  ["u.p.r.s.k.", "ustawy o pozas\u0105dowym rozwi\u0105zywaniu spor\xF3w konsumenckich"],
  ["u.o.k.k.", "ustawy o ochronie konkurencji i konsument\xF3w"],
  ["u.o.d.o.", "ustawy o ochronie danych osobowych"],
  ["u.d.i.p.", "ustawy o dost\u0119pie do informacji publicznej"],
  ["u.p.z.p.", "ustawy o planowaniu i zagospodarowaniu przestrzennym"],
  ["u.k.h.", "ustawy o kredycie hipotecznym"],
  ["u.k.k.", "ustawy o kredycie konsumenckim"],
  ["u.p.k.", "ustawy o prawach konsumenta"],
  ["u.g.n.", "ustawy o gospodarce nieruchomo\u015Bciami"],
  ["u.s.g.", "ustawy o samorz\u0105dzie gminnym"],
  ["u.o.p.l.", "ustawy o ochronie praw lokator\xF3w"],
  ["u.o.l.", "ustawy o ochronie praw lokator\xF3w"]
];
var STATUTE_TITLE_PATTERNS = STATUTE_TITLES.map(([dotted, title]) => [
  new RegExp(`(?<![\\p{L}.])${dotted.replace(/\./g, "\\.\\s?").replace(/\\s\?$/, "")}(?![\\p{L}])`, "giu"),
  `${title} (${dotted})`
]);

// src/verification-ledger.ts
var FRESHNESS_MAX_AGE_MS = 7 * 24 * 60 * 60 * 1e3;

// src/core-law-search.ts
var STOPWORDS = new Set(
  "a aby albo ale bez by byc byl byla bylo czy dla do gdy gdzie i ich ile im jak jaka jakie jaki jest jestem jego jej juz ktora ktore ktory kto lub ma mam mi moge moze mozna na nad nie niz o od oraz po pod przez przy sa sie so ta tak tego tej to tu ty w we wiec z za ze zeby zgodnie art ust pkt lit par paragraf ustawa ustawy kodeks kodeksu prosze czym jesli jezeli co mnie moj moja moje".split(" ")
);

// src/core-law-footnotes.ts
var NOTE_START = /^(\d{1,3})\)\s+(?=\p{Lu})/u;
var NOTE_START_SMALL = /^(\d{1,3}) ?\)\s+(?=\p{Lu})/u;
var NOTE_VOCABULARY = /^(?:W brzmieniu|W tym brzmieniu|Zdani[ae]|Wyraz|Dodan|Uchylon|Skreślon|Ze zmian|Przez art|Zmian[ay] tekstu|Niniejsz|Oznaczenie|Utracił|Utracił[ay]|Z dniem|Stosownie|Na podstawie|Część wspólna|Wyrok|Uznan|Tracą|Obowiązuje|Wejdzie|Wchodzi|Uchylony|Uchylona|Uchylone|Utrac|Nowe brzmienie|Obecnie|Treść|Zgodnie z|Ustawa|Art\. \d)/u;
var NOTE_MARKER = /(?<![\p{L}\d])(\d{1,3})(?: \)(?=\s|$|[.,;:)])|\)(?= ?\)))/gu;
function extractPageFootnotes(pageTexts) {
  const footnotes = {};
  let open = null;
  const pages = pageTexts.map((page) => {
    if (!page.includes(SMALL_LINE_MARK)) return page;
    const lines = page.split("\n");
    let start = lines.length;
    while (start > 0 && (lines[start - 1].startsWith(SMALL_LINE_MARK) || !lines[start - 1].trim())) start -= 1;
    const block = lines.slice(start).map((line) => line.replaceAll(SMALL_LINE_MARK, "").trim()).filter(Boolean);
    const numbered = block.some((line) => NOTE_START_SMALL.test(line));
    if (!block.length || !numbered && open === null) return page.replaceAll(SMALL_LINE_MARK, "");
    if (open === null && block.length * 2 > lines.filter((line) => line.trim()).length) {
      const first = block.map((line) => NOTE_START_SMALL.exec(line)?.[1]).find((number) => number !== void 0);
      const above = lines.slice(0, start).join("\n").replaceAll(SMALL_LINE_MARK, "");
      if (first === void 0 || !new RegExp(`(?<![\\p{L}\\d])${first} ?\\)`, "u").test(above)) return page.replaceAll(SMALL_LINE_MARK, "");
    }
    let current = NOTE_START_SMALL.test(block[0]) ? null : open;
    for (const line of block) {
      const number = NOTE_START_SMALL.exec(line)?.[1];
      if (number) {
        current = number;
        footnotes[number] = line.replace(NOTE_START_SMALL, "").trim();
      } else if (current) {
        footnotes[current] = `${footnotes[current]} ${line}`.trim();
      }
    }
    open = current;
    return lines.slice(0, start).join("\n").replaceAll(SMALL_LINE_MARK, "");
  });
  if (pages.some((page, index) => page !== pageTexts[index])) return { pages: pages.map(spacedMarkers), footnotes };
  return extractFootnotesByContent(pageTexts, footnotes);
}
function spacedMarkers(page) {
  return page.replace(/\) (\d{1,3})\)(?=\s|$)/gu, ") $1 )");
}
function extractFootnotesByContent(pageTexts, footnotes) {
  const pages = pageTexts.map((page) => {
    const lines = page.split("\n");
    const start = lines.findIndex((line, index) => {
      const number = NOTE_START.exec(line)?.[1];
      if (!number || !NOTE_VOCABULARY.test(line.replace(NOTE_START, ""))) return false;
      if (lines.slice(index + 1).some((next) => /^(?:Art\.\s*\d|§\s*\d+[a-z]*\.)/u.test(next))) return false;
      const above = lines.slice(0, index).join("\n");
      return new RegExp(`[^\\n\\d]\\s?${number}\\s?\\)`, "u").test(above);
    });
    if (start < 0) return page;
    let current = null;
    for (const line of lines.slice(start)) {
      const number = NOTE_START.exec(line)?.[1];
      if (number) {
        current = number;
        footnotes[number] = line.replace(NOTE_START, "").trim();
      } else if (current) {
        footnotes[current] = `${footnotes[current]} ${line.trim()}`.trim();
      }
    }
    return lines.slice(0, start).join("\n");
  });
  return { pages, footnotes };
}
var STRUCTURE_HEADING = /\n(?:(?:KSIĘGA|CZĘŚĆ|Część|TYTUŁ|Tytuł|DZIAŁ|Dział|Rozdział|ROZDZIAŁ|Oddział|ODDZIAŁ|Podrozdział)\s+(?:[IVXLCDM]+[a-z]{0,2}|\d+[a-z]*(?:\s*\[\s*\d+\s*\]|\s+\d{1,2}(?=\s*\n))?|[A-ZĄĆĘŁŃÓŚŹŻ]+)(?:\s|$)|Załącznik(?:i|\s+nr\s+\d+)?\s+do\s+ustawy\s)/u;
function stripTrailingHeadings(text) {
  const match = STRUCTURE_HEADING.exec(text);
  return match ? text.slice(0, match.index).trimEnd() : text;
}
var LABEL_MARKER = /(?<=^(?:§ \d+[a-z]*(?:\s*\[\s*\d+[a-z]*\s*\])?|\d+[a-z]*|Art\.\s*\d+[a-z]*(?:\s*\[\s*\d+[a-z]*\s*\][a-z]*|\s+\d{1,3}[a-z]*)?)\s*\.\s*)(\d{1,3})\)(?=\s+(?:\p{Lu}|\d+[a-z]*\.\s|§))/gmu;
var POINT_LINE = /^(\d{1,3})[a-z]*\)\s/u;
var SPACED_POINT = /^(\d{1,3})([a-z]*) \)(?=\s)/u;
function protectPointLabels(text) {
  const lines = text.split("\n");
  const number = (line) => {
    const match = line === void 0 ? null : POINT_LINE.exec(line) ?? SPACED_POINT.exec(line);
    return match ? Number(match[1]) : null;
  };
  return lines.map((line, index) => {
    const spaced = SPACED_POINT.exec(line);
    if (!spaced) return line;
    const own = Number(spaced[1]);
    const before = lines.slice(0, index).reverse().find((other) => number(other) !== null);
    const after = lines.slice(index + 1).find((other) => number(other) !== null);
    const neighbour = number(before) === own - 1 || number(after) === own + 1;
    return neighbour ? line.replace(SPACED_POINT, "$1$2)") : line;
  }).join("\n");
}
function articleFootnotes(text, footnotes) {
  const notes = [];
  const strip = (marker, number) => {
    if (footnotes[number] === void 0) return marker;
    notes.push(number);
    return "";
  };
  const cleaned = protectPointLabels(text).replace(NOTE_MARKER, strip).replace(
    LABEL_MARKER,
    (marker, number) => NOTE_VOCABULARY.test(footnotes[number] ?? "") ? strip(marker, number) : marker
  );
  return { text: cleaned.replace(/[ \t]{2,}/g, " ").replace(/ +\n/g, "\n"), notes };
}
function futureDate(note) {
  const match = /[Ww]ejd(?:zie|ą) w życie z dniem (\d{1,2}) (\p{L}+) (\d{4}) r\./u.exec(note);
  return match ? isoDate(match[3], monthNumber(match[2]) ?? 0, match[1]) : null;
}
var ACT_ENTRY_CLAUSE = /któr[aey] (?:weszł[ay]|wchodzi|wchodzą|wejdzie|wejdą) w życie z dniem \d{1,2} \p{L}+ \d{4} r\./gu;
function noteDate(note, footnotes, depth = 0) {
  const act = depth > 0 ? /któr[aey] (?:weszł[ay]|wchodzi|wchodzą|wejdzie|wejdą) w życie z dniem (\d{1,2} \p{L}+ \d{4} r\.)/u.exec(note)?.[1] : void 0;
  if (act) return futureDate(`wejdzie w \u017Cycie z dniem ${act}`);
  const own = depth === 0 ? futureDate(note.replace(ACT_ENTRY_CLAUSE, "")) : null;
  const direct = own ?? futureDate(note) ?? futureDate(note.replace(/weszł[ay] w życie/u, "wejdzie w \u017Cycie"));
  if (direct || depth >= 3) return direct;
  const next = /o której mowa w odnośniku (\d{1,3})/u.exec(note)?.[1];
  return next && footnotes[next] !== void 0 ? noteDate(footnotes[next], footnotes, depth + 1) : null;
}
var ARTICLE_LABEL = String.raw`Art\.\s*\d+[a-z]*(?:\s*\[\s*\d+[a-z]*\s*\]\s*[a-z]*|\s+\d{1,3}[a-z]*(?=\s+\.))?\s*\.`;
var UNIT_LABEL = new RegExp(String.raw`^(${ARTICLE_LABEL}|§ \d+[a-z]*(?:\s*\[\s*\d+[a-z]*\s*\]|\s+\d{1,2}(?=\s*\.))?\s*\.|\d+[a-z]*\.(?=\s)|\d+[a-z]*\)|[a-z]{1,2}\))`, "u");
var UNIT_LINE = new RegExp(String.raw`^(${ARTICLE_LABEL}|§ \d+[a-z]*(?:\s*\[\s*\d+[a-z]*\s*\]|\s+\d{1,2}(?=\s*\.))?\s*\.|\d+[a-z]*\.(?=\s)|\d+[a-z]*\)|[a-z]{1,2}\))\s*(?:(\d{1,3}) \)|(?<=[.]\s*)(\d{1,3})\)(?=\s+\p{Lu}))`, "u");
var FIRST_UNIT_IN_HEADING = new RegExp(String.raw`^(${ARTICLE_LABEL})\s+(?=§ \d+[a-z]*(?:\s*\[\s*\d+[a-z]*\s*\])?\s*\.|\d+[a-z]*\.\s)`, "u");
function unitLevel(label) {
  if (label.startsWith("Art")) return -1;
  if (label.startsWith("\xA7")) return 0;
  if (label.endsWith(".")) return 1;
  if (/^\d/u.test(label)) return 2;
  return 3;
}
function articleWording(markedText, footnotes, today) {
  const joinNext = /* @__PURE__ */ new Set();
  const lines = [];
  for (const raw of protectPointLabels(markedText).split("\n")) {
    const line = raw.replace(LABEL_MARKER, (marker, number) => footnotes[number] === void 0 ? marker : `${number} )`);
    const head = FIRST_UNIT_IN_HEADING.exec(line);
    if (head) {
      joinNext.add(lines.length);
      lines.push(head[1], line.slice(head[0].length));
    } else {
      lines.push(line);
    }
  }
  const units = [];
  lines.forEach((line, index) => {
    const unit = UNIT_LINE.exec(line);
    const label = unit?.[1] ?? UNIT_LABEL.exec(line)?.[1];
    if (!label) return;
    const note = unit?.[2] ?? (unit?.[3] && NOTE_VOCABULARY.test(footnotes[unit[3]] ?? "") ? unit[3] : null);
    units.push({ label, level: unitLevel(label), note: note && footnotes[note] !== void 0 ? note : null, start: index, end: lines.length });
  });
  units.forEach((unit, index) => {
    const next = units.slice(index + 1).find((other) => other.level <= unit.level);
    unit.end = next ? next.start : lines.length;
    if (unit.level < 0 && unit.note === null) {
      const child = units[index + 1] && units[index + 1].start < unit.end ? units[index + 1].start : unit.end;
      const own = lines.slice(unit.start, Math.max(child, unit.start + 1)).join("\n");
      for (const match of own.matchAll(NOTE_MARKER)) {
        if (footnotes[match[1]] !== void 0) {
          unit.note = match[1];
          break;
        }
      }
    }
  });
  const drop = /* @__PURE__ */ new Set();
  const pending = [];
  let unresolved = false;
  units.forEach((unit, index) => {
    const note = unit.note ? footnotes[unit.note] ?? "" : "";
    const until = /[Oo]bowiązuje do wejścia w życie zmiany, o której mowa w odnośniku (\d{1,3})/u.exec(note)?.[1];
    const body = () => lines.slice(unit.start, unit.end).join("\n");
    if (until) {
      const next = units.slice(index + 1).find((other) => other.level <= unit.level);
      const from = noteDate(footnotes[until] ?? "", footnotes);
      const pairs = next !== void 0 && (next.note === until || [...(lines[next.start] ?? "").matchAll(NOTE_MARKER)].some((match) => match[1] === until));
      if (!from || !next || !pairs) {
        unresolved = true;
        return;
      }
      const [keep, skip] = today < from ? [unit, next] : [next, unit];
      for (let line = skip.start; line < skip.end; line += 1) drop.add(line);
      if (today < from) pending.push({ from, text: lines.slice(next.start, next.end).join("\n") });
      void keep;
      return;
    }
    if (/^(?:Dodan[yaei]\b|Wejd(?:zie|ą) w życie)/u.test(note)) {
      const from = noteDate(note, footnotes);
      if (from && today < from) {
        for (let line = unit.start; line < unit.end; line += 1) drop.add(line);
        pending.push({ from, text: body() });
      }
    } else if (/wejdzie w życie/u.test(note) && !noteDate(note, footnotes)) {
      unresolved = true;
    }
  });
  const unitNotes = new Set(units.map((unit) => unit.note).filter((note) => note !== null));
  lines.forEach((line, index) => {
    if (drop.has(index)) return;
    for (const match of line.matchAll(NOTE_MARKER)) {
      const number = match[1];
      if (!unitNotes.has(number) && /obowiązuje do wejścia w życie zmiany/u.test(footnotes[number] ?? "")) unresolved = true;
    }
  });
  const keptLines = [];
  let glue = false;
  lines.forEach((line, index) => {
    if (drop.has(index)) return;
    if (glue && keptLines.length) keptLines[keptLines.length - 1] += ` ${line}`;
    else keptLines.push(line);
    glue = joinNext.has(index);
  });
  const kept = keptLines.map((line) => line.replace(LABEL_MARKER, (marker, number) => footnotes[number] === void 0 ? marker : "")).join("\n");
  return {
    text: kept.replace(NOTE_MARKER, (marker, number) => footnotes[number] === void 0 ? marker : "").replace(/[ \t]{2,}/g, " ").replace(/ +\n/g, "\n"),
    pending,
    unresolved
  };
}
function hasPendingWording(markedText, footnotes, today) {
  const wording = articleWording(markedText, footnotes, today);
  return wording.unresolved || wording.pending.length > 0;
}

// src/jurisdiction.ts
import { AsyncLocalStorage as AsyncLocalStorage2 } from "node:async_hooks";

// src/eli/eli-countries.ts
var pad = (value) => String(value ?? "").padStart(2, "0");
var parts = (...values) => values.filter((value) => value !== void 0 && value !== "").map((value) => encodeURIComponent(String(value))).join("/");
var REGISTER = (country) => `https://eur-lex.europa.eu/eli-register/${country}.html`;
var ELI_COUNTRIES = [
  {
    code: "PL",
    name: "Polska",
    family: "kontynentalne",
    portal: "https://eli.gov.pl, https://api.sejm.gov.pl/eli",
    pillars: "1, 2, 3",
    template: "https://eli.gov.pl/eli/{journal}/{year}/{position}/{ogl|tj|uj}/pol/{pdf|html}",
    consolidation: "osobny-akt",
    consolidatedVersion: "tj (tekst jednolity \u2014 osobna pozycja Dz.U.)",
    example: "https://eli.gov.pl/eli/DU/2026/795/tj/pol/pdf",
    api: { url: "https://api.sejm.gov.pl/eli", kind: "REST", auth: "brak", probe: "https://api.sejm.gov.pl/eli/acts/DU/2026/795", checked: "200 application/json" },
    text: { reading: "PE\u0141NY", note: "eli.gov.pl i API Sejmu: tekst, t.j., nowelizacje (weryfikacja przepis\xF3w w aplikacji)" },
    source: REGISTER("poland"),
    level: "PE\u0141NA",
    checked: "200",
    build: (ref) => `https://eli.gov.pl/eli/${parts(ref.type, ref.year, ref.number, ref.version ?? "ogl", ref.language ?? "pol", ref.format ?? "pdf")}`
  },
  {
    code: "AT",
    name: "Austria",
    family: "kontynentalne",
    portal: "https://www.ris.bka.gv.at",
    pillars: "1 (4 aplikacje RIS)",
    template: "https://www.ris.bka.gv.at/eli/bgbl/{I|II|III}/{year}/{number}/{date} (dziennik); \u2026/eli/bgbl/{year}/{number}/{unit}/{NOR-id} (prawo skonsolidowane)",
    consolidation: "wersja-z-data",
    example: "https://www.ris.bka.gv.at/eli/bgbl/I/2018/30/20180516",
    api: { url: "https://data.bka.gv.at/ris/api/v2.6", kind: "REST", auth: "brak", probe: "https://data.bka.gv.at/ris/api/v2.6/Bundesrecht?Applikation=BrKons&Titel=ABGB", checked: "200 application/json (OgdSearchResult)" },
    text: { reading: "CZYTNIK", note: "readAustria: API RIS OGD (bez klucza) Titel + Abschnitt \u2192 XML normy z ogd.ris.bka.gv.at; ostatnia zmiana i data wej\u015Bcia w \u017Cycie; portal www.ris.bka.gv.at blokuje automaty" },
    source: REGISTER("austria"),
    level: "ADRES-NIEPOTWIERDZONY",
    checked: "503",
    // The authentic gazette only: the consolidated address needs RIS's own NOR identifier.
    build: (ref) => `https://www.ris.bka.gv.at/eli/bgbl/${parts(ref.type, ref.year, ref.number, ref.pointInTime)}`
  },
  {
    code: "BE",
    name: "Belgia",
    family: "kontynentalne",
    portal: "https://www.ejustice.just.fgov.be/eli/",
    pillars: "1",
    template: "https://www.ejustice.just.fgov.be/eli/{type}/{YYYY}/{MM}/{DD}/{unique id}/{moniteur|justel}",
    consolidation: "wersja-bez-mocy",
    consolidatedVersion: "justel (wersja skonsolidowana bez mocy prawnej); moniteur = tekst pierwotny",
    example: "https://www.ejustice.just.fgov.be/eli/loi/2014/04/25/2014003194/justel",
    text: { reading: "CZYTNIK", note: "readBelgium: Justel, akty zmieniaj\u0105ce z dat\u0105 wej\u015Bcia w \u017Cycie (bez mocy prawnej)" },
    source: REGISTER("belgium"),
    level: "ADRES",
    checked: "200",
    build: (ref) => `https://www.ejustice.just.fgov.be/eli/${parts(ref.type, ref.year, pad(ref.month), pad(ref.day), ref.number, ref.version ?? "justel")}`
  },
  {
    code: "DK",
    name: "Dania",
    family: "nordyckie",
    portal: "https://www.retsinformation.dk/eli",
    pillars: "1, 2, 3",
    template: "https://www.retsinformation.dk/eli/{domain}/{year}/{natural identifier}/{pdf|html|xml}",
    consolidation: "osobny-akt",
    consolidatedVersion: "LBK (lovbekendtg\xF8relse): osobny akt z list\u0105 uwzgl\u0119dnionych zmian, jak polski t.j.",
    example: "https://www.retsinformation.dk/eli/lta/2014/1308",
    api: { url: "https://api.retsinformation.dk/v1/Documents", kind: "REST", auth: "brak", probe: "?date={dzie\u0144 z ostatnich 10 dni}", checked: "200 (lista zmian dnia; starsza data = 400)" },
    text: { reading: "CZYTNIK", note: "src/eli/readers.ts readDenmark: XML LexDania przez ELI \u2026/xml" },
    source: REGISTER("denmark"),
    level: "ADRES",
    checked: "200",
    build: (ref) => `https://www.retsinformation.dk/eli/${parts(ref.type, ref.year, ref.number, ref.format)}`
  },
  {
    code: "FI",
    name: "Finlandia",
    family: "nordyckie",
    portal: "https://data.finlex.fi",
    pillars: "1, 2, 3",
    template: "https://data.finlex.fi/eli/sd/{year}/{number}/{alkup|ajantasa}\u2026 (opis: data.finlex.fi/fi/urit)",
    consolidation: "wersja-z-data",
    example: "https://data.finlex.fi/eli/sd/2008/521/alkup.html",
    api: { url: "https://opendata.finlex.fi/finlex/avoindata/v1", kind: "AKN", auth: "brak", probe: "/akn/fi/act/statute-consolidated/list?page=1&limit=1", checked: "200 application/json (URI Akoma Ntoso)" },
    text: { reading: "CZYTNIK", note: "src/eli/readers.ts readFinland: API Finlex AKN bez klucza, \u2026/statute-consolidated/{rok}/{nr} (bez j\u0119zyka i wersji) zwraca najnowsze wyra\u017Cenia fin/swe; stare akty w cz\u0119\u015Bciach pod {nr}-001; tekst ujednolicony bez mocy (FRBRauthoritative false), pierwotny z moc\u0105: \u2026/statute/{rok}/{nr}/fin@" },
    source: REGISTER("finland"),
    level: "BRAK-SZABLONU",
    // The register's example and its template page answer 404: the service moved.
    checked: "404 (przyk\u0142ad i strona szablonu)"
  },
  {
    code: "FR",
    name: "Francja",
    family: "kontynentalne",
    portal: "https://www.legifrance.gouv.fr/eli/",
    pillars: "1",
    template: "https://www.legifrance.gouv.fr/eli/{type}/{year}/{month}/{day}/{natural identifier}/{version}/{level}",
    consolidation: "wersja-bez-mocy",
    example: "https://www.legifrance.gouv.fr/eli/loi/2023/4/14/2023-270/jo/texte",
    api: { url: "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app", kind: "REST", auth: "klucz", probe: "/consult/ping bez klucza", checked: "400 (wymaga OAuth PISTE: konto piste.gouv.fr, aplikacja z subskrypcj\u0105 API L\xE9gifrance i zgod\u0105 na CGU, token client_credentials z https://oauth.piste.gouv.fr/api/oauth/token, sandbox: sandbox-oauth.piste.gouv.fr; serwer token\xF3w odpowiada invalid_client bez kluczy)" },
    text: { reading: "CZYTNIK", note: "src/eli/fr-legi.ts: lokalny indeks zrzutu LEGI (otwarte dane DILA, echanges.dila.gouv.fr/OPENDATA/LEGI, oko\u0142o 1,2 GB, bez klucza; budowa: Ustawienia > Aplikacja > Prawo francuskie (LEGI)); kodeksy obowi\u0105zuj\u0105ce, wszystkie wersje artyku\u0142\xF3w z datami; portal: Cloudflare; alternatywa: API L\xE9gifrance przez PISTE (OAuth)" },
    source: REGISTER("france"),
    level: "ADRES-NIEPOTWIERDZONY",
    checked: "403 (blokada automat\xF3w)",
    build: (ref) => `https://www.legifrance.gouv.fr/eli/${parts(ref.type, ref.year, ref.month, ref.day, ref.number, ref.version ?? "jo", "texte")}`
  },
  {
    code: "DE",
    name: "Niemcy",
    family: "kontynentalne",
    portal: "https://www.recht.bund.de",
    pillars: "1",
    consolidation: "wersja-z-data",
    // NeuRIS (rechtsinformationen.bund.de), test phase: ELI identifiers of the consolidated
    // versions (eli/bund/bgbl-1/{year}/s{page}/{version date}/{n}/deu/{date}/regelungstext-1.html),
    // text readable; on 2026-11-08 5 517 acts, BGB, StGB, ZPO and GG not among them.
    api: { url: "https://testphase.rechtsinformationen.bund.de/v1/legislation", kind: "REST", auth: "brak", probe: "https://testphase.rechtsinformationen.bund.de/v1/legislation?size=1", checked: "200 application/json (faza testowa; 5517 akt\xF3w, bez BGB/StGB/ZPO/GG; produkcja api.rechtsinformationen.bund.de zablokowana przez proxy sieci aplikacji)" },
    text: { reading: "CZYTNIK", note: "readGermany: gesetze-im-internet.de (nieurz\u0119dowy, kodeksy); NeuRIS (faza testowa, bez BGB/StGB/ZPO/GG)" },
    source: REGISTER("germany"),
    level: "BRAK-SZABLONU",
    checked: "rejestr nie podaje szablonu"
  },
  {
    code: "IT",
    name: "W\u0142ochy",
    family: "kontynentalne",
    portal: "https://www.gazzettaufficiale.it/eli/",
    pillars: "1, 2, 3",
    template: "https://www.gazzettaufficiale.it/eli/id/{yyyy}/{mm}/{dd}/{codiceRedazionale}/{tipoSerie}",
    consolidation: "wersja-z-data",
    example: "https://www.gazzettaufficiale.it/eli/id/2015/04/16/15G00055/sg",
    text: { reading: "CZYTNIK", note: "readItaly: Normattiva (akty samodzielne); artyku\u0142y kodeks\xF3w z za\u0142\u0105cznik\xF3w \u0142adowane osobno \u2014 do zbadania" },
    source: REGISTER("italy"),
    level: "ADRES",
    checked: "200",
    build: (ref) => `https://www.gazzettaufficiale.it/eli/id/${parts(ref.year, pad(ref.month), pad(ref.day), ref.number, ref.type)}`
  },
  {
    code: "LU",
    name: "Luksemburg",
    family: "kontynentalne",
    portal: "https://legilux.public.lu/eli",
    pillars: "1, 2, 3",
    template: "http://data.legilux.public.lu/eli/etat/{serie}/{type}/{year}/{month}/{day}/{ID}",
    consolidation: "nieustalone",
    example: "http://data.legilux.public.lu/eli/etat/leg/loi/2017/06/13/a566/jo",
    api: { url: "https://data.legilux.public.lu/sparqlendpoint", kind: "SPARQL", auth: "brak", probe: "ASK {?s ?p ?o}", checked: "200 boolean true" },
    text: { reading: "CZYTNIK", note: "readLuxembourg: ELI aktu \u2192 SPARQL (jolux:isExemplifiedBy) \u2192 Akoma Ntoso XML z filestore (legalValue: officiel); kodeksy skonsolidowane: ELI code/{kod}/art_N/{data} i PDF z dat\u0105" },
    source: REGISTER("luxembourg"),
    level: "ADRES-NIEPOTWIERDZONY",
    checked: "po\u0142\u0105czenie zerwane",
    build: (ref) => `http://data.legilux.public.lu/eli/etat/leg/${parts(ref.type, ref.year, pad(ref.month), pad(ref.day), ref.number, ref.version ?? "jo")}`
  },
  {
    code: "NO",
    name: "Norwegia",
    family: "nordyckie",
    portal: "https://lovdata.no/eli/",
    pillars: "1, 2, 3 (beta)",
    template: "/eli/{jurisdiction}/{type}/{year}/{month}/{day}/{natural_identifier}/{level\u2026}/{version}/{point in time}/{language}/{format} (wzorzec og\xF3lny; adresy: lovdata.no/eli)",
    consolidation: "wersja-z-data",
    api: { url: "https://api.lovdata.no", kind: "REST", auth: "brak", probe: "/v1/publicData/list", checked: "405 (\u015Bcie\u017Cka do potwierdzenia)" },
    text: { reading: "BLOKADA", note: "Lovdata (lovdata.no i api.lovdata.no, dane otwarte NLOD): z sieci aplikacji 405 \u201ERequest stopped by Varnish IPS\u201D dla ka\u017Cdego \u017C\u0105dania (2026-11-09); kopia w Internet Archive nieosi\u0105galna; N-Lex nie obejmuje Norwegii; data.stortinget.no odpowiada (projekty i uchwalone ustawy \u2014 nie tekst obowi\u0105zuj\u0105cy). Czytnik po odczycie struktury Lovdata z sieci u\u017Cytkownika" },
    source: REGISTER("norway"),
    level: "BRAK-SZABLONU",
    checked: "405 (strona startowa ELI)"
  },
  {
    code: "PT",
    name: "Portugalia",
    family: "kontynentalne",
    portal: "https://data.dre.pt/eli",
    pillars: "1, 2",
    template: "http://data.dre.pt/eli/{type}/{number}/{year}/{month}/{day}/p/dre/pt/html",
    consolidation: "nieustalone",
    example: "http://data.dre.pt/eli/lei/26/2006/06/30/p/dre/pt/html",
    text: { reading: "PDF", note: "diariodarepublica.pt wymaga JavaScriptu; PDF Di\xE1rio da Rep\xFAblica: files.diariodarepublica.pt/{serie}/{rok}/{mm}/{nr}/{strony}.pdf (odczyt PDF; stare wydania to skany \u2192 OCR/RAG); dados.gov.pt: zbiory DR (wyszukiwanie akt\xF3w); tekst jednolity tylko w portalu" },
    source: REGISTER("portugal"),
    level: "ADRES",
    checked: "200 (przekierowanie do diariodarepublica.pt)",
    build: (ref) => `http://data.dre.pt/eli/${parts(ref.type, ref.number, ref.year, pad(ref.month), pad(ref.day))}/p/dre/pt/html`
  },
  {
    code: "RS",
    name: "Serbia",
    family: "kontynentalne",
    portal: "https://www.pravno-informacioni-sistem.rs",
    pillars: "1, 2, 3",
    template: "http://www.pravno-informacioni-sistem.rs/SlGlasnikPortal/eli/{level}/{type_gazette}/{passed_by}/{type_document}/{year}/{number}/{serial_number}/{sg|reg}/{point_in_time YYYYMMDD}",
    consolidation: "wersja-z-data",
    consolidatedVersion: "reg (rejestr tekst\xF3w ujednoliconych) + punkt w czasie YYYYMMDD",
    example: "http://www.pravno-informacioni-sistem.rs/SlGlasnikPortal/eli/rep/sgrs/skupstina/zakon/2013/45/4/reg",
    text: { reading: "JS", note: "readParagraf: paragraf.rs/propisi/{nazwa}.html (nieurz\u0119dowy tekst jednolity, tylko do odnalezienia); SlGlasnikPortal i pravno-informacioni-sistem.rs: aplikacje JavaScript; parlament.gov.rs odpowiada (PDF uchwalonych ustaw); nieurz\u0119dowy tekst jednolity: paragraf.rs/propisi/{nazwa}.html (odpowiada) \u2014 tylko do odnalezienia artyku\u0142u" },
    source: REGISTER("serbia"),
    level: "ADRES",
    checked: "200",
    // type = "{passed_by}/{type_document}", e.g. "skupstina/zakon"; number = "{number}/{serial}".
    build: (ref) => `http://www.pravno-informacioni-sistem.rs/SlGlasnikPortal/eli/rep/sgrs/${ref.type.split("/").map(encodeURIComponent).join("/")}/${encodeURIComponent(String(ref.year))}/${ref.number.split("/").map(encodeURIComponent).join("/")}/${parts(ref.version ?? "reg", ref.pointInTime)}`
  },
  {
    code: "SI",
    name: "S\u0142owenia",
    family: "kontynentalne",
    portal: "https://pisrs.si/eli",
    pillars: "1, 2 (w budowie)",
    template: "https://pisrs.si/eli/{type}/{SOP}/{npb}/{version number}/{language}/{format}",
    consolidation: "wersja-z-data",
    consolidatedVersion: "npb/{numer wersji} (nieoficjalna wersja skonsolidowana; 0 = akt og\u0142oszony)",
    api: { url: "https://pisrs.si/api", kind: "REST", auth: "brak", probe: "https://pisrs.si/api/rezultat/zbirka/id/ZAKO1263", checked: "200 application/json (karta aktu z wersjami Osnovni, NPB 1\u20264 i plikami HTML/DOCX/PDF)" },
    text: { reading: "CZYTNIK", note: "readPisrs: API PISRS (bez klucza, tak\u017Ce akty po 28.02.2026): karta \u2026/api/rezultat/zbirka/id/{ZAKOnnnn}, tekst wersji \u2026/api/datoteke/integracije/{id pliku HTML}; NPB = tekst jednolity nieurz\u0119dowy; readSlovenia: archiwum Uradni list (uradni-list.si/glasilo-uradni-list-rs/vsebina/{rok}-01-{nr}, wydania do 28.02.2026)" },
    source: REGISTER("slovenia"),
    level: "ADRES-NIEPOTWIERDZONY",
    checked: "407 (proxy sieci aplikacji, 2026-11-08 rano); API pisrs.si/api: 200 (2026-11-08 wieczorem)",
    build: (ref) => `https://pisrs.si/eli/${parts(ref.type, ref.number, "npb", ref.version ?? "0", ref.language ?? "SI", ref.format ?? "html")}`
  },
  {
    code: "ES",
    name: "Hiszpania",
    family: "kontynentalne",
    portal: "https://www.boe.es/eli/, https://elidata.es",
    pillars: "1, 2, 3, 4",
    template: "https://www.boe.es/eli/{jurisdiction}/{type}/{year}/{month}/{day}/{number}/{version}/{version_date}/{language}/{format}",
    consolidation: "wersja-z-data",
    consolidatedVersion: "con/{RRRRMMDD} (bez daty: najnowsza wersja skonsolidowana); dof = tekst og\u0142oszony",
    example: "https://www.boe.es/eli/es/l/2015/10/01/39/con/20220713/spa/html",
    api: { url: "https://www.boe.es/datosabiertos/api/legislacion-consolidada", kind: "REST", auth: "brak", probe: "https://www.boe.es/datosabiertos/api/legislacion-consolidada/id/BOE-A-2015-10565/metadatos", checked: "200 application/json; tekst: \u2026/id/{BOE-A-\u2026}/texto i \u2026/texto/bloque/{a1} (Accept: application/xml), wersje z fecha_vigencia" },
    text: { reading: "CZYTNIK", note: "src/eli/es-boe.ts: artyku\u0142 z API BOE, wersje z fecha_vigencia" },
    source: REGISTER("spain"),
    level: "ADRES",
    checked: "200",
    build: (ref) => `https://www.boe.es/eli/es/${parts(ref.type, ref.year, pad(ref.month), pad(ref.day), ref.number, ref.version ?? "con", ref.pointInTime, ref.language ?? "spa", ref.format ?? "html")}`
  },
  {
    code: "CH",
    name: "Szwajcaria",
    family: "kontynentalne",
    portal: "https://fedlex.data.admin.ch",
    pillars: "1, 2, 3 (Casemates, SPARQL)",
    template: "https://fedlex.data.admin.ch/eli/cc/{year}/{id}/{language} (konwencja: fedlex.data.admin.ch/home/convention)",
    consolidation: "wersja-z-data",
    example: "https://fedlex.data.admin.ch/eli/cc/1958/505_527_527/fr",
    api: { url: "https://fedlex.data.admin.ch/sparqlendpoint", kind: "SPARQL", auth: "brak", probe: "ASK {?s ?p ?o}", checked: "200 boolean true" },
    text: { reading: "CZYTNIK", note: "readSwitzerland: Akoma Ntoso XML wersji z dat\u0105 (filestore \u2026/eli/cc/{id}/{RRRRMMDD}/{lang}/xml/\u2026), adres pliku z SPARQL (jolux:isExemplifiedBy); przypisy ze zmianami (AS, in Kraft seit)" },
    source: REGISTER("switzerland"),
    level: "ADRES",
    checked: "200",
    build: (ref) => `https://fedlex.data.admin.ch/eli/${parts(ref.type ?? "cc", ref.year, ref.number, ref.language ?? "de")}`
  },
  {
    code: "HR",
    name: "Chorwacja",
    family: "kontynentalne",
    portal: "https://narodne-novine.nn.hr/eli",
    pillars: "1 (Narodne novine)",
    template: "https://narodne-novine.nn.hr/eli/{sluzbeni|medunarodni}/{year}/{issue}/{number}\u2026 (z link\xF3w portalu)",
    consolidation: "nieustalone",
    example: "https://narodne-novine.nn.hr/eli/sluzbeni/2023/1/pdf",
    text: { reading: "CZYTNIK", note: "readCroatia: HTML aktu w Narodne novine (clanci/sluzbeni/{RRRR}_{MM}_{wydanie}_{nr}.html; adresy z mapy sitemap_1_{rok}_{wydanie}.xml), tekst og\u0142oszony \u2014 zmiany s\u0105 osobnymi aktami NN, tekstu jednolitego urz\u0119dowego brak (zakon.hr: nieurz\u0119dowy)" },
    source: "https://narodne-novine.nn.hr/about_eli_hr.aspx",
    level: "BRAK-SZABLONU",
    checked: "200 (portal); szablonu aktu rejestr nie podaje"
  },
  {
    code: "CZ",
    name: "Czechy",
    family: "kontynentalne",
    portal: "https://e-sbirka.gov.cz",
    pillars: "1",
    consolidation: "wersja-z-data",
    api: { url: "https://api.e-sbirka.gov.cz", kind: "REST", auth: "klucz", probe: "bez nag\u0142\xF3wka esel-api-access-key", checked: "401 NEPLATNY_API_KLIC (klucz: wniosek do datov\xE9 schr\xE1nky MV 6bnaawp, temat \u201Ee-Sb\xEDrka a e-Legislativa \u2013 registrace REST API\u201D, ocena do 10 dni roboczych; nag\u0142\xF3wek esel-api-access-key)" },
    text: { reading: "CZYTNIK", note: "readCzech: publiczny cache portalu e-Sb\xEDrka (bez klucza): \u2026/sbr-cache/dokumenty-sbirky/{staleUrl} i \u2026/fragmenty; dane otwarte opendata.eselpoint.gov.cz (SPARQL, zbiory JSON-LD); REST API z kluczem MV" },
    source: "https://e-sbirka.gov.cz/pristup-pres-stale-url-a-eli",
    level: "BRAK-SZABLONU",
    checked: "200 (strona schematu \u0142adowana skryptem; schemat do odczytania r\u0119cznie)"
  },
  {
    code: "SK",
    name: "S\u0142owacja",
    family: "kontynentalne",
    portal: "https://www.slov-lex.sk",
    pillars: "1",
    consolidation: "nieustalone",
    text: { reading: "CZYTNIK", note: "readSlovakia: statyczna wersja Slov-Lex bez JavaScriptu, static.slov-lex.sk/static/SK/ZZ/{rok}/{nr}/ = historia wersji z datami obowi\u0105zywania i nowelami, {RRRRMMDD}.html = tekst skonsolidowany obowi\u0105zuj\u0105cy od tego dnia; date wybiera wersj\u0119 (np. 40/1964 Ob\u010Diansky z\xE1konn\xEDk: 69 wersji)" },
    source: REGISTER("slovakia"),
    level: "BRAK-SZABLONU",
    checked: "rejestr nie podaje szablonu"
  },
  {
    code: "HU",
    name: "W\u0119gry",
    family: "kontynentalne",
    portal: "https://njt.hu/eli",
    pillars: "1",
    consolidation: "nieustalone",
    text: { reading: "BRAK-PO\u0141\u0104CZENIA", note: "njt.hu: brak po\u0142\u0105czenia z sieci aplikacji. N-Lex (n-lex.europa.eu/n-lex/legis_hu/jogszabalytar_form) wyszukuje akty (tytu\u0142, Magyar K\xF6zl\xF6ny) \u2014 dzia\u0142a z sieci aplikacji; dokumenty pod nlex.njt.hu/cgi_bin_teszt/njt_doc.exe?docid=\u2026 \u2014 z sieci aplikacji przekroczenie czasu, do sprawdzenia z sieci u\u017Cytkownika" },
    source: "https://njt.hu/eli/urisemak",
    level: "BRAK-SZABLONU",
    checked: "brak odpowiedzi serwera (strona schematu)"
  },
  {
    code: "GR",
    name: "Grecja",
    family: "kontynentalne",
    portal: "https://www.et.gr",
    pillars: "1, 2, 3 (cz\u0119\u015Bciowo)",
    consolidation: "nieustalone",
    text: { reading: "PDF", note: "\u0395\u03B8\u03BD\u03B9\u03BA\u03CC \u03A4\u03C5\u03C0\u03BF\u03B3\u03C1\u03B1\u03C6\u03B5\u03AF\u03BF: \u03A6\u0395\u039A w PDF; search.et.gr (wyszukiwarka \u03A6\u0395\u039A) odpowiada; nieurz\u0119dowe kodiko.gr \u2014 tylko do odnalezienia" },
    source: REGISTER("greece"),
    level: "BRAK-SZABLONU",
    checked: "rejestr nie podaje szablonu"
  },
  {
    code: "RO",
    name: "Rumunia",
    family: "kontynentalne",
    portal: "https://legislatie.just.ro",
    pillars: "1, 2",
    consolidation: "nieustalone",
    text: { reading: "BRAK-PO\u0141\u0104CZENIA", note: "legislatie.just.ro (i jego SOAP), cdep.ro, data.gov.ro, ccr.ro: brak po\u0142\u0105czenia z sieci aplikacji (blokada adres\xF3w centr\xF3w danych). Alternatywy: N-Lex (n-lex.europa.eu/n-lex/legis_ro/rodb_form) \u2014 \u0142\u0105cznik UE do legislatie.just.ro, 2026-11-08 przekroczenie czasu po stronie \u0142\u0105cznika; e-monitor (monitoruloficial.ro): bezp\u0142atne PDF Monitorul Oficial cz. I od 2000 r. (tak\u017Ce republic\u0103ri = teksty jednolite), przegl\u0105darka wymaga sesji przegl\u0105darki \u2014 do okna weryfikacji u\u017Cytkownika; senat.ro odpowiada (projekty, nie teksty jednolite); nieurz\u0119dowe: legex.ro, codulcivil.ro (kodeks cywilny artyku\u0142ami) \u2014 tylko do odnalezienia" },
    source: REGISTER("romania"),
    level: "BRAK-SZABLONU",
    checked: "rejestr nie podaje szablonu; portal: b\u0142\u0105d protoko\u0142u"
  },
  {
    code: "LT",
    name: "Litwa",
    family: "kontynentalne",
    portal: "\u2014",
    pillars: "1 (w trakcie)",
    consolidation: "nieustalone",
    text: { reading: "BLOKADA", note: "2026-11-08: N-Lex ma \u0142\u0105cznik do Seimasu (n-lex.europa.eu/n-lex/legis_lt/seimas_form), wynik niejednoznaczny \u2014 do ponowienia; e-tar.lt i e-seimas.lrs.lt: 403 (Cloudflare); get.data.gov.lt (Spinta, zbi\xF3r TAR): 500 z sieci aplikacji; do sprawdzenia z sieci u\u017Cytkownika" },
    source: REGISTER("lithuania"),
    level: "BRAK-SZABLONU",
    checked: "wdro\u017Cenie w toku"
  },
  {
    code: "NL",
    name: "Holandia",
    family: "kontynentalne",
    portal: "\u2014",
    pillars: "1 (w trakcie)",
    consolidation: "nieustalone",
    text: { reading: "CZYTNIK", note: "readNetherlands: wetten.overheid.nl/{BWBR}/{data}/0" },
    source: REGISTER("netherlands"),
    level: "BRAK-SZABLONU",
    checked: "wdro\u017Cenie w toku"
  },
  {
    code: "SE",
    name: "Szwecja",
    family: "nordyckie",
    portal: "\u2014",
    pillars: "1 (w trakcie)",
    consolidation: "nieustalone",
    text: { reading: "CZYTNIK", note: "readSweden: data.riksdagen.se/dokument/sfs-{rok}-{nr}.text (bez klucza), tekst ujednolicony Regeringskansliet z \u201E\xC4ndrad: t.o.m. SFS \u2026\u201D, rozdzia\u0142y i paragrafy, akt zmieniaj\u0105cy przy paragrafie" },
    source: REGISTER("sweden"),
    level: "BRAK-SZABLONU",
    checked: "wdro\u017Cenie w toku"
  },
  {
    code: "AL",
    name: "Albania",
    family: "kontynentalne",
    portal: "\u2014",
    pillars: "nie podano",
    consolidation: "nieustalone",
    text: { reading: "JS", note: "2026-11-08: qbz.gov.al i parlament.al zwracaj\u0105 pow\u0142ok\u0119 JavaScript; qbz.gov.al: tak\u017Ce adresy ELI (\u2026/eli/ligj/{rok}/{mm}/{dd}/{nr}) zwracaj\u0105 tylko pow\u0142ok\u0119 strony" },
    source: REGISTER("albania"),
    level: "BRAK-SZABLONU",
    checked: "rejestr podaje tylko koordynator\xF3w"
  },
  // Outside the EUR-Lex ELI register (EU members without an entry, Turkey, Ukraine, Moldova and
  // the Balkan states outside the EU): no ELI template, the official portal and what it gives.
  { code: "BG", name: "Bu\u0142garia", family: "kontynentalne", portal: "https://dv.parliament.bg", pillars: "brak w rejestrze", consolidation: "nieustalone", text: { reading: "BRAK-PO\u0141\u0104CZENIA", note: "\u0414\u044A\u0440\u0436\u0430\u0432\u0435\u043D \u0432\u0435\u0441\u0442\u043D\u0438\u043A: dv.parliament.bg odpowiada (JSF, wyszukiwarka wyda\u0144); parliament.bg/bg/laws odpowiada; lex.bg 403. N-Lex (n-lex.europa.eu/n-lex/legis_bg/apis_form, baza APIS) wyszukuje akty \u2014 dzia\u0142a; dokumenty nlex.apis.bg/nlex/docview.aspx?id=\u2026 \u2014 z sieci aplikacji przekroczenie czasu, do sprawdzenia z sieci u\u017Cytkownika" }, source: "https://dv.parliament.bg/DVWeb/index.faces", level: "BRAK-SZABLONU", checked: "200 (portal)" },
  { code: "EE", name: "Estonia", family: "kontynentalne", portal: "https://www.riigiteataja.ee", pillars: "brak w rejestrze", consolidation: "nieustalone", text: { reading: "CZYTNIK", note: "src/eli/readers.ts readEstonia: publiczne API Riigi Teataja bez klucza: wyszukiwarka /api/oigusakt_otsing/1/otsi?pealkiri= (wersje z kehtivus algus/lopp) \u2192 XML wersji /public-api/api/v1/akt/{globaalID}/blob-xml; wersja na dzie\u0144 zdarzenia; strona portalu wymaga JavaScriptu" }, source: "https://www.riigiteataja.ee/", level: "BRAK-SZABLONU", checked: "200 (strona JavaScript)" },
  { code: "LV", name: "\u0141otwa", family: "kontynentalne", portal: "https://likumi.lv", pillars: "brak w rejestrze", consolidation: "wersja-z-data", text: { reading: "CZYTNIK", note: "readLatvia: likumi.lv/ta/id/{id}, akapity p.TV213 (N. pants albo numer artyku\u0142u Kodeksu cywilnego)" }, source: "https://likumi.lv/ta/id/225418", level: "BRAK-SZABLONU", checked: "200 text/html" },
  { code: "TR", name: "Turcja", family: "kontynentalne", portal: "https://www.mevzuat.gov.tr", pillars: "brak ELI", consolidation: "wersja-bez-mocy", text: { reading: "CZYTNIK", note: "readTurkey: HTML aktu z Mevzuat Bilgi Sistemi (\u2026/anasayfa/MevzuatFihristDetayIframe?MevzuatTur={t\xFCr}&MevzuatNo={no}&MevzuatTertip={tertip}, np. 1/4721/5 = T\xFCrk Medeni Kanunu), tekst obowi\u0105zuj\u0105cy z adnotacjami (De\u011Fi\u015Fik/Ek/M\xFClga: data i ustawa zmieniaj\u0105ca); PDF \u2026/MevzuatMetin/{t\xFCr}.{tertip}.{no}.pdf jako zapas; urz\u0119dowy jest tekst w Resm\xEE Gazete (resmigazete.gov.tr, HTML wyda\u0144)" }, source: "https://www.mevzuat.gov.tr/anasayfa/MevzuatFihristDetayIframe?MevzuatTur=1&MevzuatNo=4721&MevzuatTertip=5", level: "BRAK-SZABLONU", checked: "200 text/html (1,49 MB, 1036 artyku\u0142\xF3w)" },
  { code: "GE", name: "Gruzja", family: "kontynentalne", portal: "https://matsne.gov.ge", pillars: "brak ELI", consolidation: "wersja-z-data", text: { reading: "CZYTNIK", note: "readMatsne: Matsne (Legislative Herald of Georgia), \u2026/ka/document/view/{id} (tekst urz\u0119dowy gruzi\u0144ski; /en/ = t\u0142umaczenie), publikacje skonsolidowane z datami (?publication={n}); date wybiera publikacj\u0119 z tego dnia lub ostatni\u0105 wcze\u015Bniejsz\u0105" }, source: "https://matsne.gov.ge/ka/document/view/31702", level: "BRAK-SZABLONU", checked: "200 text/html (Kodeks cywilny, 140 publikacji)" },
  { code: "AM", name: "Armenia", family: "kontynentalne", portal: "https://www.arlis.am", pillars: "brak ELI", consolidation: "nieustalone", text: { reading: "DO-ZBADANIA", note: "2026-11-08: DocumentView.aspx?docid={id} odpowiada, tekst \u0142adowany osobno \u2014 ARLIS odpowiada \u2014 czytnik do zrobienia" }, source: "https://www.arlis.am/", level: "BRAK-SZABLONU", checked: "200 text/html" },
  { code: "AZ", name: "Azerbejd\u017Can", family: "kontynentalne", portal: "https://e-qanun.az", pillars: "brak ELI", consolidation: "nieustalone", text: { reading: "JS", note: "e-qanun.az: pow\u0142oka aplikacji JavaScript" }, source: "https://e-qanun.az/", level: "BRAK-SZABLONU", checked: "200 (pow\u0142oka)" },
  { code: "GB", name: "Wielka Brytania", family: "common-law", portal: "https://www.legislation.gov.uk", pillars: "w\u0142asne identyfikatory", consolidation: "wersja-z-data", api: { url: "https://www.legislation.gov.uk", kind: "REST", auth: "brak", probe: "https://www.legislation.gov.uk/ukpga/1979/54/section/14/data.xml", checked: "200 application/xml" }, text: { reading: "CZYTNIK", note: "readUnitedKingdom: legislation.gov.uk/{typ}/{rok}/{nr}/section/{n} (tekst zrewidowany; /section/{n}/{RRRR-MM-DD} = brzmienie na dzie\u0144), akt zmieniaj\u0105cy z dat\u0105 wej\u015Bcia w \u017Cycie z komentarzy F; Szkocja i Irlandia P\xF3\u0142nocna maj\u0105 odr\u0119bne prawo w cz\u0119\u015Bci dziedzin (zakres terytorialny przy przepisie)" }, caseLaw: { reading: "CZYTNIK", source: "https://caselaw.nationalarchives.gov.uk", note: "readUkJudgment: Find Case Law (The National Archives), /{s\u0105d}/{rok}/{nr}/data.xml, akapity [N], sygnatura neutralna, s\u0105d i data; od 2001 r. (wybrane s\u0105dy), starsze: BAILII (nieurz\u0119dowe)" }, source: "https://www.legislation.gov.uk/developer", level: "BRAK-SZABLONU", checked: "200" },
  { code: "IE", name: "Irlandia", family: "common-law", portal: "https://www.irishstatutebook.ie", pillars: "ELI", consolidation: "osobny-akt", template: "https://www.irishstatutebook.ie/eli/{rok}/act/{nr}/{section/{n}/}enacted/en/html", text: { reading: "CZYTNIK", note: "readIreland: Irish Statute Book, tekst uchwalony (enacted); teksty zrewidowane Law Reform Commission (revisedacts.lawreform.ie) tylko dla cz\u0119\u015Bci akt\xF3w; przy rozbie\u017Cno\u015Bci tekst\xF3w ustawy rozstrzyga tekst w j\u0119zyku narodowym \u2014 irlandzkim (Konstytucja, art. 25 ust. 4 pkt 6\xB0, odczyt z irishstatutebook.ie 2026-11-09)" }, caseLaw: { reading: "CZYTNIK", source: "https://judgments.courts.ie", note: "judgments.courts.ie/judgments/{id}: strona orzeczenia (s\u0105d, s\u0119dzia, sygnatura neutralna [RRRR] IEHC/IECA/IESC N, data wydania) i PDF wyroku; numeracja akapit\xF3w z tekstu orzeczenia (1., 1.2)" }, source: "https://www.irishstatutebook.ie/", level: "ADRES", checked: "200", build: (ref) => `https://www.irishstatutebook.ie/eli/${parts(ref.year, "act", ref.number, "enacted", ref.language ?? "en", ref.format ?? "html")}` },
  { code: "CY", name: "Cypr", family: "mieszane", portal: "https://www.cylaw.org", pillars: "brak ELI", consolidation: "nieustalone", familyNote: "System mieszany: prawo um\xF3w, delikt\xF3w i procedura oparte na prawie angielskim (np. ustawa o umowach, \u039A\u0395\u03A6.149, art. 2: wyk\u0142adnia wed\u0142ug zasad prawa angielskiego \u2014 odczyt z CyLaw 2026-11-08), pozosta\u0142e dziedziny i rola precedensu \u2014 do ustalenia w \u017Ar\xF3d\u0142ach (nie odczytano w sesji).", text: { reading: "CZYTNIK", note: "readCyprus: CyLaw (\u03A0\u03B1\u03B3\u03BA\u03CD\u03C0\u03C1\u03B9\u03BF\u03C2 \u0394\u03B9\u03BA\u03B7\u03B3\u03BF\u03C1\u03B9\u03BA\u03CC\u03C2 \u03A3\u03CD\u03BB\u03BB\u03BF\u03B3\u03BF\u03C2), tekst jednolity nieurz\u0119dowy z histori\u0105 zmian przy przepisie, \u2026/nomoi/enop/non-ind/{id}/full.html (windows-1253); urz\u0119dowa jest \u0395\u03C0\u03AF\u03C3\u03B7\u03BC\u03B7 \u0395\u03C6\u03B7\u03BC\u03B5\u03C1\u03AF\u03B4\u03B1" }, caseLaw: { reading: "CZYTNIK", source: "https://www.cylaw.org/apofaseis.html", note: "readCyprusJudgment: CyLaw, \u2026/cgi-bin/open.pl?file=/{supreme|courtOfAppeal|apofaseis|administrative|areiospagos}/\u2026htm (windows-1253), s\u0105d z nag\u0142\xF3wka; akapity \xB6N nadaje czytnik (orzeczenie ich nie numeruje) \u2014 nieurz\u0119dowe, rola precedensu do ustalenia" }, source: "https://www.cylaw.org/", level: "BRAK-SZABLONU", checked: "200 text/html" },
  { code: "US", name: "Stany Zjednoczone", family: "common-law", portal: "https://www.govinfo.gov", pillars: "brak ELI", consolidation: "wersja-z-data", text: { reading: "CZYTNIK", note: "readUsCode: GovInfo (GPO) govinfo.gov/link/uscode/{tytu\u0142}/{sekcja}, United States Code z notami zmian; prawo federalne; prawo stanowe (umowy, delikty, rodzina, wi\u0119kszo\u015B\u0107 prawa karnego) osobne dla ka\u017Cdego stanu \u2014 czytnik kodeks\xF3w stanowych, DC i terytori\xF3w (us-states.ts: 44 z 56 jurysdykcji czytane wprost, w tym Kalifornia (baza pubinfo) i New Jersey (plik pobra\u0144 Legislatury), oraz NY i NM po weryfikacji przegl\u0105darki w oknie aplikacji (jak sn.pl), Georgia z otwartej publikacji urz\u0119dowego tekstu (Georgia Commons), AR, MS, TN tylko archiwum z dat\u0105; AL, IN, SD oraz jako narz\u0119dzie r\xF3wnowa\u017Cne dla 47 jurysdykcji \u2014 migawka Open US Law (Vaquill) ze stron stan\xF3w; LexisNexis to konkurencja, nie \u017Ar\xF3d\u0142o; pozosta\u0142e z powodem: LexisNexis, antybot, aplikacja JS, API z kluczem); eCFR (ecfr.gov/api) dla rozporz\u0105dze\u0144" }, caseLaw: { reading: "CZYTNIK", source: "https://static.case.law", note: "readCapCase: Caselaw Access Project (Harvard), static.case.law/{reporter}/{tom}/cases/{strona}-{nn}.json, orzeczenia do 2020 r. (opinia wi\u0119kszo\u015Bci, zdania odr\u0119bne); nowsze: CourtListener (API z kluczem)" }, source: "https://www.govinfo.gov/developers", level: "BRAK-SZABLONU", checked: "200" },
  { code: "UA", name: "Ukraina", family: "kontynentalne", portal: "https://zakon.rada.gov.ua", pillars: "brak ELI", consolidation: "wersja-z-data", text: { reading: "BRAK-PO\u0141\u0104CZENIA", note: "2026-11-08: data.gov.ua nie ma zbioru ustaw Rady (tylko wykazy akt\xF3w lokalnych); zakon.rada.gov.ua, data.rada.gov.ua (\u2026/laws/show/{nr}.txt) i reestr.minjust.gov.ua: po\u0142\u0105czenie zerwane z sieci aplikacji, www.rada.gov.ua odpowiada; do sprawdzenia z sieci u\u017Cytkownika; nieurz\u0119dowe kodeksy.com.ua/{kodeks}/statja-{n}.htm (z odes\u0142aniem do Rady) \u2014 tylko do odnalezienia artyku\u0142u" }, source: "https://zakon.rada.gov.ua/", level: "BRAK-SZABLONU", checked: "po\u0142\u0105czenie zerwane (zakon i data.rada.gov.ua, reestr.minjust.gov.ua); www.rada.gov.ua 200" },
  { code: "MD", name: "Mo\u0142dawia", family: "kontynentalne", portal: "https://www.legis.md", pillars: "brak ELI", consolidation: "nieustalone", text: { reading: "BLOKADA", note: "legis.md i parlament.md: 403 dla automat\xF3w; monitorul.gov.md (Monitorul Oficial) odpowiada \u2014 dziennik urz\u0119dowy, do zbadania odczyt aktu" }, source: "https://www.legis.md/", level: "BRAK-SZABLONU", checked: "403" },
  { code: "ME", name: "Czarnog\xF3ra", family: "kontynentalne", portal: "https://www.sluzbenilist.me", pillars: "brak ELI", consolidation: "nieustalone", text: { reading: "DO-ZBADANIA", note: "readParagraf: paragraf.me/propisi-crnegore/{nazwa}.html (nieurz\u0119dowy tekst jednolity, tylko do odnalezienia); sluzbenilist.me odpowiada (Slu\u017Ebeni list CG); akty do odnalezienia w PIS" }, source: "https://www.sluzbenilist.me/", level: "BRAK-SZABLONU", checked: "200 (portal)" },
  { code: "MK", name: "Macedonia P\xF3\u0142nocna", family: "kontynentalne", portal: "http://www.slvesnik.com.mk", pillars: "brak ELI", consolidation: "nieustalone", text: { reading: "BRAK-PO\u0141\u0104CZENIA", note: "2026-11-08: slvesnik.com.mk nadal bez po\u0142\u0105czenia; pravda.gov.mk (Ministerstwo Sprawiedliwo\u015Bci) odpowiada \u2014 do zbadania; \u0421\u043B\u0443\u0436\u0431\u0435\u043D \u0432\u0435\u0441\u043D\u0438\u043A: odrzucony przez proxy sieci aplikacji" }, source: "http://www.slvesnik.com.mk/", level: "BRAK-SZABLONU", checked: "proxy" },
  { code: "BA", name: "Bo\u015Bnia i Hercegowina", family: "kontynentalne", portal: "http://www.sluzbenilist.ba", pillars: "brak ELI", consolidation: "nieustalone", text: { reading: "DO-ZBADANIA", note: "readParagraf: paragraf.ba (nieurz\u0119dowy, tylko do odnalezienia); Slu\u017Ebeni list BiH: strona startowa odpowiada; prawo podzielone (BiH, FBiH, RS, Br\u010Dko)" }, source: "http://www.sluzbenilist.ba/", level: "BRAK-SZABLONU", checked: "200 (portal)" },
  { code: "XK", name: "Kosowo", family: "kontynentalne", portal: "https://gzk.rks-gov.net", pillars: "brak ELI", consolidation: "nieustalone", text: { reading: "CZYTNIK", note: "readKosovo: Gazeta Zyrtare, tekst aktu ActDocumentDetail.aspx?ActID={id} (Neni N) i status ActDetail.aspx?ActID={id} (uchylenie \u201EI shfuqizuar\u201D, akty zmieniaj\u0105ce z dat\u0105 publikacji); tekst pierwotny, bez tekstu jednolitego" }, source: "https://gzk.rks-gov.net/ActDocumentDetail.aspx?ActID=18413", level: "BRAK-SZABLONU", checked: "200 text/html (Kodi Penal 06/L-074)" },
  { code: "RW", name: "Rwanda", family: "mieszane", portal: "https://www.amategeko.gov.rw", pillars: "brak ELI", consolidation: "nieustalone", familyNote: "Rodzina prawa nienazwana w ustawach \u2014 oznaczenie \u201Emieszane\u201D robocze. Hierarchia: Konstytucja, ustawa organiczna, ratyfikowane umowy mi\u0119dzynarodowe, ustawa zwyk\u0142a, rozporz\u0105dzenia (art. 95 Konstytucji); prawo zwyczajowe pomocniczo (art. 174 ust. 3). J\u0119zyki urz\u0119dowe: kinyarwanda, angielski, francuski (art. 8); przy rozbie\u017Cno\u015Bci rozstrzyga j\u0119zyk uchwalenia (art. 96 ust. 4) \u2014 Konstytucja w Official Gazette, odczyt z amategeko.gov.rw 2026-12-23.", text: { reading: "CZYTNIK", note: "readRwanda (rwanda.ts): amategeko.gov.rw, urz\u0119dowy portal; /view/doc/{dokument}/{plik}?lang=en|rw|fr (kolumna Official Gazette, Article N), /search/results?search={s\u0142owa}&section=1.1 (obowi\u0105zuj\u0105ce) | 1.2 (uchylone) | 2.1 (orzeczenia); teksty og\u0142oszone, bez jednolitych \u2014 ustawy zmieniaj\u0105ce osobno" }, caseLaw: { reading: "CZYTNIK", source: "https://www.amategeko.gov.rw/", note: "orzeczenia i Rwanda Law Reports w tej samej wyszukiwarce (section=2.1), odczyt adresem /view/doc/\u2026" }, source: "https://www.amategeko.gov.rw/view/doc/5878/6138", level: "BRAK-SZABLONU", checked: "200 application/pdf" },
  { code: "IS", name: "Islandia", family: "nordyckie", portal: "https://www.althingi.is/lagasafn/", pillars: "brak w rejestrze", consolidation: "wersja-z-data", text: { reading: "CZYTNIK", note: "readIceland: althingi.is/lagas blokuje automaty (403, Cloudflare); odczyt z lagasafn-xml (althingi-net, XML zbudowany z HTML Althingi, wydania {sesja}{litera}, np. 158a): raw.githubusercontent.com/althingi-net/lagasafn-xml/master/data/xml/{wydanie}/{rok}.{nr}.xml \u2014 kopia nieurz\u0119dowa, brzmienie do potwierdzenia w althingi.is; adres althingi.is/lagas/nuna/{RRRR}{NNN}.html te\u017C przyjmowany" }, source: "https://raw.githubusercontent.com/althingi-net/lagasafn-xml/master/data/xml/158a/1944.33.xml", level: "BRAK-SZABLONU", checked: "althingi.is 403; lagasafn-xml 200 (wydanie 158a)" },
  { code: "FO", name: "Wyspy Owcze", family: "nordyckie", portal: "https://www.logir.fo", pillars: "brak ELI", consolidation: "nieustalone", text: { reading: "CZYTNIK", note: "readFaroe: L\xF3gasavni\xF0 (L\xF8gmansskrivstovan), strona aktu logir.fo/{rodzaj}/{nr}-fra-{DD-MM-RRRR}-\u2026 (\xA7 N, Gildisst\xF8\xF0a = status); prawo L\xF8gting w sprawach przej\u0119tych, w pozosta\u0142ych prawo du\u0144skie (retsinformation.dk, cz\u0119sto w osobnej wersji dla Wysp Owczych)" }, source: "https://www.logir.fo/", level: "BRAK-SZABLONU", checked: "200 text/html" },
  { code: "VA", name: "Watykan", family: "kontynentalne", portal: "https://www.vaticanstate.va, https://www.vatican.va", pillars: "brak ELI", consolidation: "nieustalone", text: { reading: "CZYTNIK", note: "readCanonLaw: prawo kanoniczne jest pierwszym \u017Ar\xF3d\u0142em prawa Pa\u0144stwa Watyka\u0144skiego; Codex Iuris Canonici 1983, tekst \u0142aci\u0144ski autentyczny (vatican.va/archive/cod-iuris-canonici/latin/documents/cic_liber{I\u2026VII}_la.html; ksi\u0119ga VI w brzmieniu z 2021), odczyt dost\u0119pny przy ka\u017Cdym kraju; ustawy Pa\u0144stwa Watyka\u0144skiego: PDF z vaticanstate.va (Legge fondamentale 31.07.2026, Articolo N)" }, source: "https://www.vatican.va/archive/cod-iuris-canonici/cic_index_la.html", level: "BRAK-SZABLONU", checked: "200 text/html (CIC), 200 application/pdf (vaticanstate.va)" },
  { code: "LI", name: "Liechtenstein", family: "kontynentalne", portal: "https://www.gesetze.li", pillars: "brak w rejestrze", consolidation: "wersja-z-data", text: { reading: "PDF", note: "Lilex: tekst skonsolidowany w PDF z warstw\u0105 tekstow\u0105 (\u2026/konso/pdf/{LGBl-id}?version={n}; PGR 1926.004: 1035 stron), strona HTML aktu to pow\u0142oka" }, source: "https://www.gesetze.li/konso/1926.004", level: "BRAK-SZABLONU", checked: "200 application/pdf" },
  { code: "MC", name: "Monako", family: "kontynentalne", portal: "https://legimonaco.mc", pillars: "brak ELI", consolidation: "nieustalone", text: { reading: "CZYTNIK", note: "readMonaco: legimonaco.mc/code/{kod}/, section.art z ustaw\u0105 zmieniaj\u0105c\u0105 i dat\u0105 (aside.histo)" }, source: "https://legimonaco.mc/code/code-civil/", level: "BRAK-SZABLONU", checked: "200 text/html (835 tys. znak\xF3w tekstu)" },
  { code: "SM", name: "San Marino", family: "kontynentalne", portal: "https://www.consigliograndeegenerale.sm", pillars: "brak ELI", consolidation: "nieustalone", text: { reading: "DO-ZBADANIA", note: "Consiglio Grande e Generale: archiwum ustaw i dekret\xF3w (\u2026/archivio-leggi-decreti-e-regolamenti.html), teksty jako dokumenty do pobrania" }, source: "https://www.consigliograndeegenerale.sm/on-line/home/archivio-leggi-decreti-e-regolamenti.html", level: "BRAK-SZABLONU", checked: "200 (portal)" },
  { code: "AD", name: "Andora", family: "kontynentalne", portal: "https://www.bopa.ad", pillars: "brak ELI", consolidation: "nieustalone", text: { reading: "JS", note: "2026-11-08: tak\u017Ce strony Legislacio/Detall to pow\u0142oka; BOPA: aplikacja JavaScript" }, source: "https://www.bopa.ad/", level: "BRAK-SZABLONU", checked: "200 (strona JavaScript)" },
  {
    code: "MT",
    name: "Malta",
    family: "mieszane",
    portal: "https://legislation.mt/eli/",
    pillars: "1, 2, 3 (technicznie)",
    template: "https://legislation.mt/eli/{type}/{year}*/{natural identifier}/{lang}/{format}",
    consolidation: "osobny-akt",
    consolidatedVersion: "cap / sl = prawo skonsolidowane (bez roku); act / ln = publikacje",
    text: { reading: "PDF", note: "legislation.mt: PDF z warstw\u0105 tekstow\u0105 przez ELI (cap/sl skonsolidowane; Civil Code cap/16: 615 stron); artyku\u0142y \u201E74. \u2026\u201D tak\u017Ce po nocie marginesowej" },
    familyNote: "System mieszany: prawo prywatne skodyfikowane w tradycji kontynentalnej (Civil Code, Cap. 16), prawo publiczne i proceduralne pod wp\u0142ywem prawa angielskiego. Ustawy uchwala si\u0119 po malta\u0144sku i angielsku; przy rozbie\u017Cno\u015Bci rozstrzyga tekst malta\u0144ski (Konstytucja, art. 74 \u2014 odczyt z legislation.mt 2026-11-08). Rol\u0119 orzecznictwa ustalaj w \u017Ar\xF3d\u0142ach, nie zak\u0142adaj stare decisis.",
    source: REGISTER("malta"),
    level: "ADRES-NIEPOTWIERDZONY",
    checked: "nie sprawdzano",
    build: (ref) => `https://legislation.mt/eli/${parts(ref.type, ref.type === "cap" || ref.type === "sl" ? void 0 : ref.year, ref.number, ref.language ?? "eng", ref.format ?? "pdf")}`
  }
];

// src/jurisdiction.ts
var held = new AsyncLocalStorage2();

// src/eli-catalog.ts
var CATALOG_REFRESH_MS = 24 * 60 * 60 * 1e3;
var AMENDMENTS_RECHECK_MS = 7 * 24 * 60 * 60 * 1e3;

// src/eli/treaty-text.ts
var POLISH = new Set("i w z na do si\u0119 nie lub oraz przez jest od \u017Ce za po dla ust s\u0105 tego kt\xF3ry kt\xF3ra kt\xF3re mo\u017Ce mo\u017Ce by\u0107 b\u0119dzie je\u017Celi".split(" "));
var FOREIGN = new Set("the of and to in is shall be by for or this that which any with le la les de des du et en un une ou par que dans au aux est sur ne el los las del y por para se".split(" "));

// src/core-law-index.ts
var CHECK_AFTER_MS = 24 * 60 * 60 * 1e3;
var FULL_CHECK_AFTER_MS = 7 * CHECK_AFTER_MS;
var CHANGES_FRESH_MS = 2 * CHECK_AFTER_MS;
var CHANGES_EVERY_MS = 60 * 60 * 1e3;
var RETRY_AFTER_BLOCK_MS = 60 * 60 * 1e3;
var SCHEDULE_TICK_MS = 60 * 60 * 1e3;
var CORE_LAW_PDF_LIMITS = { maxBytes: 128 * 1024 * 1024, maxPages: 5e3, maxTextChars: 6e7 };
var PDF_TIMEOUT_MS = 10 * 6e4;
var OCR_RETRY_MS = 7 * 24 * 60 * 60 * 1e3;
var USE_CHECK_AFTER_MS = 15 * 60 * 1e3;
var USE_CHECK_RETRY_AFTER_MS = 5 * 60 * 1e3;
function joinLineBreakHyphens(text, documentWords2) {
  text = text.replace(new RegExp(`(\\p{L}+)-[ \\t]*\\n(${SMALL_LINE_MARK}?)[ \\t]*-[ \\t]*(\\p{Ll}+)`, "gu"), "$1-$2$3").replace(/(\p{L}{3,})- (?!(?:i|oraz|lub|albo|czy|a|bądź|ani)(?!\p{L}))(\p{Ll}{3,})/gu, "$1-$2");
  const pattern = new RegExp(`(\\p{L}+)-[ \\t]*\\n(${SMALL_LINE_MARK}?)(\\p{Ll}+)`, "gu");
  const words = /* @__PURE__ */ new Set([...wordsOf(text), ...documentWords2 ?? []]);
  return text.replace(pattern, (_whole, first, mark, second) => {
    const joined = `${first}${second}`.toLocaleLowerCase("pl");
    const compound = `${first}-${second}`.toLocaleLowerCase("pl");
    const solidElsewhere = () => {
      const stem = `${first}${second.slice(0, 4)}`.toLocaleLowerCase("pl");
      for (const word2 of words) if (word2.startsWith(stem)) return true;
      return false;
    };
    const keepHyphen = words.has(compound) || !words.has(joined) && /o$/iu.test(first) && first.length >= 4 && /(?:ych|ego|emu|ymi|ym|ej|ą|y|a|e|i)$/u.test(second) && COMPOUND_FIRST.test(first) && !solidElsewhere();
    return `${first}${keepHyphen ? "-" : ""}${mark}${second}`;
  });
}
var COMPOUND_FIRST = /(?:wodno|społeczno|gospodarczo|prawno|naukowo|techniczno|organizacyjno|finansowo|administracyjno|ekonomiczno|kulturowo|przyrodniczo|krajobrazowo|rolno|leśno|medyczno|polsko|biało|czerwono|północno|południowo|wschodnio|zachodnio|środkowo|wojskowo|cywilno|karno|dydaktyczno|badawczo|informacyjno|edukacyjno|sanitarno|epidemiologiczno|budowlano|kanalizacyjno|wodociągowo|ciepłowniczo|energetyczno|górniczo|turystyczno|rekreacyjno|sportowo|mieszkaniowo|usługowo|handlowo|przemysłowo|produkcyjno|magazynowo|transportowo|komunikacyjno|drogowo|kolejowo|lotniczo|morsko|rzeczno|śródlądowo|morsko)$/iu;
function wordsOf(text) {
  return (text.match(/\p{L}+(?:-\p{L}+)*/gu) ?? []).map((word2) => word2.toLocaleLowerCase("pl"));
}
function documentWords(pageTexts) {
  const words = /* @__PURE__ */ new Set();
  for (const page of pageTexts) for (const word2 of wordsOf(page)) words.add(word2);
  return words;
}
function stripPdfPageHeaders(text, words) {
  const plain = (line) => line.replaceAll(SMALL_LINE_MARK, "");
  return text.split("\n").filter((line) => !/^\s*©?\s*Kancelaria Sejmu\s+s\.\s*\d+\s*\/\s*\d+\s*$/iu.test(plain(line))).filter((line) => !/^\s*\d{4}-\d{2}-\d{2}\s*$/u.test(plain(line))).filter((line) => !/^\s*Dziennik Ustaw(?:\s+Nr\s*\d+)?\s*[–—-]\s*\d+\s*[–—-]\s*Poz\.\s*\d+(?:\s*,\s*\d+)*(?:\s*i\s*\d+)?(?:\s+www\.rcl\.gov\.pl)?\s*$/iu.test(plain(line))).filter((line) => !/^\s*www\.rcl\.gov\.pl\s*$/iu.test(plain(line))).filter((line) => !/^\s*Dziennik Ustaw(?:\s+Nr\s*\d+)?\s*[–—-]\s*\d+\s*[–—-]?\s*$/iu.test(plain(line))).filter((line) => !/^\s*Poz\.\s*\d+(?:\s*,\s*\d+)*(?:\s*i\s*\d+)?\s*$/iu.test(plain(line))).join("\n").replace(/[\s\S]*/u, (whole) => joinLineBreakHyphens(whole, words));
}
var DZU_MAC_MAP = {
  "\xE0": "\u0105",
  "\xE7": "\u0107",
  "\xB4": "\u0119",
  "\u220F": "\u0142",
  "\u0192": "\u0144",
  "\xCA": "\u015B",
  "\xEA": "\u017A",
  "\u02DD": "\u017C",
  "\xD1": "\u0104",
  "\xE5": "\u0106",
  "\xA2": "\u0118",
  "\xB8": "\u0141",
  "\xA1": "\u0143",
  "\xC2": "\u015A",
  "\xE8": "\u0179",
  "\u02DA": "\u017B"
};
var DZU_CE_MAP = {
  "\xB9": "\u0105",
  "\xE6": "\u0107",
  "\xEA": "\u0119",
  "\xB3": "\u0142",
  "\xF1": "\u0144",
  "\u0153": "\u015B",
  "\u0178": "\u017A",
  "\xBF": "\u017C",
  "\xA5": "\u0104",
  "\xC6": "\u0106",
  "\xCA": "\u0118",
  "\xA3": "\u0141",
  "\xD1": "\u0143",
  "\u0152": "\u015A",
  "\xAF": "\u017B"
};
var MAC_MARK = /[´∏ƒ˝¸˚¡¢Âàå]/u;
var CE_MARK = /\p{L}[³¹¿œ]\p{L}|\p{L}[£¥Œ¯]|[£Œ¯]\p{Lu}|(?<!\p{L})(?:œ\p{L}|z³)/u;
function repairDzuPdfEncoding(text) {
  const mac = /\p{L}[´∏˝ƒ]|[∏˝]\p{L}|\p{Lu}[¸˚¡¢]\p{Lu}/u.test(text);
  if (!mac && !CE_MARK.test(text)) return text;
  return text.split("\n").map((line) => {
    if (!MAC_MARK.test(line) && CE_MARK.test(line)) {
      return line.replace(/(?<!(?<!\p{L})[cdk]?m)³|[¹æêñœŸ¿¥ÆÊ£ÑŒ¯]/gu, (char) => DZU_CE_MAP[char] ?? char);
    }
    return mac ? line.replace(/[àç´∏ƒÊê˝Ñå¢¸¡Âè˚]/gu, (char) => DZU_MAC_MAP[char] ?? char) : line;
  }).join("\n");
}
function articleBase(id) {
  return Number.parseInt(id, 10);
}
function checkArticleExtraction(text, order) {
  const headings = [...text.matchAll(articleHeadingPattern())];
  const marks = headings.map((match) => articleIdsFromHeading(match)[0]);
  const startOf = /* @__PURE__ */ new Map();
  headings.forEach((match, index) => {
    if (!startOf.has(marks[index])) startOf.set(marks[index], match.index);
  });
  const gaps = [];
  const suspect = /* @__PURE__ */ new Set();
  let outOfOrder = 0;
  for (let index = 1; index < order.length; index += 1) {
    const previous = articleBase(order[index - 1]);
    const current = articleBase(order[index]);
    const between = text.slice(startOf.get(order[index - 1]) ?? 0, startOf.get(order[index]) ?? 0);
    if (current > previous + 1 && /\n(?:Rozdział|ROZDZIAŁ|DZIAŁ|Dział|Oddział|TYTUŁ|Tytuł)\s[^\n]*\n\s*\(uchylon[yae]\)/u.test(between)) {
      continue;
    }
    if (current > previous + 1) {
      gaps.push(current === previous + 2 ? String(previous + 1) : `${previous + 1}\u2013${current - 1}`);
      suspect.add(order[index - 1]);
    } else if (current < previous) {
      outOfOrder += 1;
      suspect.add(order[index - 1]);
    }
  }
  const seen = /* @__PURE__ */ new Set();
  let duplicates = 0;
  marks.forEach((id, index) => {
    if (seen.has(id)) {
      duplicates += 1;
      if (index > 0) suspect.add(marks[index - 1]);
    }
    seen.add(id);
  });
  return { gaps, outOfOrder, duplicates, suspectArticles: [...suspect].filter((id) => order.includes(id)) };
}
function splitArticles(text) {
  const marks = [...text.matchAll(articleHeadingPattern())].map((match) => ({
    ids: articleIdsFromHeading(match),
    start: match.index + (match[0].startsWith("\n") ? 1 : 0)
  }));
  const order = [];
  const articles = {};
  const repeats = {};
  marks.forEach((mark, index) => {
    const end = marks[index + 1]?.start ?? text.length;
    const body = text.slice(mark.start, end).trim();
    if (articles[mark.ids[0]] !== void 0) {
      if (mark.ids.length === 1) (repeats[mark.ids[0]] ??= []).push(body);
      return;
    }
    for (const id of mark.ids) {
      if (articles[id] !== void 0) continue;
      articles[id] = body;
      order.push(id);
    }
  });
  return { order, articles, repeats };
}
function splitParagraphs(text) {
  const marks = [...text.matchAll(/(?:^|\n)[ \t]*§[ \t]*(\d+[a-z]{0,4})(?:[ \t]*\[[ \t]*(\d+)[ \t]*\]|([¹²³⁴⁵⁶⁷⁸⁹⁰]+))?[ \t]?\.(?=\s|1\.\s)/gu)].map((match) => {
    const sup = match[2] ? [...match[2]].map((digit) => "\u2070\xB9\xB2\xB3\u2074\u2075\u2076\u2077\u2078\u2079"[Number(digit)]).join("") : match[3] ?? "";
    return { id: `\xA7${match[1]}${sup}`, start: match.index + (match[0].startsWith("\n") ? 1 : 0) };
  });
  const order = [];
  const articles = {};
  if (!marks.length) return { order, articles };
  const annexes = [...text.matchAll(/\n[ \t]*(?:Załącznik|ZAŁĄCZNIK)(?:[ \t]+(?:nr|Nr|NR)[ \t]*(\d+[a-z]?))?\b/gu)].filter((match) => match.index > marks[0].start).map((match) => ({ id: `za\u0142\u0105cznik${match[1] ? `nr${match[1].toLocaleLowerCase("pl")}` : ""}`, start: match.index + 1 }));
  const firstAnnex = annexes[0]?.start ?? text.length;
  marks.filter((mark) => mark.start < firstAnnex).forEach((mark, index, own) => {
    if (articles[mark.id] !== void 0) return;
    articles[mark.id] = text.slice(mark.start, own[index + 1]?.start ?? firstAnnex).trim();
    order.push(mark.id);
  });
  annexes.forEach((annex, index) => {
    if (articles[annex.id] !== void 0) return;
    articles[annex.id] = text.slice(annex.start, annexes[index + 1]?.start ?? text.length).trim();
    order.push(annex.id);
  });
  return { order, articles };
}
var PERMANENT_RETRY_MS = 24 * 60 * 60 * 1e3;
export {
  SMALL_LINE_MARK,
  articleFootnotes,
  articleWording,
  checkArticleExtraction,
  documentBodySize,
  documentWords,
  extractPageFootnotes,
  hasPendingWording,
  joinLineItems,
  normalizeArticleId,
  repairDzuPdfEncoding,
  splitArticles,
  splitParagraphs,
  stripPdfPageHeaders,
  stripTrailingHeadings
};
