/* vocab_top1: the aarch64_amx tier (AArch64 with Apple's AMX). The contract is in ../../spec.ilk.
   The logits E·h come from AMX in 32×32 blocks (32 vocabulary rows by 32 hidden columns), exactly as gemm's block:
   z[4j + t][i] += x[i]·y[j] with x the hidden columns and y the vocabulary rows. E is row-major [V, D] (mapped from
   the weights file, the same matrix as the embedding), so each tile of 32 rows is first transposed with NEON into a
   [D][32] buffer on the stack, once per tile; every group of up to 128 columns then reads it from L1/L2.
   The log-sum-exp is online, per column: each tile's 32 logits give a tile max (the lowest row among equal ones) and
   a float sum of exp(z - max), with exp a vector polynomial (Cephes expf, ≤ 2 ulp); the running sum is a double,
   rescaled when the max rises, as in c99.
   pre (aarch64_amx): h 128-byte aligned and ld a multiple of 32 (AMX pair loads), as gemm's (the arena and the
   checker's buffers are). D ≤ 1024 transposes each tile once; a larger D transposes it once per column group. */
#include "_prelude.h"
#include "ilk.h"
#include <arm_neon.h>

#define AMX_OP(op, val) AMX_OP_(op, val)
#define AMX_OP_(op, val) __asm__ volatile("mov x0, %0\n\t.inst (0x00201000 + (" #op " << 5) + 0)" \
                                         : : "r"((uint64_t)(val)) : "x0", "memory")
#define AMX_SET() __asm__ volatile("nop\n\tnop\n\tnop\n\t.inst (0x00201000 + (17 << 5) + 0)" : : : "memory")
#define AMX_CLR() __asm__ volatile("nop\n\tnop\n\tnop\n\t.inst (0x00201000 + (17 << 5) + 1)" : : : "memory")
#define LDX 0
#define LDY 1
#define STZ 5
#define FMA32 12
#define PAIR(reg) (((uint64_t)1 << 62) | ((uint64_t)(reg) << 56))

enum { DC = 1024, GC = 128 };             /* d rows per transposed chunk; columns per group (4 blocks of 32) */

/* exp(x) for x ≤ 0, clamped at -87.33654 like expneg: Cephes expf (range reduction by ln 2 in two parts, degree 5) */
static inline float32x4_t vexp(float32x4_t x)
{
  x = vmaxq_f32(x, vdupq_n_f32(-87.33654f));
  const float32x4_t n = vrndnq_f32(vmulq_n_f32(x, 1.44269504088896341f));
  float32x4_t r = vfmsq_f32(x, n, vdupq_n_f32(0.693359375f));
  r = vfmsq_f32(r, n, vdupq_n_f32(-2.12194440e-4f));
  float32x4_t p = vdupq_n_f32(1.9875691500e-4f);
  p = vfmaq_f32(vdupq_n_f32(1.3981999507e-3f), p, r);
  p = vfmaq_f32(vdupq_n_f32(8.3334519073e-3f), p, r);
  p = vfmaq_f32(vdupq_n_f32(4.1665795894e-2f), p, r);
  p = vfmaq_f32(vdupq_n_f32(1.6666665459e-1f), p, r);
  p = vfmaq_f32(vdupq_n_f32(5.0000001201e-1f), p, r);
  p = vfmaq_f32(vaddq_f32(r, vdupq_n_f32(1.0f)), vmulq_f32(p, r), r);
  /* 2^n: n ≥ -127 after the clamp; at n = -126 the exponent field is 1 (normal) */
  const int32x4_t e = vshlq_n_s32(vaddq_s32(vcvtq_s32_f32(n), vdupq_n_s32(127)), 23);
  return vmulq_f32(p, vreinterpretq_f32_s32(e));
}

