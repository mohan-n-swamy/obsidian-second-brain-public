import importlib.util
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("vault_linter", REPO / "bin" / "vault-linter.py")
linter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(linter)


class VaultLinterTests(unittest.TestCase):
    def test_starter_garden_vault_is_100_percent_clean(self):
        rep = linter.lint_vault(REPO / "vaults" / "knowledge-garden")
        self.assertGreaterEqual(rep["files_scanned"], 4)
        self.assertEqual(rep["issue_counts"], {})

    def test_catches_dead_dataview_and_pii_phone_without_echoing_pii(self):
        with tempfile.TemporaryDirectory() as td:
            v = Path(td)
            (v / "bad.md").write_text(
                'Call +91 98765 43210\n```dataview\nTABLE file.name\nFROM "9.missing/folder"\n```\n',
                encoding="utf-8",
            )
            rep = linter.lint_vault(v)
            self.assertIn("dead_dataview_path", rep["issue_counts"])
            self.assertIn("pii_phone_number", rep["issue_counts"])
            self.assertNotIn("98765", str(rep))
