"""number_bounded: the domain text and the mutants for number/aarch64's bounded run (ref/bounded_remote.py runs it:
built on gold, run on renegade). The loops are number_bounded.c's. MUTANTS stays empty until the blind mutants are
asked for (task-flight-a64): the domain below is frozen first."""
DOMAIN = ("A: every subnormal with a fraction below 2^20, both signs; B: every biased exponent 0..2047 x fractions "
          "{0..4, 2^51-1..2^51+1, 2^52-5..2^52-1}, both signs; C: every integer 0..2^20, and 2^j+i for j=20..53, "
          "i=-1000..1000, as doubles; D: the double nearest 10^e for e=-330..310 and the 20 doubles each side; "
          "E: every decimal of 1 to 3 significant digits x 10^e, e=-330..310, read by strtod; F: 4 000 000 splitmix64 "
          "bit patterns, seed 2026121101. Each case with its 64-byte output against an unmapped page above, then below; "
          "law: _flight_law.h law_number (printf's correctly rounded digits)")
MUTANTS: dict = {
    'M1-n-lt-21': {"why": 'n <= 21 becomes n < 21, the fixed-notation threshold (brief line 277)',
        "edits": [('b.gt L17\n', 'b.ge L17\n')]},
    'M2-minus6-le': {"why": '-6 < n becomes -6 <= n, the 0.000 threshold (brief line 319)',
        "edits": [('b.le L17\n', 'b.lt L17\n')]},
    'M3-s-le-1e8': {"why": 's < 10^8 becomes s <= 10^8, the digit-split threshold (brief line 183)',
        "edits": [('b.cs L11\n', 'b.hi L11\n')]},
    'M4-recip100-down': {"why": 'Reciprocal of 100 rounded down instead of up (brief line 216)',
        "edits": [('mov x6, #5243\n', 'mov x6, #5242\n')]},
    'M5-zero-test-bits': {"why": 'Zero test folds +0 and -0 together (brief lines 30-31)',
        "edits": [('lsl x4, x0, #1\ncbz x4, L25\n', 'cbz x0, L25\n')]},
    'M6-nan-quiet-bit': {"why": 'NaN detected by the quiet bit instead of any fraction bit (brief line 392)',
        "edits": [('cbnz x3, L26\n', 'tbnz x3, #51, L26\n')]},
    'M7-exp-10-one-digit': {"why": 'One-digit exponent test includes 10 (brief line 373)',
        "edits": [('b.cc L22\n', 'b.ls L22\n')]},
    'M8-upper-end-open': {"why": 'Upper end of the rounding interval treated as open twice (brief line 146; the author wrote lo; cc is the same word, the same word)',
        "edits": [('lsl x13, x11, #2\ncmp x7, x13\ncset x13, ls\nlsl x14, x12, #2\ncmp x14, x6\ncset x14, ls\n', 'lsl x13, x11, #2\ncmp x7, x13\ncset x13, ls\nlsl x14, x12, #2\ncmp x14, x6\ncset x14, cc\n')]},
}
TIMEOUT = 3600
