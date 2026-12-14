"""Identities for §§9.7–10. The rigidity theorem is an external mathematical input.

The test of its application below checks the centre-curvature linear map, not
a proof of the positive mass theorem or the existence of a material source.
"""
import math
from itertools import permutations
import sympy as sp

if __package__:
    from .science import C, profile
else:
    from science import C, profile


def clock_tide(z, f_ref, polar_m, sharpness):
    """Central E_zz in m^-2 given the static reference-minus-centre clock fraction."""
    if not (all(map(math.isfinite, (z, f_ref, polar_m, sharpness))) and z < 1
            and 0 <= f_ref < 1 and polar_m > 0 and sharpness > 0):
        raise ValueError("Require positive clock rates, distinct positions and positive scales")
    # sech² without cosh overflow.
    e = math.exp(-sharpness)
    coefficient = (2*sharpness*e/(1 + e*e))**2
    return 2*coefficient*z / (polar_m**2*(1-f_ref)*(1-z))


def check_motion():
    n, f = sp.symbols("N f", positive=True)
    u = sp.Matrix(sp.symbols("U:3", real=True))
    b = sp.Matrix(sp.symbols("B:3", real=True))
    m = sp.Matrix(sp.symbols("m:3", real=True))
    beta = f*b
    # Use arbitrary symmetric inverse spatial metric. Its SPD property is checked separately.
    a, d, g, p, q, r = sp.symbols("a d g p q r", real=True)
    inv = sp.Matrix([[a, p, q], [p, d, r], [q, r, g]])
    row = -sp.S.One/n**2
    inverse = (sp.Matrix([row]).row_join(beta.T/n**2)
               .col_join((beta/n**2).row_join(inv-beta*beta.T/n**2)))
    covector = sp.Matrix([-m.dot(u), *m])
    norm = covector.dot(inverse*covector)
    assert sp.expand(norm - m.dot(inv*m) + m.dot(u+beta)**2/n**2) == 0
    jac = sp.eye(4)
    jac[1:, 0] = u
    assert jac.T*covector == sp.Matrix([0, *m])
    normal = sp.Matrix([1, *(-beta)])/n
    assert sp.simplify(jac.inv()*normal - sp.Matrix([1, *(-beta-u)])/n) == sp.zeros(4, 1)
    assert (u+beta).subs(f, 1).subs(dict(zip(b, -u))) == sp.zeros(3, 1)
    # Projection of n^μ ∇_μ(-N ∂_ν x^0), using symmetry of the Hessian of x^0
    # and n^μ ∇_ν n_μ = 0. Each spatial component is ∂_i N/N.
    # For arbitrary time and space dependent lapse and shift, evaluate the
    # connection contraction using g^{00}, g^{0i} and n_mu = -N (dx^0)_mu.
    # n^mu n^nu ∂_i g_{mu nu} = -2 ∂_i N / N. Derivatives of the spatial
    # metric and shift cancel on the normal.
    dn = sp.Symbol("dN", real=True)
    db = sp.Matrix(sp.symbols("db:3", real=True))
    dg = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"dg{min(i, j)}{max(i, j)}"))
    spatial = inv  # reuse the arbitrary symmetric entries as covariant components here
    d00 = -2*n*dn + 2*db.dot(spatial*beta) + beta.dot(dg*beta)
    d0i = dg*beta + spatial*db
    derivative = sp.Matrix([[d00]]).row_join(d0i.T).col_join(d0i.row_join(dg))
    assert sp.expand(-normal.dot(derivative*normal)/2 - dn/n) == 0
    x = sp.symbols("x", real=True)
    lapse = sp.Function("N")(x)
    assert sp.diff(sp.log(lapse), x) == sp.diff(lapse, x)/lapse
    # At the boundary a subluminal coordinate speed alone is insufficient.
    assert norm.subs({a: 1, n: sp.Rational(1, 4), f: 1, **dict(zip(m, (1, 0, 0))),
                      **dict(zip(u, (sp.Rational(1, 2), 0, 0))), **dict.fromkeys(b, 0)}) == -3


