/* dllm.ilk's GPU handle on the vulkan tier (declared in _gpu.h): open, close and poison. The weights go up in
   64 MB pieces through one staging buffer, so opening never holds a second host copy of them. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include "_gpu.h"

#define STAGE ((size_t)64 << 20)

static int upload(dllm_gpu *G, vulkan_buf *st, const vulkan_buf *dst, size_t off, const void *src, size_t bytes) {
  for (size_t o = 0; o < bytes; o += STAGE) {
    const size_t n = bytes - o < STAGE ? bytes - o : STAGE;
    memcpy(st->host, (const char *)src + o, n);
    if (vulkan_start(G->k)) return -1;
    vulkan_copy(G->k, st, 0, dst, off + o, n);
    if (vulkan_submit_wait(G->k)) return -1;
  }
  return 0;
}

/* Asahi (the M1, where this tier also runs) does not reliably give a large freed allocation back within the process:
   a 1.76 GB allocation right after closing a handle failed with VK_ERROR_OUT_OF_DEVICE_MEMORY for seconds, with 5 GB
   available (2026-12-06). So a closed handle's three device buffers are kept for the process's next open, reused
   when the sizes match and released otherwise (a lock: separate handles may live on separate threads). */
#include <pthread.h>
static vulkan_buf spare[3];
static pthread_mutex_t spare_lock = PTHREAD_MUTEX_INITIALIZER;
static int spare_take(vulkan_ctx *g, vulkan_buf *b, int i, size_t bytes) {
  pthread_mutex_lock(&spare_lock);
  const int hit = spare[i].buf && spare[i].size == bytes;
  if (hit) { *b = spare[i]; memset(&spare[i], 0, sizeof spare[i]); }
  else if (spare[i].buf) vulkan_release(g, &spare[i]);
  pthread_mutex_unlock(&spare_lock);
  return hit ? 0 : vulkan_alloc(g, b, bytes, VULKAN_DEVICE);
}

static size_t up32(size_t n) { return (n + 31) & ~(size_t)31; }

dllm_gpu *dllm_gpu_open(dllm_model *m) {
  vulkan_ctx *g = vulkan_default();
  if (!g || !m) return NULL;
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
  vulkan_buf st = { 0 };
  if (!(G->k = vulkan_cmd_new(g)) || spare_take(g, &G->w, 0, m->packed_floats * 4) ||
      spare_take(g, &G->e, 1, e_end * 4) || spare_take(g, &G->a, 2, G->a_floats * 4) ||
      vulkan_alloc(g, &G->io, 4 * (size_t)IO_N * Lp, VULKAN_STAGING) || vulkan_alloc(g, &st, STAGE, VULKAN_STAGING)) goto bad;
  uint64_t *ad = &G->A.x;                 /* offsets -> addresses */
  for (size_t i = 0; i < sizeof G->A / sizeof *ad; i++) ad[i] = G->a.addr + 4 * ad[i];
  if (upload(G, &st, &G->w, 0, m->packed, m->packed_floats * 4) ||
      upload(G, &st, &G->e, 4 * e_emb, m->emb, 4 * (size_t)V * D) ||
      upload(G, &st, &G->e, 4 * e_fn, m->final_norm, 4 * (size_t)D) ||
      upload(G, &st, &G->e, 4 * e_cos, m->rope_cos, 4 * (size_t)DLLM_MAXP * h2) ||
      upload(G, &st, &G->e, 4 * e_sin, m->rope_sin, 4 * (size_t)DLLM_MAXP * h2)) goto bad;
  for (long l = 0; l < m->layers; l++) {
    const size_t a0 = e_norm + 2 * (size_t)l * up32(D), a1 = a0 + up32(D);
    if (upload(G, &st, &G->e, 4 * a0, m->layer[l].attn_norm, 4 * (size_t)D) ||
        upload(G, &st, &G->e, 4 * a1, m->layer[l].mlp_norm, 4 * (size_t)D)) goto bad;
    G->norm[l][0] = G->e.addr + 4 * a0; G->norm[l][1] = G->e.addr + 4 * a1;
  }
  G->emb = G->e.addr + 4 * e_emb; G->fnorm = G->e.addr + 4 * e_fn;
  G->cos = G->e.addr + 4 * e_cos; G->sin = G->e.addr + 4 * e_sin;
  if (vulkan_start(G->k)) goto bad;
  vulkan_fill(G->k, &G->a, 0);
  if (vulkan_submit_wait(G->k)) goto bad;
  vulkan_release(g, &st);
  return G;
bad:
  vulkan_release(g, &st);
  dllm_gpu_close(G);
  return NULL;
}

void dllm_gpu_close(dllm_gpu *G) {
  if (!G) return;
  vulkan_buf *b[3] = { &G->w, &G->e, &G->a };
  pthread_mutex_lock(&spare_lock);
  for (int i = 0; i < 3; i++) {
    if (spare[i].buf) vulkan_release(G->g, &spare[i]);
    spare[i] = *b[i];
  }
  pthread_mutex_unlock(&spare_lock);
  vulkan_release(G->g, &G->io);
  vulkan_cmd_free(G->k);
  free(G);
}

void dllm_gpu_poison(dllm_gpu *G) {
  memset(G->io.host, 0xFF, G->io.size);
  if (!vulkan_start(G->k)) { vulkan_fill(G->k, &G->a, 0x7FC00000u); vulkan_submit_wait(G->k); }
}
