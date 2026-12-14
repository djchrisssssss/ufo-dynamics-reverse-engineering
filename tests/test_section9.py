"""Cross-edition regressions and falsification controls for Section 9."""
import math
import unittest
from pathlib import Path

import sympy as sp

from scripts import science, section9_probes as probes, section9_shell as shell
from scripts import section9_tensor as tensor, validate_section9 as audit
from scripts.validate_science import EDITIONS

ROOT = Path(__file__).resolve().parents[1]
ZERO = (0, 0, 0)


class ClockAndTideTests(unittest.TestCase):
    def test_normal_velocity_and_invalid_clocks(self):
        rate = probes.clock_rate
        shift = (0.3, -0.4, 0)
        self.assertAlmostEqual(rate(0.9, shift, (-0.3, 0.4, 0), sp.eye(3)), 0.9)
        self.assertLess(rate(0.9, shift, ZERO, sp.eye(3)), 0.9)
        for n, velocity, metric in ((0, ZERO, sp.eye(3)), (1, ZERO, sp.diag(1, 0, 1)),
                                    (1, (1, 0, 0), sp.eye(3)), (1, (0, 2, 0), sp.eye(3))):
            with self.assertRaises(ValueError):
                rate(n, ZERO, velocity, metric)

    def test_clock_inversion_against_direct_spacetime_tide(self):
        # Vary lapse, shape and reference radius. Keep geometry static.
        for lapse, sharp, radius in ((1-1e-6, 6, 2), (1.1, 2, 1.7), (0.8, 3, 0.7)):
            config = tensor.Shell(lapse=lapse, sigma=sharp, h=0, speed=0)
            ref = science.profile(radius, sharp)
            fraction = probes.clock_offset(100, lapse, ref) / 100
            estimate = shell.clock_tide(fraction, ref, config.polar, sharp)
            direct = tensor.spacetime(tensor.CENTRE, config)
            self.assertTrue(math.isclose(estimate, direct.tide[8], rel_tol=1e-9))
            self.assertAlmostEqual(direct.energy, 0, delta=1e-14)
            self.assertAlmostEqual(direct.null_x, direct.tide[4]+direct.tide[8], delta=1e-14)
        self.assertEqual(shell.clock_tide(0, 0.5, 1, 4), 0)
        for bad in ((1, 0, 1, 4), (0, 1, 1, 4), (0, 0, 0, 4), (0, 0, 1, -1)):
            with self.assertRaises(ValueError):
                shell.clock_tide(*bad)

    def test_reference_correction_and_interval_boundary(self):
        ref = science.profile(2, 6)
        us = probes.clock_offset(100, 1-1e-6, ref) * 1e6
        self.assertAlmostEqual(us, 99.99938558, places=7)
        self.assertLess(us, 100)
        self.assertTrue(probes.reject(us, 0, 1, 1))
        self.assertFalse(probes.reject(us, 0, 1, 100))
        self.assertFalse(probes.reject(20, 18, 1, 1))
        self.assertTrue(probes.reject(20, 17.99, 1, 1))
        for width in (-1, math.inf, math.nan):
            with self.assertRaises(ValueError):
                probes.reject(us, 0, width, 1)

    def test_tidal_bound_has_blind_directions(self):
        matrix = sp.diag(-3, 0, 2)
        self.assertEqual(probes.tidal(matrix, [2, 0, 0], c=1).norm(), 6)
        self.assertEqual(probes.tidal(matrix, [0, 2, 0], c=1).norm(), 0)
        with self.assertRaises(ValueError):
            probes.tidal([[0, 1, 0], [0, 0, 0], [0, 0, 0]], ZERO)

    def test_induction_orientation_and_static_control(self):
        def signal(angle, omega=2):
            return probes.emf(3, 4, omega, angle, math.pi/4)
        self.assertAlmostEqual(signal(0), 24)
        self.assertAlmostEqual(signal(math.pi), -24)
        self.assertAlmostEqual(signal(math.pi/2), 0)
        self.assertEqual(signal(0, 0), 0)


class ManuscriptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.texts = {name: (ROOT / name).read_text() for name in EDITIONS}

    def test_inventory_and_compiled_label_drift(self):
        self.assertEqual(audit.check(self.texts), [])
        labels = [k for group in audit.GROUPS for k in group]
        self.assertEqual(len(labels), 39)
        self.assertEqual(set(labels), set(audit.ANCHORS))
        aux = "\n".join(r"\newlabel{eq:s09-%s}{{%s}{21}}" % (key, "E1" if key == "reject" else i)
                        for i, key in enumerate(labels, 15))
        self.assertEqual(audit.report_rows(ROOT, aux), [])
        self.assertTrue(audit.report_rows(ROOT, aux.replace("{{30}", "{{31}")))
        self.assertTrue(audit.report_rows(ROOT, aux.replace("s09-boost", "s09-shift")))

    def test_every_display_is_compared(self):
        # Perturb one labelled display at a time, including equations without scalar values.
        name = EDITIONS[2]
        for keys in audit.GROUPS:
            for key in keys:
                tag = r"\label{eq:s09-" + key + "}"
                with self.subTest(key=key):
                    raw = self.texts[name].replace(tag, "+1" + tag)
                    errors = audit.check({**self.texts, name: raw})
                    self.assertTrue(any(key in e for e in errors), errors)

    def test_same_error_in_all_editions(self):
        for before, after in ((r"-\partial_0\gamma_{ij}", r"+\partial_0\gamma_{ij}"),
                              (r"-2w j_x", r"+2w j_x"),
                              (r"-4\mathcal C", r"-2\mathcal C"),
                              (r"-c^2 R^{\hat{i}}", r"+c^2 R^{\hat{i}}"),
                              (r"-\frac{d\Phi_B}", r"\frac{d\Phi_B}"),
                              (r"(1-f_r)(1-z_c)", r"(1-f_r)(1+z_c)"),
                              ("|y-p|>", "|y-p|<"),
                              ("-0.276323", "+0.276323"),
                              ("99.9994", "100.0000")):
            with self.subTest(term=before):
                changed = {name: raw.replace(before, after) for name, raw in self.texts.items()}
                self.assertTrue(all(raw != changed[n] for n, raw in self.texts.items()))
                self.assertTrue(audit.check(changed))

    def test_inline_change_or_missing_section(self):
        for name, raw in self.texts.items():
            with self.subTest(name=name):
                changed = raw.replace("$B=-U$", "$B=U$")
                self.assertTrue(any("inline" in e for e in audit.check({**self.texts, name: changed})))
                self.assertTrue(audit.check({**self.texts, name: ""}))


if __name__ == "__main__":
    unittest.main()
