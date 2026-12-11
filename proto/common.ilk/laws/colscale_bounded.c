/* colscale_bounded: the real `colscale/aarch64` cell on every input of a stated finite domain. Built and driven by
   colscale_bounded.py, which states the same domain in the record. The contract tested: R >= 1, L >= 1, ld >= c16 =
   ceil16(L), y and r apart, FPCR = 0. (With R = 0 or L = 0 the cell still writes; \cap doesn't say so yet.) Per run:
     output     y[0:R, 0:L] is the correctly rounded product of the old y[r, c] and r[c], bit for bit (two NaNs count
                as equal). The product is integer arithmetic (product() below), not this chip's FMUL.
     footprint  columns c16..ld of every row unchanged, r unchanged, nothing written beside an array, no access past
                an unmapped page, no stack byte written. y ends with its last row's column c16, and r has c16 words:
                stricter than the signature, which allows ld. Columns L..c16 of y may hold anything after the call.
     return     SP, x18, x19..x29, d8..d15 and FPCR as they were
     entry      x5..x17 and v0..v7, v16..v31 hold fresh garbage, so a register used before it is set shows up
   "hi"/"lo": each array against an unmapped page above it / below it. "Mixed" words, from a fixed seed: 1/4 from the
   pool, 1/4 any 32 bits, 1/2 with a magnitude in [2^-27, 2^23), where a wrong partner can't hide behind 0, inf or NaN.
   Domain. Shapes are enumerated whole, values only where it says so:
     A  every R in 1..40, L in 1..130, ld in c16 + {0..17, 32, 33}; mixed words; hi and lo
     B  every L in 1..1100 with R in {1, 2, 64}, and every R in 1..1100 with L in {1, 16, 17}; ld in c16 + {0, 16};
        mixed; hi and lo
     C  L in 2^k + {-1, 0, 1}, k in 11..22, R in {1, 2}; R in 2^k + {-1, 0, 1}, k in 11..18, L in {1, 17};
        ld in c16 + {0, 16}; mixed; hi and lo
     D  every R in 1..5, L in 1..200, ld in 2^k + {0, 4096}, k in 13..36: every ROW alone between unmapped pages,
        hi and lo, so reads between rows fault too; mixed
     E  every ordered pair of the pool's 4096 words (both signs, every exponent, 8 fractions), in each of the 16
        columns of a step (R = 64, L = ld = 4096)
     F  every 32-bit word once in y and once in r; its partner is drawn from mixed words (R = 1, L = ld = 4096)
     G  2^26 exact ties and 2^26 products one unit of the exact product beside a tie, normal and subnormal results,
        a quarter of the normal ones at the overflow border (R = 1, L = ld = 4096)
     H  L = 2^31 + 1 and 2^32 + 1 with R = 1, and R = 2^32 + 1 with L = 1, ld = 16: the array's pages are one small
        block mapped many times, and its words count how often they were multiplied                              */
#include "a64_call.h"
#include <time.h>

extern void ilk_colscale__aarch64(float *y, const float *r, long R, long L, long ld);
typedef uint32_t u32;
typedef uint64_t u64;

/* ---- the law, in C ---- */

#define ISNAN(w) (((w) & 0x7fffffffu) > 0x7f800000u)

/* The correctly rounded (nearest, ties to even) float32 product, in integers. A NaN result is 7fc00000. */
static inline u32 product(u32 a, u32 b) {
  u32 s = (a ^ b) & 0x80000000u, ua = a & 0x7fffffffu, ub = b & 0x7fffffffu;
  int xa = ua >> 23, xb = ub >> 23;
  if (xa == 255 || xb == 255)
    return ISNAN(a) || ISNAN(b) || !ua || !ub ? 0x7fc00000u : s | 0x7f800000u;
  if (!ua || !ub) return s;
  u64 ma = xa ? (ua & 0x7fffff) | 0x800000 : ua, mb = xb ? (ub & 0x7fffff) | 0x800000 : ub, m = ma * mb;
  int e = (xa ? xa : 1) + (xb ? xb : 1) - 300;           /* the value is m * 2^e, exactly */
  int q = 63 - __builtin_clzll(m) - 23 + e;              /* the last place kept: 24 bits, but never below 2^-149 */
  if (q < -149) q = -149;
  int sh = q - e;
  u64 n;
  if (sh <= 0) n = m << -sh;
  else if (sh > 60) n = 0;
  else {
    u64 rest = m & ((1ull << sh) - 1), half = 1ull << (sh - 1);
    n = m >> sh;
    n += rest > half || (rest == half && (n & 1));
  }
  if (n == 1u << 24) { n >>= 1; q++; }
  if (n < 1u << 23) return s | (u32)n;
  return q + 150 >= 255 ? s | 0x7f800000u : s | (u32)(q + 150) << 23 | ((u32)n & 0x7fffff);
}

