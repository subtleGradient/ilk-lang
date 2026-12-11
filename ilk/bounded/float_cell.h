/* float_cell: what the bounded harnesses of cells that round share (a64_call.h has the guarded arrays and the call).
   A harness laws/<col>_bounded.c includes this once and defines, before main's work starts:
     bins[], NBINS   the classes of outputs, each with today's tolerance and a proposed tighter one. Every output is
                     judged in exactly one bin, against a double computed from the law: |got - want| <= abs + rel |want|
     parts[], NPARTS the domain, one function per part, returning nonzero after fail()
     fc_where()      prints the current case
   and calls fc_main(). It keeps, per bin, the worst error and where: the slack is the gap between that and the tolerance.
   Environment, for looking into a mutant (bounded.py never sets them, so a recorded run is the whole domain, today's
   tolerance, stopping at the first failure):
     ILK_PARTS=AB    only these parts (the result line then says so)
     ILK_MODE=tight  judge by the proposed tolerance;  ILK_MODE=measure  never fail on a value, only count
     ILK_STATS=FILE  write the bins as JSON
   The cell's caller-saved registers hold fresh garbage at entry (x8..x17, v0..v7, v16..v31, NZCV; unused arguments too),
   and FPCR must come back as it was. */
#ifndef ILK_FLOAT_CELL_H
#define ILK_FLOAT_CELL_H
#include "a64_call.h"
#include <float.h>
#include <math.h>
#include <time.h>

typedef uint32_t u32;
typedef uint64_t u64;
typedef struct { const char *name; double abs, rel, tabs, trel; } bin_t;       /* t...: the proposed tolerance */
typedef struct { const char *name; int (*run)(void); } part_t;
typedef struct { u64 n, over, tover; double used, tused, err, rel, at_used, at_rel, want_used; } stat_t;
extern const bin_t bins[];
extern const part_t parts[];
extern const int NBINS, NPARTS;
static void fc_where(char *buf, size_t n);

static inline float f32(u32 w) { float f; memcpy(&f, &w, 4); return f; }
static inline u32 bits(float f) { u32 w; memcpy(&w, &f, 4); return w; }

/* ---- the call ---- */
u64 fc_junk[8] __asm__(A64_SYM(fc_junk)) __attribute__((used, visibility("hidden")));
void *fc_target __asm__(A64_SYM(fc_target)) __attribute__((used, visibility("hidden")));
void fc_enter(void) __asm__(A64_SYM(fc_enter));
__asm__(".text\n.p2align 4\n.globl " A64_SYM(fc_enter) "\n" A64_SYM(fc_enter) ":\n" A64_ADDR("x17", fc_junk)
        "  msr fpcr, xzr\n"
        "  ldp q0, q1, [x17]\n  ldp q2, q3, [x17, #32]\n  ldp q4, q5, [x17]\n  ldp q6, q7, [x17, #32]\n"
        "  ldp q16, q17, [x17]\n  ldp q18, q19, [x17, #32]\n  ldp q20, q21, [x17]\n  ldp q22, q23, [x17, #32]\n"
        "  ldp q24, q25, [x17]\n  ldp q26, q27, [x17, #32]\n  ldp q28, q29, [x17]\n  ldp q30, q31, [x17, #32]\n"
        "  ldp x8, x9, [x17, #16]\n  ldp x10, x11, [x17, #32]\n  ldp x12, x13, [x17]\n  ldp x14, x15, [x17, #48]\n"
        "  cmp x15, x14\n" A64_ADDR("x16", fc_target) "  ldr x16, [x16]\n  ldr x17, [x17, #40]\n  br x16\n");

static u64 rng_s = 0x666C6F617463656Cull;                /* splitmix64 */
static inline u64 rng(void) {
  u64 z = (rng_s += 0x9E3779B97F4A7C15ull);
  z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull;
  z = (z ^ (z >> 27)) * 0x94D049BB133111EBull;
  return z ^ (z >> 31);
}
static inline double unit(void) { return (double)(rng() >> 11) * 0x1p-53; }                 /* [0, 1) */
static inline double between(double a, double b) { return a + (b - a) * unit(); }
static double normal(void) { return sqrt(-2 * log(1 - unit())) * cos(6.283185307179586 * unit()); }

static const char *fc_part = "?";
static long ncase, nrun;
static int fail(const char *what) {
  char b[240];
  fc_where(b, sizeof b);
  fprintf(stderr, "FAIL %s: part %s %s\n", what, fc_part, b);
  return 1;
}
static void fc_fault(int sig) {
  fprintf(stderr, "signal %d, ", sig);
  fail("FAULT: the cell accessed an unmapped or protected address");
  _exit(3);
}
static const char *fc_call(const u64 *args, int nargs, size_t scratch) {
  u64 f;
  for (int i = 0; i < 8; i++) fc_junk[i] = rng();
  const char *e = abi_call((void *)fc_enter, args, nargs, scratch);
  nrun++;
  __asm__ volatile("mrs %0, fpcr\n\tmsr fpcr, xzr" : "=r"(f));
  return e ? e : f ? "FPCR changed" : NULL;
}

