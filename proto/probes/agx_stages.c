/* steady-state cost of each agx cell at the 565-token decision's shapes (16 back-to-back, barrier after each) */
#include <stdio.h>
#include <stdint.h>
#include <time.h>
typedef struct agx_ctx agx_ctx; typedef struct { agx_ctx *g; } agx_cmd;
typedef struct { void *buf, *mem; unsigned char *host; uint64_t addr; size_t size; } agx_buf;
agx_ctx *agx_default(void); agx_cmd *agx_begin(agx_ctx *g); void agx_submit_wait(agx_cmd *k); void agx_barrier(agx_cmd *k);
int agx_alloc(agx_ctx *g, agx_buf *b, size_t bytes);
void ilk_rec_gemm(agx_cmd *k, uint64_t C, uint64_t Z0, uint64_t P, uint64_t Q, long I, long J, long K, long ldc, long ldz, long ldp, long ldq, long pb, long qb);
void ilk_rec_ln(agx_cmd *k, uint64_t y, uint64_t x, uint64_t g, uint64_t b, long L, long ld);
void ilk_rec_rope(agx_cmd *k, uint64_t x, uint64_t cs, uint64_t sn, long L, long ld);
void ilk_rec_softmax(agx_cmd *k, uint64_t s, uint64_t r, long M, long L, long ld);
void ilk_rec_colscale(agx_cmd *k, uint64_t y, uint64_t r, long R, long L, long ld);
void ilk_rec_geglu(agx_cmd *k, uint64_t g, uint64_t gu, long L, long ld);
void ilk_rec_bias(agx_cmd *k, uint64_t bg, uint64_t bl, uint64_t pos, uint64_t seg, long L, long Lq, long ld);
void ilk_rec_embed(agx_cmd *k, uint64_t xT, uint64_t E, uint64_t g, uint64_t ids, long L, long ld, long V);
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e6 + t.tv_nsec / 1e3; }
#define RUN(label, calls) do { double best = 1e30; for (int r = 0; r < 4; r++) { agx_cmd *k = agx_begin(g); \
  for (int i = 0; i < 16; i++) { calls; agx_barrier(k); } double t = now(); agx_submit_wait(k); t = now() - t; if (t < best) best = t; } \
  printf("%-34s %8.1f µs each\n", label, best / 16); } while (0)
int main(void) {
  agx_ctx *g = agx_default(); agx_buf a, b, c, d;
  agx_alloc(g, &a, 64 << 20); agx_alloc(g, &b, 64 << 20); agx_alloc(g, &c, 64 << 20); agx_alloc(g, &d, 64 << 20);
  for (size_t i = 0; i < (64 << 20) / 4; i++) ((int32_t *)d.host)[i] = i % 500;   /* ids and positions */
  const long L = 565, Lq = 576, Lp = 576;
  RUN("gemm QK 576x512x256", ilk_rec_gemm(k, a.addr, 0, b.addr, c.addr, Lq, 512, 256, Lp, Lp, Lp, 32, 32, 256 * 32));
  RUN("gemm Wi 576x768x256", ilk_rec_gemm(k, a.addr, 0, b.addr, c.addr, Lq, 768, 256, Lp, Lp, Lp, 32, 32, 256 * 32));
  RUN("gemm scores 576x576x64", ilk_rec_gemm(k, a.addr, b.addr, b.addr, c.addr, Lq, Lq, 64, Lp, Lp, Lp, Lp, 32, 32));
  RUN("gemm PV 576x64x576", ilk_rec_gemm(k, a.addr, 0, b.addr, c.addr, Lq, 64, Lq, Lp, Lp, Lp, 256, 32, 32));
  RUN("ln L=576", ilk_rec_ln(k, a.addr, b.addr, c.addr, 0, Lq, Lp));
  RUN("rope L=576", ilk_rec_rope(k, a.addr, b.addr, c.addr, Lq, Lp));
  RUN("softmax 576x576", ilk_rec_softmax(k, a.addr, b.addr, Lq, Lq, Lp));
  RUN("colscale 64x576", ilk_rec_colscale(k, a.addr, b.addr, 64, Lq, Lp));
  RUN("geglu L=576", ilk_rec_geglu(k, a.addr, b.addr, Lq, Lp));
  RUN("bias 576x576", ilk_rec_bias(k, a.addr, b.addr, d.addr, d.addr, L, Lq, Lp));
  RUN("embed L=565", ilk_rec_embed(k, a.addr, b.addr, c.addr, d.addr, L, Lp, 50368));
  return 0;
}
