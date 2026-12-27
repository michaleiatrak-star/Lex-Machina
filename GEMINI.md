# GEMINI.md — Lex Machina (Google Gemini CLI & Antigravity)

This repository is the **single canonical folder** for the **Lex Machina** Polish and EU legal skill system (`Wersja rozwojowa rozpakowana/`, development channel). You do **not** need to copy or symlink skills into global agent directories (`~/.agents/skills/`, `~/.gemini/config/skills/`, `~/.gemini/skills/`, etc.) when working from this clone or loading it as a Gemini CLI extension.

## 1. Using Lex Machina as a legal workbench

For any Polish or EU legal analysis, contract review, evidence assessment, case-law search, or pleading draft:

1. **Steering rule:**
   `Prawo PL: router→v3 pierwszy, ELI każdy przepis, HYBRID-VAL przed .docx. Karne: +kwalifikator.`
2. **Entry points (relative to repo root / `${extensionPath}`):**
   - Orchestrator: `Wersja rozwojowa rozpakowana/prawny-router-v3/SKILL.md`
   - Polish-law facade (`JUR:` keys & DR routing): `Wersja rozwojowa rozpakowana/prawo-polskie-v2/SKILL.md`
   - Polish-law modules (part 2): `Wersja rozwojowa rozpakowana/prawo-polskie-moduly-v1/SKILL.md`
   - Domain modules (one module = one legal act): `Wersja rozwojowa rozpakowana/dr-01-*/` … `dr-16-*/`
   - Host-neutral gates & runtime adapter: `Wersja rozwojowa rozpakowana/shared/SKILL.md`, `Wersja rozwojowa rozpakowana/shared/UNIVERSAL-RUNTIME-ADAPTER.md`
3. **HARD GATE (non-negotiable):**
   - Never cite statutory articles, paragraphs, Dz.U. numbers, statutory deadlines/amounts, or court case numbers from model memory.
   - Verify every legal provision and judgment live via official sources (`isap.sejm.gov.pl` / `api.sejm.gov.pl/eli`, `sn.pl`, `orzeczenia.nsa.gov.pl`, `orzeczenia.ms.gov.pl`, `saos.org.pl`, `eur-lex.europa.eu`) or the bundled `lex-*` MCP servers.
   - Resolve `shared/FILE.md` against `Wersja rozwojowa rozpakowana/shared/FILE.md`.
   - Fail closed: if a required module or official source cannot be read fresh, stop and report the limitation instead of substituting model memory.
   - Do **not** invoke the legal router for incidental legal mentions while writing software (licenses, GDPR comments in code).

## 2. Gemini CLI extension & MCP servers

- Root manifest: `gemini-extension.json` (`contextFileName: "GEMINI.md"`, bundled 10 core keyless `lex-*` MCP servers pointing at `${extensionPath}/Wersja rozwojowa rozpakowana/prawo-polskie-v2/mcp-servers/dist/lex-mcp.mjs`).
- Alternative `settings.json` snippet (without installing as an extension): `tools/gemini/settings.example.json`.
- Safe dry-run / merge helper (Node.js 18+, zero global skill copies):
  ```bash
  python3 scripts/setup_codex_gemini.py --gemini --mode core            # dry-run preview
  python3 scripts/setup_codex_gemini.py --gemini --mode all --write    # all 22 keyless servers
  python3 scripts/setup_codex_gemini.py --rules                         # single-folder ~/.gemini/GEMINI.md snippet
  ```
- Avoid registering the same `lex-*` server names both in `gemini-extension.json` and in `~/.gemini/settings.json` (in Gemini CLI, `settings.json` overrides extension entries of the same name).
- Never commit API keys or CEIDG JWT tokens (`CEIDG_API_KEY`) to the repository.

## 3. Repository contributor guidelines

- Active skill sources live in **`Wersja rozwojowa rozpakowana/`**. Packed archives live in **`WERSJA ROZWOJOWA/`**. Never edit `.zip` files manually.
- Keep `README.md` bilingual (English and Polish sections in sync).
- After modifying any file inside `Wersja rozwojowa rozpakowana/`, refresh `CHECKSUMS.sha256`, run `python3 scripts/repack_development_archives.py`, and verify with `python3 scripts/verify_development_archives.py`.
- Before opening a PR, run:
  ```bash
  python3 scripts/setup_codex_gemini.py --verify
  python3 "Wersja rozwojowa rozpakowana/audyt-systemu-v4/scripts/check_checksums.py" "Wersja rozwojowa rozpakowana"
  python3 "Wersja rozwojowa rozpakowana/audyt-systemu-v4/scripts/run_regression_suite.py" --repo-root "Wersja rozwojowa rozpakowana"
  ```
