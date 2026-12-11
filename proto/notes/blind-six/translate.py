"""translate: the 48 blind mutants as listing edits, made from the author's text by machine. (AArch64 Linux, binutils; light.)

    python3 proto/notes/blind-six/translate.py          write proto/<pkg>.ilk/laws/<col>_blind.json
    python3 proto/notes/blind-six/translate.py check    read them back: same words and disassembly as the author's "after"?

For each mutant: apply its Before/After block to the routine in BRIEF.txt as text ("..." in a block stands for the lines it
elides), assemble the result with `as`, and write the listing that has exactly those words. An edit is the difference
between the two listings. WHERE holds the two places where the author's text needs its prose to say which lines are meant.
Since 2026-12-11 `softmax`'s sum is in double, so its listing is no longer BRIEF.txt's and both modes stop there. Its
eight edits still apply as they are: none touches the sum (../softmax-sum/everyday.py runs them).
A label the author leaves unused disappears, and later labels renumber: a listing names only branch targets. No word changes."""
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

CELLS = {"expneg": "common", "gelu": "common", "softmax": "common", "ln": "mayaz", "rope": "mayaz", "geglu": "mayaz"}
WHERE = {("softmax", "truncate-not-nearest"): "all",          # "the same edit in all four groups"
         ("ln", "residual-dropped-no-bias"): 1}               # "lines 108-113, in the b == NULL loop only": the second match
# predicted before any run: (\\ev rand, bounded at today's tolerance)
SLIP_RAND = {"expneg": {"c4-wrong-digit", "clamp-at-88", "truncate-not-nearest"},
             "gelu": {"one-newton-reciprocal"},
             "softmax": {"quartic-digits-swapped", "truncate-not-nearest", "ln2-lo-digits-swapped"},
             "ln": {"eps-digits-swapped", "eps-outside-sqrt", "residual-dropped-no-bias"},
             "rope": set(), "geglu": {"round-toward-zero"}}
SLIP_BOUNDED = {"softmax": {"quartic-digits-swapped", "truncate-not-nearest"}, "geglu": {"round-toward-zero"}}


def norm(text):
    return [" ".join(x.split()) for x in text.strip().splitlines() if x.strip()]


def segments(lines):
    out = [[]]
    for x in lines:
        if x == "...":
            out.append([])
        else:
            out[-1].append(x)
    return out


def find(lines, old, start=0):
    return [i for i in range(start, len(lines) - len(old) + 1) if lines[i:i + len(old)] == old]


def apply(lines, before, after, where):
    """Each segment of `before` replaced by the same segment of `after`."""
    b, a = segments(norm(before)), segments(norm(after))
    assert len(a) == len(b), "different elisions"
    if where == "all":
        assert len(b) == 1
        for i in reversed(find(lines, b[0])):
            lines = lines[:i] + a[0] + lines[i + len(b[0]):]
        return lines
    at = 0
    for old, new in zip(b, a):
        hits = find(lines, old, at)
        assert len(hits) == 1 if where is None else len(hits) > where, f"{old} matches {len(hits)} times"
        i = hits[where or 0]
        lines = lines[:i] + new + lines[i + len(old):]
        at = i + len(new)
    return lines


def assemble(lines, tmp):
    (tmp / "x.s").write_text(".text\n" + "\n".join(lines) + "\n")
    subprocess.run(["as", "-o", tmp / "x.o", tmp / "x.s"], check=True)
    subprocess.run(["objcopy", "-O", "binary", "-j", ".text", tmp / "x.o", tmp / "x.bin"], check=True)
    raw = (tmp / "x.bin").read_bytes()
    return [int.from_bytes(raw[i:i + 4], "little") for i in range(0, len(raw), 4)]


def disassemble(words, code, tmp):
    (tmp / "d.s").write_text(".text\n" + "\n".join(f".inst 0x{w:08x}" for w in words[:code]) + "\n")
    subprocess.run(["as", "-o", tmp / "d.o", tmp / "d.s"], check=True)
    out = subprocess.run(["objdump", "-d", "-M", "no-aliases", tmp / "d.o"], capture_output=True, text=True, check=True).stdout
    return [re.sub(r"\s+", " ", t).strip() for t in re.findall(r"^\s+[0-9a-f]+:\t[0-9a-f]{8} \t(.*)$", out, re.M)]


