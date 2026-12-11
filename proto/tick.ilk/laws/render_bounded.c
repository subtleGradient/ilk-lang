/* render_bounded: the real `render/aarch64` cell on every input of a stated finite domain. Built and driven by
   render_bounded.py (test code, not part of the server). Every case runs twice: the output flush against an unmapped page
   above it, then below it. Per run:
     output     the 48 bytes equal ilk_render__ref's (Tick.render t c and a zero byte)
     footprint  no byte beside the 48 written (and no access past the unmapped page), no stack byte written
     return     SP, x18, x19..x29, d8..d15 as they were
   Domain (the label `bounded` claims every input here and nothing beyond; render_bounded.py states it in the record):
     A  t = 1797000000 (December 2026) and every c in 0 .. 2^17
     B  c = 3 and every t in 0 .. 2^24, and every t in 1797000000 .. 1797000000 + 2^24 (194 days of seconds)
     C  every t in T x every c in Cs: T = 0..99, 10^j - 1, 10^j, 10^j + 1 (j = 1..19), 2^j - 1, 2^j, 2^j + 1
        (j = 1..63), 2^64 - 1; Cs = 0..99, 10^j - 1, 10^j, 10^j + 1 (j = 1..9), 2^j - 1, 2^j, 2^j + 1 (j = 1..31)      */
#include "a64_call.h"
#include <time.h>

extern void ilk_render__aarch64(int32_t *o, long t, long c);

/* the law, in C (Tick.render with t, c as natural numbers); render_bounded.py runs it under `ilk`'s own checker against
   spec.ilk's \law */
void ilk_render__ref(int32_t *o, long t, long c) {
  char s[49];
  uint64_t a = (uint64_t)t % 10000000000ull, b = (uint64_t)c % 100000ull;
  snprintf(s, sizeof s, "29\r\n<script>t(\"%010llu\",\"%05llu\")</script>\n\r\n", (unsigned long long)a, (unsigned long long)b);
  s[47] = 0;
  memcpy(o, s, 48);
}

static region O;
static long ncase;

static int one(uint64_t t, uint64_t c) {
  unsigned char want[48];
  ilk_render__ref((int32_t *)want, (long)t, (long)c);
  for (int where = REG_HI; where <= REG_LO; where++) {
    unsigned char *o = region_place(&O, 48, where);
    uint64_t a[3] = {(uintptr_t)o, t, c};
    const char *e = abi_call((void *)ilk_render__aarch64, a, 3, 0);
    if (!e && memcmp(o, want, 48)) e = "output";
    if (!e && !region_ok(&O)) e = "write outside the output";
    if (e) {
      fprintf(stderr, "FAIL %s: t=%llu c=%llu %s\n", e, (unsigned long long)t, (unsigned long long)c, where == REG_HI ? "hi" : "lo");
      return 1;
    }
  }
  ncase++;
  return 0;
}

static int specials(uint64_t *v, int jmax10, int jmax2) {
  int n = 0;
  for (uint64_t i = 0; i < 100; i++) v[n++] = i;
  uint64_t p = 1;
  for (int j = 1; j <= jmax10; j++) { p *= 10; v[n++] = p - 1; v[n++] = p; v[n++] = p + 1; }
  for (int j = 1; j <= jmax2; j++) { uint64_t q = 1ull << j; v[n++] = q - 1; v[n++] = q; v[n++] = q + 1; }
  return n;
}

int main(void) {
  struct timespec t0, t1;
  static uint64_t T[400], Cs[400];
  a64_init();
  region_init(&O, 48);
  clock_gettime(CLOCK_MONOTONIC, &t0);
  int rc = 0;
  for (uint64_t c = 0; c <= (1u << 17) && !rc; c++) rc = one(1797000000ull, c);
  long na = ncase;
  for (uint64_t t = 0; t <= (1u << 24) && !rc; t++) rc = one(t, 3) || one(1797000000ull + t, 3);
  long nb = ncase;
  int nt = specials(T, 19, 63), nc = specials(Cs, 9, 31);
  T[nt++] = ~0ull;
  for (int i = 0; i < nt && !rc; i++)
    for (int j = 0; j < nc && !rc; j++) rc = one(T[i], Cs[j]);
  if (!rc && !(region_clean(&O) && region_clean(&a64_stk))) {
    fprintf(stderr, "FAIL a write far outside the output or the stack window, in some case\n");
    rc = 1;
  }
  clock_gettime(CLOCK_MONOTONIC, &t1);
  printf("%s cases=%ld A=%ld B=%ld C=%ld seconds=%.1f\n", rc ? "FAIL" : "PASS", ncase, na, nb - na, ncase - nb,
         (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec));
  return rc;
}
