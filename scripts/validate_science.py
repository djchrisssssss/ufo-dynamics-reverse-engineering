"""Offline checks for the quantitative examples, equations and release surfaces.

The checks compare selected scientific claims, not arbitrary prose. A failure
identifies the relevant observable even if a translation changed independently.
"""
from __future__ import annotations

import csv
import datetime
import json
import re
from collections import Counter
from pathlib import Path

import yaml

if __package__:
    from . import science as model, validate_section9
else:
    import science as model
    import validate_section9

EDITIONS = ("docs/en/full-text.md", "docs/zh-TW/full-text.md", "latex/main.tex")
ARCHIVED_DOIS = ("10.5281/zenodo.19138271", "10.5281/zenodo.19139870")  # v1.1.0, v1.1.1
DRAFT_MARKER = re.compile(r"working revision|unreleased revision|尚未發行|工作稿修訂", re.I)
TABLE = re.compile(
    r"^\s*\|?\s*(\d+\.\d+)\s*(?:s|秒)\s*[(（][^|&\n]*[|&]\s*"
    r"(?:\\sim)?\s*([\d,]+)\s*g\s*(?:\||\\\\)\s*$", re.MULTILINE
)


def normalized(text: str) -> str:
    """Normalize typography only. Preserve signs, exponents, units and digits."""
    text = text.replace(r"{\sim}", r"\sim").replace("{,}", ",").replace("{-}", "-").replace("−", "-")
    text = text.replace("±", r"\pm").replace("–", "--")
    text = text.replace(r"\,", " ").replace("~", " ").replace("$", "")
    text = re.sub(r"\\SI\{([\d.]+)\}\{(J/m\^\{3\}|MeV|nm|m/s|MPa|arcsec)\}", r"\1 \2", text)
    return text.replace("J/m^{3}", "J/m³").replace("**", "")


def energy_rows(raw):
    """Read the last two columns of §4.1 in Markdown or LaTeX."""
    powers = "⁰¹²³⁴⁵⁶⁷⁸⁹"
    table = str.maketrans(powers, "0123456789")
    text = re.sub(r"×\s*10([" + powers + r"]+)", lambda m: "e" + m[1].translate(table), raw)
    text = re.sub(r"\\times10\^\{(\d+)\}", r"e\1", text)
    text = text.replace(r"{\sim}", "").replace(r"\times", "×").replace("$", "")
    return [(float(v + exp), float(r.replace(" ", ""))) for v, exp, r in re.findall(
        r"[|&]\s*~?(\d+(?:\.\d+)?)\s*(e\d+)\s*[|&]\s*~?(\d+(?:\.\d+)?(?:\s*e\d+)?)×\s*(?:\||\\\\)",
        text)]


