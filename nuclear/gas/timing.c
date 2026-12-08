/* Called only by replay.py. Link against the just-checked library. Full and
   split measurements run in different processes; neither calls the gas column. */
#define _POSIX_C_SOURCE 200809L
#include "ilk.h"
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

double hatom_setup(double *, long, long);
void hatom_solve(int32_t *, const double *, long, double, long);

static int64_t now(void)
{
    struct timespec t;
    if (clock_gettime(CLOCK_MONOTONIC, &t)) exit(1);
    return t.tv_sec * INT64_C(1000000000) + t.tv_nsec;
}

int main(int argc, char **argv)
{
    if (argc != 6) return 2;
    long n = atol(argv[1]), rq = atol(argv[2]), steps = atol(argv[3]);
    int split = atoi(argv[4]), repeats = atoi(argv[5]);
    if (n < 2 || n > 64000 || steps != 50 || repeats < 1) return 2;
    for (int j = 0; j < repeats; ++j) {
        int32_t words[3];
        int64_t start = now(), middle = start;
        if (split) {
            double d[n];
            double b2 = hatom_setup(d, n, rq);
            middle = now();
            hatom_solve(words, d, n, b2, steps);
        } else {
            ilk_h_fd__c99(words, n, rq, steps);
        }
        int64_t end = now();
        printf("%" PRId32 " %" PRId32 " %" PRId32 " %" PRId64 " %" PRId64 "\n",
               words[0], words[1], words[2], middle-start, end-middle);
        fflush(stdout);
    }
    return 0;
}
