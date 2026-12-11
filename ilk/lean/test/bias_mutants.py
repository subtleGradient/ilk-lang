#!/usr/bin/env python3
"""Hand mutations of bias.s that `ilk prove` must reject (stdlib; .tasks/task-lawdd-bias-footprint.md and
.tasks/task-lawdd-bias-functional.md).

    python3 ilk/lean/test/bias_mutants.py --assemble   on an AArch64 host with `as` (light): assemble each mutant,
                                                       write its words to bias_mutants.words.txt
    python3 ilk/lean/test/bias_mutants.py              on a host with Lean (tosh, cake: `ilk-python`): check them

The mutants (MUTANTS below). Footprint: a store one row past Lq, a stack over-allocation that breaks the scratch
bound, a skipped SP restore. Functional: the local window 64 -> 63, and `cmge` -> `cmgt` at both places the cell
compares with it. CMGT is not an admitted encoding, so in the model those two cells fault at that word; the window
mutant is the same function as the first of them (for integers, 64 > x is 63 >= x) with admitted encodings only.
Stack (.tasks/task-lawdd-aarch64-abi-gaps.md): the scratch used without lowering SP.
Whether the cell's `\\ev` and bounded evidence also catch them is proto/mayaz.ilk/laws/bias_mutant_evidence.py.
Each is checked twice, with the generated file built the way `ilk prove` builds it:

  committed  the committed proof against the mutant's words. It must fail at `insts_ok`: the proof is pinned to the
             words it was written for, so any change to the cell is rejected.
  adapted    the proof with only its decoded instruction list (`insts`) changed to the mutant's, and nothing else
             repaired. It must fail inside the block lemma whose invariant the mutation breaks, and `insts_ok` must
             pass. This shows the rejection is about what the cell does, not only about its hash.

Exit 0: all six rejections are as expected. Nothing here is evidence FOR the cell; it tests that the proof has teeth.
"""
from __future__ import annotations

import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ILK = HERE.parent.parent
REPO = ILK.parent
sys.path.insert(0, str(ILK))
import prove  # noqa: E402

PKG, COL, TIER = REPO / "proto" / "mayaz.ilk", "bias", "aarch64"
SRC = PKG / "impl" / TIER / "bias.s"
PROOF = PKG / "impl" / TIER / f"bias{prove.EXT}"
WORDS = HERE / "bias_mutants.words.txt"
INCLUDES = [REPO / "proto" / "common.ilk" / "impl" / TIER, PKG / "impl" / TIER]


def once(text, old, new):
    assert text.count(old) == 1, f"expected exactly one {old!r}"
    return text.replace(old, new)


def unsupported_at(k):
    """The proof's `insts` with word k replaced by `.unsupported <the mutant's word>` (what the model decodes it to)."""
    def edit(proof, words):
        out, n = re.subn(rf"  \.[a-zA-Z0-9]+ [^\n]*?(,?) *-- *{k}  ([^\n]*)\n",
                         lambda m: f"  .unsupported 0x{words[k]:08x}#32{m.group(1)}  -- {k}  {m.group(2)} (mutated)\n", proof)
        assert n == 1, n
        return out
    return edit


def drop_sp_restore(proof, _words=None):
    out = re.sub(r"  \.addExt 0x06#5 0x0#3 0x1f#5 0x1f#5,[^\n]*\n", "", proof)
    assert out != proof
    # one instruction fewer between word 77's cut and the return: the epilogue is one step, not two
    k = out.index("theorem epilogue ")
    old = "(okAccess bg bl posA segA L Lq ld sp) 2 s"
    e = out.index(old, k)
    assert e - k < 400, "the epilogue's statement moved"
    out2 = out[:e] + old.replace(") 2 s", ") 1 s") + out[e + len(old):]
    return out2


