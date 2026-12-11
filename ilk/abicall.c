/* abicall: how `ilk check` calls a CPU cell on AArch64 (ilk.py: cell_call). Built by ilk into
   build/abicall-<hash>.so|.dylib and loaded with ctypes. The whole text of this file and of bounded/a64_call.h is in the
   version of every check that calls cells this way (`ilk checks`), so an edit to either voids them.

   ilk_abi_call(fn, args, nargs, &ret) calls fn(args[0..nargs-1]) through a64_call.h's trampoline, on a stack of its
   own (4 MiB, an unmapped page below it), with sentinels in x19..x29 and d8..d15 (the low halves of v8..v15), and
   returns NULL or what the cell broke: SP, x19..x29, d8..d15, FPCR, x18 (Darwin only: Linux lets a callee use x18),
   or the 64 bytes above its stack arguments. Arguments past the eighth go on the stack, 8 bytes each (AAPCS64 and
   Apple's ABI agree for long and pointers). The cell's x0 comes back in *ret: the trampoline never writes x0 after
   the call. Unlike a64_call.h's abi_call, there is no bound on stack use below SP (a c99 cell may call libm) and no
   signal handler: a fault ends the checker, as a direct ctypes call would. Not thread-safe (a64_cur is global). */
#if !defined(__aarch64__)
#error "abicall is for AArch64"
#endif
#include "a64_call.h"

#define ABI_STK (4u << 20)
#define ABI_ARGS 32
static unsigned char *abi_lo;            /* the mapped stack; an unmapped page below it */

static uint64_t fpcr_get(void) { uint64_t v; __asm__ volatile("mrs %0, fpcr" : "=r"(v)); return v; }
static void fpcr_set(uint64_t v) { __asm__ volatile("msr fpcr, %0" : : "r"(v)); }

const char *ilk_abi_call(void *fn, const uint64_t *args, int nargs, uint64_t *ret) {
  size_t pg = (size_t)sysconf(_SC_PAGESIZE);
  if (nargs < 0 || nargs > ABI_ARGS) return "abicall: too many arguments";
  if (!abi_lo) {
    unsigned char *m = mmap(NULL, ABI_STK + pg, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANON, -1, 0);
    if (m == MAP_FAILED || mprotect(m, pg, PROT_NONE)) return "abicall: no stack";
    abi_lo = m + pg;
  }
  int nstk = nargs > 8 ? nargs - 8 : 0;
  unsigned char *top = abi_lo + ABI_STK - 4096;          /* entry SP: 16-byte aligned; stack arguments above it */
  uint64_t *stk = (uint64_t *)top;
  for (int i = 0; i < nstk; i++) stk[i] = args[8 + i];
  unsigned char *above = top + 8 * ((nstk + 1) & ~1);
  memset(above, POISON, 64);
  struct a64_call c;
  memset(&c, 0, sizeof c);
  c.fn = (uint64_t)(uintptr_t)fn;
  for (int i = 0; i < 8; i++) c.args[i] = i < nargs ? args[i] : 0xBAD0BAD0BAD0BAD0ull + i;
  c.alt_top = (uint64_t)(uintptr_t)top;
  for (int i = 0; i < 11; i++) c.sent[i] = 0x1111000000000000ull * (i + 1) + 0x0123456789ull + i;
  for (int i = 0; i < 8; i++) c.dsent[i] = 0x7FF0DEAD00000000ull + 0x10001ull * (i + 1);
  uint64_t fpcr = fpcr_get();
  *ret = ((uint64_t(*)(struct a64_call *))(void (*)(void))a64_tramp)(&c);
  uint64_t fpcr_out = fpcr_get();
  if (fpcr_out != fpcr) fpcr_set(fpcr);
  if (c.out_sp != c.alt_top) return "SP not restored";
  if (memcmp(c.out, c.sent, sizeof c.sent)) return "a callee-saved register of x19-x29 changed";
  if (memcmp(c.dout, c.dsent, sizeof c.dsent)) return "a callee-saved register of d8-d15 (low half of v8-v15) changed";
  if (fpcr_out != fpcr) return "FPCR changed";
#ifdef __APPLE__
  if (c.x18_in != c.x18_out) return "x18 changed (reserved on Darwin)";
#endif
  if (!poisoned(above, above + 64)) return "stack written above the entry SP's arguments";
  return NULL;
}
