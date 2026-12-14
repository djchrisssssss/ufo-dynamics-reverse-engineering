"""Render Appendix G and check the auxiliary sources independently of Appendix F.

Run with --write after editing references/auxiliary-audit.json or the note map.
The verdict concerns the historical draft. A replacement can support a revised
sentence without retroactively identifying an unspecified reference.
"""
import argparse
import json
import re
from datetime import date
from urllib.parse import urlsplit

if __package__:
    from .source_audit import ACCESS, RATINGS, REPO, ROOT, summary, tex_escape
else:
    from source_audit import ACCESS, RATINGS, REPO, ROOT, summary, tex_escape

BASIS = {
    "original": ("Identified source", "可辨識原來源"),
    "replacement": ("Replacement", "另補依據"),
    "none": ("No inspectable record", "無可查核紀錄"),
}
OUTPUTS = ("docs/en/auxiliary-audit.md", "docs/zh-TW/auxiliary-audit.md", "latex/auxiliary-audit.tex")


def check_link(item):
    if not isinstance(item, dict) or not isinstance(item.get("locator"), str) or not item["locator"].strip():
        return False
    url = item.get("url")
    if not isinstance(url, str) or re.search(r"[\s{}\\]", url):
        return False
    try:
        parsed = urlsplit(url)
        return parsed.scheme == "https" and bool(parsed.hostname)
    except ValueError:
        return False


def validate(data, sources):
    if not isinstance(data, dict) or not isinstance(data.get("reviews"), list):
        return ["Missing auxiliary reviews"]
    errors = []
    try:
        date.fromisoformat(data.get("reviewed_on", ""))
    except (ValueError, TypeError):
        errors.append("Invalid auxiliary review date")
    if not re.fullmatch("[0-9a-f]{40}", str(data.get("reviewed_commit", ""))):
        errors.append("Missing reviewed commit for auxiliary sources")
    rows = data["reviews"]
    if any(not isinstance(r, dict) for r in rows) or [r.get("id") for r in rows] != list(sources):
        return errors + ["Review each auxiliary ID once in note-map order"]
    for r in rows:
        key = r["id"]
        if any(not isinstance(r.get(k), str) or not r[k].strip()
               for k in ("basis", "verdict", "access", "locator", "en", "zh", "topic_en", "topic_zh")):
            errors.append(f"{key}: incomplete auxiliary review")
            continue
        if not re.search(r"[\u3400-\u9fff]", r["zh"]) or not re.search("[A-Za-z]", r["en"]):
            errors.append(f"{key}: missing translation")
        notes = r.get("reviewed_notes")
        if (not isinstance(notes, list) or not notes or
                not all(isinstance(n, str) and re.fullmatch(r"(ref-\d{3}|KJ-\d+)[a-z]?", n)
                        for n in notes) or len(set(notes)) != len(notes)):
            errors.append(f"{key}: invalid historical notes")
        access, basis, verdict = r["access"], r["basis"], r["verdict"]
        if basis not in BASIS or access not in ACCESS or verdict not in RATINGS:
            errors.append(f"{key}: invalid auxiliary classification")
        if (basis != "original" or access in ("metadata", "unavailable")) and verdict != "unresolved":
            errors.append(f"{key}: insufficient evidence for an original-source verdict")
        if basis == "none":
            if access != "unavailable" or r.get("url") or r.get("additional"):
                errors.append(f"{key}: inconsistent unavailable record")
        elif not check_link(r) or access == "unavailable":
            errors.append(f"{key}: missing or invalid source link")
        if basis == "replacement" and sources[key].get("url") != r.get("url"):
            errors.append(f"{key}: replacement differs from current note map")
        extra = r.get("additional", [])
        if not isinstance(extra, list) or not all(check_link(e) for e in extra):
            errors.append(f"{key}: invalid additional reference")
    return errors


def revised_notes(note_map):
    refs = {**note_map["notes"], **note_map["key_judgments"]}
    return {key: [n for n, row in refs.items() if key in row["auxiliary_ids"]]
            for key in note_map["auxiliary_sources"]}


def summaries(rows, lang):
    return [summary(rows, "verdict", RATINGS, lang), summary(rows, "basis", BASIS, lang),
            summary([r for r in rows if r["basis"] == "original"], "access", ACCESS, lang)]


def classification(row, lang):
    labels = [RATINGS[row["verdict"]][lang], BASIS[row["basis"]][lang]]
    if row["basis"] == "replacement" and row["access"] == "text":
        labels.append(("Text checked", "已核對新來源段落")[lang])
    elif row["basis"] != "none":
        labels.append(ACCESS[row["access"]][lang])
    return labels


