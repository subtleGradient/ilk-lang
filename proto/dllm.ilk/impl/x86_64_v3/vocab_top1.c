/* vocab_top1: the x86_64_v3 tier (AVX2 and FMA). The contract (signature, law, evidence, cage) is in ../../spec.ilk.
   Tiles of 6 vocabulary rows by 16 hidden columns: per feature d, 6 broadcasts of E[v, d] (rows read in order, so
   each row streams) and two vector loads of h[d, c..c + 16], 12 FMAs into 12 accumulators; each logit is a dot
   product summed in d order with one FMA per term. Then, per column, online: the running max and the arg-max (the
   lowest row among equal logits: rows are compared in order, a later one only wins when strictly greater), the
   running sum rescaled in double when the max rises, and the tile's terms exp(z - max) summed in float (a vector
   Cephes expf, clamped at -87.33654 like expneg) and added to the double sum.
   Columns are read up to ceil(n / 16)·16 ≤ ld (gather pads with zeros); only n are written. */
#include "_prelude.h"
#include "ilk.h"
#include <immintrin.h>

#pragma GCC push_options
#pragma GCC target("avx2,fma")

static inline __m256 vt_exp(__m256 x)
{
  x = _mm256_max_ps(x, _mm256_set1_ps(-87.33654f));
  const __m256 n = _mm256_round_ps(_mm256_mul_ps(x, _mm256_set1_ps(1.44269504088896341f)),
                                   _MM_FROUND_TO_NEAREST_INT | _MM_FROUND_NO_EXC);
  __m256 r = _mm256_fnmadd_ps(n, _mm256_set1_ps(0.693359375f), x);
  r = _mm256_fnmadd_ps(n, _mm256_set1_ps(-2.12194440e-4f), r);
  __m256 p = _mm256_set1_ps(1.9875691500e-4f);
  p = _mm256_fmadd_ps(p, r, _mm256_set1_ps(1.3981999507e-3f));
  p = _mm256_fmadd_ps(p, r, _mm256_set1_ps(8.3334519073e-3f));
  p = _mm256_fmadd_ps(p, r, _mm256_set1_ps(4.1665795894e-2f));
  p = _mm256_fmadd_ps(p, r, _mm256_set1_ps(1.6666665459e-1f));
  p = _mm256_fmadd_ps(p, r, _mm256_set1_ps(5.0000001201e-1f));
  p = _mm256_fmadd_ps(_mm256_mul_ps(p, r), r, _mm256_add_ps(r, _mm256_set1_ps(1.0f)));
  const __m256i e = _mm256_slli_epi32(_mm256_add_epi32(_mm256_cvtps_epi32(n), _mm256_set1_epi32(127)), 23);
  return _mm256_mul_ps(p, _mm256_castsi256_ps(e));
}

