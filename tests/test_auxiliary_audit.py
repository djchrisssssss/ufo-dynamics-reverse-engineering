"""Regression checks for auxiliary evidence, access limits and quantitative comparisons."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts import auxiliary_audit as audit, science
from scripts.validate_science import EDITIONS, check_edition, validate_science

ROOT = Path(__file__).resolve().parents[1]


class AuxiliaryReviewTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "references/auxiliary-audit.json").read_text())
        self.rows = self.data["reviews"]
        self.sources = json.loads((ROOT / "references/note-map.json").read_text())["auxiliary_sources"]

    def errors(self):
        return "\n".join(audit.validate(self.data, self.sources))

    def test_review_matches_all_editions(self):
        self.assertEqual(audit.run(ROOT), [])

    def test_each_id_exactly_once_and_in_order(self):
        self.rows[1], self.rows[0] = self.rows[0], self.rows[1]
        self.assertIn("once in note-map order", self.errors())
        self.rows[1] = self.rows[0]
        self.assertIn("once in note-map order", self.errors())
        self.rows.pop()
        self.assertIn("once in note-map order", self.errors())

    def test_new_and_unavailable_sources_cannot_confirm_original(self):
        for condition in ("replacement", "none", "metadata"):
            row = next(r for r in self.rows if condition in (r["access"], r["basis"]))
            with self.subTest(slot=row["id"]):
                row["verdict"] = "supports"
                self.assertIn("insufficient evidence", self.errors())
                row["verdict"] = "unresolved"

    def test_change_in_replacement_link(self):
        row = next(r for r in self.rows if r["basis"] == "replacement")
        row["url"] = "https://example.org/different"
        self.assertIn("replacement differs", self.errors())

    def test_translation_locator_and_companion_link_required(self):
        row = next(r for r in self.rows if r.get("additional"))
        row["zh"] = row["en"]
        row["additional"][0]["locator"] = ""
        row["url"] = "citation"
        errors = self.errors()
        for expected in ("missing translation", "invalid source link", "invalid additional"):
            self.assertIn(expected, errors)

    def test_regeneration_and_detached_appendix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for path in (*EDITIONS, "references/auxiliary-audit.json", "references/note-map.json"):
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / path, root / path)
            self.assertEqual(audit.run(root, write=True), [])
            self.assertEqual(audit.run(root), [])
            for path in audit.OUTPUTS:
                (root / path).write_text("stale\n")
            self.assertEqual(len(audit.run(root)), len(audit.OUTPUTS))
            main = root / "latex/main.tex"
            main.write_text(main.read_text().replace(r"\input{auxiliary-audit.tex}", ""))
            self.assertIn("Missing Appendix G in LaTeX", audit.run(root, write=True))


class ComparisonTests(unittest.TestCase):
    def test_inputs_and_rounding(self):
        self.assertEqual(science.energy_comparison(), [
            (1.34e7, 1), (7.2e5, 0.054), (8.2e13, 6.1e6), (3.37e14, 2.5e7),
            (8.7e13, 6.5e6), (7e13, 5.2e6), (9e16, 6.7e9),
        ])
        values = science.auxiliary_values()
        for key, value in (("s02-007", 1650), ("s02-010", 830), ("s02-011", 5),
                           ("s04-012", 4.4e13), ("s06-004", 29000)):
            self.assertEqual(values[key][0], value)

    def test_drift_in_one_ratio_or_cutoff(self):
        for path in EDITIONS:
            with self.subTest(edition=path):
                text = (ROOT / path).read_text().replace("0.054", "0.54").replace("10^{-47}", "10^{-48}")
                errors = []
                check_edition(path, text, {"0.78": 5719, "1.0": 3479, "1.5": 1546, "2.0": 870}, 5380, errors)
                self.assertTrue(any("chemical ratios" in e for e in errors))
                self.assertTrue(any("cutoff example" in e for e in errors))

    def test_csv_disagreement(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for folder in ("data", "docs", "latex", "references"):
                shutil.copytree(ROOT / folder, root / folder)
            for path in ("CITATION.cff", ".zenodo.json", "README.md"):
                shutil.copyfile(ROOT / path, root / path)
            path = root / "data/comparisons/energy-density-comparison.csv"
            path.write_text(path.read_text().replace(",0.054,", ",0.54,"))
            self.assertTrue(any("energy-density-comparison.csv" in e for e in validate_science(root)))


if __name__ == "__main__":
    unittest.main()
