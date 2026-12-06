/* BD3LM (Qwen3-0.6B block diffusion): the finished-block K/V cache and the README's block schedule, for the
   portable tier. The oracle is proto/dllm/ref/spec.py (bd3lm_generate, BlockCache, bd3lm_block_logits).

   denoise with bs > 0 and the cache on: rows [0, lo) are the prefix, rows [lo, L) the block. The prefix's K/V come
   from the cache: the longest reusable part is kept and the rest encoded once (reading the cache), then only the
   block's rows are encoded, reading the cached K/V and themselves. The result equals the uncached denoise (a full
   row whose rows before lo never read rows from lo on), to float32 rounding; the evidence checks both.

   The cache lives in the arena (kv_off), K feature-major [KV hd][MAXC] per layer (the score gemm reads it as Q with
   ldq = MAXC) and V token-major [MAXC][KV hd] (the value gemm reads it as Q with ldq = KV hd), so the new rows'
   K/V are written straight into it by two cells (transpose) and attention reads cached and new keys as one. */
#include "_prelude.h"
#include "ilk.h"

static inline float *kcache(dllm_model *m, long l) {
  const size_t NK = (size_t)m->kv_heads * m->head_dim;
  return m->ws + m->kv_off + (size_t)l * 2 * NK * DLLM_MAXC;
}
static inline float *vcache(dllm_model *m, long l) { return kcache(m, l) + (size_t)m->kv_heads * m->head_dim * DLLM_MAXC; }

/* the staircase id of canvas row i: 2 (i / bs), plus 1 from the block start lo on (rows before lo never read rows
   from lo on, even in their own physical block) */
static inline int32_t stair(long i, long bs, long lo) { return (int32_t)(2 * (i / bs) + (i >= lo)); }

/* Encode canvas rows [c, c + n) (ids is the whole canvas) reading the cached rows [0, c), and write their K/V into
   cache rows [c, c + Lq) (Lq covers the key padding up to ceil16(c + n)). Leaves the final-normed hidden states of
   the new rows in the arena's a [D][Lp] when head is set. Returns Lp. */
