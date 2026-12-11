"""Check that every item of an ABI checklist is verbatim in its pinned source, inside the section it names.

    python3 -I ilk/lean/anchors/quotes.py ilk/lean/anchors/<std>.toml SRCDIR

SRCDIR holds the downloaded sources, each under the `file` name its `[[source]]` gives. Exit 0: every source's sha256
matches and every item is found; 1: something is not; 2: usage. `ilk ratify` does not run this; the checklist's author
runs it once and its reviewer again (RATIFY.md: a checklist is reviewed once by another family).

Checklist fields beyond the ones `ilk/ratify.py` reads (`title`, `tiers`, `[author]`, `[review]`, `[[item]] n text`):
  [[source]]  id, url, rev (tag and commit, or "none": a page without revisions), retrieved (YYYY-MM-DD), file, sha256,
              format ("rst" or "apple-docc-json")
  [[item]]    source (a source id), section (the title of the innermost heading the sentence sits under)

"Verbatim" means: equal after rendering the source's markup and collapsing every run of whitespace to one space.
Rendering, and nothing else (the rule is fixed here, not per checklist):
  rst              hyperlink and substitution references lose their markup (`Callee-saved`_ -> Callee-saved,
                   |__arm_sme_state|_ -> __arm_sme_state), ``literal`` -> literal, **strong** -> strong, *em* -> em,
                   _`target` -> target, footnote references ([#name]_) are dropped with the space before them, "\\ " is
                   dropped, and so is a bullet's "- " or "* " at the start of a line. A grid table is read cell by
                   cell: the last column's text of consecutive rows, joined, so a rule like C.9 that wraps over
                   several rows reads as one sentence.
  apple-docc-json  the text and codeVoice runs of each paragraph, list item and heading of primaryContentSections, in
                   order; paragraphs separated by a newline. The page's own JSON is the source (the HTML page is a
                   script shell); the HTML URL is kept as `url` for a reader, the fetched JSON URL as `fetched`.
A section is the text from its heading to the next heading of the same or a higher level.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import tomllib
from pathlib import Path

RST_UNDER = re.compile(r"^([=\-~^\"'`#*+])\1{3,}\s*$")


def ws(s: str) -> str:
    return " ".join(s.split())


def render_rst_inline(s: str) -> str:
    s = re.sub(r"\s*\[#[^\]]+\]_", "", s)                 # footnote references
    s = s.replace("\\ ", "")
    s = re.sub(r"\|([^|\s][^|]*)\|_?", r"\1", s)           # substitutions
    s = re.sub(r"_`([^`]+)`", r"\1", s)                   # inline targets
    s = re.sub(r"`([^`<]+?)(?:\s*<[^>]+>)?`__?", r"\1", s)  # hyperlink references
    s = re.sub(r"``([^`]+)``", r"\1", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    s = re.sub(r"(?<![\w*])\*([^*\s][^*]*)\*", r"\1", s)
    return s


def rst_sections(text: str):
    """[(title, level, body)]: level is the order in which underline characters first appear."""
    lines = text.splitlines()
    order, heads = [], []
    for i in range(1, len(lines)):
        m = RST_UNDER.match(lines[i])
        if m and lines[i - 1].strip() and not RST_UNDER.match(lines[i - 1]) and len(lines[i]) >= len(lines[i - 1].rstrip()):
            if m.group(1) not in order:
                order.append(m.group(1))
            heads.append((i - 1, render_rst_inline(lines[i - 1].strip()), order.index(m.group(1))))
    out = []
    for k, (ln, title, lvl) in enumerate(heads):
        end = next((h[0] for h in heads[k + 1:] if h[2] <= lvl), len(lines))
        out.append((title, lvl, render_rst("\n".join(lines[ln + 2:end]))))
    return out


def render_rst(body: str) -> str:
    """Prose with markup rendered, then each grid table's last column joined row by row."""
    prose, cells, run = [], [], []
    for line in body.splitlines():
        t = line.strip()
        if t.startswith("|") and t.endswith("|") and len(t) > 1:
            run.append(t[:-1].rsplit("|", 1)[-1].strip())
            continue
        if t.startswith("+") and t.endswith("+"):         # a row border ends a cell
            if run:
                cells.append(" ".join(run))
                run = []
            continue
        prose.append(re.sub(r"^(\s*)[-*] ", r"\1", line))
    if run:
        cells.append(" ".join(run))
    return ws(render_rst_inline("\n".join(prose))) + "\n" + "\n".join(ws(render_rst_inline(c)) for c in cells)


def docc_sections(data):
    blocks = []                                           # (kind, level, text)

    def inline(x):
        if isinstance(x, dict):
            if x.get("type") == "text":
                return x.get("text", "")
            if x.get("type") == "codeVoice":
                return x.get("code", "")
            return "".join(inline(v) for v in x.get("inlineContent", []))
        if isinstance(x, list):
            return "".join(inline(v) for v in x)
        return ""

    def walk(x):
        if isinstance(x, dict):
            if x.get("type") == "heading":
                blocks.append(("h", x.get("level", 9), x.get("text", "")))
                return
            if x.get("type") == "paragraph":
                blocks.append(("p", 0, inline(x.get("inlineContent", []))))
                return
            for k, v in x.items():
                if k != "references":
                    walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(data.get("primaryContentSections", []))
    out = []
    for k, (kind, lvl, title) in enumerate(blocks):
        if kind != "h":
            continue
        body = []
        for kind2, lvl2, t in blocks[k + 1:]:
            if kind2 == "h" and lvl2 <= lvl:
                break
            body.append(ws(t))
        out.append((title, lvl, "\n".join(body)))
    return out


def main(argv):
    if len(argv) != 3:
        print(__doc__.splitlines()[2].strip())
        return 2
    cl = tomllib.loads(Path(argv[1]).read_text())
    src = Path(argv[2])
    secs, bad = {}, 0
    for s in cl.get("source", []):
        f = src / s["file"]
        h = hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else "(missing)"
        if h != s["sha256"]:
            print(f"source {s['id']}: {s['file']} sha256 {h[:16]}..., checklist says {s['sha256'][:16]}...")
            bad += 1
            continue
        if s["format"] == "rst":
            secs[s["id"]] = rst_sections(f.read_text())
        elif s["format"] == "apple-docc-json":
            secs[s["id"]] = docc_sections(json.loads(f.read_text()))
        else:
            print(f"source {s['id']}: unknown format {s['format']}")
            bad += 1
    seen = set()
    for it in cl.get("item", []):
        n, text = it.get("n"), ws(it.get("text", ""))
        if n in seen:
            print(f"item {n}: number used twice")
            bad += 1
        seen.add(n)
        hits = [b for t, _l, b in secs.get(it.get("source"), []) if t == it.get("section")]
        if not hits:
            print(f"item {n}: no section {it.get('section')!r} in source {it.get('source')!r}")
            bad += 1
        elif not any(text in b for b in hits):
            print(f"item {n}: not verbatim in {it.get('source')} section {it.get('section')!r}: {text[:70]}...")
            bad += 1
    print(f"{len(cl.get('item', []))} items, {len(cl.get('source', []))} sources: "
          + (f"{bad} problems" if bad else "every source matches its sha256, every item is verbatim in its section"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
