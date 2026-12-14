"""Build or check Appendix H from the live statistics and the bilingual audit.

Keep the English derivation in verification_note. The companion file supplies
the translation, source locations and the status before this review.
"""
import argparse
import json
import re
from collections import Counter

if __package__:
    from .auxiliary_audit import check_link
    from .source_audit import REPO, ROOT, tex_escape
else:
    from auxiliary_audit import check_link
    from source_audit import REPO, ROOT, tex_escape

OUTPUTS = ("docs/en/quantitative-audit.md", "docs/zh-TW/quantitative-audit.md",
           "latex/quantitative-audit.tex")
BASE = "bf93f406b6d8cbd5f01c1e607a5a179de2059081"
# Freeze the pre-review groups even in a shallow checkout with no history.
PARTIAL = {"s02-010", "s02-011", "s02-013", "s03-002", "s04-012", "s06-004",
           *(f"s04-{n:03}" for n in range(1, 7))}
OTHER_RECOMPUTED = {"s02-007", "s04-008", "s04-009"}
PREVIOUS_NA = {"s02-002", "s02-003", "s02-006"}
METHODS = {"recomputed": ("Recomputed", "已重算"), "source_checked": ("Source only", "僅核對原文")}
SUPPORT = {"supported": ("Supported", "支持"), "partial": ("Partial support", "部分支持")}


def numbers(text):
    # Include signs, exponents and subscripts. Grouping commas are typographic.
    text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", text)
    return Counter(re.findall(r"−?[0-9]+(?:\.[0-9]+)?[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]*|[⁰¹²³⁴⁵⁶⁷⁸⁹⁻₀₂]+", text))


def validate(audit, stats):
    errors = []
    if audit.get("reviewed_commit") != BASE or audit.get("reviewed_on") != "2026-12-14":
        errors.append("Quantitative review baseline changed")
    rows = audit.get("reviews")
    if (not isinstance(rows, list) or any(not isinstance(r, dict) for r in rows)
            or len(rows) != 40 or [r.get("id") for r in rows] != sorted(stats)):
        return errors + ["Review each active statistic exactly once in ID order"]
    for r in rows:
        sid = r["id"]
        stat = stats[sid]
        previous = ("recomputed" if sid in PARTIAL | OTHER_RECOMPUTED else
                    "not_applicable" if sid in PREVIOUS_NA else "not_checked")
        support = "partial" if sid in PARTIAL else "supported"
        if r.get("prior_status") != previous or r.get("prior_support") != support:
            errors.append(f"{sid} incorrect historical group")
        if stat.get("source_support") != support or stat.get("calculation_status") not in METHODS:
            errors.append(f"{sid} unexpected support or method, review the evidence")
        extra = r.get("additional", [])
        if not check_link(r) or not isinstance(extra, list) or not all(map(check_link, extra)):
            errors.append(f"{sid} invalid evidence or locator")
        en = stat.get("verification_note", "")
        if (not all(isinstance(r.get(k), str) and r[k].strip() for k in ("topic_en", "topic_zh", "zh"))
                or not re.search("[A-Za-z]", en) or not re.search("[一-鿿]", r["zh"])):
            errors.append(f"{sid} missing bilingual derivation")
        elif not numbers(en) or numbers(en) != numbers(r["zh"]):
            errors.append(f"{sid} numerical disagreement between explanations")
    return errors


def introduction(rows, stats, lang):
    pending = [r["id"] for r in rows if r["prior_status"] != "recomputed"]
    done = {key for key, s in stats.items() if s["calculation_status"] == "recomputed"}
    new = len(done.intersection(pending))
    partial = len(PARTIAL)
    n, total = len(pending), len(stats)
    if lang:
        return [
            f"前一版有 {n} 筆尚未重算，這次用公開輸入重算 {new} 筆，另 {n-new} 筆只能核對原文。"
            f"加上原先重算的 {total-n} 筆，目前 {total} 筆現役紀錄中有 {len(done)} 筆可重算、{total-len(done)} 筆核對原文。撤回的 5 筆不列入。",
            f"「部分支持」的 {partial} 筆都在先前重算的組別內。原文提供部分輸入，本文另行指定條件或外推。"
            "「已重算」表示能依所列步驟重現數字，無法據此確認事件或重做實驗。「僅核對原文」保留原始報值，另做的量級檢查不算重算。",
        ]
    return [
        f"Of {n} records without a prior calculation, we could calculate {new} from public inputs and check "
        f"{n-new} only against sources. Including the earlier {total-n} calculations, the {total} active "
        f"records comprise {len(done)} recalculations and {total-len(done)} source checks only. Five withdrawals are excluded.",
        f"All {partial} partial ratings belong to the earlier calculations. The sources supply inputs and we "
        "add assumptions or extrapolate. Recomputing a number cannot confirm an event or replicate an experiment. "
        "Source-only entries retain the published value even when a separate scale check is possible.",
    ]


