"""Independent numerical expectations and regressions against the checked-in editions."""
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts import science as model
from scripts.validate_science import (EDITIONS, check_edition, check_metadata, check_records,
                                      check_release)

ROOT = Path(__file__).resolve().parents[1]
ROWS = {"0.78": 5719, "1.0": 3479, "1.5": 1546, "2.0": 870}


class ModelTests(unittest.TestCase):
    def test_leg_acceleration(self):
        self.assertEqual({str(t): round(model.leg_g(t)) for t in model.TIMES}, ROWS)
        self.assertAlmostEqual(model.leg_g(1), 4 * model.leg_g(2))
        self.assertAlmostEqual(model.leg_g(2, model.G0), 1)

    def test_density_mode_converges_away_from_central_substitution(self):
        for n in (128, 512):
            self.assertAlmostEqual(model.mode_g(n), 5383.5, delta=0.05)

    def test_ideal_plate_density_and_scaling(self):
        self.assertAlmostEqual(model.casimir(), -4.33375258, places=8)
        self.assertAlmostEqual(model.casimir(200e-9), model.casimir() / 16)

    def test_reactant_specific_energy_and_target_ratios(self):
        self.assertAlmostEqual(model.dt_specific_energy() / 1e14, 3.3738161857, places=9)
        self.assertEqual(model.target_gains(), [1.54, 1.89, 2.36, 4.13])

    def test_profile_and_spherical_density(self):
        for sigma in (1, 6):
            self.assertAlmostEqual(model.profile(0, sigma), 1)
            self.assertAlmostEqual(model.profile(-0.8, sigma), model.profile(0.8, sigma))
            self.assertAlmostEqual(model.wall_factor(0, 0, 0, sigma), 0)
            self.assertAlmostEqual(model.wall_factor(1, 0, 0, sigma), 0)
            # Estimate the derivative independently of the analytic wall calculation.
            h = 1e-5
            slope = (model.profile(1+h, sigma) - model.profile(1-h, sigma)) / (2*h)
            self.assertAlmostEqual(model.wall_factor(0, 0, 1, sigma), -slope**2, places=6)
            self.assertAlmostEqual(model.wall_factor(0.6, 0.8, 0, sigma),
                                   -0.64 * slope**2, places=6)

    def test_invalid_parameters(self):
        for fn, args in [(model.leg_g, (0,)), (model.leg_g, (1, -1)), (model.mode_g, (0,)),
                         (model.casimir, (0,)), (model.profile, (1, -1)),
                         (model.wall_factor, (0, 0, 0, 0))]:
            with self.subTest(fn=fn), self.assertRaises(ValueError):
                fn(*args)


