/* transpose: the aarch64 tier (NEON). The contract (signature, law, evidence, cage) is in ../../spec.ilk.
   4×4 blocks through registers (trn1/trn2 on words, then on doublewords); the edges element by element. */
#include "_prelude.h"
#include "ilk.h"
#include <arm_neon.h>

void ilk_transpose__aarch64(float *y, const float *x, long R, long C, long ldx, long ldy)
{
  const long R4 = R & ~3L, C4 = C & ~3L;
  for (long r = 0; r < R4; r += 4) {
    const float *x0 = x + r * ldx, *x1 = x0 + ldx, *x2 = x1 + ldx, *x3 = x2 + ldx;
    for (long c = 0; c < C4; c += 4) {
      const float32x4_t a = vld1q_f32(x0 + c), b = vld1q_f32(x1 + c), d = vld1q_f32(x2 + c), e = vld1q_f32(x3 + c);
      const float64x2_t t0 = vreinterpretq_f64_f32(vtrn1q_f32(a, b)), t1 = vreinterpretq_f64_f32(vtrn2q_f32(a, b));
      const float64x2_t t2 = vreinterpretq_f64_f32(vtrn1q_f32(d, e)), t3 = vreinterpretq_f64_f32(vtrn2q_f32(d, e));
      float *o = y + c * ldy + r;
      vst1q_f32(o, vreinterpretq_f32_f64(vtrn1q_f64(t0, t2)));
      vst1q_f32(o + ldy, vreinterpretq_f32_f64(vtrn1q_f64(t1, t3)));
      vst1q_f32(o + 2 * ldy, vreinterpretq_f32_f64(vtrn2q_f64(t0, t2)));
      vst1q_f32(o + 3 * ldy, vreinterpretq_f32_f64(vtrn2q_f64(t1, t3)));
    }
    for (long c = C4; c < C; c++) for (long i = r; i < r + 4; i++) y[c * ldy + i] = x[i * ldx + c];
  }
  for (long r = R4; r < R; r++) for (long c = 0; c < C; c++) y[c * ldy + r] = x[r * ldx + c];
}
