/* What one parallel call costs: the old pool (before/: threads started and joined per call) against common.ilk's
 * persistent one, on n items asking for n threads,
 * with the same items on one thread beside them. Best of 7 batches of 1000 calls. From the repository root:
 *
 *   cc -O2 -Iproto/common.ilk/impl/c99 -Inuclear/theory/results/ilk-shared-pool-work/before/m05core.ilk/impl/c99 \
 *      -o overhead nuclear/theory/results/ilk-shared-pool-work/overhead.c -pthread -lm && ./overhead
 */
#include <stdio.h>
#include <time.h>

#include "_par.h"
#include "_proj.h" /* the old m05_parallel */

static volatile double sink[256]; /* volatile: the work must happen */

static void item(void *ctx, long i, void *scratch) {
    (void)scratch;
    long work = *(long *)ctx;
    double x = (double)i;
    for (long k = 0; k < work; k++) x = x * 0.999999 + 1.0;
    sink[i] = x;
}

static double now(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return t.tv_sec + 1e-9 * t.tv_nsec;
}

int main(void) {
    long cpus = par_threads(0);
    long ns[3] = {2, 4, cpus}, works[3] = {0, 10000, 100000};
    printf("| threads | work per item (loop turns) | one thread, us | start per call, us | persistent, us |\n|---|---|---|---|---|\n");
    for (int a = 0; a < 3; a++)
        for (int b = 0; b < 3; b++) {
            long n = ns[a], work = works[b];
            double best[3] = {1e9, 1e9, 1e9};
            for (int rep = 0; rep < 7; rep++)
                for (int which = 0; which < 3; which++) {
                    const int calls = 1000;
                    double t = now();
                    for (int c = 0; c < calls; c++)
                        if (which == 0 ? par_run(1, n, 1, 0, item, &work)
                            : which == 1 ? m05_parallel(n, n, 1, 0, item, &work) : par_run(n, n, 1, 0, item, &work)) return 1;
                    double us = (now() - t) / calls * 1e6;
                    if (us < best[which]) best[which] = us;
                }
            printf("| %ld | %ld | %.1f | %.1f | %.1f |\n", n, work, best[0], best[1], best[2]);
        }
    return 0;
}
