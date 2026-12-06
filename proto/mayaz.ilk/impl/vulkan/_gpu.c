/* mayaz.ilk's GPU handle on the vulkan tier (declared in _gpu.h): open, close and poison. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include "_gpu.h"

mayaz_gpu *mayaz_gpu_open(mayaz_model *m) {
  vulkan_ctx *g = vulkan_default();
  if (!g || !m) return NULL;
  mayaz_gpu *G = calloc(1, sizeof *G);
  if (!G) return NULL;
  G->g = g; G->host_w = m->packed;
  const long Lp = MAXL;
  G->a_floats = 256 * Lp * 4 + 512 * Lp + Lp * 256 + 768 * Lp + 384 * Lp + 6 * Lp * Lp + 64 * Lp + 4 * Lp
                + 512 * 32 + 512 * 64 + 256 * 32 * 3 + 256 * 64 * 2 + 4096 + 3 * VULKAN_IO;
  vulkan_buf up = { 0 };
  const size_t wb = m->packed_floats * 4;
  if (!(G->k = vulkan_cmd_new(g)) || vulkan_alloc(g, &G->w, wb, VULKAN_DEVICE) || vulkan_alloc(g, &G->a, G->a_floats * 4, VULKAN_DEVICE)
      || vulkan_alloc(g, &G->io, 3 * VULKAN_IO * 4, VULKAN_STAGING) || vulkan_alloc(g, &up, wb, VULKAN_STAGING)) goto bad;
  memcpy(up.host, m->packed, wb);       /* the weights, once: staging, then device memory */
  if (vulkan_start(G->k)) goto bad;
  vulkan_copy(G->k, &up, 0, &G->w, 0, wb);
  vulkan_fill(G->k, &G->a, 0);
  if (vulkan_submit_wait(G->k)) goto bad;
  vulkan_release(g, &up);
  return G;
bad:
  vulkan_release(g, &up);
  mayaz_gpu_close(G);
  return NULL;
}
void mayaz_gpu_close(mayaz_gpu *G) {
  if (!G) return;
  vulkan_release(G->g, &G->w); vulkan_release(G->g, &G->a); vulkan_release(G->g, &G->io);
  vulkan_cmd_free(G->k);
  free(G);
}
void mayaz_gpu_poison(mayaz_gpu *G) {
  memset(G->io.host, 0xFF, G->io.size);
  if (!vulkan_start(G->k)) { vulkan_fill(G->k, &G->a, 0x7FC00000u); vulkan_submit_wait(G->k); }
}
