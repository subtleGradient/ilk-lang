/* parse_bounded: the real `parse/aarch64` cell on every input of a stated finite domain. Built and driven by
   parse_bounded.py (test code, not part of the server). Every case runs twice: each array flush against an unmapped page
   above it, then below it. Per run:
     output     st and v equal ilk_parse__ref's, word for word
     footprint  no byte beside st and v written (and no access past the unmapped page), b unchanged, no stack byte written
     return     SP, x18, x19..x29, d8..d15 as they were
   Domain (the label `bounded` claims every input here and nothing beyond; parse_bounded.py states it in the record).
   A state is (k, h, n), packed k | h << 8 | n << 16; K = {0..19, 128, 255}, H = {0..7, 128, 255},
   NS = {0, 1, 2, 3, R-3, R-2, R-1, R, R+1, 65535} with R = 16384:
     A  every state in K x H x NS, and every byte, as a read of 1 byte
     B  every state in {0..17} x {0..5} x {0, R-2, R-1}, and every pair of bytes, as a read of 2 bytes
     C  from the start state, every string of length 0..6 over the 13 bytes "GET/ HP1.\r\nx" and 0, read whole
     D  from the start state, "GET / HTTP/1.1\r\n" then every string of length 0..9 over "\r", "\n", "x", read in two pieces
        cut at every point (the first piece may be empty)
     E  from the start state, requests of R-3 .. R+3 bytes (the request line, a field line padded with 'a', CRLF CRLF),
        with and without the final CRLF CRLF, read in pieces of 4096 bytes as the server reads                          */
#include "a64_call.h"
#include <time.h>

#define R 16384
extern void ilk_parse__aarch64(int32_t *st, int32_t *v, const int32_t *b, long n);

static const unsigned char REQ[16] = "GET / HTTP/1.1\r\n";

/* the law, in C (Tick.step, Tick.verdict); parse_bounded.py runs it under `ilk`'s own checker against spec.ilk's \law */
void ilk_parse__ref(int32_t *st, int32_t *v, const int32_t *b, long n) {
  uint32_t w = (uint32_t)st[0], k = w & 0xff, h = (w >> 8) & 0xff, m = w >> 16;
  const unsigned char *p = (const unsigned char *)b;
  for (long i = 0; i < n; i++) {
    unsigned c = p[i];
    if (h == 4) { if (k == 16) h = 5; continue; }
    if (h == 5 || m >= R) continue;
    k = (k < 16 && REQ[k] == c) ? k + 1 : (k == 16 ? 16 : 17);
    h = c == 13 ? (h == 2 ? 3 : 1) : (c == 10 && h == 1) ? 2 : (c == 10 && h == 3) ? 4 : 0;
    m++;
  }
  st[0] = (int32_t)(k | h << 8 | m << 16);
  v[0] = h == 5 ? 3 : h == 4 ? (k == 16 ? 1 : 2) : m >= R ? 2 : 0;
}

static region S, V, B;
static long ncase;

static int fail(const char *what, uint32_t st, const unsigned char *b, long n, int where) {
  fprintf(stderr, "FAIL %s: st=%#x n=%ld %s b=[", what, st, n, where == REG_HI ? "hi" : "lo");
  for (long i = 0; i < n && i < 24; i++) fprintf(stderr, "%s%d", i ? "," : "", b[i]);
  fprintf(stderr, "%s]\n", n > 24 ? ",..." : "");
  return 1;
}

/* one read of n bytes from state *st; *st and *v become the cell's (checked equal to the law's) */
static int one(uint32_t *st, int32_t *vout, const unsigned char *b, long n) {
  int32_t ws = (int32_t)*st, wv = 0;
  ilk_parse__ref(&ws, &wv, (const int32_t *)b, n);
  for (int where = REG_HI; where <= REG_LO; where++) {
    int32_t *s = region_place(&S, 4, where), *v = region_place(&V, 4, where);
    unsigned char *bb = region_place(&B, n, where);
    s[0] = (int32_t)*st;
    memcpy(bb, b, n);
    uint64_t a[4] = {(uintptr_t)s, (uintptr_t)v, (uintptr_t)bb, (uint64_t)n};
    const char *e = abi_call((void *)ilk_parse__aarch64, a, 4, 0);
    if (!e && (s[0] != ws || v[0] != wv)) e = "output";
    if (!e && memcmp(bb, b, n)) e = "input modified";
    if (!e && !(region_ok(&S) && region_ok(&V) && region_ok(&B))) e = "write outside an array";
    if (e) return fail(e, *st, b, n, where);
  }
  *st = (uint32_t)ws;
  if (vout) *vout = wv;
  ncase++;
  return 0;
}

