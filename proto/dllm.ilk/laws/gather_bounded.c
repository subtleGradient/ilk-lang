/* gather_bounded: the real `gather/aarch64` cell on every input of a stated finite domain. Built and driven by
   gather_bounded.py. Every case runs twice: each array flush against an unmapped page above it, then below it. Per run:
     output     every cell of y[0:R, 0:ldy] equals ilk_gather__ref bit for bit
     footprint  no byte beside y, x or cols written (and no access past the unmapped page), x and cols unchanged,
                no stack byte written
     return     SP, x18, x19..x29, d8..d15 as they were
   Domain (the label `bounded` claims every input here and nothing beyond; gather_bounded.py states it in the record).
   Shapes are counted whole; the cell never looks at an x word, so x's contents are stated, not enumerated:
     A  R in 0..3, ldx in 1..6, n in 0..6, ldy in n..n+9, every cols in [0, ldx)^n, x[i] = a word of its own per i
     B  R in 0..3, ldx in {1, 2}, n in 7..12, ldy in n..n+9, every cols in [0, ldx)^n, x as in A
     C  R = 1, n = ldx = ldy = 1024, cols = identity: every 32-bit word once as an x value                          */
#include "a64_call.h"
#include <time.h>

extern void ilk_gather__aarch64(float *y, const float *x, const int32_t *cols, long R, long n, long ldx, long ldy);

/* the law, in C; gather_bounded.py runs it under `ilk`'s own checker against spec.ilk's \law */
void ilk_gather__ref(float *y, const float *x, const int32_t *cols, long R, long n, long ldx, long ldy) {
  for (long r = 0; r < R; r++)
    for (long t = 0; t < ldy; t++) {
      uint32_t w = 0;
      if (t < n) memcpy(&w, (const char *)x + 4 * (r * ldx + cols[t]), 4);
      memcpy((char *)y + 4 * (r * ldy + t), &w, 4);
    }
}

static region Y, X, C;
static long ncase;
static uint32_t want[4096], xw[4096];

static int fail(const char *what, long R, long n, long ldx, long ldy, const int32_t *cols, int where) {
  fprintf(stderr, "FAIL %s: R=%ld n=%ld ldx=%ld ldy=%ld %s cols=[", what, R, n, ldx, ldy, where == REG_HI ? "hi" : "lo");
  for (long i = 0; i < n && i < 16; i++) fprintf(stderr, "%s%d", i ? "," : "", cols[i]);
  fprintf(stderr, "%s]\n", n > 16 ? ",..." : "");
  return 1;
}

static int one_case(long R, long n, long ldx, long ldy, const int32_t *cols) {
  size_t nx = 4 * R * ldx, ny = 4 * R * ldy, nc = 4 * n;
  ilk_gather__ref((float *)want, (float *)xw, cols, R, n, ldx, ldy);
  for (int where = REG_HI; where <= REG_LO; where++) {
    void *y = region_place(&Y, ny, where), *x = region_place(&X, nx, where), *c = region_place(&C, nc, where);
    memcpy(x, xw, nx);
    memcpy(c, cols, nc);
    uint64_t a[7] = {(uintptr_t)y, (uintptr_t)x, (uintptr_t)c, R, n, ldx, ldy};
    const char *e = abi_call((void *)ilk_gather__aarch64, a, 7, 0);
    if (!e && memcmp(y, want, ny)) e = "output";
    if (!e && (memcmp(x, xw, nx) || memcmp(c, cols, nc))) e = "input modified";
    if (!e && !(region_ok(&Y) && region_ok(&X) && region_ok(&C))) e = "write outside an array";
    if (e) return fail(e, R, n, ldx, ldy, cols, where);
  }
  ncase++;
  return 0;
}

static int shapes(long nlo, long nhi, long ldxhi) {
  int32_t cols[16];
  for (long ldx = 1; ldx <= ldxhi; ldx++)
    for (long n = nlo; n <= nhi; n++) {
      long total = 1;
      for (long i = 0; i < n; i++) total *= ldx;
      for (long k = 0; k < total; k++) {
        long u = k;
        for (long i = 0; i < n; i++) { cols[i] = (int32_t)(u % ldx); u /= ldx; }
        for (long R = 0; R <= 3; R++)
          for (long ldy = n; ldy <= n + 9; ldy++)
            if (one_case(R, n, ldx, ldy, cols)) return 1;
      }
    }
  return 0;
}

int main(void) {
  struct timespec t0, t1;
  static int32_t id[1024];
  a64_init();
  region_init(&Y, sizeof want); region_init(&X, sizeof xw); region_init(&C, 4096);
  clock_gettime(CLOCK_MONOTONIC, &t0);
  for (uint32_t i = 0; i < 4096; i++) xw[i] = 0x9E3779B9u * (i + 1);      /* distinct: the factor is odd */
  int rc = shapes(0, 6, 6) || shapes(7, 12, 2);
  long na = ncase;
  for (int i = 0; i < 1024; i++) id[i] = i;
  for (uint64_t b = 0; b < (1ull << 32) && !rc; b += 1024) {
    for (int i = 0; i < 1024; i++) xw[i] = (uint32_t)(b + i);
    rc = one_case(1, 1024, 1024, 1024, id);
  }
  if (!rc && !(region_clean(&Y) && region_clean(&X) && region_clean(&C) && region_clean(&a64_stk))) {
    fprintf(stderr, "FAIL a write far outside an array or the stack window, in some case\n");
    rc = 1;
  }
  clock_gettime(CLOCK_MONOTONIC, &t1);
  printf("%s cases=%ld shapes=%ld words=%ld seconds=%.1f\n", rc ? "FAIL" : "PASS", ncase, na, ncase - na,
         (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec));
  return rc;
}