def edits(a, b):
    """The listing texts' difference as [old, new] line blocks, each old block unique in the text it is applied to."""
    x, y = a.splitlines(), b.splitlines()
    text, out = a, []
    ops = [o for o in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes() if o[0] != "equal"]
    for _, i1, i2, j1, j2 in reversed(ops):                   # from the bottom, so the lines above are still the original's
        up = 0 if i2 > i1 else 1
        while True:
            old = "\n".join(x[i1 - up:i2]) + "\n"
            if ("\n" + text).count("\n" + old) == 1:
                break
            up += 1                                           # more lines above, until the block is unique
        new = "".join(line + "\n" for line in x[i1 - up:i1] + y[j1:j2])
        text = ("\n" + text).replace("\n" + old, "\n" + new, 1)[1:]
        out.append([old, new])
    assert text == b
    return out


def mutants(col):
    s = (HERE / col / "mutants.txt").read_text()
    for part in re.split(r"^## (?=\d\. )", s, flags=re.M)[1:]:
        title = part.splitlines()[0]
        name = re.match(r"\d\. `?([\w-]+)`?", title).group(1)
        blocks = re.findall(r"```(?:asm)?\n(.*?)```", part, re.S)
        assert len(blocks) == 2, (col, name, len(blocks))
        yield name, title, *blocks


def main():
    checking, bad, total = sys.argv[1:] == ["check"], 0, 0
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        for col, pkg in CELLS.items():
            laws = ROOT / "proto" / f"{pkg}.ilk"
            listing = laws / "impl" / "aarch64" / f"{col}.ilk.a64.htm"
            real = listing.read_text(encoding="utf-8")
            lst = mclist.read_listing(real, listing)
            routine = re.search(r"```(?:asm)?\n(.*?)```", (HERE / col / "BRIEF.txt").read_text(), re.S)
            base = norm(routine.group(1) if routine else "\n".join(real.split('">\n')[-1].splitlines()[:-1]))
            assert assemble(base, d) == list(lst.words), f"{col}: BRIEF.txt is not the listing"
            data = len(lst.kinds) - next((i for i, k in enumerate(lst.kinds) if k != lst.kinds[0]), len(lst.kinds))
            file = laws / "laws" / f"{col}_blind.json"
            saved = json.loads(file.read_text(encoding="utf-8")) if checking else {}
            out = {}
            for name, title, before, after in mutants(col):
                total += 1
                want = assemble(apply(base, before, after, WHERE.get((col, name))), d)
                code = len(want) - data
                kinds = [lst.kinds[0]] * code + list(lst.kinds[len(lst.kinds) - data:])
                if checking:
                    got = list(mclist.read_listing(bounded.mutate(listing, saved[name]["edits"]), listing).words)
                    ok = got == want and disassemble(got, code, d) == disassemble(want, code, d)
                    bad += not ok
                    print(f"{'same' if ok else 'DIFFERENT'}  {col}: {name}, {len(want)} words")
                    diff = difflib.unified_diff(disassemble(lst.words, len(lst.words) - data, d), disassemble(got, code, d), n=0, lineterm="")
                    diff = [x for x in diff if not x.startswith(("---", "+++", "@@")) and not re.search(r" (b\.|b |cbz|adr)", x[1:].join([" ", ""]))]
                    diff += [f"~data {i}: {a:08x} -> {b:08x}" for i, (a, b) in enumerate(zip(lst.words[len(lst.words) - data:], want[code:])) if a != b] if data else []
                    print("".join(f"    {x}\n" for x in diff[:16]), end="")
                    continue
                text = mclist.render_listing(listing, lst.cell, want, kinds)
                out[name] = {"why": title, "edits": edits(real, text),
                             "expect": ["slips" if name in SLIP_RAND[col] else "caught", "slips" if name in SLIP_BOUNDED.get(col, ()) else "caught"]}
            if not checking:
                assert len(out) == 8 and SLIP_RAND[col] <= set(out), col
                file.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{total} mutants" + (f", {bad} different" if checking else " written"))
    return bad != 0


sys.exit(main())
