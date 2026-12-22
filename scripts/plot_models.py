"""Generate the shared, language-neutral illustrations from the model scripts."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
import numpy as np

from science import D, T, TIMES, leg_g, profile, wall_factor
from section9_multicentre import chevron, field, normal_curvature, trace, triangle

OUT = Path(__file__).resolve().parents[1] / "latex/figures"
INK, BLUE, ORANGE = "#172e43", "#09679c", "#b9430f"
plt.rcParams.update({
    "font.size": 10, "axes.labelcolor": INK, "text.color": INK, "axes.edgecolor": INK,
    "xtick.color": INK, "ytick.color": INK, "axes.spines.top": False,
    "axes.spines.right": False, "axes.axisbelow": True, "grid.color": "#dce5ea",
    "mathtext.fontset": "stix", "axes.labelsize": 12, "legend.frameon": False,
})


def sheet():
    fig, axes = plt.subplots(1, 2, figsize=(7.25, 2.85), layout="constrained")
    for tag, ax in zip("AB", axes):
        ax.set_title(tag, loc="left", weight="bold")
        ax.grid(axis="y", linewidth=0.6)
    return fig, axes


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=300, metadata={"Software": "scripts/plot_models.py"})
    plt.close(fig)


def kinematics():
    fig, (left, right) = sheet()
    # Downward distance, in km. Each branch has constant acceleration magnitude.
    for t, style, color in zip((T, 2.), ("-", "--"), (BLUE, ORANGE)):
        u = np.linspace(0, 1, 301)
        distance = D * np.where(u <= 0.5, 2*u**2, 1-2*(1-u)**2)
        left.plot(t*u, distance/1000, style, color=color, label=f"{t} s", lw=1.9)
    left.set(xlabel=r"$t$ (s)", ylabel=r"$d$ (km)", ylim=(9, -0.2), yticks=[0, 2, 4, 6, 8])
    left.legend(loc="upper right")
    t = np.linspace(0.70, 2.15, 400)
    right.plot(t, [leg_g(x) for x in t], color=BLUE, lw=1.8)
    for sec in TIMES:
        val = leg_g(sec)
        right.plot(sec, val, "o" if sec == T else "s", color=BLUE if sec == T else ORANGE, ms=4.2)
        right.annotate(f"{val:,.0f}", (sec, val), xytext=(5, 5), textcoords="offset points", fontsize=9)
    right.set(xlabel=r"$T$ (s)", ylabel=r"$|a|/g$", xticks=TIMES, xlim=(0.65, 2.40), ylim=(0, 7500))
    right.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    save(fig, "kinematics")


def shell():
    fig, (left, right) = sheet()
    sigma = 6
    x = np.linspace(-1.6, 1.6, 401)
    z = np.linspace(-1.6, 1.6, 401)
    chi = np.hypot(x[None, :], z[:, None]/0.55)
    shell_values = np.vectorize(profile)(chi, sigma)
    density = np.vectorize(wall_factor)(x[None, :], 0, z[:, None], sigma)
    for ax, values, palette, label, ticks in [
        (left, shell_values, "Blues", r"$f(\chi)$", [0, 0.5, 1]),
        (right, density, "inferno", r"$\rho_E / [c^2 v_s^2 / (32\pi G R^2)]$", [-9, -6, -3, 0]),
    ]:
        ax.grid(False)
        im = ax.imshow(values, extent=(-1.6, 1.6, -1.6, 1.6), origin="lower", cmap=palette)
        ax.set_title(label, loc="center")
        ax.set(xticks=[-1, 0, 1], yticks=[-1, 0, 1])
        fig.colorbar(im, ax=ax, shrink=0.83, ticks=ticks, pad=0.035)
    left.contour(x, z, chi, levels=[1], colors=ORANGE, linewidths=1.1)
    left.set(xlabel=r"$x/R_\perp$", ylabel=r"$z/R_\perp$")
    right.set(xlabel=r"$(x-x_s)/R$", ylabel=r"$z/R$")
    right.axhline(0, lw=0.6, ls="--", color=INK)
    save(fig, "shell")


def polygon_distance(x, y, corners):
    """Signed distance to a closed polygon, negative inside."""
    corners = np.asarray(corners, float)
    best, inside = np.full(x.shape, np.inf), np.zeros(x.shape, bool)
    for (ax, ay), (bx, by) in zip(corners, np.roll(corners, -1, axis=0)):
        ex, ey = bx-ax, by-ay
        s = np.clip(((x-ax)*ex + (y-ay)*ey)/(ex*ex + ey*ey), 0, 1)
        best = np.minimum(best, np.hypot(x-ax-s*ex, y-ay-s*ey))
        if ey:
            inside ^= ((ay > y) != (by > y)) & (x < ax + (y-ay)*ex/ey)
    return np.where(inside, -best, best)


def vee(count, spacing, opening, width):
    """V-shaped craft of half-width `width` along the centres of a chevron."""
    a, b, c = np.asarray(chevron(count, spacing, opening))[[0, count//2, -1]]
    half = np.radians(opening/2)
    left, right = width*np.array([-np.cos(half), np.sin(half)]), width*np.array([np.cos(half), np.sin(half)])
    up = np.array([0, width/np.sin(half)])
    return np.array([a+left, b+up, c+right, c-right, b-up, a-left])


def capsule(half_length, width):
    """Cigar-shaped craft along x with rounded ends."""
    turn = np.linspace(-np.pi/2, np.pi/2, 46)
    end = width*np.c_[np.cos(turn), np.sin(turn)] + [half_length, 0]
    return np.vstack([end, -end])


def disc(radius):
    turn = np.linspace(0, 2*np.pi, 181)[:-1]
    return radius*np.c_[np.cos(turn), np.sin(turn)]


# (centres, assumed craft outline) in units of r: one to seven bubbles, then two contrasts with three.
SHAPES = [
    (((0, 0),), disc(0.7)),
    (((-0.75, 0), (0.75, 0)), capsule(0.9, 0.4)),
    (triangle(1.5), triangle(2.2)),
    (triangle(2.2) + ((0, 0),), triangle(2.8)),
    (chevron(5, 0.9, 100), vee(5, 0.9, 100, 0.35)),
    (chevron(7, 0.9, 100), vee(7, 0.9, 100, 0.35)),
    (triangle(1.5), disc(0.95)),
    (chevron(3, 1.5, 100), vee(3, 1.5, 100, 0.35)),
]
GRID = np.linspace(-3.3, 3.3, 265)


def traced(job):
    x, y = np.meshgrid(GRID, GRID)
    return trace(x, y, job[0], 6, job[1], 0, steps=150, m=np)


def multicentre():
    """Static §9.8 examples: assumed and traced craft outlines for one to seven bubbles, then G_nn."""
    x, y = np.meshgrid(GRID, GRID)
    extent = (GRID[0], GRID[-1])*2
    jobs = list(dict.fromkeys((centres, lapse) for centres, _ in SHAPES for lapse in (0.5, 1.5)))
    with ProcessPoolExecutor(7) as pool:
        images = dict(zip(jobs, pool.map(traced, jobs)))
    fig, axes = plt.subplots(3, 3, figsize=(7.25, 7.3), layout="constrained")
    for tag, ax in zip("ABCDEFGHI", axes.flat):
        ax.set_title(tag, loc="left", weight="bold")
        ax.set(aspect="equal", xticks=[-2, 0, 2], yticks=[-2, 0, 2])
    for ax in axes[-1]:
        ax.set_xlabel(r"$x/r$")
    for ax in axes[:, 0]:
        ax.set_ylabel(r"$y/r$")
    for ax, (centres, craft) in zip(axes.flat, SHAPES):
        f = field((x, y, 0*x), centres, 6, np)[0]
        ax.imshow(f, extent=extent, origin="lower", cmap="Blues", vmax=2.2)
        ax.contour(x, y, f, levels=[0.5], colors=INK, linewidths=0.9)
        ax.plot(*np.vstack([craft, craft[:1]]).T, "--", color=INK, lw=1)
        for lapse, color in ((0.5, BLUE), (1.5, ORANGE)):
            ax.contour(x, y, polygon_distance(*images[centres, lapse], craft), levels=[0],
                       colors=color, linewidths=1.5)
    density = normal_curvature((x, y, 0*x), triangle(1.5), 6, 0.1, np)
    im = axes[2, 2].imshow(density, extent=extent, origin="lower", cmap="RdBu_r", vmin=-6, vmax=6)
    fig.colorbar(im, ax=axes[2, 2], shrink=0.8, ticks=[-6, -3, 0, 3, 6], label=r"$r^2 G_{nn}$")
    save(fig, "multicentre")


if __name__ == "__main__":
    kinematics()
    shell()
    multicentre()
