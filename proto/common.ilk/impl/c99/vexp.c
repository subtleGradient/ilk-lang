/* column vexp: the vector exp on n inputs, 2 lanes. */
#include "_vexp2.h"

void ilk_vexp__c99(int32_t *w, const float *x, long n) { ilkv2_exp_array((double *)w, x, n); }
