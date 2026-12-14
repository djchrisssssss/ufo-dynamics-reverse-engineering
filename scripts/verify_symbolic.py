"""Symbolic and dimensional checks for specified models. No field-equation solver."""
import sympy as sp


def verify():
    chi, x = sp.symbols("chi x", real=True)
    sigma, r, radius = sp.symbols("Sigma r R", positive=True)
    f = (sp.tanh(sigma*(chi+1)) - sp.tanh(sigma*(chi-1))) / (2*sp.tanh(sigma))
    assert sp.simplify(f.subs(chi, -chi) - f) == 0
    assert f.subs(chi, 0) == 1
    assert f.diff(chi).subs(chi, 0) == 0

    # A radial derivative that is nonzero at the origin gives unequal slopes.
    old = (1 - sp.tanh(sigma*(chi-1))) / 2
    for sign in (-1, 1):
        assert f.subs(chi, sign*x/radius).diff(x).subs(x, 0) == 0
        slope = old.subs(chi, sign*x/radius).diff(x).subs(x, 0)
        assert sp.simplify(slope + sign*sigma/(2*radius*sp.cosh(sigma)**2)) == 0

    # §9.8, constant h_ij. q = exp(-2 Sigma chi) <= exp(-2 Sigma r/R).
    # Both f(1-f) and its derivative are O(q). The surface term vanishes.
    q = sp.Symbol("q", positive=True)
    rational = sp.cancel(f.rewrite(sp.exp).expand().subs(sp.exp(2*sigma*chi), 1/q)
                         .subs(sp.exp(-2*sigma*chi), q))
    assert not rational.has(chi)
    perturbation = rational * (1-rational)
    radial = -2*sigma*q*perturbation.diff(q)
    for term in (perturbation, radial):
        assert sp.limit(term/q, q, 0, dir="+").is_finite
    assert sp.limit(r**2*sp.exp(-2*sigma*r/radius), r, sp.oo) == 0

    # SI base dimensions. Check energy densities, acceleration and dimensionless tides.
    M, L, T = sp.symbols("M L T", positive=True)
    speed, grav, hbar = L/T, L**3/(M*T**2), M*L**2/T
    density = M/(L*T**2)
    acceleration = L/T**2
    assert hbar*speed/L**4 == density
    assert speed**4/(grav*L**2) == density
    assert speed**2 * L * L**(-2) / acceleration == 1
    # Kinematic identity for two equal-duration halves, initially and finally at rest.
    a, t, d = sp.symbols("a t d", positive=True)
    assert sp.solve(sp.Eq(2*a*(t/2)**2/2, d), a) == [4*d/t**2]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable symbolic assertions")
    verify()
    print("Profile, asymptotic bound, dimensions and kinematics passed.")