def check_edition(name, raw, expected, peak, errors):
    if energy_rows(raw) != model.energy_comparison():
        errors.append(f"{name} §4.1 specific energies or chemical ratios disagree")
    cutoff = next((p for p in raw.split("\n\n") if "10.1103/RevModPhys.61.1" in p), "")
    for value in (r"\Lambda^4/(16\pi^2)", r"2\times10^{71}", r"10^{-47}", "118.35", r"2.4353\times10^{18}", r"2.2274\times10^{71}"):
        if value not in cutoff:
            errors.append(f"{name} missing §4.6 cutoff example {value}")
    text = normalized(raw)
    table = TABLE.findall(text)
    rows = [(t, f"{a:,}") for t, a in expected.items()]
    if table != rows:
        errors.append(f"{name} §2.2 time / leg acceleration: {table!r}, expected {rows!r}")

    shots = re.findall(
        r"^\|?\s*((?:Dec|Jul|Feb|Apr) 20\d\d|20\d\d 年 \d+ 月)\s*[|&]\s*"
        r"([\d.]+)\s*[|&]\s*([\d.]+)\s*[|&]\s*([\d.]+)\s*(?:\||\\\\)\s*$",
        text, re.MULTILINE,
    )
    dates = (["2022 年 12 月", "2023 年 7 月", "2024 年 2 月", "2025 年 4 月"]
             if "zh-TW" in name else ["Dec 2022", "Jul 2023", "Feb 2024", "Apr 2025"])
    predicted = [(d, f"{laser:.2f}", str(output), str(gain))
                 for d, (laser, output), gain in zip(dates, model.NIF_SHOTS, model.target_gains())]
    if shots != predicted:
        errors.append(f"{name} §4 NIF shot data or target gain disagrees with LLNL")
    # Counts cover repeated claims, including the §7 table and Key Judgments.
    # Patterns deliberately include the physical unit or neighbouring uncertainty.
    plate_value = f"{model.casimir():.2f}"
    anchors = [
        ("§2.2 distance", r"(?<![\d,+-])8,530\s*\\pm\s*90\s*m", 1),
        ("§2.2 duration", r"(?<![\d.])0\.78\s*\\pm\s*0\.08\s*(?:s(?:econds)?\b|秒)", 2),
        ("§2.2 model", r"a\s*=\s*4d/t\^2", 1),
        ("§2.2 standard gravity", r"g\s*=\s*9\.80665\b", 1),
        ("Knuth mode and uncertainty", r"(?<![\d,+-])5,370\s*\(\+1,430/-820\)\s*g", 2),
        ("§5 Unruh scenario", r"(?<![\d,+-])5,370\s*g\b", 1),
        ("§2.2 quadrature mode", rf"(?<![\d,+-]){peak:,}\s*g\b", 1),
        ("GoFast wind correction", r"\b5--92\s*mph\b", 1),
        ("§3.4 ideal plate separation", r"a\s*=\s*100\s*nm", 1),
        ("§3.4/§7 Casimir density", r"(?<![+-])" + re.escape(plate_value) + r"\s*J/m³", 2),
        ("§4 D-T Q-value", r"\b17\.589\s*MeV", 1),
        ("§4 D-T mass", r"\b5\.030\s*u\b", 1),
        ("§4 D-T reaction energy", r"\b17\.6\s*MeV", 1),
        ("§2 sound speed", r"(?<![\d.])343\s*m/s", 1),
        ("§2 deflection", r"(?<![\d.])1\.751\s*(?:″|arcsec)", 1),
        ("§2 ideal air", r"1\.20496\b", 1),
        ("§2 water pressure", r"4\.99\s*MPa", 1),
        ("§3 Eq. (22) coefficient", r"73\.29\b", 1),
        ("§6 graphite thickness", r"0\.335\s*nm", 1),
        ("§6 fitted modulus", r"1\.05\s*\\pm\s*0\.08\s*TPa", 1),
        ("§6 PDG combination", r"0\.1180\s*\\pm\s*0\.0009", 1),
        ("§3 wall limit", r"1\.2\\times10\^\{-33\}", 1),
        ("§7.2 mass equivalent", r"-9\.5\\times10\^\{62\}", 1),
        ("§7.2 rounded wall", r"-6\.9\\times10\^\{62\}", 1),
        ("§7.2 published gram value", r"-6\.2\\times10\^\{62\}", 1),
        ("§7.2 integrated energy", r"8\.5\\times10\^\{79\}", 1),
        ("§4 D-T mass defect", r"0\.01888289\s*u", 1),
        ("§4 D-T atomic mass check", r"17\.5893\s*MeV", 1),
        ("§6 outer-wall stress", r"62\.73\s*GPa", 1),
    ]
    for label, pattern, count in anchors:
        actual = len(re.findall(pattern, text))
        if actual != count:
            errors.append(f"{name} {label}: expected {count} matching occurrence(s), found {actual}")

    compact = re.sub(r"[\s&]", "", text)
    for label, formula in [
        ("§3 wall thickness", r"\Delta\lesssim(3/4)\sqrt{3/\pi}v_bL_\mathrm{P}/\alpha^2"),
        ("§7.2 integrated mass", r"E/c^2=-c^2(R^2/\Delta+\Delta/12)/(12G)"),
        ("§3.4 plate formula", r"u=-\pi^2\hbarc/(720a^4)"),
        ("§9.3 density and axis", r"\rho_E=-\frac{c^2v_s^2}{32\piG}\frac{y^2+z^2}{r_s^2}\left(\frac{df}{dr_s}\right)^2\le0"),
        ("§9.8 even profile", r"f(\chi)=\frac{\tanh[\Sigma(\chi+1)]-\tanh[\Sigma(\chi-1)]}{2\tanh\Sigma}"),
    ]:
        if formula not in re.sub(r"\^\{([24])\}", r"^\1", compact):
            errors.append(f"{name} {label} differs from checked equation")
    specific = re.findall(r"(?<![\d.+-])3\.37(?:×10¹⁴|\\times10\^\{14\})J/kg", compact)
    if "zh-TW" in name:
        specific = re.findall(r"每公斤反應物總量(?:釋放約|約)?3\.37(?:×10¹⁴|\\times10\^\{14\})J(?!/)", compact)
    if len(specific) != 3:
        errors.append(f"{name} D-T specific energy must agree across the summary, notes and §4")
    if re.search(r"10⁶⁸|10\^\{68\}|all superluminal warp drive configurations|"
                 r"instantly fatal to any known biological organism|"
                 r"任何已知生物體造成即刻死亡|所有超光速曲速引擎配置均需要", raw):
        errors.append(f"{name} contains a withdrawn or overgeneralized claim")


