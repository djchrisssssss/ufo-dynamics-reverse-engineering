"""Independent local checks for the translating conformal example in §9.8.

Use metres, x^0 = ct, signature (-+++), Λ = 0 and R^a_bcd = ∂c Γ^a_db
− ∂d Γ^a_cb + ... . The 4D calculation differences the original metric
at fixed exterior coordinates. The ADM calculation differentiates in the
stationary translated chart. Both return projections in the normal tetrad,
in m^-2. These tests do not supply matter fields or a stability analysis.
"""
from dataclasses import dataclass
from functools import lru_cache
from itertools import product
import math

import sympy as sp


@dataclass(frozen=True)
class Shell:
    equatorial: float = 2
    polar: float = 1
    sigma: float = 2        # dimensionless Σ
    lapse: float = 0.9      # N0
    h: float = 0.1          # h_ij = h δ_ij
    speed: float = 0.2      # u = dX/d(ct), β^x = -u f

    def __post_init__(self):
        if not all(map(math.isfinite, (self.polar, self.equatorial, self.sigma, self.lapse,
                                       self.h, self.speed))):
            raise ValueError("Use finite shell parameters")
        if not (0 < self.polar <= self.equatorial and self.sigma > 0
                and self.lapse > 0 and self.h > -1):
            raise ValueError("Require ordered positive semiaxes, Σ and N0 positive, h > −1")


CENTRE = (0, 0, 0)
WALL = (1.2, 0, 0.8)       # χ = 1 for the default shell
SPACE = range(3)
SPACETIME = range(4)


@dataclass
class Projections:
    energy: float           # G_nn = 8πG ρ_E / c⁴
    momentum: tuple         # -G_ni = 8πG j_i / c⁴ in the orthonormal frame
    tide: tuple             # R_ninj in that frame
    null_x: float           # G_kk, k = n + e_x with unit spatial leg


def spacetime(point, shell=Shell(), step="1e-9"):
    """Centred second-order stencils with 50 decimal digits before contraction."""
    def number(value):
        return sp.Float(str(value), 50)

    a, b, sharp, n0, h, u = map(number, (shell.equatorial, shell.polar, shell.sigma,
                                         shell.lapse, shell.h, shell.speed))
    origin = tuple(map(number, (0, *point)))
    d = number(step)
    if not math.isfinite(d) or d <= 0:
        raise ValueError("Require positive difference step")

    def metric(*increments):
        coords = list(origin)
        for axis, sign in increments:
            coords[axis] += sign*d
        ct, x, y, z = coords
        chi = sp.sqrt(((x-u*ct)**2 + y**2)/a**2 + (z/b)**2)
        f = (sp.tanh(sharp*(chi+1)) - sp.tanh(sharp*(chi-1))) / (2*sp.tanh(sharp))
        lapse = 1 + (n0-1)*f
        shift = -u*f
        scale = 1 + 4*h*f*(1-f)
        g = sp.diag(-lapse**2 + scale*shift**2, scale, scale, scale)
        g[0, 1] = g[1, 0] = scale*shift
        return g

    g = metric()
    inverse = g.inv()
    dg, ddg = {}, {}
    for i in SPACETIME:
        plus, minus = metric((i, 1)), metric((i, -1))
        dg[i] = (plus-minus)/(2*d)
        ddg[i, i] = (plus-2*g+minus)/d**2
        for j in range(i):
            mixed = sum((s*t*metric((i, s), (j, t)) for s, t in product((-1, 1), repeat=2)),
                        sp.zeros(4))
            ddg[i, j] = ddg[j, i] = mixed/(4*d**2)

    # First-kind Christoffel symbols and all-lower Riemann tensor.
    gamma = {(i, j, k): (dg[j][i, k] + dg[k][i, j] - dg[i][j, k])/2
             for i, j, k in product(SPACETIME, repeat=3)}
    nonzero = [(i, j) for i, j in product(SPACETIME, repeat=2) if inverse[i, j] != 0]

    @lru_cache(None)
    def curvature(i, j, k, l):
        second = ddg[j, k][i, l] + ddg[i, l][j, k] - ddg[j, l][i, k] - ddg[i, k][j, l]
        return second/2 + sum(inverse[p, q] * (gamma[p, i, l]*gamma[q, j, k]
                                              - gamma[p, i, k]*gamma[q, j, l])
                              for p, q in nonzero)

    ricci = sp.Matrix(4, 4, lambda j, l: sum(inverse[i, k]*curvature(i, j, k, l)
                                             for i, k in nonzero))
    einstein = ricci - g*(inverse*ricci).trace()/2
    normal = -inverse[:, 0]/sp.sqrt(-inverse[0, 0])
    scale = g[1, 1]
    energy = (normal.T*einstein*normal)[0]
    momentum = -(normal.T*einstein)[0, 1:]/sp.sqrt(scale)
    tide = sp.Matrix(3, 3, lambda i, j: sum(
        normal[p]*normal[q]*curvature(p, i+1, q, j+1)
        for p, q in product(SPACETIME, repeat=2))/scale)
    k = normal + sp.eye(4)[:, 1]/sp.sqrt(scale)
    null_x = (k.T*einstein*k)[0]
    return Projections(float(energy), tuple(map(float, momentum)), tuple(map(float, tide)),
                       float(null_x))


