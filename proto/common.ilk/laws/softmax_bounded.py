"""softmax_bounded: earn `bounded` for softmax/aarch64, measure its slack, and see which mutants the tests catch.

    tools/ilk-remote cake --fetch proto/common.ilk/laws/softmax_bounded.result.json -- ilk-python proto/common.ilk/laws/softmax_bounded.py
    (aarch64; never gold. `--quick`: without the blind mutants.)

The steps are ilk/bounded/float_cell.py's; the domain's loops are softmax_bounded.c's. PLANTED are the harness author's own
faults; the blind ones go in softmax_blind.json."""
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk" / "bounded"))
import float_cell  # noqa: E402

PIN = "27c14e5c3bb73530"                     # ilk/bounded/float_cell.{h,py}: `float_cell.py pin`
DOMAIN = ("ld >= c16 = ceil16(L), s and r apart, every column's maximum finite. Every M in 0..40, L in 0..50, ld in "
          "c16+{0,1,5,16}; M in {64,100,300,576} with L in 1..80 and {96,571,576}; words N(0,4), 40% masked. Every M in 1..100 "
          "with L = ld = 128, the maximum at each row in turn, columns all equal, within a few ulps, with spreads 1e-3 to 1e38, "
          "offset to 1e6, one finite among masks, or every other key at an edge value of exp. Every float32 difference "
          " in [-104, -2^-26], in each of the 4 copies of exp (M = 48). 4,000,000 columns of 20 to 50 keys that bring "
          "the sum just past 2, 4 or 8 and then add keys just under half an ulp of it. 24,576 columns of 54 to 4096 "
          "keys, half with 1 to 8 keys at the top and the others near half an ulp of their sum, half nearly equal. Arrays against an unmapped page above and "
          "below. Weights judged at rel 8e-7 for d >= -16, 4.5e-6 to the clamp, 3e-7 below it, r at rel 2e-7; nowhere wider than \\ev")
PORT = ["rand 60: M ∈ {1, 2, 3, 40, 100}; L ∈ {1, 15, 16, 17, 33}; p ∈ {0, 1, 5}; ld = (L + 15) // 16 * 16 + p; s ~ Nmask(0, 4, 0.4) · tol abs 1e-45, rel 6.1e-8"]
PLANTED = {
    "no-empty-guard": {
        "why": "M = 0 isn't tested for",
        "edits": [('cbz x2, L5\n', '')],
        "expect": ('slips', 'caught')},
    "wrong-maximum": {
        "why": 'columns 8..11 subtract the maxima of columns 4..7',
        "edits": [('fsub v2.4s, v2.4s, v30.4s\n', 'fsub v2.4s, v2.4s, v29.4s\n')],
        "expect": ('caught', 'caught')},
    "float32-sum": {
        "why": "columns 0 and 1 round their sum to float32 at every row, as the whole cell did until 2026-12-11",
        "edits": [('fadd v8.2d, v8.2d, v4.2d\n', 'fadd v8.2d, v8.2d, v4.2d\nfcvtn v8.2s, v8.2d\nfcvtl v8.2d, v8.2s\n')],
        "expect": ('caught', 'caught')},
    "clamp-30.5": {
        "why": "the clamp is at -30.5: a masked key weighs 1e-13 instead of 1e-38, inside the abs 1e-7 allowed until 2026-12-11",
        "edits": [('.float -87.33654\n', '.float -30.5\n')],
        "expect": ('caught', 'caught')},
}

if __name__ == "__main__":
    sys.exit(float_cell.run(PKG, "softmax", DOMAIN, PLANTED, PORT, exh=None, pin=PIN))
