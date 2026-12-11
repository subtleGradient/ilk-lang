/* _vec.h: four-lane double vectors and the elementary functions, shared by every column of amtline.ilk. See _line.h for why the arithmetic is the same on
   every tier and host. */
#ifndef AMTLINE_VEC_H
#define AMTLINE_VEC_H
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#define VL 4
#define NFLD 16                                   /* fields per record, as hooks.py */
#define AI static inline __attribute__((always_inline))
typedef double v4 __attribute__((vector_size(32)));
typedef int64_t i4 __attribute__((vector_size(32)));
typedef uint64_t u4 __attribute__((vector_size(32)));

#pragma GCC diagnostic ignored "-Wpsabi"
AI v4 PICK(int c, v4 a, v4 b) { return c ? a : b; }
AI v4 K(double x) { return (v4){x, x, x, x}; }
AI v4 SEL(i4 m, v4 a, v4 b) { return (v4)(((i4)a & m) | ((i4)b & ~m)); }          /* m ? a : b, per lane */
AI v4 SQRT(v4 x) { return (v4){__builtin_sqrt(x[0]), __builtin_sqrt(x[1]), __builtin_sqrt(x[2]), __builtin_sqrt(x[3])}; }
AI v4 MIN(v4 a, v4 b) { return SEL(a < b, a, b); }
AI v4 MAX(v4 a, v4 b) { return SEL(a > b, a, b); }
AI v4 ABS(v4 a) { return (v4)((u4)a & 0x7FFFFFFFFFFFFFFFull); }

/* ---------------------------------------------------------------------------------------------- elementary functions */
#define LN2_HI 6.93147180369123816490e-01         /* fdlibm's split: n * LN2_HI is exact for |n| < 2^11 */
#define LN2_LO 1.90821492927058770002e-10
#define MAGIC 0x1.8p52

/* log of a positive normal double: x = m 2^e, m in [sqrt(1/2), sqrt 2); log m = 2 atanh((m-1)/(m+1)) by its series (|s| <= 0.1716).
   Better than 2 ulp. */
AI v4 LOG(v4 x)
{
  const u4 b = (u4)x;
  v4 e = __builtin_convertvector((i4)(b >> 52) - 1023, v4);
  v4 m = (v4)((b & 0x000FFFFFFFFFFFFFull) | 0x3FF0000000000000ull);
  const i4 big = m > 1.4142135623730951;
  m = SEL(big, m * 0.5, m);
  e = SEL(big, e + 1.0, e);
  const v4 s = (m - 1.0) / (m + 1.0), z = s * s;
  v4 p = K(1.0 / 25.0);
  p = p * z + 1.0 / 23.0; p = p * z + 1.0 / 21.0; p = p * z + 1.0 / 19.0; p = p * z + 1.0 / 17.0; p = p * z + 1.0 / 15.0;
  p = p * z + 1.0 / 13.0; p = p * z + 1.0 / 11.0; p = p * z + 1.0 / 9.0; p = p * z + 1.0 / 7.0; p = p * z + 1.0 / 5.0;
  p = p * z + 1.0 / 3.0; p = p * z + 1.0;
  const v4 res = (e * LN2_HI + 2.0 * s * p) + e * LN2_LO;
  return SEL(x > 0.0, res, SEL(x == 0.0, K(-INFINITY), K(NAN)));            /* as libm: log 0 = -inf, log of a negative or NaN = NaN */
}

/* exp of x in [-708, 709] (below -708 gives 0, above 709 is clamped): x = n ln2 + r, |r| <= ln2 / 2, Taylor to r^13, times 2^n put in by
   its exponent bits */
AI v4 EXP(v4 x)
{
  const i4 gone = x < -708.0;
  const v4 xx = SEL(gone, K(-708.0), MIN(x, K(709.0)));
  const v4 n = (xx * 1.4426950408889634 + MAGIC) - MAGIC;
  const v4 r = (xx - n * LN2_HI) - n * LN2_LO;
  v4 p = K(1.0 / 6227020800.0);
  p = p * r + 1.0 / 479001600.0; p = p * r + 1.0 / 39916800.0; p = p * r + 1.0 / 3628800.0; p = p * r + 1.0 / 362880.0;
  p = p * r + 1.0 / 40320.0; p = p * r + 1.0 / 5040.0; p = p * r + 1.0 / 720.0; p = p * r + 1.0 / 120.0; p = p * r + 1.0 / 24.0;
  p = p * r + 1.0 / 6.0; p = p * r + 0.5; p = p * r + 1.0; p = p * r + 1.0;
  const v4 res = p * (v4)(((u4)(n + MAGIC) + 1023ull) << 52);
  return SEL(x == x, SEL(gone, K(0.0), res), x);                            /* NaN stays NaN */
}

/* expm1 of x >= 0, written here because libm's differ in the last bit between platforms (the grid is built from it, so a last-bit difference
   would make the same run different bits on x86-64 and arm64): the series where x is small, exp - 1 otherwise. One lane at a time (the
   grid is built once per run). */
AI double EXPM1(double x)
{
  if (x < 0.35) {
    double p = 1.0;
    for (int k = 22; k >= 2; k--) p = 1.0 + (x / (double)k) * p;
    return x * p;
  }
  return EXP(K(x))[0] - 1.0;
}


#endif
