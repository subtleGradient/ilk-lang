#!/usr/bin/env python3
"""The four mutants of `dllm:gather/aarch64` that `ilk prove` must reject (stdlib; .tasks/task-lawdd-gather-proof.md).

    tools/ilk-remote cake -- ilk-python ilk/lean/test/gather_mutants.py     (tosh: python3; Lean, so never gold)

The mutants are the cell task's, taken from where it wrote them: MUTANTS in proto/dllm.ilk/laws/gather_bounded.py,
each an edit of the listing's own lines. A listing is its words, so no assembler is needed (mclist reads them).
Whether `\\ev` and the bounded run also catch them is that script's table: only `cols-low-12-bits` slips past both.

Each mutant is checked twice, with the generated file built the way `ilk prove` builds it:

  committed  the committed proof against the mutant's words. It must fail first at `insts_ok`: the proof is pinned
             to the words it was written for, so any change to the cell is rejected.
  repaired   the proof repaired as far as an honest author could take it for the mutant: its decoded list (`insts`,
             written here by a small decoder and checked by `insts_ok`'s `rfl`), and the bookkeeping the edit moves
             (cut addresses, a block's instruction count, a register's name). REPAIRS says what each one changes.
             `insts_ok` must pass, and the theorems that fail must be exactly the expected ones: the blocks whose
             claim the mutant makes false. This shows the rejection is about what the cell does, not only its hash.

Exit 0: all eight rejections are as expected. Nothing here is evidence FOR the cell; it tests that the proof has teeth.
"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ILK = HERE.parent.parent
REPO = ILK.parent
PKG, COL, TIER = REPO / "proto" / "dllm.ilk", "gather", "aarch64"
sys.path[:0] = [str(ILK), str(ILK / "mc"), str(ILK / "bounded"), str(PKG / "laws"), str(HERE)]
import bias_mutants  # noqa: E402  (lean_errors, theorem_at)
import bounded  # noqa: E402
import gather_bounded  # noqa: E402  (the mutants)
import mclist  # noqa: E402
import prove  # noqa: E402

LISTING = PKG / "impl" / TIER / f"{COL}.ilk.a64.htm"
PROOF = PKG / "impl" / TIER / f"{COL}{prove.EXT}"


def decode(w: int) -> str:
    """One word as the proof's `insts` spells it: the eleven encodings these mutants use. Not trusted: `insts_ok`
    compares the result with the model's decoder by `rfl`, so a slip here shows up as an unexpected failure there."""
    f = lambda hi, lo: (w >> lo) & ((1 << (hi - lo + 1)) - 1)   # noqa: E731
    r = lambda lo: f"0x{f(lo + 4, lo):02x}#5"                   # noqa: E731
    if w & 0xff800000 == 0xd2800000:
        return f".movz true 0x{f(22, 21):x}#2 0x{f(20, 5):04x}#16 {r(0)}"
    if w & 0xff200000 == 0xeb000000 and f(23, 22) == 0:
        return f".subsShift {r(16)} 0x{f(15, 10):02x}#6 {r(5)} {r(0)}"
    if w & 0xff200000 == 0x8b000000 and f(23, 22) == 0:
        return f".addShift {r(16)} 0x{f(15, 10):02x}#6 {r(5)} {r(0)}"
    if w & 0xff000010 == 0x54000000:
        return f".bCond 0x{f(23, 5):05x}#19 0x{f(3, 0):x}#4"
    if w & 0xffe08000 == 0x9b000000:
        return f".madd {r(16)} {r(10)} {r(5)} {r(0)}"
    if w & 0xffe0ec00 == 0xb8606800:
        return f".ldrW {r(16)} {'true' if f(12, 12) else 'false'} {r(5)} {r(0)}"
    if w & 0xffe0ec00 == 0xb8206800:
        return f".strW {r(16)} {'true' if f(12, 12) else 'false'} {r(5)} {r(0)}"
    if w & 0xff800000 == 0x91000000:
        return f".addImm {'true' if f(22, 22) else 'false'} 0x{f(21, 10):03x}#12 {r(5)} {r(0)}"
    if w & 0xff800000 == 0x92000000:
        return f".andImm {'true' if f(22, 22) else 'false'} 0x{f(21, 16):02x}#6 0x{f(15, 10):02x}#6 {r(5)} {r(0)}"
    if w & 0xfc000000 == 0x14000000:
        return f".b 0x{f(25, 0):07x}#26"
    if w & 0xfffffc1f == 0xd65f0000:
        return f".ret {r(5)}"
    raise ValueError(f"gather_mutants: no spelling for word {w:08x}")


