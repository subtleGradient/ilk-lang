/* dllm.ilk's GPU handle on the agx tier (declared in _gpu.h): open, close and poison. Unified memory: the weights
   are copied once into device-local, host-visible buffers. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include "_gpu.h"

static size_t up32(size_t n) { return (n + 31) & ~(size_t)31; }

dllm_gpu *dllm_gpu_open(dllm_model *m) {
  agx_ctx *g = m ? agx_default() : NULL;
  if (!g) return NULL;
  dllm_gpu *G = calloc(1, sizeof *G);
  if (!G) return NULL;
  G->g = g; G->m = m; G->host_w = m->packed;
  const long D = m->d, H = m->heads, KV = m->kv_heads, hd = m->head_dim, F = m->ff, V = m->vocab, Lp = DLLM_MAXL;
  const long NQKV = (H + 2 * KV) * hd, h2 = hd / 2;
  G->T = (V + DLLM_GPU_C - 1) / DLLM_GPU_C;
  /* e: embedding, final norm, the layers' norms, rope tables */
  const size_t e_emb = 0, e_fn = up32((size_t)V * D), e_norm = e_fn + up32(D), e_cos = e_norm + 2 * (size_t)m->layers * up32(D),
               e_sin = e_cos + up32((size_t)DLLM_MAXP * h2), e_end = e_sin + up32((size_t)DLLM_MAXP * h2);
  size_t o = 0;
  #define TAKE(f, n) (G->A.f = o, o += up32((size_t)(n)))
  TAKE(x, D * Lp); TAKE(a, D * Lp); TAKE(qkv, NQKV * Lp); TAKE(vt, Lp * KV * hd); TAKE(o, H * hd * Lp);
  TAKE(s, H * Lp * Lp); TAKE(r, H * Lp); TAKE(bm, Lp * Lp); TAKE(cs, h2 * Lp); TAKE(sn, h2 * Lp); TAKE(gu, 2 * F * Lp);
  TAKE(g, F * Lp); TAKE(hm, D * Lp); TAKE(pz, G->T * Lp); TAKE(pi, G->T * Lp); TAKE(ls, G->T * Lp); TAKE(io, IO_N * Lp);
  #undef TAKE
  G->a_floats = o;
  if (agx_alloc(g, &G->w, m->packed_floats * 4) || agx_alloc(g, &G->e, e_end * 4) || agx_alloc(g, &G->a, G->a_floats * 4)) {
    dllm_gpu_close(G);
    return NULL;
  }
  uint64_t *ad = &G->A.x;                 /* offsets -> addresses */
  for (size_t i = 0; i < sizeof G->A / sizeof *ad; i++) ad[i] = G->a.addr + 4 * ad[i];
  float *e = (float *)G->e.host;
  memcpy(G->w.host, m->packed, m->packed_floats * 4);
  memcpy(e + e_emb, m->emb, 4 * (size_t)V * D);
  memcpy(e + e_fn, m->final_norm, 4 * (size_t)D);
  memcpy(e + e_cos, m->rope_cos, 4 * (size_t)DLLM_MAXP * h2);
  memcpy(e + e_sin, m->rope_sin, 4 * (size_t)DLLM_MAXP * h2);
  for (long l = 0; l < m->layers; l++) {
    const size_t a0 = e_norm + 2 * (size_t)l * up32(D), a1 = a0 + up32(D);
    memcpy(e + a0, m->layer[l].attn_norm, 4 * (size_t)D);
    memcpy(e + a1, m->layer[l].mlp_norm, 4 * (size_t)D);
    G->norm[l][0] = G->e.addr + 4 * a0; G->norm[l][1] = G->e.addr + 4 * a1;
  }
  G->emb = G->e.addr + 4 * e_emb; G->fnorm = G->e.addr + 4 * e_fn;
  G->cos = G->e.addr + 4 * e_cos; G->sin = G->e.addr + 4 * e_sin;
  memset(G->a.host, 0, G->a_floats * 4);
  return G;
}

void dllm_gpu_close(dllm_gpu *G) {
  if (!G) return;
  agx_release(G->g, &G->w); agx_release(G->g, &G->e); agx_release(G->g, &G->a);
  free(G);
}

void dllm_gpu_poison(dllm_gpu *G) { float *a = (float *)G->a.host; for (size_t i = 0; i < G->a_floats; i++) a[i] = NAN; }
