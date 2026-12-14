"""Exercise source identity, missing evidence and edition drift without network access."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts import source_audit as audit

ROOT = Path(__file__).resolve().parents[1]


class SourceAuditTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "references/source-audit.json").read_text())
        self.rows = self.data["reviews"]
        self.sources = json.loads((ROOT / "references/bibliography.json").read_text())["sources"]
        self.bib = audit.mapping(ROOT, self.sources)

    def errors(self):
        return "\n".join(audit.check_records(self.data, self.sources, self.bib))

    def test_complete_review(self):
        self.assertEqual(audit.run(ROOT), [])

    def test_missing_and_repeated_sources(self):
        self.rows.pop()
        self.assertIn("exactly once", self.errors())
        self.rows.append(self.rows[0])
        self.assertIn("exactly once", self.errors())
        self.assertIn("Duplicate BibTeX", self.errors())

    def test_swapped_keys_keep_count_but_break_identity(self):
        a, b = self.rows[:2]
        a["bibkey"], b["bibkey"] = b["bibkey"], a["bibkey"]
        self.assertEqual(self.errors().count("does not match BibTeX"), 2)

    def test_catalogue_cannot_substantiate_a_claim(self):
        for verdict in ("supports", "partial", "unsupported"):
            self.rows[0].update(access="metadata", verdict=verdict)
            self.assertIn("metadata alone", self.errors())

    def test_missing_or_empty_assessment(self):
        for key in ("en", "zh", "locator", "url", "access", "verdict"):
            with self.subTest(field=key):
                original = self.rows[0].pop(key)
                self.assertIn("Incomplete review", self.errors())
                self.rows[0][key] = ""
                self.assertTrue(self.errors())
                self.rows[0][key] = original

    def test_reject_stale_files_and_detached_appendix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for path in ("references/bibliography.json", "references/note-map.json",
                         "references/source-audit.json", "latex/main.tex", "latex/references.bib",
                         "docs/en/full-text.md", "docs/zh-TW/full-text.md"):
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / path, root / path)
            self.assertEqual(audit.run(root, write=True), [])
            self.assertEqual(audit.run(root), [])
            for path in audit.OUTPUTS:
                with self.subTest(file=path):
                    (root / path).write_text("stale\n")
                    self.assertIn(path + " is stale", "\n".join(audit.run(root)))
                    self.assertEqual(audit.run(root, write=True), [])
            main = root / "latex/main.tex"
            main.write_text(main.read_text().replace(r"\input{source-audit.tex}", ""))
            self.assertIn("Missing source audit appendix in LaTeX", audit.run(root))


if __name__ == "__main__":
    unittest.main()
