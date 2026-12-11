/* expneg_bounded: the real `expneg/aarch64` cell on every input of a stated finite domain (float_cell.h has the
   machinery; expneg_bounded.py states the domain in the record). Contract: x <= 0, n a multiple of 4, y and x apart.
   Reference: exp(max(x, -87.33654)) in double, with the law's own constant (a double, not its float32 neighbour).
     A  n in {0, 4, .., 1024}, 8 draws each, hi and lo: shapes, guards, registers; n = 0 touches nothing
     B  every word of an edge pool in each of the 4 lanes beside every other pool word: zeros, the subnormal border, -1,
        the clamp and both sides of it to 64 floats, every range-reduction boundary -(k + 1/2) ln 2 and -k ln 2 for
        k in 0..126 to 3 floats each side, -FLT_MAX, -inf
     C  every float32 x <= 0: -inf to -0, and +0 (2^31 - 2^23 + 2 words)                                             */
#include "float_cell.h"
extern void ilk_expneg__aarch64(float *y, const float *x, long n);

#define CLAMP (-87.33654)
static double law(float x) { double v = x; return exp(v > CLAMP ? v : CLAMP); }
void ilk_expneg__ref(float *y, const float *x, long n) { for (long i = 0; i < n; i++) y[i] = (float)law(x[i]); }

enum { INSIDE, BELOW };                                  /* today: \ev's exh line, and its rand line */
const bin_t bins[] = {{"x in [-87.33654, 0]", 0, 2.5e-7, 0, 2.5e-7}, {"x < -87.33654 (clamped)", 0, 2.5e-7, 0, 2.5e-7}};
const int NBINS = 2;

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
    for (long i = 0; i < n; i++) bad |= judge(xs[i] < (float)CLAMP ? BELOW : INSIDE, y[i], law(xs[i]), xs[i]);
    if (bad) return fail_value();
  }
  ncase++;
  return 0;
}

static float pool[2048];
static int npool;
static void around(float c, int k) {
  float a = c, b = c;
  pool[npool++] = c;
  for (int i = 0; i < k; i++) { a = nextafterf(a, 0); b = nextafterf(b, -INFINITY); pool[npool++] = a; pool[npool++] = b; }
}
static int part_a(void) {
  for (long n = 0; n <= 1024; n += 4)
    for (int d = 0; d < 8; d++) {
      for (long i = 0; i < n; i++) xs[i] = d < 4 ? -(float)(unit() * (d & 1 ? 200 : 88)) : -f32((u32)(rng() % 0x7f800001u));
      if (one_case(n, 3)) return 1;
    }
  return 0;
}
static int part_b(void) {
  around((float)CLAMP, 64);
  for (int k = 0; k < 127; k++) { around((float)(-(k + 0.5) * M_LN2), 3); if (k) around((float)(-k * M_LN2), 3); }
  around(-1.0f, 3); around(-FLT_MIN, 3); around(-0x1p-126f * 2, 3); around(-0x1p-24f, 3); around(-0x1p-25f, 3);
  pool[npool++] = 0.0f; pool[npool++] = -0.0f; pool[npool++] = -0x1p-149f; pool[npool++] = -FLT_MAX; pool[npool++] = -INFINITY;
  while (npool % 4) pool[npool++] = -0.5f;
  for (int s = 0; s < npool; s++) {                      /* word i meets word i + s in the same step, in every lane */
    for (int i = 0; i < npool; i++)
      for (int l = 0; l < 4; l++) xs[4 * i + l] = pool[l == s % 4 ? i : (i + s + l) % npool];
    if (one_case(4L * npool, 1 << (s & 1))) return 1;
  }
  return 0;
}
static int part_c(void) {
  u32 w = 0x80000000u;                                   /* -0 down to -inf */
  for (; w <= 0xff800000u;) {
    long n = 0;
    for (; n < 65536 && w <= 0xff800000u; n++) xs[n] = f32(w++);
    while (n % 4) xs[n++] = 0.0f;
    if (one_case(n, 1 << (w >> 16 & 1))) return 1;
  }
  return 0;
}
const part_t parts[] = {{"A", part_a}, {"B", part_b}, {"C", part_c}};
const int NPARTS = 3;
static void setup(void) { Y = fc_region(4 * 65536); X = fc_region(4 * 65536); }
int main(void) { return fc_main((void *)ilk_expneg__aarch64, setup); }
