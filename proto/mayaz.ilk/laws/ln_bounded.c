/* ln_bounded: the real `ln/aarch64` cell on every input of a stated finite domain (float_cell.h has the machinery;
   ln_bounded.py states the domain in the record). Contract: L >= 1, ld >= c8 = ceil8(L), y apart from x, |x| < 1e18,
   |mean| <= 100 std in every column, or a constant column of size up to 1000.1 (the third \ev line). x and y end with
   their last row's column c8; columns L..c8 may hold anything, before and after; columns c8..ld of y stay.
   Reference in double: mean and variance in two passes, (x - mean) / sqrt(var + 1e-5) g + b.
   g and b: 0.5 to 1.5 and N(0, 1) up to 3, as \ev draws them, with either sign of g; in half of B, g up to 10.2, the
   model's largest. In C and D |b| <= 1 (the model: 0.02). Not larger: y g can be off by 2e-6 of itself there, and where b
   cancels a y g of 3 the sum is past today's tolerance (the real cell does that, at |mean| = 99.9 std; see the task).
     A  every L in 1..40, ld in c8 + {0..8, 24}, b given and null, N(0.5, 3); hi and lo
     B  every L in 1..600, ld = c8, b given or null in turn, N(0.5, 3), once with g as above and once up to 10.2
     C  60,000 cases of 64 columns, each column its own shape (normal, uniform, two values, one outlier, ramp, alternating,
        cubed normal, sparse), spread (1e-12 to 1e17, half of them near sqrt(eps) = 3e-3 or near 1) and offset (none,
        up to 100 std, at 100 std)
     D  one nonzero word in a column of zeros, at every row 0..255 and every column 0..7 of a step, sizes 1e-3 to 1e17
     E  constant columns: 0, subnormal, +-1000.1, and 100,000 drawn up to 1000.1 in size; b null                        */
#include "float_cell.h"
extern void ilk_ln__aarch64(float *y, const float *x, const float *g, const float *b, long L, long ld);

static void column(const float *x, long ld, double *mean, double *inv) {
  double m = 0, v = 0, c = 0;
  for (int k = 0; k < 256; k++) m += x[k * ld];
  m /= 256;
  for (int k = 0; k < 256; k++) { double d = x[k * ld] - m; v += d * d; c += d; }
  m += c / 256;
  v = v / 256 - (c / 256) * (c / 256);
  *mean = m; *inv = 1 / sqrt(v + 1e-5);
}
void ilk_ln__ref(float *y, const float *x, const float *g, const float *b, long L, long ld) {
  for (long l = 0; l < L; l++) {
    double m, r;
    column(x + l, ld, &m, &r);
    for (int k = 0; k < 256; k++) y[k * ld + l] = (float)((x[k * ld + l] - m) * r * g[k] + (b ? b[k] : 0));
  }
}

enum { DRAWN, DRAWNB, BIGG, PLAIN, BIAS, OFF, OFFB, SMALL, CONST };
const bin_t bins[] = {
  {"A, B (ev's words), b null", 1e-6, 1e-6, 1e-6, 1e-6}, {"A, B (ev's words), b given", 1e-6, 1e-6, 1e-6, 1e-6},
  {"B, g up to 10.2", 4e-6, 4e-6, 4e-6, 4e-6},
  {"C, D: b null, |mean| <= 2 std", 4e-6, 4e-6, 4e-6, 4e-6}, {"C, D: b given, |mean| <= 2 std", 4e-6, 4e-6, 4e-6, 4e-6},
  {"C, D: b null, |mean| in 2..100 std", 4e-6, 4e-6, 4e-6, 4e-6}, {"C, D: b given, |mean| in 2..100 std", 4e-6, 4e-6, 4e-6, 4e-6},
  {"C, D: std < 1e-4", 1e-7, 4e-6, 1e-7, 4e-6}, {"E: constant column", 1e-6, 0, 1e-6, 0}};
const int NBINS = 9;

