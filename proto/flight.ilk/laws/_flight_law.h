/* _flight_law: flight's laws in C, for the bounded harnesses (test code; flight's encoder is listings only).
   Written from the Lean laws (_flight.ilk.lean, number/string/encode.ilk.lean) and the README, independently of the
   cells and of ref/flight_ref.py. Each harness's port check runs its ilk_<col>__ref under ilk's own checker against
   spec.ilk's \law (the Python reference), so the three implementations meet there.

   Numbers: the fewest digits come from the C library's correctly rounded printf("%.*e"): for p = 1, 2, ... the
   nearest p-digit decimal to x, and if it does not read back as x, the p-digit decimal on x's other side (the only
   other one that can: the decimals that round to x are a run around x). The first p with one that reads back is the
   fewest digits; the nearest wins, and printf breaks an exact tie to the even digit (ECMA-262 Number::toString
   NOTE 2). Strings are total over any bytes, byte for byte as the README's "The AArch64 encoder" says the cells
   treat bytes that are not WTF-8; on WTF-8 they are the law's quote. */
#ifndef FLIGHT_LAW_H
#define FLIGHT_LAW_H
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned char u8;

/* ---------------------------------------------------------------------------------------------------- numbers */
static __attribute__((unused)) size_t law_put(u8 *o, const char *s) {
  size_t n = strlen(s);
  memcpy(o, s, n);
  return n;
}

/* the p-digit string d (no point) one unit higher or lower in its last place: 1, or 2 when going up carried out of
   the first digit (d is then 1 and zeros, one decade up), or 0 when going down left a leading zero (that decimal has
   fewer digits, and a shorter p was already tried) */
static __attribute__((unused)) int law_step(char *d, int p, int up) {
  for (int i = p - 1; i >= 0; i--) {
    if (up) {
      if (d[i] != '9') { d[i]++; return 1; }
      d[i] = '0';
    } else {
      if (d[i] != '0') { d[i]--; return !(i == 0 && d[0] == '0'); }
      d[i] = '9';
    }
  }
  d[0] = '1';
  return 2;
}

/* digits d[0..k) without trailing zeros and n: |x| = 0.d * 10^n */
static __attribute__((unused)) void law_shortest(double ax, char *d, int *k, int *n) {
  char buf[64], cand[64];
  for (int p = 1; p <= 17; p++) {
    snprintf(buf, sizeof buf, "%.*e", p - 1, ax);
    char *e = strchr(buf, 'e');
    int ex = atoi(e + 1), m = 0;
    char dig[32];
    for (char *c = buf; c < e; c++) if (*c != '.') dig[m++] = *c;
    double back = strtod(buf, NULL);
    int ok = back == ax;
    if (!ok) {
      memcpy(cand, dig, m);
      int st = law_step(cand, m, back < ax);
      if (st == 2) ex++;
      if (st) {
        char s2[64];
        snprintf(s2, sizeof s2, "%c.%.*se%d", cand[0], m - 1, cand + 1, ex);
        if (m == 1) snprintf(s2, sizeof s2, "%ce%d", cand[0], ex);
        if (strtod(s2, NULL) == ax) { memcpy(dig, cand, m); ok = 1; }
        else if (st == 2) ex--;
      }
    }
    if (ok) {
      while (m > 1 && dig[m - 1] == '0') m--;
      memcpy(d, dig, m);
      *k = m;
      *n = ex + 1;
      return;
    }
  }
  abort();
}

