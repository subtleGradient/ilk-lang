/* geglu_bounded: the real `geglu/aarch64` cell on every input of a stated finite domain (float_cell.h has the machinery;
   geglu_bounded.py states the domain in the record). Contract: L >= 1, ld >= c4 = ceil4(L), g apart from gu, gu finite.
   g and gu end with their last row's column c4; columns L..c4 may hold anything, before and after; c4..ld of g stay.
   Reference in double: 0.5 a erfc(-a / sqrt 2) b, with a = gu[j] and b = gu[j + 384].
   |b| <= 128 (\ev: N(0, 30)), and |a b| < FLT_MAX: the tolerance has an absolute part, which means nothing for larger b.
     A  every L in 1..40, ld in c4 + {0..5, 16, 17}, gu ~ N(0, 3), N(0, 10) or N(0, 30); hi and lo
     B  every L in 1..600, ld = c4, the same words
     C  every finite float32 once as a, b uniform in [-128, 128], of any size below that, or 0 (L = ld = 512)
     D  512 edge words a (the knees of erfc and of exp's clamp, powers of two, zeros, subnormals) beside 384 edge words b
        (+-128 down to +-2^-149, zeros), every pair, in each of the 4 lanes                                             */
#include "float_cell.h"
extern void ilk_geglu__aarch64(float *g, const float *gu, long L, long ld);

static double law(float a, float b) { return 0.5 * (double)a * erfc(-(double)a / sqrt(2.0)) * (double)b; }
void ilk_geglu__ref(float *g, const float *gu, long L, long ld) {
  for (long j = 0; j < 384; j++) for (long l = 0; l < L; l++) g[j * ld + l] = (float)law(gu[j * ld + l], gu[(j + 384) * ld + l]);
}

enum { POS, NEAR0, N1, N2, N3, N4, N5, TAIL };           /* today's tolerance is one for all: abs 3e-6, rel 3e-6 */
const bin_t bins[] = {                                   /* proposed: gelu's, and 128 times its clamped tail */
  {"a >= 0", 3e-6, 3e-6, 3e-36, 6e-7},      {"a in [-1, 0)", 3e-6, 3e-6, 3e-36, 6e-7},  {"a in [-2, -1)", 3e-6, 3e-6, 3e-36, 8.5e-7},
  {"a in [-4, -2)", 3e-6, 3e-6, 3e-36, 2.1e-6}, {"a in [-6, -4)", 3e-6, 3e-6, 3e-36, 4.3e-6}, {"a in [-8, -6)", 3e-6, 3e-6, 3e-36, 6.6e-6},
  {"a in [-10, -8)", 3e-6, 3e-6, 3e-36, 9e-6}, {"a < -10", 3e-6, 3e-6, 1.3e-35, 1.5e-5}};
const int NBINS = 8;
static inline int bin(float x) {
  return x >= 0 ? POS : x >= -1 ? NEAR0 : x >= -2 ? N1 : x >= -4 ? N2 : x >= -6 ? N3 : x >= -8 ? N4 : x >= -10 ? N5 : TAIL;
}

#define MAXN (768L * 640)
static region *G, *U;
static float u0[MAXN];
static u32 g0[384 * 640];
static struct { long L, ld; int w; } now;
static void fc_where(char *b, size_t k) { snprintf(b, k, "L=%ld ld=%ld %s", now.L, now.ld, now.w == REG_HI ? "hi" : "lo"); }
static long c4(long L) { return (L + 3) / 4 * 4; }

static int one_case(long L, long ld, int places) {
  long K = c4(L), n = 383 * ld + K, nu = 767 * ld + K;
  if (nu > MAXN || ld < K) { fprintf(stderr, "harness: shape\n"); exit(2); }
  now.L = L; now.ld = ld;
  for (int w = REG_HI; w <= REG_LO; w++) {
    if (!(places >> w & 1)) continue;
    now.w = w;
    u32 *g = region_place(G, 4 * n, w);
    float *u = region_place(U, 4 * nu, w);
    for (long i = 0; i < n; i++) g0[i] = 0x7FA00000u + (u32)i;
    memcpy(g, g0, 4 * n); memcpy(u, u0, 4 * nu);
    u64 a[4] = {(uintptr_t)g, (uintptr_t)u, L, ld};
    const char *e = fc_call(a, 4, 0);
    if (!e && memcmp(u, u0, 4 * nu)) e = "gu modified";
    if (!e && !(region_ok(G) && region_ok(U))) e = "write outside an array";
    for (long k = 0; k < 383 && !e; k++) if (memcmp(g + k * ld + K, g0 + k * ld + K, 4 * (ld - K))) e = "a column past ceil4(L) written";
    if (e) return fail(e);
    int bad = 0;
    for (long j = 0; j < 384; j++)
      for (long l = 0; l < L; l++) {
        float av = u0[j * ld + l], bv = u0[(j + 384) * ld + l];
        bad |= judge(bin(av), f32(g[j * ld + l]), law(av, bv), av);
      }
    if (bad) return fail_value();
  }
  ncase++;
  return 0;
}