# name: (what it is, edit of bias.s, edit of the proof's `insts`, the theorem whose obligation must fail)
MUTANTS = {
    "row-past-Lq": (
        "a store one row past Lq: the row offset is (m + 1) rows (MADD adds x11 instead of xzr)",
        lambda s: once(s, "mul     x12, x9, x11", "madd    x12, x9, x11, x11"),
        lambda p, w: once(p, ".madd 0x0b#5 0x1f#5 0x09#5 0x0c#5,", ".madd 0x0b#5 0x0b#5 0x09#5 0x0c#5,"),
        "row_head"),
    "stack-over-allocation": (
        "a stack over-allocation that breaks the bound: 16 bytes more than 8 Lq, so both copies sit 16 bytes lower",
        lambda s: once(s, "add     x6, x6, #15", "add     x6, x6, #31"),
        lambda p, w: once(p, ".addImm false 0x00f#12 0x06#5 0x06#5,", ".addImm false 0x01f#12 0x06#5 0x06#5,"),
        "prologue_a"),
    "no-sp-restore": (
        "a skipped SP restore: `add sp, sp, x6` is deleted",
        lambda s: once(s, "        add     sp, sp, x6\n", ""),
        drop_sp_restore,
        "epilogue"),
    "window-63": (
        "the local window 64 -> 63: `movi v30.4s, #64` becomes `#63`",
        lambda s: once(s, "movi    v30.4s, #64", "movi    v30.4s, #63"),
        lambda p, w: once(p, ".movi4s 0x0#2 0x40#8 0x1e#5,", ".movi4s 0x0#2 0x3f#8 0x1e#5,"),
        "constants"),
    "cmgt-window": (
        "`cmge v5.4s, v30.4s, v5.4s` -> `cmgt` (64 > |d|: the same function as window-63; not an admitted encoding)",
        lambda s: once(s, "cmge    v5.4s, v30.4s, v5.4s", "cmgt    v5.4s, v30.4s, v5.4s"),
        unsupported_at(63),
        "col_body"),
    "cmgt-seg": (
        "`cmge v7.4s, v4.4s, #0` -> `cmgt` (seg_j > 0: shared columns are denied; not an admitted encoding)",
        lambda s: once(s, "cmge    v7.4s, v4.4s, #0", "cmgt    v7.4s, v4.4s, #0"),
        unsupported_at(56),
        "col_body"),
    "no-frame": (
        "the scratch is used without lowering SP: x7 = sp - 8 Lq, SP untouched (three words). Footprint, values "
        "and return are as before; only the stack clauses of the law tell it from the real cell",
        lambda s: once(once(once(s, "sub     sp, sp, x6", "sub     x7, sp, x6"), "mov     x7, sp", "mov     x7, x7"),
                       "        add     sp, sp, x6\n", "        mov     x6, x6\n"),
        lambda p, w: once(once(once(p, ".subExt 0x06#5 0x0#3 0x1f#5 0x1f#5,", ".subExt 0x06#5 0x0#3 0x1f#5 0x07#5,"),
                               ".addImm false 0x000#12 0x1f#5 0x07#5,", ".orrShift 0x07#5 0x00#6 0x1f#5 0x07#5,"),
                          ".addExt 0x06#5 0x0#3 0x1f#5 0x1f#5,", ".orrShift 0x06#5 0x00#6 0x1f#5 0x06#5,"),
        "prologue_a"),
    "pos-low-byte": (
        "the column's position cut to its low byte before the window test (two instructions added): wrong only where "
        "some pos >= 256, which neither the `\\ev` cases nor the bounded run reach (bias_mutant_evidence.py)",
        lambda s: once(once(s, "movi    v28.4s, #4", "movi    v28.4s, #4\n        movi    v27.4s, #0xff"),
                       "ld1     {v5.4s}, [x15], #16", "ld1     {v5.4s}, [x15], #16\n        and     v5.16b, v5.16b, v27.16b"),
        None,          # the layout changes: no one-line adaptation of the proof; the pinned proof must reject it
        None),
}


def committed_words():
    cell = prove.cell_hook(PKG, COL, TIER)
    a = cell.index("def words")
    return cell, [int(x, 16) for x in re.findall(r"0x[0-9a-f]{8}", cell[a:cell.index("]", a)])]


def assemble(text, tmp, name):
    s, o, b = tmp / f"{name}.s", tmp / f"{name}.o", tmp / f"{name}.bin"
    s.write_text(text)
    subprocess.run(["as", *[f"-I{d}" for d in INCLUDES], "-o", o, s], check=True)
    subprocess.run(["objcopy", "-O", "binary", "-j", ".text", o, b], check=True)
    d = b.read_bytes()
    return [struct.unpack("<I", d[i:i + 4])[0] for i in range(0, len(d), 4)]


