/* a64_call: call an AArch64 cell the way a hostile caller would, and see everything it did. For `bounded` runs
   (ilk/labels.toml): a harness NAME_bounded.c includes this once, describes its domain and compares with its
   reference; ilk/bounded/bounded.py builds it with the cell. Mach-O on macOS, ELF on Linux.

   region   one array of the cell, between two unmapped pages. REG_HI places the array against the upper one, REG_LO
            against the lower one. So any access past that end faults at once, even a read whose value is thrown away.
            Every mapped byte outside the array holds POISON. region_ok checks the 256 bytes beside the array after
            each call; region_clean checks the whole region (run it at the end).
   abi_call fn(args[0..7]) on a stack of its own, between unmapped pages too, with sentinels in x19..x29 and d8..d15.
            Returns NULL, or what the cell broke: SP, x18, x19..x29, d8..d15, or stack bytes above the entry SP or
            more than `scratch` bytes below it. (x30 is the return address: a cell that broke it doesn't come back.)
   A fault prints FAULT and exits 3. A cell that never returns is the runner's to time out. */
#ifndef ILK_A64_CALL_H
#define ILK_A64_CALL_H
#include <signal.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

#define POISON 0xA5
#define NEAR 256
enum { REG_HI, REG_LO };
typedef struct { unsigned char *base; size_t cap; unsigned char *p; size_t n; } region;

static void die_(const char *m) { perror(m); exit(2); }

/* cap is rounded up to whole pages */
static void region_init(region *r, size_t cap) {
  size_t pg = (size_t)sysconf(_SC_PAGESIZE);
  r->cap = (cap + pg) / pg * pg;
  unsigned char *m = mmap(NULL, r->cap + 2 * pg, PROT_NONE, MAP_PRIVATE | MAP_ANON, -1, 0);
  if (m == MAP_FAILED) die_("mmap");
  r->base = m + pg;
  if (mprotect(r->base, r->cap, PROT_READ | PROT_WRITE)) die_("mprotect");
  memset(r->base, POISON, r->cap);
  r->p = r->base; r->n = 0;
}
/* the array of n bytes at one end of the region; the previous array's bytes become POISON again */
static void *region_place(region *r, size_t n, int where) {
  if (n > r->cap) { fprintf(stderr, "region: %zu bytes asked, %zu there\n", n, r->cap); exit(2); }
  memset(r->p, POISON, r->n);
  r->p = where == REG_HI ? r->base + r->cap - n : r->base;
  r->n = n;
  return r->p;
}
static int poisoned(const unsigned char *a, const unsigned char *b) {
  for (; a < b; a++) if (*a != POISON) return 0;
  return 1;
}
static int region_ok(const region *r) {
  const unsigned char *lo = r->base, *hi = r->base + r->cap, *a = r->p, *b = r->p + r->n;
  return poisoned(a - lo > NEAR ? a - NEAR : lo, a) && poisoned(b, hi - b > NEAR ? b + NEAR : hi);
}
static int region_clean(const region *r) {
  return poisoned(r->base, r->p) && poisoned(r->p + r->n, r->base + r->cap);
}

struct a64_call {                  /* offsets are read by the trampoline below */
  uint64_t fn, args[8], alt_top, saved_sp, sent[11], dsent[8], out[11], dout[8], out_sp, x18_in, x18_out;
};
_Static_assert(offsetof(struct a64_call, alt_top) == 72 && offsetof(struct a64_call, saved_sp) == 80 &&
               offsetof(struct a64_call, sent) == 88 && offsetof(struct a64_call, dsent) == 176 &&
               offsetof(struct a64_call, out) == 240 && offsetof(struct a64_call, dout) == 328 &&
               offsetof(struct a64_call, out_sp) == 392 && offsetof(struct a64_call, x18_in) == 400 &&
               offsetof(struct a64_call, x18_out) == 408, "the trampoline's offsets");