/* numberText: the bytes React writes for these bits; returns the length */
static __attribute__((unused)) size_t law_number(uint64_t bits, u8 *o) {
  int E = (int)(bits >> 52 & 0x7ff), neg = (int)(bits >> 63);
  uint64_t F = bits & ((1ull << 52) - 1);
  if (E == 0x7ff) return law_put(o, F ? "\"$NaN\"" : neg ? "\"$-Infinity\"" : "\"$Infinity\"");
  if ((bits << 1) == 0) return law_put(o, neg ? "\"$-0\"" : "0");
  double x;
  memcpy(&x, &bits, 8);
  char d[32];
  int k, n;
  law_shortest(neg ? -x : x, d, &k, &n);
  size_t w = 0;
  if (neg) o[w++] = '-';
  if (k <= n && n <= 21) {
    memcpy(o + w, d, k); w += k;
    for (int i = 0; i < n - k; i++) o[w++] = '0';
  } else if (0 < n && n <= 21) {
    memcpy(o + w, d, n); w += n;
    o[w++] = '.';
    memcpy(o + w, d + n, k - n); w += k - n;
  } else if (-6 < n && n <= 0) {
    o[w++] = '0'; o[w++] = '.';
    for (int i = 0; i < -n; i++) o[w++] = '0';
    memcpy(o + w, d, k); w += k;
  } else {
    o[w++] = d[0];
    if (k > 1) { o[w++] = '.'; memcpy(o + w, d + 1, k - 1); w += k - 1; }
    w += (size_t)sprintf((char *)o + w, "e%c%d", n - 1 >= 0 ? '+' : '-', abs(n - 1));
  }
  return w;
}

/* ---------------------------------------------------------------------------------------------------- strings */
static const char LAW_HEX[] = "0123456789abcdef";

/* quote: '"', one more '$' if dollar, the bytes with JSON's escapes, '"'. Returns the length. */
static __attribute__((unused)) size_t law_quote(const u8 *s, size_t n, int dollar, u8 *o) {
  size_t w = 0, i = 0;
  o[w++] = '"';
  if (dollar) o[w++] = '$';
  while (i < n) {
    u8 c = s[i];
    if (c == '"' || c == '\\') { o[w++] = '\\'; o[w++] = c; i++; }
    else if (c < 0x20) {
      const char *sh = c == 8 ? "b" : c == 9 ? "t" : c == 10 ? "n" : c == 12 ? "f" : c == 13 ? "r" : NULL;
      o[w++] = '\\';
      if (sh) o[w++] = (u8)sh[0];
      else { o[w++] = 'u'; o[w++] = '0'; o[w++] = '0'; o[w++] = LAW_HEX[c >> 4]; o[w++] = LAW_HEX[c & 15]; }
      i++;
    } else if (c == 0xED && i + 3 > n) { o[w++] = c; i++; }            /* not WTF-8: copied alone */
    else if (c == 0xED && s[i + 1] >= 0xA0) {                         /* a lone surrogate: \udxxx */
      unsigned cp = 0xD000u | (unsigned)(s[i + 1] & 0x3F) << 6 | (unsigned)(s[i + 2] & 0x3F);
      o[w++] = '\\'; o[w++] = 'u';
      for (int sh = 12; sh >= 0; sh -= 4) o[w++] = LAW_HEX[cp >> sh & 15];
      i += 3;
    } else if (c == 0xED) { memcpy(o + w, s + i, 3); w += 3; i += 3; }  /* U+D000..D7FF */
    else o[w++] = s[i++];
  }
  o[w++] = '"';
  return w;
}

static __attribute__((unused)) int law_textrow(const u8 *s, size_t n) {
  if (n < 1024) return 0;
  size_t units = 0;
  for (size_t i = 0; i < n; i++) {
    if (s[i] == 0xED && i + 1 < n && s[i + 1] >= 0xA0 && s[i + 1] <= 0xBF) return 0;
    units += ((s[i] & 0xC0) != 0x80) + (s[i] >= 0xF0);
  }
  return n >= 3072 || units >= 1024;
}

/* ---------------------------------------------------------------------------------------------------- arenas */
static __attribute__((unused)) uint32_t law_u32(const u8 *a, size_t i) { return (uint32_t)a[i] | (uint32_t)a[i + 1] << 8 | (uint32_t)a[i + 2] << 16 | (uint32_t)a[i + 3] << 24; }
static __attribute__((unused)) uint64_t law_u64(const u8 *a, size_t i) { return law_u32(a, i) | (uint64_t)law_u32(a, i + 4) << 32; }

typedef struct { const u8 *a; size_t len, n, h, heap, pos; } law_arena;

