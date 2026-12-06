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
#include <stdatomic.h>
#include <pthread.h>
#include "_dllm.h"

#define DLLM_MAXL DLLM_MAX_LEN            /* longest row */
#define DLLM_MAXP (DLLM_MAXL + 32)        /* rope table rows: positions 0 .. MAXP - 1 */
#define DLLM_MAXLAYERS 64
#define DLLM_MAXT 16                      /* worker threads per handle, the caller included (DLLM_THREADS) */
#define DLLM_SLICES 8                     /* vocabulary slices of the head: fixed, so no result depends on threads */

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

/* the handle's worker threads (_pool.c) */
typedef void (*dllm_task_fn)(void *ctx, long i, int tid);
struct dllm_pool;
typedef struct { struct dllm_pool *pool; int tid; } dllm_worker;
typedef struct dllm_pool {
  int n, started;                         /* threads, the caller included; workers running */
  unsigned gen;                           /* the caller's dispatch number */
  _Atomic uint64_t next;                  /* dispatch << 40 | tasks << 20 | next task */
  _Atomic long done;                      /* tasks finished in this dispatch */
  _Atomic int active, quit;
  dllm_task_fn fn; void *ctx;
  pthread_mutex_t mu; pthread_cond_t cv;
  pthread_t th[DLLM_MAXT];
  dllm_worker w[DLLM_MAXT];
} dllm_pool;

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
  dllm_pool pool;                         /* worker threads (dllm_open starts them) */
  /* BD3LM (block diffusion, _bd3lm.c). block_diffusion: generate runs the BD3LM README schedule (weights.toml
     [config] block_diffusion = true; dllm_set "block_diffusion"). kv_off: the finished-block K/V cache in the arena
     after generate's state, allocated when block_diffusion is set at open: per layer K feature-major [KV hd][MAXC]
     then V token-major [MAXC][KV hd]. kv_on (dllm_set "kv_cache", default 1 when allocated): denoise with bs > 0
     reuses it. Rows [0, kv_n) hold the K/V of the prefix kv_ids[0, kv_n) encoded at block size kv_bs, as the prefix
     of a block starting at kv_n; dllm_poison empties it (kv_n = 0). */
  int block_diffusion, kv_on;
  size_t kv_off;
  long kv_n, kv_bs;
  int32_t kv_ids[DLLM_MAXL];
};

#define DLLM_MAXC (DLLM_MAXL + 32)        /* cache columns: rows written past the last one are padding (ceil16) */
long dllm_bd3lm_denoise(dllm_model *m, const int32_t *ids, int32_t *top, float *conf, float *zl, float *lse, long L,
                        long lo, long hi, long bs);
long dllm_bd3lm_steps(long L, long P, long steps, long bs);   /* forward steps of the BD3LM schedule */
long dllm_bd3lm_generate(dllm_model *m, int32_t *x, int32_t *at, long L, long P, long steps, long bs, long s0,
                         long s1);


int dllm_pool_start(dllm_model *m);
void dllm_pool_stop(dllm_model *m);
void dllm_pool_active(dllm_model *m, int on);
void dllm_par(dllm_model *m, long n, dllm_task_fn fn, void *ctx);

/* the arena's layout for a row of L tokens (Lp = ceil32(L)); denoise and dllm_open both use it. Each thread has
   its own attention scores s and 1/sums rr (thread t at t·Lp² and t·Lp); the head writes one slice of the
   vocabulary per DLLM_SLICES block of top, conf, zl, lse (slice k at k·Lp). */
typedef struct { size_t x, a, qkv, vt, o, s, bm, rr, cs, sn, gu, g, hm, top, conf, zl, lse, kb, qb, cols, end; } dllm_arena;
static inline dllm_arena dllm_layout(const dllm_model *m, long Lp) {
  dllm_arena A; size_t o = 0;
  const long D = m->d, H = m->heads, KV = m->kv_heads, hd = m->head_dim, F = m->ff, T = m->pool.n > 1 ? m->pool.n : 1;
  #define TAKE(f, n) do { A.f = o; o += (((size_t)(n)) + 31) & ~(size_t)31; } while (0)
  TAKE(x, D * Lp); TAKE(a, D * Lp); TAKE(qkv, (H + 2 * KV) * hd * Lp); TAKE(vt, Lp * KV * hd);
  TAKE(o, H * hd * Lp); TAKE(s, T * Lp * Lp); TAKE(bm, Lp * Lp); TAKE(rr, T * Lp); TAKE(cs, hd / 2 * Lp);
  TAKE(sn, hd / 2 * Lp); TAKE(gu, 2 * F * Lp); TAKE(g, F * Lp); TAKE(hm, D * Lp); TAKE(top, DLLM_SLICES * Lp);
  TAKE(conf, DLLM_SLICES * Lp); TAKE(zl, DLLM_SLICES * Lp); TAKE(lse, DLLM_SLICES * Lp); TAKE(kb, Lp); TAKE(qb, Lp); TAKE(cols, Lp);
  #undef TAKE
  A.end = o;
  return A;
}
#endif
