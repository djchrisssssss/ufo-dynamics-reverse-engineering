"""Connect the reviewed equations and independent examples to the three manuscripts.

The symbolic calculations live in section9_{foundations,shell,probes}. The
four-dimensional and ADM evaluations in section9_tensor are independent of
this typesetting check. Textual agreement alone cannot verify a physical claim.
"""
from collections import Counter
from functools import lru_cache
import re

from pathlib import Path

# Equation labels grouped by subsection, including the two conceptual sections.
GROUPS = (
    ("kinematics", "proper-acceleration"),
    ("adm", "alcubierre", "shape"),
    ("einstein", "extrinsic", "constraints", "shift", "rhoE", "boost"),
    (),
    ("dimensionless", "relief"),
    (),
    ("core", "lapse", "effective-source"),
    ("oblate", "oblate-profile", "oblate-ansatz", "centre-lock", "boundary", "hessian",
     "centre-curvature", "centre-tide", "flat-shift", "adm-boundary", "lapse-stress"),
    ("geodesic-deviation", "tidal", "theta", "faraday", "sinusoid", "emi"),
    ("lambda", "clock-comparison", "static-offset", "clock-tide", "gap"),
    ("reject",),
)

# Guard high-consequence signs, contractions and factors even if all editions
# are changed together. Match token sequences, preserving TeX command boundaries.
ANCHORS = {
    "kinematics": (r"u_\mu u^\mu = -c^2",),
    "proper-acceleration": (r"\alpha = \sqrt{a_\mu a^\mu}",),
    "adm": (r"+ 2\gamma_{ij}\beta^j c\,dt\,dx^i",),
    "alcubierre": (r"(dx - v_s(t) f(r_s)\,dt)^2",),
    "shape": (r"\tanh[\sigma(r_s+R)]-\tanh[\sigma(r_s-R)]", r"2\tanh(\sigma R)"),
    "einstein": (r"\frac{8\pi G}{c^4} T_{\mu\nu}",),
    "extrinsic": (r"D_j\beta_i-\partial_0\gamma_{ij}}{2N}",),
    "constraints": (r"-K_{ij}K^{ij}", r"\frac{16\pi G}{c^4}\rho_E",
                    r"D_j K^j{}_i-D_i K_{\mathrm{tr}}", r"\frac{8\pi G}{c^4}j_i"),
    "shift": (r"-\tfrac12", r"\frac{c^4}{16\pi G}"),
    "rhoE": (r"-\frac{c^2 v_s^2}{32\pi G}", r"\frac{y^2+z^2}{r_s^2}"),
    "boost": (r"\frac{-2w j_x+w^2 T(e_x,e_x)}{1-w^2}",),
    "dimensionless": (r"\frac{\alpha R}{c^2}", r"K_{\max} R^4", r"\frac{G|E|}{R c^4}"),
    "relief": (r"\frac{a_{\mathrm{app}}}{\alpha}",),
    "core": (r"x^i-X^i(t)", r"U^i=\dot X^i/c"),
    "effective-source": (r"\sum_a Q_a^\nu", r"\frac{c^4}{8\pi G}"),
    "lapse": (r"c^2 D_i\ln N",),
    "oblate": (r"0<\varepsilon=R_z/R_\perp<1", r"d_z=R_z^{-2}"),
    "oblate-profile": (r"\frac{1+\cosh(2\Sigma)}{\cosh(2\Sigma\chi)+\cosh(2\Sigma)}",),
    "oblate-ansatz": (r"1+(N_0-1)f", r"\delta_{ij}+4h_{ij}f(1-f)"),
    "centre-lock": (r"-c(B^i f+U^i)",),
    "boundary": (r"-\frac{[(U^i+\beta^i)m_i]^2}{N^2}>0",),
    "hessian": (r"-2\mathcal C d_i\delta_{ij}", r"8\mathcal C h_{ij}d_k\delta_{kl}"),
    "centre-curvature": (r"-4\mathcal C(d_i h_{jj}+d_j h_{ii})", r"-4\mathcal C d_k h_{ij}"),
    "centre-tide": (r"\frac{2\mathcal C(1-N_0)}{N_0}d_i\delta_{ij}",),
    "flat-shift": (r"-\frac{|B|^2|\nabla f|^2-(B\cdot\nabla f)^2}{4N^2}",),
    "adm-boundary": (r"\frac{c^4}{16\pi G}", r"\frac{c^3}{8\pi G}", r"K_{ij}-K_{\mathrm{tr}}\gamma_{ij}"),
    "lapse-stress": (r"\frac{\delta_{ij}\nabla^2N-\partial_i\partial_j N}{N}",),
    "geodesic-deviation": (r"-c^2 R^{\hat{i}}{}_{\hat{0}\hat{j}\hat{0}}",),
    "tidal": (r"\le c^2 L_c \sup",),
    "theta": (r"\frac{c^2 L_c}{g_\oplus}",),
    "faraday": (r"-\frac{d\Phi_B}{dt_\ell}",),
    "sinusoid": (r"A B_p\omega\cos\theta\sin(\omega t_\ell)",),
    "emi": (r"\max_{t_\ell\in I}",),
    "lambda": (r"\sqrt{N^2-\gamma_{ij}w_a^i w_a^j}>0",),
    "clock-comparison": (r"\lambda_{\mathrm{ref}}-\lambda_{\mathrm{in}}",),
    "static-offset": (r"\frac{\delta(1-f_r)}{1-\delta f_r}",),
    "clock-tide": (r"\frac{2\mathcal C}{R_z^2}\frac{z_c}{(1-f_r)(1-z_c)}",),
    "gap": (r"\Delta t_{\mathrm{geom}} + \Delta t_{\mathrm{neuro}} + \Delta t_{\mathrm{recon}}",),
    "reject": (r"|y-p|>b_y+b_p",),
}


