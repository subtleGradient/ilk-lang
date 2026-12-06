/* mayaz.ilk's GPU handle on the metal tier (declared in _gpu.h): open, close and poison. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include "_gpu.h"

mayaz_gpu *mayaz_gpu_open(mayaz_model *m) {
  metal_ctx *g = metal_default();
  mayaz_gpu *G = g ? calloc(1, sizeof *G) : NULL;
  if (!G) return NULL;
  G->g = g; G->host_w = m->packed;
  const long Lp = MAXL;
  G->a_floats = 256 * Lp * 4 + 512 * Lp + Lp * 256 + 768 * Lp + 384 * Lp + 6 * Lp * Lp + 64 * Lp + 4 * Lp
                + 512 * 32 + 512 * 64 + 256 * 32 * 3 + 256 * 64 * 2 + 4096 + 3 * METAL_IO;
  if (metal_alloc(g, &G->w, m->packed_floats * 4) || metal_alloc(g, &G->a, G->a_floats * 4)) {
    mayaz_gpu_close(G);
    return NULL;
  }
  memcpy(G->w.host, m->packed, m->packed_floats * 4);
  memset(G->a.host, 0, G->a_floats * 4);
  return G;
}

void mayaz_gpu_close(mayaz_gpu *G) {
  if (G) { metal_release(G->g, &G->w); metal_release(G->g, &G->a); free(G); }
}

void mayaz_gpu_poison(mayaz_gpu *G) { float *a = (float *)G->a.host; for (size_t i = 0; i < G->a_floats; i++) a[i] = NAN; }
