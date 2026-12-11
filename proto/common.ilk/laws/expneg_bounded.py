"""expneg_bounded: earn `bounded` for expneg/aarch64, measure its slack, and see which mutants the tests catch.

    tools/ilk-remote cake --fetch proto/common.ilk/laws/expneg_bounded.result.json -- ilk-python proto/common.ilk/laws/expneg_bounded.py
    (aarch64; never gold. `--quick`: without the blind mutants.)

The steps are ilk/bounded/float_cell.py's; the domain's loops are expneg_bounded.c's. PLANTED are the harness author's own
faults; the blind ones go in expneg_blind.json."""
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk" / "bounded"))
import float_cell  # noqa: E402

PIN = "27c14e5c3bb73530"                     # ilk/bounded/float_cell.{h,py}: `float_cell.py pin`
DOMAIN = ("n a multiple of 4, x <= 0, y and x apart. Every float32 x from -0 to -inf, and +0; every n in 0..1024 (8 draws each); "
          "every pair of an edge pool (zeros, the subnormal border, the clamp and 64 floats either side, every range-reduction "
          "boundary and 3 floats either side, -FLT_MAX, -inf) in each of the 4 lanes. Arrays against an unmapped page above and "
          "below. Judged at \\ev's tolerances: rel 3e-7 from -87.33654 up, abs 1e-38 + rel 3e-7 below")
PORT = ["rand 20: n ∈ {4, 64, 4096}; x ~ U(-200, 0) · tol abs 1e-45, rel 6.1e-8"]
PLANTED = {
    "c2-sign": {
        "why": 'the second part of ln 2 is added instead of subtracted',
        "edits": [('.float -0.00021219444\n', '.float 0.00021219444\n')],
        "expect": ('caught', 'caught')},
    "step-too-many": {
        "why": 'the loop goes on at n = 0, so it does one step more',
        "edits": [('b.gt L1\n', 'b.ge L1\n')],
        "expect": ('caught', 'caught')},
    "clamp-87.6": {
        "why": "the clamp is at -87.6: results below it are 0.77 of the law's 1.2e-38, inside today's abs 1e-38",
        "edits": [('.float -87.33654\n', '.float -87.6\n')],
        "expect": ('slips', 'slips')},
}

if __name__ == "__main__":
    sys.exit(float_cell.run(PKG, "expneg", DOMAIN, PLANTED, PORT, exh='C', pin=PIN))