/* colscale_bounded.py runs this under `ilk`'s own checker against spec.ilk's \law */
void ilk_colscale__ref(float *y, const float *r, long R, long L, long ld) {
  for (long i = 0; i < R; i++)
    for (long c = 0; c < L; c++) {
      u32 a, b;
      memcpy(&a, y + i * ld + c, 4);
      memcpy(&b, r + c, 4);
      a = product(a, b);
      memcpy(y + i * ld + c, &a, 4);
    }
}

/* ---- the call ---- */

/* The cell's caller-saved registers hold garbage at entry: abi_call calls this, and it jumps on to the cell. */
u64 cs_junk[8] __asm__(A64_SYM(cs_junk)) __attribute__((used, visibility("hidden")));
void cs_enter(void) __asm__(A64_SYM(cs_enter));
__asm__(".text\n.p2align 4\n.globl " A64_SYM(cs_enter) "\n" A64_SYM(cs_enter) ":\n" A64_ADDR("x17", cs_junk)
        "  msr fpcr, xzr\n"
        "  ldp q0, q1, [x17]\n  ldp q2, q3, [x17, #32]\n  ldp q4, q5, [x17]\n  ldp q6, q7, [x17, #32]\n"
        "  ldp q16, q17, [x17]\n  ldp q18, q19, [x17, #32]\n  ldp q20, q21, [x17]\n  ldp q22, q23, [x17, #32]\n"
        "  ldp q24, q25, [x17]\n  ldp q26, q27, [x17, #32]\n  ldp q28, q29, [x17]\n  ldp q30, q31, [x17, #32]\n"
        "  ldp x5, x6, [x17]\n  ldp x7, x8, [x17, #16]\n  ldp x9, x10, [x17, #32]\n  ldp x11, x12, [x17, #48]\n"
        "  ldp x13, x14, [x17, #8]\n  ldr x15, [x17, #40]\n  cmp x15, x14\n" A64_ADDR("x16", cs_target)
        "  ldr x16, [x16]\n  ldr x17, [x17, #48]\n  br x16\n");
void *cs_target __asm__(A64_SYM(cs_target)) __attribute__((used, visibility("hidden"))) = (void *)ilk_colscale__aarch64;

static u64 rng_s = 0x636F6C7363616C65ull;                /* splitmix64 */
static inline u64 rng(void) {
  u64 z = (rng_s += 0x9E3779B97F4A7C15ull);
  z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull;
  z = (z ^ (z >> 27)) * 0x94D049BB133111EBull;
  return z ^ (z >> 31);
}

static struct { const char *part; long R, L, ld; int where; } now;
static long ncase, nrun, nprod;

static int fail(const char *what) {
  fprintf(stderr, "FAIL %s: part %s R=%ld L=%ld ld=%ld %s\n", what, now.part, now.R, now.L, now.ld, now.where == REG_HI ? "hi" : "lo");
  return 1;
}
static void on_fault(int sig) {
  fprintf(stderr, "signal %d, ", sig);
  fail("FAULT: the cell accessed an unmapped or protected address");
  _exit(3);
}

static const char *call(void *y, const void *r) {
  u64 a[5] = {(uintptr_t)y, (uintptr_t)r, now.R, now.L, now.ld}, f;
  for (int i = 0; i < 8; i++) cs_junk[i] = rng();
  const char *e = abi_call((void *)cs_enter, a, 5, 0);
  nrun++;
  __asm__ volatile("mrs %0, fpcr\n\tmsr fpcr, xzr" : "=r"(f));
  return e ? e : f ? "FPCR changed" : NULL;
}

/* ---- words ---- */

