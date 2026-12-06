/* PROTOTYPE (proto/bench/dllm_toks): the numerator is selected before the one division, so the quotient is the
   same IEEE result as the shipped cell's two divisions and select (bit-identical by construction), at half the
   divisions.
   swiglu: the aarch64 tier (NEON). The contract (signature, law, evidence, cage) is in ../../spec.ilk.
   c99's formula four lanes at a time: e = exp(-|a|) (Cephes expf on the non-positive side, clamped at -87.33654 as
   expneg), sigmoid = 1 / (1 + e) for a ≥ 0 and e / (1 + e) below, g = a · sigmoid · u. */
#include "_prelude.h"
#include "ilk.h"
#include <arm_neon.h>

static inline float32x4_t vexpneg(float32x4_t x)
{
  x = vmaxq_f32(x, vdupq_n_f32(-87.33654f));
  const float32x4_t n = vrndnq_f32(vmulq_f32(x, vdupq_n_f32(1.44269504088896341f)));
  float32x4_t r = vfmsq_f32(x, n, vdupq_n_f32(0.693359375f));
  r = vfmsq_f32(r, n, vdupq_n_f32(-2.12194440e-4f));
  float32x4_t p = vdupq_n_f32(1.9875691500e-4f);
  p = vfmaq_f32(vdupq_n_f32(1.3981999507e-3f), p, r);
  p = vfmaq_f32(vdupq_n_f32(8.3334519073e-3f), p, r);
  p = vfmaq_f32(vdupq_n_f32(4.1665795894e-2f), p, r);
  p = vfmaq_f32(vdupq_n_f32(1.6666665459e-1f), p, r);
  p = vfmaq_f32(vdupq_n_f32(5.0000001201e-1f), p, r);
  p = vfmaq_f32(vaddq_f32(r, vdupq_n_f32(1.0f)), vmulq_f32(p, r), r);
  const int32x4_t e = vshlq_n_s32(vaddq_s32(vcvtq_s32_f32(n), vdupq_n_s32(127)), 23);
  return vmulq_f32(p, vreinterpretq_f32_s32(e));
}

int proto_sw = 1;                          /* 0: the shipped two divisions (runtime switch for A/B timing) */
void ilk_swiglu__aarch64(float *g, const float *gu, long F, long L, long ld)
{
  const float32x4_t one = vdupq_n_f32(1.0f);
  for (long f = 0; f < F; f++) {
    const float *ar = gu + f * ld, *ur = gu + (F + f) * ld;
    float *gr = g + f * ld;
    long l = 0;
    for (; l + 4 <= L; l += 4) {
      const float32x4_t a = vld1q_f32(ar + l), u = vld1q_f32(ur + l);
      const float32x4_t e = vexpneg(vnegq_f32(vabsq_f32(a)));
      const float32x4_t den = vaddq_f32(one, e);
      const uint32x4_t ge = vcgeq_f32(a, vdupq_n_f32(0.0f));
      const float32x4_t sg = proto_sw ? vdivq_f32(vbslq_f32(ge, one, e), den)        /* one divide */
                                      : vbslq_f32(ge, vdivq_f32(one, den), vdivq_f32(e, den));
      vst1q_f32(gr + l, vmulq_f32(vmulq_f32(a, sg), u));
    }
    for (; l < L; l++) {
      const float a = ar[l], u = ur[l];
      const float e = expf(fmaxf(-fabsf(a), -87.33654f));
      const float sg = a >= 0.0f ? 1.0f / (1.0f + e) : e / (1.0f + e);
      gr[l] = a * sg * u;
    }
  }
}