/* ---- the judge ---- */
static stat_t stats[64];
static int fc_tight, fc_measure;
static double bad_got, bad_want, bad_at;                 /* the last value out of tolerance */
/* `at` is what to print for this output: its input, or whatever finds it again. Returns 1 when out of tolerance. */
static inline int judge(int b, float got, double want, double at) {
  stat_t *s = &stats[b];
  double err = fabs((double)got - want), w = fabs(want), t = bins[b].abs + bins[b].rel * w, tt = bins[b].tabs + bins[b].trel * w;
  int over = !(err <= t), tover = !(err <= tt);
  s->n++; s->over += over; s->tover += tover;
  if (!(err <= s->err)) s->err = isnan(err) ? INFINITY : err;
  if (w >= 1e-38 && !(err <= s->rel * w)) {              /* relative figures only where float32 keeps 24 bits */
    s->rel = isnan(err) ? INFINITY : err / w; s->at_rel = at; }
  if (!(err <= s->used * t)) { s->used = t > 0 && !isnan(err) ? err / t : INFINITY; s->at_used = at; s->want_used = want; }
  if (!(err <= s->tused * tt)) s->tused = tt > 0 && !isnan(err) ? err / tt : INFINITY;
  if ((fc_tight ? tover : over) && !fc_measure) { bad_got = got; bad_want = want; bad_at = at; return 1; }
  return 0;
}
static int fail_value(void) {
  char b[160];
  snprintf(b, sizeof b, "value: got %.9g want %.9g (at %.9g)", bad_got, bad_want, bad_at);
  return fail(b);
}

static double clock_s(void) {
  struct timespec t;
  clock_gettime(CLOCK_MONOTONIC, &t);
  return t.tv_sec + 1e-9 * t.tv_nsec;
}
static region fc_regions[8];
static int fc_nregions;
static region *fc_region(size_t cap) { region_init(&fc_regions[fc_nregions], cap); return &fc_regions[fc_nregions++]; }

static void fc_num(FILE *f, const char *k, double v) {
  if (isfinite(v)) fprintf(f, ", \"%s\": %.17g", k, v);
  else fprintf(f, ", \"%s\": \"inf\"", k);
}
/* regions must be made by fc_region in setup() */
static int fc_main(void *cell, void (*setup)(void)) {
  struct sigaction sa;
  double t0 = clock_s();
  const char *only = getenv("ILK_PARTS"), *mode = getenv("ILK_MODE"), *out = getenv("ILK_STATS");
  fc_tight = mode && !strcmp(mode, "tight");
  fc_measure = mode && !strcmp(mode, "measure");
  fc_target = cell;
  a64_init();
  memset(&sa, 0, sizeof sa);
  sa.sa_handler = fc_fault;
  sa.sa_flags = SA_ONSTACK;
  if (sigaction(SIGSEGV, &sa, NULL) || sigaction(SIGBUS, &sa, NULL) || sigaction(SIGILL, &sa, NULL)) die_("signals");
  setup();
  int rc = 0;
  for (int i = 0; i < NPARTS && !rc; i++) {
    if (only && !strchr(only, parts[i].name[0])) continue;
    double t = clock_s();
    long n = ncase;
    rng_s = 0x666C6F617463656Cull + (u64)i * 0x1234567;  /* a part draws the same words whatever ran before it */
    fc_part = parts[i].name;
    rc = parts[i].run();
    if (!rc) fprintf(stderr, "part %s: cases=%ld seconds=%.1f\n", parts[i].name, ncase - n, clock_s() - t);
  }
  int clean = region_clean(&a64_stk);
  for (int i = 0; i < fc_nregions; i++) clean &= region_clean(&fc_regions[i]);
  if (!rc && !clean) rc = fail("a write far outside an array or the stack window, in some case; the last one");
  u64 nout = 0;
  for (int i = 0; i < NBINS; i++) nout += stats[i].n;
  if (out) {
    FILE *f = fopen(out, "w");
    if (!f) die_("ILK_STATS");
    fprintf(f, "[");
    for (int i = 0; i < NBINS; i++) {
      const stat_t *s = &stats[i];
      fprintf(f, "%s\n {\"bin\": \"%s\", \"outputs\": %llu, \"over\": %llu, \"over_tight\": %llu", i ? "," : "", bins[i].name,
              (unsigned long long)s->n, (unsigned long long)s->over, (unsigned long long)s->tover);
      fc_num(f, "tol_abs", bins[i].abs); fc_num(f, "tol_rel", bins[i].rel);
      fc_num(f, "tight_abs", bins[i].tabs); fc_num(f, "tight_rel", bins[i].trel);
      fc_num(f, "used", s->used); fc_num(f, "used_tight", s->tused); fc_num(f, "max_abs", s->err); fc_num(f, "max_rel", s->rel);
      fc_num(f, "at_used", s->at_used); fc_num(f, "want_used", s->want_used); fc_num(f, "at_rel", s->at_rel);
      fprintf(f, "}");
    }
    fprintf(f, "\n]\n");
    fclose(f);
  }
  printf("%s cases=%ld runs=%ld outputs=%llu seconds=%.1f%s%s%s%s\n", rc ? "FAIL" : "PASS", ncase, nrun, (unsigned long long)nout,
         clock_s() - t0, only ? " only=" : "", only ? only : "", mode ? " mode=" : "", mode ? mode : "");
  return rc;
}
#endif
