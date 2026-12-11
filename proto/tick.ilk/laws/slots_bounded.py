"""slots_bounded: earn `bounded` for slots/aarch64 (and, once the domain is frozen, measure which mutants the tests catch).

    tools/ilk-remote cake --fetch proto/tick.ilk/laws/slots_bounded.result.json -- ilk-python proto/tick.ilk/laws/slots_bounded.py
    (aarch64; never gold: minutes.)

The steps are ilk/bounded/bounded.py's; the domain's loops are slots_bounded.c's (test code: tick's server is listings
only). MUTANTS are the eight blind mutants of proto/tick.ilk/blind/slots/mutants.txt (sealed on master before they were
unsealed here), translated line for line: each `why` is the author's heading, each edit the author's before/after."""
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk" / "bounded"))
import bounded  # noqa: E402

DOMAIN = ("A: every table of n = 0..8 slots, every mode in {0, 1, 2, 3}; B: n = 1024 and every 32-bit word once as a mode; C: n = 65600 with "
          "mode 2 at every k-th slot and 1 elsewhere, k = 1..64. Each case with its arrays against an unmapped page above, then below")
PORT = ["rand 40: n ∈ {1, 2, 3, 4, 8, 100, 1000, 65600}; tbl ~ ints(0, 3) · tol abs 0, rel 0"]
MUTANTS: dict = {
    'S1-inclusive-bound': {"why": 'Inclusive loop bound',
        "edits": [('b.cs L2\n', 'b.hi L2\n')]},
    'S2-one-based-counter': {"why": 'One-based slot counter',
        "edits": [('mov x12, #0\n', 'mov x12, #1\n')]},
    'S3-stride-twice': {"why": 'Stride counted twice',
        "edits": [('add x10, x10, #4\n', 'add x10, x10, #16\n')]},
    'S4-byte-load-of-mode': {"why": "Byte load of the mode. Arm has no `ldrb w13, [x0, x10, lsl #2]` (GNU as: invalid shift amount), so this is the author's own stated fallback: `ldrb w13, [x0, x10]` with x10 stepped by 16",
        "edits": [('ldr w13, [x0, x10, lsl #2]\nadd x10, x10, #4\n', 'ldrb w13, [x0, x10]\nadd x10, x10, #16\n')]},
    'S5-count-connected': {"why": 'Counting connected instead of serving',
        "edits": [('cmp w13, #2\nb.ne L1\n', 'cmp w13, #0\nb.eq L1\n')]},
    'S6-half-word-store': {"why": 'Half-word store of the count. Our table has no STRH (register), so the word GNU as makes for `strh w11, [x1, xzr]` is written as .inst',
        "edits": [('str w11, [x1, xzr]\n', '.inst 0x783f682b\n')]},
    'S7-doubleword-store': {"why": 'Doubleword store of the count',
        "edits": [('str w11, [x1, xzr]\n', 'str x11, [x1, xzr]\n')]},
    'S8-bound-on-wrong-index': {"why": 'Loop bound tested on the wrong index',
        "edits": [('cmp x12, x2\n', 'cmp x10, x2\n')]},
}

if __name__ == "__main__":
    sys.exit(bounded.run(PKG, "slots", DOMAIN, MUTANTS, PORT))