def tokens(math):
    return tuple(re.findall(r"\\[A-Za-z]+|\\.|[^\s]", math))


def split_sections(raw, tex):
    if tex:
        section = raw.split(r"\label{sec:mathfoundations}", 1)[1].split(r"\appendix", 1)[0]
        parts = section.split(r"\subsection{")[1:]
        appendix = raw.split(r"\label{app:falsification}", 1)[1].split(r"\section{", 1)[0]
    else:
        section = re.split(r"(?m)^## (?:Section 9:|第九節：)", raw, maxsplit=1)[1].split("\n---", 1)[0]
        headings = re.findall(r"(?m)^### 9\.(\d+) ", section)
        if headings != list(map(str, range(1, 11))):
            raise ValueError("section numbering")
        parts = re.split(r"(?m)^### 9\.\d+ ", section)[1:]
        appendix = re.split(r"(?m)^## (?:Appendix|附錄) E", raw, maxsplit=1)[1].split("\n---", 1)[0]
    if len(parts) != 10:
        raise ValueError("subsection count")
    return parts + [appendix]


def extract(part, tex):
    pattern = r"\\begin{equation}(.*?)\\end{equation}" if tex else r"\$\$(.*?)\$\$"
    displays = re.findall(pattern, part, re.S)
    inline = re.findall(r"\$([^$]+?)\$", re.sub(pattern, "", part, flags=re.S))
    label = r"\\label\{eq:s09-([a-zA-Z-]+)\}"
    names = [n for block in displays for n in re.findall(label, block)]
    return names, [tokens(re.sub(label, "", block)) for block in displays], Counter(map(tokens, inline))


