"""colscale_bounded: earn `bounded` for colscale/aarch64, and measure which mutants the tests catch.

    tools/ilk-remote cake --fetch proto/common.ilk/laws/colscale_bounded.result.json -- ilk-python proto/common.ilk/laws/colscale_bounded.py
    (aarch64; never gold: 17 min, and as long again for each mutant that slips through. `--quick`: the planted faults and the real cell only, without the blind mutants.)

The steps are ilk/bounded/bounded.py's; the domain's loops are colscale_bounded.c's. PLANTED below are this harness's
author's own faults: they show that the harness can see, and say nothing about the cell or about what tests miss. The
blind mutants of .tasks/task-lawdd-colscale-tests.md come from an agent that saw only the listing and the column's
contract. They go in colscale_blind.json, as {name: {"why": text, "edits": [[old, new], ...]}}, and DOMAIN and
colscale_bounded.c were committed before anyone here saw them."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk" / "bounded"))
import bounded  # noqa: E402

DOMAIN = ("R >= 1, L >= 1, ld >= c16 = ceil16(L), FPCR = 0, y and r apart. Shapes, with words drawn from a fixed seed: "
          "every R in 1..40, L in 1..130, ld in c16+{0..17,32,33}; every L in 1..1100 with R in {1,2,64} and every R in "
          "1..1100 with L in {1,16,17}, ld in c16+{0,16}; L in 2^k+{-1,0,1} for k in 11..22 with R in {1,2}, and R in "
          "2^k+{-1,0,1} for k in 11..18 with L in {1,17}, ld in c16+{0,16}; every R in 1..5, L in 1..200, ld in 2^k+{0,4096} "
          "for k in 13..36, each row between unmapped pages; (R,L) in {(1,2^31+1),(1,2^32+1),(2^32+1,1)}, ld = c16, words 1 "
          "and 1+2^-23. Values, with L = ld = 4096: every ordered pair of 4096 pool words in each of the 16 columns of a step; "
          "every 32-bit word once in y and once in r, against drawn partners; 2^26 exact ties and 2^26 products one unit "
          "beside a tie. Arrays against an unmapped page above and below")
PORT = ["rand 400: R ∈ {1, 2, 3, 40}; L ∈ {1, 15, 16, 17, 31, 33, 130}; p ∈ {0, 1, 5, 16}; ld = (L + 15) // 16 * 16 + p · tol abs 0, rel 6e-8"]
ROW_END = "cmp x5, x2\n"
PLANTED = {
    "planted:row-too-many": {
        "why": "the row loop ends on <= instead of <", "edits": [(ROW_END + "b.lt L1\n", ROW_END + "b.le L1\n")],
        "expect": ("caught", "caught")},
    "planted:wrong-quarter": {
        "why": "the last four columns of a step use the third register of r", "edits": [("fmul v3.4s, v3.4s, v7.4s\n", "fmul v3.4s, v3.4s, v6.4s\n")],
        "expect": ("caught", "caught")},
    "planted:step-too-many": {
        "why": "the column loop ends on <=, so it does one step too many when L is a multiple of 16",
        "edits": [("cmp x8, x3\nb.lt L2\n", "cmp x8, x3\nb.le L2\n")], "expect": ("caught", "caught")},
    "planted:column-in-x19": {
        "why": "the column counter is kept in x19, which is callee-saved",
        "edits": [("mov x8, #0\n", "mov x19, #0\n"), ("add x8, x8, #16\ncmp x8, x3\n", "add x19, x19, #16\ncmp x19, x3\n")], "expect": ("slips", "caught")},
    "planted:fmulx-one-lane-group": {
        "why": "FMULX for columns 12..15: differs from FMUL only for zero times infinity, where it gives 2",
        "edits": [("fmul v3.4s, v3.4s, v7.4s\n", ".inst 0x4e27dc63\n")], "expect": ("slips", "caught")},
    "planted:rows-compared-in-32-bits": {
        "why": "cmp w5, w2 ends the row loop: wrong only when R >= 2^31", "edits": [(ROW_END, ".inst 0x6b0200bf\n")],
        "expect": ("slips", "caught")},
}

if __name__ == "__main__":
    blind = HERE / "colscale_blind.json"
    mutants = dict(PLANTED)
    if blind.is_file() and "--quick" not in sys.argv:
        mutants |= {f"blind:{k}": v for k, v in json.loads(blind.read_text(encoding="utf-8")).items()}
    # The whole run takes 17 min, 15 of them part H's page faults. A timeout counts as caught, so it must be far above that.
    sys.exit(bounded.run(PKG, "colscale", DOMAIN, mutants, PORT, timeout=5400))