static long encode(dllm_model *m, const int32_t *ids, long c, long n, long bs, long lo, int head)
{
  const long D = m->d, H = m->heads, KV = m->kv_heads, hd = m->head_dim, F = m->ff, V = m->vocab;
  const long NQ = H * hd, NK = KV * hd, rep = H / KV;
  const long J = (c + n + 15) & ~15L;                    /* keys: cached + new, padded to 16 */
  const long Lq = (J - c + 15) & ~15L, Lp = (Lq + 31) & ~31L;
  const long big = ((J > Lq ? J : Lq) + 31) & ~31L;      /* the arena layout must hold s and bm [J][Lp] */
  const dllm_arena A = dllm_layout(m, big);
  float *w = m->ws;
  float *x = w + A.x, *a = w + A.a, *q = w + A.qkv, *k = q + NQ * Lp, *v = k + NK * Lp, *kt = w + A.vt;
  float *o = w + A.o, *s = w + A.s, *bm = w + A.bm, *rr = w + A.rr, *cs = w + A.cs, *sn = w + A.sn;
  float *gu = w + A.gu, *g = w + A.g;
  int32_t *kb = (int32_t *)(w + A.kb), *qb = (int32_t *)(w + A.qb);

  ilk_embed(x, m->emb, ids + c, D, n, Lp, V);
  ilk_rope_gather(cs, sn, m->rope_cos, m->rope_sin, hd, c, n, Lp, DLLM_MAXP);
  for (long j = 0; j < J; j++) kb[j] = j < c + n ? stair(j, bs, lo) : (int32_t)1 << 30;
  for (long i = 0; i < Lq; i++) qb[i] = i < n ? stair(c + i, bs, lo) : (int32_t)1 << 30;
  ilk_mask(bm, kb, qb, J, Lq, Lp);
  for (long l = 0; l < m->layers; l++) {
    const dllm_layer *W = &m->layer[l];
    float *kc = kcache(m, l), *vc = vcache(m, l);
    ilk_rmsnorm(a, x, W->attn_norm, D, Lq, Lp);
    ilk_gemm(q, NULL, a, W->wqkv, Lq, NQ + 2 * NK, D, Lp, Lp, Lp, 32, 32, 32 * D);
    if (W->bqkv) ilk_addbias(q, W->bqkv, NQ + 2 * NK, Lq, Lp);
    if (W->qn) { ilk_qknorm(q, W->qn, H, hd, Lq, Lp); ilk_qknorm(k, W->kn, KV, hd, Lq, Lp); }
    ilk_rope_heads(q, cs, sn, H, hd, Lq, Lp);
    ilk_rope_heads(k, cs, sn, KV, hd, Lq, Lp);
    ilk_transpose(kt, k, NK, Lq, Lp, NK);                  /* k [NK][Lp] -> [Lq][NK] -> cache columns c .. c+Lq */
    ilk_transpose(kc + c, kt, Lq, NK, NK, DLLM_MAXC);
    ilk_transpose(vc + c * NK, v, NK, Lq, Lp, NK);         /* v straight into the token-major cache rows */
    for (long h = 0; h < H; h++) {
      const long kvh = h / rep;
      ilk_gemm(s, bm, q + h * hd * Lp, kc + kvh * hd * DLLM_MAXC, Lq, J, hd, Lp, Lp, Lp, DLLM_MAXC, 32, 32);
      ilk_softmax(s, rr, J, Lq, Lp);
      ilk_gemm(o + h * hd * Lp, NULL, s, vc + kvh * hd, Lq, hd, J, Lp, Lp, Lp, NK, 32, 32);
      ilk_colscale(o + h * hd * Lp, rr, hd, Lq, Lp);
    }
    ilk_gemm(x, x, o, W->wo, Lq, D, NQ, Lp, Lp, Lp, 32, 32, 32 * NQ);
    ilk_rmsnorm(a, x, W->mlp_norm, D, Lq, Lp);
    ilk_gemm(gu, NULL, a, W->wi, Lq, 2 * F, D, Lp, Lp, Lp, 32, 32, 32 * D);
    ilk_swiglu(g, gu, F, Lq, Lp);
    ilk_gemm(x, x, g, W->wmo, Lq, D, F, Lp, Lp, Lp, 32, 32, 32 * F);
  }
  if (head) ilk_rmsnorm(a, x, m->final_norm, D, Lq, Lp);
  return Lp;
}

long dllm_bd3lm_denoise(dllm_model *m, const int32_t *ids, int32_t *top, float *conf, float *zl, float *lse, long L,
                        long lo, long hi, long bs)
{
  if (!m->kv_off) return -1;
  /* the prefix [0, lo): reuse the cached rows that are still valid, encode the rest once */
  if (m->kv_bs != bs) m->kv_n = 0;
  long same = 0;
  while (same < m->kv_n && same < lo && m->kv_ids[same] == ids[same]) same++;
  /* rows of a physical block that was complete when they were encoded hold for any longer prefix; rows of the
     block the cached prefix ended in hold only for that same prefix */
  const long r = (same == lo && m->kv_n == lo) ? lo : same / bs * bs;
  if (r < lo) {
    encode(m, ids, r, lo - r, bs, lo, 0);
    memcpy(m->kv_ids + r, ids + r, (size_t)(lo - r) * sizeof(int32_t));
  }
  m->kv_n = lo; m->kv_bs = bs;
  /* the block [lo, L): encoded on top of the prefix (its K/V land past kv_n: scratch for the next call) */
  const long D = m->d, V = m->vocab;
  long n = 0;
  int32_t cols[DLLM_MAXL];
  for (long p = lo; p < hi; p++) if (ids[p] == m->mask_id) cols[n++] = (int32_t)(p - lo);
  long Lp = L > lo ? encode(m, ids, lo, L - lo, bs, lo, n > 0) : 0;
  float *a = NULL, *hm = NULL;
  int32_t *t1 = NULL; float *c1 = NULL, *z1 = NULL, *l1 = NULL;
  if (n) {
    const long J = (L + 15) & ~15L, Lq = (J - lo + 15) & ~15L;
    const long big = ((J > Lq ? J : Lq) + 31) & ~31L;
    const dllm_arena B = dllm_layout(m, big);            /* the layout the block's encode used */
    a = m->ws + B.a; hm = m->ws + B.hm;
    t1 = (int32_t *)(m->ws + B.top); c1 = m->ws + B.conf; z1 = m->ws + B.zl; l1 = m->ws + B.lse;
    const long ldh = (n + 31) & ~31L;
    ilk_gather(hm, a, cols, D, n, Lp, ldh);
    ilk_vocab_top1(t1, c1, z1, l1, hm, m->emb, D, V, n, ldh);
  }
  for (long p = lo, j = 0; p < hi; p++) {
    const int masked = j < n && cols[j] == p - lo;
    top[p - lo] = masked ? t1[j] : -1;
    conf[p - lo] = masked ? c1[j] : -1.0f;
    if (zl) zl[p - lo] = masked ? z1[j] : 0.0f;
    if (lse) lse[p - lo] = masked ? l1[j] : 0.0f;
    j += masked;
  }
  return n;
}

