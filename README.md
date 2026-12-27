<div align="center">

# Lex Machina

**A modular system of AI legal skills for Polish law, with hard anti-hallucination gates**<br/>
**Modułowy system skilli prawniczych AI dla prawa polskiego, z twardymi bramkami antyhalucynacyjnymi**

[![License: GPL v3](https://img.shields.io/badge/License-GPL%20v3-blue.svg)](LICENSE)
[![Development](https://img.shields.io/badge/development%20%2F%20rozwojowa-active-orange.svg)](#versioning)
[![Skills](https://img.shields.io/badge/skills%20%2F%20skille-32-8A2BE2.svg)](#skill-catalogue)
[![Platform](https://img.shields.io/badge/platform-Claude%20%C2%B7%20ChatGPT%20%C2%B7%20Codex%20%C2%B7%20Gemini%20%C2%B7%20Grok-D97757.svg)](#llm-compatibility)
[![Language](https://img.shields.io/badge/language-PL%20%7C%20EN-white.svg?labelColor=DC143C)](#)

**[English](#english)** | **[Polski](#polski)**

</div>

---

<a id="english"></a>

## English

The skills themselves work in Polish, because they apply Polish and EU law to Polish
proceedings. This section describes the system in English. The [Polish section](#polski)
has the same content.

### What Lex Machina is

Lex Machina is a set of **32 skills** (host-neutral Agent Skills) that together form a
complete workbench for Polish law. It covers 16 areas of Polish and EU law, from routing a
case, through evidence analysis and litigation strategy, to drafting pleadings. Every
provision and every case number is checked online before use.

| Area | What it does |
|---|---|
| Orchestration | case router with **LAWYER / LAYPERSON** modes, activation matrix, quality checkpoints |
| Domain knowledge | 16 DR domain skills; one module = one legal act; modules hold pointers with a qualifier, and the wording is always read from ELI |
| Execution | pleadings, contract and evidence analysis, witness examination, case chronology, reports |
| Anti-hallucination | HARD GATE: no citing the law from memory; deterministic APIs; a verification gradient for every citation |
| Governance | audit journal, Journal of Laws (Dz.U.) map, catalogue of 2,664 consolidated texts, AI Act art. 12 audit bundle |
| Portability | Claude, OpenAI-compatible hosts (ChatGPT, Codex, API, Atlas) and Grok, with the same gates and methodology |

> **Guiding rule:** *no article number is better than a wrong article number; no case
> number is better than an unverified or false one.*

### Quick start

1. Get the repository (`Code -> Download ZIP` or `git clone`).
2. Install the skills on your host ([full instructions](#installation)).
3. Set the steering rule in your host's preferences (Claude: User Preferences):
   ```
   Prawo PL: router→v3 pierwszy, ELI każdy przepis, HYBRID-VAL przed .docx. Karne: +kwalifikator.
   ```
4. Open a new conversation and write: **"Mam sprawę prawną. Od czego zacząć?"** ("I have a legal matter. Where do I start?")

### Architecture

```mermaid
flowchart TB
    U(["User"]) --> R

    subgraph SYS["Lex Machina skill system"]
        R["prawny-router-v3<br/>LAWYER / LAYPERSON mode"] --> PP["prawo-polskie-v2<br/>ROUTING-MAP + JUR: keys"]
        PP --> DR["Legal domains<br/>DR-01 … DR-16<br/>one module = one act"]
        DR --> EXEC["Execution skills<br/>pleadings, court analysis,<br/>contracts, evidence, reports"]
        SH["Verification gates<br/>PRAWO-HARDGATE v2.5<br/>SYGNATURY v1.6<br/>WERYFIKACJA-SLAD v1.8<br/>LEGAL GAUNTLET v3"]
        R -.->|"mandatory gates"| SH
        DR -.-> SH
        EXEC -.->|"every citation"| SH
    end

    EXEC --> OUT(["Result with a<br/>verification trail"])
    SH -.->|"API / MCP connectors"| SRC[("Official sources<br/>ISAP/ELI, SAOS, CBOSA,<br/>SN, EUR-Lex")]
    AUD["audyt-systemu-v4<br/>AUDIT-JOURNAL + Dz.U. map"] -.->|"audits"| SYS
```

**Case flow:** the router classifies the case and the mode, loads the relevant DR modules
(lazy loading: one module = one legal act), an execution skill does the task, every cited
provision or judgment passes the gates, and the result carries a visible verification trail.

**Where the gates live:** host-neutral gates and modules are in `shared/`. Everything specific
to Polish law (HARDGATE, SYGNATURY, source hierarchy, consolidated-text catalogue, change
register) is in the Polish-law package `prawo-polskie-v2/krajowe/`. Skills reach it through
`JUR:` keys listed in [`prawo-polskie-v2/JURYSDYKCJA.md`](Wersja%20rozwojowa%20rozpakowana/prawo-polskie-v2/JURYSDYKCJA.md).
For common-law and Nordic jurisdictions there are separate method files
(`shared/RODZINA-PRAWA-COMMON-LAW.md`, `shared/RODZINA-PRAWA-NORDYCKIE.md`).

<a id="llm-compatibility"></a>

### LLM compatibility

The skills (one version, development) are host-neutral. The same skills
run on Claude, on OpenAI-compatible hosts (ChatGPT, Codex, API, Atlas), on Google Gemini
(Gemini CLI, Antigravity) and on Grok,
without rewriting the methodology or the gates. The whole set has been tested on Claude
and ChatGPT; Codex CLI and Gemini CLI/Antigravity use native context files (`AGENTS.md`,
`GEMINI.md`, `gemini-extension.json`) and a single-folder MCP setup helper. Skills are plain Markdown read under one shared adapter, so operation names
from one runtime are treated as semantics, not as a requirement for a vendor's API.

| Element | Location | Role |
|---|---|---|
| Runtime adapter | [`shared/UNIVERSAL-RUNTIME-ADAPTER.md`](Wersja%20rozwojowa%20rozpakowana/shared/UNIVERSAL-RUNTIME-ADAPTER.md) | One execution contract: maps host-dependent operations (`view`, `web_search`, `web_fetch`, `create_file`, `show_widget`) to native host functions or equivalents |
| OpenAI manifest | `<skill>/agents/openai.yaml` | registers the skill for OpenAI hosts (`products: chatgpt, codex, api, atlas`), `allow_implicit_invocation`; present in all 33 skills |
| Codex CLI instructions & MCP | [`AGENTS.md`](AGENTS.md), [`tools/codex/config.example.toml`](tools/codex/config.example.toml) | auto-loaded single-folder routing/HARD GATE rules and `[mcp_servers.lex-*]` TOML example |
| Gemini CLI & Antigravity | [`GEMINI.md`](GEMINI.md), [`gemini-extension.json`](gemini-extension.json), [`tools/gemini/settings.example.json`](tools/gemini/settings.example.json) | auto-loaded context file, Gemini CLI extension manifest, and `settings.json` MCP example |
| Codex/Gemini setup helper | [`scripts/setup_codex_gemini.py`](scripts/setup_codex_gemini.py) | dry-run/merge MCP & rule snippet generator (single-folder mode, no global skill copies) |
| Integrity manifest | `<skill>/PORTABILITY-MANIFEST.md`, `CHECKSUMS.sha256` | file list with SHA-256, proof that moving between hosts loses nothing |
| `compatibility:` field | `SKILL.md` frontmatter | host operations the skill needs (or their adapter equivalents) |

Adapter rules:

- **Fail-closed:** if a mandatory resource cannot be read fresh, the skill stops; it never substitutes model memory.
- **Same gates everywhere:** `PRAWO-HARDGATE`, `TEMPORAL-LAW-CHECK`, `LEGAL-QUALITY-GATE` behave the same on every host. A host without a DOCX/PDF generator gets a structured report; validation is not skipped.
- **Privacy:** static widgets and scripts send no data to any AI vendor; anything sent to an external API goes through the host after an explicit user decision. Default anonymisation is local and deterministic.
- **Paths:** `shared/FILE.md` means the installed skill's canonical resource, not a system directory.

### Repository layout

```
Lex-Machina/
├── README.md                                 this file
├── LICENSE                                   GNU GPL v3
├── DOKUMENTACJA-WDROZENIOWA-2026-07-13.md    deployment documentation
├── claude_desktop_config.json                sample MCP connector configuration
├── AGENTS.md                                 single-folder instructions for Codex CLI / Antigravity
├── GEMINI.md                                 single-folder instructions for Gemini CLI / Antigravity
├── gemini-extension.json                     Gemini CLI extension manifest (10 core lex-* MCP)
├── tools/codex/config.example.toml           Codex CLI MCP configuration example
├── tools/gemini/settings.example.json        Gemini CLI settings.json MCP example
├── .claude-plugin/marketplace.json           Claude Code marketplace (development channel)
├── skills-release.json                       signed skills release (automatic app updates)
├── scripts/                                  release, repack, archive-check and Codex/Gemini setup scripts
├── benchmark/                                results on case banks (by date)
├── WERSJA ROZWOJOWA/                         packed skills (.zip), development
└── Wersja rozwojowa rozpakowana/             skill sources, development (current changes land here)
    ├── shared/                               host-neutral gates, MOD-* modules, runtime adapter, tools/
    ├── prawny-router-v3/                     orchestrator
    ├── prawo-polskie-v2/                     domain routing map, krajowe/ (Polish-law package), mcp-servers/
    ├── przewodnik-prawny-v2/                 entry point for laypeople
    ├── dr-01-… … dr-16-…/                    16 legal domains (each with KATALOG-TJ.md)
    ├── analiza-sadowa-v6/ … raport-sytuacyjny-v2/   execution skills
    └── audyt-systemu-v4/                     governance: AUDIT-JOURNAL, Dz.U. maps, METODYKA-MODULY-DR
```

Each skill is a folder with `SKILL.md` at its root; you
always upload the **whole folder**.

<a id="skill-catalogue"></a>

### Skill catalogue

Routing and orchestration

| Skill | Role |
|---|---|
| `prawny-router-v3` | entry point for every legal matter (not for legal mentions while coding): classification [1]-[10], LAWYER/LAYPERSON mode, anonymisation (STEP 0A), activation matrix, step tracker |
| `prawo-polskie-v2` | routing map (matter -> DR skills), Polish-law package `krajowe/`, MCP connectors |
| `przewodnik-prawny-v2` | guided entry point for laypeople |

Legal domains (DR-01 … DR-16)

| # | Skill | Scope |
|---|---|---|
| 01 | `dr-01-ustroj-konstytucyjny-i-zrodla-prawa` | Constitution, sources of law, Constitutional Tribunal |
| 02 | `dr-02-prawo-cywilne-rodzinne-gospodarcze` | Civil Code, family law, commercial companies, civil procedure, restructuring and bankruptcy |
| 03 | `dr-03-prawo-karne-wykroczenia-egzekucja` | Criminal Code, criminal procedure, petty offences, penal enforcement |
| 04 | `dr-04-prawo-pracy-zus-swiadczenia` | Labour Code, social insurance (ZUS, KRUS), benefits |
| 05 | `dr-05-prawo-administracyjne-sadowoadministracyjne` | administrative procedure, administrative courts |
| 06 | `dr-06-podatki-finanse-publiczne-aml` | Tax Ordinance, VAT/PIT/CIT, public finance, AML |
| 07 | `dr-07-zamowienia-publiczne-fundusze-ue` | public procurement, National Appeal Chamber (KIO), EU funds |
| 08 | `dr-08-samorzad-terytorialny-prawo-lokalne` | local government, local law, metropolitan unions |
| 09 | `dr-09-budownictwo-srodowisko-energia-transport` | construction, environment, energy, transport (incl. CMR) |
| 10 | `dr-10-zdrowie-farmacja-zywnosc-rolnictwo` | medical, pharmaceutical, food and agricultural law |
| 11 | `dr-11-cyfrowe-cyber-ai-dane-ip` | GDPR (DPIA, DSAR, records, 72 h breaches), AI Act, DSA/DMA, cybersecurity/NIS2, IP |
| 12 | `dr-12-sadownictwo-prokuratura-zawody-prawnicze` | courts, prosecution, legal professions, disciplinary courts |
| 13 | `dr-13-sluzby-bezpieczenstwo-informacje-niejawne` | services, security, classified information |
| 14 | `dr-14-prawo-ue-miedzynarodowe-prawa-czlowieka` | EU law, ECHR (incl. application gates), Charter of Fundamental Rights |
| 15 | `dr-15-compliance-iso-governance-audyt` | compliance, ISO, whistleblowers |
| 16 | `dr-16-pisma-strategia-dowody-orzecznictwo` | cross-cutting litigation workshop |

Execution skills

| Skill | Use |
|---|---|
| `pisma-procesowe-v3` | statements of claim, appeals, defences, pleadings during a case; DRAFT/FINAL gates, independent review |
| `pisma-proste-v2` | objections, payment demands, simple applications |
| `analizator-umow-v1` | contract review, drafting and correction: relations between clauses (CAL-GATE), risks in the other side's document, GDPR processing agreements, terms of service |
| `analizator-dowodow-v3` | evidence classification, scoring and validation |
| `analizator-przepisow-v2` | provisions, differences between legal notions, vacatio legis, amendment history |
| `orzeczenia-sadowe-v2` | finding and verifying case law: lines of rulings, theses, status, party vs court |
| `analiza-sadowa-v6` | full multi-pass case analysis (extraction, structure, prediction); PP-1…PP-8 check of each opposing pleading |
| `chronologia-sprawy-v1` | timeline of legal events |
| `przesluchanie-swiadkow-v2-min90` | witness questions and cross-examination (90+ questions); testimony inventory across all transcripts; civil vs criminal procedure |
| `raport-sytuacyjny-v2` | interactive risk report (IND/BIZ modes) |
| `raport-klienta-v1` | case status report for the end client |

Governance

| Skill | Role |
|---|---|
| `audyt-systemu-v4` | quality and currency audit: [audit journal](Wersja%20rozwojowa%20rozpakowana/audyt-systemu-v4/references/AUDIT-JOURNAL.md), Dz.U. maps, deduplication, DR module methodology |

What to read to know the system's state:

| Artefact | File | What it gives |
|---|---|---|
| Open flags | [`references/WARN-OTWARTE.md`](Wersja%20rozwojowa%20rozpakowana/audyt-systemu-v4/references/WARN-OTWARTE.md) | everything still to do, in one place; read this instead of the whole journal |
| Coverage reports | [`references/raporty-pokrycia-2026-08-13/`](Wersja%20rozwojowa%20rozpakowana/audyt-systemu-v4/references/raporty-pokrycia-2026-08-13/) | coverage per code (full / partial / trace) and priorities, as of 13.08.2026 |
| Consolidated texts | [`krajowe/shared/KATALOG-TJ.md`](Wersja%20rozwojowa%20rozpakowana/prawo-polskie-v2/krajowe/shared/KATALOG-TJ.md) | all 2,664 consolidated texts in force, by DR domain |
| Dz.U. map | `references/mapa_dzu_*.md` (latest: 2026-10-04) | the date of the legal-state snapshot |

The audit journal (over 1,150 sessions) is a forensic trail for auditors and AI Act art. 12,
not daily reading. Since the previous stable release there are dedicated modules for the gaps
it used to list (penal enforcement code, administrative court procedure, social-insurance
coverage rules, restructuring arrangements). The remaining gaps are listed in `WARN-OTWARTE.md`.

### Anti-hallucination mechanisms

**PRAWO-HARDGATE v2.5: no citing the law from memory.** No provision, Dz.U. number, rate,
time limit or case number may appear without online verification in the same step.
Source hierarchy:

```
LEVEL A  MCP connectors (verify_article, verify_signature, when configured)
LEVEL B  structured APIs: api.sejm.gov.pl/eli (acts + consolidated-text chain),
                          saos.org.pl/api (case numbers), EUR-Lex/CELEX (EU)
LEVEL C  web_search / web_fetch, fallback only
```

Always the latest consolidated text (deterministically via the ELI `/references` endpoint),
a check that the act's subject matches the claim, a special regime for Constitutional
Tribunal judgments 2024-2026, and a check against repealed provisions.

**SYGNATURY v1.6: result contract for case-number verification.**

| Status | Action |
|---|---|
| `FOUND` | exactly one hit, cite with full data |
| `NOT_FOUND` | no hit in a covered range, **do not cite** |
| `AMBIGUOUS` | same number in 2+ courts, present the candidates, do not choose |
| `OUT_OF_SCOPE` | the database does not cover the court/period, escalate to the official database |

A CBOSA (NSA/WSA) snapshot stays marked as a snapshot and is never promoted to a live verification.

**WERYFIKACJA-SLAD v1.8: verification gradient.** The level of verification must match the
strength of the claim, which closes the "real citation, false thesis" gap:

```
EXISTENCE  the anchor alone (case number, Dz.U. number)
CONTENT    a paraphrase ("the Supreme Court held that…")
FRAGMENT   a verbatim quotation / pinpoint
```

Plus a PARTIES guard (a real case number attached to another case is blocked), a calibration
rule (claimed FRAGMENT, reached CONTENT: soften the thesis) and a visible trail
(`[VER: source, date]`) in every answer.

**LEGAL GAUNTLET v3.** Independent review with technical isolation, an admissibility gate
before the merits, a claim calculation, ECHR application gates, child-welfare and
application-to-authority checks, source integrity, a status dictionary and a FILE CHECK of
attachment references.

**MOD-AUDIT-BUNDLE: AI Act art. 12 compliance artefact.** JSON manifest, SHA-256 sums,
metadata (model, mode, sources, approver), explicit `MISSING` statuses. Evidence for the
auditor, never an attachment to a pleading.

### Sources and portals

Every search goes to a catalogued source base with an assigned reliability tier
([`HIERARCHIA-ZRODEL.md`](Wersja%20rozwojowa%20rozpakowana/prawo-polskie-v2/krajowe/shared/HIERARCHIA-ZRODEL.md),
[`PORTALE-BRANZOWE-RZAD-2B.md`](Wersja%20rozwojowa%20rozpakowana/prawo-polskie-v2/krajowe/shared/PORTALE-BRANZOWE-RZAD-2B.md);
the router loads both through `JUR:hierarchia-zrodel` and `JUR:portale-branzowe`).

| Tier | Sources | Use |
|---|---|---|
| 1 | isap.sejm.gov.pl + api.sejm.gov.pl/eli, sejm.gov.pl, eur-lex.europa.eu, dzienniki.gov.pl, UOKiK, PARP, UODO, public information bulletins | the only source of a provision's wording |
| 2A | sn.pl, orzeczenia.ms.gov.pl, CBOSA (NSA and 16 WSA), trybunal.gov.pl, KIO, SAOS, CURIA, ECHR, disciplinary court portals, official interpretations ([`INTERPRETACJE-URZEDOWE.md`](Wersja%20rozwojowa%20rozpakowana/prawo-polskie-v2/krajowe/shared/INTERPRETACJE-URZEDOWE.md)) | official case law and interpretations |
| 2B | recognised legal and sector portals per DR domain; LEX and Legalis with a licence | commentary and context, always marked as auxiliary |
| 3 | law firm websites, blogs, NGOs | a lead only; must be cross-checked with tier 1/2A |

MCP connectors (deterministic access, level A): `lex-isap`, `lex-saos`, `lex-cbosa`,
`lex-eurlex`, `lex-eureka`, `lex-krs`, `lex-wl`, `lex-nbp`, `lex-sudop`, `lex-uodo`. The servers
are in [`prawo-polskie-v2/mcp-servers/`](Wersja%20rozwojowa%20rozpakowana/prawo-polskie-v2/mcp-servers/)
(`dist/lex-mcp.mjs`, dependencies bundled, no `npx` and no npm download at start).

| Host | Configuration |
|---|---|
| Claude Code + marketplace (plugin `prawo-polskie-v2`) | automatic, the plugin's `.mcp.json` installs with it |
| Claude Desktop (no plugin) | [`claude_desktop_config.json`](claude_desktop_config.json): replace `<KATALOG_REPOZYTORIUM>` with the clone path; or the `lex-machina.mcpb` extension (`python zbuduj_pakiet.py --mcpb`) |
| OpenAI Codex CLI | [`tools/codex/config.example.toml`](tools/codex/config.example.toml) or `python3 scripts/setup_codex_gemini.py --codex --mode core\|all --write` |
| Google Gemini CLI | [`gemini-extension.json`](gemini-extension.json) (`contextFileName: "GEMINI.md"`) or [`tools/gemini/settings.example.json`](tools/gemini/settings.example.json) / `python3 scripts/setup_codex_gemini.py --gemini --mode core\|all --write` |

> One registration source only. When the `prawo-polskie-v2` plugin is active, remove the
> `lex-*` entries from `claude_desktop_config.json`, otherwise the session sees two sets of
> the same tools.

<a id="installation"></a>

### Installation

Requirements: an account on a supported host ([claude.ai](https://claude.ai), an
OpenAI-compatible host or Grok) on a plan that allows uploading skills, and a browser.

<details>
<summary><b>Step 1: get the repository</b></summary>

GitHub -> **Code** -> **Download ZIP**, or:

```bash
git clone https://github.com/michaleiatrak-star/Lex-Machina.git
```

Skills are in the version directory (unpacked, or as individual `.zip` files in
`WERSJA ROZWOJOWA/`).
</details>

<details>
<summary><b>Step 2: add the skills to Claude AI</b></summary>

Claude AI -> **Customize** -> **Plugins** -> **Add marketplace** -> **from repository** ->
`https://github.com/michaleiatrak-star/Lex-Machina/`, then add each skill. They update
automatically.

Alternative (no automatic updates): Claude AI -> **Customize** -> **New skill** ->
**Upload skill from computer** -> select the **whole skill folder** (not a single `SKILL.md`).

| Stage | Skills | Status |
|---|---|---|
| 1 | `shared/` | mandatory |
| 2 | `prawo-polskie-v2/`, `prawny-router-v3/` | mandatory |
| 3 | `dr-01/` … `dr-16/` | upload all |
| 4 | execution skills | as needed (recommended: `przewodnik-prawny-v2/`) |
| 5 | `audyt-systemu-v4/` | optional (administration) |

Minimal install: `shared/` + `prawo-polskie-v2/` + `prawny-router-v3/` +
`przewodnik-prawny-v2/` + one execution skill + the DR skills for your matter.
</details>

<details>
<summary><b>Claude Code: marketplace pinned to a tag</b></summary>

```text
/plugin marketplace add michaleiatrak-star/Lex-Machina#<TAG>
/plugin install prawny-router-v3@lex-machina-legal-skills
```

`#<TAG>` pins the catalogue to a skills release; without it you install the current `main`.
Dependencies (`shared`, DR-01-DR-16, execution skills) install with the router. The
`dependencies` field needs a current Claude Code CLI (verified on 2.1.296).
</details>

<details>
<summary><b>Step 3: User Preferences (essential)</b></summary>

Claude AI -> account icon -> **Settings** -> **User Preferences** -> enter exactly:

```
Prawo PL: router→v3 pierwszy, ELI każdy przepis, HYBRID-VAL przed .docx. Karne: +kwalifikator.
```

| Fragment | Meaning |
|---|---|
| `router→v3 pierwszy` | the router loads first in every matter |
| `ELI każdy przepis` | every provision verified in ELI/ISAP (isap.sejm.gov.pl) |
| `HYBRID-VAL przed .docx` | hybrid validation before generating a Word file |
| `Karne: +kwalifikator` | in criminal matters, the substantive criminal-law qualifier module |

Domain allowlist: Claude AI -> **Settings** -> **Capabilities** -> **Additional allowed
domains** -> set `All Domains`. Without it Claude may block direct access to the official
sources used by HARD GATE.

Without `All Domains`, allow at least these domains (sources of the `lex-*` connectors and the HARD GATE; as of 2026-12-08):

| Group | Domains |
|---|---|
| Legislation | `api.sejm.gov.pl`, `isap.sejm.gov.pl`, `eli.gov.pl`, `dziennikiurzedowe.gov.pl` |
| Voivodeship journals (local law) | `edzienniki.duw.pl`, `edzienniki.bydgoszcz.uw.gov.pl`, `edziennik.lublin.uw.gov.pl`, `dzienniki.luw.pl`, `dziennik.lodzkie.eu`, `edziennik.malopolska.uw.gov.pl`, `edziennik.mazowieckie.pl`, `duwo.opole.uw.gov.pl`, `edziennik.rzeszow.uw.gov.pl`, `edziennik.bialystok.uw.gov.pl`, `edziennik.gdansk.uw.gov.pl`, `dzienniki.slask.eu`, `edziennik.kielce.uw.gov.pl`, `edzienniki.olsztyn.uw.gov.pl`, `edziennik.poznan.uw.gov.pl`, `e-dziennik.szczecin.uw.gov.pl` |
| Case law and rulings | `www.saos.org.pl`, `orzeczenia.nsa.gov.pl`, `www.sn.pl`, `orzeczenia.ms.gov.pl`, `ipo.trybunal.gov.pl`, `otkzu.trybunal.gov.pl`, `orzeczenia.uzp.gov.pl`, `orzeczenia.uodo.gov.pl`, `etpcz.ms.gov.pl`, `eureka.mf.gov.pl` |
| Registers and procurement | `api-krs.ms.gov.pl`, `wyszukiwarka-krs.ms.gov.pl`, `wl-api.mf.gov.pl`, `dane.biznes.gov.pl`, `api.nbp.pl`, `api-sudop.uokik.gov.pl`, `rejestrumow.gov.pl`, `ezamowienia.gov.pl` |
| EU law | `eur-lex.europa.eu`, `publications.europa.eu` |
</details>

<details>
<summary><b>Step 4: check and troubleshoot</b></summary>

Test: new conversation -> *"Mam sprawę prawną. Od czego zacząć?"*. The router should start,
ask about the matter and suggest the guide.

| Problem | Fix |
|---|---|
| Claude does not use the router | check the exact User Preferences text and that the router is installed |
| Skill does not appear after upload | select the **folder**, not `SKILL.md` |
| Citation without verification | write *"przypomnij sobie zasady HARDGATE"*; check that `prawo-polskie-v2/` is installed (it holds `krajowe/shared/PRAWO-HARDGATE.md`) |
| "description too long" error | run *"przeprowadź audyt systemu"*, it names the skill at fault |
</details>

<details>
<summary><b>Step 5: ChatGPT (OpenAI-compatible hosts)</b></summary>

Upload the **same skill folders** in the **same order** as in Step 2, from either version
directory. Each skill carries `agents/openai.yaml` and uses the shared runtime adapter.

The equivalent of User Preferences is **Settings -> Personalization -> Custom
instructions**. Paste the same rule as in Step 3. Custom instructions apply to every new
conversation. Without a native DOCX/PDF generator the system returns an equivalent
structured report; final validation is not skipped.
</details>

<details>
<summary><b>Codex CLI (single-folder local clone, no global copies)</b></summary>

1. Clone the repository into **one folder** (do not copy or symlink skills into `~/.agents/skills/`):
   ```bash
   git clone https://github.com/michaleiatrak-star/Lex-Machina.git ~/Lex-Machina
   ```
2. Inside the clone, Codex CLI loads [`AGENTS.md`](AGENTS.md) automatically. To use the same
   single clone from other workspaces, paste the rule from `python3 scripts/setup_codex_gemini.py --rules`
   into `~/.codex/AGENTS.md`.
3. Preview and register the bundled `lex-*` MCP servers in `~/.codex/config.toml` (Node.js 18+;
   creates a backup before writing):
   ```bash
   cd ~/Lex-Machina
   python3 scripts/setup_codex_gemini.py --codex --mode core          # dry-run (10 core servers)
   python3 scripts/setup_codex_gemini.py --codex --mode all --write   # all 22 keyless servers
   codex mcp list
   ```
   Manual template: [`tools/codex/config.example.toml`](tools/codex/config.example.toml).
</details>

<details>
<summary><b>Gemini CLI &amp; Antigravity (single-folder local clone, no global copies)</b></summary>

1. Keep one local clone (`~/Lex-Machina`) — no need to scatter symlinks across `~/.gemini/skills/`
   or `~/.gemini/config/skills/`.
2. **Gemini CLI:** inside the clone, [`GEMINI.md`](GEMINI.md) loads automatically. The root
   [`gemini-extension.json`](gemini-extension.json) exposes the 10 core keyless `lex-*` MCP
   servers via `${extensionPath}`. Enable them with
   `gemini extensions link ~/Lex-Machina`. Alternatively, preview or merge into `~/.gemini/settings.json`:
   ```bash
   cd ~/Lex-Machina
   python3 scripts/setup_codex_gemini.py --gemini --mode core          # dry-run (10 core servers)
   python3 scripts/setup_codex_gemini.py --gemini --mode all --write   # all 22 keyless servers
   ```
   (Avoid duplicating identical `lex-*` server names in both `gemini-extension.json` and `settings.json`.)
   Gemini CLI disables MCP servers in an untrusted folder: accept the trust prompt on the first run
   and check with `gemini mcp list` (expected: `Connected`).
3. **Antigravity:** add the single-folder rule printed by `python3 scripts/setup_codex_gemini.py --rules`
   to `~/.gemini/GEMINI.md`, pointing directly at `~/Lex-Machina/Wersja rozwojowa rozpakowana/...`.
</details>

<details>
<summary><b>Step 6: Grok (fetches from the repository)</b></summary>

1. Give Grok the repository: `https://github.com/michaleiatrak-star/Lex-Machina`.
2. Tell it which version to take:

   | Version | Directory |
   |---|---|
   | development | `Wersja rozwojowa rozpakowana/` |

3. Grok installs the skills itself (starting with `shared/`, then the router and DR skills).
4. Put the same rule as in Step 3 in Grok's instructions/personalisation.
</details>

### Scheduled tasks in Cowork

Cowork (Claude desktop app, paid plans) can run skills on a schedule, typically the
`audyt-systemu-v4` audit (new Dz.U. monitoring, closing WARN flags). Start the system audit in
graphic mode in Cowork and choose the system automation; it guides you through.

A task starts in a fresh session, so its prompt must name the audit mode. A bare "run an
audit" opens an interactive menu (PHASE 0B) that nobody answers.

| Goal | Frequency | Task prompt |
|---|---|---|
| New Dz.U. / consolidated texts | daily / weekdays | `Uruchom audyt-systemu-v4 w TRYBIE DZU: sprawdź mapę Dz.U., zaktualizuj tabelę MONITORING i AUDIT-JOURNAL.` |
| Full audit | weekly | `Uruchom audyt-systemu-v4 w TRYBIE AUTO: pełny audyt, Fazy 0–7, bez menu interaktywnego.` |
| Close open flags | weekly | `Uruchom audyt-systemu-v4 w TRYBIE WARN-CLOSE: zamknij otwarte warningi z references/WARN-OTWARTE.md.` |

A local task runs only while the app is open and the computer is on; a missed run is caught
up once. Check that each run ends with an `AUDIT-JOURNAL.md` entry (PHASE 7). All gates apply
in automatic sessions too.

<a id="versioning"></a>

### Versioning

| Channel | Location | Purpose |
|---|---|---|
| **Development** | `WERSJA ROZWOJOWA/` + `Wersja rozwojowa rozpakowana/` + marketplace | the only version (the stable one was withdrawn on 01.12.2026); every change on `main` is also published as a signed skills release, from which the Lex Machina app updates itself |

> **Stable version withdrawn (01.12.2026).** The development version is the only one; its last promotion (29.11.2026) had identical content.

Every change is recorded in the [audit journal](Wersja%20rozwojowa%20rozpakowana/audyt-systemu-v4/references/AUDIT-JOURNAL.md)
(one `## AUDYT-YYYY-MM-DD` section per session). The current to-do list is in
[`WARN-OTWARTE.md`](Wersja%20rozwojowa%20rozpakowana/audyt-systemu-v4/references/WARN-OTWARTE.md).

### Legal disclaimer

> **Lex Machina provides legal information, not legal advice.**
>
> - It is a support tool and **does not replace an advocate or legal adviser**; in matters of weight consult a professional representative.
> - Despite the gates, **verify every provision and case number yourself** in official sources (isap.sejm.gov.pl, sn.pl, orzeczenia.ms.gov.pl) before using it in proceedings.
> - Generated pleadings are **DRAFT** until a person consciously accepts them.
> - The law changes constantly; act maps are a snapshot as of the last audit.

### Contact and licence

Bugs and suggestions: [**Issues**](https://github.com/michaleiatrak-star/Lex-Machina/issues).
Licensed under **[GNU GPL v3](LICENSE)**.

---

<a id="polski"></a>

## Polski

### Czym jest Lex Machina

Lex Machina to zestaw **32 skilli** (host-neutralnych Agent Skills), które tworzą kompletny
warsztat pracy z polskim prawem. System pokrywa 16 dziedzin prawa polskiego i unijnego: od
routingu sprawy, przez analizę dowodów i strategię procesową, po generowanie pism. Każdy
przepis i każda sygnatura są weryfikowane online przed użyciem.

| Obszar | Co robi |
|---|---|
| Orkiestracja | router spraw z trybami **PRAWNIK / LAIK**, macierz aktywacji, checkpointy jakości |
| Wiedza dziedzinowa | 16 skilli DR; jeden moduł = jeden akt prawny; moduły zawierają wskazania z kwalifikatorem, a brzmienie przepisu jest zawsze czytane z ELI |
| Narzędzia wykonawcze | pisma procesowe, analiza umów i dowodów, przesłuchania świadków, chronologia, raporty |
| Antyhalucynacja | HARD GATE: zakaz cytowania prawa z pamięci, deterministyczne API, gradient weryfikacji cytatu |
| Governance | dziennik audytów, mapa Dz.U., katalog 2 664 tekstów jednolitych, paczka audytowa AI Act art. 12 |
| Wieloplatformowość | Claude, hosty zgodne z OpenAI (ChatGPT, Codex, API, Atlas) i Grok, te same bramki i metodologia |

> **Zasada naczelna:** *brak numeru artykułu jest lepszy niż błędny numer artykułu;
> brak sygnatury jest lepszy niż sygnatura nieweryfikowana lub fałszywa.*

### Szybki start

1. Pobierz repozytorium (`Code -> Download ZIP` lub `git clone`).
2. Zainstaluj skille na swoim hoście ([pełna instrukcja](#instalacja)).
3. Ustaw regułę sterującą w preferencjach hosta (Claude: User Preferences):
   ```
   Prawo PL: router→v3 pierwszy, ELI każdy przepis, HYBRID-VAL przed .docx. Karne: +kwalifikator.
   ```
4. Otwórz nową rozmowę i napisz: **„Mam sprawę prawną. Od czego zacząć?"**

### Architektura

```mermaid
flowchart TB
    U(["Użytkownik"]) --> R

    subgraph SYS["System skilli Lex Machina"]
        R["prawny-router-v3<br/>tryb PRAWNIK / LAIK"] --> PP["prawo-polskie-v2<br/>ROUTING-MAP + klucze JUR:"]
        PP --> DR["Dziedziny prawa<br/>DR-01 … DR-16<br/>jeden moduł = jeden akt"]
        DR --> EXEC["Skille wykonawcze<br/>pisma, analiza sądowa,<br/>umowy, dowody, raporty"]
        SH["Bramki weryfikacji<br/>PRAWO-HARDGATE v2.5<br/>SYGNATURY v1.6<br/>WERYFIKACJA-SLAD v1.8<br/>LEGAL GAUNTLET v3"]
        R -.->|"obowiązkowe bramki"| SH
        DR -.-> SH
        EXEC -.->|"każde powołanie"| SH
    end

    EXEC --> OUT(["Wynik ze śladem<br/>weryfikacji"])
    SH -.->|"API / konektory MCP"| SRC[("Źródła urzędowe<br/>ISAP/ELI, SAOS, CBOSA,<br/>SN, EUR-Lex")]
    AUD["audyt-systemu-v4<br/>AUDIT-JOURNAL + mapa Dz.U."] -.->|"audytuje"| SYS
```

**Przepływ sprawy:** router klasyfikuje sprawę i tryb, ładuje właściwe moduły DR (lazy
loading: jeden moduł = jeden akt prawny), skill wykonawczy realizuje zadanie, każde
powołanie przepisu lub orzeczenia przechodzi przez bramki, a wynik ma widoczny ślad weryfikacji.

**Gdzie są bramki:** bramki i moduły host-neutralne są w `shared/`. Wszystko, co dotyczy
wyłącznie prawa polskiego (HARDGATE, SYGNATURY, hierarchia źródeł, katalog t.j., rejestr
zmian), jest w pakiecie prawa polskiego `prawo-polskie-v2/krajowe/`. Skille sięgają do niego
przez klucze `JUR:` z [`prawo-polskie-v2/JURYSDYKCJA.md`](Wersja%20rozwojowa%20rozpakowana/prawo-polskie-v2/JURYSDYKCJA.md).
Dla jurysdykcji common law i nordyckich są osobne pliki metody
(`shared/RODZINA-PRAWA-COMMON-LAW.md`, `shared/RODZINA-PRAWA-NORDYCKIE.md`).

### Kompatybilność LLM

Skille (jedna wersja, rozwojowa) są host-neutralne. Ten sam zestaw działa na
Claude, na hostach zgodnych z OpenAI (ChatGPT, Codex, API, Atlas), na Google Gemini
(Gemini CLI, Antigravity) i na Grok, bez
przepisywania metodologii i bramek. Cały zestaw przetestowano na Claude i ChatGPT;
Codex CLI oraz Gemini CLI / Antigravity korzystają z natywnych plików kontekstu (`AGENTS.md`,
`GEMINI.md`, `gemini-extension.json`) i skryptu konfiguracji w trybie jednego folderu. Skille to
zwykły Markdown czytany pod wspólnym adapterem, więc nazwy operacji z jednego runtime są
traktowane jako semantyka, nie jako wymóg API konkretnego dostawcy.

| Element | Lokalizacja | Rola |
|---|---|---|
| Adapter runtime | [`shared/UNIVERSAL-RUNTIME-ADAPTER.md`](Wersja%20rozwojowa%20rozpakowana/shared/UNIVERSAL-RUNTIME-ADAPTER.md) | jeden kontrakt wykonawczy: mapuje operacje zależne od hosta (`view`, `web_search`, `web_fetch`, `create_file`, `show_widget`) na natywne funkcje hosta lub ich odpowiedniki |
| Manifest OpenAI | `<skill>/agents/openai.yaml` | rejestracja skilla na hostach OpenAI (`products: chatgpt, codex, api, atlas`), `allow_implicit_invocation`; obecny we wszystkich 33 skillach |
| Codex CLI (instrukcje i MCP) | [`AGENTS.md`](AGENTS.md), [`tools/codex/config.example.toml`](tools/codex/config.example.toml) | automatycznie ładowane reguły trybu jednego folderu / HARD GATE oraz szablon TOML `[mcp_servers.lex-*]` |
| Gemini CLI i Antigravity | [`GEMINI.md`](GEMINI.md), [`gemini-extension.json`](gemini-extension.json), [`tools/gemini/settings.example.json`](tools/gemini/settings.example.json) | plik kontekstu, manifest rozszerzenia Gemini CLI i przykład `settings.json` dla MCP |
| Pomocnik konfiguracji | [`scripts/setup_codex_gemini.py`](scripts/setup_codex_gemini.py) | podgląd dry-run i bezpieczne scalenie MCP + reguła jednego folderu (bez kopiowania skilli globalnie) |
| Manifest integralności | `<skill>/PORTABILITY-MANIFEST.md`, `CHECKSUMS.sha256` | lista plików z SHA-256, dowód bezstratnego przeniesienia między hostami |
| Pole `compatibility:` | frontmatter `SKILL.md` | wymagane operacje hosta (lub ich odpowiedniki wg adaptera) |

Zasady adaptera:

- **Fail-closed:** jeżeli obowiązkowego zasobu nie da się świeżo odczytać, skill się zatrzymuje; nie zastępuje go pamięcią modelu.
- **Te same bramki:** `PRAWO-HARDGATE`, `TEMPORAL-LAW-CHECK`, `LEGAL-QUALITY-GATE` działają identycznie na każdym hoście. Host bez generatora DOCX/PDF dostaje raport strukturalny; walidacja nie jest pomijana.
- **Prywatność:** statyczne widgety i skrypty nie wysyłają danych do żadnego dostawcy AI; wysyłka do zewnętrznego API tylko przez hosta i po jawnej decyzji użytkownika. Domyślna anonimizacja jest lokalna i deterministyczna.
- **Ścieżki:** `shared/PLIK.md` oznacza kanoniczny zasób zainstalowanego skilla, nie katalog systemowy.

### Struktura repozytorium

```
Lex-Machina/
├── README.md                                 ten plik
├── LICENSE                                   GNU GPL v3
├── DOKUMENTACJA-WDROZENIOWA-2026-07-13.md    dokumentacja wdrożeniowa
├── claude_desktop_config.json                przykładowa konfiguracja konektorów MCP
├── AGENTS.md                                 instrukcje trybu jednego folderu dla Codex CLI / Antigravity
├── GEMINI.md                                 instrukcje trybu jednego folderu dla Gemini CLI / Antigravity
├── gemini-extension.json                     manifest rozszerzenia Gemini CLI (10 bazowych MCP lex-*)
├── tools/codex/config.example.toml           przykład konfiguracji MCP dla Codex CLI
├── tools/gemini/settings.example.json        przykład settings.json MCP dla Gemini CLI
├── .claude-plugin/marketplace.json           marketplace Claude Code (kanał rozwojowy)
├── skills-release.json                       podpisane wydanie skilli (automatyczne aktualizacje aplikacji)
├── scripts/                                  skrypty wydania, przepakowania, kontroli archiwów i setup Codex/Gemini
├── benchmark/                                wyniki testów na bankach kazusów (per data)
├── WERSJA ROZWOJOWA/                         skille spakowane (.zip), wersja rozwojowa
└── Wersja rozwojowa rozpakowana/             źródła skilli, wersja rozwojowa (tu trafiają bieżące zmiany)
    ├── shared/                               bramki host-neutralne, moduły MOD-*, adapter runtime, tools/
    ├── prawny-router-v3/                     orkiestrator
    ├── prawo-polskie-v2/                     mapa routingu dziedzin, krajowe/ (pakiet prawa polskiego), mcp-servers/
    ├── przewodnik-prawny-v2/                 punkt wejścia dla laika
    ├── dr-01-… … dr-16-…/                    16 dziedzin prawa (każda z KATALOG-TJ.md)
    ├── analiza-sadowa-v6/ … raport-sytuacyjny-v2/   skille wykonawcze
    └── audyt-systemu-v4/                     governance: AUDIT-JOURNAL, mapy Dz.U., METODYKA-MODULY-DR
```

Każdy skill to folder z `SKILL.md` w korzeniu; wgrywa się **cały folder**.

### Katalog skilli

Routing i orkiestracja

| Skill | Rola |
|---|---|
| `prawny-router-v3` | punkt wejścia każdej sprawy prawnej (nie przy wzmiankach prawnych w pracy nad kodem): klasyfikacja [1]–[10], tryb PRAWNIK/LAIK, anonimizacja (KROK 0A), macierz aktywacji, step-tracker |
| `prawo-polskie-v2` | mapa routingu (sprawa -> skille DR), pakiet prawa polskiego `krajowe/`, konektory MCP |
| `przewodnik-prawny-v2` | punkt wejścia dla laika, prowadzenie krok po kroku |

Dziedziny prawa (DR-01 … DR-16)

| # | Skill | Zakres |
|---|---|---|
| 01 | `dr-01-ustroj-konstytucyjny-i-zrodla-prawa` | Konstytucja, źródła prawa, TK |
| 02 | `dr-02-prawo-cywilne-rodzinne-gospodarcze` | KC, KRO, KSH, KPC, prawo restrukturyzacyjne i upadłościowe |
| 03 | `dr-03-prawo-karne-wykroczenia-egzekucja` | KK, KPK, KW, KKW |
| 04 | `dr-04-prawo-pracy-zus-swiadczenia` | KP, ubezpieczenia społeczne (ZUS, KRUS), świadczenia |
| 05 | `dr-05-prawo-administracyjne-sadowoadministracyjne` | KPA, PPSA |
| 06 | `dr-06-podatki-finanse-publiczne-aml` | Ordynacja, VAT/PIT/CIT, finanse publiczne, AML |
| 07 | `dr-07-zamowienia-publiczne-fundusze-ue` | PZP, KIO, fundusze UE |
| 08 | `dr-08-samorzad-terytorialny-prawo-lokalne` | JST, prawo miejscowe, związki metropolitalne |
| 09 | `dr-09-budownictwo-srodowisko-energia-transport` | prawo budowlane, OOŚ, energetyka, transport (w tym CMR) |
| 10 | `dr-10-zdrowie-farmacja-zywnosc-rolnictwo` | prawo medyczne, farmaceutyczne, żywnościowe, rolne |
| 11 | `dr-11-cyfrowe-cyber-ai-dane-ip` | RODO (DPIA, DSAR, RCP/DPA, naruszenia 72 h), AI Act, DSA/DMA, KSC/NIS2, IP |
| 12 | `dr-12-sadownictwo-prokuratura-zawody-prawnicze` | ustrój sądów, prokuratura, zawody prawnicze, sądownictwo dyscyplinarne |
| 13 | `dr-13-sluzby-bezpieczenstwo-informacje-niejawne` | służby, bezpieczeństwo, informacje niejawne |
| 14 | `dr-14-prawo-ue-miedzynarodowe-prawa-czlowieka` | prawo UE, EKPC (w tym bramki skargi do ETPC), KPP |
| 15 | `dr-15-compliance-iso-governance-audyt` | compliance, ISO, sygnaliści |
| 16 | `dr-16-pisma-strategia-dowody-orzecznictwo` | przekrojowy warsztat procesowy |

Skille wykonawcze

| Skill | Zastosowanie |
|---|---|
| `pisma-procesowe-v3` | pozwy, apelacje, odpowiedzi na pozew, pisma w toku sprawy; bramki DRAFT/FINAL, recenzja niezależna |
| `pisma-proste-v2` | sprzeciwy, wezwania do zapłaty, proste wnioski |
| `analizator-umow-v1` | analiza, redakcja i korekta umów: relacje między postanowieniami (CAL-GATE), ryzyka w cudzym dokumencie, powierzenie danych, regulaminy |
| `analizator-dowodow-v3` | klasyfikacja, scoring i walidacja dowodów |
| `analizator-przepisow-v2` | przepisy, różnice między pojęciami prawnymi, vacatio legis, historia nowelizacji |
| `orzeczenia-sadowe-v2` | wyszukiwanie i weryfikacja orzecznictwa: linie orzecznicze, tezy, status, strona a sąd |
| `analiza-sadowa-v6` | pełna, wieloprzebiegowa analiza sprawy (ekstrakcja, struktura, predykcja); lista PP-1…PP-8 dla każdego pisma strony przeciwnej |
| `chronologia-sprawy-v1` | oś czasu zdarzeń prawnych |
| `przesluchanie-swiadkow-v2-min90` | pytania do świadków, kontrprzesłuchanie (90+ pytań); inwentarz zeznań ze wszystkich protokołów; świadek w procesie cywilnym i karnym |
| `raport-sytuacyjny-v2` | interaktywny raport ryzyk (tryby IND/BIZ) |
| `raport-klienta-v1` | raport statusu sprawy dla klienta końcowego |

Governance

| Skill | Rola |
|---|---|
| `audyt-systemu-v4` | audyt jakości i aktualności: [dziennik audytów](Wersja%20rozwojowa%20rozpakowana/audyt-systemu-v4/references/AUDIT-JOURNAL.md), mapy Dz.U., deduplikacja, metodyka modułów DR |

Co czytać, aby poznać stan systemu:

| Artefakt | Plik | Co daje |
|---|---|---|
| Otwarte flagi | [`references/WARN-OTWARTE.md`](Wersja%20rozwojowa%20rozpakowana/audyt-systemu-v4/references/WARN-OTWARTE.md) | wszystko, co jeszcze do zrobienia, w jednym miejscu; czytaj to zamiast całego dziennika |
| Raporty pokrycia | [`references/raporty-pokrycia-2026-08-13/`](Wersja%20rozwojowa%20rozpakowana/audyt-systemu-v4/references/raporty-pokrycia-2026-08-13/) | pokrycie per kodeks (pełne / częściowe / śladowe) i priorytety, stan na 13.08.2026 |
| Teksty jednolite | [`krajowe/shared/KATALOG-TJ.md`](Wersja%20rozwojowa%20rozpakowana/prawo-polskie-v2/krajowe/shared/KATALOG-TJ.md) | wszystkie 2 664 obowiązujące t.j., z przypisaniem do dziedzin DR |
| Mapa Dz.U. | `references/mapa_dzu_*.md` (najnowsza: 2026-10-04) | data „zdjęcia" stanu prawnego |

Dziennik audytów (ponad 1 150 sesji) to ślad forensyczny dla audytora i pod AI Act art. 12,
nie codzienna lektura. Od poprzedniego wydania stabilnego luki wymieniane wcześniej (KKW,
PPSA, SUS dział 2, układ w Prawie restrukturyzacyjnym) mają dedykowane moduły. Pozostałe
luki są w `WARN-OTWARTE.md`.

### Mechanizmy antyhalucynacyjne

**PRAWO-HARDGATE v2.5: zakaz cytowania prawa z pamięci.** Żaden przepis, numer Dz.U.,
stawka, termin ani sygnatura nie może paść bez weryfikacji online w tym samym kroku.
Hierarchia źródeł:

```
POZIOM A  konektory MCP (verify_article, verify_signature, gdy skonfigurowane)
POZIOM B  strukturalne API: api.sejm.gov.pl/eli (akty + łańcuch t.j.),
                            saos.org.pl/api (sygnatury), EUR-Lex/CELEX (UE)
POZIOM C  web_search / web_fetch, wyłącznie fallback
```

Zawsze najnowszy tekst jednolity (deterministycznie przez endpoint ELI `/references`),
weryfikacja przedmiotu aktu (tytuł a teza), osobny reżim dla wyroków TK 2024–2026 i kontrola
przepisów uchylonych.

**SYGNATURY v1.6: kontrakt wyniku weryfikacji sygnatury.**

| Status | Reakcja |
|---|---|
| `FOUND` | dokładnie jedno trafienie, cytuj z pełnymi danymi |
| `NOT_FOUND` | zero trafień w pokrytym zakresie, **nie cytuj** |
| `AMBIGUOUS` | ta sama sygnatura w 2+ sądach, przedstaw kandydatów, nie wybieraj |
| `OUT_OF_SCOPE` | baza nie pokrywa sądu/okresu, eskaluj do bazy oficjalnej |

Snapshot CBOSA (NSA/WSA) zostaje oznaczony jako snapshot i nie awansuje do weryfikacji na żywo.

**WERYFIKACJA-SLAD v1.8: gradient weryfikacji cytatu.** Poziom weryfikacji musi odpowiadać
sile twierdzenia; zamyka to lukę „prawdziwy cytat, fałszywa teza":

```
ISTNIENIE  samo powołanie kotwicy (sygnatura, nr Dz.U.)
TREŚĆ      parafraza („SN przyjął, że…")
FRAGMENT   cytat dosłowny / pinpoint
```

Do tego guard STRON (realna sygnatura doczepiona do innej sprawy = blokada), reguła kalibracji
(twierdzisz FRAGMENT, osiągasz TREŚĆ: złagodź tezę) i widoczny ślad (`[VER: źródło, data]`)
w każdej odpowiedzi.

**LEGAL GAUNTLET v3.** Recenzja niezależna z izolacją techniczną, bramka dopuszczalności przed
meritum, rachunek roszczenia, bramki skargi do ETPC, kontrola wniosku do organu i dobra
dziecka, integralność źródła, słownik statusów i FILE CHECK odwołań do załączników.

**MOD-AUDIT-BUNDLE: artefakt zgodności AI Act art. 12.** Manifest JSON, sumy SHA-256,
metadane (model, tryb, źródła, zatwierdzający), jawne statusy `MISSING`. Dowód dla audytora,
nigdy załącznik do pisma.

### Baza źródeł i portali

Każde wyszukiwanie trafia do skatalogowanej bazy źródeł o przypisanym rzędzie wiarygodności
([`HIERARCHIA-ZRODEL.md`](Wersja%20rozwojowa%20rozpakowana/prawo-polskie-v2/krajowe/shared/HIERARCHIA-ZRODEL.md),
[`PORTALE-BRANZOWE-RZAD-2B.md`](Wersja%20rozwojowa%20rozpakowana/prawo-polskie-v2/krajowe/shared/PORTALE-BRANZOWE-RZAD-2B.md);
router ładuje oba przez `JUR:hierarchia-zrodel` i `JUR:portale-branzowe`).

| Rząd | Źródła | Zastosowanie |
|---|---|---|
| 1 | isap.sejm.gov.pl + api.sejm.gov.pl/eli, sejm.gov.pl, eur-lex.europa.eu, dzienniki.gov.pl, UOKiK, PARP, UODO, BIP organów | wyłączne źródło brzmienia przepisu |
| 2A | sn.pl, orzeczenia.ms.gov.pl, CBOSA (NSA i 16 WSA), trybunal.gov.pl, KIO, SAOS, TSUE, ETPC, portale sądów dyscyplinarnych, interpretacje urzędowe ([`INTERPRETACJE-URZEDOWE.md`](Wersja%20rozwojowa%20rozpakowana/prawo-polskie-v2/krajowe/shared/INTERPRETACJE-URZEDOWE.md)) | oficjalne orzecznictwo i interpretacje |
| 2B | uznane portale prawnicze i branżowe per dziedzina DR; LEX i Legalis przy licencji | komentarz i kontekst, zawsze ze znacznikiem źródła pomocniczego |
| 3 | strony kancelarii, blogi, NGO | wyłącznie trop; obowiązkowe skrzyżowanie z Rzędem 1/2A |

Konektory MCP (dostęp deterministyczny, poziom A): `lex-isap`, `lex-saos`, `lex-cbosa`,
`lex-eurlex`, `lex-eureka`, `lex-krs`, `lex-wl`, `lex-nbp`, `lex-sudop`, `lex-uodo`. Serwery są
w [`prawo-polskie-v2/mcp-servers/`](Wersja%20rozwojowa%20rozpakowana/prawo-polskie-v2/mcp-servers/)
(`dist/lex-mcp.mjs`, zależności wbudowane, bez `npx` i bez pobierania z npm przy starcie).

| Host | Konfiguracja |
|---|---|
| Claude Code + marketplace (plugin `prawo-polskie-v2`) | automatycznie, `.mcp.json` pluginu instaluje się z wtyczką |
| Claude Desktop (bez pluginu) | [`claude_desktop_config.json`](claude_desktop_config.json): zamień `<KATALOG_REPOZYTORIUM>` na ścieżkę klonu; albo rozszerzenie `lex-machina.mcpb` (`python zbuduj_pakiet.py --mcpb`) |
| OpenAI Codex CLI | [`tools/codex/config.example.toml`](tools/codex/config.example.toml) albo `python3 scripts/setup_codex_gemini.py --codex --mode core\|all --write` |
| Google Gemini CLI | [`gemini-extension.json`](gemini-extension.json) (`contextFileName: "GEMINI.md"`) albo [`tools/gemini/settings.example.json`](tools/gemini/settings.example.json) / `python3 scripts/setup_codex_gemini.py --gemini --mode core\|all --write` |

> Jedno źródło rejestracji. Gdy działa plugin `prawo-polskie-v2`, usuń wpisy `lex-*`
> z `claude_desktop_config.json`, inaczej sesja widzi dwa komplety tych samych narzędzi.

### Instalacja

Wymagania: konto na obsługiwanym hoście ([claude.ai](https://claude.ai), host zgodny
z OpenAI albo Grok) w planie z wgrywaniem skilli oraz przeglądarka.

<details>
<summary><b>Krok 1: pobierz repozytorium</b></summary>

GitHub -> **Code** -> **Download ZIP**, albo:

```bash
git clone https://github.com/michaleiatrak-star/Lex-Machina.git
```

Skille są w katalogu wersji (rozpakowanym lub jako pojedyncze `.zip` w
`WERSJA ROZWOJOWA/`).
</details>

<details>
<summary><b>Krok 2: dodaj skille do Claude AI</b></summary>

Claude AI -> **Customize** -> **Wtyczki** -> **Dodaj rynek** -> **z repozytorium** ->
`https://github.com/michaleiatrak-star/Lex-Machina/`, potem dodaj każdy skill. Aktualizują się
automatycznie.

Metoda alternatywna (bez automatycznych aktualizacji): Claude AI -> **Customize** ->
**Nowy skill** -> **Wgraj skill z komputera** -> wskaż **cały folder** skilla (nie sam `SKILL.md`).

| Etap | Skille | Status |
|---|---|---|
| 1 | `shared/` | obowiązkowy |
| 2 | `prawo-polskie-v2/`, `prawny-router-v3/` | obowiązkowe |
| 3 | `dr-01/` … `dr-16/` | wgraj wszystkie |
| 4 | skille wykonawcze | wg potrzeb (zalecany: `przewodnik-prawny-v2/`) |
| 5 | `audyt-systemu-v4/` | opcjonalny (administracja) |

Minimalna instalacja: `shared/` + `prawo-polskie-v2/` + `prawny-router-v3/` +
`przewodnik-prawny-v2/` + jeden skill wykonawczy + skille DR właściwe dla Twojej sprawy.
</details>

<details>
<summary><b>Claude Code: marketplace przypięty do tagu</b></summary>

```text
/plugin marketplace add michaleiatrak-star/Lex-Machina#<TAG>
/plugin install prawny-router-v3@lex-machina-legal-skills
```

`#<TAG>` przypina katalog do wydania skilli; bez niego instalujesz bieżący `main`. Zależności
(`shared`, DR-01–DR-16, skille wykonawcze) instalują się razem z routerem. Pole `dependencies`
wymaga aktualnego Claude Code CLI (zweryfikowano na 2.1.296).
</details>

<details>
<summary><b>Krok 3: User Preferences (kluczowy)</b></summary>

Claude AI -> ikona konta -> **Settings** -> **User Preferences** -> wpisz dokładnie:

```
Prawo PL: router→v3 pierwszy, ELI każdy przepis, HYBRID-VAL przed .docx. Karne: +kwalifikator.
```

| Fragment | Znaczenie |
|---|---|
| `router→v3 pierwszy` | router wczytywany jako pierwszy w każdej sprawie |
| `ELI każdy przepis` | weryfikacja każdego przepisu w ELI/ISAP (isap.sejm.gov.pl) |
| `HYBRID-VAL przed .docx` | walidacja hybrydowa przed generowaniem Worda |
| `Karne: +kwalifikator` | w sprawach karnych moduł kwalifikatora karnomaterialnego |

Allowlista domen: Claude AI -> **Settings** -> **Capabilities** -> **Additional allowed
domains** -> ustaw `All Domains`. Bez tego Claude może blokować bezpośredni dostęp do źródeł
urzędowych używanych przez HARD GATE.

Bez `All Domains` dopuść co najmniej te domeny (źródła konektorów `lex-*` i HARD GATE; stan 2026-12-08):

| Grupa | Domeny |
|---|---|
| Legislacja | `api.sejm.gov.pl`, `isap.sejm.gov.pl`, `eli.gov.pl`, `dziennikiurzedowe.gov.pl` |
| Dzienniki wojewódzkie (prawo miejscowe) | `edzienniki.duw.pl`, `edzienniki.bydgoszcz.uw.gov.pl`, `edziennik.lublin.uw.gov.pl`, `dzienniki.luw.pl`, `dziennik.lodzkie.eu`, `edziennik.malopolska.uw.gov.pl`, `edziennik.mazowieckie.pl`, `duwo.opole.uw.gov.pl`, `edziennik.rzeszow.uw.gov.pl`, `edziennik.bialystok.uw.gov.pl`, `edziennik.gdansk.uw.gov.pl`, `dzienniki.slask.eu`, `edziennik.kielce.uw.gov.pl`, `edzienniki.olsztyn.uw.gov.pl`, `edziennik.poznan.uw.gov.pl`, `e-dziennik.szczecin.uw.gov.pl` |
| Orzecznictwo i interpretacje | `www.saos.org.pl`, `orzeczenia.nsa.gov.pl`, `www.sn.pl`, `orzeczenia.ms.gov.pl`, `ipo.trybunal.gov.pl`, `otkzu.trybunal.gov.pl`, `orzeczenia.uzp.gov.pl`, `orzeczenia.uodo.gov.pl`, `etpcz.ms.gov.pl`, `eureka.mf.gov.pl` |
| Rejestry i zamówienia | `api-krs.ms.gov.pl`, `wyszukiwarka-krs.ms.gov.pl`, `wl-api.mf.gov.pl`, `dane.biznes.gov.pl`, `api.nbp.pl`, `api-sudop.uokik.gov.pl`, `rejestrumow.gov.pl`, `ezamowienia.gov.pl` |
| Prawo UE | `eur-lex.europa.eu`, `publications.europa.eu` |
</details>

<details>
<summary><b>Krok 4: weryfikacja i rozwiązywanie problemów</b></summary>

Test: nowa rozmowa -> *„Mam sprawę prawną. Od czego zacząć?"*. System powinien uruchomić
router, dopytać o charakter sprawy i zaproponować przewodnik.

| Problem | Rozwiązanie |
|---|---|
| Claude nie używa routera | sprawdź dokładny tekst User Preferences i czy router jest zainstalowany |
| Skill nie pojawia się po wgraniu | wskaż **folder**, nie plik `SKILL.md` |
| Cytowanie bez weryfikacji | napisz *„przypomnij sobie zasady HARDGATE"*; sprawdź, czy jest zainstalowany `prawo-polskie-v2/` (zawiera `krajowe/shared/PRAWO-HARDGATE.md`) |
| Błąd „description too long" | uruchom *„przeprowadź audyt systemu"*, wskaże winny skill |
</details>

<details>
<summary><b>Krok 5: ChatGPT (hosty zgodne z OpenAI)</b></summary>

Wgraj **te same foldery skilli** w **tej samej kolejności** co w Kroku 2, z dowolnego
z dwóch katalogów wersji. Każdy skill ma `agents/openai.yaml` i korzysta ze wspólnego
adaptera runtime.

Odpowiednikiem User Preferences jest **Ustawienia -> Personalizacja -> Instrukcje
niestandardowe**. Wklej tę samą regułę co w Kroku 3. Instrukcje działają w każdej nowej
rozmowie. Bez natywnego generatora DOCX/PDF system zwraca równoważny raport strukturalny;
walidacja końcowa nie jest pomijana.
</details>

<details>
<summary><b>Codex CLI (jeden folder, bez kopiowania globalnego)</b></summary>

1. Sklonuj repozytorium do **jednego katalogu** (nie kopiuj i nie symlinkuj skilli do `~/.agents/skills/`):
   ```bash
   git clone https://github.com/michaleiatrak-star/Lex-Machina.git ~/Lex-Machina
   ```
2. Wewnątrz klonu Codex CLI automatycznie wczytuje [`AGENTS.md`](AGENTS.md). Aby używać tego samego
   klonu z innych projektów, wklej regułę z `python3 scripts/setup_codex_gemini.py --rules` do
   `~/.codex/AGENTS.md`.
3. Podgląd i bezpieczne dopisanie serwerów MCP `lex-*` do `~/.codex/config.toml` (Node.js 18+;
   skrypt tworzy kopię zapasową przed zapisem):
   ```bash
   cd ~/Lex-Machina
   python3 scripts/setup_codex_gemini.py --codex --mode core          # dry-run (10 serwerów bazowych)
   python3 scripts/setup_codex_gemini.py --codex --mode all --write   # 22 serwery bezkluczowe
   codex mcp list
   ```
   Szablon ręczny: [`tools/codex/config.example.toml`](tools/codex/config.example.toml).
</details>

<details>
<summary><b>Gemini CLI i Antigravity (jeden folder, bez kopiowania globalnego)</b></summary>

1. Trzymaj jeden lokalny klon (`~/Lex-Machina`) — bez rozsiewania symlinków po `~/.gemini/skills/`
   i `~/.gemini/config/skills/`.
2. **Gemini CLI:** w katalogu klonu [`GEMINI.md`](GEMINI.md) ładuje się automatycznie. Manifest
   [`gemini-extension.json`](gemini-extension.json) udostępnia 10 bazowych bezkluczowych serwerów
   MCP `lex-*` przez `${extensionPath}`. Włączysz je poleceniem
   `gemini extensions link ~/Lex-Machina`. Zamiast tego możesz dopisać je do `~/.gemini/settings.json`:
   ```bash
   cd ~/Lex-Machina
   python3 scripts/setup_codex_gemini.py --gemini --mode core          # dry-run (10 serwerów bazowych)
   python3 scripts/setup_codex_gemini.py --gemini --mode all --write   # 22 serwery bezkluczowe
   ```
   (Nie dubluj tych samych nazw `lex-*` naraz w `gemini-extension.json` i w `settings.json`.)
   Gemini CLI wyłącza serwery MCP w folderze, któremu nie nadano zaufania: potwierdź zaufanie przy
   pierwszym uruchomieniu, a stan sprawdź przez `gemini mcp list` (ma być `Connected`).
3. **Antigravity:** wklej do `~/.gemini/GEMINI.md` regułę wypisaną przez
   `python3 scripts/setup_codex_gemini.py --rules`, wskazującą bezpośrednio na
   `~/Lex-Machina/Wersja rozwojowa rozpakowana/...`.
</details>

<details>
<summary><b>Krok 6: Grok (pobranie z repozytorium)</b></summary>

1. Podaj Grokowi repozytorium: `https://github.com/michaleiatrak-star/Lex-Machina`.
2. Wskaż wersję:

   | Wersja | Katalog |
   |---|---|
   | rozwojowa | `Wersja rozwojowa rozpakowana/` |

3. Grok sam instaluje skille (od `shared/`, potem router i skille DR).
4. Tę samą regułę co w Kroku 3 wpisz w instrukcjach/personalizacji Grok.
</details>

### Zadania cykliczne w Cowork

Cowork (aplikacja desktop Claude, plany płatne) uruchamia skille według harmonogramu,
typowo audyt `audyt-systemu-v4` (monitoring nowych Dz.U., zamykanie flag WARN). Uruchom audyt
systemu w trybie graficznym w Cowork i wybierz automatyzację systemu; system poprowadzi
Cię dalej.

Zadanie startuje w świeżej sesji, więc prompt musi wskazywać tryb audytu. Samo „przeprowadź
audyt" otwiera interaktywne menu (FAZA 0B), na które nikt nie odpowie.

| Cel | Częstotliwość | Prompt zadania |
|---|---|---|
| Nowe Dz.U. / t.j. | codziennie / dni robocze | `Uruchom audyt-systemu-v4 w TRYBIE DZU: sprawdź mapę Dz.U., zaktualizuj tabelę MONITORING i AUDIT-JOURNAL.` |
| Pełny audyt | co tydzień | `Uruchom audyt-systemu-v4 w TRYBIE AUTO: pełny audyt, Fazy 0–7, bez menu interaktywnego.` |
| Zamykanie flag | co tydzień | `Uruchom audyt-systemu-v4 w TRYBIE WARN-CLOSE: zamknij otwarte warningi z references/WARN-OTWARTE.md.` |

Zadanie lokalne działa tylko przy otwartej aplikacji i włączonym komputerze; pominięty termin
jest nadrabiany jednym przebiegiem. Sprawdzaj, czy każdy przebieg kończy się wpisem
w `AUDIT-JOURNAL.md` (FAZA 7). Wszystkie bramki obowiązują także w sesjach automatycznych.

### Wersjonowanie

| Kanał | Lokalizacja | Przeznaczenie |
|---|---|---|
| **Rozwojowa** | `WERSJA ROZWOJOWA/` + `Wersja rozwojowa rozpakowana/` + marketplace | jedyna wersja (stabilna wycofana 01.12.2026); każda zmiana w `main` jest też publikowana jako podpisane wydanie skilli, z którego aktualizuje się aplikacja Lex Machina |

> **Wersja stabilna wycofana (01.12.2026).** Wersja rozwojowa jest jedyną; ostatnia promocja (29.11.2026) miała identyczną treść.

Każda zmiana jest odnotowana w [dzienniku audytów](Wersja%20rozwojowa%20rozpakowana/audyt-systemu-v4/references/AUDIT-JOURNAL.md)
(jedna sekcja `## AUDYT-YYYY-MM-DD` na sesję). Bieżący zakres „do zrobienia" jest
w [`WARN-OTWARTE.md`](Wersja%20rozwojowa%20rozpakowana/audyt-systemu-v4/references/WARN-OTWARTE.md).

### Zastrzeżenia prawne

> **Lex Machina dostarcza informację prawną, nie poradę prawną.**
>
> - System jest narzędziem wspomagającym i **nie zastępuje adwokata ani radcy prawnego**; w sprawach o istotnej wadze skonsultuj się z profesjonalnym pełnomocnikiem.
> - Mimo bramek weryfikacyjnych **zweryfikuj samodzielnie** każdy przepis i każdą sygnaturę w źródłach oficjalnych (isap.sejm.gov.pl, sn.pl, orzeczenia.ms.gov.pl) przed użyciem w postępowaniu.
> - Wygenerowane pisma mają status **DRAFT** do czasu świadomej akceptacji przez człowieka.
> - Stan prawny zmienia się stale; mapy aktów są „zdjęciem" na datę ostatniego audytu.

### Kontakt i licencja

Błędy i sugestie: [**Issues**](https://github.com/michaleiatrak-star/Lex-Machina/issues).
Projekt na licencji **[GNU GPL v3](LICENSE)**.

<div align="center">
<sub>Lex Machina: prawo z maszyny, weryfikacja ze źródła. / Law from the machine, verification from the source.</sub>
</div>
