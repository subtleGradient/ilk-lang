/* Link only the shim. Hex constants test rounding without a libm oracle. */
extern double exp(double), log(double);
int main(void)
{
    return !(exp(1.0) == 0x1.5bf0a8b145769p+1 &&
             log(2.0) == 0x1.62e42fefa39efp-1 &&
             exp(-745.0) == 0x1p-1074 && exp(-746.0) == 0.0);
}