def result(stat, lang):
    """Display the stored result separately from the more precise working values."""
    value, unit = stat["value"], stat["unit"]
    if isinstance(value, dict):
        return ("g by duration", "各時長的加速度（g）")[lang]
    units = {
        "g (modal model estimate)": "g", "dimensionless (Eötvös ratio)": "",
        "degrees_C": "°C", "arcseconds": "″", "dimensionless (ratio)": "",
        "J/m^3": "J/m³", "dimensionless (target gain)": "", "MJ (approximate)": "MJ",
        "tonnes": ("tonnes", "公噸")[lang], "years": ("years", "年")[lang],
        "GeV^4 (natural units)": "GeV⁴", "decimal places": ("decimal places", "位十進位數")[lang],
        "relationship to Young's modulus": "", "dimensionless": "",
        "dimensionless (α ≈ 1/137)": "", "seconds": "s",
    }
    if isinstance(value, float) and (abs(value) >= 1e6 or abs(value) < 1e-3):
        digits = 1 if stat["id"] == "s04-005" else 7
        mantissa, power = f"{value:.{digits}e}".split("e")
        if digits > 1:
            mantissa = mantissa.rstrip("0").rstrip(".")
        exponent = str(int(power)).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
        value = mantissa + " × 10" + exponent
    value = str(value).replace("~", "≈ ").replace("e-3", " × 10⁻³").replace("1e-23", "10⁻²³")
    return (value.replace("-", "−") + " " + units.get(unit, unit)).strip()


def guide(audit, stats, lang):
    rows = audit["reviews"]
    other = ("繁體中文", "zh-TW") if not lang else ("English", "en")
    link = f"[{BASE[:7]}]({REPO}/tree/{BASE}/data/statistics)"
    lines = [("# Appendix H. Quantitative checks", "# 附錄 H　定量資料驗算")[lang],
             f"[{('Manuscript', '正文')[lang]}](full-text.md) · [{other[0]}](../{other[1]}/quantitative-audit.md)"
             f" · {('Draft', '受審稿')[lang]} {link} · {audit['reviewed_on']}",
             *introduction(rows, stats, lang),
             ("Run [the calculations](../../scripts/science.py) with Python 3. The [statistics](../../data/statistics) "
              "record values and units at display precision.",
              "以 Python 3 執行[驗算程式](../../scripts/science.py)，可對照[統計紀錄](../../data/statistics)中的取整值與單位。")[lang]]
    for r in rows:
        sid = r["id"]
        stat = stats[sid]
        topic = r["topic_zh" if lang else "topic_en"]
        method, support = METHODS[stat["calculation_status"]][lang], SUPPORT[stat["source_support"]][lang]
        lines.extend([f"### {sid} · {topic}", f"**{result(stat, lang)}** · {method} · {support}",
                      r["zh"] if lang else stat["verification_note"]])
        lines.append("\n".join(f"- [{ref['locator']}]({ref['url']})" for ref in [r] + r.get("additional", [])))
    return "\n\n".join(lines) + "\n"


def tex(text):
    symbols = {">": ">", "Λ": r"\Lambda", "°": r"^{\circ}", "·": r"\cdot", "½": r"\tfrac{1}{2}", "÷": r"\div", "γ": r"\gamma",
               "η": r"\eta", "π": r"\pi", "ρ": r"\rho", "σ": r"\sigma", "ℏ": r"\hbar",
               "₀": "_0", "₂": "_2", "→": r"\to", "√": r"\surd", "|": r"\vert"}
    text = tex_escape(text)
    for char, math in symbols.items():
        text = text.replace(char, r"\(" + math + r"\)")
    return text


def appendix(audit, stats):
    lines = [r"% Generated by scripts/quantitative_audit.py from statistics and quantitative-audit.json.",
             r"Reviewed against draft \texttt{" + BASE[:7] + "} on " + audit["reviewed_on"] + ".",
             *introduction(audit["reviews"], stats, 0), "", r"\begingroup\small\raggedright"]
    for r in audit["reviews"]:
        sid = r["id"]
        stat = stats[sid]
        method = METHODS[stat["calculation_status"]][0]
        support = SUPPORT[stat["source_support"]][0]
        lines.extend([r"\par\smallskip\noindent\textbf{" + sid + ". " + tex(r["topic_en"]) + r".} "
                      + r"\emph{" + tex(result(stat, 0)) + ". " + method + ". " + support + ".}",
                      tex(stat["verification_note"])])
        for ref in [r] + r.get("additional", []):
            url = ref["url"].replace("%", r"\%").replace("#", r"\#")
            lines.append(r"\href{" + url + "}{" + tex(ref["locator"]).rstrip(".") + "}.")
    return "\n".join(lines + [r"\par\endgroup", ""])


def run(root, write=False):
    audit = json.loads((root / "references/quantitative-audit.json").read_text())
    stats = {s["id"]: s for path in (root / "data/statistics").glob("*.json")
             for s in json.loads(path.read_text())["statistics"] if not s["withdrawn"]}
    errors = validate(audit, stats)
    if errors:
        return errors
    results = [guide(audit, stats, lang) for lang in (0, 1)] + [appendix(audit, stats)]
    for name, result in zip(OUTPUTS, results):
        path = root / name
        if write:
            path.write_text(result)
        elif not path.is_file() or path.read_text() != result:
            errors.append(f"{name} is stale. Run python scripts/quantitative_audit.py --write")
    for folder in ("en", "zh-TW"):
        if "](quantitative-audit.md)" not in (root / "docs" / folder / "full-text.md").read_text():
            errors.append(f"Missing Appendix H in {folder}")
    if not re.search(r"(?m)^\\section\{[^{}]+\}\\label\{app:quantitative-audit\}\s*"
                     r"\\input\{quantitative-audit\.tex\}", (root / "latex/main.tex").read_text()):
        errors.append("Missing Appendix H in LaTeX")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    issues = run(ROOT, parser.parse_args().write)
    if issues:
        raise SystemExit("\n".join(issues))
    print("Quantitative checks cover all active statistics in all three editions.")
