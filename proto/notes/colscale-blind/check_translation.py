"""Are the eight listing edits in colscale_blind.json the author's? (AArch64 Linux with binutils; light; stdlib)

    python3 proto/notes/colscale-blind/check_translation.py

For each mutant: take the routine from BRIEF.md, apply the Before/After blocks of mutants.md to it as text, assemble
that with `as`, and compare its words with the words of the edited listing. Both are then disassembled with objdump; the
two texts must be equal, and the lines that differ from the original are printed."""
import difflib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "ilk" / "bounded"), str(ROOT / "ilk" / "mc")]
import bounded  # noqa: E402
import mclist  # noqa: E402

LISTING = ROOT / "proto/common.ilk/impl/aarch64/colscale.ilk.a64.htm"


def norm(text):
    return [" ".join(x.split()) for x in text.strip().splitlines()]


def replace(lines, old, new):
    at = [i for i in range(len(lines)) if lines[i:i + len(old)] == old]
    assert len(at) == 1, f"{old} occurs {len(at)} times"
    return lines[:at[0]] + new + lines[at[0] + len(old):]


def objdump(source, tmp):
    (tmp / "x.s").write_text(".text\n" + source + "\n")
    subprocess.run(["as", "-o", tmp / "x.o", tmp / "x.s"], check=True)
    out = subprocess.run(["objdump", "-d", "-M", "no-aliases", tmp / "x.o"], capture_output=True, text=True, check=True).stdout
    rows = re.findall(r"^\s+[0-9a-f]+:\t([0-9a-f]{8}) \t(.*)$", out, re.M)
    return [int(w, 16) for w, _ in rows], [re.sub(r"\s+", " ", t).strip() for _, t in rows]


brief = (HERE / "BRIEF.md").read_text()
base = norm(brief[brief.index("     lsl  x4"):])
sections = re.split(r"^## (\d)\. (\S+)$", (HERE / "mutants.md").read_text(), flags=re.M)[1:]
blind = json.loads((ROOT / "proto/common.ilk/laws/colscale_blind.json").read_text())
names = sections[1::3]
assert names == list(blind), names
bad = 0
with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    hexed = lambda ws: "\n".join(f".inst 0x{w:08x}" for w in ws)   # noqa: E731
    words0, text0 = objdump("\n".join(base), d)
    assert words0 == list(mclist.read_listing(LISTING.read_text(), LISTING).words), "BRIEF.md is not the listing"
    print(f"original: BRIEF.md == the listing, {len(words0)} words")
    for name, body in zip(names, sections[2::3]):
        before, after = body.split("\nAfter:", 1)
        blocks = [re.findall(r"```asm\n(.*?)```", t, re.S) for t in (before, after)]
        assert len(blocks[0]) == len(blocks[1]) > 0
        lines = base
        for old, new in zip(*blocks):
            lines = replace(lines, norm(old), norm(new))
        want, wtext = objdump("\n".join(lines), d)
        got, gtext = objdump(hexed(mclist.read_listing(bounded.mutate(LISTING, blind[name]["edits"]), LISTING).words), d)
        ok = want == got and wtext == gtext
        bad += not ok
        print(f"{'same' if ok else 'DIFFERENT'}: {name}, {len(got)} words")
        for x in difflib.unified_diff(text0, gtext, n=0, lineterm=""):
            if not x.startswith(("---", "+++", "@@")):
                print("   ", x)
sys.exit(bad != 0)
