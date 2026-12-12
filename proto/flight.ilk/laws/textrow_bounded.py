"""textrow_bounded: the domain text and the mutants for textrow/aarch64's bounded run (ref/bounded_remote.py: built on
gold, run on renegade). The loops are textrow_bounded.c's. MUTANTS stays empty until the blind mutants are asked for."""
DOMAIN = ("A: every length 1000..1100 and 3000..3100 of six fillings (all 'a'; all 80; F0 9F 98 80 repeated; E2 82 AC "
          "repeated; C3 A9 repeated; 'a' with ED A0 80 in the middle); B: for lengths 1024, 1025, 3071, 3072, ED then "
          "A0, BF, 9F or C0 at every position; C: the 4-byte filling at every length 2040..2060 with an 'a' at every "
          "position 0..15; D: 20 000 splitmix64 strings (seed 2026121103) of length 1000..3200. The string against "
          "an unmapped page above, then below; law: _flight_law.h law_textrow")
MUTANTS: dict = {}
TIMEOUT = 3600
