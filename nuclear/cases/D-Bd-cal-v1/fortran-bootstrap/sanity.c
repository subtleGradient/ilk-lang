/* Link only the shim. Hex constants test rounding without a libm oracle. */
extern double exp(double), log(double);
#include <limits.h>
#include <math.h>
extern double __powidf2(double, int);
int main(void)
{
    return !(__powidf2(-1.0, INT_MIN) == 1.0 &&
             __powidf2(-1.0, INT_MIN+1) == -1.0 &&
             __powidf2(NAN, 0) == 1.0 &&
             __powidf2(-0.0, -3) == -INFINITY &&
             signbit(__powidf2(-0.0, 3)) &&
             __powidf2(-2.0, -3) == -0.125 &&
             __powidf2(2.0, -1024) == 0.0 &&
             __powidf2(0.5, 1074) == 0x1p-1074 &&
             exp(1.0) == 0x1.5bf0a8b145769p+1 &&
             log(2.0) == 0x1.62e42fefa39efp-1 &&
             exp(-745.0) == 0x1p-1074 && exp(-746.0) == 0.0);
}
