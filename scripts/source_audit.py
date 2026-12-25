"""Build or verify the two reading guides and the LaTeX appendix.

Edit references/source-audit.json, then run python scripts/source_audit.py --write.
The evidence ratings are human-readable review decisions, never inferred from
HTTP status, identifier matching, or the number of citations.
"""
import argparse
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
ACCESS = {
    "text": ("Original passages", "原文段落"),
    "excerpt": ("Excerpt or supplement", "節選或補充資料"),
    "abstract": ("Abstract only", "僅摘要"),
    "metadata": ("Catalogue or contents", "僅書目或目錄"),
    "unavailable": ("Unavailable", "無法取得"),
}
RATINGS = {
    "supports": ("Supported", "支持"),
    "partial": ("Partial", "部分支持"),
    "unsupported": ("Unsupported use", "引用不支持"),
    "context": ("Background", "背景資料"),
    "unresolved": ("Unresolved", "未能確認"),
}
OUTPUTS = ("docs/en/source-audit.md", "docs/zh-TW/source-audit.md", "latex/source-audit.tex")
REPO = "https://github.com/djchrisssssss/ufo-dynamics-reverse-engineering"


def check_records(audit, sources, bib):
    """Fail closed on missing rows, swapped IDs, broken source links or inflated access."""
    errors = []
    if not isinstance(audit, dict):
        return ["Expected a source review object"]
    if not re.fullmatch(r"[0-9a-f]{40}", str(audit.get("reviewed_commit", ""))):
        errors.append("Use the full reviewed commit SHA")
    try:
        date.fromisoformat(audit.get("reviewed_on", ""))
    except (TypeError, ValueError):
        errors.append("Invalid review date")
    rows = audit.get("reviews")
    if not isinstance(rows, list):
        return errors + ["Missing source reviews"]
    fields = ("id", "bibkey", "url", "access", "verdict", "en", "zh", "locator")
    for i, r in enumerate(rows, 1):
        if not isinstance(r, dict) or any(not isinstance(r.get(f), str) for f in fields):
            return errors + [f"Incomplete review at row {i}"]
        if not isinstance(r.get("reviewed_notes"), list) or any(
                not isinstance(n, str) for n in r["reviewed_notes"]):
            return errors + [f"Invalid review notes at row {i}"]
    if [r["id"] for r in rows] != [s["id"] for s in sources]:
        errors.append("Review every source exactly once in bibliography order")
    if len(set(r["bibkey"] for r in rows)) != len(rows):
        errors.append("Duplicate BibTeX key in source review")
    for r, source in zip(rows, sources):
        rid = r["id"]
        try:
            url = urlsplit(r["url"])
        except ValueError:
            errors.append(f"{rid} invalid evidence URL")
            continue
        if url.scheme != "https" or not url.hostname or re.search(r'[\s{}\\]', r["url"]):
            errors.append(f"{rid} invalid evidence URL")
        if r["access"] not in ACCESS or r["verdict"] not in RATINGS:
            errors.append(f"{rid} invalid access or support rating")
        if r["access"] in ("metadata", "unavailable") and r["verdict"] not in ("context", "unresolved"):
            errors.append(f"{rid} metadata alone cannot establish support")
        entry = bib.get(r["bibkey"])
        if not entry or entry != source["id"]:
            errors.append(f"{rid} does not match BibTeX key {r['bibkey']}")
        if not all(r[field].strip() for field in ("en", "zh", "locator")) or not re.search(
                r"[\u3400-\u9fff]", r["zh"]):
            errors.append(f"{rid} incomplete bilingual assessment or locator")
        if any(not re.fullmatch(r"(?:KJ|ref)-\d+[a-z]?", ref) for ref in r["reviewed_notes"]):
            errors.append(f"{rid} invalid review note")
    return errors


def mapping(root, sources):
    if __package__:
        from .validate_repository import normalize_title, parse_bibtex_entries
    else:
        from validate_repository import normalize_title, parse_bibtex_entries
    bib = parse_bibtex_entries((root / "latex/references.bib").read_text())
    lookup = {normalize_title(s["title"]): s["id"] for s in sources}
    return {k: lookup.get(normalize_title(v["title"])) for k, v in bib.items()}