/* Et[d][0..31] = E[v0 + r][d0 + d] for r < nv (zero beyond), d < nd */
static void transpose_tile(float *restrict Et, const float *restrict E, long D, long v0, long nv, long d0, long nd)
{
  if (nv == 32 && (nd & 3) == 0) {
    for (long r = 0; r < 32; r += 4) {
      const float *e0 = E + (v0 + r) * D + d0, *e1 = e0 + D, *e2 = e1 + D, *e3 = e2 + D;
      for (long d = 0; d < nd; d += 4) {
        const float32x4_t a = vld1q_f32(e0 + d), b = vld1q_f32(e1 + d), c = vld1q_f32(e2 + d), f = vld1q_f32(e3 + d);
        const float32x4_t t0 = vtrn1q_f32(a, b), t1 = vtrn2q_f32(a, b), t2 = vtrn1q_f32(c, f), t3 = vtrn2q_f32(c, f);
        float *o = Et + d * 32 + r;
        vst1q_f32(o, vreinterpretq_f32_f64(vtrn1q_f64(vreinterpretq_f64_f32(t0), vreinterpretq_f64_f32(t2))));
        vst1q_f32(o + 32, vreinterpretq_f32_f64(vtrn1q_f64(vreinterpretq_f64_f32(t1), vreinterpretq_f64_f32(t3))));
        vst1q_f32(o + 64, vreinterpretq_f32_f64(vtrn2q_f64(vreinterpretq_f64_f32(t0), vreinterpretq_f64_f32(t2))));
        vst1q_f32(o + 96, vreinterpretq_f32_f64(vtrn2q_f64(vreinterpretq_f64_f32(t1), vreinterpretq_f64_f32(t3))));
      }
    }
    return;
  }
  for (long d = 0; d < nd; d++)
    for (long r = 0; r < 32; r++) Et[d * 32 + r] = r < nv ? E[(v0 + r) * D + d0 + d] : 0.0f;
}

