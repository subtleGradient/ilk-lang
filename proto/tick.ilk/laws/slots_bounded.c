/* slots_bounded: the real `slots/aarch64` cell (the count) on every input of a stated finite domain. Built and driven by
   slots_bounded.py (test code, not part of the server). Every case runs twice: each array flush against an unmapped page
   above it, then below it. Per run:
     output     cnt equals ilk_slots__ref's
     footprint  no byte beside cnt written (and no access past the unmapped page), tbl unchanged, no stack byte written
     return     SP, x18, x19..x29, d8..d15 as they were
   Domain (the label `bounded` claims every input here and nothing beyond; slots_bounded.py states it in the record):
     A  every table of n = 0..8 slots with every mode in {0, 1, 2, 3} (words 1..3 of each slot: distinct fixed values)
     B  n = 1024: every 32-bit word once as a mode (1024 at a time), words 1..3 set to 2
     C  n = 65600 (the server's table) with modes 2 at every k-th slot and 1 elsewhere, k = 1..64                      */
#include "a64_call.h"
#include <time.h>

extern void ilk_slots__aarch64(const int32_t *tbl, int32_t *cnt, long n);

/* the law, in C; slots_bounded.py runs it under `ilk`'s own checker against spec.ilk's \law */
void ilk_slots__ref(const int32_t *tbl, int32_t *cnt, long n) {
  int32_t c = 0;
  for (long i = 0; i < n; i++) c += tbl[4 * i] == 2;
  cnt[0] = c;
}

#define MAXN 65600
static region T, C;
static long ncase;
static int32_t tw[4 * MAXN];

static int one(long n) {
  int32_t want;
  ilk_slots__ref(tw, &want, n);
  for (int where = REG_HI; where <= REG_LO; where++) {
    int32_t *t = region_place(&T, 16 * n, where), *c = region_place(&C, 4, where);
    memcpy(t, tw, 16 * n);
    uint64_t a[3] = {(uintptr_t)t, (uintptr_t)c, (uint64_t)n};
    const char *e = abi_call((void *)ilk_slots__aarch64, a, 3, 0);
    if (!e && c[0] != want) e = "output";
    if (!e && memcmp(t, tw, 16 * n)) e = "input modified";
    if (!e && !(region_ok(&T) && region_ok(&C))) e = "write outside an array";
    if (e) {
      fprintf(stderr, "FAIL %s: n=%ld %s modes=[", e, n, where == REG_HI ? "hi" : "lo");
      for (long i = 0; i < n && i < 16; i++) fprintf(stderr, "%s%d", i ? "," : "", tw[4 * i]);
      fprintf(stderr, "%s]\n", n > 16 ? ",..." : "");
      return 1;
    }
  }
  ncase++;
  return 0;
}

int main(void) {
  struct timespec t0, t1;
  a64_init();
  region_init(&T, sizeof tw); region_init(&C, 4);
  clock_gettime(CLOCK_MONOTONIC, &t0);
  int rc = 0;
  for (long i = 0; i < MAXN; i++) { tw[4 * i + 1] = 0x11111111 * (int32_t)(i % 7 + 1); tw[4 * i + 2] = 2; tw[4 * i + 3] = -2; }
  for (long n = 0; n <= 8 && !rc; n++) {
    long total = 1L << (2 * n);
    for (long u = 0; u < total && !rc; u++) {
      for (long i = 0; i < n; i++) tw[4 * i] = (int32_t)((u >> (2 * i)) & 3);
      rc = one(n);
    }
  }
  long na = ncase;
  for (long i = 0; i < 1024; i++) tw[4 * i + 1] = tw[4 * i + 2] = tw[4 * i + 3] = 2;
  for (uint64_t b = 0; b < (1ull << 32) && !rc; b += 1024) {
    for (long i = 0; i < 1024; i++) tw[4 * i] = (int32_t)(uint32_t)(b + i);
    rc = one(1024);
  }
  long nb = ncase;
  for (long k = 1; k <= 64 && !rc; k++) {
    for (long i = 0; i < MAXN; i++) tw[4 * i] = i % k == 0 ? 2 : 1;
    rc = one(MAXN);
  }
  if (!rc && !(region_clean(&T) && region_clean(&C) && region_clean(&a64_stk))) {
    fprintf(stderr, "FAIL a write far outside an array or the stack window, in some case\n");
    rc = 1;
  }
  clock_gettime(CLOCK_MONOTONIC, &t1);
  printf("%s cases=%ld A=%ld B=%ld C=%ld seconds=%.1f\n", rc ? "FAIL" : "PASS", ncase, na, nb - na, ncase - nb,
         (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec));
  return rc;
}
