/* _flight_bounded: what flight's bounded harnesses share (test code). a64_call.h calls a cell the hostile way but does
   not keep its return value, and flight's cells return the bytes they wrote. So each call goes through fb_thunk: it
   saves x29 and x30 in 16 bytes below the entry SP (counted in the scratch each harness allows), calls the cell, keeps
   x0 in fb_ret and returns. It touches no other register a caller relies on (x9 and x16 are scratch in AAPCS64).
   Also: splitmix64 for the seeded parts of the domains, and the result line bounded.py reads. */
#ifndef FLIGHT_BOUNDED_H
#define FLIGHT_BOUNDED_H
#include "a64_call.h"
#include "_flight_law.h"
#include <time.h>

uint64_t fb_target __asm__(A64_SYM(fb_target)) __attribute__((used, visibility("hidden")));
uint64_t fb_ret __asm__(A64_SYM(fb_ret)) __attribute__((used, visibility("hidden")));
void fb_thunk(void) __asm__(A64_SYM(fb_thunk));
__asm__(".text\n.p2align 4\n.globl " A64_SYM(fb_thunk) "\n" A64_SYM(fb_thunk) ":\n"
        "  stp x29, x30, [sp, #-16]!\n" A64_ADDR("x16", fb_target) "  ldr x16, [x16]\n  blr x16\n"
        A64_ADDR("x9", fb_ret) "  str x0, [x9]\n  ldp x29, x30, [sp], #16\n  ret\n");

/* the cell on these arguments, the hostile way; *ret gets its x0 */
static const char *fb_call(void *cell, const uint64_t *args, int nargs, size_t scratch, long *ret) {
  fb_target = (uint64_t)(uintptr_t)cell;
  fb_ret = 0xDEADDEADDEADDEADull;
  const char *e = abi_call((void *)fb_thunk, args, nargs, scratch + 16);
  *ret = (long)fb_ret;
  return e;
}

static uint64_t fb_seed;
static uint64_t fb_rand(void) {
  uint64_t z = (fb_seed += 0x9E3779B97F4A7C15ull);
  z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull;
  z = (z ^ (z >> 27)) * 0x94D049BB133111EBull;
  return z ^ (z >> 31);
}

static struct timespec fb_t0;
static void fb_start(void) { a64_init(); clock_gettime(CLOCK_MONOTONIC, &fb_t0); }
static double fb_seconds(void) {
  struct timespec t1;
  clock_gettime(CLOCK_MONOTONIC, &t1);
  return (t1.tv_sec - fb_t0.tv_sec) + 1e-9 * (t1.tv_nsec - fb_t0.tv_nsec);
}
#endif
