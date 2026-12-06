/* dllm.ilk's GPU handle on the agx tier (declared in _gpu.h): open, close and poison.
   Unified memory, and the M1 commits a buffer's memory when it is allocated, so a handle must not hold the host
   panels and a device copy of them at once (1.76 GB twice, on a 16 GB machine). dllm_gpu_open borrows the model's
   panels instead: layer by layer it allocates a device buffer, copies the layer in, points the model's layer
   pointers at the copy (host-visible, so CPU calls on m keep working, reading the same values), and drops the host
   pages. dllm_gpu_close copies each layer back and points m at it again. The extra memory at any moment is one
   layer (63 MB for Qwen3-0.6B), plus the embedding's copy (0.62 GB) and the arena (0.17 GB).
   The metal tier's _gpu.c is this file with metal's names. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
#include <sys/mman.h>
#include "_gpu.h"

static size_t up32(size_t n) { return (n + 31) & ~(size_t)31; }

/* layer l's packed floats, from its first matrix to past its last (_model.c packs them layer by layer) */
static void layer_span(const dllm_model *m, long l, const float **s, size_t *n) {
  const dllm_layer *Ly = &m->layer[l];
  const size_t D = m->d, H = m->heads, KV = m->kv_heads, hd = m->head_dim, F = m->ff, NQKV = (H + 2 * KV) * hd;
  const float *p[7] = { Ly->qn, Ly->kn, Ly->bqkv, Ly->wqkv, Ly->wo, Ly->wi, Ly->wmo };
  const size_t sz[7] = { hd, hd, NQKV, D * NQKV, H * hd * D, D * 2 * F, F * D };
  const float *lo = NULL, *hi = NULL;
  for (int i = 0; i < 7; i++)
    if (p[i]) {
      if (!lo || p[i] < lo) lo = p[i];
      if (!hi || p[i] + sz[i] > hi) hi = p[i] + sz[i];
    }
  *s = lo; *n = (size_t)(hi - lo);
}

/* point layer l's matrices from one copy of its span to another */
static void rebase(dllm_layer *Ly, const float *from, const float *to) {
  float **p[7] = { &Ly->qn, &Ly->kn, &Ly->bqkv, &Ly->wqkv, &Ly->wo, &Ly->wi, &Ly->wmo };
  for (int i = 0; i < 7; i++) if (*p[i]) *p[i] = (float *)to + (*p[i] - from);
}

/* give the whole pages inside [s, s + n) back to the system (their contents are copied back at close) */
static void drop(const float *s, size_t n) {
  const uintptr_t pg = (uintptr_t)sysconf(_SC_PAGESIZE), a = ((uintptr_t)s + pg - 1) & ~(pg - 1),
                  b = (uintptr_t)(s + n) & ~(pg - 1);
#ifdef __APPLE__
  if (b > a) madvise((void *)a, b - a, MADV_FREE);
#else
  if (b > a) madvise((void *)a, b - a, MADV_DONTNEED);
#endif
}

/* Asahi gives a freed buffer's memory back some time after vkFreeMemory, so an open right after a close can find
   the memory still taken: try for up to 10 s */
static int alloc_wait(agx_ctx *g, agx_buf *b, size_t bytes) {
  for (int i = 0; i < 100; i++) {
    if (!agx_alloc(g, b, bytes)) return 0;
    agx_release(g, b);
    struct timespec ts = { 0, 100000000 };
    nanosleep(&ts, NULL);
  }
  return -1;
}

dllm_gpu *dllm_gpu_open(dllm_model *m) {
  agx_ctx *g = m ? agx_default() : NULL;
  if (!g) return NULL;
  const float *w = m->layer[0].wqkv;      /* one GPU handle per model: a second would borrow the first's copy */
  if (w < m->packed || w >= m->packed + m->packed_floats) return NULL;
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
  if (alloc_wait(g, &G->e, e_end * 4) || alloc_wait(g, &G->a, G->a_floats * 4)) goto bad;
  uint64_t *ad = &G->A.x;                 /* offsets -> addresses */
  for (size_t i = 0; i < sizeof G->A / sizeof *ad; i++) ad[i] = G->a.addr + 4 * ad[i];
  float *e = (float *)G->e.host;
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
  for (long l = 0; l < m->layers; l++) {  /* borrow the panels, layer by layer */
    const float *s; size_t n;
    layer_span(m, l, &s, &n);
    if (alloc_wait(g, &G->wl[l], 4 * n)) goto bad;
    memcpy(G->wl[l].host, s, 4 * n);
    G->h0[l] = s; G->wn[l] = n; G->w0[l] = (const float *)G->wl[l].host;
    rebase(&m->layer[l], s, G->w0[l]);
    drop(s, n);
  }
  return G;
bad:
  dllm_gpu_close(G);
  return NULL;
}

void dllm_gpu_close(dllm_gpu *G) {
  if (!G) return;
  dllm_model *m = (dllm_model *)G->m;
  for (long l = 0; l < m->layers; l++) {  /* give the panels back, layer by layer */
    if (!G->wl[l].buf) continue;
    if (G->h0[l]) {
      memcpy((float *)G->h0[l], G->wl[l].host, 4 * G->wn[l]);
      rebase(&m->layer[l], G->w0[l], G->h0[l]);
    }
    agx_release(G->g, &G->wl[l]);
  }
  agx_release(G->g, &G->e); agx_release(G->g, &G->a);
  free(G);
}

void dllm_gpu_poison(dllm_gpu *G) { float *a = (float *)G->a.host; for (size_t i = 0; i < G->a_floats; i++) a[i] = NAN; }
