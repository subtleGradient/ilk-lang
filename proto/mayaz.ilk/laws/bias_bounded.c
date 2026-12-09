/* bias_bounded: runs the real `bias/aarch64` cell on every input of a stated finite domain and checks, per run:
     1. output: every cell of bg and bl (rows, columns < Lq) equals the C port of `maskBias`, bit for bit;
     2. footprint: guard bytes around bg, bl, pos and seg are untouched; columns Lq..ld-1 of every row (padding
        columns, which the law does not define) keep their poison; bytes of the alternate stack above the entry
        stack pointer and below the documented 8*Lq scratch are untouched;
     3. return: SP is restored; x19..x29 and d8..d15 (loaded with sentinels before the call) are unchanged; x18 is
        unchanged. (x30 is the return address: a cell that changed it would not come back to this harness.)
   Built and driven by bias_bounded.py (one command: `python3 proto/mayaz.ilk/laws/bias_bounded.py`), which
   assembles ilk's own source of the cell (impl/aarch64/bias.s, as write_build includes it) into this program.
   AArch64 only (Mach-O on macOS, ELF on Linux).

     bias_bounded run            the whole domain below; exit 0 only if every case passes
     bias_bounded dump L Lq ld pos0..pos(L-1) seg0..seg(L-1)    the C port's two masks (hex words), for the
                                 port-vs-NumPy check in the driver
   Domain (the label `bounded` claims every input here and nothing beyond; the driver prints it too):
     Lq = 4; ld in {4, 5, 8}; L in {0..4}; seg in {-1,0,1,2}^L;
     L <= 3: pos in {0..130}^L (every value);
     L  = 4: pos in Q^4, Q = {0,1,2,3,31,32,33,62,63,64,65,66,67,96,127,128,129,130} (window edges, both sides). */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stddef.h>
#include <time.h>

extern void ilk_bias__aarch64(float *bg, float *bl, const int32_t *pos, const int32_t *seg, long L, long Lq, long ld);

#ifdef __APPLE__
#define SYM(x) "_" #x
#else
#define SYM(x) #x
#endif

struct call {
  uint64_t fn, args[7], alt_top, saved_sp, sent[11], dsent[8], out[11], dout[8], out_sp, x18_in, x18_out;
};
_Static_assert(offsetof(struct call, args) == 8 && offsetof(struct call, alt_top) == 64 &&
               offsetof(struct call, saved_sp) == 72 && offsetof(struct call, sent) == 80 &&
               offsetof(struct call, dsent) == 168 && offsetof(struct call, out) == 232 &&
               offsetof(struct call, dout) == 320 && offsetof(struct call, out_sp) == 384 &&
               offsetof(struct call, x18_in) == 392, "call layout");
struct call *g_c;
void tramp(struct call *c) __asm__(SYM(bias_tramp));

/* tramp: save the harness's own callee-saved state, load sentinels into x19..x29 and d8..d15, switch SP to the
   alternate stack, call fn(args), snapshot the registers and SP, switch back, restore, return. */
