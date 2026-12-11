"""gelu_bounded: earn `bounded` for gelu/aarch64, measure its slack, and see which mutants the tests catch.

    tools/ilk-remote cake --fetch proto/common.ilk/laws/gelu_bounded.result.json -- ilk-python proto/common.ilk/laws/gelu_bounded.py
    (aarch64; never gold. `--quick`: without the blind mutants.)

The steps are ilk/bounded/float_cell.py's; the domain's loops are gelu_bounded.c's. PLANTED are the harness author's own
faults; the blind ones go in gelu_blind.json."""
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk" / "bounded"))
import float_cell  # noqa: E402

PIN = "27c14e5c3bb73530"                     # ilk/bounded/float_cell.{h,py}: `float_cell.py pin`
DOMAIN = ("n a multiple of 4, x finite, y and x apart. Every finite float32 x; every n in 0..1024 (8 draws each); every pair of "
          "an edge pool (zeros, the subnormal border, powers of two, the knees of erfc and of exp's clamp, +-FLT_MAX, and 4 "
          "floats either side of each) in each of the 4 lanes. Arrays against an unmapped page above and below. Judged per range "
          "of x, from abs 2e-38 + rel 5.5e-7 at x >= -1 to abs 1e-37 + rel 1.5e-5 below -10; nowhere wider than \\ev")
PORT = ["rand 20: n ∈ {4, 64, 4096}; x ~ N(0, 4) · tol abs 1e-45, rel 6.1e-8"]
PLANTED = {
    "c3-digit": {
        "why": 'one digit of a coefficient: 0.09678418 -> 0.09678518',
        "edits": [('.float 0.09678418\n', '.float 0.09678518\n')],
        "expect": ('caught', 'caught')},
    "x19": {
        "why": 'x19, callee-saved, is cleared',
        "edits": [('L2:\nret\n', 'L2:\nmov x19, #0\nret\n')],
        "expect": ('caught', 'caught')},
    "two-plus-erfc": {
        "why": '2 + erfc instead of 2 - erfc for x >= 0',
        "edits": [('fsub v2.4s, v2.4s, v3.4s\n', 'fadd v2.4s, v2.4s, v3.4s\n')],
        "expect": ('caught', 'caught')},
}

if __name__ == "__main__":
    sys.exit(float_cell.run(PKG, "gelu", DOMAIN, PLANTED, PORT, exh='C', pin=PIN))