/* The README BD3LM schedule (spec.py bd3lm_generate, temperature 0, low-confidence remasking, stop "block"): the
   canvas x[0, L) holds the prompt (P tokens) then masks. Blocks are physical: each fills the current block of bs
   (the first one may be shorter), steps per block spb = ceil(steps / ceil((L - P) / bs)), a block of cur rows runs
   min(cur, spb) steps committing base + (i < rem) each (base, rem = divmod(cur, spb)). Steps are numbered over the
   whole generation, so s0 .. s1 can resume or watch it. A block starts only if no earlier generated block holds
   <|im_end|> (the framework's stop rule): after that every step is a no-op and the masks stay. Each step is one
   denoise over x[0, T1) with lo = T0 (the block), bs > 0. */
long dllm_bd3lm_steps(long L, long P, long steps, long bs)
{
  const long N = L - P;
  if (L > DLLM_MAXL || P < 0 || N < 1 || bs < 1 || steps < 1) return -1;
  const long nb = (N + bs - 1) / bs, spb = (steps + nb - 1) / nb;
  long total = 0;
  for (long T0 = P; T0 < L;) {
    const long cur = (bs - T0 % bs) < (L - T0) ? (bs - T0 % bs) : (L - T0);
    total += cur < spb ? cur : spb;
    T0 += cur;
  }
  return total;
}

long dllm_bd3lm_generate(dllm_model *m, int32_t *x, int32_t *at, long L, long P, long steps, long bs, long s0,
                         long s1)
{
  const long total = dllm_bd3lm_steps(L, P, steps, bs);
  if (total < 0) return -1;
  if (s0 < 0 || s0 > s1 || s1 > total) return -3;
  const long nb = (L - P + bs - 1) / bs, spb = (steps + nb - 1) / nb;
  int32_t *top = (int32_t *)(m->ws + m->gen_off);
  float *conf = m->ws + m->gen_off + DLLM_MAXL;
  long s = 0;
  for (long T0 = P; T0 < L && s < s1;) {
    const long cur = (bs - T0 % bs) < (L - T0) ? (bs - T0 % bs) : (L - T0), T1 = T0 + cur;
    const long ns = cur < spb ? cur : spb, base = cur / spb, rem = cur % spb;
    if (s + ns > s0) {
      for (long p = P; p < T0; p++) if (x[p] == m->eos_id) return 0;    /* stopped after an earlier block */
      for (long i = 0; i < ns; i++) {
        const long step = s + i;
        if (step < s0) continue;
        if (step >= s1) break;
        const long k = base + (i < rem);
        const long n = ilk_denoise(m, x, top, conf, NULL, NULL, T1, T0, T1, bs);
        if (n < 0) return n;
        for (long j = 0; j < k && j < n; j++) {
          long best = -1;
          for (long p = 0; p < cur; p++)
            if (top[p] >= 0 && (best < 0 || conf[p] > conf[best])) best = p;
          x[T0 + best] = top[best];
          if (at) at[T0 + best] = (int32_t)step;
          top[best] = -1;
        }
      }
    }
    s += ns;
    T0 = T1;
  }
  return 0;
}