@lru_cache(None)
def benchmarks():
    # The post-LaTeX label check uses only the standard library.
    if __package__:
        from . import science, section9_probes, section9_shell, section9_tensor
    else:
        import science, section9_probes, section9_shell, section9_tensor

    centre = section9_tensor.adm(section9_tensor.CENTRE)
    wall = section9_tensor.adm(section9_tensor.WALL)
    f_ref = science.profile(2, 6)
    seconds = section9_probes.clock_offset(100, 1 - 1e-6, f_ref)
    gradient = -science.C**2 * section9_shell.clock_tide(seconds/100, f_ref, 1, 6)
    mantissa, exponent = f"{gradient:.2e}".split("e")
    return {
        8: (f"{centre.energy:.6f}", f"{wall.energy:+.6f}", f"{centre.tide[8]:.6f}",
            f"{centre.null_x:.6f}", r"0.2ct\,\mathbf e_x", "h_*=0.1", "s>2",
            "1706.03732v3#page=2", r"E_{\mathrm{ADM}}=c|P|=0"),
        10: (f"{seconds*1e6:.4f}", f"{mantissa}" + r"\times10^" + str(int(exponent)),
             r"\delta=10^{-6}", r"\chi_r=2", r"\Delta\tau_{\mathrm{ref}}=100"),
    }


def check(texts):
    errors = []
    reference = None
    for path, raw in texts.items():
        tex = path.endswith(".tex")
        try:
            groups = split_sections(raw, tex)
        except (IndexError, ValueError):
            errors.append(f"{path} expected §§9.1–9.10 and Appendix E")
            continue
        current = []
        for i, (part, keys) in enumerate(zip(groups, GROUPS), 1):
            section = f"§9.{i}" if i <= 10 else "Appendix E"
            names, displays, inline = extract(part, tex)
            current.append((displays, inline))
            if len(displays) != len(keys) or (tex and tuple(names) != keys):
                errors.append(f"{path} {section} equation inventory or labels differ")
            for key, block in zip(keys, displays):
                for anchor in ANCHORS.get(key, ()):
                    term = tokens(anchor)
                    if not any(block[j:j+len(term)] == term for j in range(len(block))):
                        errors.append(f"{path} {section} {key} missing reviewed term {anchor}")
            if reference is not None:
                other, other_inline = reference[i-1]
                for key, a, b in zip(keys, displays, other):
                    if a != b:
                        errors.append(f"{path} {section} {key} differs across editions")
                if other_inline != inline:
                    errors.append(f"{path} {section} inline mathematics differs across editions")
            for value in benchmarks().get(i, ()):
                if value not in part.replace(r"\#", "#"):
                    errors.append(f"{path} {section} missing benchmark or hypothesis {value}")
        if reference is None:
            reference = current
    return errors


def report_rows(root, compiled=None):
    """Check the two human-readable audit tables against label order and, in CI, actual numbering."""
    errors = []
    sections = [f"9.{i}" if i <= 10 else "E" for i, keys in enumerate(GROUPS, 1) for _ in keys]
    labels = [key for group in GROUPS for key in group]
    if compiled is not None:
        pairs = re.findall(r"\\newlabel\{eq:s09-([\w-]+)\}\{\{([^{}]+)\}", compiled)
        if [key for key, number in pairs] != labels:
            return ["Compiled Section 9 labels are missing, duplicated or out of order"]
        numbers = [number for key, number in pairs]
    else:
        numbers = [str(i) for i in range(15, 15 + len(labels) - 1)] + ["E1"]
    for lang in ("en", "zh-TW"):
        report = root / "docs" / lang / "verification-report.md"
        rows = re.findall(r"(?m)^\| (9\.\d+|E) \| (\w+) \| [^|\n]+ \|$", report.read_text())
        if rows != list(zip(sections, numbers)):
            errors.append(f"{lang}: check PDF equation numbers in the Section 9 audit table")
    return errors


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Compare the compiled LaTeX labels with both audit tables.")
    parser.add_argument("aux", type=Path, help="main.aux from the final LaTeX pass")
    issues = report_rows(Path(__file__).resolve().parents[1], parser.parse_args().aux.read_text())
    if issues:
        raise SystemExit("\n".join(issues))
    print("Compiled Section 9 and Appendix E equation labels match both audit tables.")
