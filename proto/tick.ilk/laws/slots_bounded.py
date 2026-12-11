"""slots_bounded: earn `bounded` for slots/aarch64 (and, once the domain is frozen, measure which mutants the tests catch).

    tools/ilk-remote cake --fetch proto/tick.ilk/laws/slots_bounded.result.json -- ilk-python proto/tick.ilk/laws/slots_bounded.py
    (aarch64; never gold: minutes.)

The steps are ilk/bounded/bounded.py's; the domain's loops are slots_bounded.c's (test code: tick's server is listings
only). MUTANTS is empty on purpose: the mutants are written blind, by someone who has not seen this domain, once it is
frozen (task-tick-a64)."""
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk" / "bounded"))
import bounded  # noqa: E402

DOMAIN = ("A: every table of n = 0..8 slots, every mode in {0, 1, 2, 3}; B: n = 1024 and every 32-bit word once as a mode; C: n = 65600 with "
          "mode 2 at every k-th slot and 1 elsewhere, k = 1..64. Each case with its arrays against an unmapped page above, then below")
PORT = ["rand 40: n ∈ {1, 2, 3, 4, 8, 100, 1000, 65600}; tbl ~ ints(0, 3) · tol abs 0, rel 0"]
MUTANTS: dict = {}

if __name__ == "__main__":
    sys.exit(bounded.run(PKG, "slots", DOMAIN, MUTANTS, PORT))
