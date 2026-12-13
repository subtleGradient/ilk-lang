"""Build reading indexes only; no field calculations or network access.

Usage: python3 index_sources.py MASTER_PDF [CURRENT_NUCLEAR_TEX LASER_TEX]
       python3 index_sources.py --wiki  # offline, uses checked-in Master index
       python3 index_sources.py --front [ROLE|KEY] [--json]
All TeX defaults to the vendored subtree. Explicit paths allow historical replay.
"""

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote, unquote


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


SOURCES = [
    ("CM", "Cavitation Mechanics/Cavitation Mechanics.tex", "47f8eb0ef90a773e2dd4dbacdae79758ca5af074"),
    ("CS", "Continuum Mechanics/Cheat Sheet - Condensed.tex", "6ad25ed5eef31139bf19bfaa30f57ee93388b47b"),
    ("PP", "AsymmetricTensor/Asymmetric Tensor Preprint.tex", "03763aebdefad695680bbf4619936bdbfe4d0572"),
    ("CLE", "Cosmological Lensing Effect/CLE Preprint.tex", "242085331894af409210689308f87b4e155c69c8"),
    ("NG", "Nuclear Geometry/Nuclear Geometry.tex", "38ad612e2a3e9ea412984076cf86cdcc8d5b1c8c"),
    ("DL", "Nuclear Geometry/Desktop Laser1.tex", "d8353be7c8f9d7f291b30edadb1ecf3c9a8629d6"),
]


def pinned_lines(path, blob):
    data = path.read_bytes()
    if hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() != blob:
        raise ValueError(f"Different source: {path}. Review the edition and reading cues.")
    return data.decode().splitlines()


def tex(nuclear=None, laser=None):
    rows = [
        "# TeX · locate a source point",
        "",
        "Headings, labels, and (for CM) unlabelled displays, list items, law boxes and table rows in source order. "
        "Use the [reading map](README.md) for context. IDs are the source's labels; line numbers distinguish repeated names.",
    ]
    for key, name, blob in SOURCES:
        external = {"NG": nuclear, "DL": laser}
        path = external.get(key) or VENDOR / name
        base = (GITHUB if key in external else "../../../repos/asymmetric-tensor/") + quote(name)
        rows.extend(["", f"## {key}", "", f"[{name}]({base}) · Git blob `{blob}`", ""])
        count = 0
        for i, raw in enumerate(pinned_lines(path, blob), 1):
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


def reading_cues():
    cues = {}
    for line in (HERE / "routes.txt").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        if line.startswith("["):
            key = line.strip("[]")
            if key in cues:
                raise ValueError(f"Duplicate reading guide: {key}")
            cues[key] = {}
        else:
            start, text = line.split(" ", 1)
            fields = text.split(" | ")
            if (int(start) in cues[key] or len(fields) != (1 if key == "M" else 2)
                    or not all(fields)):
                raise ValueError(f"Check reading cue: {key} {line}")
            cues[key][int(start)] = fields
    return cues


def master_guide(cues):
    master_index = (HERE / "MASTER.md").read_text()
    titles = re.findall(r"^### (\d+)\. (.+)$", master_index, re.M)
    proofs = re.findall(r"^\[M(\d+) · p\. (\d+)\]", master_index, re.M)
    numbers = list(range(1, 228))
    if any(section_ids != numbers for section_ids in (
        list(cues["M"]), [int(n) for n, _ in titles], [int(n) for n, _ in proofs]
    )):
        raise ValueError("Check Master titles, page links and reading cues")
    rows = ["# Master Reference · when to reread", "",
            "[Wiki](README.md) · [Part I and proof steps](../MASTER.md) · [Later condensed text](CS.md)", "",
            "Binyamin Tsadik Bair-Mosheh, [May 2026 Master](https://zenodo.org/records/20368016), "
            "titles adapted under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). "
            "Generated from [reading cues](../routes.txt). Check later terminology before reuse.", "",
            "[1–48](#1) · [49–90](#49) · [91–146](#91) · [147–186](#147) · [187–227](#187)"]
    companions = {1: "001-048", 49: "049-090", 91: "091-146", 147: "147-186", 187: "187-227"}
    for (number, title), (_, page) in zip(titles, proofs):
        n = int(number)
        if n in companions:
            span = companions[n]
            rows.extend(["", f"## {n}", "", f"[Reading notes for §§{span}](../M{span}.md) · "
                         f"[Box versus proof and later uses](../PAIR-{span}.md)", ""])
        rows.append(f"- [§{n} · {title}]({PDF}#page={page}) — {cues['M'][n][0]}")
    return rows