__asm__(
#ifdef __APPLE__
    ".text\n.p2align 4\n.globl _bias_tramp\n_bias_tramp:\n"
#else
    ".text\n.p2align 4\n.globl bias_tramp\n.type bias_tramp,%function\nbias_tramp:\n"
#endif
    "  sub sp, sp, #176\n"
    "  stp x29, x30, [sp, #0]\n  stp x19, x20, [sp, #16]\n  stp x21, x22, [sp, #32]\n  stp x23, x24, [sp, #48]\n"
    "  stp x25, x26, [sp, #64]\n  stp x27, x28, [sp, #80]\n"
    "  stp d8, d9, [sp, #96]\n  stp d10, d11, [sp, #112]\n  stp d12, d13, [sp, #128]\n  stp d14, d15, [sp, #144]\n"
    "  mov x10, sp\n  str x10, [x0, #72]\n"
    "  str x18, [x0, #392]\n"
    "  ldp x19, x20, [x0, #80]\n  ldp x21, x22, [x0, #96]\n  ldp x23, x24, [x0, #112]\n  ldp x25, x26, [x0, #128]\n"
    "  ldp x27, x28, [x0, #144]\n  ldr x29, [x0, #160]\n"
    "  ldp d8, d9, [x0, #168]\n  ldp d10, d11, [x0, #184]\n  ldp d12, d13, [x0, #200]\n  ldp d14, d15, [x0, #216]\n"
    "  ldr x10, [x0, #0]\n  ldr x11, [x0, #64]\n"
    "  ldp x1, x2, [x0, #16]\n  ldp x3, x4, [x0, #32]\n  ldp x5, x6, [x0, #48]\n  ldr x0, [x0, #8]\n"
    "  mov sp, x11\n"
    "  blr x10\n"
#ifdef __APPLE__
    "  adrp x9, _g_c@GOTPAGE\n  ldr x9, [x9, _g_c@GOTPAGEOFF]\n  ldr x9, [x9]\n"
#else
    "  adrp x9, g_c\n  ldr x9, [x9, :lo12:g_c]\n"
#endif
    "  stp x19, x20, [x9, #232]\n  stp x21, x22, [x9, #248]\n  stp x23, x24, [x9, #264]\n  stp x25, x26, [x9, #280]\n"
    "  stp x27, x28, [x9, #296]\n  str x29, [x9, #312]\n"
    "  stp d8, d9, [x9, #320]\n  stp d10, d11, [x9, #336]\n  stp d12, d13, [x9, #352]\n  stp d14, d15, [x9, #368]\n"
    "  mov x10, sp\n  str x10, [x9, #384]\n  str x18, [x9, #400]\n"
    "  ldr x10, [x9, #72]\n  mov sp, x10\n"
    "  ldp x29, x30, [sp, #0]\n  ldp x19, x20, [sp, #16]\n  ldp x21, x22, [sp, #32]\n  ldp x23, x24, [sp, #48]\n"
    "  ldp x25, x26, [sp, #64]\n  ldp x27, x28, [sp, #80]\n"
    "  ldp d8, d9, [sp, #96]\n  ldp d10, d11, [sp, #112]\n  ldp d12, d13, [sp, #128]\n  ldp d14, d15, [sp, #144]\n"
    "  add sp, sp, #176\n  ret\n");

/* ---------------------------------------------------------------------------------------------- the C port */
#define WIN 64
static int sees(const int32_t *s, int m, int j) {
  return m == j || (s[m] >= 0 && s[j] >= 0 && (s[m] == 0 || s[j] == 0 || s[m] == s[j]));
}
/* maskBias of bias.ilk.lean for one token set: ps/ss are the padded arrays (pos 0 / seg -1 beyond L). */
static uint32_t mask_word(const int32_t *ps, const int32_t *ss, int isLocal, int m, int j) {
  int ok = sees(ss, m, j);
  if (isLocal) {
    int64_t d = (int64_t)ps[m] - (int64_t)ps[j];
    ok = ok && ((d < 0 ? -d : d) <= WIN || m == j);
  }
  return ok ? 0x00000000u : 0xFF800000u;
}

/* ---------------------------------------------------------------------------------------------- the arena */
#define GUARD 64
#define MAXW 8 * 8                 /* floats per mask: Lq * ld <= 64 */
#define POISON 0x5Au
#define STK 1024
#define STKHI 64
enum { GA = 0xA5, GB = 0x3C };
static struct {
  unsigned char gpre_bg[GUARD], bg[MAXW * 4], gpost_bg[GUARD];
  unsigned char gpre_bl[GUARD], bl[MAXW * 4], gpost_bl[GUARD];
  unsigned char gpre_pos[GUARD], pos[64], gpost_pos[GUARD];
  unsigned char gpre_seg[GUARD], seg[64], gpost_seg[GUARD];
  _Alignas(16) unsigned char stack[STK + STKHI];     /* [0, STK) below the entry SP; [STK, STK+STKHI) above it */
} A;
static unsigned char gpat;           /* guard pattern for this case: alternates, so a stray read that matters shows */

static void fill(unsigned char *p, size_t n, unsigned char v) { memset(p, v, n); }
static int guard_ok(const unsigned char *p, unsigned char v) {
  for (int i = 0; i < GUARD; i++) if (p[i] != v) return 0;
  return 1;
}

static const char *const NAMES[] = {"bg", "bl", "pos", "seg"};
static long ncase, nfail;
static void fail(const char *what, int L, int Lq, int ld, const int32_t *pos, const int32_t *seg, int a, int b) {
  nfail++;
  fprintf(stderr, "FAIL %s at (%d,%d): Lq=%d ld=%d L=%d pos=[", what, a, b, Lq, ld, L);
  for (int i = 0; i < L; i++) fprintf(stderr, "%s%d", i ? "," : "", pos[i]);
  fprintf(stderr, "] seg=[");
  for (int i = 0; i < L; i++) fprintf(stderr, "%s%d", i ? "," : "", seg[i]);
  fprintf(stderr, "]\n");
}

