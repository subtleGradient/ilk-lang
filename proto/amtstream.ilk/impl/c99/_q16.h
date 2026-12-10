/* _q16.h: the q16 code shared by the c99 cells (the contract is ../../spec.ilk @layout). Plain double arithmetic,
   no contraction (ilk builds with -ffp-contract=off), so results equal the float64 reference bit for bit. */
#ifndef AMTSTREAM_Q16_H
#define AMTSTREAM_Q16_H
#include <math.h>
#include <stdint.h>

#define Q16_MAX 32767.0

static inline int32_t q16_code(float x, double off, double s)
{
  double q = nearbyint(((double)x - off) / s);     /* default rounding mode: to nearest, ties to even */
  if (q > Q16_MAX) q = Q16_MAX;
  if (q < -Q16_MAX) q = -Q16_MAX;
  return (int32_t)q;
}

static inline float q16_value(int32_t q, double off, double s) { return (float)((double)q * s + off); }
#endif