/* Every callee-saved register holds a sentinel during the call, so the record is found again through a64_cur. */
#ifdef __APPLE__
#define A64_SYM(x) "_" #x
#define A64_ADDR(r, x) "  adrp " r ", _" #x "@PAGE\n  add " r ", " r ", _" #x "@PAGEOFF\n"
#else
#define A64_SYM(x) #x
#define A64_ADDR(r, x) "  adrp " r ", " #x "\n  add " r ", " r ", :lo12:" #x "\n"
#endif
void a64_tramp(struct a64_call *c) __asm__(A64_SYM(a64_tramp));
struct a64_call *a64_cur __asm__(A64_SYM(a64_cur)) __attribute__((used, visibility("hidden")));
__asm__(
    ".text\n.p2align 4\n.globl " A64_SYM(a64_tramp) "\n" A64_SYM(a64_tramp) ":\n"
    "  sub sp, sp, #160\n"
    "  stp x29, x30, [sp]\n  stp x19, x20, [sp, #16]\n  stp x21, x22, [sp, #32]\n  stp x23, x24, [sp, #48]\n"
    "  stp x25, x26, [sp, #64]\n  stp x27, x28, [sp, #80]\n"
    "  stp d8, d9, [sp, #96]\n  stp d10, d11, [sp, #112]\n  stp d12, d13, [sp, #128]\n  stp d14, d15, [sp, #144]\n"
    A64_ADDR("x9", a64_cur) "  str x0, [x9]\n"
    "  mov x10, sp\n  str x10, [x0, #80]\n  str x18, [x0, #400]\n"
    "  ldp x19, x20, [x0, #88]\n  ldp x21, x22, [x0, #104]\n  ldp x23, x24, [x0, #120]\n  ldp x25, x26, [x0, #136]\n"
    "  ldp x27, x28, [x0, #152]\n  ldr x29, [x0, #168]\n"
    "  ldp d8, d9, [x0, #176]\n  ldp d10, d11, [x0, #192]\n  ldp d12, d13, [x0, #208]\n  ldp d14, d15, [x0, #224]\n"
    "  ldr x10, [x0]\n  ldr x11, [x0, #72]\n"
    "  ldp x2, x3, [x0, #24]\n  ldp x4, x5, [x0, #40]\n  ldp x6, x7, [x0, #56]\n  ldp x0, x1, [x0, #8]\n"
    "  mov sp, x11\n  blr x10\n"
    A64_ADDR("x9", a64_cur) "  ldr x9, [x9]\n"
    "  stp x19, x20, [x9, #240]\n  stp x21, x22, [x9, #256]\n  stp x23, x24, [x9, #272]\n  stp x25, x26, [x9, #288]\n"
    "  stp x27, x28, [x9, #304]\n  str x29, [x9, #320]\n"
    "  stp d8, d9, [x9, #328]\n  stp d10, d11, [x9, #344]\n  stp d12, d13, [x9, #360]\n  stp d14, d15, [x9, #376]\n"
    "  mov x10, sp\n  str x10, [x9, #392]\n  str x18, [x9, #408]\n"
    "  ldr x10, [x9, #80]\n  mov sp, x10\n"
    "  ldp x29, x30, [sp]\n  ldp x19, x20, [sp, #16]\n  ldp x21, x22, [sp, #32]\n  ldp x23, x24, [sp, #48]\n"
    "  ldp x25, x26, [sp, #64]\n  ldp x27, x28, [sp, #80]\n"
    "  ldp d8, d9, [sp, #96]\n  ldp d10, d11, [sp, #112]\n  ldp d12, d13, [sp, #128]\n  ldp d14, d15, [sp, #144]\n"
    "  add sp, sp, #160\n  ret\n");

#define A64_STK 1024               /* stack bytes watched below the entry SP; 64 above it */
static region a64_stk;

static void a64_fault(int sig) {
  static const char m[] = "FAULT: the cell accessed an unmapped or protected address\n";
  (void)sig;
  (void)!write(2, m, sizeof m - 1);
  _exit(3);
}
static void a64_init(void) {
  static char alt[65536];          /* the fault may come with SP on the cell's own stack */
  stack_t ss = {.ss_sp = alt, .ss_size = sizeof alt};
  struct sigaction sa;
  memset(&sa, 0, sizeof sa);
  sa.sa_handler = a64_fault;
  sa.sa_flags = SA_ONSTACK;
  if (sigaltstack(&ss, NULL) || sigaction(SIGSEGV, &sa, NULL) || sigaction(SIGBUS, &sa, NULL) || sigaction(SIGILL, &sa, NULL))
    die_("signals");
  region_init(&a64_stk, 4 * A64_STK);
}

static const char *abi_call(void *fn, const uint64_t *args, int nargs, size_t scratch) {
  struct a64_call c;
  unsigned char *top = a64_stk.base + 2 * A64_STK;
  memset(&c, 0, sizeof c);
  c.fn = (uint64_t)(uintptr_t)fn;
  for (int i = 0; i < 8; i++) c.args[i] = i < nargs ? args[i] : 0xBAD0BAD0BAD0BAD0ull + i;
  c.alt_top = (uint64_t)(uintptr_t)top;
  for (int i = 0; i < 11; i++) c.sent[i] = 0x1111000000000000ull * (i + 1) + 0x0123456789ull + i;
  for (int i = 0; i < 8; i++) c.dsent[i] = 0x7FF0DEAD00000000ull + 0x10001ull * (i + 1);
  a64_tramp(&c);
  if (c.out_sp != c.alt_top) return "SP not restored";
  if (c.x18_in != c.x18_out) return "x18 changed";
  if (memcmp(c.out, c.sent, sizeof c.sent)) return "a callee-saved register of x19-x29 changed";
  if (memcmp(c.dout, c.dsent, sizeof c.dsent)) return "a callee-saved register of d8-d15 changed";
  if (!poisoned(top, top + 64)) return "stack above the entry SP written";
  if (!poisoned(top - A64_STK, top - scratch)) return "stack written below SP, outside the stated scratch";
  if (scratch) memset(top - scratch, POISON, scratch);
  return NULL;
}
#endif