static int one_case(int L, int Lq, int ld, const int32_t *pos, const int32_t *seg) {
  ncase++;
  gpat = (ncase & 1) ? GA : GB;
  fill(A.gpre_bg, GUARD, gpat); fill(A.gpost_bg, GUARD, gpat); fill(A.gpre_bl, GUARD, gpat); fill(A.gpost_bl, GUARD, gpat);
  fill(A.gpre_pos, GUARD, gpat); fill(A.gpost_pos, GUARD, gpat); fill(A.gpre_seg, GUARD, gpat); fill(A.gpost_seg, GUARD, gpat);
  size_t nb = (size_t)Lq * ld * 4;
  fill(A.bg, MAXW * 4, POISON); fill(A.bl, MAXW * 4, POISON);
  memcpy(A.pos, pos, (size_t)L * 4); memcpy(A.seg, seg, (size_t)L * 4);
  fill(A.stack, sizeof A.stack, 0xCC);
  /* guards sit directly against the region of exactly Lq*ld floats (and 4*L bytes): move the region to abut its
     post-guard by passing a pointer into the fixed buffer and giving the post-guard the bytes just after. */
  float *bg = (float *)A.bg, *bl = (float *)A.bl;
  fill(A.bg + nb, MAXW * 4 - nb, gpat); fill(A.bl + nb, MAXW * 4 - nb, gpat);   /* bytes past the matrix: guard too */
  fill(A.pos + 4 * L, 64 - 4 * L, gpat); fill(A.seg + 4 * L, 64 - 4 * L, gpat);

  struct call c;
  memset(&c, 0, sizeof c);
  g_c = &c;
  c.fn = (uint64_t)(uintptr_t)ilk_bias__aarch64;
  c.args[0] = (uint64_t)(uintptr_t)bg; c.args[1] = (uint64_t)(uintptr_t)bl;
  c.args[2] = (uint64_t)(uintptr_t)A.pos; c.args[3] = (uint64_t)(uintptr_t)A.seg;
  c.args[4] = L; c.args[5] = Lq; c.args[6] = ld;
  c.alt_top = (uint64_t)(uintptr_t)(A.stack + STK);
  for (int i = 0; i < 11; i++) c.sent[i] = 0x1111000000000000ull * (i + 1) + 0x0123456789ull + i;
  for (int i = 0; i < 8; i++) c.dsent[i] = 0x7FF0DEAD00000000ull + 0x10001ull * (i + 1);
  tramp(&c);

  int bad = 0;
  int32_t ps[64], ss[64];
  for (int i = 0; i < Lq; i++) { ps[i] = i < L ? pos[i] : 0; ss[i] = i < L ? seg[i] : -1; }
  for (int m = 0; m < Lq && !bad; m++)
    for (int j = 0; j < Lq; j++) {
      uint32_t eg = mask_word(ps, ss, 0, m, j), el = mask_word(ps, ss, 1, m, j), gg, gl;
      memcpy(&gg, A.bg + 4 * (m * ld + j), 4); memcpy(&gl, A.bl + 4 * (m * ld + j), 4);
      if (gg != eg) { fail("bg value", L, Lq, ld, pos, seg, m, j); bad = 1; break; }
      if (gl != el) { fail("bl value", L, Lq, ld, pos, seg, m, j); bad = 1; break; }
    }
  for (int m = 0; m < Lq && !bad; m++)
    for (int j = Lq; j < ld; j++)
      for (int k = 0; k < 4; k++)
        if (A.bg[4 * (m * ld + j) + k] != POISON || A.bl[4 * (m * ld + j) + k] != POISON) {
          fail("padding column written", L, Lq, ld, pos, seg, m, j); bad = 1; break;
        }
  const unsigned char *gs[8] = {A.gpre_bg, A.gpost_bg, A.gpre_bl, A.gpost_bl, A.gpre_pos, A.gpost_pos, A.gpre_seg, A.gpost_seg};
  for (int g = 0; g < 8; g++) if (!bad && !guard_ok(gs[g], gpat)) { fail(NAMES[g / 2], L, Lq, ld, pos, seg, g, 0); fprintf(stderr, "  ^ guard %d\n", g); bad = 1; }
  for (size_t i = nb; i < MAXW * 4 && !bad; i++) if (A.bg[i] != gpat || A.bl[i] != gpat) { fail("past-end of mask", L, Lq, ld, pos, seg, (int)i, 0); bad = 1; }
  for (int i = 4 * L; i < 64 && !bad; i++) if (A.pos[i] != gpat || A.seg[i] != gpat) { fail("past-end of input", L, Lq, ld, pos, seg, i, 0); bad = 1; }
  if (!bad) {                         /* inputs unchanged */
    if (memcmp(A.pos, pos, (size_t)L * 4) || memcmp(A.seg, seg, (size_t)L * 4)) { fail("input modified", L, Lq, ld, pos, seg, 0, 0); bad = 1; }
  }
  size_t scratch = (size_t)Lq * 8;     /* 8*Lq bytes just below the entry SP */
  for (size_t i = 0; i < STK - scratch && !bad; i++) if (A.stack[i] != 0xCC) { fail("stack below scratch", L, Lq, ld, pos, seg, (int)i, 0); bad = 1; }
  for (size_t i = STK; i < STK + STKHI && !bad; i++) if (A.stack[i] != 0xCC) { fail("stack above entry SP", L, Lq, ld, pos, seg, (int)i, 0); bad = 1; }
  if (!bad && c.out_sp != c.alt_top) { fail("SP not restored", L, Lq, ld, pos, seg, 0, 0); bad = 1; }
  for (int i = 0; i < 11 && !bad; i++) if (c.out[i] != c.sent[i]) { fail("callee-saved x19-x29 changed", L, Lq, ld, pos, seg, 19 + i, 0); bad = 1; }
  for (int i = 0; i < 8 && !bad; i++) if (c.dout[i] != c.dsent[i]) { fail("callee-saved d8-d15 changed", L, Lq, ld, pos, seg, 8 + i, 0); bad = 1; }
  if (!bad && c.x18_in != c.x18_out) { fail("x18 changed", L, Lq, ld, pos, seg, 0, 0); bad = 1; }
  return bad;
}

