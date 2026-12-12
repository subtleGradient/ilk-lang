"""encode_bounded: the domain text and the mutants for encode/aarch64's bounded run (ref/bounded_remote.py: built on
gold, run on renegade). The loops are encode_bounded.c's. MUTANTS are the eight blind mutants of proto/flight.ilk/blind/encode/mutants.txt (sealed on master), translated line for line; each `why` is the author's heading, each edit the author's before/after, anchored with the lines above it where a line repeats."""
DOMAIN = ("A: every sequence of 1 to 4 node records over 31 records, as an arena, valid or not (null, false, true, "
          "undefined; numbers 0, -0, 1, -1.5, 0.1, 1e21, NaN, 5e-324; strings \"\", a, $, $a, a quote and a newline, a "
          "lone surrogate, é; arrays and objects of 0, 1, 2 members; keys a, b, 0, 1, $k, \"\"); B: six shapes holding 12 "
          "strings around the 1024-unit text-row threshold; C: 100 000 well-formed splitmix64 trees (seed 2026121104, "
          "depth up to 5, up to 6 children); D: arrays nested 60..70 deep; E: the first 300 trees of C with each byte "
          "changed in turn to 00, FF, b^01, b^80; F: the first 5 000 trees of C with capacity bound+63 (refused, -2). "
          "Arena and output each against an unmapped page above, then below; capacity bound+64; well-formed arenas "
          "compared with _flight_law.h law_encode, the others checked for answer and footprint only")
MUTANTS: dict = {
    'M1-cap-exact-fit': {"why": 'Capacity check rejects the exact fit (brief line 89) [the edit as the author wrote it renumbers labels, so this is the canonical text of the same words: lines 81..81]',
        "edits": [('b.hi L38\n', 'b.cs L38\n')]},
    'M2-textrow-1024-pass-c': {"why": 'Text-row threshold changed in one of its two copies (brief line 238)',
        "edits": [('b.cc L26\n', 'b.ls L26\n')]},
    'M3-depth-off-by-one': {"why": 'Nesting limit off by one (brief line 284)',
        "edits": [('cmp x26, #64\nb.cs L37\n', 'cmp x26, #64\nb.hi L37\n')]},
    'M4-surrogate-A0': {"why": 'Lone-surrogate detection misses the first block of high surrogates (brief line 3346)',
        "edits": [('b.cc L88\n', 'b.ls L88\n')]},
    'M5-units-lead-e0': {"why": 'UTF-16 unit counting treats 3-byte leads as pair leads (brief line 3955)',
        "edits": [('mov w6, #240\n', 'mov w6, #224\n')]},
    'M6-int-1e8': {"why": 'The 8-digit integer path also takes 100 000 000 (brief line 501)',
        "edits": [('b.cs L57\n', 'b.hi L57\n')]},
    'M7-empty-closer-plus-1': {"why": 'Empty-container closer computed as next ASCII character (brief line 295)',
        "edits": [('add w11, w11, #2\n', 'add w11, w11, #1\n')]},
    'M8-id-not-reset': {"why": 'Text-row ids not reset between pass B and pass C (brief line 144)',
        "edits": [('add x22, x22, #2\nmov x24, #0\n', 'add x22, x22, #2\n')]},
}
TIMEOUT = 7200