def check_centre():
    s, n, r = sp.symbols("Sigma N0 chi", positive=True)
    shape = (sp.tanh(s*(r+1))-sp.tanh(s*(r-1)))/(2*sp.tanh(s))
    even = (1+sp.cosh(2*s))/(sp.cosh(2*s*r)+sp.cosh(2*s))
    assert sp.cancel((shape-even).rewrite(sp.exp).expand()) == 0
    A = s**2/sp.cosh(s)**2
    assert sp.simplify(even.diff(r, 2).subs(r, 0) + 2*A) == 0
    assert sp.simplify((4*even*(1-even)).diff(r, 2).subs(r, 0) - 8*A) == 0
    t = sp.symbols("t", real=True)
    assert sp.expand(1-4*t*(1-t) - (2*t-1)**2) == 0
    # For 0 <= f <= 1 and λ > -1 the eigenvalue 1+4f(1-f)λ
    # is a convex combination of 1 and 1+λ. Check the core error factors.
    lam, eta = sp.symbols("lambda eta", real=True)
    weight = 4*t*(1-t)
    assert sp.expand(1+weight*lam - (1-weight+weight*(1+lam))) == 0
    assert sp.factor(4*(1-t) - weight) == 4*(t-1)**2
    assert sp.expand(1+(n-1)*(1-eta) - n - eta*(1-n)) == 0
    # Hessians in the moving chart. No square root or 1/chi at the origin.
    q = sp.Matrix(sp.symbols("q:3", real=True))
    d = sp.symbols("d:3", positive=True)
    zero = dict.fromkeys(q, 0)
    chi2 = q.dot(sp.diag(*d)*q)
    f = 1-A*chi2                       # exact through degree two
    lapse = 1 + (n-1)*f
    speed2 = sp.Symbol("U2", nonnegative=True)
    g00 = -lapse**2 + speed2*(1-f)**2  # omitted shift corrections start at degree six
    tide = -sp.hessian(g00, q).subs(zero)/(2*n**2)
    assert sp.simplify(tide - 2*A*(1-n)*sp.diag(*d)/n) == sp.zeros(3)
    # Riemann at a point with zero first spatial derivatives, evaluated on the
    # quadratic Taylor polynomial of γ. Keep three distinct d_i, including the oblate case.
    a, b, c, xy, xz, yz = unknowns = sp.symbols("hxx hyy hzz hxy hxz hyz")
    h = sp.Matrix([[a, xy, xz], [xy, b, yz], [xz, yz, c]])
    gamma = sp.eye(3)+4*A*chi2*h

    def dd(i, j, k, l):
        return gamma[i, j].diff(q[k], q[l])

    def riemann(i, j, k, l):
        return (dd(i, l, j, k) + dd(j, k, i, l) - dd(i, k, j, l) - dd(j, l, i, k))/2

    planes, mixed = [], []
    for i, j, k in permutations(range(3)):
        if i >= j:
            continue
        plane = riemann(i, j, i, j)
        cross = riemann(i, k, j, k)
        assert sp.expand(plane + 4*A*(d[i]*h[j, j]+d[j]*h[i, i])) == 0
        assert sp.expand(cross + 4*A*d[k]*h[i, j]) == 0
        planes.append(plane)
        mixed.append(cross)
    assert sp.simplify(sum(planes).subs({b: a, c: a}) + 8*A*a*sum(d)) == 0
    # Gauss equation at K=0 if the data embed into Minkowski. Full rank forces h=0.
    matrix = sp.Matrix(planes+mixed).jacobian(unknowns)
    assert sp.factor(matrix.det()**2 - 4*(4*A)**12*sp.prod(d)**4) == 0


def check_remaining_branches():
    b = sp.Matrix(sp.symbols("B:3", real=True))
    grad = sp.Matrix(sp.symbols("grad:3", real=True))
    n = sp.Symbol("N", positive=True)
    k = (b*grad.T+grad*b.T)/(2*n)
    projection = (k.trace()**2 - (k*k).trace())/2
    area = b.cross(grad)
    assert sp.expand(projection + area.dot(area)/(4*n**2)) == 0
    # For shift identically zero and γ=I, the only independent Riemann block
    # is R_ninj = N_,ij / N. Trace reversal gives energy, flux and stresses.
    hessian = sp.diag(*sp.symbols("H:3", real=True))
    electric = hessian/n
    ricci = sp.diag(electric.trace(), -electric)
    eta = sp.diag(-1, 1, 1, 1)
    einstein = ricci - eta*(eta*ricci).trace()/2
    assert einstein[0, :] == sp.zeros(1, 4)
    assert sp.simplify(einstein[1:, 1:] - (sp.eye(3)*hessian.trace()-hessian)/n) == sp.zeros(3)
    # A nonzero principal pressure with zero density and flux fails DEC.
    v = sp.Symbol("v", positive=True)
    flux = -eta*einstein*sp.Matrix([1, v, 0, 0])   # timelike input when 0 < v < 1
    assert sp.simplify(flux.dot(eta*flux) - (v*einstein[1, 1])**2) == 0


def check_clock_tide():
    n, f = sp.symbols("N0 f_ref", positive=True)
    z = 1 - n/(1+(n-1)*f)
    assert sp.cancel(z/((1-f)*(1-z)) - (1-n)/n) == 0
    fr = profile(2, 6)
    delta = 1e-6
    offset = delta*(1-fr)/(1-delta*fr)
    assert round(offset*100*1e6, 4) == 99.9994
    gradient = -C**2*clock_tide(offset, fr, 1, 6)
    assert float(f"{gradient:.3g}") == -1.59e8


def verify():
    check_motion()
    check_centre()
    check_remaining_branches()
    check_clock_tide()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable symbolic assertions")
    verify()
    print("Shell motion, centre curvature, conditional DEC checks and clock–tide relation passed.")