def write_words():
    _, committed = committed_words()
    src = SRC.read_text()
    lines = ["# Generated by bias_mutants.py --assemble from proto/mayaz.ilk/impl/aarch64/bias.s. One mutant per line."]
    with tempfile.TemporaryDirectory(prefix="bias-mutants-") as tmp:
        tmp = Path(tmp)
        if assemble(src, tmp, "orig") != committed:
            print("FAIL the unmutated bias.s does not assemble to the committed cell words (run ilk/a64cell.py)")
            return 1
        for name, (_, edit, _, _) in MUTANTS.items():
            ws = assemble(edit(src), tmp, name)
            assert ws != committed
            lines.append(name + " " + " ".join(f"{w:08x}" for w in ws))
    WORDS.write_text("\n".join(lines) + "\n")
    print(f"wrote {WORDS.relative_to(REPO)} ({len(MUTANTS)} mutants; the unmutated source equals the committed words)")
    return 0


def lean_errors(lake, text, segs, tmp, name):
    """[(source file name or tag, source line)] of Lean's errors on one generated file, in order."""
    gen = tmp / f"{name}.lean"
    gen.write_text(text)
    r = subprocess.run([lake, "env", "lean", gen], cwd=prove.LEAN_DIR, capture_output=True, text=True)
    out = []
    for m in re.finditer(rf"{re.escape(str(gen))}:(\d+):\d+: error", r.stdout + r.stderr):
        n = int(m.group(1))
        for start, src, first in reversed(segs):
            if n >= start:
                out.append((getattr(src, "name", str(src)), n - start + first))
                break
    return r.returncode, out


def theorem_at(proof_text, line):
    name = None
    for i, ln in enumerate(proof_text.split("\n"), 1):
        if i > line:
            break
        m = re.match(r"theorem\s+([\w']+)", ln)
        if m:
            name = m.group(1)
    return name


def check():
    lake = prove.find_tool("lake")
    if not lake or not WORDS.is_file():
        print("bias_mutants: " + ("no bias_mutants.words.txt (run --assemble on an AArch64 host)" if lake else "Lean not found"),
              file=sys.stderr)
        return 2
    b = subprocess.run([lake, "build"], cwd=prove.LEAN_DIR, capture_output=True, text=True)
    if b.returncode:
        print(b.stdout + b.stderr)
        return 2
    cell, _ = committed_words()
    a = cell.index("def words")
    words = dict(ln.split(" ", 1) for ln in WORDS.read_text().splitlines() if ln and not ln.startswith("#"))
    proof = PROOF.read_text()
    real_hook, bad = prove.cell_hook, 0
    with tempfile.TemporaryDirectory(prefix="bias-mutants-") as tmp:
        tmp = Path(tmp)
        for name, (what, _, adapt, expect) in MUTANTS.items():
            ws = ", ".join("0x" + w for w in words[name].split())
            mutant_cell = cell[:a] + "def words : List (BitVec 32) := [\n  " + ws + "\n" + cell[cell.index("]", a):]
            prove.cell_hook = lambda *_: mutant_cell
            try:
                got = {}
                ws_int = [int(w, 16) for w in words[name].split()]
                variants = [("committed", proof)] + ([("adapted", adapt(proof, ws_int))] if adapt else [])
                for variant, ptext in variants:
                    pfile = tmp / f"bias{prove.EXT}"
                    pfile.write_text(ptext)
                    text, segs, _, _ = prove.assemble(PKG, COL, TIER, pfile)
                    rc, errs = lean_errors(lake, text, segs, tmp, f"{name}-{variant}")
                    where = [theorem_at(ptext, ln) for src, ln in errs if src == pfile.name]
                    got[variant] = (rc, where)
            finally:
                prove.cell_hook = real_hook
            ok = got["committed"][0] != 0 and got["committed"][1][:1] == ["insts_ok"]
            line = f"committed proof: fails first in `{(got['committed'][1] or ['?'])[0]}`"
            if adapt:
                ok = ok and (got["adapted"][0] != 0 and got["adapted"][1][:1] == [expect]
                             and "insts_ok" not in got["adapted"][1])
                line += (f";  proof with the mutant's insts: fails first in "
                         f"`{(got['adapted'][1] or ['nothing'])[0]}` (expected `{expect}`)")
            bad += not ok
            print(f"{'REJECTED' if ok else 'UNEXPECTED'}  {name}: {what}\n    {line}")
    print(f"bias_mutants: {len(MUTANTS) - bad}/{len(MUTANTS)} mutants rejected as expected")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(write_words() if "--assemble" in sys.argv[1:] else check())