def uses(root, rows):
    """The draft note IDs are historical. Derive revised citations from the live files."""
    notes = json.loads((root / "references/note-map.json").read_text())
    refs = {**notes["notes"], **notes["key_judgments"]}
    tex = (root / "latex/main.tex").read_text()
    cites = Counter(key.strip() for group in re.findall(r"\\cite\{([^}]+)\}", tex)
                    for key in group.split(","))
    return {r["id"]: ([n for n, item in refs.items() if r["id"] in item["src_ids"]],
                      cites[r["bibkey"]]) for r in rows}


def summary(rows, key, labels, lang):
    count = Counter(r[key] for r in rows)
    return " · ".join(f"{count[code]} {label[lang]}" if lang == 0 else f"{label[lang]} {count[code]} 筆"
                      for code, label in labels.items() if count[code])


def guide(audit, sources, revised, lang):
    rows = audit["reviews"]
    sha = audit["reviewed_commit"]
    folder = ("en", "zh-TW")[lang]
    link = f"[{sha[:7]}]({REPO}/blob/{sha}/docs/{folder}/full-text.md)"
    if lang == 0:
        lines = ["# Appendix F. What the sources support",
                 f"[Manuscript](full-text.md) · [繁體中文](../zh-TW/source-audit.md) · {audit['reviewed_on']}",
                 f"Each decision concerns how the draft at {link} used one source. Supported means that the source substantiates the cited point within its assumptions. Partial means that only part of the attribution is justified, or its scope needs qualification. Unsupported means that the citation supplies no evidence for its assigned claim. Background entries do not substantiate a physical claim. Unresolved denotes missing evidence.",
                 "Original passages include author manuscripts, preprints and document scans. We checked the relevant passages, not every page. Links identify the copy consulted. The locator and assessment record its scope. Supplementary references outside the numbered bibliography are outside this count.",
                 "## Support in the reviewed draft", summary(rows, "verdict", RATINGS, lang),
                 "## Material inspected", summary(rows, "access", ACCESS, lang),
                 "Use the note IDs to search the manuscript. LaTeX counts refer to explicit citations in the revised main file, excluding this appendix and bibliography-only entries. A citation count measures use, not agreement."]
    else:
        lines = ["# 附錄 F　原文能支持哪些主張",
                 f"[回到正文](full-text.md) · [English](../en/source-audit.md) · {audit['reviewed_on']}",
                 f"每筆判讀針對 {link} 的引用方式。「支持」指在原文假設內有依據。「部分支持」指只支持部分敘述，或需補明適用條件。「引用不支持」指該來源無法為所引主張提供依據。「背景資料」只提供脈絡。「未能確認」表示證據不足。",
                 "原文段落包括作者稿、預印本與文件掃描本。查核範圍為相關段落，未逐頁通讀每本著作。連結指向核對版本，定位與說明列出證據範圍。統計只涵蓋編號書目，不包含另列的輔助來源。",
                 "## 受審稿的引用判讀", summary(rows, "verdict", RATINGS, lang),
                 "## 可核對的資料", summary(rows, "access", ACCESS, lang),
                 "可在正文搜尋註記 ID。LaTeX 次數只統計修訂後主檔的明示引用，排除本附錄和僅列書目者。引用次數無法衡量證據強度。"]
    for r, src in zip(rows, sources):
        rid = r["id"]
        notes, count = revised[rid]
        before = ", ".join(r["reviewed_notes"]) or "—"
        after = ", ".join(notes) or "—"
        marker = ("Source", "原文定位")[lang]
        lines.extend([f"### {rid} · {src['title']}",
                      f"**{RATINGS[r['verdict']][lang]}** · {ACCESS[r['access']][lang]} · [{marker}]({r['url']}) · {r['locator']}",
                      r[("en", "zh")[lang]],
                      f"{('Draft', '受審稿')[lang]} {before}\n\n{('Revised', '修訂稿')[lang]} {after}\n\nLaTeX \u0060{r['bibkey']}\u0060 × {count}"])
    return "\n\n".join(lines) + "\n"