/* ---------------------------------------------------------------------------------------------- the domain */
static const int QV[] = {0, 1, 2, 3, 31, 32, 33, 62, 63, 64, 65, 66, 67, 96, 127, 128, 129, 130};

/* every seg in {lo..hi}^L, every pos in vals^L (vals = 0..nv-1 if NULL), for each ld */
static int sweep(int Lq, const int *lds, int nld, int L, int slo, int shi, const int *vals, int nv) {
  int32_t pos[8], seg[8];
  long total = 1, stot = 1;
  for (int i = 0; i < L; i++) { total *= nv; stot *= (shi - slo + 1); }
  for (long s = 0; s < stot; s++) {
    long t = s;
    for (int i = 0; i < L; i++) { seg[i] = slo + (int)(t % (shi - slo + 1)); t /= (shi - slo + 1); }
    for (long p = 0; p < total; p++) {
      long u = p;
      for (int i = 0; i < L; i++) { int k = (int)(u % nv); u /= nv; pos[i] = vals ? vals[k] : k; }
      for (int d = 0; d < nld; d++)
        if (one_case(L, Lq, lds[d], pos, seg) && nfail >= 5) return 1;
    }
  }
  return 0;
}

static int run(void) {
  const int lds4[] = {4, 5, 8};
  for (int L = 0; L <= 3; L++) if (sweep(4, lds4, 3, L, -1, 2, NULL, 131)) return 1;
  if (sweep(4, lds4, 3, 4, -1, 2, QV, (int)(sizeof QV / sizeof *QV))) return 1;
  return nfail != 0;
}

int main(int argc, char **argv) {
  if (argc >= 2 && !strcmp(argv[1], "dump")) {       /* dump L Lq ld pos... seg... */
    int L = atoi(argv[2]), Lq = atoi(argv[3]);
    int32_t pos[512] = {0}, seg[512] = {0}, ps[512], ss[512];
    for (int i = 0; i < L; i++) { pos[i] = atoi(argv[5 + i]); seg[i] = atoi(argv[5 + L + i]); }
    for (int i = 0; i < Lq; i++) { ps[i] = i < L ? pos[i] : 0; ss[i] = i < L ? seg[i] : -1; }
    for (int loc = 0; loc < 2; loc++, puts(""))
      for (int m = 0; m < Lq; m++) for (int j = 0; j < Lq; j++) printf("%08x ", mask_word(ps, ss, loc, m, j));
    return 0;
  }
  struct timespec t0, t1;
  clock_gettime(CLOCK_MONOTONIC, &t0);
  int rc = run();
  clock_gettime(CLOCK_MONOTONIC, &t1);
  printf("%s cases=%ld failures=%ld seconds=%.1f\n", rc ? "FAIL" : "PASS", ncase, nfail,
         (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec));
  return rc;
}
