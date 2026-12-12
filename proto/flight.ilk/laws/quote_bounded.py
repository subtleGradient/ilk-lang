"""quote_bounded: the domain text and the mutants for quote/aarch64's bounded run (ref/bounded_remote.py: built on gold,
run on renegade). The loops are quote_bounded.c's. MUTANTS are the eight blind mutants of proto/flight.ilk/blind/quote/mutants.txt (sealed on master), translated line for line; each `why` is the author's heading, each edit the author's before/after, anchored with the lines above it where a line repeats."""
DOMAIN = ("each with dollar 0 and 1: A: every string of 0, 1 or 2 bytes; B: every 3-byte string over 32 bytes that "
          "matter (00 01 08 09 0A 0C 0D 1F 20 22 24 2F 5C 61 7F 80 9F A0 BF C0 C2 DF E0 E2 ED EE EF F0 F4 F5 FE FF); "
          "C: every byte at every position of a run of 'a' of every length 1..48; D: ED x y at every position of a run "
          "of 'a' of every length 14..40, x in {80 9F A0 BF C0}, y in {80 BF 22 0A}; E: 300 000 splitmix64 strings "
          "(seed 2026121102) of length 0..300. String and output each against an unmapped page above, then below; "
          "law: _flight_law.h law_quote")
MUTANTS: dict = {
    'M1-ed-lookahead-4': {"why": 'ED lookahead counts the lead byte twice (brief line 95)',
        "edits": [('cmp x5, #3\n', 'cmp x5, #4\n')]},
    'M2-surrogate-le-A0': {"why": 'Surrogate threshold uses <= instead of < (brief line 100)',
        "edits": [('b.cc L7\n', 'b.ls L7\n')]},
    'M3-ctl-mask-nibble': {"why": 'Control-byte mask checks the high nibble (brief line 38)',
        "edits": [('mov w5, #224\n', 'mov w5, #240\n')]},
    'M4-u-swapped': {"why": '\\u stored with its bytes swapped (brief line 102)',
        "edits": [('mov w5, #30044\n', 'mov w5, #23669\n')]},
    'M5-y-nibble-mask': {"why": 'Third hex digit masks a whole nibble (brief line 115)',
        "edits": [('and w1, w1, #0x3\n', 'and w1, w1, #0xf\n')]},
    'M6-esc-uppercase': {"why": 'One table escape uses uppercase hex (brief line 201)',
        "edits": [('.word 0x06006231\n', '.word 0x06004231\n')]},
    'M7-index-shift-3': {"why": 'Wrong scale from the bit mask to the byte index (brief line 68)',
        "edits": [('lsr x6, x6, #2\n', 'lsr x6, x6, #3\n')]},
    'M8-ed-not-in-neon': {"why": 'ED dropped from the NEON needs-care set (brief lines 49-50)',
        "edits": [('cmeq v2.16b, v0.16b, v18.16b\norr v1.16b, v1.16b, v2.16b\n', '')]},
}
TIMEOUT = 3600
