/* gelu_bounded: the real `gelu/aarch64` cell on every input of a stated finite domain (float_cell.h has the machinery;
   gelu_bounded.py states the domain in the record). Contract: x finite, n a multiple of 4, y and x apart.
   Reference: 0.5 x erfc(-x / sqrt 2) in double, as \law.
     A  n in {0, 4, .., 1024}, 8 draws each, hi and lo: shapes, guards, registers; n = 0 touches nothing
     B  every word of an edge pool in each of the 4 lanes beside every other pool word: zeros, the subnormal border, powers
        of two, +-FLT_MAX, the knees at |x| = 12.9 to 13.2 where exp's clamp starts, the worst point x = -9.4589
     C  every finite float32                                                                                          */
#include "float_cell.h"
extern void ilk_gelu__aarch64(float *y, const float *x, long n);

static double law(float x) { return 0.5 * (double)x * erfc(-(double)x / sqrt(2.0)); }
void ilk_gelu__ref(float *y, const float *x, long n) { for (long i = 0; i < n; i++) y[i] = (float)law(x[i]); }

enum { POS, NEAR0, N1, N2, N3, N4, N5, TAIL };           /* today's tolerance is one for all: abs 1e-20, rel 1e-5 */
const bin_t bins[] = {                                   /* proposed: below x = -13.1 the last exp times t is subnormal or
                                                            flushed, worth up to 7.6e-38 after the product with x / 2 */
  {"x >= 0", 1e-20, 1e-5, 2e-38, 5.5e-7},      {"x in [-1, 0)", 1e-20, 1e-5, 2e-38, 5.5e-7},  {"x in [-2, -1)", 1e-20, 1e-5, 2e-38, 8e-7},
  {"x in [-4, -2)", 1e-20, 1e-5, 2e-38, 2e-6}, {"x in [-6, -4)", 1e-20, 1e-5, 2e-38, 4.2e-6}, {"x in [-8, -6)", 1e-20, 1e-5, 2e-38, 6.5e-6},
  {"x in [-10, -8)", 1e-20, 1e-5, 2e-38, 9e-6}, {"x < -10", 1e-20, 1e-5, 1e-37, 1.5e-5}};
const int NBINS = 8;
static inline int bin(float x) {
  return x >= 0 ? POS : x >= -1 ? NEAR0 : x >= -2 ? N1 : x >= -4 ? N2 : x >= -6 ? N3 : x >= -8 ? N4 : x >= -10 ? N5 : TAIL;
}

static region *Y, *X;
static float xs[65536];
static long now_n;
static int now_w;
static void fc_where(char *b, size_t k) { snprintf(b, k, "n=%ld %s x[0]=%.9g", now_n, now_w == REG_HI ? "hi" : "lo", xs[0]); }

static int one_case(long n, int places) {
  now_n = n;
  for (int w = REG_HI; w <= REG_LO; w++) {
    if (!(places >> w & 1)) continue;
    now_w = w;
    float *y = region_place(Y, 4 * n, w), *x = region_place(X, 4 * n, w);
    memcpy(x, xs, 4 * n);
    u64 a[3] = {(uintptr_t)y, (uintptr_t)x, n};
    const char *e = fc_call(a, 3, 0);
    if (!e && memcmp(x, xs, 4 * n)) e = "x modified";
    if (!e && !(region_ok(Y) && region_ok(X))) e = "write outside an array";
    if (e) return fail(e);
    int bad = 0;
    for (long i = 0; i < n; i++) bad |= judge(bin(xs[i]), y[i], law(xs[i]), xs[i]);
    if (bad) return fail_value();
  }
  ncase++;
  return 0;
}

static float finite(void) { for (;;) { float f = f32((u32)rng()); if (isfinite(f)) return f; } }
static float pool[2048];
static int npool;
static void around(float c, int k) {
  float a = c, b = c;
  pool[npool++] = c;
  for (int i = 0; i < k; i++) { a = nextafterf(a, INFINITY); b = nextafterf(b, -INFINITY); if (isfinite(a)) pool[npool++] = a; if (isfinite(b)) pool[npool++] = b; }
}
static int part_a(void) {
  for (long n = 0; n <= 1024; n += 4)
    for (int d = 0; d < 8; d++) {
      for (long i = 0; i < n; i++) xs[i] = d < 4 ? (float)(normal() * (d & 1 ? 10 : 3)) : finite();
      if (one_case(n, 3)) return 1;
    }
  return 0;
}
static int part_b(void) {
  static const float at[] = {0.0f, FLT_MIN, 0x1p-24f, 0.5f, 1, 2, 4, 8, 16, 1024, 0x1p30f, 0x1p63f, 0x1p64f, 9.45894623f, 12.9f, 13.0f, 13.1f, 13.2f, 13.3f, FLT_MAX};
  for (int i = 0; i < (int)(sizeof at / sizeof *at); i++) { around(at[i], 4); around(-at[i], 4); }
  for (int i = 0; i < 64; i++) pool[npool++] = -(12.5f + i / 64.0f * 2);
  while (npool % 4) pool[npool++] = -0.5f;
  for (int s = 0; s < npool; s++) {
    for (int i = 0; i < npool; i++)
      for (int l = 0; l < 4; l++) xs[4 * i + l] = pool[l == s % 4 ? i : (i + s + l) % npool];
    if (one_case(4L * npool, 1 << (s & 1))) return 1;
  }
  return 0;
}
static int part_c(void) {
  for (u32 sign = 0; sign < 2; sign++)
    for (u32 w = 0; w < 0x7f800000u; w += 65536) {
      for (u32 i = 0; i < 65536; i++) xs[i] = f32(sign << 31 | (w + i));
      if (one_case(65536, 1 << (w >> 16 & 1))) return 1;
    }
  return 0;
}
const part_t parts[] = {{"A", part_a}, {"B", part_b}, {"C", part_c}};
const int NPARTS = 3;
static void setup(void) { Y = fc_region(4 * 65536); X = fc_region(4 * 65536); }
int main(void) { return fc_main((void *)ilk_gelu__aarch64, setup); }
