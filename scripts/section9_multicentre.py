"""Several-centre extension of §9.8: outlines, normal curvature and static ray tracing.

Lengths are in units of the bubble radius r. The profile is f = 1 - Π(1 - f_a),
where each f_a is the §9.8 taper about one centre in the plane z = 0. The static
examples use γ_ij = A δ_ij with A = 1 + 4 h f(1-f) and N = 1 + (N0-1) f. They
specify no matter source and reproduce no reported event.

Functions accept floats with m=math or numpy arrays with m=numpy.
"""
import math

ROOT3 = math.sqrt(3)


def triangle(side):
    """Vertices of an equilateral triangle centred on the origin."""
    c = side / ROOT3
    return ((0, c), (-side/2, -c/2), (side/2, -c/2))


def chevron(count, spacing, opening):
    """Odd number of centres on two equal arms. Opening angle in degrees, apex up."""
    if count < 3 or count % 2 == 0:
        raise ValueError("Use an odd number of at least three centres")
    half, n = math.radians(opening/2), count//2
    dx, dy = spacing*math.sin(half), spacing*math.cos(half)
    return tuple((k*dx, (n/2 - abs(k))*dy) for k in range(-n, n+1))


def field(point, centres, sigma, m=math):
    """Return f, its gradient and its Laplacian."""
    x, y, z = point
    k = math.cosh(2*sigma)
    g, dg, lap = [], [], []
    for cx, cy in centres:
        q = (x-cx, y-cy, z)
        chi = m.sqrt(q[0]*q[0] + q[1]*q[1] + q[2]*q[2] + 1e-24)
        ch, sh = m.cosh(2*sigma*chi), m.sinh(2*sigma*chi)
        d = ch + k
        first = 2*sigma*(1+k)*sh/(d*d)                    # g' with g = 1 - f_a
        second = 4*sigma**2*(1+k)*(ch*d - 2*sh*sh)/(d*d*d)
        g.append((ch-1)/d)
        dg.append(tuple(first*c/chi for c in q))
        lap.append(second + 2*first/chi)

    def others(*skip):
        out = 1.0
        for i, value in enumerate(g):
            if i not in skip:
                out = out*value
        return out

    n = range(len(g))
    grad = tuple(-sum(dg[a][i]*others(a) for a in n) for i in range(3))
    laplacian = -sum(lap[a]*others(a) for a in n) - sum(
        sum(dg[a][i]*dg[b][i] for i in range(3))*others(a, b) for a in n for b in n if a != b)
    return 1-others(), grad, laplacian


def normal_curvature(point, centres, sigma, h, m=math):
    """G_nn = 8πGρ_E/c⁴ (units r^-2) for the static slice γ = A δ.

    With A = ψ⁴ the scalar curvature is -8 ψ^-5 ∇²ψ and G_nn is half of it.
    """
    f, grad, lap = field(point, centres, sigma, m)
    a = 1 + 4*h*f*(1-f)
    da = 4*h*(1-2*f)
    norm2 = sum(c*c for c in grad)
    lap_a = da*lap - 8*h*norm2
    return -lap_a/a**2 + 0.75*da*da*norm2/a**3


def index(point, centres, sigma, lapse, h, m=math):
    """Optical index n = √A/N of the static metric and the gradient of n²/2."""
    f, grad, _ = field(point, centres, sigma, m)
    a, n = 1 + 4*h*f*(1-f), 1 + (lapse-1)*f
    slope = (4*h*(1-2*f)/n**2 - 2*a*(lapse-1)/n**3)/2
    return m.sqrt(a)/n, tuple(slope*c for c in grad)


def trace(x, y, centres, sigma, lapse, h, start=3.0, steps=300, m=math,
          momentum=False):
    """Trace a null ray from a distant observer below to the craft plane z = 0.

    The observer looks along +z. RK4 for dx/ds = k, dk/ds = ∇(n²/2), k² = n².
    Uses z as the parameter, so a ray that turns back before z = 0 is invalid.
    Later crossings of z = 0 are ignored, so images are primary images only.
    With momentum=True the result is (x, y, k_x, k_y).
    """
    dz = start/steps

    def rate(px, py, z, kx, ky):
        n, force = index((px, py, z), centres, sigma, lapse, h, m)
        kz = m.sqrt(n*n - kx*kx - ky*ky)
        return kx/kz, ky/kz, force[0]/kz, force[1]/kz

    state, z = (x, y, 0*x, 0*y), -start
    for _ in range(steps):
        k1 = rate(state[0], state[1], z, *state[2:])
        s = tuple(a + dz/2*b for a, b in zip(state, k1))
        k2 = rate(s[0], s[1], z+dz/2, *s[2:])
        s = tuple(a + dz/2*b for a, b in zip(state, k2))
        k3 = rate(s[0], s[1], z+dz/2, *s[2:])
        s = tuple(a + dz*b for a, b in zip(state, k3))
        k4 = rate(s[0], s[1], z+dz, *s[2:])
        state = tuple(a + dz/6*(p+2*q+2*r+t) for a, p, q, r, t in zip(state, k1, k2, k3, k4))
        z += dz
    return state if momentum else state[:2]


def disc_image_edge(direction, radius, centres, sigma, lapse, h, steps=150):
    """Image distance of a disc's edge along the symmetry axis x = 0. Direction is ±1."""
    low, high = 0.0, 2*radius
    for _ in range(30):
        middle = (low+high)/2
        if direction*trace(0.0, direction*middle, centres, sigma, lapse, h, steps=steps)[1] < radius:
            low = middle
        else:
            high = middle
    return (low+high)/2


def outline_half_widths(centres, sigma, level=0.5):
    """Distances from the origin to f = level towards the first centre and away from it."""
    out = []
    for sign in (1, -1):
        low, high = 0.0, 5.0
        for _ in range(50):
            middle = (low+high)/2
            low, high = (middle, high) if field((0, sign*middle, 0), centres, sigma)[0] > level else (low, middle)
        out.append((low+high)/2)
    return tuple(out)
