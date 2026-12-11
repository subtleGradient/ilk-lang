"""gather_bounded: earn `bounded` for gather/aarch64, and measure which mutants the tests catch.

    tools/ilk-remote cake --fetch proto/dllm.ilk/laws/gather_bounded.result.json -- ilk-python proto/dllm.ilk/laws/gather_bounded.py
    (aarch64; never gold: minutes.)

The steps are ilk/bounded/bounded.py's; the domain's loops are gather_bounded.c's."""
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk" / "bounded"))
import bounded  # noqa: E402

DOMAIN = ("R in 0..3, ldy in n..n+9, every cols in [0,ldx)^n, for ldx in 1..6 with n in 0..6 and ldx in {1,2} with n in 7..12 "
          "(x holds one fixed, distinct word per cell); and every 32-bit word once as an x value (R=1, n=ldx=ldy=1024, cols = "
          "identity). Each case with its arrays against an unmapped page above, then below")
PORT = ["rand 4000: R ∈ {1, 2, 3}; n ∈ {1, 2, 3, 4, 5, 6, 12}; ldx ∈ {1, 2, 6}; p ∈ {0, 1, 4, 9}; ldy = n + p; cols ~ ints(0, 0) · tol abs 0, rel 0",
        "rand 4000: R ∈ {1, 2, 3}; n ∈ {1, 2, 3, 4, 5, 6, 12}; ldx = 6; p ∈ {0, 1, 4, 9}; ldy = n + p; cols ~ ints(0, 5) · tol abs 0, rel 0"]
MUTANTS = {
    "pad-one-too-many": {
        "why": "plausible slip: the pad loop stops on > instead of >=, so each row gets one zero past ldy",
        "edits": [("subs F l g\nb.c ge L4\n", "subs F l g\nb.c gt L4\n")], "expect": ("caught", "caught")},
    "no-empty-guard": {
        "why": "plausible slip: the test before the row loop is missing, so R = 0 still writes a row",
        "edits": [("movz h\nsubs F h d\nb.c ge L5\n", "movz h\n"), ("L5:\nret E\n", "ret E\n")], "expect": ("slips", "caught")},
    "t-in-register-t": {
        "why": "plausible slip in this syntax: the counter t is kept in the register spelled t, which is x19 (callee-saved)",
        "edits": [("movz l\n", "movz t\n"), ("subs F l e\n", "subs F t e\n"), ("ldr.wr m c l 3 1\n", "ldr.wr m c t 3 1\n"),
                  ("str.wr m j l 3 1\nadd.i l l 1\n", "str.wr m j t 3 1\nadd.i t t 1\n"), ("subs F l g\n", "subs F t g\n"),
                  ("str.wr F j l 3 1\nadd.i l l 1\n", "str.wr F j t 3 1\nadd.i t t 1\n")], "expect": ("slips", "caught")},
    "cols-low-12-bits": {
        "why": "built to slip: the column index is cut to 12 bits, wrong only where some cols[t] >= 4096",
        "edits": [("ldr.wr m c l 3 1\n", "ldr.wr m c l 3 1\nand.i m m 1 0 11\n")], "expect": ("slips", "slips")},
}

if __name__ == "__main__":
    sys.exit(bounded.run(PKG, "gather", DOMAIN, MUTANTS, PORT))
