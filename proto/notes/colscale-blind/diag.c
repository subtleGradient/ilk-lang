/* diag: every kind of damage a mutant does, with the arrays as large as the SIGNATURE allows (r has ld words, every row
   of y has ld), where the bounded run stops at the first and lets nothing past ceil16(L) be touched. Not evidence for the
   cell: it explains the catches. Shapes and words are drawn as part A of colscale_bounded.c draws them, hi and lo.
   One line per kind: the runs it happened in and the first one. A run that faults is counted as `fault` only. */
#define main bounded_main
#include "../../common.ilk/laws/colscale_bounded.c"
#undef main
#include <setjmp.h>

static sigjmp_buf back;
static void on_fault_back(int sig) { (void)sig; siglongjmp(back, 1); }

enum { FAULT, VALUE, REG, GAP, BESIDE, RMOD, KINDS };
static const char *kind[KINDS] = {"fault", "wrong value in y[:R,:L]", "calling convention", "column in [c16, ld) written",
                                  "write beside an array", "r modified"};
static long count[KINDS];
static char first[KINDS][160];
static void hit(int k, const char *what) {
  if (!count[k]++) snprintf(first[k], sizeof first[k], "R=%ld L=%ld ld=%ld %s%s%s", now.R, now.L, now.ld,
                            now.where == REG_HI ? "hi" : "lo", what ? ": " : "", what ? what : "");
}

int main(void) {
  static long runs;
  struct sigaction sa;
  a64_init();
  memset(&sa, 0, sizeof sa);
  sa.sa_handler = on_fault_back;
  sa.sa_flags = SA_ONSTACK;
  sigaction(SIGSEGV, &sa, NULL); sigaction(SIGBUS, &sa, NULL); sigaction(SIGILL, &sa, NULL);
  y0 = malloc(4 * 1024 * 1024); r0 = malloc(4096);
  region_init(&Y, 4 * 1024 * 1024); region_init(&X, 4096);
  pool_init();
  for (long R = 1; R <= 40; R++)
    for (long L = 1; L <= 130; L++)
      for (int j = 0; j < 20; j++) {
        long C = c16(L), ld = C + (j < 18 ? j : j + 14), n = R * ld;
        now.R = R; now.L = L; now.ld = ld;
        for (long i = 0; i < n; i++) y0[i] = mixed();
        for (long i = 0; i < ld; i++) r0[i] = mixed();
        for (int where = REG_HI; where <= REG_LO; where++) {
          now.where = where;
          u32 *y = region_place(&Y, 4 * n, where), *r = region_place(&X, 4 * ld, where);
          memcpy(y, y0, 4 * n); memcpy(r, r0, 4 * ld);
          runs++;
          if (sigsetjmp(back, 1)) {
            hit(FAULT, NULL);
            /* the abandoned call may have written anywhere mapped */
            memset(Y.base, POISON, Y.cap); memset(X.base, POISON, X.cap); memset(a64_stk.base, POISON, a64_stk.cap);
            continue;
          }
          const char *e = call(y, r);
          if (e) hit(REG, e);
          int bad = 0, gap = 0;
          for (long i = 0; i < R; i++) {
            bad |= !row_ok(y + i * ld, y0 + i * ld);
            gap |= memcmp(y + i * ld + C, y0 + i * ld + C, 4 * (ld - C)) != 0;
          }
          if (bad) hit(VALUE, NULL);
          if (gap) hit(GAP, NULL);
          if (memcmp(r, r0, 4 * ld)) hit(RMOD, NULL);
          if (!region_clean(&Y) || !region_clean(&X)) {
            hit(BESIDE, NULL);
            memset(Y.base, POISON, Y.cap); memset(X.base, POISON, X.cap);
          }
        }
      }
  for (int k = 0; k < KINDS; k++) if (count[k]) printf("  %s: %ld of %ld runs, first %s\n", kind[k], count[k], runs, first[k]);
  return 0;
}
