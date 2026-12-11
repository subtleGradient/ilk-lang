"""rope_bounded: earn `bounded` for rope/aarch64, measure its slack, and see which mutants the tests catch.

    tools/ilk-remote cake --fetch proto/mayaz.ilk/laws/rope_bounded.result.json -- ilk-python proto/mayaz.ilk/laws/rope_bounded.py
    (aarch64; never gold. `--quick`: without the blind mutants.)

The steps are ilk/bounded/float_cell.py's; the domain's loops are rope_bounded.c's. PLANTED are the harness author's own
faults; the blind ones go in rope_blind.json."""
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk" / "bounded"))
import float_cell  # noqa: E402

PIN = "27c14e5c3bb73530"                     # ilk/bounded/float_cell.{h,py}: `float_cell.py pin`
DOMAIN = ("L >= 1, ld >= c8 = ceil8(L), x apart from cs and sn. Every L in 1..40, ld in c8+{0..8,24}; every L in 1..600, ld = c8;"
          " x ~ N(0,1), cs, sn ~ U(-1,1). 262,144,000 outputs with |x| <= 8, subnormal x and near cancellation included, at drawn"
          " angles, at positions 0..511 and 32 wavelengths, and at uniform cs, sn; quarter turns of any finite words. Arrays "
          "against an unmapped page above and below. Judged at \\ev's tolerance, abs 7e-7, where |x| is \\ev's; abs 1.2e-6 for |x| <= 8; quarter turns abs 2e-38")
PORT = ["rand 40: L ∈ {1, 7, 8, 9, 33}; p ∈ {0, 1, 5}; ld = (L + 7) // 8 * 8 + p; cs ~ U(-1, 1); sn ~ U(-1, 1) · tol abs 1e-15, rel 6.1e-8"]
PLANTED = {
    "seven-heads": {
        "why": "the last head isn't turned",
        "edits": [('cmp x6, #8\n', 'cmp x6, #7\n')],
        "expect": ('caught', 'caught')},
    "sign": {
        "why": 'columns 4..7 turn the other way in one output',
        "edits": [('fmls v17.4s, v3.4s, v7.4s\n', 'fmla v17.4s, v3.4s, v7.4s\n')],
        "expect": ('caught', 'caught')},
    "step-too-many": {
        "why": 'the column loop ends on <=',
        "edits": [('cmp x12, x3\nb.lt L3\n', 'cmp x12, x3\nb.le L3\n')],
        "expect": ('caught', 'caught')},
}

if __name__ == "__main__":
    sys.exit(float_cell.run(PKG, "rope", DOMAIN, PLANTED, PORT, exh=None, pin=PIN))
