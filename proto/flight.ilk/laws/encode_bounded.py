"""encode_bounded: the domain text and the mutants for encode/aarch64's bounded run (ref/bounded_remote.py: built on
gold, run on renegade). The loops are encode_bounded.c's. MUTANTS stays empty until the blind mutants are asked for."""
DOMAIN = ("A: every sequence of 1 to 4 node records over 31 records, as an arena, valid or not (null, false, true, "
          "undefined; numbers 0, -0, 1, -1.5, 0.1, 1e21, NaN, 5e-324; strings \"\", a, $, $a, a quote and a newline, a "
          "lone surrogate, é; arrays and objects of 0, 1, 2 members; keys a, b, 0, 1, $k, \"\"); B: six shapes holding 12 "
          "strings around the 1024-unit text-row threshold; C: 100 000 well-formed splitmix64 trees (seed 2026121104, "
          "depth up to 5, up to 6 children); D: arrays nested 60..70 deep; E: the first 300 trees of C with each byte "
          "changed in turn to 00, FF, b^01, b^80; F: the first 5 000 trees of C with capacity bound+63 (refused, -2). "
          "Arena and output each against an unmapped page above, then below; capacity bound+64; well-formed arenas "
          "compared with _flight_law.h law_encode, the others checked for answer and footprint only")
MUTANTS: dict = {}
TIMEOUT = 7200
