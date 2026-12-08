#define FD_METERED
#include "_fd.h"
#undef FD_METERED

/* Optional caller-owned trace buffer: at least (steps+2)*(n+1) bytes. */
long hatom_trace(int32_t *words, int32_t *g, long n, long rq, long steps, uint8_t *buf)
{
    double d[n];
    uint8_t *cursor = buf;
    memset(g, 0, 10 * sizeof *g);
    double b2 = fd_meter_setup(d, n, rq, g, NULL);
    fd_meter_solve(words, d, n, b2, steps, g+5, buf ? &cursor : NULL);
    return buf ? (long)(cursor - buf) : 0;
}

void ilk_h_fd_gas__c99(int32_t *words, int32_t *g, long n, long rq, long steps)
{
    hatom_trace(words, g, n, rq, steps, NULL);
}
