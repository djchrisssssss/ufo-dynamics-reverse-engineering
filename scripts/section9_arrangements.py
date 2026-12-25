"""Rank planar arrangements of three to seven overlapping bubbles for Section 9.8.

Needs scipy and scikit-image (requirements-figures.txt). Usage:
    python scripts/section9_arrangements.py [count] [spacing] [mesh] [volume|centres]
Candidates are every connected set on a triangular lattice, a regular ring and
symmetric vees (odd counts, 60 to 150 degrees). Each has three figures of merit:
inverse thin-wall cost in the cheapest direction, control and volume. Control
follows the single-bubble rule: thrust normal to the plane is spread evenly
through the enclosed volume, with half of its maximum in use. The option "centres"
instead gives every bubble the same maximum thrust, applied at its centre. A share
is the fraction of weights on a 0.02 grid for which a weighted geometric mean ranks
that arrangement first. Shares are averaged over several shifts of the mesh, because
a mesh aligned with the bubble spacing gives unreliable costs.
"""
import math
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from skimage.measure import marching_cubes

SHIFTS = [((k*0.7549) % 1, (k*0.5698) % 1, (k*0.4302) % 1) for k in range(1, 9)]
STEPS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))


def lattice(count):
    def canon(cells):
        forms = []
        for mirror in (0, 1):
            p = [(b, a) if mirror else (a, b) for a, b in cells]
            for _ in range(6):
                p = [(-b, a+b) for a, b in p]
                m = min(p)
                forms.append(tuple(sorted((a-m[0], b-m[1]) for a, b in p)))
        return min(forms)

    found = {((0, 0),)}
    for _ in range(count-1):
        found = {canon(c+((a+d, b+e),)) for c in found for a, b in c for d, e in STEPS if (a+d, b+e) not in c}
    return sorted(found)


def vee(count, opening):
    half, n = math.radians(opening/2), count//2
    return [(abs(k)*math.cos(half), k*math.sin(half)) for k in range(-n, n+1)]


def candidates(count):
    grid = lambda cells: [(a+b/2, b*math.sqrt(3)/2) for a, b in cells]
    turn = lambda n, radius: [(radius*math.cos(2*math.pi*k/n), radius*math.sin(2*math.pi*k/n)) for k in range(n)]
    named = {"line": [(k, 0) for k in range(count)]}
    if count == 3:
        named["triangle"] = turn(3, 1/math.sqrt(3))
    if count == 4:
        named["triangle with centre"] = [(0, 0)] + turn(3, 1)
    if count == 6:
        named["filled triangle"] = grid([(a, b) for a in range(3) for b in range(3-a)])
    if count == 7:
        named["hexagon with centre"] = [(0, 0)] + turn(6, 1)
    if count > 3:
        named["ring"] = turn(count, 0.5/math.sin(math.pi/count))
    if count % 2:
        named.update({f"vee {a}": vee(count, a) for a in range(60, 151, 10)})
    named.update({f"lattice {i}": grid(c) for i, c in enumerate(lattice(count))})
    out, seen = {}, set()
    for name, p in named.items():
        # Pairwise distances alone can coincide for different sets, so keep them per point.
        key = tuple(sorted(tuple(sorted(round(math.dist(a, b), 4) for b in p)) for a in p))
        if key not in seen:
            seen.add(key)
            out[name] = np.array(p)
    return out


