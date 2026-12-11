"""parse_bounded: earn `bounded` for parse/aarch64 (and, once the domain is frozen, measure which mutants the tests catch).

    tools/ilk-remote cake --fetch proto/tick.ilk/laws/parse_bounded.result.json -- ilk-python proto/tick.ilk/laws/parse_bounded.py
    (aarch64; never gold: minutes.)

The steps are ilk/bounded/bounded.py's; the domain's loops are parse_bounded.c's (test code: tick's server is listings
only). MUTANTS are the eight blind mutants of proto/tick.ilk/blind/parse/mutants.txt (sealed on master before they were
unsealed here), translated line for line: each `why` is the author's heading, each edit the author's before/after."""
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
MUTANTS: dict = {
    'M1-loop-reads-one-past': {"why": 'Loop reads one byte past the buffer (brief line 17)',
        "edits": [('b.cs L12\n', 'b.hi L12\n')]},
    'M2-step-one-past-R': {"why": 'The step processes one byte past R (brief line 31)',
        "edits": [('b.cs L1\n', 'b.hi L1\n')]},
    'M3-verdict-limit-past-R': {"why": 'Verdict counts the limit as reached only past R (brief line 91)',
        "edits": [('b.cs L14\n', 'b.hi L14\n')]},
    'M4-n-as-8-bits': {"why": 'n is extracted as 8 bits, like its neighbours (brief line 11)',
        "edits": [('lsr x7, x4, #16\n', 'ubfx x7, x4, #16, #8\n')]},
    'M5-cr-at-h-ge-2': {"why": 'A CR at h >= 2 is treated as a CR at the start of a line (brief line 49)',
        "edits": [('b.eq L6\n', 'b.cs L6\n')]},
    'M6-crlf-byte-order': {"why": 'CRLF written into the table in the wrong byte order (brief line 101)',
        "edits": [('.word 0x0a0d312e\n', '.word 0x0d0a312e\n')]},
    'M7-over-limit-dropped': {"why": 'An over-limit request is dropped instead of answered with 404 (brief line 89: the mov x8, #2 after L13; anchored with that label because the line occurs twice)',
        "edits": [('L13:\nmov x8, #2\n', 'L13:\nmov x8, #3\n')]},
    'M8-k-ge-16-kept': {"why": 'Any k >= 16 is left as it is (brief line 41)',
        "edits": [('b.eq L5\n', 'b.cs L5\n')]},
}

if __name__ == "__main__":
    sys.exit(bounded.run(PKG, "parse", DOMAIN, MUTANTS, PORT))
