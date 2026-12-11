"""parse_bounded: earn `bounded` for parse/aarch64 (and, once the domain is frozen, measure which mutants the tests catch).

    tools/ilk-remote cake --fetch proto/tick.ilk/laws/parse_bounded.result.json -- ilk-python proto/tick.ilk/laws/parse_bounded.py
    (aarch64; never gold: minutes.)

The steps are ilk/bounded/bounded.py's; the domain's loops are parse_bounded.c's (test code: tick's server is listings
only). MUTANTS is empty on purpose: the mutants are written blind, by someone who has not seen this domain, once it is
frozen (task-tick-a64)."""
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk" / "bounded"))
import bounded  # noqa: E402

DOMAIN = ("A: every state (k, h, n) in {0..19, 128, 255} x {0..7, 128, 255} x {0, 1, 2, 3, R-3 .. R+1, 65535} and every byte, one-byte reads; "
          "B: every state in {0..17} x {0..5} x {0, R-2, R-1} and every pair of bytes as one read; C: from the start, every string of length "
          "0..6 over GET/ HP1.\\r\\nx and 0, read whole; D: from the start, the request line then every string of length 0..9 over \\r \\n x, "
          "read in two pieces cut at every point; E: requests of R-3..R+3 bytes, ended or not, in reads of 4096 (R = 16384). "
          "Each case with its arrays against an unmapped page above, then below")
PORT = ["rand 400: n ∈ {0, 1, 2, 3, 4, 5, 6, 7, 8, 16, 17, 18, 40, 64, 4096}; st ~ ints(0, 17); b ~ ints(-2147483648, 2147483647) · tol abs 0, rel 0",
        "rand 400: n ∈ {1, 2, 3, 9, 64}; st ~ ints(-2147483648, 2147483647); b ~ ints(-2147483648, 2147483647) · tol abs 0, rel 0"]
MUTANTS: dict = {}

if __name__ == "__main__":
    sys.exit(bounded.run(PKG, "parse", DOMAIN, MUTANTS, PORT))