static __attribute__((unused)) int law_wtf8(const u8 *b, size_t n) {
  size_t i = 0;
  int prev_high = 0;
  while (i < n) {
    u8 c = b[i];
    size_t ln;
    uint32_t lo, cp;
    if (c < 0x80) { ln = 1; lo = 0; cp = c; }
    else if (c >= 0xC2 && c <= 0xDF) { ln = 2; lo = 0x80; cp = c & 0x1F; }
    else if (c >= 0xE0 && c <= 0xEF) { ln = 3; lo = 0x800; cp = c & 0x0F; }
    else if (c >= 0xF0 && c <= 0xF4) { ln = 4; lo = 0x10000; cp = c & 0x07; }
    else return 0;
    if (i + ln > n) return 0;
    for (size_t j = 1; j < ln; j++) {
      if ((b[i + j] & 0xC0) != 0x80) return 0;
      cp = cp << 6 | (b[i + j] & 0x3F);
    }
    if (ln > 1 && (cp < lo || cp > 0x10FFFF)) return 0;
    if (cp >= 0xDC00 && cp <= 0xDFFF && prev_high) return 0;
    prev_high = cp >= 0xD800 && cp <= 0xDBFF;
    i += ln;
  }
  return 1;
}

/* a canonical array index below 2^32 - 1: its value, else -1 */
static __attribute__((unused)) int64_t law_index(const u8 *k, size_t n) {
  if (n == 0 || n > 10 || (n > 1 && k[0] == '0')) return -1;
  uint64_t v = 0;
  for (size_t i = 0; i < n; i++) {
    if (k[i] < '0' || k[i] > '9') return -1;
    v = v * 10 + (k[i] - '0');
  }
  return v < 4294967295ull ? (int64_t)v : -1;
}

static const u8 *law_node(const law_arena *A, size_t i) { return A->a + 16 + 16 * i; }

static __attribute__((unused)) int law_string_ok(const law_arena *A, const u8 *nd) {
  uint32_t ln = law_u32(nd, 4);
  uint64_t off = law_u64(nd, 8);
  if (off >= (1ull << 32) || off + ln > A->h) return 0;
  return law_wtf8(A->a + A->heap + off, ln);
}

/* one value in pre-order at A->pos, depth containers above it */
static __attribute__((unused)) int law_value(law_arena *A, int depth) {
  if (A->pos >= A->n) return 0;
  const u8 *nd = law_node(A, A->pos++);
  int tag = nd[0];
  uint32_t a = law_u32(nd, 4);
  uint64_t b = law_u64(nd, 8);
  if (nd[1] || nd[2] || nd[3]) return 0;
  if (tag == 0 || tag == 1 || tag == 2 || tag == 7) return a == 0 && b == 0;
  if (tag == 3) return a == 0;
  if (tag == 4) return law_string_ok(A, nd);
  if (tag != 5 && tag != 6) return 0;
  if (b != 0 || depth >= 64) return 0;
  const u8 *keys[64];
  size_t kn[64], nk = 0;
  int64_t last_index = -1;
  int names = 0;
  for (uint32_t i = 0; i < a; i++) {
    if (tag == 6) {
      if (A->pos >= A->n) return 0;
      const u8 *kd = law_node(A, A->pos++);
      if (kd[0] != 8 || kd[1] || kd[2] || kd[3] || !law_string_ok(A, kd)) return 0;
      const u8 *k = A->a + A->heap + law_u64(kd, 8);
      size_t ln = law_u32(kd, 4);
      int64_t ix = law_index(k, ln);
      if (ix >= 0) {                                   /* JavaScript's own order: indices first, ascending */
        if (names || ix <= last_index) return 0;
        last_index = ix;
      } else names = 1;
      for (size_t j = 0; j < nk && j < 64; j++)
        if (kn[j] == ln && !memcmp(keys[j], k, ln)) return 0;
      if (nk < 64) { keys[nk] = k; kn[nk] = ln; nk++; }
    }
    if (!law_value(A, depth + 1)) return 0;
  }
  return 1;
}

