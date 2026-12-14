"""Exact checks for Sections 9.1--9.6. No matter model or trajectory fit."""
import sympy as sp


def check_kinematics():
    # -c² is constant. A Lorentz boost to the instantaneous rest frame of u
    # makes u.a=0 equivalent to a^0=0, so a.a is a positive spatial norm.
    tau, c = sp.symbols("tau c", positive=True)
    eta = sp.diag(-1, 1, 1, 1)
    rapidity = sp.Function("rapidity")(tau)
    vel = c * sp.Matrix([sp.cosh(rapidity), sp.sinh(rapidity), 0, 0])
    acc = vel.diff(tau)
    assert sp.simplify(vel.dot(eta * vel)) == -c**2
    assert sp.simplify(vel.dot(eta * acc)) == 0
    assert sp.simplify(acc.dot(eta * acc)) == c**2 * rapidity.diff(tau)**2

    # Arbitrary positive definite spatial metric gamma=L L^T (invertible
    # triangular L). Construct the inverse by factoring the ADM line element.
    lapse = sp.Symbol("N", positive=True)
    shift = sp.Matrix(sp.symbols("bx by bz", real=True))
    p, q, r = sp.symbols("p q r", positive=True)
    k, h, m = sp.symbols("k h m", real=True)
    tri = sp.Matrix([[p, 0, 0], [k, q, 0], [h, m, r]])
    spatial = tri * tri.T
    metric = sp.diag(-lapse**2, spatial)
    metric[0, 0] += shift.dot(spatial * shift)
    metric[1:, 0] = spatial * shift
    metric[0, 1:] = shift.T * spatial
    inverse = sp.diag(-1 / lapse**2, spatial.inv())
    inverse[1:, 0] = shift / lapse**2
    inverse[0, 1:] = shift.T / lapse**2
    inverse[1:, 1:] -= shift * shift.T / lapse**2
    assert sp.factor(metric.det() + lapse**2 * spatial.det()) == 0
    assert (metric * inverse).applyfunc(sp.cancel) == sp.eye(4)
    normal = sp.Matrix([1, *(-shift)]) / lapse
    assert (metric * normal).applyfunc(sp.expand) == sp.Matrix([-lapse, 0, 0, 0])
    assert sp.expand(normal.dot(metric * normal)) == -1
    assert normal[1:, 0] / normal[0] == -shift

    # A change of spatial origin alters the coordinate acceleration even on
    # a fixed timelike curve in flat spacetime. Proper acceleration is fixed.
    t, a0 = sp.symbols("t a0", real=True)
    x = sp.Function("x")(t)
    new_x = x - a0 * t**2 / 2
    assert new_x.diff(t, 2) == x.diff(t, 2) - a0
    assert sp.expand((new_x.diff(t) + a0 * t)**2) == x.diff(t)**2


def check_constraints():
    # x^0=ct. Compute 4D Einstein projections directly for any smooth b(t,x,y,z),
    # independently of the spatial constraints, including time derivatives.
    coords = sp.symbols("x0 x y z", real=True)
    b = sp.Function("b")(*coords)
    g = sp.Matrix([[b**2 - 1, b, 0, 0], [b, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    inv = g.inv()
    indices = range(4)
    derivatives = [g.diff(x) for x in coords]
    connection = {
        (a, i, j): sp.expand(sum(
            inv[a, d] * (derivatives[i][d, j] + derivatives[j][d, i] - derivatives[d][i, j])
            for d in indices) / 2)
        for a in indices for i in indices for j in indices
    }

    def ricci(i, j):
        return sp.expand(sum(
            connection[a, i, j].diff(coords[a]) - connection[a, i, a].diff(coords[j])
            + sum(connection[a, a, d] * connection[d, i, j]
                  - connection[a, j, d] * connection[d, i, a] for d in indices)
            for a in indices))

    tensor = sp.Matrix(4, 4, ricci)
    einstein = tensor - g * (inv * tensor).trace() / 2
    n = sp.Matrix([1, -b, 0, 0])
    projected = einstein * n
    x, y, z = coords[1:]
    shift = sp.Matrix([b, 0, 0])
    grad = shift.jacobian(coords[1:])
    extrinsic = (grad + grad.T) / 2
    trace = extrinsic.trace()
    hamiltonian = trace**2 - (extrinsic * extrinsic).trace()
    momentum = sp.Matrix([
        sum(extrinsic[j, i].diff(u) for j, u in enumerate(coords[1:])) - trace.diff(v)
        for i, v in enumerate(coords[1:])
    ])
    assert sp.expand(2 * n.dot(projected) - hamiltonian) == 0
    assert (momentum + projected[1:, 0]).applyfunc(sp.expand).is_zero_matrix
    assert hamiltonian == -(b.diff(y)**2 + b.diff(z)**2) / 2
    assert momentum[0] == (b.diff(y, 2) + b.diff(z, 2)) / 2
    assert momentum[1] == -b.diff(x, y) / 2
    assert momentum[2] == -b.diff(x, z) / 2

    c, G, r, R, sigma = sp.symbols("c G r R sigma", positive=True)
    v, fp = sp.symbols("v fp", real=True)
    transverse = {b.diff(u): -v * fp * u / (c * r) for u in (y, z)}
    density = hamiltonian.subs(transverse) * c**4 / (16 * sp.pi * G)
    assert sp.factor(density + c**2*v**2*(y**2 + z**2)*fp**2 / (32*sp.pi*G*r**2)) == 0

    f = (sp.tanh(sigma*(r+R)) - sp.tanh(sigma*(r-R))) / (2*sp.tanh(sigma*R))
    assert f.subs(r, 0) == 1 and f.diff(r).subs(r, 0) == 0
    f2 = sp.simplify(f.diff(r, 2).subs(r, 0))
    assert sp.simplify(f2 + 2*sigma**2/sp.cosh(sigma*R)**2) == 0
    centre = {b.diff(u, 2): -v * f2 / c for u in (y, z)}
    assert sp.simplify(momentum[0].subs(centre) + v * f2 / c) == 0
    # The boost through the centre is timelike for |d|<1.
    d, j, stress = sp.symbols("d j stress", real=True)
    boost = sp.Matrix([1, d])/sp.sqrt(1 - d**2)
    assert sp.cancel(boost.dot(sp.diag(-1, 1) * boost)) == -1
    rho = boost.dot(sp.Matrix([[0, -j], [-j, stress]]) * boost)
    assert rho.subs(d, 0) == 0 and rho.diff(d).subs(d, 0) == -2*j


def check_dimensions():
    mass, length, time = sp.symbols("M L T", positive=True)
    c = length / time
    g = length**3 / (mass*time**2)
    energy = mass*c**2
    accel = length/time**2
    rho = energy/length**3
    assert g*rho/c**4 == length**-2
    assert c**4/(g*length**2) == rho
    groups = (c/c, length**-1 * length, accel*length/c**2, length**-4 * length**4,
              g*energy/(length*c**4), accel/accel)
    assert all(group == 1 for group in groups)


def verify():
    check_kinematics()
    check_constraints()
    check_dimensions()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable symbolic assertions")
    verify()
    print("Section 9 kinematics, flat-slice Einstein projections and dimensions passed.")
