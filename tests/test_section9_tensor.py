"""Independent spacetime and ADM calculations for the restricted §9.8 trial."""
import math
import unittest

from scripts.section9_tensor import CENTRE, WALL, Shell, adm, spacetime


class ShellTensorTests(unittest.TestCase):
    def compare(self, point, shell):
        direct, split = spacetime(point, shell), adm(point, shell)
        self.assertAlmostEqual(direct.energy, split.energy, delta=1e-13)
        self.assertAlmostEqual(direct.null_x, split.null_x, delta=1e-13)
        for a, b in zip(direct.momentum + direct.tide, split.momentum + split.tide):
            self.assertAlmostEqual(a, b, delta=1e-13)
        for i, j in ((0, 1), (0, 2), (1, 2)):
            self.assertAlmostEqual(direct.tide[3*i+j], direct.tide[3*j+i], delta=1e-13)
        return direct

    def test_centre_hessian_energy_momentum_and_tides(self):
        # ∂ii f(0) = -2 Σ² sech²Σ / R_i². These formulae assume a locked centre.
        for h in (0.1, 0, -0.05):
            with self.subTest(h=h):
                s = Shell(h=h)
                fields = self.compare(CENTRE, s)
                factor = -2*s.sigma**2 / math.cosh(s.sigma)**2
                xx, zz = factor/s.equatorial**2, factor/s.polar**2
                self.assertAlmostEqual(fields.energy, 4*h*(2*xx+zz), delta=1e-13)
                self.assertAlmostEqual(fields.momentum[0], -s.speed*(xx+zz)/(2*s.lapse), delta=1e-13)
                self.assertGreater(fields.momentum[0], 0)
                for field, curvature in zip(fields.tide, (xx, 0, 0, 0, xx, 0, 0, 0, zz)):
                    self.assertAlmostEqual(field, (s.lapse-1)*curvature/s.lapse, delta=1e-13)

    def test_sphere_and_prolate_centre_and_falloff_bound(self):
        # §9.8 allows every ε > 0. The centre formula has no ε < 1 assumption.
        for equatorial, polar, energy in ((2, 1, -0.339124), (2, 2, -0.169562), (1, 2, -0.508686)):
            with self.subTest(equatorial=equatorial, polar=polar):
                s = Shell(equatorial=equatorial, polar=polar)
                fields = self.compare(CENTRE, s)
                scale = s.sigma**2 / math.cosh(s.sigma)**2
                self.assertAlmostEqual(fields.energy, -8*scale*s.h*(2/equatorial**2 + 1/polar**2), delta=1e-13)
                self.assertAlmostEqual(fields.energy, energy, places=6)
                self.compare((0.53, 0.61, 0.29), s)
                for q in ((3, 0, 0), (0, 0, 3), (1, -2, 0.5)):
                    chi = math.sqrt((q[0]**2 + q[1]**2)/equatorial**2 + q[2]**2/polar**2)
                    self.assertGreaterEqual(chi + 1e-12, math.hypot(*q)/max(equatorial, polar))

    def test_centre_null_energy_witness(self):
        shell = Shell()
        fields = spacetime(CENTRE, shell)
        # Independent centre formula for n + e_x. A negative result suffices
        # to disprove NEC for this parameter set, regardless of other directions.
        factor = -2*shell.sigma**2 / math.cosh(shell.sigma)**2
        xx, zz = factor/shell.equatorial**2, factor/shell.polar**2
        expected = (2*shell.h*(3*xx+zz)
                    + (shell.lapse-1+shell.speed)*(xx+zz)/shell.lapse)
        self.assertAlmostEqual(fields.null_x, expected, delta=1e-13)
        self.assertAlmostEqual(fields.null_x, -0.276323226092, places=11)
        self.assertLess(fields.null_x, 0)

    def test_off_axis_benchmarks(self):
        fields = self.compare(WALL, Shell())
        self.assertAlmostEqual(fields.energy, 0.500845991376, places=11)
        self.assertAlmostEqual(fields.momentum[2], 0.045590362243, places=11)
        self.assertAlmostEqual(fields.tide[2], -0.03259635168, places=10)
        # Exercise every mixed component away from the reflection planes.
        self.compare((0.53, 0.61, 0.29), Shell(lapse=0.8, h=-0.05, speed=-0.3))

    def test_step_halving_in_second_order_regime(self):
        reference = adm(WALL).energy
        coarse = abs(spacetime(WALL, step="1e-3").energy - reference)
        fine = abs(spacetime(WALL, step="5e-4").energy - reference)
        self.assertGreater(fine, 0)
        self.assertAlmostEqual(coarse/fine, 4, delta=1e-4)

    def test_minkowski_limit(self):
        fields = self.compare(WALL, Shell(lapse=1, h=0, speed=0))
        self.assertEqual(fields.energy, 0)
        self.assertEqual(fields.null_x, 0)
        self.assertEqual(fields.momentum, (0,)*3)
        self.assertEqual(fields.tide, (0,)*9)

    def test_spherical_flat_slice_limit(self):
        shell = Shell(equatorial=1, lapse=1, h=0)
        # G_nn in §9.3 has transverse factor unity at this point, zero on axis.
        sigma = shell.sigma
        derivative = sigma*(1/math.cosh(2*sigma)**2 - 1)/(2*math.tanh(sigma))
        equator = self.compare((0, 1, 0), shell)
        self.assertAlmostEqual(equator.energy, -(shell.speed*derivative)**2/4, delta=1e-13)
        self.assertAlmostEqual(self.compare((1, 0, 0), shell).energy, 0, delta=1e-13)

    def test_degenerate_parameters(self):
        for params in (dict(sigma=0), dict(lapse=0), dict(h=-1), dict(polar=0), dict(equatorial=0),
                       dict(speed=math.inf), dict(sigma=math.nan)):
            with self.subTest(params=params), self.assertRaises(ValueError):
                Shell(**params)
        with self.assertRaises(ValueError):
            spacetime(WALL, step=0)


if __name__ == "__main__":
    unittest.main()
