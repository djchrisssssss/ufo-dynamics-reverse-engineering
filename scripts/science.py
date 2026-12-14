"""Small, deterministic calculations for §§2–4, 6, 7.2 and 9. SI unless noted.

Run as python3 scripts/science.py. The reported track inputs are from Knuth,
Powell & Reali (2019), Fig. 3B, not independently measured trajectories.
"""
from __future__ import annotations

import json
import math

G0 = 9.80665                 # standard gravity, m s^-2
C = 299_792_458             # exact, m s^-1
HBAR = 1.054571817e-34      # J s, matching the precision recorded in s03-002
D, SD_D = 8530, 90          # m
T, SD_T = 0.78, 0.08        # s
TIMES = (T, 1.0, 1.5, 2.0)
GAP = 100e-9                # m


def leg_g(seconds: float, metres: float = D) -> float:
    """Magnitude on each half of a rest-to-rest, symmetric descent, in g."""
    if seconds <= 0 or metres < 0:
        raise ValueError("Use positive time and nonnegative distance")
    return 4 * metres / (G0 * seconds**2)


def mode_g(n: int = 512) -> float:
    """Independent normal inputs. Deterministic check of the density peak.

    Condition on D. For A=4D/(g0 T²)>0 each root ±t contributes a Jacobian
    t/(2A). Integrate over D by midpoint quadrature within ±9 standard
    deviations. Constants independent of A cancel in the maximization.
    The interval brackets the peak for these particular inputs only.
    """
    if n <= 0:
        raise ValueError("Quadrature size must be positive")
    grid = []
    for i in range(n):
        z = -9 + (i + 0.5) * 18 / n
        grid.append((math.sqrt(4 * (D + z * SD_D) / G0), math.exp(-z*z/2)))

    def density(a):
        total = 0.0
        for scale, weight in grid:
            t = scale / math.sqrt(a)
            total += weight * t * sum(
                math.exp(-0.5 * ((root - T) / SD_T)**2) for root in (t, -t)
            )
        return total / (2 * a)

    lo, hi = 1000, 15000
    for _ in range(55):
        a, b = (2 * lo + hi) / 3, (lo + 2 * hi) / 3
        if density(a) < density(b):
            lo = a
        else:
            hi = b
    return (lo + hi) / 2


def casimir(gap_m: float = GAP) -> float:
    """Ideal perfectly conducting parallel plates. Relative density in J/m³."""
    if gap_m <= 0:
        raise ValueError("Plate separation must be positive")
    return -math.pi**2 * HBAR * C / (720 * gap_m**4)


# Selected LLNL shots in §4, ordered by date, in MJ (target input, yield).
NIF_SHOTS = ((2.05, 3.15), (2.05, 3.88), (2.20, 5.2), (2.08, 8.6))


def reaction_specific_energy(mev: float, mass_u: float) -> float:
    """Convert MeV per reactant pair or fission to J/kg of the specified mass."""
    return mev * 1.602176634e-13 / (mass_u * 1.66053906892e-27)


def dt_specific_energy() -> float:
    """IAEA Q-value and combined NIST D + T atomic masses."""
    return reaction_specific_energy(17.589, 2.01410177812 + 3.0160492779)


def energy_comparison() -> list[tuple[float, float]]:
    """§4.1 values in display order. Ratios use unrounded inputs."""
    chemical = 241826 / 0.0180153  # H2 + 1/2 O2 to water vapour
    energies = (
        chemical, 200 * 3600,  # 200 Wh per kg of cells
        reaction_specific_energy(200, 235),  # DOE reactor heat
        dt_specific_energy(),
        reaction_specific_energy((3.27 + 4.03) / 2, 2 * 2.01410177812),
        reaction_specific_energy(8.7, 12),
        C**2,
    )
    return [(float(f"{value:.{digits}g}"), float(f"{value / chemical:.2g}"))
            for value, digits in zip(energies, (3, 2, 2, 3, 2, 2, 1))]


def auxiliary_values() -> dict[str, tuple[float, str]]:
    """Conversions or illustrations. References and assumptions are in Appendix G and the statistics."""
    calculated = {
        "s02-007": (round((3000 - 32) * 5 / 9, -1), "degrees_C"),
        "s02-010": (round(998 / 1.20, -1), "dimensionless (ratio)"),
        "s02-011": (round(0.5 * 998 * 100**2 / 1e6), "MPa"),
        "s04-012": (float(f"{33 * 1.335e9 * 1e9 / 1e6:.2g}"), "tonnes"),
        "s06-004": (round(63e9 / 2200 / 1000, -3), "kN·m/kg"),  # assumed wall density
    }
    for sid, (energy, _) in zip((1, None, 2, 3, 4, 5, 6), energy_comparison()):
        if sid is not None:
            calculated[f"s04-{sid:03}"] = (energy, "J/kg")
    return calculated


def target_gains() -> list[float]:
    """Fusion yield / laser energy delivered to target. No facility input in denominator."""
    return [round(output / laser, 2) for laser, output in NIF_SHOTS]


def profile(chi: float, sharpness: float) -> float:
    """Even dimensionless taper used in §9.8."""
    if sharpness <= 0:
        raise ValueError("Sharpness must be positive")
    return (math.tanh(sharpness*(chi+1)) - math.tanh(sharpness*(chi-1))) / (
        2 * math.tanh(sharpness)
    )


def wall_factor(x: float, y: float, z: float, sharpness: float) -> float:
    """Spherical §9.3 example. ρ_E / [c² v_s²/(32πG R²)] for v_s ≠ 0.

    Coordinates are relative to the centre in units of R, motion along x.
    This calculation does not assign a source to the oblate proposal.
    """
    if sharpness <= 0:
        raise ValueError("Sharpness must be positive")
    radius = math.hypot(x, y, z)
    if not radius:
        return 0.0

    def sech2(q):
        e = math.exp(-2 * abs(q))
        return 4 * e / (1 + e)**2

    derivative = sharpness * (
        sech2(sharpness*(radius+1)) - sech2(sharpness*(radius-1))
    ) / (2 * math.tanh(sharpness))
    return -((y**2 + z**2) / radius**2) * derivative**2


if __name__ == "__main__":
    print(json.dumps({
        "time_s_to_leg_g": {str(t): leg_g(t) for t in TIMES},
        "independent_gaussian_mode_g": mode_g(),
        "ideal_100_nm_J_m3": casimir(),
        "s03_003_mass_to_abs_J_at_unit_speed": 6.2e62 * C**2,
        "dt_J_per_kg": dt_specific_energy(),
        "energy_and_ratio": energy_comparison(),
        "auxiliary_examples": auxiliary_values(),
        "nif_target_gains": target_gains(),
        "shell_centre": profile(0, 6),
        "axis_wall_factor": wall_factor(1, 0, 0, 6),
        "equator_wall_factor": wall_factor(0, 1, 0, 6),
    }, indent=2))
