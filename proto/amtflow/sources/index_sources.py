"""Build reading indexes only; no field calculations or network access.

Usage: python3 index_sources.py MASTER_PDF [CURRENT_NUCLEAR_TEX LASER_TEX]
All TeX defaults to the vendored subtree. Explicit paths allow historical replay.
"""

import hashlib
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote


HERE = Path(__file__).resolve().parent
VENDOR = HERE.parents[2] / "repos/asymmetric-tensor"
REV = "b31ebfc208cce31c41216f57136f924dba634407"
GITHUB = f"https://github.com/lilalittle/asymmetric-tensor/blob/{REV}/"
PDF = "https://zenodo.org/records/20368016/files/Master_Sheet.pdf"


def master(path):
    if hashlib.md5(path.read_bytes()).hexdigest() != "dca41ec6343adbb9de60287003d22525":
        raise ValueError("Wrong Master edition")
    text = subprocess.check_output(["pdftotext", "-layout", path, "-"]).decode()
    pages = text.rstrip("\f\n").split("\f")
    # Raw order keeps the two Part I columns separate. A step number can
    # recur later, so require a nearby proof link and the full sequence.
    raw = subprocess.check_output(["pdftotext", "-raw", "-l", "44", path, "-"]).decode()
    boxes = {}
    for page, body in enumerate(raw.split("\f"), 1):
        for match in re.finditer(r"^(\d{1,3})\. (?=\S)", body, re.M):
            number = int(match[1])
            if number in boxes:
                continue
            title, proof, _ = body[match.end():match.end()+100].partition("[Proof")
            if proof:
                boxes[number] = (page, " ".join(title.replace("-\n", "").split()))
    if list(boxes) != list(range(1, 228)):
        raise ValueError("Check Part I proof links and column order")
    mentions = {}
    sections = []
    for page, body in enumerate(pages[44:], 45):
        for line in body.splitlines():
            # Part II starts each derivation flush left and repeats a
            # boxed heading indented by one column at its conclusion.
            if line.startswith(f"{len(sections) + 1}. "):
                sections.append((line.strip(), page, [], []))
            elif sections:
                for ref in re.findall(r"\b[Ss]ection (\d+)\b", line):
                    if int(ref) != len(sections):
                        mentions.setdefault(int(ref), {})[len(sections)] = page
                step = re.match(r"\s*(\d+|I{1,3}|IV)\. (.+?):", line)
                if step and not line.startswith(f" {len(sections)}. "):
                    sections[-1][2].append((step[1], step[2].strip(), page))
                tag = re.search(r"\((\d+)\)\s*$", line)
                if tag and tag[1] not in sections[-1][3]:
                    sections[-1][3].append(tag[1])
    if len(sections) != 227 or len(pages) != 273:
        raise ValueError("Check PDF layout against the Part II headings")
    rows = [
        "# Master Reference · derivations 1–227",
        "",
        "Binyamin Tsadik Bair-Mosheh, [Master Reference & Formal Derivations](https://zenodo.org/records/20368016), "
        "24 May 2026. Heading extracts adapted under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).",
        "",
        f"Start with the [notation and Part I boxes]({PDF}#page=1). "
        "Each entry pairs the Part I box with the Part II heading by printed number. "
        "Mentions match explicit ‘Section N’ references in the proof text only. "
        "Below: page jumps, numbered step headings and candidate equation numbers "
        "from the right margin. This is a navigation aid: PDF text extraction can flatten "
        "mathematics or split headings. Read formulas in the original. See the [reading map](README.md).",
    ]
    for number, (title, page, steps, tags) in enumerate(sections, 1):
        if number in (1, 49, 91, 147, 187):
            rows.extend(["", f"## From §{number}"])
        start, name = boxes[number]
        rows.extend(["", f"### {title}", "", f"[Box {number} · p. {start}]({PDF}#page={start}) {name}",
                     "", f"[M{number:03} · p. {page}]({PDF}#page={page})"])
        if tags:
            rows[-1] += " · " + ", ".join(tags)
        if number in mentions:
            rows.extend(["", "Mentioned in " + ", ".join(
                f"[§{n} · p. {p}]({PDF}#page={p})" for n, p in mentions[number].items()
            )])
        if steps:
            rows.append("")
            for n, name, p in steps:
                rows.append(f"- [{n} · p. {p}]({PDF}#page={p}) {name}")
    return rows


