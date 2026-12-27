#!/usr/bin/env python3
"""Testy scripts/setup_codex_gemini.py (biblioteka standardowa, pliki tymczasowe)."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path, PureWindowsPath

sys.path.insert(0, str(Path(__file__).resolve().parent))
import setup_codex_gemini as setup  # noqa: E402

try:
    import tomllib
except ModuleNotFoundError:  # Python < 3.11
    tomllib = None


class CodexGemini(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = Path(folder.name)

    def block(self, *names: str, path: object = "/x/lex-mcp.mjs") -> str:
        return setup.build_codex_toml_block(names or ("isap",), path)  # type: ignore[arg-type]

    @unittest.skipIf(tomllib is None, "tomllib od Pythona 3.11")
    def test_windows_path_survives_every_write(self) -> None:
        target = self.dir / "config.toml"
        path = PureWindowsPath(r"C:\Users\Jan\new\lex-mcp.mjs")
        for _ in range(3):
            setup.merge_codex_toml(target, self.block(path=path), True)
            data = tomllib.loads(target.read_text(encoding="utf-8"))
            self.assertEqual(data["mcp_servers"]["lex-isap"]["args"][0], str(path))

    def test_manual_entries_stop_the_write(self) -> None:
        for name, text in {
            "obok": '[mcp_servers.lex-isap]\ncommand="x"\n\n' + self.block(),
            "cudzyslow": '[mcp_servers."lex-isap"]\ncommand="x"\n',
        }.items():
            with self.subTest(name):
                target = self.dir / f"{name}.toml"
                target.write_text(text, encoding="utf-8")
                with self.assertRaises(SystemExit):
                    setup.merge_codex_toml(target, self.block(), True)
                self.assertEqual(target.read_text(encoding="utf-8"), text)

    def test_other_settings_and_the_original_are_kept(self) -> None:
        target = self.dir / "config.toml"
        target.write_text("model = 'x'\n", encoding="utf-8")
        setup.merge_codex_toml(target, self.block("isap"), True)
        setup.merge_codex_toml(target, self.block("isap", "sn"), True)
        text = target.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("model = 'x'\n"))
        self.assertEqual(text.count("[mcp_servers.lex-isap]"), 1)
        self.assertEqual((self.dir / "config.toml.bak-lex-machina").read_text(encoding="utf-8"), "model = 'x'\n")

    def test_preview_writes_nothing(self) -> None:
        setup.merge_codex_toml(self.dir / "a.toml", self.block(), False)
        setup.merge_gemini_settings(self.dir / "b.json", {"lex-isap": {}}, False)
        self.assertEqual(list(self.dir.iterdir()), [])

    def test_gemini_settings(self) -> None:
        target = self.dir / "settings.json"
        target.write_text('{"theme": "x", "mcpServers": {"inny": {"command": "y"}}}', encoding="utf-8")
        setup.merge_gemini_settings(target, {"lex-isap": {"command": "node"}}, True)
        data = json.loads(target.read_text(encoding="utf-8"))
        self.assertEqual((data["theme"], sorted(data["mcpServers"])), ("x", ["inny", "lex-isap"]))
        target.write_text('{\n // komentarz\n "a": 1}', encoding="utf-8")
        with self.assertRaisesRegex(SystemExit, "komentarze"):
            setup.merge_gemini_settings(target, {}, True)

    def test_repository_files_agree_also_on_a_cp1250_console(self) -> None:
        run = subprocess.run([sys.executable, setup.__file__, "--verify", "--rules"], capture_output=True,
                             env={**os.environ, "PYTHONIOENCODING": "cp1250"})
        self.assertEqual(run.returncode, 0, run.stderr)


if __name__ == "__main__":
    unittest.main()
