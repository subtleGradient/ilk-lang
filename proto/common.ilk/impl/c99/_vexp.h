/* Vector binary64 primitives and exp, naming no model. A template: include it after defining
 *   ILK_VW    lanes per vector (2: NEON / SSE2; 4: AVX2)
 *   ILK_F(x)  the instantiation's name for x
 *   ILK_ATTR  a function attribute (the target ISA), or empty
 * Include it through _vexp2.h or x86_64_v3/_vexp4.h, which instantiate it once per translation unit. Packages whose
 * own vector code is a template define the same three macros with the same values around it.
 * GNU C vector extensions (gcc and clang), not intrinsics. Built with -ffp-contract=off: no fused multiply-add.
 * Moved from m05core.ilk (2026-12-07) with the arithmetic unchanged.
 */
#include <stdint.h>

#ifndef ILK_VEXP_TABLE
#define ILK_VEXP_TABLE
/* bits of 2^(j/64), j = 0..63, correctly rounded (generated with 40-digit decimal arithmetic) */
static const uint64_t ilk_exp2_64[64] = {
    0x3ff0000000000000ull, 0x3ff02c9a3e778061ull, 0x3ff059b0d3158574ull, 0x3ff0874518759bc8ull,
    0x3ff0b5586cf9890full, 0x3ff0e3ec32d3d1a2ull, 0x3ff11301d0125b51ull, 0x3ff1429aaea92de0ull,
    0x3ff172b83c7d517bull, 0x3ff1a35beb6fcb75ull, 0x3ff1d4873168b9aaull, 0x3ff2063b88628cd6ull,
    0x3ff2387a6e756238ull, 0x3ff26b4565e27cddull, 0x3ff29e9df51fdee1ull, 0x3ff2d285a6e4030bull,
    0x3ff306fe0a31b715ull, 0x3ff33c08b26416ffull, 0x3ff371a7373aa9cbull, 0x3ff3a7db34e59ff7ull,
    0x3ff3dea64c123422ull, 0x3ff4160a21f72e2aull, 0x3ff44e086061892dull, 0x3ff486a2b5c13cd0ull,
    0x3ff4bfdad5362a27ull, 0x3ff4f9b2769d2ca7ull, 0x3ff5342b569d4f82ull, 0x3ff56f4736b527daull,
    0x3ff5ab07dd485429ull, 0x3ff5e76f15ad2148ull, 0x3ff6247eb03a5585ull, 0x3ff6623882552225ull,
    0x3ff6a09e667f3bcdull, 0x3ff6dfb23c651a2full, 0x3ff71f75e8ec5f74ull, 0x3ff75feb564267c9ull,
    0x3ff7a11473eb0187ull, 0x3ff7e2f336cf4e62ull, 0x3ff82589994cce13ull, 0x3ff868d99b4492edull,
    0x3ff8ace5422aa0dbull, 0x3ff8f1ae99157736ull, 0x3ff93737b0cdc5e5ull, 0x3ff97d829fde4e50ull,
    0x3ff9c49182a3f090ull, 0x3ffa0c667b5de565ull, 0x3ffa5503b23e255dull, 0x3ffa9e6b5579fdbfull,
    0x3ffae89f995ad3adull, 0x3ffb33a2b84f15fbull, 0x3ffb7f76f2fb5e47ull, 0x3ffbcc1e904bc1d2ull,
    0x3ffc199bdd85529cull, 0x3ffc67f12e57d14bull, 0x3ffcb720dcef9069ull, 0x3ffd072d4a07897cull,
    0x3ffd5818dcfba487ull, 0x3ffda9e603db3285ull, 0x3ffdfc97337b9b5full, 0x3ffe502ee78b3ff6ull,
    0x3ffea4afa2a490daull, 0x3ffefa1bee615a27ull, 0x3fff50765b6e4540ull, 0x3fffa7c1819e90d8ull,
};
#endif

typedef double ILK_F(vd) __attribute__((vector_size(8 * ILK_VW), may_alias));
typedef int64_t ILK_F(vi) __attribute__((vector_size(8 * ILK_VW), may_alias));

#define VD ILK_F(vd)
#define VI ILK_F(vi)
#define ILK_INL static inline __attribute__((always_inline)) ILK_ATTR

ILK_INL VD ILK_F(set1)(double x) {
#if ILK_VW == 2
    return (VD){x, x};
#else
    return (VD){x, x, x, x};
#endif
}

ILK_INL double ILK_F(hsum)(VD x) {
#if ILK_VW == 2
    return x[0] + x[1];
#else
    return (x[0] + x[2]) + (x[1] + x[3]);
#endif
}

/* exp(x) for x <= 709; 0 below -708 (no subnormal results). x = k ln2/64 + r, |r| <= ln2/128;
 * exp(x) = 2^(k>>6) * 2^((k&63)/64) * (1 + r + r^2/2 + ... + r^5/120). Truncation error < 4e-17. */
ILK_INL VD ILK_F(exp)(VD x) {
    const double shift = 6755399441055744.0; /* 1.5 * 2^52: rounds to nearest integer in the low bits */
    const double invln = 92.332482616893656877;                                  /* 64 / ln2 */
    const double lnhi = 6.93147180369123816490e-01 / 64.0, lnlo = 1.90821492927058770002e-10 / 64.0;
    const VD shv = ILK_F(set1)(shift);
    VI keep = (VI)(x >= ILK_F(set1)(-708.0));
    VD t = x * invln + shift;
    VD kd = t - shift;
    VD r = (x - kd * lnhi) - kd * lnlo;
    VI ki = (VI)t - (VI)shv;
    VI jj = ki & 63;
    VI tab;
    for (int l = 0; l < ILK_VW; l++) tab[l] = (int64_t)ilk_exp2_64[jj[l]];
    VD sc = (VD)(tab + ((ki - jj) << 46));
    VD r2 = r * r;
    VD p = (0.5 + r * (1.0 / 6.0)) + r2 * (1.0 / 24.0 + r * (1.0 / 120.0));
    VD y = sc + sc * (r + r2 * p);
    return (VD)((VI)y & keep);
}

ILK_INL VD ILK_F(load)(const double *p) { return *(const VD *)p; }
ILK_INL void ILK_F(store)(double *p, VD x) { *(VD *)p = x; }

/* dot of two vectors of n lanes (n a multiple of ILK_VW, both aligned) */
ILK_INL double ILK_F(dot)(const double *a, const double *b, long n) {
    VD s = ILK_F(set1)(0.0);
    for (long i = 0; i < n; i += ILK_VW) s += ILK_F(load)(a + i) * ILK_F(load)(b + i);
    return ILK_F(hsum)(s);
}

/* exp of n floats widened to double (column vexp) */
static ILK_ATTR void ILK_F(exp_array)(double *out, const float *x, long n) {
    for (long i = 0; i < n; i += ILK_VW) {
        VD v = ILK_F(set1)(0.0);
        for (int l = 0; l < ILK_VW && i + l < n; l++) v[l] = (double)x[i + l];
        VD y = ILK_F(exp)(v);
        for (int l = 0; l < ILK_VW && i + l < n; l++) out[i + l] = y[l];
    }
}

#undef VD
#undef VI
#undef ILK_INL