static unsigned char buf[R + 64];

int main(void) {
  struct timespec t0, t1;
  static const uint32_t K[] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 128, 255};
  static const uint32_t H[] = {0, 1, 2, 3, 4, 5, 6, 7, 128, 255};
  static const uint32_t NS[] = {0, 1, 2, 3, R - 3, R - 2, R - 1, R, R + 1, 65535};
  long na, nb, nc, nd;
  a64_init();
  region_init(&S, 4); region_init(&V, 4); region_init(&B, sizeof buf);
  clock_gettime(CLOCK_MONOTONIC, &t0);
  int rc = 0;
  /* A */
  for (unsigned i = 0; i < sizeof K / 4 && !rc; i++)
    for (unsigned j = 0; j < sizeof H / 4 && !rc; j++)
      for (unsigned l = 0; l < sizeof NS / 4 && !rc; l++)
        for (int c = 0; c < 256 && !rc; c++) {
          uint32_t st = K[i] | H[j] << 8 | NS[l] << 16;
          unsigned char b = (unsigned char)c;
          rc = one(&st, 0, &b, 1);
        }
  na = ncase;
  /* B */
  static const uint32_t NB[] = {0, R - 2, R - 1};
  for (uint32_t k = 0; k <= 17 && !rc; k++)
    for (uint32_t h = 0; h <= 5 && !rc; h++)
      for (unsigned l = 0; l < 3 && !rc; l++)
        for (int c = 0; c < 65536 && !rc; c++) {
          uint32_t st = k | h << 8 | NB[l] << 16;
          unsigned char b[2] = {(unsigned char)c, (unsigned char)(c >> 8)};
          rc = one(&st, 0, b, 2);
        }
  nb = ncase;
  /* C */
  static const unsigned char AL[13] = {'G', 'E', 'T', '/', ' ', 'H', 'P', '1', '.', '\r', '\n', 'x', 0};
  for (int len = 0; len <= 6 && !rc; len++) {
    long total = 1;
    for (int i = 0; i < len; i++) total *= 13;
    for (long u = 0; u < total && !rc; u++) {
      long x = u;
      for (int i = 0; i < len; i++) { buf[i] = AL[x % 13]; x /= 13; }
      uint32_t st = 0;
      rc = one(&st, 0, buf, len);
    }
  }
  nc = ncase;
  /* D */
  static const unsigned char AD[3] = {'\r', '\n', 'x'};
  memcpy(buf, REQ, 16);
  for (int len = 0; len <= 9 && !rc; len++) {
    long total = 1;
    for (int i = 0; i < len; i++) total *= 3;
    for (long u = 0; u < total && !rc; u++) {
      long x = u;
      for (int i = 0; i < len; i++) { buf[16 + i] = AD[x % 3]; x /= 3; }
      for (int cut = 0; cut <= 16 + len && !rc; cut++) {
        uint32_t st = 0;
        rc = one(&st, 0, buf, cut) || one(&st, 0, buf + cut, 16 + len - cut);
      }
    }
  }
  nd = ncase;
  /* E */
  for (long total = R - 3; total <= R + 3 && !rc; total++)
    for (int ended = 0; ended <= 1 && !rc; ended++) {
      memcpy(buf, REQ, 16);
      memcpy(buf + 16, "X: ", 3);
      long pad = total - 23;
      memset(buf + 19, 'a', pad);
      memcpy(buf + 19 + pad, ended ? "\r\n\r\n" : "aaaa", 4);
      uint32_t st = 0;
      int32_t v = -1;
      for (long off = 0; off < total && !rc; off += 4096)
        rc = one(&st, &v, buf + off, total - off < 4096 ? total - off : 4096);
    }
  if (!rc && !(region_clean(&S) && region_clean(&V) && region_clean(&B) && region_clean(&a64_stk))) {
    fprintf(stderr, "FAIL a write far outside an array or the stack window, in some case\n");
    rc = 1;
  }
  clock_gettime(CLOCK_MONOTONIC, &t1);
  printf("%s cases=%ld A=%ld B=%ld C=%ld D=%ld E=%ld seconds=%.1f\n", rc ? "FAIL" : "PASS", ncase, na, nb - na, nc - nb,
         nd - nc, ncase - nd, (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec));
  return rc;
}
