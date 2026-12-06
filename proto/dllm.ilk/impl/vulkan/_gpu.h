/* dllm.ilk's GPU handle on the vulkan tier: the weights and an arena on the device, made by dllm_gpu_open from a
   model handle. The device itself (and the rules for it) is common.ilk's runtime, _runtime.h. The agx tier's
   _gpu.h is this file with agx's runtime names; _step.c and the drivers are written against the names below. */
#ifndef DLLM_VULKAN_GPU_H
#define DLLM_VULKAN_GPU_H
#include "_prelude.h"
#include "_runtime.h"
#include "ilk_vulkan.h"

#define DLLM_GPU_C 64                     /* vocab_part's chunk: the GPU kernels' precondition */
enum { IO_X, IO_AT, IO_KB, IO_QB, IO_COLS, IO_TOP, IO_CONF, IO_ZL, IO_LSE, IO_N };   /* io slots of DLLM_MAXL */

/* addresses in the arena (fixed at open, sized for the longest row) */
typedef struct { uint64_t x, a, qkv, vt, o, s, r, bm, cs, sn, gu, g, hm, pz, pi, ls, io; } dllm_gpu_arena;

/* the model on the GPU: the packed matrices (w, copied 1:1 from m->packed, so a pointer maps by its offset), the
   embedding, norms and rope tables (e), the arena (a), and host staging for each call's inputs and outputs (io) */
typedef struct dllm_gpu {
  vulkan_ctx *g; vulkan_cmd *k; vulkan_buf wl[DLLM_MAXLAYERS], e, a, io;
  const dllm_model *m; const float *host_w;
  const float *w0[DLLM_MAXLAYERS], *h0[DLLM_MAXLAYERS]; size_t wn[DLLM_MAXLAYERS];   /* layer l: wl[l] holds the
                                          floats [h0, h0 + wn) of m->packed; w0 is the pointer wl[l].addr stands for */
  uint64_t emb, fnorm, cos, sin, norm[DLLM_MAXLAYERS][2];
  dllm_gpu_arena A; size_t a_floats; long T;
} dllm_gpu;
dllm_gpu *dllm_gpu_open(dllm_model *m);
void dllm_gpu_close(dllm_gpu *G);
void dllm_gpu_poison(dllm_gpu *G);

/* a pointer into layer l's weights -> its GPU address */
static inline uint64_t dllm_w(const dllm_gpu *G, long l, const void *p) {
  return G->wl[l].addr + 4 * (uint64_t)((const float *)p - G->w0[l]);
}

/* the tier's command calls, by the names _step.c and the drivers use */
typedef vulkan_cmd dllm_cmd;
#define dllm_barrier vulkan_barrier
static inline dllm_cmd *dllm_cmd_start(dllm_gpu *G) { return vulkan_start(G->k) ? NULL : G->k; }
static inline int dllm_cmd_submit(dllm_gpu *G, dllm_cmd *k) { (void)G; return vulkan_submit_wait(k); }
/* io: n int32/float values into slot s (staging, then a copy recorded now), a copy back recorded now, and the
   values read after the submit */
static inline void dllm_io_put(dllm_gpu *G, dllm_cmd *k, int s, const void *src, long n) {
  memcpy(G->io.host + 4 * (size_t)s * DLLM_MAXL, src, 4 * (size_t)n);
  vulkan_copy(k, &G->io, 4 * (size_t)s * DLLM_MAXL, &G->a, G->A.io - G->a.addr + 4 * (size_t)s * DLLM_MAXL, 4 * (size_t)n);
}
static inline void dllm_io_back(dllm_gpu *G, dllm_cmd *k, int s, long n) {
  vulkan_copy(k, &G->a, G->A.io - G->a.addr + 4 * (size_t)s * DLLM_MAXL, &G->io, 4 * (size_t)s * DLLM_MAXL, 4 * (size_t)n);
}
static inline void dllm_io_get(dllm_gpu *G, int s, void *dst, long n) {
  memcpy(dst, G->io.host + 4 * (size_t)s * DLLM_MAXL, 4 * (size_t)n);
}
static inline uint64_t dllm_io_addr(dllm_gpu *G, int s) { return G->A.io + 4 * (uint64_t)s * DLLM_MAXL; }

/* _step.c: one step's encoder, from the ids at device address ids to the final-normed activations in A.a; and the
   head over n gathered columns (cols at a device address) into the io slots TOP .. LSE */
void dllm_rec_encoder(dllm_gpu *G, dllm_cmd *k, uint64_t ids, long L, int masked);
void dllm_rec_head(dllm_gpu *G, dllm_cmd *k, uint64_t cols, long L, long n);
#endif