def merits(points, mesh, shift, thrust="volume"):
    """Cost relative to a unit sphere (minimum surface integral of q^2 with div q = n.d), control and volume."""
    p = np.c_[points-points.mean(0), np.zeros(len(points))]
    grid = [np.arange(-e-(3+s)*mesh, e+3.5*mesh, mesh) for e, s in zip(np.abs(p).max(0)+1, shift)]
    x = np.stack(np.meshgrid(*grid, indexing="ij"), -1)
    level = np.min([np.sqrt(((x-c)**2).sum(-1)) for c in p], axis=0)-1
    inside = x[level < 0]
    centre = inside.mean(0)
    inside, sources = inside-centre, p-centre
    control = math.inf
    for angle in np.arange(90)*math.pi/90:
        lever = inside[:, 0]*math.cos(angle)+inside[:, 1]*math.sin(angle)
        if thrust == "centres":
            arm = np.sort(sources[:, 0]*math.cos(angle)+sources[:, 1]*math.sin(angle))[::-1]
            use = np.clip(len(arm)/2-np.arange(len(arm)), 0, 1)
            upper = (use*arm).sum()/mesh**3*4*math.pi/3
        else:
            half = len(lever)//2
            upper = np.partition(lever, half)[half:].sum()
        control = min(control, upper/((lever**2).sum()+(inside[:, 2]**2).sum()))
    v, f, _, _ = marching_cubes(level, 0.0, spacing=(mesh,)*3)
    a, b, c = (v[f[:, i]] for i in range(3))
    normal = np.cross(b-a, c-a)/2
    keep = np.linalg.norm(normal, axis=1) > 1e-9
    f, normal, a, b, c = (z[keep] for z in (f, normal, a, b, c))
    area, edges = np.linalg.norm(normal, axis=1), (c-b, a-c, b-a)
    stiffness = sp.csc_matrix((
        np.concatenate([(edges[i]*edges[j]).sum(1)/(4*area) for i in range(3) for j in range(3)]),
        (np.concatenate([f[:, i] for i in range(3) for _ in range(3)]), np.concatenate([f[:, j] for _ in range(3) for j in range(3)]))),
        (len(v), len(v)))
    load = np.zeros((len(v), 3))
    for i in range(3):
        np.add.at(load, f[:, i], normal/3)
    used = np.unique(f)
    stiffness, load = stiffness[used][:, used], load[used]
    tiny = 1e-9*stiffness.diagonal().mean()
    quadratic = load.T @ splu((stiffness+tiny*sp.identity(len(used))).tocsc()).solve(load)
    values = np.linalg.eigvalsh((quadratic+quadratic.T)/2)
    volume = abs((a*np.cross(b, c)).sum()/6)
    return values[0]/(2*math.pi/3), control, volume/(4*math.pi/3)


def shares(merit):
    # A line of point thrusts has no control about its own axis: floor zero so it can lead only at zero weight.
    logs = np.log(np.maximum(merit/merit.max(0), 1e-9))
    out = np.zeros(len(merit))
    weights = [(i/50, j/50, 1-(i+j)/50) for i in range(51) for j in range(51-i)]
    for w in weights:
        score = logs @ np.array(w)
        first = score >= score.max()-1e-9
        out[first] += 1/first.sum()
    return out/len(weights)


def rank(count, spacing=1.5, mesh=0.11, thrust="volume", shifts=SHIFTS):
    named = candidates(count)
    runs = []
    for shift in shifts:
        rows = [merits(p*spacing, mesh, shift, thrust) for p in named.values()]
        runs.append(np.array([(1/cost, control, volume) for cost, control, volume in rows]))
    each = np.array([shares(merit) for merit in runs])
    return list(named), np.mean(runs, axis=0), each.mean(0), each.min(0), each.max(0)


if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    spacing = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
    mesh = float(sys.argv[3]) if len(sys.argv) > 3 else 0.11
    thrust = sys.argv[4] if len(sys.argv) > 4 else "volume"
    if thrust not in ("volume", "centres"):
        sys.exit("thrust must be volume or centres")
    names, merit, share, low, high = rank(count, spacing, mesh, thrust)
    total = lambda test: 100*sum(share[i] for i, k in enumerate(names) if k.startswith("vee") and test(int(k[4:])))
    print(f"{count} bubbles, spacing {spacing}, mesh {mesh}, thrust {thrust}, {len(names)} arrangements")
    print(f"  all vees below 100 degrees {total(lambda a: a < 100):.1f}%, all vees of 100 degrees or more {total(lambda a: a >= 100):.1f}%")
    for i in np.argsort(-share):
        if share[i] > 0.005 or not names[i].startswith(("lattice", "vee")):
            print(f"  {names[i]:22s} share {100*share[i]:3.0f}% ({100*low[i]:.0f}-{100*high[i]:.0f})  cost {1/merit[i, 0]:.3f}  control {merit[i, 1]:.3f}  volume {merit[i, 2]:.3f}")
