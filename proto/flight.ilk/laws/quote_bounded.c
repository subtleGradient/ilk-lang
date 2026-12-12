/* quote_bounded: the real `quote/aarch64` cell on every input of a stated finite domain (test code). Built by
   ref/bounded_remote.py (gold), run on renegade. Every case runs twice per dollar flag: string and output flush
   against unmapped pages above them, then below them (so a read before or after the string faults). Per run:
     output     the bytes up to the text's end and the zero word after it equal law_quote's (_flight_law.h)
     return     x0 = the text's length; SP, x18, x19..x29, d8..d15 as they were
     footprint  nothing written outside the output's 6n + 32 bytes of room, nothing read outside the n string bytes,
                no stack byte written
   Domain (bounded_remote.py states it in the record), each with dollar 0 and 1:
     A  every string of 0, 1 or 2 bytes (65 793)
     B  every string of 3 bytes over the 32 bytes that matter (32 768): 00 01 08 09 0A 0C 0D 1F 20 22 24 2F 5C 61 7F 80
        9F A0 BF C0 C2 DF E0 E2 ED EE EF F0 F4 F5 FE FF
     C  every byte value at every position of a run of 'a' of every length 1..48 (301 056)
     D  ED x y at every position of a run of 'a' of every length 14..40 (cut at the end), x in {80 9F A0 BF C0},
        y in {80 BF 22 0A}
     E  300 000 strings from splitmix64 (seed 2026121102): lengths 0..300; bytes uniform, or mostly 'a' with 1 in 8
        from the 32 above                                                                                      */
#include "_flight_bounded.h"

extern long ilk_quote__aarch64(const int32_t *s, long n, int32_t *o, long dollar);

long ilk_quote__ref(const int32_t *s, long n, int32_t *o, long dollar) {
  size_t w = law_quote((const u8 *)s, (size_t)n, dollar != 0, (u8 *)o);
  memset((u8 *)o + w, 0, 4);
  return (long)w;
}

static region S, O;
static long ncase;
static const u8 MATTER[32] = {0x00, 0x01, 0x08, 0x09, 0x0A, 0x0C, 0x0D, 0x1F, 0x20, 0x22, 0x24, 0x2F, 0x5C, 0x61, 0x7F, 0x80,
                              0x9F, 0xA0, 0xBF, 0xC0, 0xC2, 0xDF, 0xE0, 0xE2, 0xED, 0xEE, 0xEF, 0xF0, 0xF4, 0xF5, 0xFE, 0xFF};

static int one(const u8 *str, size_t n) {
  static u8 want[6 * 400 + 64];
  for (int dollar = 0; dollar <= 1; dollar++) {
    size_t wn = law_quote(str, n, dollar, want);
    memset(want + wn, 0, 4);
    for (int where = REG_HI; where <= REG_LO; where++) {
      u8 *s = region_place(&S, n, where);
      memcpy(s, str, n);
      u8 *o = region_place(&O, 6 * n + 32, where);
      uint64_t a[4] = {(uintptr_t)s, n, (uintptr_t)o, (uint64_t)dollar};
      long ret;
      const char *e = fb_call((void *)ilk_quote__aarch64, a, 4, 0, &ret);
      if (!e && ret != (long)wn) e = "return value";
      if (!e && memcmp(o, want, wn + 4)) e = "output";
      if (!e && memcmp(s, str, n)) e = "the string changed";
      if (!e && !region_ok(&O)) e = "write outside the output";
      if (!e && !region_ok(&S)) e = "write beside the string";
      if (e) {
        fprintf(stderr, "FAIL %s: n=%zu dollar=%d %s first bytes", e, n, dollar, where == REG_HI ? "hi" : "lo");
        for (size_t i = 0; i < n && i < 24; i++) fprintf(stderr, " %02x", str[i]);
        fprintf(stderr, "\n");
        return 1;
      }
    }
  }
  ncase++;
  return 0;
}

int main(void) {
  fb_start();
  region_init(&S, 4096);
  region_init(&O, 6 * 400 + 64);
  u8 b[400];
  int rc = 0;
  long n0 = 0, part[5];
  rc = one(b, 0);
  for (int x = 0; x < 256 && !rc; x++) { b[0] = (u8)x; rc = one(b, 1); }
  for (int x = 0; x < 65536 && !rc; x++) { b[0] = (u8)(x >> 8); b[1] = (u8)x; rc = one(b, 2); }
  part[0] = ncase - n0, n0 = ncase;
  for (int x = 0; x < 32 * 32 * 32 && !rc; x++) {
    b[0] = MATTER[x >> 10]; b[1] = MATTER[(x >> 5) & 31]; b[2] = MATTER[x & 31];
    rc = one(b, 3);
  }
  part[1] = ncase - n0, n0 = ncase;
  for (int len = 1; len <= 48 && !rc; len++)
    for (int pos = 0; pos < len && !rc; pos++)
      for (int x = 0; x < 256 && !rc; x++) {
        memset(b, 'a', len);
        b[pos] = (u8)x;
        rc = one(b, len);
      }
  part[2] = ncase - n0, n0 = ncase;
  static const u8 X[5] = {0x80, 0x9F, 0xA0, 0xBF, 0xC0}, Y[4] = {0x80, 0xBF, 0x22, 0x0A};
  for (int len = 14; len <= 40 && !rc; len++)
    for (int pos = 0; pos < len && !rc; pos++)
      for (int i = 0; i < 5 && !rc; i++)
        for (int j = 0; j < 4 && !rc; j++) {
          memset(b, 'a', len);
          b[pos] = 0xED;
          if (pos + 1 < len) b[pos + 1] = X[i];
          if (pos + 2 < len) b[pos + 2] = Y[j];
          rc = one(b, len);
        }
  part[3] = ncase - n0, n0 = ncase;
  fb_seed = 2026121102;
  for (long k = 0; k < 300000 && !rc; k++) {
    size_t len = fb_rand() % 301;
    int uniform = fb_rand() & 1;
    for (size_t i = 0; i < len; i++) {
      uint64_t r = fb_rand();
      b[i] = uniform ? (u8)r : (r & 7) ? 'a' : MATTER[(r >> 3) & 31];
    }
    rc = one(b, len);
  }
  part[4] = ncase - n0;
  if (!rc && !(region_clean(&O) && region_clean(&S) && region_clean(&a64_stk))) {
    fprintf(stderr, "FAIL a write far outside the arrays or the stack window, in some case\n");
    rc = 1;
  }
  printf("%s cases=%ld A=%ld B=%ld C=%ld D=%ld E=%ld seconds=%.1f\n", rc ? "FAIL" : "PASS", ncase, part[0], part[1], part[2],
         part[3], part[4], fb_seconds());
  return rc;
}