void ilk_vocab_top1__x86_64_v3(int32_t *top, float *conf, float *zl, float *lse, const float *h, const float *E,
                               long D, long V, long n, long ld)
{
  float zt[6][16] __attribute__((aligned(32)));
  float mx[16] __attribute__((aligned(32)));
  int32_t arg[16] __attribute__((aligned(32)));
  double sum[16];
  for (long c0 = 0; c0 < n; c0 += 16) {
    const long nc = n - c0 < 16 ? n - c0 : 16;
    for (int t = 0; t < 16; t++) { mx[t] = -INFINITY; sum[t] = 0.0; arg[t] = 0; }
    const float *hc = h + c0;
    for (long v0 = 0; v0 < V; v0 += 6) {
      const long nv = V - v0 < 6 ? V - v0 : 6;
      const float *e[6];
      for (long r = 0; r < 6; r++) e[r] = E + (v0 + (r < nv ? r : 0)) * D;
      __m256 a00 = _mm256_setzero_ps(), a01 = a00, a10 = a00, a11 = a00, a20 = a00, a21 = a00;
      __m256 a30 = a00, a31 = a00, a40 = a00, a41 = a00, a50 = a00, a51 = a00;
      const float *e0 = e[0], *e1 = e[1], *e2 = e[2], *e3 = e[3], *e4 = e[4], *e5 = e[5];
      const float *hd = hc;
      for (long d = 0; d < D; d++) {
        const __m256 x0 = _mm256_loadu_ps(hd), x1 = _mm256_loadu_ps(hd + 8);
        __m256 b;
        b = _mm256_broadcast_ss(e0 + d); a00 = _mm256_fmadd_ps(b, x0, a00); a01 = _mm256_fmadd_ps(b, x1, a01);
        b = _mm256_broadcast_ss(e1 + d); a10 = _mm256_fmadd_ps(b, x0, a10); a11 = _mm256_fmadd_ps(b, x1, a11);
        b = _mm256_broadcast_ss(e2 + d); a20 = _mm256_fmadd_ps(b, x0, a20); a21 = _mm256_fmadd_ps(b, x1, a21);
        b = _mm256_broadcast_ss(e3 + d); a30 = _mm256_fmadd_ps(b, x0, a30); a31 = _mm256_fmadd_ps(b, x1, a31);
        b = _mm256_broadcast_ss(e4 + d); a40 = _mm256_fmadd_ps(b, x0, a40); a41 = _mm256_fmadd_ps(b, x1, a41);
        b = _mm256_broadcast_ss(e5 + d); a50 = _mm256_fmadd_ps(b, x0, a50); a51 = _mm256_fmadd_ps(b, x1, a51);
        hd += ld;
      }
      _mm256_store_ps(zt[0], a00); _mm256_store_ps(zt[0] + 8, a01);
      _mm256_store_ps(zt[1], a10); _mm256_store_ps(zt[1] + 8, a11);
      _mm256_store_ps(zt[2], a20); _mm256_store_ps(zt[2] + 8, a21);
      _mm256_store_ps(zt[3], a30); _mm256_store_ps(zt[3] + 8, a31);
      _mm256_store_ps(zt[4], a40); _mm256_store_ps(zt[4] + 8, a41);
      _mm256_store_ps(zt[5], a50); _mm256_store_ps(zt[5] + 8, a51);
      for (int hv = 0; hv < 2; hv++) {
        if (8 * hv >= nc) break;
        const __m256 m0 = _mm256_load_ps(mx + 8 * hv);
        __m256 m = m0;
        __m256i a = _mm256_load_si256((const __m256i *)(arg + 8 * hv));
        for (long r = 0; r < nv; r++) {
          const __m256 z = _mm256_load_ps(zt[r] + 8 * hv);
          const __m256 gt = _mm256_cmp_ps(z, m, _CMP_GT_OQ);
          m = _mm256_blendv_ps(m, z, gt);
          a = _mm256_castps_si256(_mm256_blendv_ps(_mm256_castsi256_ps(a),
                                                   _mm256_castsi256_ps(_mm256_set1_epi32((int)(v0 + r))), gt));
        }
        /* columns whose max rose: rescale the running sum (double) */
        const int up = _mm256_movemask_ps(_mm256_cmp_ps(m, m0, _CMP_GT_OQ));
        if (up) {
          float mn[8], mo[8];
          _mm256_storeu_ps(mn, m); _mm256_storeu_ps(mo, m0);
          for (int u = 0; u < 8; u++)
            if (up >> u & 1) sum[8 * hv + u] *= exp((double)mo[u] - (double)mn[u]);
        }
        __m256 s = _mm256_setzero_ps();
        for (long r = 0; r < nv; r++) s = _mm256_add_ps(s, vt_exp(_mm256_sub_ps(_mm256_load_ps(zt[r] + 8 * hv), m)));
        float ss[8];
        _mm256_storeu_ps(ss, s);
        for (int u = 0; u < 8; u++) sum[8 * hv + u] += (double)ss[u];
        _mm256_store_ps(mx + 8 * hv, m);
        _mm256_store_si256((__m256i *)(arg + 8 * hv), a);
      }
    }
    for (long t = 0; t < nc; t++) {
      top[c0 + t] = arg[t];
      zl[c0 + t] = mx[t];
      lse[c0 + t] = (float)((double)mx[t] + log(sum[t]));
      conf[c0 + t] = (float)(1.0 / sum[t]);
    }
  }
}

#pragma GCC pop_options