#define MAXN (256L * 640)
static region *Y, *X, *G, *B;
static float x0[MAXN], g0[256], b0[256];
static u32 yold[MAXN];
static int constant, shaped, bigg;
static struct { long L, ld; int w, b; } now;
static void fc_where(char *b, size_t k) { snprintf(b, k, "L=%ld ld=%ld b %s %s", now.L, now.ld, now.b ? "given" : "null", now.w == REG_HI ? "hi" : "lo"); }
static long c8(long L) { return (L + 7) / 8 * 8; }

static int one_case(long L, long ld, int withb, int places) {
  long C = c8(L), n = 255 * ld + C;
  if (n > MAXN || ld < C) { fprintf(stderr, "harness: shape\n"); exit(2); }
  now.L = L; now.ld = ld; now.b = withb;
  for (int w = REG_HI; w <= REG_LO; w++) {
    if (!(places >> w & 1)) continue;
    now.w = w;
    u32 *y = region_place(Y, 4 * n, w);
    float *x = region_place(X, 4 * n, w), *g = region_place(G, 1024, w), *b = region_place(B, 1024, w);
    for (long i = 0; i < n; i++) yold[i] = 0x7FA00000u + (u32)i;     /* NaNs, all different */
    memcpy(y, yold, 4 * n); memcpy(x, x0, 4 * n); memcpy(g, g0, 1024); memcpy(b, b0, 1024);
    u64 a[6] = {(uintptr_t)y, (uintptr_t)x, (uintptr_t)g, withb ? (uintptr_t)b : 0, L, ld};
    const char *e = fc_call(a, 6, 0);
    if (!e && (memcmp(x, x0, 4 * n) || memcmp(g, g0, 1024) || memcmp(b, b0, 1024))) e = "input modified";
    if (!e && !(region_ok(Y) && region_ok(X) && region_ok(G) && region_ok(B))) e = "write outside an array";
    for (long k = 0; k < 255 && !e; k++) if (memcmp(y + k * ld + C, yold + k * ld + C, 4 * (ld - C))) e = "a column past ceil8(L) written";
    if (e) return fail(e);
    int bad = 0;
    for (long l = 0; l < L; l++) {
      double m, r;
      column(x0 + l, ld, &m, &r);
      double sd = sqrt(fmax(1 / (r * r) - 1e-5, 0)), t = fabs(m);
      int bn = constant ? CONST : bigg ? BIGG : !shaped ? (withb ? DRAWNB : DRAWN) : sd < 1e-4 ? SMALL : t <= 2 * sd ? (withb ? BIAS : PLAIN) : (withb ? OFFB : OFF);
      for (int k = 0; k < 256; k++)
        bad |= judge(bn, f32(y[k * ld + l]), (x0[k * ld + l] - m) * r * g0[k] + (withb ? b0[k] : 0), constant ? x0[l] : sd > 0 ? t / sd : 0);
    }
    if (bad) return fail_value();
  }
  ncase++;
  return 0;
}

static float blimit = 3;
static void scales(void) {
  static const float gs[] = {0, 1, -1, 0.5f, 1.5f, -1.5f};
  for (int k = 0; k < 256; k++) {
    u64 z = rng();
    g0[k] = z % 16 == 0 ? gs[z / 16 % 6] : (float)((z & 1 << 20 ? -1 : 1) * between(0.5, 1.5));
    do b0[k] = (float)normal(); while (fabsf(b0[k]) > blimit);
  }
}
static void drawn(long L, long ld) {
  long n = 255 * ld + c8(L);
  for (long i = 0; i < n; i++) x0[i] = i % ld < L ? (float)(0.5 + 3 * normal()) : f32((u32)rng());
  scales();
}
static int part_a(void) {
  for (long L = 1; L <= 40; L++)
    for (int p = 0; p < 10; p++)
      for (int b = 0; b < 2; b++) {
        long ld = c8(L) + (p < 9 ? p : 24);
        drawn(L, ld);
        if (one_case(L, ld, b, 3)) return 1;
      }
  return 0;
}
static int part_b(void) {
  for (bigg = 0; bigg < 2; bigg++)
    for (long L = 1; L <= 600; L++) {
      drawn(L, c8(L));
      if (bigg) for (int k = 0; k < 256; k++) g0[k] *= k & 3 ? 6.8f : 1;
      if (one_case(L, c8(L), (int)(L & 1), 1 << (L >> 1 & 1))) return 1;
    }
  bigg = 0;
  return 0;
}

