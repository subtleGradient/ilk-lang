/* Parameters cross the boundary as float32 triples (hi, mid, lo) whose sum is the binary64 value exactly: hi = f32(x), mid = f32(x - hi),
   lo = f32(x - hi - mid), each difference exact in binary64, and hi + mid and then + lo add without rounding. Widened once, at entry. */
#ifndef AMTLINE_WIDE_H
#define AMTLINE_WIDE_H
#include <stdlib.h>
static inline double *ilk_wide3(const float *x, long n)
{
  double *y = (double *)malloc(sizeof(double) * (size_t)(n > 0 ? n : 1));
  if (!y) return 0;
  for (long i = 0; i < n; i++) y[i] = ((double)x[3 * i] + (double)x[3 * i + 1]) + (double)x[3 * i + 2];
  return y;
}
#endif