#define POOL 4096
static u32 pool[POOL];
static void pool_init(void) {
  static const u32 frac[8] = {0, 1, 2, 0x2AAAAA, 0x3FFFFF, 0x400000, 0x400001, 0x7FFFFF};
  for (u32 i = 0; i < POOL; i++) pool[i] = (i >> 11) << 31 | ((i >> 3) & 255) << 23 | frac[i & 7];
}
static inline u32 mixed(void) {
  u64 z = rng();
  u32 w = (u32)z;
  switch (z >> 62) {
  case 0: return pool[w % POOL];
  case 1: return w;
  default: return (w & 0x807fffffu) | (u32)(100 + ((z >> 32) % 50)) << 23;
  }
}

/* ---- one case: y0 (R x ld, the last row to c16) and r0 (c16) are set ---- */

static long c16(long L) { return (L + 15) / 16 * 16; }
static region Y, X;
static u32 *y0, *r0;
static long y0_words;

static int row_ok(const u32 *y, const u32 *old) {        /* one row's outputs */
  u32 bad = 0;
  for (long c = 0; c < now.L; c++) {
    u32 w = product(old[c], r0[c]);
    bad |= y[c] != w && !(ISNAN(w) && ISNAN(y[c]));
  }
  nprod += now.L;
  return !bad;
}

static int one_case(const char *part, long R, long L, long ld, int places) {
  long C = c16(L), n = (R - 1) * ld + C;
  if (n > y0_words || ld < C) { fprintf(stderr, "harness: shape R=%ld L=%ld ld=%ld\n", R, L, ld); exit(2); }
  now.part = part; now.R = R; now.L = L; now.ld = ld;
  for (int where = REG_HI; where <= REG_LO; where++) {
    if (!(places >> where & 1)) continue;
    now.where = where;
    u32 *y = region_place(&Y, 4 * n, where), *r = region_place(&X, 4 * C, where);
    memcpy(y, y0, 4 * n);
    memcpy(r, r0, 4 * C);
    const char *e = call(y, r);
    for (long i = 0; i < R && !e; i++) {
      if (!row_ok(y + i * ld, y0 + i * ld)) e = "output";
      else if (i < R - 1 && memcmp(y + i * ld + C, y0 + i * ld + C, 4 * (ld - C))) e = "a column past ceil16(L) written";
    }
    if (!e && memcmp(r, r0, 4 * C)) e = "r modified";
    if (!e && !(region_ok(&Y) && region_ok(&X))) e = "write outside an array";
    if (e) return fail(e);
  }
  ncase++;
  return 0;
}
static int mixed_case(const char *part, long R, long L, long ld) {
  long C = c16(L), n = (R - 1) * ld + C;
  for (long i = 0; i < n && i < y0_words; i++) y0[i] = mixed();
  for (long i = 0; i < C; i++) r0[i] = mixed();
  return one_case(part, R, L, ld, 3);
}

static int part_a(void) {
  for (long R = 1; R <= 40; R++)
    for (long L = 1; L <= 130; L++)
      for (int j = 0; j < 20; j++)
        if (mixed_case("A", R, L, c16(L) + (j < 18 ? j : j + 14))) return 1;
  return 0;
}
static int part_b(void) {
  static const long few[3] = {1, 2, 64}, narrow[3] = {1, 16, 17};
  for (long n = 1; n <= 1100; n++)
    for (int j = 0; j < 3; j++)
      for (int g = 0; g <= 16; g += 16)
        if (mixed_case("B", few[j], n, c16(n) + g) || mixed_case("B", n, narrow[j], c16(narrow[j]) + g)) return 1;
  return 0;
}
static int part_c(void) {
  for (int k = 11; k <= 22; k++)
    for (long d = -1; d <= 1; d++)
      for (int g = 0; g <= 16; g += 16) {
        long n = (1l << k) + d;
        if (mixed_case("C", 1, n, c16(n) + g) || mixed_case("C", 2, n, c16(n) + g)) return 1;
        if (k <= 18 && (mixed_case("C", n, 1, 16 + g) || mixed_case("C", n, 17, 32 + g))) return 1;
      }
  return 0;
}

