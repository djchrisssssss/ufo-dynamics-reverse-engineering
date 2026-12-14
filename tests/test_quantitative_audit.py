"""Tests for the 25 follow-up checks, 12 partial ratings and the other 3 calculations."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts import quantitative_audit as audit
from scripts import science
from scripts.validate_science import EDITIONS, check_edition, check_records

ROOT = Path(__file__).resolve().parents[1]
TIMES = {"0.78": 5719, "1.0": 3479, "1.5": 1546, "2.0": 870}


class ArithmeticTests(unittest.TestCase):
    def test_acoustics_density_and_solar_deflection(self):
        sound, air, water = science.air_water()
        self.assertAlmostEqual(sound, 343.111466, places=6)
        self.assertAlmostEqual(air, 1.2049643, places=6)
        self.assertAlmostEqual(water, 998.202)
        self.assertAlmostEqual(science.solar_arcsec(), 1.7511903, places=6)
        self.assertEqual(science.cross_checks()["s02-011 air dynamic pressure (Pa)"], 6000)

    def test_wall_bound_before_and_after_rounding(self):
        wall = science.wall_limit_m()
        self.assertAlmostEqual(wall * 1e33, 1.1845594, places=6)
        self.assertAlmostEqual(science.wall_limit_m(sampling=0.05) / wall, 4)
        mass = science.wall_mass_kg(wall)
        rounded = science.wall_mass_kg(100 * science.PLANCK_LENGTH)
        self.assertAlmostEqual(mass / 1e62, -9.47321936, places=7)
        self.assertAlmostEqual(rounded / 1e62, -6.94295816, places=7)
        self.assertLess(mass, rounded)
        self.assertLess(rounded, -6.2e62)
        self.assertAlmostEqual(abs(mass) * science.C**2 / 1e79, 8.514, places=3)
        for bad in (0, -1, 200):
            with self.assertRaises(ValueError):
                science.wall_mass_kg(bad)
        with self.assertRaises(ValueError):
            science.wall_limit_m(sampling=0)

    def test_historical_cutoff(self):
        cutoff, density, log_ratio = science.cutoff_example()
        self.assertAlmostEqual(cutoff / 1e18, 2.43532346, places=7)
        self.assertAlmostEqual(density / 1e71, 2.22744445, places=7)
        self.assertAlmostEqual(log_ratio, 118.347807, places=6)

    def test_independent_reaction_and_reference_water(self):
        self.assertAlmostEqual(science.dt_release_mev(), 17.58929681, places=7)
        self.assertEqual(round(science.dt_release_mev(), 3), 17.589)
        intermediate = science.cross_checks()
        self.assertAlmostEqual(intermediate["s04-011 reference water (g D per tonne)"], 34.82236, places=5)
        self.assertEqual(science.SOURCE_VALUES["s04-011"], (33, "g/m³"))
        self.assertEqual(science.recomputed_values()["s04-014"], (12.3, "years"))

    def test_wall_stress_and_couplings(self):
        self.assertAlmostEqual(science.outer_wall_gpa(), 62.72577, places=5)
        values = science.recomputed_values()
        self.assertEqual(values["s06-009"], ("25–66", "GPa"))
        self.assertEqual(values["s06-010"][0], "0.1180 ± 0.0009")
        self.assertEqual(values["s06-011"][0], "~7.3e-3")
        stress = science.cross_checks()["s06-002 pre-peak wall and engineering stresses (GPa)"]
        self.assertEqual([round(s, 2) for s in stress], [78.98, 43.12])
        self.assertNotIn("s06-002", values)


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "references/quantitative-audit.json").read_text())
        self.rows = self.data["reviews"]
        self.stats = {s["id"]: s for path in (ROOT / "data/statistics").glob("*.json")
                      for s in json.loads(path.read_text())["statistics"] if not s["withdrawn"]}

    def test_coverage_and_historical_groups(self):
        self.assertEqual(audit.run(ROOT), [])
        prior = {r["id"] for r in self.rows if r["prior_status"] != "recomputed"}
        partial = {r["id"] for r in self.rows if r["prior_support"] == "partial"}
        computed = set(science.recomputed_values())
        reported = set(science.SOURCE_VALUES)
        self.assertEqual((len(prior), len(partial), len(computed)), (25, 12, 29))
        self.assertFalse(prior & partial)
        self.assertFalse(computed & reported)
        self.assertEqual((len(prior & computed), len(prior & reported)), (14, 11))
        self.assertEqual(computed | reported, set(self.stats))
        self.assertTrue(partial <= computed)

    def test_reject_missing_duplicate_and_reassigned_reviews(self):
        for change in (self.rows[:-1], self.rows[:-1] + [self.rows[0]]):
            self.assertTrue(audit.validate(dict(self.data, reviews=change), self.stats))
        self.rows[0]["prior_status"] = "recomputed"
        self.assertTrue(audit.validate(self.data, self.stats))

    def test_reject_sign_exponent_and_support_changes(self):
        row = next(r for r in self.rows if r["id"] == "s03-002")
        original = row["zh"]
        for before, after in (("−4.33", "4.33"), ("10⁻⁷", "10⁷"), ("J/m³", "J/m²")):
            row["zh"] = original.replace(before, after)
            self.assertTrue(audit.validate(self.data, self.stats), before)
        row["zh"] = original
        self.stats[row["id"]]["source_support"] = "supported"
        self.assertTrue(audit.validate(self.data, self.stats))

    def test_reject_incomplete_evidence(self):
        self.rows[0]["additional"] = [{"url": "https://example.org"}]
        self.assertTrue(audit.validate(self.data, self.stats))
        self.rows[0].update(additional=[], url="http://example.org")
        self.assertTrue(audit.validate(self.data, self.stats))

    def test_reject_reported_reclassified_or_recalculated_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dest = root / "data/statistics"
            shutil.copytree(ROOT / "data/statistics", dest)
            file = dest / "s04-energy-stats.json"
            data = json.loads(file.read_text())
            for sid, change in (("s04-010", {"value": 400}), ("s04-011", {"unit": "g/kg"}),
                                ("s04-010", {"calculation_status": "recomputed"}),
                                ("s04-015", {"value": 2e72}), ("s04-016", {"value": "118"})):
                record = next(r for r in data["statistics"] if r["id"] == sid)
                before = record.copy()
                record.update(change)
                file.write_text(json.dumps(data))
                record.update(before)
                errors = []
                check_records(root, TIMES, errors)
                self.assertTrue(any(sid in e for e in errors), (sid, change))

    def test_reject_each_stale_edition(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / "data/statistics", root / "data/statistics")
            for name in (*EDITIONS, "references/quantitative-audit.json"):
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / name, root / name)
            self.assertEqual(audit.run(root, write=True), [])
            for name in audit.OUTPUTS:
                path = root / name
                path.write_text(path.read_text().replace("17.5893", "175.893"))
                self.assertTrue(any(name in e for e in audit.run(root)))
                self.assertEqual(audit.run(root, write=True), [])

    def test_reject_intermediate_rounding_in_manuscripts(self):
        for name in EDITIONS:
            raw = (ROOT / name).read_text()
            for before, after in ((r"-9.5\times10^{62}", r"-6.9\times10^{62}"),
                                  ("1.20496", "12.0496"), ("0.1180", "0.1181")):
                errors = []
                check_edition(name, raw.replace(before, after), TIMES, 5380, errors)
                self.assertTrue(errors, (name, before))


if __name__ == "__main__":
    unittest.main()
