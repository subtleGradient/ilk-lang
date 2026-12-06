/* qknorm: the aarch64 tier (NEON). The contract (signature, law, evidence, cage) is in ../../spec.ilk.
   rmsnorm's arithmetic per head, in c99's order (the same bits), in place; 64 columns at a time, a lane per column. */
#include "_prelude.h"
#include "ilk.h"
#include <arm_neon.h>

void ilk_qknorm__aarch64(float *x, const float *w, long H, long hd, long L, long ld)
{
  const float32x4_t eps = vdupq_n_f32(1e-6f), one = vdupq_n_f32(1.0f), dd = vdupq_n_f32((float)hd);
  for (long h = 0; h < H; h++) {
    float *xh = x + h * hd * ld;
    long l = 0;
    for (; l + 64 <= L; l += 64) {
      float32x4_t s[16], r[16];
      for (int v = 0; v < 16; v++) s[v] = vdupq_n_f32(0.0f);
      for (long d = 0; d < hd; d++) {
        const float *xr = xh + d * ld + l;
        for (int v = 0; v < 16; v++) { const float32x4_t a = vld1q_f32(xr + 4 * v); s[v] = vaddq_f32(s[v], vmulq_f32(a, a)); }
      }
      for (int v = 0; v < 16; v++) r[v] = vdivq_f32(one, vsqrtq_f32(vaddq_f32(vdivq_f32(s[v], dd), eps)));
      for (long d = 0; d < hd; d++) {
        float *xr = xh + d * ld + l;
        const float32x4_t wd = vdupq_n_f32(w[d]);
        for (int v = 0; v < 16; v++) vst1q_f32(xr + 4 * v, vmulq_f32(vmulq_f32(vld1q_f32(xr + 4 * v), r[v]), wd));
      }
    }
    for (; l + 4 <= L; l += 4) {
      float32x4_t s = vdupq_n_f32(0.0f);
      for (long d = 0; d < hd; d++) { const float32x4_t a = vld1q_f32(xh + d * ld + l); s = vaddq_f32(s, vmulq_f32(a, a)); }
      const float32x4_t r = vdivq_f32(one, vsqrtq_f32(vaddq_f32(vdivq_f32(s, dd), eps)));
      for (long d = 0; d < hd; d++)
        vst1q_f32(xh + d * ld + l, vmulq_f32(vmulq_f32(vld1q_f32(xh + d * ld + l), r), vdupq_n_f32(w[d])));
    }
    for (; l < L; l++) {
      float ss = 0.0f;
      for (long d = 0; d < hd; d++) ss += xh[d * ld + l] * xh[d * ld + l];
      const float r = 1.0f / sqrtf(ss / (float)hd + 1e-6f);
      for (long d = 0; d < hd; d++) xh[d * ld + l] = xh[d * ld + l] * r * w[d];
    }
  }
}
