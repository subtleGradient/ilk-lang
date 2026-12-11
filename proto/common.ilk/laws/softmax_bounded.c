/* softmax_bounded: the real `softmax/aarch64` cell on every input of a stated finite domain (float_cell.h has the
   machinery; softmax_bounded.py states the domain in the record). Contract: ld >= c16 = ceil16(L), s and r apart, every
   column's maximum finite. s ends with its last row's column c16 and r has c16 words; columns L..c16 of both may hold
   anything, before (NaN and inf included) and after; columns c16..ld stay. M = 0 or L = 0 touches nothing.
   Reference in double: d = s - max, e = exp(max(d, -87.33654)), r = 1 / sum(e).
     A  every M in 0..40, L in 0..50, ld in c16 + {0, 1, 5, 16}, N(0, 4) with 40% masked (-inf); hi and lo
     B  M in {64, 100, 300, 576} with every L in 1..80 and L in {96, 571, 576}, N(0, 4) with 40% masked; hi and lo
     C  M in 1..100, L = ld = 128, each column of its own kind, the maximum at each row in turn: all equal; within a few
        ulps; spread 1e-3, 1, 30, 200, 1e6, 1e38; offset by up to 1e6; one finite among masks; all the others at one d, or
        at one each, from an edge pool (the clamp, the range-reduction boundaries, exp(d) = half an ulp of 1), or all in
        -17.5 to -16
     D  every float32 d in [-104, -2^-26] under a maximum of 0, in each of the cell's 4 copies of exp (M = 48, L = ld = 1024)
     E  (added 2026-12-11, after two blind mutants passed A to D: proto/notes/blind-six/witness.py) 4,000,000 columns of
        M in 20..50 keys where both errors of r run the same way: 0, keys at the two worst reduced arguments (-0.3466 and
        -0.6931), one that brings the sum just past 2, 4 or 8, then keys just under half an ulp of that sum
     F  (added 2026-12-11 with the sum in double) M in {54, 100, 300, 576, 1024, 4096}, 4,096 columns each, for a sum that errs
        the same way at every key: T = 1 to 8 keys at 0 and all the others where exp(d) is 0.5 to 1.5 times half an ulp
        of T; or keys 1 - e, e up to M 2^-25, where a float32 sum past 2^k drops each e
   Until 2026-12-11 the cell added in float32. Each key at d = -16.64 was then dropped or doubled next to a 1, r was off by
   (M - 1) 2^-24, and C kept such columns to M <= 50 because the law failed from 54. F is what that left out.             */
#include "float_cell.h"
extern void ilk_softmax__aarch64(float *s, float *r, long M, long L, long ld);

#define CLAMP (-87.33654)
void ilk_softmax__ref(float *s, float *r, long M, long L, long ld) {
  for (long c = 0; c < L; c++) {
    double mx = -INFINITY, sum = 0;
    for (long m = 0; m < M; m++) if (s[m * ld + c] > mx) mx = s[m * ld + c];
    for (long m = 0; m < M; m++) { double e = exp(fmax(s[m * ld + c] - mx, CLAMP)); sum += e; s[m * ld + c] = (float)e; }
    r[c] = (float)(1 / sum);
  }
}

enum { SBIG, STAIL, SCLAMP, RDRAWN, RSHAPED, RSUMS, RLONG };
static int shaped, sums, longs;
const bin_t bins[] = {{"s, d in [-16, 0]", 0, 8e-7, 0, 8e-7}, {"s, d in [-87.33654, -16)", 0, 4.5e-6, 0, 4.5e-6},
                      {"s, d below the clamp", 0, 3e-7, 0, 3e-7}, {"r, parts A and B (ev's words)", 0, 2e-7, 0, 2e-7},
                      {"r, parts C and D", 0, 2e-7, 0, 2e-7}, {"r, part E", 0, 2e-7, 0, 2e-7}, {"r, part F", 0, 2e-7, 0, 2e-7}};
const int NBINS = 7;

#define MAXN (4096L * 128)
static region *S, *Q;
static float s0[MAXN];
static struct { long M, L, ld; int w; } now;
static void fc_where(char *b, size_t k) { snprintf(b, k, "M=%ld L=%ld ld=%ld %s", now.M, now.L, now.ld, now.w == REG_HI ? "hi" : "lo"); }
static long c16(long L) { return (L + 15) / 16 * 16; }