/* D: every row on a page of its own, everything between the rows unmapped */
static int part_d(void) {
  size_t pg = (size_t)sysconf(_SC_PAGESIZE);
  static u32 old[5][208];
  for (int k = 13; k <= 36; k++)
    for (long d = 0; d <= 4096; d += 4096) {
      long ld = (1l << k) + d;
      size_t st = 4 * (size_t)ld, span = 4 * st + 3 * pg;
      unsigned char *m = mmap(NULL, span, PROT_NONE, MAP_PRIVATE | MAP_ANON | MAP_NORESERVE, -1, 0);
      if (m == MAP_FAILED) die_("mmap (part D)");
      for (int i = 0; i < 5; i++) {
        if (mprotect(m + pg + i * st, pg, PROT_READ | PROT_WRITE)) die_("mprotect (part D)");
        memset(m + pg + i * st, POISON, pg);
      }
      for (long R = 1; R <= 5; R++)
        for (long L = 1; L <= 200; L++) {
          long C = c16(L);
          now.part = "D"; now.R = R; now.L = L; now.ld = ld;
          for (long i = 0; i < C; i++) { r0[i] = mixed(); for (int j = 0; j < 5; j++) old[j][i] = mixed(); }
          for (int where = REG_HI; where <= REG_LO; where++) {
            unsigned char *base = m + pg + (where == REG_HI ? pg - 4 * C : 0);
            u32 *r = region_place(&X, 4 * C, where);
            now.where = where;
            memcpy(r, r0, 4 * C);
            for (int i = 0; i < 5; i++) memcpy(base + i * st, old[i], 4 * C);
            const char *e = call(base, r);
            for (int i = 0; i < 5 && !e; i++) {
              const unsigned char *row = base + i * st, *lo = m + pg + i * st;
              if (i < R ? !row_ok((const u32 *)row, old[i]) : memcmp(row, old[i], 4 * C) != 0)
                e = i < R ? "output" : "a row past R written";
              else if (!poisoned(lo, row) || !poisoned(row + 4 * C, lo + pg)) e = "write outside a row";
              memset(base + i * st, POISON, 4 * C);
            }
            if (!e && (memcmp(r, r0, 4 * C) || !region_ok(&X))) e = "r, or beside r, written";
            if (e) return fail(e);
          }
          ncase++;
        }
      munmap(m, span);
    }
  return 0;
}

static int part_e(void) {
  for (int s = 0; s < 16; s++)
    for (long i0 = 0; i0 < POOL; i0 += 64) {
      for (long c = 0; c < POOL; c++) r0[c] = pool[(c + s) % POOL];
      for (long i = 0; i < 64; i++)
        for (long c = 0; c < POOL; c++) y0[i * POOL + c] = pool[(c + s + i0 + i) % POOL];
      if (one_case("E", 64, POOL, POOL, 1 << (i0 / 64 % 2))) return 1;
    }
  return 0;
}

static int part_f(void) {
  for (int side = 0; side < 2; side++)
    for (u64 b = 0; b < 1ull << 32; b += 4096) {
      u32 *all = side ? r0 : y0, *mix = side ? y0 : r0;
      for (int i = 0; i < 4096; i++) { all[i] = (u32)b + i; mix[i] = mixed(); }
      if (one_case("F", 1, 4096, 4096, 1 << (b / 4096 % 2))) return 1;
    }
  return 0;
}