def tex(nuclear=None, laser=None):
    sources = [
        ("CM", "Cavitation Mechanics/Cavitation Mechanics.tex", "47f8eb0ef90a773e2dd4dbacdae79758ca5af074"),
        ("CS", "Continuum Mechanics/Cheat Sheet - Condensed.tex", "6ad25ed5eef31139bf19bfaa30f57ee93388b47b"),
        ("PP", "AsymmetricTensor/Asymmetric Tensor Preprint.tex", "03763aebdefad695680bbf4619936bdbfe4d0572"),
        ("CLE", "Cosmological Lensing Effect/CLE Preprint.tex", "242085331894af409210689308f87b4e155c69c8"),
        ("NG", "Nuclear Geometry/Nuclear Geometry.tex", "38ad612e2a3e9ea412984076cf86cdcc8d5b1c8c"),
        ("DL", "Nuclear Geometry/Desktop Laser1.tex", "d8353be7c8f9d7f291b30edadb1ecf3c9a8629d6"),
    ]
    rows = [
        "# TeX · locate a source point",
        "",
        "Headings, labels, and (for CM) unlabelled displays, list items, law boxes and table rows in source order. "
        "Use the [reading map](README.md) for context. IDs are the source's labels; line numbers distinguish repeated names.",
    ]
    for key, name, blob in sources:
        external = {"NG": nuclear, "DL": laser}
        path = external.get(key) or VENDOR / name
        data = path.read_bytes()
        if hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() != blob:
            raise ValueError(f"Different source: {name}")
        base = (GITHUB if key in external else "../../../repos/asymmetric-tensor/") + quote(name)
        rows.extend(["", f"## {key}", "", f"[{name}]({base}) · Git blob `{blob}`", ""])
        count = 0
        for i, raw in enumerate(data.decode().splitlines(), 1):
            line = re.split(r"(?<!\\)%", raw, maxsplit=1)[0].strip()
            link = f"[{key}:{i}]({base}#L{i})"
            if re.match(r"\\(?:part|(?:sub)*section)\b", line):
                title = re.sub(r"^\\\w+\*?(?:\[.*?\])?\{", "", line).removesuffix("}")
                rows.extend(["", f"**{link}** `{title}`", ""])
            for label in re.findall(r"\\label\{([^{}]+)\}", line):
                rows.append(f"- {link} `{label}`")
                count += 1
            if key == "CM" and not r"\label{" in line:
                if line.startswith((r"\item", r"\begin{lawbox}", r"\begin{align", r"\begin{equation", r"\[")) or (
                    (734 <= i <= 746 or 1178 <= i <= 1218) and "&" in line
                ):
                    rows.append(f"- {link} `{line[:85].rstrip() + ('…' if len(line) > 85 else '')}`")
        print(key, count, "label occurrences")
    return rows


def lean():
    rows = [
        "# Lean · locate a declaration",
        "",
        "Textual index, not compilation evidence. [Check the umbrella](../../../repos/asymmetric-tensor/AsymmetricTensor.lean#L8) "
        "before interpreting a declaration as imported. The single-file v6.1 draft comes first. "
        "Follow links for the full type, premises and proof. [Source map](README.md).",
    ]
    root = VENDOR / "AsymmetricTensor"
    files = [root / "Asymmetric Tensor v6.1.lean"]
    files.extend(sorted(p for p in root.rglob("*.lean") if not p.name.startswith("Asymmetric Tensor v")))
    for path in files:
        url = "../../../repos/asymmetric-tensor/" + quote(str(path.relative_to(VENDOR)))
        rows.extend(["", f"## {path.stem}", ""])
        for i, line in enumerate(path.read_text().splitlines(), 1):
            match = re.match(
                r"^(?:(?:noncomputable|private|protected|public|local|unsafe)\s+)*"
                r"(def|theorem|lemma|instance|structure|abbrev|opaque|axiom|inductive|class)\s+([^\s(:{]+)", line
            )
            if match:
                rows.append(f"- [{i}]({url}#L{i}) {match[1]} `{match[2]}`")
    return rows


if __name__ == "__main__":
    pdf, *overrides = map(Path, sys.argv[1:])
    if len(overrides) not in (0, 2):
        raise SystemExit(__doc__)
    for name, rows in (("MASTER", master(pdf)), ("TEX", tex(*overrides)), ("LEAN", lean())):
        (HERE / f"{name}.md").write_text("\n".join(rows).rstrip() + "\n")