static int one_case(long M, long L, long ld, int places) {
  long C = c16(L), n = M ? (M - 1) * ld + C : 0;
  if (n > MAXN || ld < C) { fprintf(stderr, "harness: shape\n"); exit(2); }
  now.M = M; now.L = L; now.ld = ld;
  for (int w = REG_HI; w <= REG_LO; w++) {
    if (!(places >> w & 1)) continue;
    now.w = w;
    float *s = region_place(S, 4 * n, w), *r = region_place(Q, 4 * C, w);
    memcpy(s, s0, 4 * n);
    memset(r, 0x5A, 4 * C);
    u64 a[5] = {(uintptr_t)s, (uintptr_t)r, M, L, ld};
    const char *e = fc_call(a, 5, 64);                   /* 64 bytes of stack for d8..d15 */
    if (!e && !(region_ok(S) && region_ok(Q))) e = "write outside an array";
    for (long m = 0; m + 1 < M && !e; m++) if (memcmp(s + m * ld + C, s0 + m * ld + C, 4 * (ld - C))) e = "a column past ceil16(L) written";
    if (!e && (!M || !L)) {
      if (n && memcmp(s, s0, 4 * n)) e = "s written with nothing to do";
      for (long c = 0; c < C && !e; c++) if (bits(r[c]) != 0x5A5A5A5Au) e = "r written with nothing to do";
    }
    if (e) return fail(e);
    int bad = 0;
    for (long c = 0; c < L && M; c++) {
      double mx = -INFINITY, sum = 0;
      for (long m = 0; m < M; m++) if (s0[m * ld + c] > mx) mx = s0[m * ld + c];
      for (long m = 0; m < M; m++) {
        double d = s0[m * ld + c] - mx, v = exp(d > CLAMP ? d : CLAMP);
        sum += v;
        bad |= judge(d >= -16 ? SBIG : d >= CLAMP ? STAIL : SCLAMP, s[m * ld + c], v, d);
      }
      bad |= judge(longs ? RLONG : sums ? RSUMS : shaped ? RSHAPED : RDRAWN, r[c], 1 / sum, (double)M);
    }
    if (bad) return fail_value();
  }
  ncase++;
  return 0;
}

static float junk(void) { return f32((u32)rng()); }
static void masked(long M, long L, long ld) {            /* N(0, 4), 40% -inf, one row of each column kept finite */
  long C = c16(L), n = M ? (M - 1) * ld + C : 0;
  for (long i = 0; i < n; i++) s0[i] = i % ld < L ? (unit() < 0.4 ? -INFINITY : (float)(normal() * 4)) : junk();
  for (long c = 0; c < L && M; c++) s0[(long)(rng() % (u64)M) * ld + c] = (float)(normal() * 4);
}
static int part_a(void) {
  static const int pad[] = {0, 1, 5, 16};
  for (long M = 0; M <= 40; M++)
    for (long L = 0; L <= 50; L++)
      for (int p = 0; p < 4; p++) {
        masked(M, L, c16(L) + pad[p]);
        if (one_case(M, L, c16(L) + pad[p], 3)) return 1;
      }
  return 0;
}
static int part_b(void) {
  static const long Ms[] = {64, 100, 300, 576};
  for (int i = 0; i < 4; i++)
    for (long j = 1; j <= 83; j++) {
      long L = j <= 80 ? j : j == 81 ? 96 : j == 82 ? 571 : 576, ld = c16(L) + (j & 1 ? 0 : 32);
      masked(Ms[i], L, ld);
      if (one_case(Ms[i], L, ld, 3)) return 1;
    }
  return 0;
}

