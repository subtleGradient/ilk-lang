/* rope_bounded: the real `rope/aarch64` cell on every input of a stated finite domain (float_cell.h has the machinery;
   rope_bounded.py states the domain in the record). Contract: L >= 1, ld >= c8 = ceil8(L), x apart from cs and sn. Every
   array ends with its last row's column c8; columns L..c8 may hold anything, before and after; columns c8..ld stay.
   Reference in double: a cs - b sn and b cs + a sn (the products are exact, so only the sum rounds, at 2^-53).
   |x| <= 8 where both products count: the tolerance is absolute, so it means nothing for larger ones.
     A  every L in 1..40, ld in c8 + {0..8, 24}; x ~ N(0, 1), cs and sn ~ U(-1, 1); hi and lo
     B  every L in 1..600, ld = c8, the same words
     C  1,000 cases of 512 rows by 512 columns: x ~ N(0, 1) times 1, 2^-k for k in 0..149, or uniform in [-8, 8], or the pair
        (a, b) turned so that one output nearly cancels; cs and sn from random angles, from positions 0..511 at 32
        wavelengths, or uniform
     D  quarter turns: (cs, sn) in {(1, 0), (0, 1), (-1, 0), (0, -1)} with any finite words in x                        */
#include "float_cell.h"
extern void ilk_rope__aarch64(float *x, const float *cs, const float *sn, long L, long ld);

void ilk_rope__ref(float *x, const float *cs, const float *sn, long L, long ld) {
  for (long h = 0; h < 8; h++)
    for (long d = 0; d < 32; d++)
      for (long l = 0; l < L; l++) {
        float *p = x + (h * 64 + d) * ld + l, *q = p + 32 * ld;
        double a = *p, b = *q, c = cs[d * ld + l], s = sn[d * ld + l];
        *p = (float)(a * c - b * s);
        *q = (float)(b * c + a * s);
      }
}

enum { DRAWN, TURN, QUARTER };
const bin_t bins[] = {{"parts A and B (ev's words)", 2e-6, 1e-6, 7e-7, 0}, {"part C, |x| <= 8", 2e-6, 1e-6, 1.2e-6, 0},
                      {"part D, quarter turns, any finite x", 2e-6, 1e-6, 2e-38, 0}};
const int NBINS = 3;

#define MAXN (512L * 640)
static region *X, *C, *S;
static float x0[MAXN], c0[32 * 640], s0[32 * 640];
static int which;
static struct { long L, ld; int w; } now;
static void fc_where(char *b, size_t k) { snprintf(b, k, "L=%ld ld=%ld %s", now.L, now.ld, now.w == REG_HI ? "hi" : "lo"); }
static long c8(long L) { return (L + 7) / 8 * 8; }

static int one_case(long L, long ld, int places) {
  long K = c8(L), n = 511 * ld + K, nc = 31 * ld + K;
  if (n > MAXN || ld < K) { fprintf(stderr, "harness: shape\n"); exit(2); }
  now.L = L; now.ld = ld;
  for (int w = REG_HI; w <= REG_LO; w++) {
    if (!(places >> w & 1)) continue;
    now.w = w;
    float *x = region_place(X, 4 * n, w), *c = region_place(C, 4 * nc, w), *s = region_place(S, 4 * nc, w);
    memcpy(x, x0, 4 * n); memcpy(c, c0, 4 * nc); memcpy(s, s0, 4 * nc);
    u64 a[5] = {(uintptr_t)x, (uintptr_t)c, (uintptr_t)s, L, ld};
    const char *e = fc_call(a, 5, 0);
    if (!e && (memcmp(c, c0, 4 * nc) || memcmp(s, s0, 4 * nc))) e = "input modified";
    if (!e && !(region_ok(X) && region_ok(C) && region_ok(S))) e = "write outside an array";
    for (long k = 0; k < 511 && !e; k++) if (memcmp(x + k * ld + K, x0 + k * ld + K, 4 * (ld - K))) e = "a column past ceil8(L) written";
    if (e) return fail(e);
    int bad = 0;
    for (long h = 0; h < 8; h++)
      for (long d = 0; d < 32; d++) {
        long p = (h * 64 + d) * ld, q = p + 32 * ld;
        for (long l = 0; l < L; l++) {
          double av = x0[p + l], bv = x0[q + l], cv = c0[d * ld + l], sv = s0[d * ld + l];
          bad |= judge(which, x[p + l], av * cv - bv * sv, av);
          bad |= judge(which, x[q + l], bv * cv + av * sv, bv);
        }
      }
    if (bad) return fail_value();
  }
  ncase++;
  return 0;
}