/* A pair whose exact product lies `off` (in {-1, 0, 1}) units of that product from a tie. Both operands normal. */
static void tie_pair(int off, u32 *pa, u32 *pb) {
  for (;;) {
    u64 z = rng(), a, b;
    int sh;                                              /* bits rounded away; the tie's bit is sh - 1 */
    if (off == 0) {
      int tz = 22 + (int)(z % 25), i, lo = tz > 23 ? tz - 23 : 0, hi = tz < 23 ? tz : 23;
      i = lo + (int)((z >> 8) % (u64)(hi - lo + 1));     /* a and b share the product's trailing zeros */
      a = ((z >> 16 & 0x7fffff) | 0x800001u) & 0xffffff;
      b = ((rng() >> 16 & 0x7fffff) | 0x800001u) & 0xffffff;
      a = (a >> i | 1) << i; b = (b >> (tz - i) | 1) << (tz - i);
      sh = tz + 1;
    } else {
      sh = 23 + (int)(z & 1);
      a = (z >> 16 & 0x7fffff) | 0x800001u;
      u64 inv = a;                                       /* Newton: a's inverse mod 2^48 */
      for (int k = 0; k < 5; k++) inv *= 2 - a * inv;
      b = (inv * ((1ull << (sh - 1)) + (u64)(int64_t)off)) & ((1ull << sh) - 1);
      if (sh == 23) b |= 0x800000;
      if (b < 0x800000) continue;
    }
    u64 m = a * b;
    int len = 64 - __builtin_clzll(m), sum;              /* sum of the two exponent fields */
    if (sh < len - 24) continue;
    if (sh > len - 24) sum = 151 - sh;                   /* subnormal result: the last place kept is 2^-149 */
    else {
      int lo = 151 - sh, hi = 405 - sh;                  /* last place kept from 2^-149 up; at hi the result is inf */
      sum = (z >> 40) % 4 == 0 ? hi - (int)((z >> 48) % 3) : lo + (int)((z >> 48) % (u64)(hi - lo + 1));
    }
    if (sum < 2 || sum > 508) continue;
    int xlo = sum > 255 ? sum - 254 : 1, xhi = sum > 255 ? 254 : sum - 1, xa = xlo + (int)(rng() % (u64)(xhi - xlo + 1));
    z = rng();
    *pa = (u32)(z & 1) << 31 | (u32)xa << 23 | ((u32)a & 0x7fffff);
    *pb = (u32)(z >> 1 & 1) << 31 | (u32)(sum - xa) << 23 | ((u32)b & 0x7fffff);
    return;
  }
}
static int part_g(void) {
  for (int near = 0; near < 2; near++)
    for (long b = 0; b < 1l << 14; b++) {
      for (int i = 0; i < 4096; i++) tie_pair(near ? (i & 1 ? 1 : -1) : 0, &y0[i], &r0[i]);
      if (one_case("G", 1, 4096, 4096, 1 << (b % 2))) return 1;
    }
  return 0;
}

/* H: an array of 64 + reps * BLOCK bytes: its first 16 words at the end of a page of their own, then the same BLOCK of
   memory mapped reps times, then an unmapped page. All words start as `start`; returns the array. */