void ilk_vocab_top1__aarch64_amx(int32_t *top, float *conf, float *zl, float *lse, const float *h, const float *E,
                                 long D, long V, long n, long ld)
{
  float Et[DC * 32] __attribute__((aligned(128)));
  float lg[32 * 32] __attribute__((aligned(128)));
  float mx[GC];
  double sum[GC];
  int32_t arg[GC];
  const uint64_t f0 = 0, f1 = (uint64_t)0x11 << 16, f2 = 0x40 | ((uint64_t)0x20 << 16),
                 f3 = 0x40 | ((uint64_t)0x31 << 16);             /* fma32: yoff | xoff << 10 | tile << 20 */
  const uint64_t g0 = 0x80 | ((uint64_t)0x02 << 16), g1 = 0x80 | ((uint64_t)0x13 << 16),
                 g2 = 0xC0 | ((uint64_t)0x22 << 16), g3 = 0xC0 | ((uint64_t)0x33 << 16);  /* second pair */
  const uint64_t fresh = (uint64_t)1 << 27;                     /* the first step ignores Z */
  const int once = D <= DC;
  AMX_SET();
  for (long c0 = 0; c0 < n; c0 += GC) {
    const long nc = n - c0 < GC ? n - c0 : GC, nb = (nc + 31) / 32;
    for (long t = 0; t < nc; t++) { mx[t] = -INFINITY; sum[t] = 0.0; arg[t] = 0; }
    for (long v0 = 0; v0 < V; v0 += 32) {
      const long nv = V - v0 < 32 ? V - v0 : 32;
      if (once) transpose_tile(Et, E, D, v0, nv, 0, D);
      for (long b = 0; b < nb; b++) {
        const float *hb = h + c0 + 32 * b;
        for (long d0 = 0; d0 < D; d0 += DC) {
          const long nd = D - d0 < DC ? D - d0 : DC;
          if (!once) transpose_tile(Et, E, D, v0, nv, d0, nd);
          long d = 0;
          const uint64_t z = d0 == 0 ? fresh : 0;
          AMX_OP(LDX, (uint64_t)(uintptr_t)(hb + d0 * ld) | PAIR(0));
          AMX_OP(LDY, (uint64_t)(uintptr_t)Et | PAIR(0));
          AMX_OP(FMA32, f0 | z); AMX_OP(FMA32, f1 | z); AMX_OP(FMA32, f2 | z); AMX_OP(FMA32, f3 | z);
          for (d = 1; d + 2 <= nd; d += 2) {
            AMX_OP(LDX, (uint64_t)(uintptr_t)(hb + (d0 + d) * ld) | PAIR(0));
            AMX_OP(LDY, (uint64_t)(uintptr_t)(Et + d * 32) | PAIR(0));
            AMX_OP(LDX, (uint64_t)(uintptr_t)(hb + (d0 + d + 1) * ld) | PAIR(2));
            AMX_OP(LDY, (uint64_t)(uintptr_t)(Et + (d + 1) * 32) | PAIR(2));
            AMX_OP(FMA32, f0); AMX_OP(FMA32, f1); AMX_OP(FMA32, f2); AMX_OP(FMA32, f3);
            AMX_OP(FMA32, g0); AMX_OP(FMA32, g1); AMX_OP(FMA32, g2); AMX_OP(FMA32, g3);
          }
          for (; d < nd; d++) {
            AMX_OP(LDX, (uint64_t)(uintptr_t)(hb + (d0 + d) * ld) | PAIR(0));
            AMX_OP(LDY, (uint64_t)(uintptr_t)(Et + d * 32) | PAIR(0));
            AMX_OP(FMA32, f0); AMX_OP(FMA32, f1); AMX_OP(FMA32, f2); AMX_OP(FMA32, f3);
          }
        }
        /* row r of the block (vocabulary row v0 + r) is the Z pair at 4 (r % 16) + 2 (r / 16): 32 columns */
        for (long r = 0; r < 32; r++)
          AMX_OP(STZ, (uint64_t)(uintptr_t)(lg + r * 32) | PAIR(4 * (r & 15) + 2 * (r >> 4)));
        /* the online log-sum-exp of these 32 rows, for 32 columns at a time, 4 lanes per vector */
        const long cb = 32 * b, ncb = nc - cb < 32 ? nc - cb : 32;
        for (long t = 0; t < 32; t += 4) {
          if (t >= ncb) break;
          float32x4_t m = vld1q_f32(lg + t);
          uint32x4_t a = vdupq_n_u32(0);
          for (long r = 1; r < nv; r++) {
            const float32x4_t zr = vld1q_f32(lg + r * 32 + t);
            const uint32x4_t gt = vcgtq_f32(zr, m);
            m = vbslq_f32(gt, zr, m);
            a = vbslq_u32(gt, vdupq_n_u32((uint32_t)r), a);
          }
          float32x4_t s = vdupq_n_f32(0.0f);
          for (long r = 0; r < nv; r++) s = vaddq_f32(s, vexp(vsubq_f32(vld1q_f32(lg + r * 32 + t), m)));
          float mm[4], ss[4];
          uint32_t aa[4];
          vst1q_f32(mm, m); vst1q_f32(ss, s); vst1q_u32(aa, a);
          for (int u = 0; u < 4 && t + u < ncb; u++) {
            const long c = cb + t + u;
            if (mm[u] > mx[c]) {
              sum[c] = sum[c] * exp((double)mx[c] - (double)mm[u]) + (double)ss[u];
              mx[c] = mm[u]; arg[c] = (int32_t)(v0 + aa[u]);
            } else {
              /* this tile's terms relative to the running max: exp(z - mx) = exp(z - m) · exp(m - mx) */
              sum[c] += (double)ss[u] * exp((double)mm[u] - (double)mx[c]);
            }
          }
        }
      }
    }
    for (long t = 0; t < nc; t++) {
      top[c0 + t] = arg[t];
      zl[c0 + t] = mx[t];
      lse[c0 + t] = (float)((double)mx[t] + log(sum[t]));
      conf[c0 + t] = (float)(1.0 / sum[t]);
    }
  }
  AMX_CLR();
}