def with_insts(proof: str, words) -> str:
    a = proof.index("def insts : List Inst := [")
    b = proof.index("\n]\n", a)
    body = ",\n".join(f"  {decode(w)}" for w in words)
    return proof[:a] + "def insts : List Inst := [\n" + body + proof[b:]


def once(text, old, new):
    assert text.count(old) == 1, f"expected exactly one {old!r}, found {text.count(old)}"
    return text.replace(old, new)


def move_cuts(proof: str, shift) -> str:
    """Every cut address `base + N#64` of the proof, moved by shift(N) bytes."""
    return re.sub(r"base \+ (\d+)#64", lambda m: f"base + {shift(int(m.group(1)))}#64", proof)


def block_length(proof: str, theorem: str, old: int, new: int) -> str:
    k = proof.index(f"theorem {theorem} ")
    e = proof.index(f" {old} s", k)
    assert e - k < 900, f"{theorem}'s statement moved"
    return proof[:e] + f" {new} s" + proof[e + len(f" {old} s"):]


def repair_guard(p, ws):
    # two words fewer at the top: every later cut is 8 bytes earlier, and `entry_go` is the one `movz` that is left
    p = move_cuts(with_insts(p, ws), lambda n: n - 8 if n else 0)
    return block_length(p, "entry_go", 3, 1)


def repair_x19(p, ws):
    # the counter's invariants follow it from x11 to x19
    out = with_insts(p, ws).replace("s.getX 11#5", "s.getX 19#5")
    assert out.count("s.getX 19#5") > 10
    return out


def repair_and(p, ws):
    # one word more after word 10: the cuts past it are 4 bytes later, `copy_step` is eight instructions, and its
    # rule list gets AND's lemma and the immediate's mask (a closed fact, its own theorem so a slip in it is seen)
    p = move_cuts(with_insts(p, ws), lambda n: n + 4 if n > 40 else n)
    p = block_length(p, "copy_step", 7, 8)
    mask = ("theorem mask_fff : decodeBitMasks true 0x0b#6 0x00#6 true = "
            "some (0x0000000000000fff#64, 0x0000000000000fff#64) := rfl\n\n")
    p = once(p, "-- One chosen column (t < n)", mask + "-- One chosen column (t < n)")
    k = p.index("theorem copy_step ")
    old = "exec_subsShift, exec_bCond, exec_ldrW, exec_strW, exec_addImm, exec_b, hc, e2,"
    e = p.index(old, k)
    return p[:e] + "exec_andImm, mask_fff, " + p[e:]


# name: (the repair, what it changes, the theorems that must fail and no others, why those)
REPAIRS = {
    "pad-one-too-many": (
        lambda p, ws: with_insts(p, ws), "`insts` only",
        {"pad_step", "pad_done"},
        "neither block of the pad loop can be run: no rule decides `b.gt`. `pad_done` is the one whose claim is false "
        "(at t = ldy the mutant stores once more, past the row)"),
    "no-empty-guard": (
        repair_guard, "`insts`, the cuts 8 bytes earlier, `entry_go` one instruction",
        {"entry_skip"},
        "with R = 0 the mutant does not go to the return: it writes a row"),
    "t-in-register-t": (
        repair_x19, "`insts`, and the counter's invariants moved from x11 to x19",
        {"keeps_x"},
        "every block lemma goes through, and so does the footprint and the functional law; what fails is the return "
        "clause: x19 is a destination"),
    "cols-low-12-bits": (
        repair_and, "`insts`, the cuts past word 10 four bytes later, `copy_step` eight instructions with AND's rules",
        {"copy_step"},
        "the second load's address is no longer the one `pre` bounds, so it cannot be shown to be inside x, nor the "
        "stored word to be `gword`"),
}