#define BLOCK (1l << 24)
typedef struct { unsigned char *m, *head; size_t span; u32 *block; } alias;
static alias alias_make(size_t reps, u32 start, int writable) {
  size_t pg = (size_t)sysconf(_SC_PAGESIZE);
  alias a;
  char name[] = "/tmp/colscale-XXXXXX";
  int fd = mkstemp(name);
  if (fd < 0 || unlink(name) || ftruncate(fd, BLOCK)) die_("block file (part H)");
  a.span = 3 * pg + reps * BLOCK;
  a.m = mmap(NULL, a.span, PROT_NONE, MAP_PRIVATE | MAP_ANON | MAP_NORESERVE, -1, 0);
  if (a.m == MAP_FAILED || mprotect(a.m + pg, pg, PROT_READ | PROT_WRITE)) die_("mmap (part H)");
  a.head = a.m + 2 * pg - 64;
  a.block = mmap(NULL, BLOCK, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
  if (a.block == MAP_FAILED) die_("mmap block (part H)");
  for (long i = 0; i < BLOCK / 4; i++) a.block[i] = start;
  memset(a.m + pg, POISON, pg);
  for (int i = 0; i < 16; i++) memcpy(a.head + 4 * i, &start, 4);
  for (size_t k = 0; k < reps; k++)
    if (mmap(a.m + 2 * pg + k * BLOCK, BLOCK, writable ? PROT_READ | PROT_WRITE : PROT_READ, MAP_SHARED | MAP_FIXED, fd, 0) == MAP_FAILED)
      die_("mmap alias (part H)");
  close(fd);
  return a;
}
static void alias_free(alias *a) { munmap(a->m, a->span); munmap(a->block, BLOCK); }

static int huge(long R, long L) {
  const u32 one = 0x3f800000, up = 0x3f800001;           /* 1 and 1 + 2^-23: every multiplication moves the word */
  size_t reps = (R * c16(L) - 16) / (BLOCK / 4), pg = (size_t)sysconf(_SC_PAGESIZE);
  now.part = "H"; now.R = R; now.L = L; now.ld = c16(L); now.where = REG_HI;
  alias y = alias_make(reps, one, 1), x;
  const void *r;
  if (R == 1) { x = alias_make(reps, up, 0); r = x.head; }
  else {
    u32 *w = region_place(&X, 64, REG_HI);
    for (int i = 0; i < 16; i++) w[i] = up;
    r = w;
  }
  const char *e = call(y.head, r);
  u32 once = product(one, up), all = one;
  for (size_t k = 0; k < reps; k++) all = product(all, up);
  /* free: the columns past L, which are the last row's (R = 1: the last 15 words; else 15 of every 16) */
  for (long c = 0; c < (R == 1 ? 16 : L) && !e; c++) if (memcmp(y.head + 4 * c, &once, 4)) e = "output (first words)";
  for (long i = 0; i < BLOCK / 4 && !e; i++)
    if ((R == 1 ? i <= BLOCK / 4 - 16 : i % 16 < L) && y.block[i] != all) e = "output (a word multiplied the wrong number of times)";
  if (!e && !poisoned(y.m + pg, y.head)) e = "write outside an array";
  if (!e && R == 1) {
    for (int c = 0; c < 16; c++) if (memcmp(x.head + 4 * c, &up, 4)) e = "r modified";
    if (!poisoned(x.m + pg, x.head)) e = "write outside an array";
  }
  alias_free(&y);
  if (R == 1) alias_free(&x);
  if (e) return fail(e);
  ncase++;
  nprod += R * L;
  return 0;
}
static int part_h(void) { return huge(1, (1l << 31) + 1) || huge(1, (1l << 32) + 1) || huge((1l << 32) + 1, 1); }

/* product() against the compiler's float product: every pool pair, and 2^26 mixed pairs */
static int self_check(void) {
  for (long i = 0; i < (1l << 24) + (1l << 26); i++) {
    u32 a = i < 1l << 24 ? pool[i >> 12] : mixed(), b = i < 1l << 24 ? pool[i & 4095] : mixed(), w = product(a, b), v;
    float f, g;
    memcpy(&f, &a, 4); memcpy(&g, &b, 4);
    f *= g;
    memcpy(&v, &f, 4);
    if (v != w && !(ISNAN(v) && ISNAN(w))) { fprintf(stderr, "harness: product(%08x, %08x) = %08x, C says %08x\n", a, b, w, v); return 1; }
  }
  return 0;
}

static double clock_s(void) {
  struct timespec t;
  clock_gettime(CLOCK_MONOTONIC, &t);
  return t.tv_sec + 1e-9 * t.tv_nsec;
}

int main(void) {
  static const struct { const char *name; int (*run)(void); } parts[] = {
    {"A", part_a}, {"B", part_b}, {"C", part_c}, {"D", part_d}, {"E", part_e}, {"F", part_f}, {"G", part_g}, {"H", part_h}};
  struct sigaction sa;
  double t0 = clock_s();
  a64_init();
  memset(&sa, 0, sizeof sa);
  sa.sa_handler = on_fault;
  sa.sa_flags = SA_ONSTACK;
  if (sigaction(SIGSEGV, &sa, NULL) || sigaction(SIGBUS, &sa, NULL) || sigaction(SIGILL, &sa, NULL)) die_("signals");
  y0_words = ((1l << 18) + 1) * 48;                      /* the largest shape, R = 2^18 + 1 with ld = 48 */
  y0 = malloc(4 * y0_words); r0 = malloc(4 * ((1l << 22) + 64));
  if (!y0 || !r0) die_("malloc");
  region_init(&Y, 4 * y0_words); region_init(&X, 4 * ((1l << 22) + 64));
  pool_init();
  if (self_check()) return 2;
  int rc = 0;
  for (size_t i = 0; i < sizeof parts / sizeof *parts && !rc; i++) {
    double t = clock_s();
    long n = ncase, p = nprod;
    rc = parts[i].run();
    if (!rc) fprintf(stderr, "part %s: cases=%ld products=%ld seconds=%.1f\n", parts[i].name, ncase - n, nprod - p, clock_s() - t);
  }
  if (!rc && !(region_clean(&Y) && region_clean(&X) && region_clean(&a64_stk)))
    rc = fail("a write far outside an array or the stack window, in some case; the last one");
  printf("%s cases=%ld runs=%ld products=%ld seconds=%.1f\n", rc ? "FAIL" : "PASS", ncase, nrun, nprod, clock_s() - t0);
  return rc;
}