static float pool[1024];
static int npool;
static void around(float c, int k) {
  float a = c, b = c;
  pool[npool++] = c;
  for (int i = 0; i < k; i++) { a = nextafterf(a, 0); b = nextafterf(b, -INFINITY); pool[npool++] = a; pool[npool++] = b; }
}
static void column(long M, long top, long c, long ld, int kind) {
  static const double spread[] = {1e-3, 1, 30, 200, 1e6};
  double off = kind & 1 ? (unit() - 0.5) * 2e6 : 0;
  float mx = (float)off, one = pool[rng() % (u64)npool];
  for (long m = 0; m < M; m++) {
    float v;
    switch (kind / 2) {
    case 0: v = mx; break;                                            /* all equal */
    case 1: v = mx; for (int k = (int)(rng() & 7); k > 0; k--) v = nextafterf(v, -INFINITY); break;
    case 2: case 3: case 4: case 5: case 6: v = (float)(off - spread[kind / 2 - 2] * unit()); break;
    case 7: v = (float)((unit() - 0.5) * 6.8e38); break;              /* differences past FLT_MAX */
    case 8: v = -INFINITY; break;
    case 9: v = one; break;                                           /* one d for all, under a maximum of 0 */
    case 10: v = pool[rng() % (u64)npool]; break;
    default: v = (float)(-17.5 + 1.5 * unit()); break;                /* exp(d) around half an ulp of 1 */
    }
    s0[m * ld + c] = v;
  }
  float best = kind / 2 == 7 ? 0 : kind / 2 >= 9 ? 0.0f : mx;
  if (kind / 2 == 7) { for (long m = 0; m < M; m++) if (s0[m * ld + c] > best) best = s0[m * ld + c]; }
  s0[top * ld + c] = best;
}
static int part_c(void) {
  shaped = 1;
  around((float)CLAMP, 16);
  for (int k = 0; k < 126; k++) { around((float)(-(k + 0.5) * M_LN2), 1); if (k) around((float)(-k * M_LN2), 1); }
  around(-17.3286795f, 16); around(-0x1p-24f, 1); around(-0x1p-25f, 1); pool[npool++] = -0.0f; pool[npool++] = -FLT_MAX;
  for (long M = 1; M <= 100; M++)
    for (long top = 0; top < M; top++) {
      for (long c = 0; c < 128; c++) column(M, top, c, 128, (int)((c * 5 + top + M) % 24));
      if (one_case(M, 128, 128, 1 << (top & 1))) return 1;
    }
  return 0;
}
static int part_d(void) {
  shaped = 1;
  u32 lo = bits(-0x1p-26f), hi = bits(-104.0f);
  for (int copy = 0; copy < 4; copy++)
    for (u32 w = lo; w <= hi;) {
      for (long c = 0; c < 1024; c++) s0[c] = 0;
      for (long i = 0; i < 47; i++)                      /* word k goes to copy (k / 4 + copy) % 4 of exp */
        for (long c = 0; c < 1024; c++) s0[(i + 1) * 1024 + (c / 16 * 16 + (c + 4 * copy) % 16)] = f32(w <= hi ? w++ : hi);
      if (one_case(48, 1024, 1024, 1 << (w & 1))) return 1;
    }
  return 0;
}
static int part_e(void) {
  sums = 1;
  for (int i = 0; i < 31250; i++) {
    long M = i & 1 ? 50 : 20 + (long)(rng() % 31);
    for (long c = 0; c < 128; c++) {
      double top = (double)(2 << rng() % 3), d, rest;
      long k;
      do {
        d = (rng() & 1 ? -0.3460 : -0.6925) + between(-0.004, 0.004);
        k = (long)((top - 1) / exp(d));
        rest = top - 1 - k * exp(d) + between(0, 3e-5);
        if (k + 2 >= M) { top = 2; rest = 0; }
      } while (rest <= 0);
      for (long m = 0; m < M; m++)
        s0[m * 128 + c] = m == 0 ? 0 : m <= k ? (float)d : m == k + 1 ? (float)log(rest) : (float)(log(top * 0x1p-24) - between(1e-5, 2e-3));
    }
    if (one_case(M, 128, 128, 1 << (i >> 1 & 1))) return 1;
  }
  sums = 0;
  return 0;
}
static int part_f(void) {
  static const long Ms[] = {54, 100, 300, 576, 1024, 4096};
  longs = 1;
  for (int i = 0; i < 6; i++)
    for (int k = 0; k < 32; k++) {
      long M = Ms[i];
      for (long c = 0; c < 128; c++) {
        long T = 1 + (long)(rng() % 8);                  /* half an ulp of T: 2^(floor(log2 T) - 24) */
        double half = ldexp(1, ilogb((double)T) - 24), one = log(half * between(0.5, 1.5));
        for (long m = 0; m < M; m++)
          s0[m * 128 + c] = c & 1 ? (float)(-between(0, 1) * (double)M * 0x1p-25) : (float)(c & 2 ? one : log(half * between(0.5, 1.5)));
        for (long t = 0; t < T; t++) s0[(c & 4 ? t : (long)(rng() % (u64)M)) * 128 + c] = 0;
      }
      if (one_case(M, 128, 128, 3)) return 1;
    }
  longs = 0;
  return 0;
}
const part_t parts[] = {{"A", part_a}, {"B", part_b}, {"C", part_c}, {"D", part_d}, {"E", part_e}, {"F", part_f}};
const int NPARTS = 6;
static void setup(void) { S = fc_region(4 * MAXN); Q = fc_region(4 * 2048); }
int main(void) { return fc_main((void *)ilk_softmax__aarch64, setup); }