def check():
    lake = prove.find_tool("lake")
    if not lake:
        print("gather_mutants: Lean not found", file=sys.stderr)
        return 2
    b = subprocess.run([lake, "build"], cwd=prove.LEAN_DIR, capture_output=True, text=True)
    if b.returncode:
        print(b.stdout + b.stderr)
        return 2
    cell = prove.cell_hook(PKG, COL, TIER)
    a = cell.index("def words")
    committed = [int(x, 16) for x in re.findall(r"0x[0-9a-f]{8}", cell[a:cell.index("]", a)])]
    if list(mclist.read_listing(LISTING.read_text(encoding="utf-8"), LISTING).words) != committed:
        print("FAIL the committed listing's words are not the cell's Lean words (run ilk/a64cell.py)")
        return 1
    proof = PROOF.read_text()
    real_hook, bad = prove.cell_hook, 0
    with tempfile.TemporaryDirectory(prefix="gather-mutants-") as tmp:
        tmp = Path(tmp)
        # the decoder and the splice are sound on the real cell: the proof with a regenerated `insts` still checks
        pfile = tmp / f"{COL}{prove.EXT}"
        pfile.write_text(with_insts(proof, committed))
        text, segs, _, _ = prove.assemble(PKG, COL, TIER, pfile)
        rc, errs = bias_mutants.lean_errors(lake, text, segs, tmp, "unmutated")
        if rc or errs:
            print(f"FAIL the unmutated proof with a regenerated `insts` does not check: {errs}")
            return 1
        print("ok        unmutated: the proof with `insts` regenerated by this script's decoder checks")
        for name, spec in gather_bounded.MUTANTS.items():
            repair, changes, expect, why = REPAIRS[name]
            ws = list(mclist.read_listing(bounded.mutate(LISTING, spec["edits"]), LISTING).words)
            assert ws != committed
            lean_ws = ", ".join(f"0x{w:08x}" for w in ws)
            mutant_cell = cell[:a] + "def words : List (BitVec 32) := [\n  " + lean_ws + "\n" + cell[cell.index("]", a):]
            prove.cell_hook = lambda *_: mutant_cell
            try:
                got = {}
                for variant, ptext in (("committed", proof), ("repaired", repair(proof, ws))):
                    pfile.write_text(ptext)
                    text, segs, _, _ = prove.assemble(PKG, COL, TIER, pfile)
                    rc, errs = bias_mutants.lean_errors(lake, text, segs, tmp, f"{name}-{variant}")
                    where = [bias_mutants.theorem_at(ptext, ln) for src, ln in errs if src == pfile.name]
                    got[variant] = (rc, where, len(errs) - len(where))
            finally:
                prove.cell_hook = real_hook
            (rc1, w1, _), (rc2, w2, other2) = got["committed"], got["repaired"]
            ok = rc1 != 0 and w1[:1] == ["insts_ok"] and rc2 != 0 and set(w2) == expect
            bad += not ok
            print(f"{'REJECTED' if ok else 'UNEXPECTED'}  {name}: {spec['why']}\n"
                  f"    committed proof: fails first in `{(w1 or ['?'])[0]}`\n"
                  f"    repaired ({changes}): fails in {sorted(set(w2)) or 'nothing'} "
                  f"(expected {sorted(expect)}){f', and {other2} error(s) outside the proof file' if other2 else ''}\n"
                  f"    why there: {why}")
    n = len(gather_bounded.MUTANTS)
    print(f"gather_mutants: {n - bad}/{n} mutants rejected as expected")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(check())
