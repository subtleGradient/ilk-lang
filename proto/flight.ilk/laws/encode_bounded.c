/* encode_bounded: the real `encode/aarch64` cell (with number, quote and textrow embedded in it) on every input of a
   stated finite domain (test code). Built by ref/bounded_remote.py (gold), run on renegade. Every case runs twice:
   arena and output flush against unmapped pages above them, then below them. Per run:
     well-formed arena (law_valid)   x0 = the length of law_encode's bytes, which the output holds, then a zero word
     any other input                 x0 is -1, -2 or a length within the capacity; no crash; the footprint below
     footprint                       nothing read outside the arena, nothing written outside out[0 .. cap), the arena
                                     unchanged, SP, x18, x19..x29, d8..d15 as they were, no stack byte written below
                                     the 672 bytes of scratch (608 of encode's frame, 64 of number's)
   cap is bound(arena) + 64 (the stated room) for a sane header, else 4096.
   Domain (bounded_remote.py states it in the record):
     A  every sequence of 1 to 4 node records over 31 records, as an arena (954 304, valid or not): null, false, true,
        undefined; numbers 0, -0, 1, -1.5, 0.1, 1e21, NaN, 5e-324; strings "", "a", "$", "$a", "\"\n", a lone
        surrogate ED A0 80, "é"; arrays and objects of 0, 1, 2; keys "a", "b", "0", "1", "$k", ""
     B  text rows: s, [s], [s, s], {"k": s}, [s, "x"], [[s], {"a": s}] for 12 strings s around 1024 units (1023, 1024,
        1025 x 'x'; '$' + 1023 'x'; 512 and 1024 x 'é'; 256, 511 and 512 x U+1F600; 1023 'x' + a lone surrogate;
        3072 x 'é'; 2050 bytes of '\n')
     C  100 000 well-formed trees from splitmix64 (seed 2026121104): depth up to 5, up to 6 children, every scalar kind,
        strings of every UTF-8 length and lone surrogates, index and named keys in JavaScript's order
     D  arrays nested 60..70 deep around a null (65 and deeper is refused)
     E  the first 300 trees of C, each with every byte changed in turn to 00, FF, b^01 and b^80
     F  the first 5 000 trees of C with cap = bound + 63: each is refused with -2                              */
#include "_flight_bounded.h"
#include <math.h>

extern long ilk_encode__aarch64(const int32_t *a, long len, int32_t *o, long cap);

long ilk_encode__ref(const int32_t *a, long len, int32_t *o, long cap) {
  const u8 *b = (const u8 *)a;
  if (!law_valid(b, (size_t)len)) return -1;
  if (law_bound(b) + 64 > (size_t)cap) return -2;
  size_t w = law_encode(b, (size_t)len, (u8 *)o);
  memset((u8 *)o + w, 0, 4);
  return (long)w;
}

#define OCAP (8u << 20)
static region A, O;
static long ncase, nvalid;
static u8 *want;

static size_t sane_cap(const u8 *a, size_t len) {
  if (len < 16) return 4096;
  uint64_t n = law_u32(a, 4), h = law_u32(a, 8);
  if (16 + 16 * n + h != len) return 4096;
  size_t c = law_bound(a) + 64;
  return c < OCAP ? c : 4096;
}