static float norm_table[1 << 16];
static void shape_column(float *x, long ld) {
  double v[256], m = 0, s = 0, big = 0;
  u64 z = rng();
  int kind = (int)(z % 8), r = (int)(z >> 8 & 255);
  for (int k = 0; k < 256; k++) {
    double t = norm_table[rng() & 0xffff];
    switch (kind) {
    case 0: break;
    case 1: t = unit() - 0.5; break;
    case 2: t = rng() & 1 ? 1 : -1; break;
    case 3: t = k == r ? 1 : t * 1e-3; break;
    case 4: t = k; break;
    case 5: t = (k & 1 ? 1 : -1) + t * 1e-2; break;
    case 6: t = t * t * t; break;
    default: t = rng() % 16 ? 0 : t; break;
    }
    v[k] = t; m += t;
  }
  if (kind == 7) v[r] = 1;                               /* never constant */
  m = 0; for (int k = 0; k < 256; k++) m += v[k];
  m /= 256;
  for (int k = 0; k < 256; k++) s += (v[k] - m) * (v[k] - m);
  s = sqrt(s / 256);
  if (s == 0) { v[0] += 1; m += 1.0 / 256; s = sqrt(255.0) / 256; }
  double spread = z >> 16 & 1 ? pow(10, between(-12, 17)) : z >> 17 & 1 ? pow(10, between(-4, -1.5)) : pow(10, between(-1, 1));
  double off = (z >> 18 & 3) == 0 ? 0 : (z >> 18 & 3) == 1 ? between(-2, 2) : (z >> 18 & 3) == 2 ? between(-100, 100) : (z >> 20 & 1 ? 99.9 : -99.9);
  for (int k = 0; k < 256; k++) { v[k] = ((v[k] - m) / s + off) * spread; big = fmax(big, fabs(v[k])); }
  double cut = big >= 9.9e17 ? 9.9e17 / big : 1;
  for (int k = 0; k < 256; k++) x[k * ld] = (float)(v[k] * cut);
}
static int part_c(void) {
  shaped = 1; blimit = 1;
  for (int i = 0; i < 1 << 16; i++) norm_table[i] = (float)normal();
  for (int i = 0; i < 60000; i++) {
    for (long l = 0; l < 64; l++) shape_column(x0 + l, 64);
    scales();
    if (one_case(64, 64, i & 1, 1 << (i >> 1 & 1))) return 1;
  }
  return 0;
}
static int part_d(void) {
  shaped = 1; blimit = 1;
  for (int r = 0; r < 256; r++)
    for (int e = -3; e <= 17; e++) {
      memset(x0, 0, 4 * 256 * 8);
      for (int l = 0; l < 8; l++) x0[(r + 37 * l) % 256 * 8 + l] = (float)(pow(10, e) * (l & 1 ? -1 : 1) * between(1, 9));
      scales();
      if (one_case(8, 8, e & 1, 3)) return 1;
    }
  return 0;
}
static int part_e(void) {
  static const float at[] = {0, 1000.1f, -1000.1f, 1e-40f, -1e-40f, 1, -1, 0.1f};
  constant = 1;
  for (int i = 0; i < 1564; i++) {
    for (long l = 0; l < 64; l++) {
      float c = i ? (float)between(-1000.1, 1000.1) * (rng() & 1 ? 1 : (float)pow(10, between(-9, 0))) : at[l % 8];
      for (int k = 0; k < 256; k++) x0[k * 64 + l] = c;
    }
    scales();
    if (one_case(64, 64, 0, 1 << (i & 1))) return 1;
  }
  constant = 0;
  return 0;
}
const part_t parts[] = {{"A", part_a}, {"B", part_b}, {"C", part_c}, {"D", part_d}, {"E", part_e}};
const int NPARTS = 5;
static void setup(void) { Y = fc_region(4 * MAXN); X = fc_region(4 * MAXN); G = fc_region(1024); B = fc_region(1024); }
int main(void) { return fc_main((void *)ilk_ln__aarch64, setup); }