static float norm_table[1 << 16];
static void drawn(long L, long ld) {
  static const float sd[] = {3, 10, 30};
  float k = sd[rng() % 3];
  for (long i = 0; i < 767 * ld + c4(L); i++) u0[i] = i % ld < L ? k * norm_table[rng() & 0xffff] : f32((u32)rng());
  for (long j = 384; j < 768; j++) for (long l = 0; l < L; l++) u0[j * ld + l] = fminf(fmaxf(u0[j * ld + l], -128), 128);
}
static float other(float a) {                            /* a partner b */
  u64 z = rng();
  float b = (z & 7) == 0 ? 0.0f : z & 1 ? (float)between(-128, 128) : f32((u32)(z >> 8 & 1) << 31 | (u32)((z >> 16) % 0x43000001u));
  return fabsf(a) > 1e36f ? b / 128 : b;
}
static int part_a(void) {
  for (long L = 1; L <= 40; L++)
    for (int p = 0; p < 8; p++) {
      long ld = c4(L) + (p < 6 ? p : p + 10);
      drawn(L, ld);
      if (one_case(L, ld, 3)) return 1;
    }
  return 0;
}
static int part_b(void) {
  for (long L = 1; L <= 600; L++) { drawn(L, c4(L)); if (one_case(L, c4(L), 1 << (L & 1))) return 1; }
  return 0;
}
static int part_c(void) {
  u64 total = 2ull * 0x7f800000u;
  for (u64 w = 0; w < total;) {
    for (long i = 0; i < 384 * 512; i++, w++) {
      u32 k = (u32)(w < total ? w : w - total);
      u0[i] = f32(k >= 0x7f800000u ? 0x80000000u | (k - 0x7f800000u) : k);
      u0[i + 384 * 512] = other(u0[i]);
    }
    if (one_case(512, 512, 1 << (w / (384 * 512) & 1))) return 1;
  }
  return 0;
}
static int part_d(void) {
  static float a[512], b[384];
  static const float at[] = {0.0f, FLT_MIN, 0x1p-149f, 0x1p-24f, 0.5f, 1, 2, 4, 8, 16, 0x1p30f, 0x1p64f, 9.45894623f, 12.9f, 13.0f, 13.1f, 13.2f, 13.3f, 1e36f};
  int n = 0;
  for (int i = 0; i < (int)(sizeof at / sizeof *at); i++)
    for (int sg = -1; sg <= 1; sg += 2) {
      float v = sg * at[i], up = v, dn = v;
      a[n++] = v;
      for (int k = 0; k < 3; k++) { a[n++] = up = nextafterf(up, INFINITY); a[n++] = dn = nextafterf(dn, -INFINITY); }
    }
  while (n < 512) { a[n] = (float)between(-14, 4); n++; }
  for (int i = 0; i < 384; i++) b[i] = i < 2 ? (i ? -0.0f : 0.0f) : ldexpf(i & 1 ? -1.0f : 1.0f, 7 - (i - 2) / 2 % 157) * (i >= 316 ? 1.0f - 0x1p-24f : 1);
  for (int lane = 0; lane < 4; lane++) {
    for (long j = 0; j < 384; j++)
      for (long l = 0; l < 512; l++) { u0[j * 512 + l] = a[(l + lane) % 512]; u0[(j + 384) * 512 + l] = b[j]; }
    if (one_case(512, 512, 1 << (lane & 1))) return 1;
  }
  return 0;
}
const part_t parts[] = {{"A", part_a}, {"B", part_b}, {"C", part_c}, {"D", part_d}};
const int NPARTS = 4;
static void setup(void) {
  G = fc_region(4 * 384 * 640); U = fc_region(4 * MAXN);
  for (int i = 0; i < 1 << 16; i++) norm_table[i] = (float)normal();
}
int main(void) { return fc_main((void *)ilk_geglu__aarch64, setup); }
