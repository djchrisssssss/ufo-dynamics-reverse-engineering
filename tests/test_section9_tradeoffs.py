"""Checks for the shape trade-offs in Section 9.8."""
import math
import unittest

from scripts.section9_tradeoffs import (control, free_control, negative_energy, sphere_coefficient,
                                        split_cost, thick_cost, thin_axial, thin_cost, thin_transverse)

try:
    from scripts import section9_arrangements as arrangements
except ImportError:
    arrangements = None


class TradeoffTests(unittest.TestCase):
    def test_sphere_limits(self):
        self.assertAlmostEqual(thin_axial(1), 1, delta=1e-9)
        self.assertAlmostEqual(thin_transverse(1), 1, delta=1e-5)
        self.assertAlmostEqual(thick_cost(1), 1, delta=1e-4)
        self.assertAlmostEqual(control(1), 1, delta=1e-12)

    def test_published_wall_constants(self):
        # Bolivar et al. (2026): 1/4 + a/2 + 13 a^2/30 for thin walls and 0.3045 at a = 0.1.
        self.assertAlmostEqual(sphere_coefficient(0.1), 0.3045, places=4)
        self.assertAlmostEqual(sphere_coefficient(0.01), 0.25 + 0.005 + 13e-4/30, delta=1e-5)

    def test_surface_formula_against_elongated_and_flat_limits(self):
        self.assertAlmostEqual(thin_axial(400)*400**(1/3), 9*math.pi/32, delta=2e-3)   # long cigar
        self.assertAlmostEqual(thin_transverse(0.447), thin_transverse(0.447, 4000), delta=1e-4)
        self.assertLess(thin_cost(0.1), thin_cost(0.2))
        self.assertLess(thin_cost(10), thin_cost(5))

    def test_manuscript_table(self):
        for ratio, thin, thick, turn in ((0.2, 0.47, 1.13, 1.12), (0.447, 0.73, 1.01, 1.27),
                                         (2, 0.73, 0.96, 1.01), (5, 0.52, 1.04, 0.66)):
            with self.subTest(ratio=ratio):
                self.assertAlmostEqual(thin_cost(ratio), thin, delta=0.005)
                self.assertAlmostEqual(thick_cost(ratio), thick, delta=0.005)
                self.assertAlmostEqual(control(ratio), turn, delta=0.005)

    def test_cheapest_directions(self):
        self.assertLess(thin_transverse(0.447), thin_axial(0.447))    # disc, edge-on
        self.assertLess(thin_axial(2), thin_transverse(2))            # cigar, lengthwise

    def test_control_maxima(self):
        for best, value in ((1/math.sqrt(5), 1.275), (math.sqrt(2), 1.058)):
            self.assertAlmostEqual(control(best), value, places=3)
            self.assertGreater(control(best), max(control(best*0.98), control(best*1.02)))

    def test_splitting(self):
        self.assertAlmostEqual(split_cost(3, 1e-3), 3**(-1/3), delta=1e-3)
        self.assertAlmostEqual(split_cost(2, 0.5), 0.98, places=2)
        self.assertAlmostEqual(split_cost(7, 0.5), 1.06, delta=0.005)

    def test_energy_scale(self):
        self.assertAlmostEqual(negative_energy(10, 1, 3000)/3.7e37, 1, delta=0.01)

    def test_free_thrust_favours_the_sphere(self):
        self.assertAlmostEqual(free_control(1/math.sqrt(5)), 0.76, delta=0.005)
        for ratio in (0.2, 0.447, 2, 5):
            self.assertLess(free_control(ratio), 1)


@unittest.skipIf(arrangements is None, "scipy and scikit-image are optional")
class ArrangementTests(unittest.TestCase):
    def test_every_connected_set_is_ranked(self):
        # Free polyhex counts. The rest are a ring and the vees off the lattice.
        self.assertEqual([len(arrangements.lattice(n)) for n in (3, 4, 5, 6)], [3, 7, 22, 82])
        self.assertEqual([len(arrangements.candidates(n)) for n in (3, 4, 5, 6)], [11, 8, 31, 82])

    def test_line_of_three_against_exact_zones(self):
        # Axial motion: the integral of rho^2 dA over spheres cut at u = 0.75, divided by 4.
        cap = 1/3 - 0.75 + 0.75**3/3 + 1/3
        exact = 2*math.pi*(4 - 4*cap)/4
        line = arrangements.candidates(3)["line"]*1.5
        cost, control_value, _ = arrangements.merits(line, 0.1, arrangements.SHIFTS[0])
        self.assertAlmostEqual(cost*2*math.pi/3/exact, 1, delta=0.02)
        self.assertAlmostEqual(control_value, 0.291, delta=0.003)
        # Thrust at the centres gives no torque about the line itself.
        centred = arrangements.merits(line, 0.1, arrangements.SHIFTS[0], "centres")[1]
        self.assertAlmostEqual(centred, 0, delta=1e-3)  # rounding of the mesh centroid

    def test_three_bubbles_favour_the_triangle(self):
        # A mesh of 0.10 lines up with the spacing, so the result must rest on the shifts.
        for mesh in (0.10, 0.13):
            names, _, share, low, high = arrangements.rank(3, mesh=mesh, shifts=arrangements.SHIFTS[:3])
            self.assertEqual(names[int(share.argmax())], "triangle")
            self.assertAlmostEqual(share.max(), 0.51, delta=0.03)
            self.assertAlmostEqual(share.sum(), 1)
            self.assertTrue((low <= share+1e-12).all() and (share <= high+1e-12).all())

    def test_wide_vees_gain_when_thrust_acts_at_the_centres(self):
        shares = []
        for thrust in ("volume", "centres"):
            names, _, share, _, _ = arrangements.rank(3, mesh=0.13, thrust=thrust, shifts=arrangements.SHIFTS[:3])
            shares.append(sum(x for x, k in zip(share, names) if k.startswith("vee") and int(k[4:]) >= 100))
        self.assertLess(shares[0], 0.02)
        self.assertGreater(shares[1], 0.25)


if __name__ == "__main__":
    unittest.main()