def adm(point, shell=Shell()):
    """Analytic spatial derivatives in q = (x-u ct, y, z), shift C = u(1-f) e_x."""
    q = sp.Matrix(point)
    radii = sp.diag(shell.equatorial, shell.equatorial, shell.polar)
    shape = radii**-2
    s = float((q.T*shape*q)[0])
    # Equivalent even form of the profile. Differentiate with respect to χ².
    t = sp.Symbol("t", nonnegative=True)
    sharp = shell.sigma
    if s == 0:
        f, slope = 1, -sharp**2 / math.cosh(sharp)**2
        second = 0  # multiplied by (∇s)(∇s)^T = 0 at the centre
    else:
        profile = (sp.cosh(2*sharp)+1)/(sp.cosh(2*sharp)+sp.cosh(2*sharp*sp.sqrt(t)))
        f, slope, second = [float(profile.diff(t, order).subs(t, s)) for order in range(3)]
    ds = 2*shape*q
    df, ddf = slope*ds, 2*slope*shape + second*ds*ds.T
    h, n0, u = shell.h, shell.lapse, shell.speed
    A = 1 + 4*h*f*(1-f)
    dA, ddA = 4*h*(1-2*f)*df, 4*h*((1-2*f)*ddf-2*df*df.T)
    N, dN, ddN = 1+(n0-1)*f, (n0-1)*df, (n0-1)*ddf
    C, dC, ddC = u*(1-f), -u*df, -u*ddf
    eye = sp.eye(3)
    ex = eye[:, 0]

    def stretch(gradient):
        return gradient*ex.T + ex*gradient.T

    # γ = A δ. K = (Lie_C γ)/(2N) in the stationary chart.
    spatial_R = -2*ddA.trace()/A**2 + 1.5*dA.dot(dA)/A**3
    K = (C*dA[0]*eye + A*stretch(dC))/(2*N)
    energy = (spatial_R + (K.trace()**2 - (K*K).trace())/A**2)/2
    dK = [((dC[k]*dA[0] + C*ddA[0, k])*eye + dA[k]*stretch(dC)
           + A*stretch(ddC[:, k]))/(2*N) - K*dN[k]/N for k in SPACE]

    def connection(k, i, j):
        return (eye[k, i]*dA[j] + eye[k, j]*dA[i] - eye[i, j]*dA[k])/(2*A)

    def covariant(k, i, j):
        return dK[k][i, j] - sum(connection(l, k, i)*K[l, j] + connection(l, k, j)*K[i, l]
                                  for l in SPACE)

    momentum = tuple(float(sum(covariant(j, j, i) - covariant(i, j, j) for j in SPACE)
                           / A**1.5) for i in SPACE)
    # Ricci equation for K = -Lie_n γ/2, then convert both spatial legs to unit vectors.
    hessian = ddN - sp.Matrix(3, 3, lambda i, j: sum(connection(k, i, j)*dN[k] for k in SPACE))
    lie_K = C*dK[0] + dC*K[0, :] + K[:, 0]*dC.T
    tide = ((hessian-lie_K)/N + K*K/A)/A
    # Gauss contraction for R_xx. For null k the Einstein trace term drops out.
    spatial_xx = (-(ddA[0, 0] + ddA.trace())/(2*A)
                  + (3*dA[0]**2 + dA.dot(dA))/(4*A**2))
    ricci_xx = (spatial_xx + (K.trace()*K[0, 0] - (K*K)[0, 0])/A)/A - tide[0, 0]
    null_x = tide.trace() - 2*momentum[0] + ricci_xx
    return Projections(float(energy), momentum, tuple(map(float, tide)), float(null_x))


if __name__ == "__main__":
    for position in (CENTRE, WALL):
        print(position, "4D", spacetime(position))
        print(position, "ADM", adm(position))