def check_records(root, expected, errors):
    stats = {s["id"]: s for path in (root / "data/statistics").glob("*.json")
             for s in json.loads(path.read_text())["statistics"]}
    calculated = model.recomputed_values()
    reported = model.SOURCE_VALUES
    if calculated.keys() & reported.keys() or calculated["s02-013"][0] != expected:
        errors.append("Inconsistent calculation inventory or duration table")
    active = {sid for sid, s in stats.items() if not s.get("withdrawn")}
    if active != calculated.keys() | reported.keys():
        errors.append("Every active statistic needs exactly one quantitative check")
    checks = {**reported, **calculated}
    for sid, (value, unit) in checks.items():
        stat = stats.get(sid, {})
        method = "recomputed" if sid in calculated else "source_checked"
        if stat.get("calculation_status") != method:
            errors.append(f"{sid} expected calculation_status {method}")
        if stat.get("value") != value or stat.get("unit") != unit:
            errors.append(f"{sid} expected {value} {unit}, got {stat.get('value')} {stat.get('unit')}")
    mass = stats.get("s03-003", {}).get("value")
    joules = abs(model.wall_mass_kg(model.wall_limit_m())) * model.C**2
    if isinstance(mass, (int, float)) and f"{abs(mass) * model.C**2:.1e}" != f"{joules:.1e}":
        errors.append("§7.2 incorrect conversion of mass equivalent to joules")
    for sid in ("s02-004", "s02-008", "s02-012", "s03-004", "s04-013"):
        if not stats.get(sid, {}).get("withdrawn"):
            errors.append(f"{sid} must stay withdrawn")


def check_metadata(root, texts, errors):
    cff = yaml.safe_load((root / "CITATION.cff").read_text())
    zen = json.loads((root / ".zenodo.json").read_text())
    authors = cff["authors"]
    expected = [(a["family-names"] + ", " + a["given-names"], a["affiliation"]) for a in authors]
    if expected != [(a["name"], a["affiliation"]) for a in zen["creators"]]:
        errors.append("Author order, names or affiliations differ in CFF and Zenodo")
    if cff["title"] != zen["title"] or cff.get("version") != zen.get("version"):
        errors.append("CFF and Zenodo titles or versions differ")
    series = [r["identifier"] for r in zen["related_identifiers"] if r["relation"] == "isVersionOf"]
    if series != [cff["doi"]]:
        errors.append("Series DOI differs in CFF and Zenodo")
    title = cff["title"].split(":")[0]
    for name, raw in texts.items():
        if title not in raw or title + "s" in raw or cff["doi"] not in raw:
            errors.append(f"{name} title or series DOI differs from CFF")
        for author in authors:
            for value in (author["given-names"] + " " + author["family-names"],
                          author["email"], author["affiliation"]):
                if value not in raw:
                    errors.append(f"{name} missing author detail: {value}")
        if name.endswith(".md"):
            if "/blob/master/" in raw or "/tree/master/" in raw:
                errors.append(f"{name} contains a branch-pinned repository link")
            for link in re.findall(r"\]\(([^):#\s]+)(?:#[^)]*)?\)", raw):
                dest = ((root / name).parent / link).resolve()
                if not dest.is_relative_to(root.resolve()) or not dest.exists():
                    errors.append(f"{name} missing local link: {link}")
    sources = json.loads((root / "references/bibliography.json").read_text())["sources"]
    counts = Counter(src["type"] for src in sources)
    for kind, label in (("peer_reviewed", "Peer-reviewed"), ("government", "Government"),
                        ("dird", "DIRD"), ("book", "Books"), ("preprint", "Preprints")):
        n = counts[kind]
        row = f"| {n} | {100*n/len(sources):.1f}% |"
        if not any(l.startswith(f"| {label} /") and l.endswith(row)
                   for l in texts["README.md"].splitlines()):
            errors.append(f"README.md {label}: expected {row}")