/* WellFormed (laws/_flight.ilk.lean). Objects with more than 64 members: only their first 64 keys are checked for
   repeats here (the harnesses' domains stay below that). */
static __attribute__((unused)) int law_valid(const u8 *a, size_t len) {
  if (len < 16 || law_u32(a, 0) != 0x31544c46u || law_u32(a, 12) != 0) return 0;
  law_arena A = {a, len, law_u32(a, 4), law_u32(a, 8), 0, 0};
  if (A.n == 0 || A.n >= (1u << 31) || A.h >= (1u << 31) || len != 16 + 16 * A.n + A.h) return 0;
  A.heap = 16 + 16 * A.n;
  return law_value(&A, 0) && A.pos == A.n;
}

static __attribute__((unused)) size_t law_bound(const u8 *a) {
  size_t n = law_u32(a, 4), b = 3;
  for (size_t i = 0; i < n; i++) {
    const u8 *nd = a + 16 + 16 * i;
    b += (nd[0] == 4 || nd[0] == 8) ? 6 * (size_t)law_u32(nd, 4) + 32 : 32;
  }
  return b;
}

static __attribute__((unused)) size_t law_hex(u8 *o, uint64_t v) {
  char t[17];
  int n = 0;
  do { t[n++] = LAW_HEX[v & 15]; v >>= 4; } while (v);
  for (int i = 0; i < n; i++) o[i] = (u8)t[n - 1 - i];
  return (size_t)n;
}

static __attribute__((unused)) size_t law_model(law_arena *A, u8 *o, uint64_t *tid) {
  const u8 *nd = law_node(A, A->pos++);
  int tag = nd[0];
  uint32_t a = law_u32(nd, 4);
  uint64_t b = law_u64(nd, 8);
  size_t w = 0;
  switch (tag) {
    case 0: return law_put(o, "null");
    case 1: return law_put(o, "false");
    case 2: return law_put(o, "true");
    case 7: return law_put(o, "\"$undefined\"");
    case 3: return law_number(b, o);
    case 4: {
      const u8 *s = A->a + A->heap + b;
      if (law_textrow(s, a)) {
        ++*tid;
        o[w++] = '"'; o[w++] = '$';
        w += law_hex(o + w, *tid);
        o[w++] = '"';
        return w;
      }
      return law_quote(s, a, a > 0 && s[0] == '$', o);
    }
    default:
      o[w++] = tag == 5 ? '[' : '{';
      for (uint32_t i = 0; i < a; i++) {
        if (i) o[w++] = ',';
        if (tag == 6) {
          const u8 *kd = law_node(A, A->pos++);
          w += law_quote(A->a + A->heap + law_u64(kd, 8), law_u32(kd, 4), 0, o + w);
          o[w++] = ':';
        }
        w += law_model(A, o + w, tid);
      }
      o[w++] = tag == 5 ? ']' : '}';
      return w;
  }
}

/* encode: the text rows, then row 0. For a well-formed arena only. */
static __attribute__((unused)) size_t law_encode(const u8 *a, size_t len, u8 *o) {
  law_arena A = {a, len, law_u32(a, 4), law_u32(a, 8), 16 + 16 * (size_t)law_u32(a, 4), 0};
  size_t w = 0;
  uint64_t tid = 0;
  for (size_t i = 0; i < A.n; i++) {
    const u8 *nd = law_node(&A, i);
    if (nd[0] != 4) continue;
    const u8 *s = a + A.heap + law_u64(nd, 8);
    uint32_t ln = law_u32(nd, 4);
    if (!law_textrow(s, ln)) continue;
    w += law_hex(o + w, ++tid);
    o[w++] = ':'; o[w++] = 'T';
    w += law_hex(o + w, ln);
    o[w++] = ',';
    memcpy(o + w, s, ln);
    w += ln;
  }
  o[w++] = '0'; o[w++] = ':';
  tid = 0;
  w += law_model(&A, o + w, &tid);
  o[w++] = '\n';
  return w;
}
#endif
