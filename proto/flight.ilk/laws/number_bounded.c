/* number_bounded: the real `number/aarch64` cell on every input of a stated finite domain (test code). Built by
   ref/bounded_remote.py (gold), run on renegade. Every case runs twice: the 64-byte output flush against an unmapped
   page above it, then below it. Per run:
     output     the bytes up to the text's end and the zero word after it equal law_number's (_flight_law.h)
     return     x0 = the text's length; SP, x18, x19..x29, d8..d15 as they were
     footprint  nothing written outside the 64 bytes (no access past the unmapped page), no stack byte written below
                the 64 bytes of scratch the cell states
   Domain (the label `bounded` claims every input here and nothing beyond; bounded_remote.py states it in the record):
     A  every subnormal with a fraction below 2^20, both signs                                       2 097 152
     B  every biased exponent 0..2047 x fractions {0..4, 2^51 - 1..2^51 + 1, 2^52 - 5..2^52 - 1}, both signs
     C  every integer 0..2^20 as a double; and 2^j + i for j = 20..53, i = -1000..1000 (as doubles)
     D  the double nearest 10^e for e = -330..310, and the 20 doubles each side of it
     E  every decimal of 1 to 3 significant digits, d.dd x 10^e for e = -330..310, read by strtod
     F  4 000 000 bit patterns from splitmix64, seed 2026121101                                    */
#include "_flight_bounded.h"
#include <math.h>

extern long ilk_number__aarch64(long bits, int32_t *o);

/* the law, in C, with spec.ilk's signature; bounded.py's port check runs it under ilk's checker against \law */
long ilk_number__ref(long bits, int32_t *o) {
  size_t n = law_number((uint64_t)bits, (u8 *)o);
  memset((u8 *)o + n, 0, 4);
  return (long)n;
}

static region O;
static long ncase;

static int one(uint64_t bits) {
  u8 want[64];
  size_t wn = law_number(bits, want);
  memset(want + wn, 0, 4);
  for (int where = REG_HI; where <= REG_LO; where++) {
    u8 *o = region_place(&O, 64, where);
    uint64_t a[2] = {bits, (uintptr_t)o};
    long ret;
    const char *e = fb_call((void *)ilk_number__aarch64, a, 2, 64, &ret);
    if (!e && ret != (long)wn) e = "return value";
    if (!e && memcmp(o, want, wn + 4)) e = "output";
    if (!e && !region_ok(&O)) e = "write outside the output";
    if (e) {
      fprintf(stderr, "FAIL %s: bits=0x%016llx %s got %.*s want %.*s\n", e, (unsigned long long)bits,
              where == REG_HI ? "hi" : "lo", (int)wn, (char *)o, (int)wn, (char *)want);
      return 1;
    }
  }
  ncase++;
  return 0;
}

static uint64_t bits_of(double x) {
  uint64_t b;
  memcpy(&b, &x, 8);
  return b;
}

int main(void) {
  fb_start();
  region_init(&O, 64);
  int rc = 0;
  long n0 = 0, part[6];
  for (uint64_t f = 0; f < (1u << 20) && !rc; f++) rc = one(f) || one(f | 1ull << 63);
  part[0] = ncase - n0, n0 = ncase;
  static const uint64_t fr[] = {0, 1, 2, 3, 4, (1ull << 51) - 1, 1ull << 51, (1ull << 51) + 1, (1ull << 52) - 5,
                                (1ull << 52) - 4, (1ull << 52) - 3, (1ull << 52) - 2, (1ull << 52) - 1};
  for (uint64_t E = 0; E < 2048 && !rc; E++)
    for (unsigned i = 0; i < sizeof fr / sizeof fr[0] && !rc; i++) rc = one(E << 52 | fr[i]) || one(1ull << 63 | E << 52 | fr[i]);
  part[1] = ncase - n0, n0 = ncase;
  for (uint64_t i = 0; i <= (1u << 20) && !rc; i++) rc = one(bits_of((double)i));
  for (int j = 20; j <= 53 && !rc; j++)
    for (int i = -1000; i <= 1000 && !rc; i++) rc = one(bits_of(ldexp(1.0, j) + i));
  part[2] = ncase - n0, n0 = ncase;
  for (int e = -330; e <= 310 && !rc; e++) {
    char s[32];
    snprintf(s, sizeof s, "1e%d", e);
    double x = strtod(s, NULL);
    double up = x, dn = x;
    rc = one(bits_of(x));
    for (int k = 0; k < 20 && !rc; k++) {
      up = nextafter(up, INFINITY);
      dn = nextafter(dn, -INFINITY);
      rc = one(bits_of(up)) || one(bits_of(dn));
    }
  }
  part[3] = ncase - n0, n0 = ncase;
  for (int e = -330; e <= 310 && !rc; e++)
    for (int m = 1; m <= 999 && !rc; m++) {
      if (m % 10 == 0) continue;            /* 1 to 3 significant digits, each once */
      char s[32];
      snprintf(s, sizeof s, "%de%d", m, e);
      rc = one(bits_of(strtod(s, NULL)));
    }
  part[4] = ncase - n0, n0 = ncase;
  fb_seed = 2026121101;
  for (long i = 0; i < 4000000 && !rc; i++) rc = one(fb_rand());
  part[5] = ncase - n0;
  if (!rc && !(region_clean(&O) && region_clean(&a64_stk))) {
    fprintf(stderr, "FAIL a write far outside the output or the stack window, in some case\n");
    rc = 1;
  }
  printf("%s cases=%ld A=%ld B=%ld C=%ld D=%ld E=%ld F=%ld seconds=%.1f\n", rc ? "FAIL" : "PASS", ncase, part[0], part[1],
         part[2], part[3], part[4], part[5], fb_seconds());
  return rc;
}