/* cap 0: the stated room; otherwise this capacity, and the answer must be -2 */
static int run(const u8 *ar, size_t len, size_t capx) {
  int valid = law_valid(ar, len);
  size_t cap = capx ? capx : sane_cap(ar, len), wn = 0;
  if (valid && !capx) { wn = law_encode(ar, len, want); memset(want + wn, 0, 4); }
  for (int where = REG_HI; where <= REG_LO; where++) {
    u8 *a = region_place(&A, len, where);
    memcpy(a, ar, len);
    u8 *o = region_place(&O, cap, where);
    uint64_t args[4] = {(uintptr_t)a, len, (uintptr_t)o, cap};
    long ret;
    const char *e = fb_call((void *)ilk_encode__aarch64, args, 4, 672, &ret);
    if (!e && capx && ret != -2) e = "not refused for room";
    if (!e && !capx && valid && ret != (long)wn) e = "return value";
    if (!e && !capx && valid && memcmp(o, want, wn + 4)) e = "output";
    if (!e && !valid && !(ret == -1 || ret == -2 || (ret >= 0 && (size_t)ret < cap))) e = "answer on a bad arena";
    if (!e && memcmp(a, ar, len)) e = "the arena changed";
    if (!e && !region_ok(&O)) e = "write outside the output";
    if (!e && !region_ok(&A)) e = "write beside the arena";
    if (e) {
      fprintf(stderr, "FAIL %s: len=%zu valid=%d cap=%zu %s ret=%ld want %zu; arena", e, len, valid, cap,
              where == REG_HI ? "hi" : "lo", ret, wn);
      for (size_t i = 0; i < len && i < 96; i++) fprintf(stderr, " %02x", ar[i]);
      fprintf(stderr, "\n");
      return 1;
    }
  }
  ncase++;
  nvalid += valid;
  return 0;
}

/* ------------------------------------------------------------------------------------------- building arenas */
typedef struct { u8 *nodes; size_t nn; u8 *heap; size_t hn; } builder;
static u8 bn[16 << 20], bh[16 << 20], arena[32 << 20];

static void b_reset(builder *B) { B->nodes = bn; B->heap = bh; B->nn = 0; B->hn = 0; }
static void put32(u8 *p, uint32_t v) { for (int i = 0; i < 4; i++) p[i] = (u8)(v >> 8 * i); }
static void b_node(builder *B, int tag, uint32_t a, uint64_t b) {
  u8 *p = B->nodes + 16 * B->nn++;
  memset(p, 0, 16);
  p[0] = (u8)tag;
  put32(p + 4, a);
  put32(p + 8, (uint32_t)b);
  put32(p + 12, (uint32_t)(b >> 32));
}
static void b_str(builder *B, int tag, const u8 *s, size_t n) {
  memcpy(B->heap + B->hn, s, n);
  b_node(B, tag, (uint32_t)n, B->hn);
  B->hn += n;
}
static size_t b_done(builder *B) {
  memset(arena, 0, 16);
  put32(arena, 0x31544c46u);
  put32(arena + 4, (uint32_t)B->nn);
  put32(arena + 8, (uint32_t)B->hn);
  memcpy(arena + 16, B->nodes, 16 * B->nn);
  memcpy(arena + 16 + 16 * B->nn, B->heap, B->hn);
  return 16 + 16 * B->nn + B->hn;
}
static uint64_t dbits(double x) { uint64_t b; memcpy(&b, &x, 8); return b; }

/* A: the 31 records; strings point into one shared heap */
static const char *ASTR[7] = {"", "a", "$", "$a", "\"\n", "\xed\xa0\x80", "\xc3\xa9"};
static const char *AKEY[6] = {"a", "b", "0", "1", "$k", ""};
static u8 arec[31][16], aheap[64];
static size_t aheapn;
static void a_records(void) {
  builder B;
  b_reset(&B);
  int t[4] = {0, 1, 2, 7};
  for (int i = 0; i < 4; i++) b_node(&B, t[i], 0, 0);
  double nums[8] = {0.0, -0.0, 1.0, -1.5, 0.1, 1e21, NAN, 5e-324};
  for (int i = 0; i < 8; i++) b_node(&B, 3, 0, dbits(nums[i]));
  for (int i = 0; i < 7; i++) b_str(&B, 4, (const u8 *)ASTR[i], strlen(ASTR[i]));
  for (int i = 0; i < 3; i++) b_node(&B, 5, i, 0);
  for (int i = 0; i < 3; i++) b_node(&B, 6, i, 0);
  for (int i = 0; i < 6; i++) b_str(&B, 8, (const u8 *)AKEY[i], strlen(AKEY[i]));
  memcpy(arec, B.nodes, 31 * 16);
  memcpy(aheap, B.heap, B.hn);
  aheapn = B.hn;
}
static size_t a_arena(const int *seq, int k) {
  memset(arena, 0, 16);
  put32(arena, 0x31544c46u);
  put32(arena + 4, (uint32_t)k);
  put32(arena + 8, (uint32_t)aheapn);
  for (int i = 0; i < k; i++) memcpy(arena + 16 + 16 * i, arec[seq[i]], 16);
  memcpy(arena + 16 + 16 * k, aheap, aheapn);
  return 16 + 16 * (size_t)k + aheapn;
}

