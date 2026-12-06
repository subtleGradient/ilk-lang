/* denoise_gpu: host code of the metal tier (one denoising step on the GPU, one command buffer). The contract
   (signature, law, evidence, cage) is in ../../spec.ilk. The vulkan and agx tiers' denoise_gpu.c are this file
   with their own names. */
#include "_gpu.h"
#include "ilk.h"

long ilk_denoise_gpu__metal(void *mm, void *ag, const int32_t *ids, int32_t *top, float *conf, float *zl, float *lse,
                             long L, long lo, long hi, long bs)
{
  dllm_model *m = (dllm_model *)mm;
  dllm_gpu *G = (dllm_gpu *)ag;
  if (!G || G->m != m || G->host_w != m->packed) return -5;
  if (L < 1 || L > DLLM_MAXL || lo < 0 || lo > hi || hi > L || bs < 0) return -1;
  if (bs > 0) return -6;                  /* BD3LM's block step (prefix cut at lo, K/V cache) is CPU-only for now */
  for (long i = 0; i < L; i++) if (ids[i] < 0 || ids[i] >= m->vocab) return -2;
  const long Lq = (L + 15) & ~15L;
  int32_t cols[DLLM_MAXL], kq[DLLM_MAXL];
  long n = 0;
  for (long p = lo; p < hi; p++) if (ids[p] == m->mask_id) cols[n++] = (int32_t)p;
  const int masked = bs > 0 || Lq > L;    /* staircase, or padding keys to hide */
  dllm_cmd *k = dllm_cmd_start(G);
  if (!k) return -10;
  dllm_io_put(G, k, IO_X, ids, L);
  if (masked) {
    for (long i = 0; i < Lq; i++) kq[i] = i < L ? (int32_t)(bs > 0 ? i / bs : 0) : (int32_t)1 << 30;
    dllm_io_put(G, k, IO_KB, kq, Lq);
    dllm_io_put(G, k, IO_QB, kq, Lq);
  }
  if (n) dllm_io_put(G, k, IO_COLS, cols, n);
  dllm_barrier(k);
  dllm_rec_encoder(G, k, dllm_io_addr(G, IO_X), L, masked);
  if (n) {
    dllm_rec_head(G, k, dllm_io_addr(G, IO_COLS), L, n);
    dllm_io_back(G, k, IO_TOP, n); dllm_io_back(G, k, IO_CONF, n);
    dllm_io_back(G, k, IO_ZL, n); dllm_io_back(G, k, IO_LSE, n);
  }
  if (dllm_cmd_submit(G, k)) return -10;
  int32_t t1[DLLM_MAXL];
  float c1[DLLM_MAXL], z1[DLLM_MAXL], l1[DLLM_MAXL];
  if (n) {
    dllm_io_get(G, IO_TOP, t1, n); dllm_io_get(G, IO_CONF, c1, n);
    dllm_io_get(G, IO_ZL, z1, n); dllm_io_get(G, IO_LSE, l1, n);
  }
  for (long p = lo, j = 0; p < hi; p++) {
    const int on = j < n && cols[j] == p;
    top[p - lo] = on ? t1[j] : -1;
    conf[p - lo] = on ? c1[j] : -1.0f;
    if (zl) zl[p - lo] = on ? z1[j] : 0.0f;
    if (lse) lse[p - lo] = on ? l1[j] : 0.0f;
    j += on;
  }
  return n;
}
