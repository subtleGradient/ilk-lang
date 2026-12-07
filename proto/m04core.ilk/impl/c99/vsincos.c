/* column vsincos: the kernel's vector sin and cos on n inputs, 2 lanes. */
#include "_c99.h"

void ilk_vsincos__c99(int32_t *w, const float *x, long n) { m04_c99_sincos_array((double *)w, x, n); }