/* C: random well-formed trees */
static size_t utf8(u8 *o, uint32_t c) {
  if (c < 0x80) { o[0] = (u8)c; return 1; }
  if (c < 0x800) { o[0] = (u8)(0xC0 | c >> 6); o[1] = (u8)(0x80 | (c & 63)); return 2; }
  if (c < 0x10000) { o[0] = (u8)(0xE0 | c >> 12); o[1] = (u8)(0x80 | (c >> 6 & 63)); o[2] = (u8)(0x80 | (c & 63)); return 3; }
  o[0] = (u8)(0xF0 | c >> 18); o[1] = (u8)(0x80 | (c >> 12 & 63)); o[2] = (u8)(0x80 | (c >> 6 & 63)); o[3] = (u8)(0x80 | (c & 63));
  return 4;
}
static uint32_t rcp(void) {
  uint64_t r = fb_rand(), k = r % 12;
  r >>= 8;
  if (k < 5) return 0x20 + r % 95;
  if (k == 5) { static const uint32_t s[] = {0, 8, 9, 10, 12, 13, 31, 0x22, 0x24, 0x5C, 0x7F, 0x2028, 0xFEFF, 0xFFFD}; return s[r % 14]; }
  if (k == 6) return r % 0x20;
  if (k == 7) return 0x80 + r % 0x780;
  if (k == 8) return 0x800 + r % 0xD000;
  if (k == 9) return 0xD800 + r % 0x800;          /* a surrogate, written as a lone one below */
  if (k == 10) return 0xE000 + r % 0x2000;
  return 0x10000 + r % 0x100000;
}
static size_t rstr(u8 *o, int allow_long) {
  uint64_t r = fb_rand();
  size_t w = 0, n;
  if (allow_long && r % 40 == 0) {
    n = 1020 + (r >> 8) % 10;
    uint32_t c = ((r >> 16) & 1) ? 'x' : 0xE9;
    if ((r >> 17) % 3 == 0) c = 0x1F600, n /= 2;
    if ((r >> 20) % 5 == 0) o[w++] = '$';
    for (size_t i = 0; i < n; i++) w += utf8(o + w, c);
    if ((r >> 24) % 4 == 0) w += utf8(o + w, 0xDC00);
    return w;
  }
  static const size_t lens[] = {0, 1, 2, 3, 5, 8, 15, 16, 17, 40};
  n = lens[(r >> 8) % 10];
  if ((r >> 12) % 6 == 0) o[w++] = '$';
  int prev_high = 0;
  for (size_t i = 0; i < n; i++) {
    uint32_t c = rcp();
    if (prev_high && c >= 0xDC00 && c <= 0xDFFF) c = 'z';
    prev_high = c >= 0xD800 && c <= 0xDBFF;
    w += utf8(o + w, c);
  }
  return w;
}
static void rtree(builder *B, int depth) {
  uint64_t r = fb_rand(), k = r % (depth < 5 ? 14 : 10);
  r >>= 8;
  u8 s[8192];
  if (k == 0) b_node(B, 0, 0, 0);
  else if (k == 1) b_node(B, r & 1 ? 2 : 1, 0, 0);
  else if (k == 2) b_node(B, 7, 0, 0);
  else if (k <= 5) {
    uint64_t bits;
    switch (r % 5) {
      case 0: bits = fb_rand(); break;
      case 1: bits = dbits((double)((int64_t)(fb_rand() % 2000001) - 1000000)); break;
      case 2: bits = dbits((double)(fb_rand() % 100000) / 100.0); break;
      case 3: bits = fb_rand() >> 12; break;   /* a subnormal */
      default: { static const double sp[] = {0.0, -0.0, 1e21, 1e-7, 1e-6, 9007199254740992.0, 1.7976931348623157e308};
                 bits = (fb_rand() & 1) ? 0x7FF8000000000001ull : dbits(sp[fb_rand() % 7]); }
    }
    b_node(B, 3, 0, bits);
  } else if (k <= 9) b_str(B, 4, s, rstr(s, 1));
  else if (k <= 11) {
    uint32_t n = (uint32_t)(fb_rand() % 7);
    b_node(B, 5, n, 0);
    for (uint32_t i = 0; i < n; i++) rtree(B, depth + 1);
  } else {
    uint32_t n = (uint32_t)(fb_rand() % 7), nidx = (uint32_t)(fb_rand() % (n + 1)) / 2;
    b_node(B, 6, n, 0);
    uint32_t ix = (uint32_t)(fb_rand() % 3);
    for (uint32_t i = 0; i < n; i++) {
      size_t w;
      if (i < nidx) { ix += 1 + (uint32_t)(fb_rand() % 1000); w = (size_t)sprintf((char *)s, "%u", ix); }
      else if (fb_rand() % 9 == 0) w = (size_t)sprintf((char *)s, "__proto__%.0u", i - nidx);
      else { s[0] = 'k'; w = 1 + rstr(s + 1, 0); w += (size_t)sprintf((char *)s + w, "#%u", i); }
      b_str(B, 8, s, w);
      rtree(B, depth + 1);
    }
  }
}