def tex_escape(s):
    chars = {"§": r"\S{}", "×": r"\(\times\)", "μ": r"\(\mu\)", "≈": r"\(\approx\)",
             "−": r"\(-\)", "±": r"\(\pm\)", "″": r"\(^{\prime\prime}\)", "’": "'",
             "–": "--", "—": "---", "ó": r"\'o", "ü": r'\"u', "ö": r'\"o', "á": r"\'a",
             "≤": r"\(\leq\)", "≥": r"\(\geq\)", "~": r"\(\sim\)", "^": r"\textasciicircum{}"}
    s = "".join(chars.get(c, "\\" + c if c in "&%#_{}$" else c) for c in s)
    digits = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
    return re.sub("[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+", lambda m: r"\(^{" + m[0].translate(digits) + r"}\)", s)


def appendix(audit):
    rows = audit["reviews"]
    lines = [r"% Generated by scripts/source_audit.py. Edit references/source-audit.json.",
             "We assessed each numbered source against its use in an earlier draft of this paper, repository commit",
             r"\texttt{" + audit["reviewed_commit"][:7] + "} on " + audit["reviewed_on"] + ".",
             "The text was then revised, so a rating does not mark a remaining error. Seven sources were added on 2026-12-22 and one on 2026-12-26. Supported means the cited point holds within the source assumptions. Partial flags a claim that needs narrowing. Unsupported means the reference supplies no evidence for the assigned claim.",
             "Background denotes context only. Unresolved marks insufficient evidence.",
             "We inspected the relevant passages, including author versions, preprints and scans.",
             "Each linked source ID opens the version consulted. Brackets identify the bibliography entry.",
             "The count excludes auxiliary material outside the numbered list.", "",
             r"\noindent\textbf{Support.} " + summary(rows, "verdict", RATINGS, 0).replace(" · ", ", ") + ".",
             r"\par\noindent\textbf{Access.} " + summary(rows, "access", ACCESS, 0).replace(" · ", ", ") + ".", "",
             r"\begingroup\small\raggedright"]
    for r in rows:
        url = r["url"].replace("%", r"\%").replace("#", r"\#")
        lines.extend([r"\par\smallskip\noindent\href{" + url + r"}{\texttt{" + r["id"] + r"}}"
                      + r"~\cite{" + r["bibkey"] + r"}\enspace\textbf{" + RATINGS[r["verdict"]][0] + "}",
                      r"\enspace\emph{" + ACCESS[r["access"]][0] + r"}. " + tex_escape(r["locator"]).rstrip(".") + ".",
                      tex_escape(r["en"])])
    return "\n".join(lines + [r"\par\endgroup", ""])


def run(root, write=False):
    audit = json.loads((root / "references/source-audit.json").read_text())
    sources = json.loads((root / "references/bibliography.json").read_text())["sources"]
    errors = check_records(audit, sources, mapping(root, sources))
    if errors:
        return errors
    revised = uses(root, audit["reviews"])
    results = [guide(audit, sources, revised, i) for i in (0, 1)] + [appendix(audit)]
    for path, result in zip(OUTPUTS, results):
        target = root / path
        if write:
            target.write_text(result)
        elif not target.is_file() or target.read_text() != result:
            errors.append(f"{path} is stale. Run python scripts/source_audit.py --write")
    for folder in ("en", "zh-TW"):
        if "](source-audit.md)" not in (root / "docs" / folder / "full-text.md").read_text():
            errors.append(f"Missing source audit link in {folder}")
    main = (root / "latex/main.tex").read_text()
    if not re.search(r"(?m)^\\section\{[^{}]+\}\\label\{app:source-audit\}\s*"
                     r"\\input\{source-audit\.tex\}", main):
        errors.append("Missing source audit appendix in LaTeX")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    issues = run(ROOT, parser.parse_args().write)
    if issues:
        raise SystemExit("\n".join(issues))
    print("All bibliography entries have synchronized evidence records.")
