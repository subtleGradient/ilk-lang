"""render_bounded: earn `bounded` for render/aarch64 (and, once the domain is frozen, measure which mutants the tests catch).

    tools/ilk-remote cake --fetch proto/tick.ilk/laws/render_bounded.result.json -- ilk-python proto/tick.ilk/laws/render_bounded.py
    (aarch64; never gold: minutes.)

The steps are ilk/bounded/bounded.py's; the domain's loops are render_bounded.c's (test code: tick's server is listings
only). MUTANTS is empty on purpose: the mutants are written blind, by someone who has not seen this domain, once it is
frozen (task-tick-a64)."""
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk" / "bounded"))
import bounded  # noqa: E402

DOMAIN = ("A: t = 1797000000 and every c in 0..2^17; B: c = 3 and every t in 0..2^24 and in 1797000000..1797000000+2^24; C: every t in "
          "{0..99, 10^j-1, 10^j, 10^j+1 (j=1..19), 2^j-1, 2^j, 2^j+1 (j=1..63), 2^64-1} x every c in {0..99, 10^j-1, 10^j, 10^j+1 (j=1..9), "
          "2^j-1, 2^j, 2^j+1 (j=1..31)}, t and c read as unsigned 64-bit. Each case with its output against an unmapped page above, then below")
PORT = ["rand 64: t ∈ {0, 1, 99, 100, 1797027343, 9999999999, 10000000000, 4611686018427387904}; c ∈ {0, 9, 10, 65535, 65536, 99999, 100000, 2147483647} · tol abs 0, rel 0"]
MUTANTS: dict = {}

if __name__ == "__main__":
    sys.exit(bounded.run(PKG, "render", DOMAIN, MUTANTS, PORT))
