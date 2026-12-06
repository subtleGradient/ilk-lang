/* PROTOTYPE (proto/bench/dllm_toks, task-dllm-max-tokens-per-second): a Fast-dLLM-style dual cache for dllm's
   MDLM step. CONTRACT CHANGE: the result is not the oracle's; it is measured against the golden tokens.

   proto_denoise_cached(m, ids, top, conf, L, lo, hi, refresh):
     refresh = 1: the full step (as ilk_denoise__c99), and every layer's rotated K and transposed V of the whole row
                  are kept in a cache;
     refresh = 0: only the columns [lo, hi) (the current block) go through the encoder. Their queries attend over
                  every key: the block's own K/V fresh, every other column's from the cache (stale since the last
                  refresh). The head runs at the block's masked positions, as denoise does.
   Appended to the profile-lens unity build after denoise.c, so it reuses denoise.c's static stage helpers. Not a
   cell: it allocates (the cache and its scratch, once per row length) and is not thread-count invariant-checked. */

static float *pc_K, *pc_VT, *pc_buf;
static long pc_Lp, pc_layers;

typedef struct {
  dllm_model *m;
  float *q, *Kc, *VTc, *o, *s, *rr, *bias;
  long B, Bp, Lqf, Lpf;
} pc_attn_job;

static void pc_attn(void *c, long h, int tid)
{
  pc_attn_job *j = c;
  dllm_model *m = j->m;
  const long hd = m->head_dim, kvh = h / (m->heads / m->kv_heads), NK = m->kv_heads * hd;
  float *s = j->s + (size_t)tid * j->Lqf * j->Bp, *rr = j->rr + tid * j->Bp;
  ilk_gemm(s, j->bias, j->q + h * hd * j->Bp, j->Kc + kvh * hd * j->Lpf, j->B, j->Lqf, hd, j->Bp, j->Bp, j->Bp,
           j->Lpf, 32, 32);
  ilk_softmax(s, rr, j->Lqf, j->B, j->Bp);
  ilk_gemm(j->o + h * hd * j->Bp, NULL, s, j->VTc + kvh * hd, j->B, hd, j->Lqf, j->Bp, j->Bp, j->Bp, NK, 32, 32);
  ilk_colscale(j->o + h * hd * j->Bp, rr, hd, j->B, j->Bp);
}

static int pc_alloc(dllm_model *m, long Lp)
{
  const long NK = m->kv_heads * m->head_dim;
  if (pc_Lp == Lp && pc_layers == m->layers) return 0;
  free(pc_K); free(pc_VT); free(pc_buf);
  pc_K = aligned_alloc(128, (size_t)m->layers * NK * Lp * sizeof(float));
  pc_VT = aligned_alloc(128, (size_t)m->layers * Lp * NK * sizeof(float));
  pc_buf = NULL;
  pc_Lp = Lp; pc_layers = m->layers;
  return pc_K && pc_VT ? 0 : -1;
}

static void pc_merge(dn_job *j, long n, long V)
{
  for (long c = 0; c < n; c++) {
    long b = 0;
    for (long k = 1; k < DLLM_SLICES && k * j->vs < V; k++) if (j->z1[k * j->Lp + c] > j->z1[b * j->Lp + c]) b = k;
    const double zm = j->z1[b * j->Lp + c];
    double sum = 0.0;
    for (long k = 0; k < DLLM_SLICES && k * j->vs < V; k++) sum += exp((double)j->l1[k * j->Lp + c] - zm);
    j->t1[c] = (int32_t)(b * j->vs) + j->t1[b * j->Lp + c];
    j->c1[c] = (float)(1.0 / sum);
  }
}

