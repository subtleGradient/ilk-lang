/* One denoising step's commands (declared in _gpu.h): the encoder, as c99's denoise.c but with every head's
   scores in its own buffer so the heads run side by side, and the head as vocab_part then vocab_merge. The vulkan
   and agx tiers' _step.c are this file, with their own headers. Barriers only between dependent stages. */
#include "_gpu.h"

#define W(ptr) dllm_w(G, l, (ptr))            /* layer l's weights, in their own buffer */
#define F4(a, n) ((a) + 4 * (uint64_t)(n))

void dllm_rec_encoder(dllm_gpu *G, dllm_cmd *k, uint64_t ids, long L, int masked) {
  const dllm_model *m = G->m;
  const long D = m->d, H = m->heads, KV = m->kv_heads, hd = m->head_dim, F = m->ff, V = m->vocab;
  const long NQ = H * hd, NK = KV * hd, rep = H / KV;
  const long Lp = (L + 31) & ~31L, Lq = (L + 15) & ~15L;
  const dllm_gpu_arena *A = &G->A;
  const uint64_t q = A->qkv, kk = F4(A->qkv, NQ * Lp), v = F4(A->qkv, (NQ + NK) * Lp);
  ilk_rec_embed(k, A->x, G->emb, ids, D, L, Lp, V);
  ilk_rec_rope_gather(k, A->cs, A->sn, G->cos, G->sin, hd, 0, L, Lp, DLLM_MAXP);
  if (masked) ilk_rec_mask(k, A->bm, dllm_io_addr(G, IO_KB), dllm_io_addr(G, IO_QB), Lq, Lq, Lp);
  dllm_barrier(k);
  for (long l = 0; l < m->layers; l++) {
    const dllm_layer *Wl = &m->layer[l];
    ilk_rec_rmsnorm(k, A->a, A->x, G->norm[l][0], D, Lq, Lp);
    dllm_barrier(k);
    ilk_rec_gemm(k, A->qkv, 0, A->a, W(Wl->wqkv), Lq, NQ + 2 * NK, D, Lp, Lp, Lp, 32, 32, 32 * D);
    dllm_barrier(k);
    if (Wl->bqkv) { ilk_rec_addbias(k, A->qkv, W(Wl->bqkv), NQ + 2 * NK, Lq, Lp); dllm_barrier(k); }
    if (Wl->qn) {
      ilk_rec_qknorm(k, q, W(Wl->qn), H, hd, Lq, Lp);
      ilk_rec_qknorm(k, kk, W(Wl->kn), KV, hd, Lq, Lp);
      dllm_barrier(k);
    }
    ilk_rec_rope_heads(k, q, A->cs, A->sn, H, hd, Lq, Lp);
    ilk_rec_rope_heads(k, kk, A->cs, A->sn, KV, hd, Lq, Lp);
    ilk_rec_transpose(k, A->vt, v, NK, Lq, Lp, NK);
    dllm_barrier(k);
    for (long h = 0; h < H; h++)
      ilk_rec_gemm(k, F4(A->s, h * Lp * Lp), masked ? A->bm : 0, F4(q, h * hd * Lp), F4(kk, (h / rep) * hd * Lp),
                   Lq, Lq, hd, Lp, Lp, Lp, Lp, 32, 32);
    dllm_barrier(k);
    for (long h = 0; h < H; h++) ilk_rec_softmax(k, F4(A->s, h * Lp * Lp), F4(A->r, h * Lp), Lq, Lq, Lp);
    dllm_barrier(k);
    for (long h = 0; h < H; h++)
      ilk_rec_gemm(k, F4(A->o, h * hd * Lp), 0, F4(A->s, h * Lp * Lp), F4(A->vt, (h / rep) * hd), Lq, hd, Lq,
                   Lp, Lp, Lp, NK, 32, 32);
    dllm_barrier(k);
    for (long h = 0; h < H; h++) ilk_rec_colscale(k, F4(A->o, h * hd * Lp), F4(A->r, h * Lp), hd, Lq, Lp);
    dllm_barrier(k);
    ilk_rec_gemm(k, A->x, A->x, A->o, W(Wl->wo), Lq, D, NQ, Lp, Lp, Lp, 32, 32, 32 * NQ);
    dllm_barrier(k);
    ilk_rec_rmsnorm(k, A->a, A->x, G->norm[l][1], D, Lq, Lp);
    dllm_barrier(k);
    ilk_rec_gemm(k, A->gu, 0, A->a, W(Wl->wi), Lq, 2 * F, D, Lp, Lp, Lp, 32, 32, 32 * D);
    dllm_barrier(k);
    ilk_rec_swiglu(k, A->g, A->gu, F, Lq, Lp);
    dllm_barrier(k);
    ilk_rec_gemm(k, A->x, A->x, A->g, W(Wl->wmo), Lq, D, F, Lp, Lp, Lp, 32, 32, 32 * F);
    dllm_barrier(k);
  }
  ilk_rec_rmsnorm(k, A->a, A->x, G->fnorm, D, Lq, Lp);
  dllm_barrier(k);
}

void dllm_rec_head(dllm_gpu *G, dllm_cmd *k, uint64_t cols, long L, long n) {
  const dllm_model *m = G->m;
  const long D = m->d, V = m->vocab, Lp = (L + 31) & ~31L, ldh = (n + 31) & ~31L;
  const dllm_gpu_arena *A = &G->A;
  ilk_rec_gather(k, A->hm, A->a, cols, D, n, Lp, ldh);
  dllm_barrier(k);
  ilk_rec_vocab_part(k, A->pz, A->pi, A->ls, A->hm, G->emb, D, V, n, ldh, DLLM_GPU_C, G->T);
  dllm_barrier(k);
  ilk_rec_vocab_merge(k, dllm_io_addr(G, IO_TOP), dllm_io_addr(G, IO_CONF), dllm_io_addr(G, IO_ZL),
                      dllm_io_addr(G, IO_LSE), A->pz, A->pi, A->ls, G->T, n, ldh);
  dllm_barrier(k);
}
