"""Independent checks of the conditional diagnostics in §§9.9–9.10 and Appendix E.

Run directly or call verify(). No measured time series or empirical error bounds
enter these examples. All numerical arguments use SI unless explicitly scaled.
"""
import math

import sympy as sp

if __package__:
    from .science import C, profile
else:
    from science import C, profile


def tidal(matrix, separation, c=C):
    """Linear relative acceleration in a parallel orthonormal frame."""
    tensor, xi = sp.Matrix(matrix), sp.Matrix(separation)
    if tensor.shape != (3, 3) or not tensor.is_symmetric() or xi.shape != (3, 1):
        raise ValueError("Expected a symmetric 3 by 3 tidal matrix and a spatial vector")
    return -c**2 * tensor * xi


def emf(area, peak, omega, angle, time):
    """Applied-field emf of a stationary single loop. Angle and phase in radians."""
    return area * peak * omega * math.cos(angle) * math.sin(omega * time)


def clock_rate(lapse, shift, velocity_c, metric):
    """dτ/dt, with dimensionless shift and coordinate velocity divided by c."""
    gamma, beta, velocity = sp.Matrix(metric), sp.Matrix(shift), sp.Matrix(velocity_c)
    if (not math.isfinite(lapse) or lapse <= 0 or gamma.shape != (3, 3)
            or not gamma.is_symmetric() or gamma.is_positive_definite is not True
            or beta.shape != (3, 1) or velocity.shape != (3, 1)):
        raise ValueError("Check the lapse, spatial metric and dimensions of both vectors")
    w = beta + velocity
    rate_squared = float(lapse**2 - (w.T * gamma * w)[0])
    if not math.isfinite(rate_squared) or rate_squared <= 0:
        raise ValueError("A clock requires a timelike path")
    return math.sqrt(rate_squared)


def clock_offset(reference_seconds, n0, f_ref):
    """Static, zero shift. Subtract the central interval from the reference interval."""
    if (not all(map(math.isfinite, (reference_seconds, n0, f_ref)))
            or reference_seconds < 0 or n0 <= 0 or not 0 <= f_ref <= 1):
        raise ValueError("Check the reference duration, central lapse and profile value")
    # Write N_ref this way to avoid subtractive cancellation near f_ref=1.
    n_ref = (1 - f_ref) + n0 * f_ref
    return reference_seconds * (1 - n0) * (1 - f_ref) / n_ref


def reject(predicted, observed, model_width, data_width):
    """Check disjoint closed intervals under deterministic absolute error bounds."""
    if (not all(map(math.isfinite, (predicted, observed, model_width, data_width)))
            or model_width < 0 or data_width < 0):
        raise ValueError("Use finite values with nonnegative error bounds")
    return abs(predicted - observed) > model_width + data_width


def verify():
    # §9.9. In an orthonormal eigenbasis the squared norm gap is a sum
    # of nonnegative terms for |e_i| <= m. Check equality and a blind direction.
    c, m, length, gravity = sp.symbols("c m L g", positive=True)
    e = sp.symbols("e:3", real=True)
    xi = sp.Matrix(sp.symbols("x:3", real=True))
    a = tidal(sp.diag(*e), xi, c)
    gap = c**4 * m**2 * xi.dot(xi) - a.dot(a)
    assert sp.expand(gap - c**4 * sum((m**2 - d**2) * x**2 for d, x in zip(e, xi))) == 0
    tensor = sp.Matrix([[0, -m, 0], [-m, 0, 0], [0, 0, 0]])
    assert tidal(tensor, [length, 0, 0], c) == sp.Matrix([0, c**2 * m * length, 0])
    assert tidal(tensor, [0, 0, length], c) == sp.zeros(3, 1)
    theta = c**2 * length * m / gravity
    assert theta.subs(m, 1/length**2).subs(gravity, c**2/length) == 1

    # Explicitly differentiate the signed flux. The peak ratio assumes
    # a whole cycle, a positive input threshold and negligible self-fields.
    area, peak, omega, threshold = sp.symbols("A B omega threshold", positive=True)
    angle, time = sp.symbols("angle time", real=True)
    flux = area * peak * sp.cos(angle) * sp.cos(omega * time)
    induced = -flux.diff(time)
    assert induced == area * peak * omega * sp.cos(angle) * sp.sin(omega * time)
    assert induced.subs(angle, sp.pi/2) == induced.subs(omega, 0) == 0
    maximum = sp.Abs(induced.subs(time, sp.pi / (2 * omega)))
    assert (maximum / threshold).subs(angle, 0) == area * peak * omega / threshold
    assert math.isclose(emf(2, 3, 4, math.pi, math.pi/8), -24)

    # §9.10. Compute the norm of (1, v/c) directly from the 4-metric.
    n = sp.Symbol("N", positive=True)
    gamma = sp.Matrix([[2, 1, 0], [1, 3, 0], [0, 0, 4]])
    beta, v = (sp.Matrix(sp.symbols(k + ":3", real=True)) for k in ("b", "v"))
    g00 = -n**2 + (beta.T * gamma * beta)[0]
    metric = sp.Matrix([[g00]]).row_join(beta.T * gamma).col_join((gamma * beta).row_join(gamma))
    path = sp.Matrix([1, *v])
    rate2 = -(path.T * metric * path)[0]
    assert sp.expand(rate2 - n**2 + ((v + beta).T * gamma * (v + beta))[0]) == 0
    assert rate2.subs(dict(zip(v, -beta))).expand() == n**2
    assert clock_rate(2, [1, 2, 3], [-1, -2, -3], gamma) == 2
    zero = [0, 0, 0]
    assert math.isclose(clock_rate(1, zero, [0.6, 0, 0], sp.eye(3)), 0.8)

    # Eliminate coordinate time, keeping the finite reference-clock correction.
    ref, delta, f = sp.symbols("T_ref delta f", real=True)
    offset = ref - (1 - delta) * ref / (1 - delta * f)
    assert sp.cancel(offset - ref * delta * (1 - f) / (1 - delta * f)) == 0
    f_ref = profile(2, 6)
    assert math.isclose(f_ref, 6.1442501047e-6, rel_tol=1e-9)
    seconds = clock_offset(100, 1 - 1e-6, f_ref)
    assert round(seconds * 1e6, 4) == 99.9994
    assert clock_offset(100, 1, f_ref) == clock_offset(100, 0.8, 1) == 0
    assert clock_offset(100, 1.2, f_ref) < 0
    # One report cannot separate two unknown residual contributions.
    assert sp.Matrix([[1, 1, 1]]) * sp.Matrix([0, 1, -1]) == sp.zeros(1, 1)

    # Appendix E. A zero reading can reject this example, but broad or
    # just-touching intervals cannot. There is no assumed statistical coverage.
    assert reject(seconds, 0, 1e-6, 1e-6)
    assert not reject(seconds, 0, 1e-6, 1e-4)
    assert not reject(2, 0, 1, 1)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable symbolic assertions")
    verify()
    print("Tides, induction, clock comparisons and interval rejection passed.")
