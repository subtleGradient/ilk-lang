"""render_bounded: earn `bounded` for render/aarch64 (and, once the domain is frozen, measure which mutants the tests catch).

    tools/ilk-remote cake --fetch proto/tick.ilk/laws/render_bounded.result.json -- ilk-python proto/tick.ilk/laws/render_bounded.py
    (aarch64; never gold: minutes.)

The steps are ilk/bounded/bounded.py's; the domain's loops are render_bounded.c's (test code: tick's server is listings
only). MUTANTS are the eight blind mutants of proto/tick.ilk/blind/render/mutants.txt (sealed on master before they were
unsealed here), translated line for line: each `why` is the author's heading, each edit the author's before/after."""
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk" / "bounded"))
import bounded  # noqa: E402

DOMAIN = ("A: t = 1797000000 and every c in 0..2^17; B: c = 3 and every t in 0..2^24 and in 1797000000..1797000000+2^24; C: every t in "
          "{0..99, 10^j-1, 10^j, 10^j+1 (j=1..19), 2^j-1, 2^j, 2^j+1 (j=1..63), 2^64-1} x every c in {0..99, 10^j-1, 10^j, 10^j+1 (j=1..9), "
          "2^j-1, 2^j, 2^j+1 (j=1..31)}, t and c read as unsigned 64-bit. Each case with its output against an unmapped page above, then below")
PORT = ["rand 64: t ∈ {0, 1, 99, 100, 1797027343, 9999999999, 10000000000, 4611686018427387904}; c ∈ {0, 9, 10, 65535, 65536, 99999, 100000, 2147483647} · tol abs 0, rel 0"]
MUTANTS: dict = {
    'R1-copy-one-word-short': {"why": 'Copy loop stops one word short',
        "edits": [('cmp w10, #12\n', 'cmp w10, #11\n')]},
    'R2-time-digits-late': {"why": 'Time digits start one byte too late',
        "edits": [('mov x10, #24\n', 'mov x10, #25\n')]},
    'R3-count-one-digit-early': {"why": 'Count loop stops one digit early',
        "edits": [('cmp w10, #28\n', 'cmp w10, #29\n')]},
    'R4-32-bit-divide': {"why": '32-bit divide on the time',
        "edits": [('L2:\nudiv x13, x1, x12\n', 'L2:\nudiv w13, w1, w12\n')]},
    'R5-copy-paste-register': {"why": 'Copy-paste register in the count loop',
        "edits": [('mov x2, x13\n', 'mov x1, x13\n')]},
    'R6-chunk-size-decimal': {"why": 'Chunk size written in decimal',
        "edits": [('.word 0x0a0d3932\n', '.word 0x0a0d3134\n')]},
    'R7-float-tidied': {"why": "Float constant tidied (the first copy, after .word 0x7263733c, as the author's diff shows; the copy at byte 40 is left alone)",
        "edits": [('.word 0x7263733c\n.float 0.23871006\n', '.word 0x7263733c\n.float 0.2387101\n')]},
    'R8-signed-divide': {"why": 'Signed divide for the time',
        "edits": [('L2:\nudiv x13, x1, x12\n', 'L2:\nsdiv x13, x1, x12\n')]},
}

if __name__ == "__main__":
    sys.exit(bounded.run(PKG, "render", DOMAIN, MUTANTS, PORT))
