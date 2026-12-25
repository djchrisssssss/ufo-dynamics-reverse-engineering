"""Shape trade-offs for thin-walled, divergence-free bubbles in Section 9.8.

Cost is the Eulerian negative energy of a flat-slice, unit-lapse shift with a
rigid interior. Control is the largest torque per unit inertia about the weaker
axis perpendicular to a one-directional thrust. The available thrust per unit
volume is uniform and may be used on one side only. Shapes are compared with a sphere of equal volume. The thrust rule
is an assumption, and none of this supplies a matter source.
"""
import math

G_C4 = 6.67430e-11/299792458.0**4


def simpson(f, a, b, n=2000):
    h = (b-a)/n
    return h/3*(f(a) + f(b) + 4*sum(f(a+(2*i+1)*h) for i in range(n//2)) + 2*sum(f(a+2*i*h) for i in range(1, n//2)))


def axes(ratio):
    """Equatorial and polar semiaxes at unit sphere volume. ratio = polar/equatorial."""
    if ratio <= 0:
        raise ValueError("Axis ratio must be positive")
    r = ratio**(-1/3)
    return r, ratio*r


def thin_axial(ratio):
    """Motion along the symmetry axis. Continuity gives |q| = v rho/2, so the cost is the integral of rho^2 dA."""
    r, c = axes(ratio)
    area = simpson(lambda t: 2*math.pi*(r*math.sin(t))**3*math.hypot(r*math.cos(t), c*math.sin(t)), 0, math.pi)
    return area/(8*math.pi/3)


def thin_transverse(ratio, n=2000):
    """Motion across the symmetry axis. Solve div grad(g cos phi) = -n_x on the surface by finite volumes."""
    r, c = axes(ratio)
    d = math.pi/n
    h = lambda t: math.hypot(r*math.cos(t), c*math.sin(t))
    low, diag, up, rhs = [], [], [], []
    for i in range(n):
        t = (i+0.5)*d
        a, b = (r*math.sin(s)/h(s)/d for s in (i*d, (i+1)*d))
        low.append(-a)
        up.append(-b)
        diag.append(a + b + h(t)*d/(r*math.sin(t)))
        rhs.append(r*c*math.sin(t)**2*d)
    source = rhs[:]
    for i in range(1, n):
        w = low[i]/diag[i-1]
        diag[i] -= w*up[i-1]
        rhs[i] -= w*rhs[i-1]
    g = [0.0]*n
    g[-1] = rhs[-1]/diag[-1]
    for i in range(n-2, -1, -1):
        g[i] = (rhs[i]-up[i]*g[i+1])/diag[i]
    return math.pi*sum(a*b for a, b in zip(g, source))/(2*math.pi/3)


def thin_cost(ratio):
    """Cheaper of the two principal directions, relative to the sphere."""
    return min(thin_axial(ratio), thin_transverse(ratio))


def thick_cost(ratio):
    """Unbounded-wall limit. The minimum shear integral is that of Stokes flow (Oberbeck's drag integrals)."""
    r, c = axes(ratio)

    def integral(power):
        def f(u):
            if u >= 1:
                return 0.0
            s = (u/(1-u))**2
            return 2*u/(1-u)**3/((r*r+s)*math.sqrt(c*c+s))/{"0": 1, "r": r*r+s, "c": c*c+s}[power]
        return simpson(f, 0, 1, 4000)

    base = integral("0")
    return min((8/3)/(base + a*a*integral(k)) for a, k in ((r, "r"), (c, "c")))


def control(ratio):
    """Thrust along the polar axis for a disc and across the long axis for a cigar."""
    r, c = axes(ratio)
    if ratio <= 1:
        return 2*r/(r*r+c*c)
    return min(2*c/(r*r+c*c), 1/r)


def free_control(ratio, n=24):
    """As control(), but thrust may point in any direction, so torque is the integral of distance from the axis."""
    r, c = axes(ratio)

    def mean_distance(a, b):                      # semiaxes across the torque axis
        ring = 4*sum(math.hypot(a*math.cos(t), b*math.sin(t)) for t in ((i+0.5)*math.pi/2/n for i in range(n)))/(4*n)
        return 3*math.pi/16*ring

    sphere = mean_distance(1, 1)/2
    return min(mean_distance(a, b)/(a*a+b*b) for a, b in ((r, r), (r, c)))/sphere


def sphere_coefficient(wall):
    """E D^3/(v^2 R^4) in units G = c = 1 for wall = D/R, from the drag of a sphere in a concentric shell."""
    x = 1/(1+wall)
    drag = 4*(1-x**5)/(4-9*x+10*x**3-9*x**5+4*x**6)
    return 3*drag*wall**3/16


def split_cost(count, wall):
    """N separate spheres against one sphere of the same total volume and wall thickness. wall = D/R of the large one."""
    r = count**(-1/3)
    return count*r**4*sphere_coefficient(wall/r)/sphere_coefficient(wall)


def negative_energy(radius, wall, speed):
    """Magnitude in joules."""
    return sphere_coefficient(wall/radius)*radius**4/wall**3*(speed/299792458.0)**2/G_C4


if __name__ == "__main__":
    print("ratio  thin  thick  control  free-direction control   (sphere = 1)")
    for ratio in (0.2, 5**-0.5, 1, 2**0.5, 2, 5):
        print(f"{ratio:.3f}  {thin_cost(ratio):.3f}  {thick_cost(ratio):.3f}  {control(ratio):.3f}  {free_control(ratio):.3f}")
    for wall in (0, 0.1, 0.5):
        print("split, wall", wall, {n: round(split_cost(n, wall) if wall else n**(-1/3), 3) for n in (2, 3, 7)})
    print("sphere coefficient at D/R = 0.1:", round(sphere_coefficient(0.1), 4))
    print(f"10 m, 1 m wall, 3 km/s: {negative_energy(10, 1, 3000):.2e} J")