def guide(data, note_map, lang):
    rows, sha = data["reviews"], data["reviewed_commit"]
    after = revised_notes(note_map)
    folder, other, label = (("en", "zh-TW", "繁體中文"), ("zh-TW", "en", "English"))[lang]
    link = f"[{sha[:7]}]({REPO}/blob/{sha}/references/note-map.json)"
    lines = [("# Appendix G. Auxiliary evidence", "# 附錄 G　輔助來源逐筆審核")[lang],
             f"[{('Manuscript', '正文')[lang]}](full-text.md) · [{label}](../{other}/auxiliary-audit.md) · {data['reviewed_on']}"]
    if lang == 0:
        lines.extend([f"We reviewed the {len(rows)} auxiliary IDs in the [note map](../../references/note-map.json) against draft {link}. A single ID can cover several documents. The links record the copies available during review. Access can change. Appendix F reviews the numbered bibliography in an earlier draft.",
                      "Supported means the cited material backs the specific point. Partial means the draft went beyond it. Unresolved means we could not verify the attribution. Replacement links document the revised text only. An original may be an author version or an institutional page. Access limits are recorded per entry.",
                      "The last line in each entry traces the draft notes to their current uses. A dash marks a removed citation. Follow the links for evidence and search the manuscript for the note IDs."])
    else:
        lines.extend([f"按 {link} 的引用逐筆檢視[註記表](../../references/note-map.json)中的 {len(rows)} 個輔助來源 ID。一個 ID 可能涵蓋多份文件。連結記錄審核時的版本，存取狀況可能改變。附錄 F 另以較早稿件評估編號書目。",
                      "「支持」表示該來源支持所引的具體主張。「部分支持」表示原稿超出原文範圍。「未能確認」表示無法核實原引用。「另補依據」只支持修訂稿。原來源可能是作者版本或機構頁面，各筆另列可讀範圍。",
                      "每筆末行列出受審稿及修訂稿的註記。破折號表示已移除該引用。可循連結查閱證據，並在正文搜尋註記 ID。"])
    for title, value in zip((("Draft verdicts", "受審稿判讀"), ("Source identity", "來源辨識"),
                             ("Access to identified originals", "可辨識原來源的查閱範圍")), summaries(rows, lang)):
        lines.extend(["## " + title[lang], value])
    for i, r in enumerate(rows, 1):
        key = r["id"]
        topic = r[("topic_en", "topic_zh")[lang]]
        rating, *scope = classification(r, lang)
        lines.extend([f"### A{i:02d} · {topic}", f"\u0060{key}\u0060",
                      f"**{rating}** · " + " · ".join(scope),
                      r[("en", "zh")[lang]]])
        refs = [r] + r.get("additional", [])
        lines.append("\n".join(f"- [{('Read', '查閱')[lang]}]({v['url']}) · {v['locator']}"
                               if v.get("url") else "- " + v["locator"] for v in refs))
        before = ", ".join(r["reviewed_notes"])
        current = ", ".join(after[key]) or "—"
        lines.append(f"{('Draft', '受審稿')[lang]} {before} → {('Revised', '修訂稿')[lang]} {current}")
    return "\n\n".join(lines) + "\n"


def appendix(data, note_map):
    rows = data["reviews"]
    lines = [r"% Generated by scripts/auxiliary_audit.py. Edit references/auxiliary-audit.json.",
             r"We reviewed the auxiliary IDs in draft \texttt{" + data["reviewed_commit"][:7] +
             "} on " + data["reviewed_on"] + ". One ID can represent several documents.",
             "Supported and partial refer to the original use. Unresolved means that the original attribution",
             "could not be checked. Replacements support revised text only. Each link identifies evidence",
             "for the entry. Note IDs refer to the revised Markdown manuscripts.", ""]
    for heading, value in zip(("Draft verdicts", "Source identity", "Access to identified originals"), summaries(rows, 0)):
        lines.append(r"\par\noindent\textbf{" + heading + ".} " + value.replace(" · ", ", ") + ".")
    lines.extend(["", r"\begingroup\small\raggedright"])
    after = revised_notes(note_map)
    for i, r in enumerate(rows, 1):
        ids = ", ".join(after[r["id"]]) or "citation removed"
        labels = classification(r, 0)
        lines.append(r"\par\smallskip\noindent\textbf{A%02d. %s.} " % (i, tex_escape(r["topic_en"]))
                     + r"\emph{" + ", ".join(labels) + "}. " + ids + ".")
        lines.append(tex_escape(r["en"]))
        for source in [r] + r.get("additional", []):
            loc = tex_escape(source["locator"]).rstrip(".")
            if source.get("url"):
                url = source["url"].replace("%", r"\%").replace("#", r"\#")
                loc = r"\href{" + url + "}{" + loc + "}"
            lines.append(loc + ".")
    return "\n".join(lines + [r"\par\endgroup", ""])


def run(root, write=False):
    data = json.loads((root / "references/auxiliary-audit.json").read_text())
    note_map = json.loads((root / "references/note-map.json").read_text())
    errors = validate(data, note_map["auxiliary_sources"])
    if errors:
        return errors
    results = [guide(data, note_map, i) for i in (0, 1)] + [appendix(data, note_map)]
    for name, result in zip(OUTPUTS, results):
        path = root / name
        if write:
            path.write_text(result)
        elif not path.is_file() or path.read_text() != result:
            errors.append(f"{name} is stale. Run python scripts/auxiliary_audit.py --write")
    for folder in ("en", "zh-TW"):
        if "](auxiliary-audit.md)" not in (root / "docs" / folder / "full-text.md").read_text():
            errors.append(f"Missing Appendix G in {folder}")
    main = (root / "latex/main.tex").read_text()
    if not re.search(r"(?m)^\\section\{[^{}]+\}\\label\{app:auxiliary-audit\}\s*"
                     r"\\input\{auxiliary-audit\.tex\}", main):
        errors.append("Missing Appendix G in LaTeX")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    issues = run(ROOT, parser.parse_args().write)
    if issues:
        raise SystemExit("\n".join(issues))
    print("Auxiliary reviews match the note map and all three editions.")
