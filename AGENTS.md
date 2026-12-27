# AGENTS.md — Lex Machina (OpenAI Codex CLI / Antigravity / compatible hosts)

This repository is the **single canonical folder** for the **Lex Machina** Polish and EU legal skill system (`Wersja rozwojowa rozpakowana/`, development channel). You do **not** need to copy or symlink all skills into global agent directories (`~/.agents/skills/`, `~/.codex/skills/`, etc.) when working from this clone.

## 1. Using Lex Machina as a legal workbench

For any Polish or EU legal analysis, contract review, evidence assessment, case-law search, or pleading draft:

1. **Steering rule:**
   `Prawo PL: router→v3 pierwszy, ELI każdy przepis, HYBRID-VAL przed .docx. Karne: +kwalifikator.`
2. **Entry points (relative to repo root):**
   - Orchestrator: `Wersja rozwojowa rozpakowana/prawny-router-v3/SKILL.md`
   - Polish-law facade (`JUR:` keys & DR routing): `Wersja rozwojowa rozpakowana/prawo-polskie-v2/SKILL.md`
   - Polish-law modules (part 2): `Wersja rozwojowa rozpakowana/prawo-polskie-moduly-v1/SKILL.md`
   - Domain modules (one module = one legal act): `Wersja rozwojowa rozpakowana/dr-01-*/` … `dr-16-*/`
   - Host-neutral gates & runtime adapter: `Wersja rozwojowa rozpakowana/shared/SKILL.md`, `Wersja rozwojowa rozpakowana/shared/UNIVERSAL-RUNTIME-ADAPTER.md`
3. **HARD GATE (non-negotiable):**
   - Never cite statutory articles, paragraphs, Dz.U. numbers, statutory deadlines/amounts, or court case numbers from model memory.
   - Verify every legal provision and judgment live via official sources (`isap.sejm.gov.pl` / `api.sejm.gov.pl/eli`, `sn.pl`, `orzeczenia.nsa.gov.pl`, `orzeczenia.ms.gov.pl`, `saos.org.pl`, `eur-lex.europa.eu`) or the bundled `lex-*` MCP servers.
   - Treat `shared/FILE.md` references as canonical paths inside `Wersja rozwojowa rozpakowana/shared/FILE.md`.
   - Follow fail-closed behavior: if a mandatory resource or live source cannot be read, stop and report it rather than guessing.
   - Do **not** trigger the legal router for incidental legal mentions in software engineering work (licenses, GDPR notes in code).

### Global single-folder rule snippet (optional for `~/.codex/AGENTS.md`)

Instead of spraying symlinks across global skill folders, you can keep one clone and reference it in `~/.codex/AGENTS.md`:

```bash
python3 scripts/setup_codex_gemini.py --rules
```

## 2. Bundled `lex-*` MCP servers in Codex CLI

Pre-bundled stdio servers live in `Wersja rozwojowa rozpakowana/prawo-polskie-v2/mcp-servers/dist/lex-mcp.mjs` (Node.js 18+, zero `npm install` or `npx` downloads).

- Template (10 core keyless servers matching `claude_desktop_config.json`): `tools/codex/config.example.toml`
- Preview / safe merge into `~/.codex/config.toml` (creates a backup before editing):
  ```bash
  python3 scripts/setup_codex_gemini.py --codex --mode core            # dry-run preview
  python3 scripts/setup_codex_gemini.py --codex --mode all --write     # all 22 keyless servers
  ```
- Verify registration inside Codex: `codex mcp list` (or `/mcp` inside the TUI).
- Never commit API keys or CEIDG JWT tokens (`CEIDG_API_KEY`) to the repository.

## 3. Repository contributor guidelines

- Current skill sources live in **`Wersja rozwojowa rozpakowana/`**. Packed archives live in **`WERSJA ROZWOJOWA/`**. Do not edit `.zip` files by hand.
- Keep `README.md` bilingual (English and Polish sections in sync).
- When modifying any skill inside `Wersja rozwojowa rozpakowana/`:
  - Refresh that skill's `CHECKSUMS.sha256` and repack via `python3 scripts/repack_development_archives.py`.
  - Verify archive parity via `python3 scripts/verify_development_archives.py`.
- Before opening a PR, run the checks applicable to your change:
  ```bash
  python3 scripts/setup_codex_gemini.py --verify
  python3 "Wersja rozwojowa rozpakowana/audyt-systemu-v4/scripts/check_checksums.py" "Wersja rozwojowa rozpakowana"
  python3 "Wersja rozwojowa rozpakowana/audyt-systemu-v4/scripts/run_regression_suite.py" --repo-root "Wersja rozwojowa rozpakowana"
  ```
