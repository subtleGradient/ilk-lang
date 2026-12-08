#include "_fd.h"

void ilk_h_fd__c99(int32_t *words, long n, long rq, long steps)
{
    double d[n];
    double b2 = hatom_setup(d, n, rq);
    hatom_solve(words, d, n, b2, steps);
}
