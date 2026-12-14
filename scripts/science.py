"""Small, deterministic calculations for §§2–4, 6, 7.2 and 9. SI unless noted.

Run as python3 scripts/science.py. The reported track inputs are from Knuth,
Powell & Reali (2019), Fig. 3B, not independently measured trajectories.
"""
from __future__ import annotations

import json
import math
from decimal import Decimal

G0 = 9.80665                 # standard gravity, m s^-2
C = 299_792_458             # exact, m s^-1
H = 6.62607015e-34          # exact, J s
HBAR = H / (2 * math.pi)
GRAV = 6.67430e-11          # CODATA 2022, m^3 kg^-1 s^-2
PLANCK_LENGTH = math.sqrt(HBAR * GRAV / C**3)
M_D, M_T = 2.01410177812, 3.0160492779  # atomic masses, u
MEV_J = 1.602176634e-13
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
    return mev * MEV_J / (mass_u * 1.66053906892e-27)


def dt_specific_energy() -> float:
    """IAEA Q-value and combined NIST D + T atomic masses."""
    return reaction_specific_energy(17.589, M_D + M_T)


def energy_comparison() -> list[tuple[float, float]]:
    """§4.1 values in display order. Ratios use unrounded inputs."""
    chemical = 241826 / 0.0180153  # H2 + 1/2 O2 to water vapour
    energies = (
        chemical, 200 * 3600,  # 200 Wh per kg of cells
        reaction_specific_energy(187 + 23 - 10, 235),  # DOE reactor heat
        dt_specific_energy(),
        reaction_specific_energy((3.27 + 4.03) / 2, 2 * M_D),
        reaction_specific_energy(8.7, 12),
        C**2,
    )
    return [(float(f"{value:.{digits}g}"), float(f"{value / chemical:.2g}"))
            for value, digits in zip(energies, (3, 2, 2, 3, 2, 2, 1))]


def wall_limit_m(speed=1.0, sampling=0.1):
    """Pfenning–Ford Eq. (22), speed in units of c. Keep all digits for Eq. (28)."""
    if speed <= 0 or not 0 < sampling < 1:
        raise ValueError("Use positive speed and a short sampling fraction")
    return 0.75 * math.sqrt(3 / math.pi) * speed * PLANCK_LENGTH / sampling**2


def wall_mass_kg(thickness, radius=100, speed=1.0):
    """Eq. (28), piecewise-linear wall. Convert geometric length to signed mass."""
    if not 0 < thickness < 2 * radius or speed <= 0:
        raise ValueError("Check shell radii and speed")
    return -speed**2 * (radius**2 / thickness + thickness / 12) / 12 * C**2 / GRAV


def cutoff_example():
    """Reduced Planck cutoff in GeV, one-term density in GeV^4 and historical log ratio."""
    cutoff = math.sqrt(HBAR * C**5 / (8 * math.pi * GRAV)) / (1000 * MEV_J)
    term = cutoff**4 / (16 * math.pi**2)
    return cutoff, term, math.log10(term / 1e-47)


def dt_release_mev():
    # Neutral D and T minus neutral helium-4 and a free neutron. Two electrons cancel.
    return (M_D + M_T - 4.00260325413 - 1.00866491606) * 931.49410372


def air_water():
    """20 °C, dry ideal air at one atmosphere. Use rounded densities for the examples."""
    gas, temperature, molar_mass = 8.31, 293.15, 0.02897
    sound = math.sqrt(1.40 * gas * temperature / molar_mass)
    air = 101325 * molar_mass / (gas * temperature)
    return sound, air, 0.998202 * 1000


def solar_arcsec():
    # Leading grazing-ray term and IAU nominal solar constants.
    return 4 * 1.3271244e20 / (C**2 * 6.957e8) * (648000 / math.pi)


def outer_wall_gpa():
    # Yu et al., Table 1, #5. nN/nm² = GPa.
    return 1340 / (math.pi * 20 * 0.34)


def pdg_combination():
    # PDG final unweighted combination. Keep the decimal tie at 0.11795 exact.
    mean = (Decimal("0.1184") + Decimal("0.1175")) / 2
    error = (Decimal("0.0008") + Decimal("0.0010")) / 2
    return f"{mean:.4f} ± {error:.4f}"


def auxiliary_values() -> dict[str, tuple[float, str]]:
    """Conversions or illustrations. References and assumptions are in Appendix G and the statistics."""
    _, air, water = air_water()
    air, water = round(air, 2), round(water)
    calculated = {
        "s02-007": (round((3000 - 32) * 5 / 9, -1), "degrees_C"),
        "s02-010": (round(water / air, -1), "dimensionless (ratio)"),
        "s02-011": (round(0.5 * water * 100**2 / 1e6), "MPa"),
        "s04-012": (float(f"{33 * 1.335e9 * 1e9 / 1e6:.2g}"), "tonnes"),
        "s06-004": (round(round(outer_wall_gpa()) * 1e9 / 2200 / 1000, -3), "kN·m/kg"),  # assumed wall density
    }
    for sid, (energy, _) in zip((1, None, 2, 3, 4, 5, 6), energy_comparison()):
        if sid is not None:
            calculated[f"s04-{sid:03}"] = (energy, "J/kg")
    return calculated


