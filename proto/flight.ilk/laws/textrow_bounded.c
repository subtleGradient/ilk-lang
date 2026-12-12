/* textrow_bounded: the real `textrow/aarch64` cell on every input of a stated finite domain (test code). Built by
   ref/bounded_remote.py (gold), run on renegade. Every case runs twice: the string flush against an unmapped page
   above it, then below it. Per run: x0 equals law_textrow's answer (_flight_law.h); SP, x18, x19..x29, d8..d15 as
   they were; nothing written beside the string; no stack byte written below the 32 bytes of scratch the cell states.
   Domain (bounded_remote.py states it in the record):
     A  every length 1000..1100 and 3000..3100 of six fillings: all 'a'; all 80 (continuation bytes: 0 units); 4-byte
        F0 9F 98 80 repeated (2 units each); 3-byte E2 82 AC repeated; 2-byte C3 A9 repeated; and mostly 'a' with
        ED A0 80 at its middle
     B  for lengths 1024, 1025, 3071, 3072: ED followed by A0, BF, 9F and C0 at every position (the last two are no
        lone surrogate)
     C  the 4-byte filling cut to every length 2040..2060 with one 'a' at every position 0..15 (units around 1024)
     D  20 000 strings from splitmix64 (seed 2026121103): lengths 1000..3200; uniform bytes, or one of the fillings
        above with 1 in 64 bytes uniform                                                                      */
#include "_flight_bounded.h"

extern long ilk_textrow__aarch64(const int32_t *s, long n);

long ilk_textrow__ref(const int32_t *s, long n) { return law_textrow((const u8 *)s, (size_t)n); }

static region S;
static long ncase;

static int one(const u8 *str, size_t n) {
  long want = law_textrow(str, n);
  for (int where = REG_HI; where <= REG_LO; where++) {
    u8 *s = region_place(&S, n, where);
    memcpy(s, str, n);
    uint64_t a[2] = {(uintptr_t)s, n};
    long ret;
    const char *e = fb_call((void *)ilk_textrow__aarch64, a, 2, 32, &ret);
    if (!e && ret != want) e = "answer";
    if (!e && memcmp(s, str, n)) e = "the string changed";
    if (!e && !region_ok(&S)) e = "write beside the string";
    if (e) {
      fprintf(stderr, "FAIL %s: n=%zu %s got %ld want %ld\n", e, n, where == REG_HI ? "hi" : "lo", ret, want);
      return 1;
    }
  }
  ncase++;
  return 0;
}

static void fill(u8 *b, size_t n, int kind) {
  static const u8 f4[4] = {0xF0, 0x9F, 0x98, 0x80}, f3[3] = {0xE2, 0x82, 0xAC}, f2[2] = {0xC3, 0xA9};
  for (size_t i = 0; i < n; i++)
    b[i] = kind == 0 ? 'a' : kind == 1 ? 0x80 : kind == 2 ? f4[i % 4] : kind == 3 ? f3[i % 3] : kind == 4 ? f2[i % 2] : 'a';
  if (kind == 5 && n >= 3) { b[n / 2] = 0xED; b[n / 2 + 1] = 0xA0; b[n / 2 + 2] = 0x80; }
}

int main(void) {
  fb_start();
  region_init(&S, 4096);
  static u8 b[4096];
  int rc = 0;
  long n0 = 0, part[4];
  for (int kind = 0; kind < 6 && !rc; kind++)
    for (size_t n = 1000; n <= 3100 && !rc; n = (n == 1100 ? 3000 : n + 1)) { fill(b, n, kind); rc = one(b, n); }
  part[0] = ncase - n0, n0 = ncase;
  static const size_t L[4] = {1024, 1025, 3071, 3072};
  static const u8 X[4] = {0xA0, 0xBF, 0x9F, 0xC0};
  for (int li = 0; li < 4 && !rc; li++)
    for (int xi = 0; xi < 4 && !rc; xi++)
      for (size_t pos = 0; pos < L[li] && !rc; pos++) {
        fill(b, L[li], 0);
        b[pos] = 0xED;
        if (pos + 1 < L[li]) b[pos + 1] = X[xi];
        rc = one(b, L[li]);
      }
  part[1] = ncase - n0, n0 = ncase;
  for (size_t n = 2040; n <= 2060 && !rc; n++)
    for (size_t pos = 0; pos < 16 && !rc; pos++) { fill(b, n, 2); b[pos] = 'a'; rc = one(b, n); }
  part[2] = ncase - n0, n0 = ncase;
  fb_seed = 2026121103;
  for (long k = 0; k < 20000 && !rc; k++) {
    size_t n = 1000 + fb_rand() % 2201;
    int kind = (int)(fb_rand() % 7);
    if (kind == 6) for (size_t i = 0; i < n; i++) b[i] = (u8)fb_rand();
    else {
      fill(b, n, kind);
      for (size_t i = 0; i < n; i++) if ((fb_rand() & 63) == 0) b[i] = (u8)fb_rand();
    }
    rc = one(b, n);
  }
  part[3] = ncase - n0;
  if (!rc && !(region_clean(&S) && region_clean(&a64_stk))) {
    fprintf(stderr, "FAIL a write far outside the string or the stack window, in some case\n");
    rc = 1;
  }
  printf("%s cases=%ld A=%ld B=%ld C=%ld D=%ld seconds=%.1f\n", rc ? "FAIL" : "PASS", ncase, part[0], part[1], part[2],
         part[3], fb_seconds());
  return rc;
}
