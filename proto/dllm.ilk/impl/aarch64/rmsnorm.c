/* rmsnorm: the aarch64 tier (NEON). The contract (signature, law, evidence, cage) is in ../../spec.ilk.
   The same arithmetic as c99, in the same order per column (the sum of squares in float in feature order, then
   r = 1 / sqrt(mean + eps) and y = x·r·w, unfused), so the results are c99's bits; 64 columns at a time, each
   lane one column, so every feature row is read as contiguous vectors instead of one float per row. */
#include "_prelude.h"
#include "ilk.h"
#include <arm_neon.h>

void ilk_rmsnorm__aarch64(float *y, const float *x, const float *w, long D, long L, long ld)
{
  const float32x4_t eps = vdupq_n_f32(1e-6f), one = vdupq_n_f32(1.0f), dd = vdupq_n_f32((float)D);
  long l = 0;
  for (; l + 64 <= L; l += 64) {
    float32x4_t s[16], r[16];
    for (int v = 0; v < 16; v++) s[v] = vdupq_n_f32(0.0f);
    for (long d = 0; d < D; d++) {
      const float *xr = x + d * ld + l;
      for (int v = 0; v < 16; v++) { const float32x4_t a = vld1q_f32(xr + 4 * v); s[v] = vaddq_f32(s[v], vmulq_f32(a, a)); }
    }
    for (int v = 0; v < 16; v++) r[v] = vdivq_f32(one, vsqrtq_f32(vaddq_f32(vdivq_f32(s[v], dd), eps)));
    for (long d = 0; d < D; d++) {
      const float *xr = x + d * ld + l;
      float *yr = y + d * ld + l;
      const float32x4_t wd = vdupq_n_f32(w[d]);
      for (int v = 0; v < 16; v++) vst1q_f32(yr + 4 * v, vmulq_f32(vmulq_f32(vld1q_f32(xr + 4 * v), r[v]), wd));
    }
  }
  for (; l + 4 <= L; l += 4) {
    float32x4_t s = vdupq_n_f32(0.0f);
    for (long d = 0; d < D; d++) { const float32x4_t a = vld1q_f32(x + d * ld + l); s = vaddq_f32(s, vmulq_f32(a, a)); }
    const float32x4_t r = vdivq_f32(one, vsqrtq_f32(vaddq_f32(vdivq_f32(s, dd), eps)));
    for (long d = 0; d < D; d++) vst1q_f32(y + d * ld + l, vmulq_f32(vmulq_f32(vld1q_f32(x + d * ld + l), r), vdupq_n_f32(w[d])));
  }
  for (; l < L; l++) {
    float ss = 0.0f;
    for (long d = 0; d < D; d++) ss += x[d * ld + l] * x[d * ld + l];
    const float r = 1.0f / sqrtf(ss / (float)D + 1e-6f);
    for (long d = 0; d < D; d++) y[d * ld + l] = x[d * ld + l] * r * w[d];
  }
}
