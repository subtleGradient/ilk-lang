"""ln_bounded: earn `bounded` for ln/aarch64, measure its slack, and see which mutants the tests catch.

    tools/ilk-remote cake --fetch proto/mayaz.ilk/laws/ln_bounded.result.json -- ilk-python proto/mayaz.ilk/laws/ln_bounded.py
    (aarch64; never gold. `--quick`: without the blind mutants.)

The steps are ilk/bounded/float_cell.py's; the domain's loops are ln_bounded.c's. PLANTED are the harness author's own
faults; the blind ones go in ln_blind.json."""
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk" / "bounded"))
import float_cell  # noqa: E402

PIN = "27c14e5c3bb73530"                     # ilk/bounded/float_cell.{h,py}: `float_cell.py pin`
DOMAIN = ("L >= 1, ld >= c8 = ceil8(L), y and x apart. Every L in 1..40, ld in c8+{0..8,24}, b given and null; every L in 1..600,"
          " ld = c8, also with g up to 10.2; words N(0.5,3). 3,840,000 columns, each of one of 8 shapes (normal, uniform, two "
          "values, one outlier, ramp, alternating, cubed normal, sparse), spread 1e-12 to 1e17, |mean| up to 100 std, |x| < 1e18,"
          " with |g| <= 1.5 and |b| <= 1; one nonzero word at every row and column of a step, 1e-3 to 1e17; 100,096 constant "
          "columns up to 1000.1. Arrays against an unmapped page above and below. Judged at abs 1e-6 + rel 1e-6 on "
          "words N(0.5,3), abs 1e-7 + rel 4e-6 where std < 1e-4, constant columns abs 1e-6, all else abs 4e-6 + rel 4e-6; nowhere wider than \\ev")
PORT = ["rand 40: L ∈ {1, 7, 8, 9, 33}; p ∈ {0, 1, 5}; ld = (L + 7) // 8 * 8 + p; x ~ N(0.5, 3); g ~ U(0.5, 1.5); b ∈ {null, rand} · tol abs 1e-12, rel 6.1e-8",
        "rand 8: L ∈ {8}; ld = 8; x ~ N(1, 0.01); g ~ U(0.5, 1.5); b ∈ {null} · tol abs 1e-12, rel 6.1e-8"]
PLANTED = {
    "eps-high-half": {
        "why": 'the low half of eps is lost: 9.9607e-6 instead of 1e-5, which shows only where std is below about 0.01',
        "edits": [('movk w9, #50604\n', 'movk w9, #0\n')],
        "expect": ('slips', 'caught')},
    "no-correction-with-b": {
        "why": "columns 0..3 skip the mean's correction when b is given",
        "edits": [('ld1r {v7.4s}, [x14], #4\nfsub v4.4s, v4.4s, v16.4s\nfsub v5.4s, v5.4s, v17.4s\nfsub v4.4s, v4.4s, v20.4s\n', 'ld1r {v7.4s}, [x14], #4\nfsub v4.4s, v4.4s, v16.4s\nfsub v5.4s, v5.4s, v17.4s\n')],
        "expect": ('caught', 'caught')},
    "255-rows": {
        "why": "the last row isn't written",
        "edits": [('mov x11, #256\n', 'mov x11, #255\n')],
        "expect": ('caught', 'caught')},
}

if __name__ == "__main__":
    sys.exit(float_cell.run(PKG, "ln", DOMAIN, PLANTED, PORT, exh=None, pin=PIN))
