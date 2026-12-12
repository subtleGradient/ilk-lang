"""quote_bounded: the domain text and the mutants for quote/aarch64's bounded run (ref/bounded_remote.py: built on gold,
run on renegade). The loops are quote_bounded.c's. MUTANTS stays empty until the blind mutants are asked for."""
DOMAIN = ("each with dollar 0 and 1: A: every string of 0, 1 or 2 bytes; B: every 3-byte string over 32 bytes that "
          "matter (00 01 08 09 0A 0C 0D 1F 20 22 24 2F 5C 61 7F 80 9F A0 BF C0 C2 DF E0 E2 ED EE EF F0 F4 F5 FE FF); "
          "C: every byte at every position of a run of 'a' of every length 1..48; D: ED x y at every position of a run "
          "of 'a' of every length 14..40, x in {80 9F A0 BF C0}, y in {80 BF 22 0A}; E: 300 000 splitmix64 strings "
          "(seed 2026121102) of length 0..300. String and output each against an unmapped page above, then below; "
          "law: _flight_law.h law_quote")
MUTANTS: dict = {}
TIMEOUT = 3600
