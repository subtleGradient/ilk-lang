/* dllm.ilk's C prelude: the model handle and the package's sizes. Included by the package's C files in every tier.
   The sizes of a model (d, heads, head_dim, ...) are not constants: they come from weights.toml at open and travel
   as column arguments, so the Coder weights (head_dim 64, 14/2 heads, biases, no q/k norm) use the same code. */
#ifndef DLLM_PRELUDE_H
#define DLLM_PRELUDE_H
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdio.h>
#include "_dllm.h"

#define DLLM_MAXL DLLM_MAX_LEN            /* longest row */
#define DLLM_MAXP (DLLM_MAXL + 32)        /* rope table rows: positions 0 .. MAXP - 1 */
#define DLLM_MAXLAYERS 64

typedef struct {
  const float *attn_norm, *mlp_norm;      /* [D] (mapped) */
  float *wqkv;                            /* panels of [D, (H + 2 KV) hd]: q (scaled by 1/sqrt(hd) when there is
                                             no q_norm to fold it into) | k | v */
  float *bqkv;                            /* [(H + 2 KV) hd] q|k|v bias (q part scaled likewise), or NULL */
  float *qn, *kn;                         /* [hd] q_norm (times 1/sqrt(hd)) and k_norm, or NULL (no q/k norm) */
  float *wo;                              /* panels of [H hd, D] */
  float *wi;                              /* panels of [D, 2 F]: gate | up */
  float *wmo;                             /* panels of [F, D] */
} dllm_layer;

struct dllm_model {
  long d, layers, heads, kv_heads, head_dim, ff, vocab, mask_id, eos_id, pad_id;
  double rms_eps, rope_theta;
  const float *emb;                       /* [V, D] row-major, mapped from the file: the gather and the tied head */
  const float *final_norm;                /* [D] (mapped) */
  dllm_layer layer[DLLM_MAXLAYERS];
  float *rope_cos, *rope_sin;             /* [MAXP, hd / 2] */
  float *packed; size_t packed_floats;    /* every packed matrix, scaled norm and bias: one allocation */
  void *map; size_t map_bytes;            /* the weights file, mapped read-only */
  float *ws; size_t ws_floats;            /* the arena: one allocation, reused by every call */
  size_t gen_off;                         /* generate's state: the arena after denoise's */
};

/* the arena's layout for a row of L tokens (Lp = ceil32(L)); denoise and dllm_open both use it */
typedef struct { size_t x, a, qkv, vt, o, s, bm, rr, cs, sn, gu, g, hm, top, conf, zl, lse, kb, qb, cols, end; } dllm_arena;
static inline dllm_arena dllm_layout(const dllm_model *m, long Lp) {
  dllm_arena A; size_t o = 0;
  const long D = m->d, H = m->heads, KV = m->kv_heads, hd = m->head_dim, F = m->ff;
  #define TAKE(f, n) do { A.f = o; o += (((size_t)(n)) + 31) & ~(size_t)31; } while (0)
  TAKE(x, D * Lp); TAKE(a, D * Lp); TAKE(qkv, (H + 2 * KV) * hd * Lp); TAKE(vt, Lp * KV * hd);
  TAKE(o, H * hd * Lp); TAKE(s, Lp * Lp); TAKE(bm, Lp * Lp); TAKE(rr, Lp); TAKE(cs, hd / 2 * Lp);
  TAKE(sn, hd / 2 * Lp); TAKE(gu, 2 * F * Lp); TAKE(g, F * Lp); TAKE(hm, D * Lp); TAKE(top, Lp); TAKE(conf, Lp);
  TAKE(zl, Lp); TAKE(lse, Lp); TAKE(kb, Lp); TAKE(qb, Lp); TAKE(cols, Lp);
  #undef TAKE
  A.end = o;
  return A;
}
#endif
