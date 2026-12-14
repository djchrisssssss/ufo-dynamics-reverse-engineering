"""Generate both shared, language-neutral illustrations with the equations in science.py."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
import numpy as np

from science import D, T, TIMES, leg_g, profile, wall_factor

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


if __name__ == "__main__":
    kinematics()
    shell()