long proto_denoise_cached(void *mm, const int32_t *ids, int32_t *top, float *conf, long L, long lo, long hi,
                          long refresh)
{
  dllm_model *m = (dllm_model *)mm;
  if (L < 1 || L > DLLM_MAXL || lo < 0 || lo >= hi || hi > L) return -1;
  const long D = m->d, H = m->heads, KV = m->kv_heads, hd = m->head_dim, F = m->ff, V = m->vocab;
  const long NQ = H * hd, NK = KV * hd;
  const long Lp = (L + 31) & ~31L, Lq = (L + 15) & ~15L;
  if (pc_alloc(m, Lp)) return -4;
  if (refresh) {                          /* the full step (ilk_denoise__c99's body), keeping K and V^T per layer */
    const dllm_arena A = dllm_layout(m, Lp);
    float *w = m->ws;
    dn_job j = {0};
    j.m = m; j.Lp = Lp; j.Lq = Lq;
    j.x = w + A.x; j.a = w + A.a; j.q = w + A.qkv; j.k = j.q + NQ * Lp; j.v = j.k + NK * Lp; j.vt = w + A.vt;
    j.o = w + A.o; j.s = w + A.s; j.rr = w + A.rr; j.cs = w + A.cs; j.sn = w + A.sn; j.gu = w + A.gu; j.g = w + A.g;
    float *bm = w + A.bm;
    int32_t *kb = (int32_t *)(w + A.kb), *qb = (int32_t *)(w + A.qb);
    dllm_pool_active(m, 1);
    ilk_embed(j.x, m->emb, ids, D, L, Lp, V);
    ilk_rope_gather(j.cs, j.sn, m->rope_cos, m->rope_sin, hd, 0, L, Lp, DLLM_MAXP);
    j.bias = NULL;
    if (Lq > L) {
      for (long i = 0; i < Lq; i++) kb[i] = qb[i] = i < L ? 0 : (int32_t)1 << 30;
      ilk_mask(bm, kb, qb, Lq, Lq, Lp);
      j.bias = bm;
    }
    for (long l = 0; l < m->layers; l++) {
      const dllm_layer *W = &m->layer[l];
      j.W = W;
      dn_rmsnorm(&j, W->attn_norm);
      dn_gemm(&j, j.q, NULL, j.a, W->wqkv, NQ + 2 * NK, D);
      dllm_par(m, H + KV + (NK + 127) / 128, dn_heads, &j);
      memcpy(pc_K + (size_t)l * NK * Lp, j.k, (size_t)NK * Lp * sizeof(float));
      memcpy(pc_VT + (size_t)l * Lp * NK, j.vt, (size_t)Lq * NK * sizeof(float));
      dllm_par(m, H, dn_attn, &j);
      dn_gemm(&j, j.x, j.x, j.o, W->wo, D, NQ);
      dn_rmsnorm(&j, W->mlp_norm);
      dn_gemm(&j, j.gu, NULL, j.a, W->wi, 2 * F, D);
      dllm_par(m, (Lq + DN_GC - 1) / DN_GC, dn_swiglu, &j);
      dn_gemm(&j, j.x, j.x, j.g, W->wmo, D, F);
    }
    dllm_pool_active(m, 0);
    /* the head over the block: as a cached step would see it, so a refresh step and a cached step share code */
  }
  /* the block's columns through the encoder, against the cache */
  const long B = hi - lo, Bq = (B + 15) & ~15L, Bp = (B + 31) & ~31L, T = m->pool.n > 1 ? m->pool.n : 1;
  const size_t need = (size_t)D * Bp * 2 + (size_t)(NQ + 2 * NK) * Bp + (size_t)Bp * NK + (size_t)NQ * Bp
                      + (size_t)T * Lq * Bp + (size_t)T * Bp + (size_t)Lq * Bp + (size_t)hd * Bp
                      + (size_t)2 * F * Bp + (size_t)F * Bp + (size_t)D * Bp + 4 * DLLM_SLICES * Bp + 4096;
  static size_t have;
  if (!pc_buf || have < need) { free(pc_buf); pc_buf = aligned_alloc(128, ((need * 4 + 127) / 128) * 128); have = need; }
  if (!pc_buf) return -4;
  float *p = pc_buf;
  #define TAKE(n) (p += (((size_t)(n)) + 31) & ~(size_t)31, p - ((((size_t)(n)) + 31) & ~(size_t)31))
  dn_job j = {0};
  j.m = m; j.Lp = Bp; j.Lq = Bq;
  j.x = TAKE(D * Bp); j.a = TAKE(D * Bp); j.q = TAKE((NQ + 2 * NK) * Bp); j.k = j.q + NQ * Bp; j.v = j.k + NK * Bp;
  j.vt = TAKE(Bp * NK); j.o = TAKE(NQ * Bp);
  float *s = TAKE(T * Lq * Bp), *rr = TAKE(T * Bp), *bm = TAKE(Lq * Bp);
  j.cs = TAKE(hd / 2 * Bp); j.sn = TAKE(hd / 2 * Bp); j.gu = TAKE(2 * F * Bp); j.g = TAKE(F * Bp); j.hm = TAKE(D * Bp);
  j.t1 = (int32_t *)TAKE(DLLM_SLICES * Bp); j.c1 = TAKE(DLLM_SLICES * Bp); j.z1 = TAKE(DLLM_SLICES * Bp);
  j.l1 = TAKE(DLLM_SLICES * Bp);
  #undef TAKE
  int32_t kb[DLLM_MAXL + 32], qb[64 + 32], cols[64 + 32];
  if (B > 64) return -1;
  dllm_pool_active(m, 1);
  ilk_embed(j.x, m->emb, ids + lo, D, B, Bp, V);
  ilk_rope_gather(j.cs, j.sn, m->rope_cos, m->rope_sin, hd, lo, B, Bp, DLLM_MAXP);
  float *bias = NULL;
  if (Lq > L) {
    for (long i = 0; i < Lq; i++) kb[i] = i < L ? 0 : (int32_t)1 << 30;
    for (long i = 0; i < Bq; i++) qb[i] = 0;
    ilk_mask(bm, kb, qb, Lq, Bq, Bp);
    bias = bm;
  }
  pc_attn_job aj = {m, j.q, NULL, NULL, j.o, s, rr, bias, Bq, Bp, Lq, Lp};
  for (long l = 0; l < m->layers; l++) {
    const dllm_layer *W = &m->layer[l];
    float *Kc = pc_K + (size_t)l * NK * Lp, *VTc = pc_VT + (size_t)l * Lp * NK;
    j.W = W;
    dn_rmsnorm(&j, W->attn_norm);
    dn_gemm(&j, j.q, NULL, j.a, W->wqkv, NQ + 2 * NK, D);
    dllm_par(m, H + KV + (NK + 127) / 128, dn_heads, &j);
    for (long r = 0; r < NK; r++) memcpy(Kc + r * Lp + lo, j.k + r * Bp, B * sizeof(float));
    memcpy(VTc + lo * NK, j.vt, (size_t)B * NK * sizeof(float));
    aj.Kc = Kc; aj.VTc = VTc;
    dllm_par(m, H, pc_attn, &aj);
    dn_gemm(&j, j.x, j.x, j.o, W->wo, D, NQ);
    dn_rmsnorm(&j, W->mlp_norm);
    dn_gemm(&j, j.gu, NULL, j.a, W->wi, 2 * F, D);
    dllm_par(m, (Bq + DN_GC - 1) / DN_GC, dn_swiglu, &j);
    dn_gemm(&j, j.x, j.x, j.g, W->wmo, D, F);
  }
  dn_rmsnorm(&j, m->final_norm);
  long n = 0;
  for (long c = 0; c < B; c++) if (ids[lo + c] == m->mask_id) cols[n++] = (int32_t)c;
  if (n) {
    j.n = n;
    j.ldh = (n + 31) & ~31L;
    j.vs = ((V + DLLM_SLICES - 1) / DLLM_SLICES + 31) & ~31L;
    ilk_gather(j.hm, j.a, cols, D, n, Bp, j.ldh);
    dllm_par(m, DLLM_SLICES, dn_head, &j);
    pc_merge(&j, n, V);
  }
  dllm_pool_active(m, 0);
  for (long c = 0, i = 0; c < B; c++) {
    const int masked = i < n && cols[i] == c;
    top[c] = masked ? j.t1[i] : -1;
    conf[c] = masked ? j.c1[i] : -1.0f;
    i += masked;
  }
  return n;
}

/* proto_hm: copy the last ilk_denoise call's final hidden states at its masked positions (the head's input, the
   arena's hm: [D][ldh], ldh = ceil32(n)) into out [n][D]. For the Horizon Constant measurement (hz.py). */
long proto_hm(void *mm, long L, long n, float *out)
{
  dllm_model *m = (dllm_model *)mm;
  const long Lp = (L + 31) & ~31L, ldh = (n + 31) & ~31L;
  const dllm_arena A = dllm_layout(m, Lp);
  const float *hm = m->ws + A.hm;
  for (long c = 0; c < n; c++)
    for (long d = 0; d < m->d; d++) out[c * m->d + d] = hm[d * ldh + c];
  return n;
}