class ManuscriptTests(unittest.TestCase):
    def assert_rejected(self, rel, old, new, expected):
        raw = (ROOT / rel).read_text()
        self.assertIn(old, raw)
        errors = []
        check_edition(rel, raw.replace(old, new, 1), ROWS, 5380, errors)
        self.assertTrue(any(expected in error for error in errors), errors)

    def test_tenfold_error_in_any_acceleration_table(self):
        for rel in EDITIONS:
            comma = "{,}" if rel.endswith(".tex") else ","
            with self.subTest(edition=rel):
                self.assert_rejected(rel, f"5{comma}719", f"57{comma}190", "leg acceleration")

    def test_sign_unit_and_uncertainty_drift(self):
        en, zh, tex = EDITIONS
        self.assert_rejected(en, "5,370 (+1,430/−820)", "5,370 (+1,430/+820)", "uncertainty")
        self.assert_rejected(zh, "−4.33 J/m³", "−4.33 J/m²", "Casimir")
        self.assert_rejected(tex, r"\rho_E = -\frac", r"\rho_E = \frac", "density and axis")
        self.assert_rejected(en, "3.37 × 10¹⁴ J/kg", "3.37 × 10¹⁴ J/g", "specific energy")

    def test_target_gain_error_in_each_edition(self):
        for rel in EDITIONS:
            with self.subTest(edition=rel):
                sep = "  & " if rel.endswith(".tex") else " | "
                self.assert_rejected(rel, "8.6" + sep + "4.13", "8.6" + sep + "41.3", "NIF shot")

    def test_tenfold_error_in_json_density(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dest = root / "data/statistics"
            shutil.copytree(ROOT / "data/statistics", dest)
            file = dest / "s03-propulsion-stats.json"
            original = file.read_text()
            file.write_text(original.replace('"value": -4.33375258', '"value": -43.3375258'))
            errors = []
            check_records(root, ROWS, errors)
            self.assertTrue(any("s03-002" in error for error in errors), errors)

    def test_author_email_drift(self):
        texts = {rel: (ROOT / rel).read_text() for rel in (*EDITIONS, "README.md")}
        texts["latex/main.tex"] = texts["latex/main.tex"].replace("a@aomilabs.com", "typo@example.org")
        errors = []
        check_metadata(ROOT, texts, errors)
        self.assertTrue(any("latex/main.tex missing author detail" in e for e in errors), errors)


SERIES, VERSION_DOI = "10.5281/zenodo.19138270", "10.5281/zenodo.99999999"
RELEASE = {
    "CITATION.cff": f"""title: "Paper"
message: "Cite the version DOI."
authors:
  - {{family-names: "Lai", given-names: "Kris"}}
  - {{family-names: "Tihoc", given-names: "Andrei"}}
version: "9.9.9"
date-released: "2031-01-02"
doi: "{SERIES}"
identifiers:
  - {{type: doi, value: "{SERIES}"}}
  - {{type: doi, value: "{VERSION_DOI}"}}
preferred-citation:
  type: generic
  title: "Paper"
  authors:
    - {{family-names: "Lai", given-names: "Kris"}}
    - {{family-names: "Tihoc", given-names: "Andrei"}}
  version: "9.9.9"
  date-released: "2031-01-02"
  doi: "{VERSION_DOI}"
""",
    ".zenodo.json": '{"version": "9.9.9", "publication_date": "2031-01-02"}',
    "LICENSE": "Copyright (c) 2031 Kris Lai and Andrei Tihoc\n",
    "CHANGELOG.md": "## [9.9.9] — 2031-01-02\n",
    "paper.md": f"Version v9.9.9, released 2031-01-02. Version DOI {VERSION_DOI}.\n",
}
TIHOC = '  - {family-names: "Tihoc", given-names: "Andrei"}\n'


class ReleaseTests(unittest.TestCase):
    def errors(self, name=None, old="", new="", tag="v9.9.9"):
        files = dict(RELEASE)
        if name:
            self.assertIn(old, files[name])
            files[name] = files[name].replace(old, new)
        with tempfile.TemporaryDirectory() as tmp:
            for rel, raw in files.items():
                (Path(tmp) / rel).write_text(raw)
            errors = []
            check_release(Path(tmp), {"paper.md": files["paper.md"]}, tag, errors)
        return errors

    def test_complete_release_passes(self):
        self.assertEqual(self.errors(), [])

    def test_tag_must_match_the_declared_version(self):
        self.assertTrue(any("Release version" in e for e in self.errors(tag="v9.9.8")))

    def test_incomplete_or_inconsistent_release_is_rejected(self):
        cases = [
            ("CITATION.cff", '\nversion: "9.9.9"', "", "Release version"),
            (".zenodo.json", '"version": "9.9.9", ', "", "Release version"),
            ("CITATION.cff", '\ndate-released: "2031-01-02"', "", "Release date missing"),
            (".zenodo.json", ', "publication_date": "2031-01-02"', "", "Release date differs"),
            ("CITATION.cff", f'  doi: "{VERSION_DOI}"', f'  doi: "{SERIES}"', "Version DOI"),
            ("CITATION.cff", VERSION_DOI, "10.5281/zenodo.19139870", "Version DOI"),
            ("CITATION.cff", f'  - {{type: doi, value: "{VERSION_DOI}"}}\n', "", "Version DOI"),
            ("CITATION.cff", "  " + TIHOC, "", "preferred-citation authors"),
            ("CITATION.cff", TIHOC.strip(), "", "LICENSE copyright holders"),
            ("CHANGELOG.md", "[9.9.9]", "[Unreleased]", "CHANGELOG.md has no"),
            ("CITATION.cff", "Cite the version DOI.", "Unreleased manuscript.", "CFF message"),
            ("paper.md", VERSION_DOI, SERIES, "missing release detail"),
            ("paper.md", "Version v9.9.9", "Working revision", "draft marker"),
        ]
        for name, old, new, expected in cases:
            with self.subTest(file=name, old=old):
                errors = self.errors(name, old, new)
                self.assertTrue(any(expected in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