def check_release(root, texts, tag, errors):
    """Release-only checks. A draft has no version, date or version DOI and skips them."""
    cff = yaml.safe_load((root / "CITATION.cff").read_text())
    zen = json.loads((root / ".zenodo.json").read_text())
    version = tag[1:]
    if (not re.fullmatch(r"v\d+\.\d+\.\d+", tag)
            or cff.get("version") != version or zen.get("version") != version):
        errors.append(f"Release version must be {version} in CFF and Zenodo")
    date = str(cff.get("date-released") or "")
    try:
        datetime.date.fromisoformat(date)
    except ValueError:
        errors.append("Release date missing or malformed in CFF")
    if zen.get("publication_date") != date:
        errors.append("Release date differs in CFF and Zenodo")
    cite = cff.get("preferred-citation") or {}
    doi = str(cite.get("doi") or "")
    listed = [item.get("value") for item in cff.get("identifiers", [])]
    if (not re.fullmatch(r"10\.5281/zenodo\.\d+", doi) or doi == cff["doi"]
            or doi in ARCHIVED_DOIS or doi not in listed):
        errors.append("Version DOI missing, reused from the series or an archived version, "
                      "or absent from CFF identifiers")
    people = [a["given-names"] + " " + a["family-names"] for a in cff["authors"]]
    cited = [a.get("given-names", "") + " " + a.get("family-names", "")
             for a in cite.get("authors", [])]
    if (cited != people or cite.get("title") != cff["title"] or cite.get("version") != version
            or str(cite.get("date-released") or "") != date):
        errors.append("preferred-citation authors, title, version or date differ from CFF")
    # LICENSE names the copyright holders independently of the citation metadata.
    holders = re.search(r"Copyright \(c\) \d{4} (.+)", (root / "LICENSE").read_text())
    if not holders or holders.group(1) != " and ".join(people):
        errors.append("LICENSE copyright holders differ from CFF authors")
    if f"## [{version}] — {date}" not in (root / "CHANGELOG.md").read_text():
        errors.append(f"CHANGELOG.md has no [{version}] entry dated {date}")
    if "unreleased" in str(cff.get("message", "")).lower():
        errors.append("CFF message still describes an unreleased manuscript")
    for name, raw in texts.items():
        for value in filter(None, (tag, date, doi)):
            if value not in raw:
                errors.append(f"{name} missing release detail: {value}")
        if DRAFT_MARKER.search(raw):
            errors.append(f"{name} still carries a draft marker")


def validate_science(root: Path, release: str | None = None) -> list[str]:
    errors = []
    expected = {str(t): round(model.leg_g(t)) for t in model.TIMES}
    peak = round(model.mode_g(), -1)
    check_records(root, expected, errors)
    with (root / "data/comparisons/energy-density-comparison.csv").open(newline="") as f:
        try:
            energy_csv = [(float(r["specific_energy_j_per_kg"]), float(r["ratio_to_chemical"]))
                          for r in csv.DictReader(f)]
        except (KeyError, ValueError, TypeError):
            energy_csv = []
    if energy_csv != model.energy_comparison():
        errors.append("energy-density-comparison.csv disagrees with §4.1 calculations")
    texts = {rel: (root / rel).read_text() for rel in EDITIONS}
    for name, raw in texts.items():
        check_edition(name, raw, expected, int(peak), errors)
        for figure in ("kinematics", "shell"):
            if f"figures/{figure}.png" not in raw or not (root / f"latex/figures/{figure}.png").is_file():
                errors.append(f"{name} missing {figure} figure")
    errors.extend(validate_section9.check(texts))
    errors.extend(validate_section9.report_rows(root))
    en, zh, tex = texts.values()
    for label, regex in (("display equations", r"\$\$(.*?)\$\$"),
                         ("inline note order", r"\[(ref-\d+[a-z]?)\]")):
        if re.findall(regex, en, re.S) != re.findall(regex, zh, re.S):
            errors.append(f"English and Traditional Chinese differ in {label}")
    for key in ("AAROGoFast2025", "Deguchi2011", "Barzegar2026", "HuangLee2020"):
        if not re.search(r"\\cite\{[^}]*\b"+key+r"\b", tex):
            errors.append(f"Missing LaTeX citation {key}")
    texts["README.md"] = (root / "README.md").read_text()
    check_metadata(root, texts, errors)
    if release:
        check_release(root, texts, release, errors)
    return errors