int main(void) {
  fb_start();
  want = malloc(OCAP);
  region_init(&A, 32 << 20);
  region_init(&O, OCAP);
  int rc = 0;
  long n0 = 0, part[6], v0 = 0, vpart[6];
  /* A */
  a_records();
  int seq[4];
  for (int k = 1; k <= 4 && !rc; k++) {
    long total = 1;
    for (int i = 0; i < k; i++) total *= 31;
    for (long x = 0; x < total && !rc; x++) {
      long y = x;
      for (int i = k - 1; i >= 0; i--) { seq[i] = (int)(y % 31); y /= 31; }
      rc = run(arena, a_arena(seq, k), 0);
    }
  }
  part[0] = ncase - n0, n0 = ncase, vpart[0] = nvalid - v0, v0 = nvalid;
  /* B */
  static u8 s[16384];
  for (int si = 0; si < 12 && !rc; si++) {
    size_t w = 0;
    switch (si) {
      case 0: case 1: case 2: for (int i = 0; i < 1023 + si; i++) s[w++] = 'x'; break;
      case 3: s[w++] = '$'; for (int i = 0; i < 1023; i++) s[w++] = 'x'; break;
      case 4: case 5: for (int i = 0; i < (si == 4 ? 512 : 1024); i++) w += utf8(s + w, 0xE9); break;
      case 6: case 7: case 8: for (int i = 0; i < (si == 6 ? 256 : si == 7 ? 511 : 512); i++) w += utf8(s + w, 0x1F600); break;
      case 9: for (int i = 0; i < 1023; i++) s[w++] = 'x'; w += utf8(s + w, 0xD800); break;
      case 10: for (int i = 0; i < 3072; i++) w += utf8(s + w, 0xE9); break;
      default: for (int i = 0; i < 2050; i++) s[w++] = '\n';
    }
    for (int shape = 0; shape < 6 && !rc; shape++) {
      builder B;
      b_reset(&B);
      switch (shape) {
        case 0: b_str(&B, 4, s, w); break;
        case 1: b_node(&B, 5, 1, 0); b_str(&B, 4, s, w); break;
        case 2: b_node(&B, 5, 2, 0); b_str(&B, 4, s, w); b_str(&B, 4, s, w); break;
        case 3: b_node(&B, 6, 1, 0); b_str(&B, 8, (const u8 *)"k", 1); b_str(&B, 4, s, w); break;
        case 4: b_node(&B, 5, 2, 0); b_str(&B, 4, s, w); b_str(&B, 4, (const u8 *)"x", 1); break;
        default: b_node(&B, 5, 2, 0); b_node(&B, 5, 1, 0); b_str(&B, 4, s, w); b_node(&B, 6, 1, 0);
                 b_str(&B, 8, (const u8 *)"a", 1); b_str(&B, 4, s, w);
      }
      rc = run(arena, b_done(&B), 0);
    }
  }
  part[1] = ncase - n0, n0 = ncase, vpart[1] = nvalid - v0, v0 = nvalid;
  /* C, keeping the first 5 000 for E and F */
  static u8 *keep[5000];
  static size_t keepn[5000];
  fb_seed = 2026121104;
  for (long t = 0; t < 100000 && !rc; t++) {
    builder B;
    b_reset(&B);
    rtree(&B, 0);
    size_t len = b_done(&B);
    if (!law_valid(arena, len)) { fprintf(stderr, "FAIL the generator made a bad arena (tree %ld)\n", t); rc = 1; break; }
    if (t < 5000) { keep[t] = malloc(len); memcpy(keep[t], arena, len); keepn[t] = len; }
    rc = run(arena, len, 0);
  }
  part[2] = ncase - n0, n0 = ncase, vpart[2] = nvalid - v0, v0 = nvalid;
  /* D */
  for (int d = 60; d <= 70 && !rc; d++) {
    builder B;
    b_reset(&B);
    for (int i = 0; i < d; i++) b_node(&B, 5, 1, 0);
    b_node(&B, 0, 0, 0);
    rc = run(arena, b_done(&B), 0);
  }
  part[3] = ncase - n0, n0 = ncase, vpart[3] = nvalid - v0, v0 = nvalid;
  /* E */
  for (int t = 0; t < 300 && !rc; t++)
    for (size_t i = 0; i < keepn[t] && !rc; i++)
      for (int m = 0; m < 4 && !rc; m++) {
        memcpy(arena, keep[t], keepn[t]);
        u8 b = arena[i];
        arena[i] = m == 0 ? 0x00 : m == 1 ? 0xFF : m == 2 ? (u8)(b ^ 1) : (u8)(b ^ 0x80);
        if (arena[i] == b) continue;
        rc = run(arena, keepn[t], 0);
      }
  part[4] = ncase - n0, n0 = ncase, vpart[4] = nvalid - v0, v0 = nvalid;
  /* F */
  for (int t = 0; t < 5000 && !rc; t++) rc = run(keep[t], keepn[t], law_bound(keep[t]) + 63);
  part[5] = ncase - n0, vpart[5] = nvalid - v0;
  if (!rc && !(region_clean(&O) && region_clean(&A) && region_clean(&a64_stk))) {
    fprintf(stderr, "FAIL a write far outside the arrays or the stack window, in some case\n");
    rc = 1;
  }
  printf("%s cases=%ld valid=%ld A=%ld A_valid=%ld B=%ld C=%ld D=%ld D_valid=%ld E=%ld E_valid=%ld F=%ld seconds=%.1f\n",
         rc ? "FAIL" : "PASS", ncase, nvalid, part[0], vpart[0], part[1], part[2], part[3], vpart[3], part[4], vpart[4],
         part[5], fb_seconds());
  return rc;
}
