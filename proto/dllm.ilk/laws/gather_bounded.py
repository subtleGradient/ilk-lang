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
        "edits": [("cmp x11, x6\nb.ge L4\n", "cmp x11, x6\nb.gt L4\n")], "expect": ("caught", "caught")},
    "no-empty-guard": {
        "why": "plausible slip: the test before the row loop is missing, so R = 0 still writes a row",
        "edits": [("mov x7, #0\ncmp x7, x3\nb.ge L5\n", "mov x7, #0\n"), ("L5:\nret\n", "ret\n")], "expect": ("slips", "caught")},
    "t-in-register-t": {
        "why": "plausible slip in the one-letter syntax this was written in, where x19 was spelled t: the counter t is kept in x19 (callee-saved)",
        "edits": [("mov x11, #0\n", "mov x19, #0\n"), ("cmp x11, x4\n", "cmp x19, x4\n"), ("ldr w12, [x2, x11, lsl #2]\n", "ldr w12, [x2, x19, lsl #2]\n"),
                  ("str w12, [x9, x11, lsl #2]\nadd x11, x11, #1\n", "str w12, [x9, x19, lsl #2]\nadd x19, x19, #1\n"), ("cmp x11, x6\n", "cmp x19, x6\n"),
                  ("str wzr, [x9, x11, lsl #2]\nadd x11, x11, #1\n", "str wzr, [x9, x19, lsl #2]\nadd x19, x19, #1\n")], "expect": ("slips", "caught")},
    "cols-low-12-bits": {
        "why": "built to slip: the column index is cut to 12 bits, wrong only where some cols[t] >= 4096",
        "edits": [("ldr w12, [x2, x11, lsl #2]\n", "ldr w12, [x2, x11, lsl #2]\nand x12, x12, #0xfff\n")], "expect": ("slips", "slips")},
}

if __name__ == "__main__":
    sys.exit(bounded.run(PKG, "gather", DOMAIN, MUTANTS, PORT))
