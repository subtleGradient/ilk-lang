"""geglu_bounded: earn `bounded` for geglu/aarch64, measure its slack, and see which mutants the tests catch.

    tools/ilk-remote cake --fetch proto/mayaz.ilk/laws/geglu_bounded.result.json -- ilk-python proto/mayaz.ilk/laws/geglu_bounded.py
    (aarch64; never gold. `--quick`: without the blind mutants.)

The steps are ilk/bounded/float_cell.py's; the domain's loops are geglu_bounded.c's. PLANTED are the harness author's own
faults; the blind ones go in geglu_blind.json."""
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk" / "bounded"))
import float_cell  # noqa: E402

PIN = "27c14e5c3bb73530"                     # ilk/bounded/float_cell.{h,py}: `float_cell.py pin`
DOMAIN = ("L >= 1, ld >= c4 = ceil4(L), g and gu apart, gu finite, |b| <= 128 and |a b| < FLT_MAX for a = gu[j], b = gu[j+384]. "
          "Every L in 1..40, ld in c4+{0..5,16,17}; every L in 1..600, ld = c4; words N(0,3), N(0,10) or N(0,30). Every finite "
          "float32 once as a, beside a drawn b. Every pair of 512 edge words a and 384 edge words b in each of the 4 lanes. "
          "Arrays against an unmapped page above and below. Judged per range of a, from abs 3e-36 + rel 6e-7 at a >= -1 to abs 1.3e-35 + rel 1.5e-5 below -10; nowhere wider than \\ev")
PORT = ["rand 20: L ∈ {1, 3, 4, 5}; p ∈ {0, 1, 5}; ld = (L + 3) // 4 * 4 + p; gu ~ N(0, 3) · tol abs 1e-45, rel 6.1e-8"]
PLANTED = {
    "383-rows": {
        "why": "the last row isn't written",
        "edits": [('cmp x4, #384\n', 'cmp x4, #383\n')],
        "expect": ('caught', 'caught')},
    "gate-in-v8": {
        "why": 'the gate is loaded into v8, whose low half is callee-saved',
        "edits": [('ld1 {v1.4s}, [x7], #16\n', 'ld1 {v8.4s}, [x7], #16\n'), ('fmul v0.4s, v0.4s, v1.4s\n', 'fmul v0.4s, v0.4s, v8.4s\n')],
        "expect": ('caught', 'caught')},
    "clamp-40.5": {
        "why": "exp's clamp is at -40.5: the tail below a = -9 stops falling, inside the abs 3e-6 allowed until 2026-12-11",
        "edits": [('.float -87.33654\n', '.float -40.5\n')],
        "expect": ('caught', 'caught')},
}

if __name__ == "__main__":
    sys.exit(float_cell.run(PKG, "geglu", DOMAIN, PLANTED, PORT, exh=None, pin=PIN))
