"""Checks for the several-centre profiles and static ray tracing in §9.8."""
import math
import unittest

from scripts.science import C, GRAV, profile
from scripts.section9_multicentre import (chevron, disc_image_edge, field, index, normal_curvature,
                                          outline_half_widths, trace, triangle)
from scripts.section9_tensor import Shell, adm

THREE = triangle(1.5)
FIVE = chevron(5, 0.9, 100)
BENT = chevron(3, 1.5, 100)
TWO = ((-0.75, 0), (0.75, 0))
FOUR = triangle(2.2) + ((0, 0),)
SEVEN = chevron(7, 0.9, 100)


class MulticentreTests(unittest.TestCase):
    def test_single_centre_matches_profile_and_tensor_code(self):
        shell = Shell(equatorial=1, polar=1, sigma=2, lapse=1, h=0.1, speed=0)
        for p in ((0, 0, 0), (0.6, 0.3, 0.4), (1, 0.2, 0.1)):
            self.assertAlmostEqual(field(p, ((0, 0),), 2)[0], profile(math.hypot(*p), 2), delta=1e-12)
            self.assertAlmostEqual(normal_curvature(p, ((0, 0),), 2, 0.1), adm(p, shell).energy, delta=1e-9)

    def test_derivatives_by_differences(self):
        d = 1e-4
        for p in ((0.3, 0.8, 0.2), (0, 0.1, 0.6)):
            f, grad, lap = field(p, THREE, 2)
            total = 0
            for i in range(3):
                plus, minus = (tuple(c + s*d*(i == j) for j, c in enumerate(p)) for s in (1, -1))
                fp, fm = field(plus, THREE, 2)[0], field(minus, THREE, 2)[0]
                self.assertAlmostEqual(grad[i], (fp-fm)/(2*d), delta=1e-6)
                total += (fp-2*f+fm)/d**2
            self.assertAlmostEqual(lap, total, delta=1e-5)

    def test_every_centre_is_a_scaled_single_bubble(self):
        # f = 1, ∇f = 0 and Hess f = -2 C P_a I. This carries the DEC argument over.
        for centres in (TWO, THREE, FOUR, FIVE, SEVEN, BENT):
            for a in centres:
                p_a = math.prod(1-field((*a, 0), (b,), 6)[0] for b in centres if b != a)
                self.assertGreater(p_a, 0)
                expected = -2*36/math.cosh(6)**2*p_a
                f = lambda *q: field((a[0]+q[0], a[1]+q[1], q[2]), centres, 6)
                value, grad, lap = f(0, 0, 0)
                self.assertAlmostEqual(value, 1, delta=1e-14)
                self.assertLess(max(map(abs, grad)), 1e-12)
                self.assertTrue(math.isclose(lap, 3*expected, rel_tol=1e-6))
                d = 0.002
                for q in ((d, 0, 0), (0, d, 0), (0, 0, d), (d/2**.5, d/2**.5, 0)):
                    second = (f(*q)[0] + f(*(-c for c in q))[0] - 2)/d**2
                    self.assertTrue(math.isclose(second, expected, rel_tol=2e-3))

    def test_outlines_and_density_benchmarks(self):
        towards, away = outline_half_widths(THREE, 6)
        self.assertAlmostEqual(towards, 1.866, places=3)
        self.assertAlmostEqual(away, 1.201, places=3)
        for a in FOUR[:3]:                         # the fourth centre joins the other three
            self.assertGreater(min(field((a[0]*k/20, a[1]*k/20, 0), FOUR, 6)[0] for k in range(21)), 0.5)
        for centres in (TWO, THREE, FIVE, SEVEN, BENT):    # one connected region joins the centres
            for a, b in zip(centres, centres[1:]):
                self.assertGreater(field(((a[0]+b[0])/2, (a[1]+b[1])/2, 0), centres, 6)[0], 0.5)
        x, y = THREE[0]
        lowest = min(normal_curvature((x, y+k/1000, 0), THREE, 6, 0.1) for k in range(700, 1300))
        self.assertAlmostEqual(lowest, -2.93, places=2)
        self.assertAlmostEqual(lowest/100*C**4/(8*math.pi*GRAV)/1e41, -1.4, places=1)

    def test_index_gradient_and_flat_limit(self):
        p, d = (0.4, 0.9, -0.3), 1e-5
        _, slope = index(p, THREE, 6, 1.5, 0.1)
        for i in range(3):
            plus, minus = (tuple(c + s*d*(i == j) for j, c in enumerate(p)) for s in (1, -1))
            numeric = (index(plus, THREE, 6, 1.5, 0.1)[0]**2 - index(minus, THREE, 6, 1.5, 0.1)[0]**2)/(4*d)
            self.assertAlmostEqual(slope[i], numeric, delta=1e-6)
        self.assertEqual(trace(0.7, -0.4, THREE, 6, 1, 0, steps=20), (0.7, -0.4))

    def test_spherical_ray_keeps_impact_parameter(self):
        # Bouguer: with k = 1 at the start, x k_z - z k_x stays equal to the impact parameter.
        for impact in (0.3, 0.6, 0.9):
            x, y, kx, ky = trace(impact, 0.0, ((0, 0),), 6, 1.5, 0, momentum=True)
            n = index((x, y, 0), ((0, 0),), 6, 1.5, 0)[0]
            self.assertAlmostEqual(x*math.sqrt(n*n - kx*kx - ky*ky), impact, delta=1e-6)
            self.assertGreater(abs(x-impact), 1e-3)

    def test_disc_images_and_refinement(self):
        for lapse, h, towards, away in ((1.5, 0, 0.92, 0.77), (0.5, 0, 1.03, 1.19), (0.9, 0.1, 0.96, 1.01)):
            with self.subTest(lapse=lapse):
                edges = [disc_image_edge(s, 0.95, THREE, 6, lapse, h, steps=100) for s in (1, -1)]
                self.assertAlmostEqual(edges[0], towards, places=2)
                self.assertAlmostEqual(edges[1], away, places=2)
        fine = disc_image_edge(-1, 0.95, THREE, 6, 1.5, 0, steps=200)
        self.assertAlmostEqual(fine, disc_image_edge(-1, 0.95, THREE, 6, 1.5, 0, steps=100), delta=1e-6)

    def test_one_bubble_disc_images(self):
        for lapse, radius in ((0.5, 1.00), (1.5, 0.45)):
            edges = [disc_image_edge(s, 0.7, ((0, 0),), 6, lapse, 0, steps=100) for s in (1, -1)]
            self.assertAlmostEqual(edges[0], radius, places=2)
            self.assertAlmostEqual(edges[0], edges[1], delta=1e-9)

    def test_chevron_rejects_even_counts(self):
        for count in (1, 4):
            with self.assertRaises(ValueError):
                chevron(count, 1, 100)


if __name__ == "__main__":
    unittest.main()