def target_gains() -> list[float]:
    """Fusion yield / laser energy delivered to target. No facility input in denominator."""
    return [round(output / laser, 2) for laser, output in NIF_SHOTS]


# Transcribed values. These are controls for drift, never outputs of a fit.
SOURCE_VALUES = {
    "s02-001": (5370, "g (modal model estimate)"),
    "s02-002": (9, "g"),
    "s02-003": (20, "g"),
    "s02-005": (1e-15, "dimensionless (Eötvös ratio)"),
    "s04-010": (330, "MJ (approximate)"),
    "s04-011": (33, "g/m³"),
    "s06-001": ("100–200", "GPa"),
    "s06-002": (80, "GPa"),
    "s06-007": ("~E/10", "relationship to Young's modulus"),
    "s06-008": (4.2, "GPa"),
    "s06-012": ("~1e-23", "seconds"),
}


def recomputed_values():
    """Return each reproducible statistic at the precision and in the units of Appendix H."""
    _, term, places = cutoff_example()
    gains = target_gains()
    # Takakura Supplementary Table 2, central values only, in GPa.
    tubes = (66, 59, 57, 52, 47, 45, 44, 43, 43, 43, 43, 40, 40, 37, 36, 25)
    days = (4499 + 4503 + 4500 + 4499) / 4  # Lucas & Unterweger, Table 4
    return {
        **auxiliary_values(),
        "s02-006": (round(air_water()[0]), "m/s"),
        "s02-009": (round(solar_arcsec(), 2), "arcseconds"),
        "s02-013": ({str(t): round(leg_g(t)) for t in TIMES}, "g"),
        "s03-001": (float(f"{wall_limit_m():.2g}"), "m"),
        "s03-002": (round(casimir(), 8), "J/m^3"),
        "s03-003": (float(f"{wall_mass_kg(wall_limit_m()):.2g}"), "kg"),
        "s04-007": (round(dt_release_mev(), 1), "MeV"),
        "s04-008": (gains[0], "dimensionless (target gain)"),
        "s04-009": (gains[-1], "dimensionless (target gain)"),
        "s04-014": (round(days / 365.25, 1), "years"),
        "s04-015": (float(f"{term:.1g}"), "GeV^4 (natural units)"),
        "s04-016": (f">{math.floor(places)}", "decimal places"),
        "s06-003": (50 / 0.05 / 1000, "TPa"),
        "s06-005": (round(42 / 0.335, -1), "GPa"),
        "s06-006": (round(340 / 0.335 / 1000, 1), "TPa"),
        "s06-009": (f"{min(tubes)}–{max(tubes)}", "GPa"),
        "s06-010": (pdg_combination(), "dimensionless"),
        "s06-011": (f"~{1000 / 137.035999177:.2g}e-3", "dimensionless (α ≈ 1/137)"),
    }


def cross_checks():
    """Independent comparisons and intermediate results, distinct from source values."""
    ratio = 155.76e-6
    return {
        "s02-001 independent Gaussian mode (g)": mode_g(),
        "s02-006 sound (m/s), s02-010 air and water (kg/m³)": air_water(),
        "s02-009 solar deflection (arcsec)": solar_arcsec(),
        "s02-011 air dynamic pressure (Pa)": round(air_water()[1], 2) * 100**2 / 2,
        "s03-001 thickness in Planck lengths": wall_limit_m() / PLANCK_LENGTH,
        "s03-003 mass at Eq. (22) limit (kg)": wall_mass_kg(wall_limit_m()),
        "s03-003 mass using Eq. (23) (kg)": wall_mass_kg(100 * PLANCK_LENGTH),
        "s03-003 printed Eq. (29) in kg": -6.2e65 / 1000,
        "s04-007 atomic mass difference (MeV)": dt_release_mev(),
        "s04-009 gain uncertainty at fixed laser energy": 0.45 / 2.08,
        "s04-011 reference water (g D per tonne)": 1e6 / 18.0153 * 2 * ratio / (1 + ratio) * M_D,
        "s04-015/016 cutoff (GeV), term (GeV⁴), decimal places": cutoff_example(),
        "s06-001 stress / reference modulus": (100 / 1000, 200 / 1000),
        "s06-002 pre-peak wall and engineering stresses (GPa)": (1247.9 / 15.8005, 1247.9 * 0.9069 / 26.2480),
        "s06-004 outer wall (GPa)": outer_wall_gpa(),
        "s06-007 example E/10 (GPa)": 1000 / 10,
        "s06-008 relative uncertainty (%)": 100 * 0.15 / 4.2,
        "s06-012 light travel distance (fm)": C * 1e-23 * 1e15,
    }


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
        "s03_003_mass_to_abs_J_at_unit_speed": abs(wall_mass_kg(wall_limit_m())) * C**2,
        "dt_J_per_kg": dt_specific_energy(),
        "energy_and_ratio": energy_comparison(),
        "auxiliary_examples": auxiliary_values(),
        "nif_target_gains": target_gains(),
        "recomputed": recomputed_values(),
        "source_checked": SOURCE_VALUES,
        "intermediate_and_scale_checks": cross_checks(),
        "shell_centre": profile(0, 6),
        "axis_wall_factor": wall_factor(1, 0, 0, 6),
        "equator_wall_factor": wall_factor(0, 1, 0, 6),
    }, indent=2))