static float norm_table[1 << 16];
static float nrm(void) { return norm_table[rng() & 0xffff]; }
static float finite(void) { for (;;) { float f = f32((u32)rng()); if (isfinite(f)) return f; } }
static void drawn(long L, long ld) {
  long K = c8(L);
  for (long i = 0; i < 511 * ld + K; i++) x0[i] = i % ld < L ? nrm() : f32((u32)rng());
  for (long i = 0; i < 31 * ld + K; i++) {
    c0[i] = i % ld < L ? (float)between(-1, 1) : f32((u32)rng());
    s0[i] = i % ld < L ? (float)between(-1, 1) : f32((u32)rng());
  }
}
static int part_a(void) {
  for (long L = 1; L <= 40; L++)
    for (int p = 0; p < 10; p++) {
      long ld = c8(L) + (p < 9 ? p : 24);
      drawn(L, ld);
      if (one_case(L, ld, 3)) return 1;
    }
  return 0;
}
static int part_b(void) {
  for (long L = 1; L <= 600; L++) { drawn(L, c8(L)); if (one_case(L, c8(L), 1 << (L & 1))) return 1; }
  return 0;
}
static int part_c(void) {
  which = TURN;
  for (int i = 0; i < 1000; i++) {
    for (long d = 0; d < 32; d++)
      for (long l = 0; l < 512; l++) {
        double t = i % 3 == 0 ? l / pow(10000, d / 32.0) : between(0, 6.283185307179586);
        c0[d * 512 + l] = i % 3 == 2 ? (float)between(-1, 1) : (float)cos(t);
        s0[d * 512 + l] = i % 3 == 2 ? (float)between(-1, 1) : (float)sin(t);
      }
    for (long h = 0; h < 8; h++)
      for (long d = 0; d < 32; d++)
        for (long l = 0; l < 512; l++) {
          float *p = x0 + (h * 64 + d) * 512 + l, *q = p + 32 * 512, c = c0[d * 512 + l], s = s0[d * 512 + l];
          u64 z = rng();
          if ((z & 3) < 2) { *p = nrm(); *q = nrm(); if (z & 4) { *p = ldexpf(*p, -(int)((z >> 8) % 150)); *q = ldexpf(*q, -(int)((z >> 16) % 150)); } }
          else if ((z & 3) == 2) { *p = (float)between(-8, 8); *q = (float)between(-8, 8); }
          else if (z & 8) { double k = between(-8, 8); *p = (float)(k * s); *q = (float)(k * c); }       /* a c = b s */
          else { double k = between(-8, 8); *p = (float)(k * c); *q = (float)(-k * s); }                 /* b c = -a s */
        }
    if (one_case(512, 512, 1 << (i & 1))) return 1;
  }
  return 0;
}
static int part_d(void) {
  static const float cv[] = {1, 0, -1, 0}, sv[] = {0, 1, 0, -1};
  which = QUARTER;
  for (int i = 0; i < 40; i++) {
    for (long j = 0; j < 32 * 512; j++) { int t = (int)(rng() & 3); c0[j] = cv[t]; s0[j] = sv[t]; }
    for (long j = 0; j < 512 * 512; j++) x0[j] = finite();
    if (one_case(512, 512, 1 << (i & 1))) return 1;
  }
  return 0;
}
const part_t parts[] = {{"A", part_a}, {"B", part_b}, {"C", part_c}, {"D", part_d}};
const int NPARTS = 4;
static void setup(void) {
  X = fc_region(4 * MAXN); C = fc_region(4 * 32 * 640); S = fc_region(4 * 32 * 640);
  for (int i = 0; i < 1 << 16; i++) norm_table[i] = (float)normal();
}
int main(void) { return fc_main((void *)ilk_rope__aarch64, setup); }