def wiki():
    """Join editorial reading cues to verified section boundaries."""
    guides = {
        "CM": ("Cavitation Mechanics", "onset"),
        "CS": ("Condensed reference", "volume"),
        "PP": ("Tensor preprint and Lean v6.1", "tensor"),
        "NG": ("Nuclear Geometry", "nuclear"),
        "DL": ("Desktop Laser1", "nuclear"),
        "CLE": ("Cosmological lensing", "observer"),
    }
    cues = reading_cues()
    prefix = "../../../../repos/asymmetric-tensor/"
    draft = "AsymmetricTensor/Asymmetric Tensor v6.1.lean"
    lean_lines = (VENDOR / draft).read_text().splitlines()
    lean_starts = {}
    for i, line in enumerate(lean_lines, 1):
        if match := re.match(r"-- SECTION ([1-9]\d*):", line):
            lean_starts[int(match[1])] = i
    if list(lean_starts) != list(range(1, 17)):
        raise ValueError("Recheck preprint / v6.1 correspondence")
    lean_starts[17] = len(lean_lines) + 1
    pages = {"Master": master_guide(cues)}
    for key, name, blob in SOURCES:
        lines = pinned_lines(VENDOR / name, blob)
        starts = [i for i, line in enumerate(lines, 1)
                  if line.startswith(r"\subsection" if key == "CM" else r"\section")]
        if list(cues[key]) != starts:
            raise ValueError(f"Missing or out-of-order section in {key}")
        ends = [i for i, line in enumerate(lines, 1)
                if re.match(r"\\(?:part|section)\b", line) or line.startswith(r"\begin{thebibliography}")]
        title, topic = guides[key]
        rows = [f"# {title} · when to reread", "",
                f"[Wiki](README.md) · [Related question]({topic}.md) · [Original]({prefix}{quote(name)}) · [All labels](../TEX.md#{key.lower()})",
                "", "Generated from [reading cues](../routes.txt). Use the linked text for the author’s premises.", ""]
        if key == "PP":
            rows.extend(["Lean links open whole sections. Use the [declaration index](../LEAN.md) to cite a specific statement and its hypotheses.", ""])
        for n, start in enumerate(starts, 1):
            end = min(i for i in ends + starts + [len(lines)+1] if i > start) - 1
            subject, why = cues[key][start]
            number = str(n)
            if key == "CM":
                lecture = next(i for i in reversed(ends) if i < start)
                number = re.search(r"Lecture (\d+)", lines[lecture-1])[1]
                if not any(lecture < k < start for k in starts):
                    if n > 1:
                        rows.append("")
                    rows.extend([f"## Lecture {number}", ""])
                number += "." + str(sum(lecture < k <= start for k in starts))
            elif key == "CLE":
                number = ["1", "2", "3", "Declarations", *"ABCDEFG"][n-1]
            source = f"[{key} {number} · {subject}]({prefix}{quote(name)}#L{start}-L{end})"
            if key == "PP":
                source += f" · [Lean §{n}]({prefix}{quote(draft)}#L{lean_starts[n]}-L{lean_starts[n+1]-1})"
            rows.append(f"- **{source}** — {why}")
        pages[key] = rows
    for key, rows in pages.items():
        (HERE / "wiki" / f"{key}.md").write_text("\n".join(rows) + "\n")


def front_records():
    """Read the handoff itself so the human and machine indexes cannot drift."""
    pins = {VENDOR / name: blob for _, name, blob in SOURCES}
    pins.update({
        VENDOR / "AsymmetricTensor/Asymmetric Tensor v6.1.lean": "34f36f42af1ebccc5096e3d94111782e340b14fc",
        HERE.parent / "shatter/ensemble2d.py": "33ca48de7186f753b5f6b0bcab601b2f6db3bf6a",
        HERE.parent / "shatter/random_load.py": "847201f8f9b5adfa423bb4e7344a661a2ac5228d",
    })
    texts, records = {}, {}
    roles = {"given", "relation", "choice", "open", "legacy"}
    table = (HERE / "FIRST-UPDATE.md").read_text().split("## Field register\n", 1)[1]
    for row in table.split("\n## ", 1)[0].splitlines():
        if not row.startswith("|") or row.startswith(("| Key |", "|---")):
            continue
        key, role, quantity, note, link = map(str.strip, row.strip("|").split("|"))
        ref = re.fullmatch(r"\[[^]]+\]\(([^#]+)#L(\d+)-L(\d+)\)", link)
        if not ref or not key or key in records or key in roles or role not in roles or not quantity or not note:
            raise ValueError(f"Invalid front record: {row}")
        path = (HERE / unquote(ref[1])).resolve()
        if path not in pins:
            raise ValueError(f"Unpinned source: {path}")
        if path not in texts:
            texts[path] = pinned_lines(path, pins[path])
        start, end = int(ref[2]), int(ref[3])
        if not 1 <= start <= end <= len(texts[path]):
            raise ValueError(f"Invalid citation: {link}")
        records[key] = dict(key=key, role=role, quantity=quantity, note=note,
                            path=str(path.relative_to(HERE.parents[2])), blob=pins[path],
                            start=start, end=end, passage="\n".join(texts[path][start-1:end]))
    if not records:
        raise ValueError("No front records found")
    return records


def front(args):
    import argparse

    parser = argparse.ArgumentParser(description="Inspect first-update source records")
    parser.add_argument("selector", nargs="?", help="field key or role, e.g. slip or open")
    parser.add_argument("--json", action="store_true")
    opts = parser.parse_args(args)
    records = front_records()
    selected = [r for r in records.values() if opts.selector in (None, r["key"], r["role"])]
    if not selected:
        parser.error(f"Unknown key or role: {opts.selector}")
    if opts.json:
        print(json.dumps(selected, ensure_ascii=False, indent=2))
        return
    for r in selected:
        print(f"{r['key']} [{r['role']}] {r['quantity']}: {r['note']}")
        print(f"  {r['path']}#L{r['start']}-L{r['end']}")
        if opts.selector in records:
            print(r["passage"])


if __name__ == "__main__":
    if sys.argv[1:2] == ["--front"]:
        front(sys.argv[2:])
        sys.exit()
    if sys.argv[1:] == ["--wiki"]:
        wiki()
        sys.exit()
    pdf, *overrides = map(Path, sys.argv[1:])
    if len(overrides) not in (0, 2):
        raise SystemExit(__doc__)
    for name, rows in (("MASTER", master(pdf)), ("TEX", tex(*overrides)), ("LEAN", lean())):
        (HERE / f"{name}.md").write_text("\n".join(rows).rstrip() + "\n")
