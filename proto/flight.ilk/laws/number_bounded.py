"""number_bounded: the domain text and the mutants for number/aarch64's bounded run (ref/bounded_remote.py runs it:
built on gold, run on renegade). The loops are number_bounded.c's. MUTANTS stays empty until the blind mutants are
asked for (task-flight-a64): the domain below is frozen first."""
DOMAIN = ("A: every subnormal with a fraction below 2^20, both signs; B: every biased exponent 0..2047 x fractions "
          "{0..4, 2^51-1..2^51+1, 2^52-5..2^52-1}, both signs; C: every integer 0..2^20, and 2^j+i for j=20..53, "
          "i=-1000..1000, as doubles; D: the double nearest 10^e for e=-330..310 and the 20 doubles each side; "
          "E: every decimal of 1 to 3 significant digits x 10^e, e=-330..310, read by strtod; F: 4 000 000 splitmix64 "
          "bit patterns, seed 2026121101. Each case with its 64-byte output against an unmapped page above, then below; "
          "law: _flight_law.h law_number (printf's correctly rounded digits)")
MUTANTS: dict = {}
TIMEOUT = 3600
