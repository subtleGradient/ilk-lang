#include <float.h>
#include <limits.h>
#include <stdlib.h>
#include <mpfr.h>

_Static_assert(FLT_RADIX == 2 && DBL_MANT_DIG == 53 && DBL_MAX_EXP == 1024 &&
               DBL_MIN_EXP == -1021 && sizeof(double) == 8 && DBL_HAS_SUBNORM == 1,
               "requires binary64 with subnormals");

/* MPFR manual: Emulating the IEEE 754 Double Precision Format.
   subnormalize needs the operation's ternary result to avoid double rounding. */
typedef int (*unary)(mpfr_ptr, mpfr_srcptr, mpfr_rnd_t);
struct environment { mpfr_exp_t emin, emax; mpfr_flags_t flags; };

static struct environment enter(void)
{
    if (!mpfr_buildopt_tls_p()) abort();
    struct environment old = {mpfr_get_emin(), mpfr_get_emax(), mpfr_flags_save()};
    if (old.emin > -1073 || old.emax < 1024) abort();
    if (mpfr_set_emin(-1073) || mpfr_set_emax(1024)) abort();
    return old;
}

static void leave(struct environment old)
{
    if (mpfr_set_emax(old.emax) || mpfr_set_emin(old.emin)) abort();
    mpfr_flags_restore(old.flags, MPFR_FLAGS_ALL);
}

static double rounded(double x, unary op)
{
    struct environment old = enter();
    mpfr_t a;
    mpfr_init2(a, 53);
    mpfr_set_d(a, x, MPFR_RNDN);
    int inexact = op(a, a, MPFR_RNDN);
    mpfr_subnormalize(a, inexact, MPFR_RNDN);
    double result = mpfr_get_d(a, MPFR_RNDN);
    mpfr_clear(a);
    leave(old);
    return result;
}

/* Hidden definitions bind only this image's references, not MPFR's own calls. */
#define WRAP(name) __attribute__((visibility("hidden"))) \
    double name(double x) { return rounded(x, mpfr_##name); }
#ifdef WRAP_exp
WRAP(exp)
#endif
#ifdef WRAP_log
WRAP(log)
#endif
#ifdef WRAP_sqrt
WRAP(sqrt)
#endif
#ifdef WRAP_acos
WRAP(acos)
#endif

#ifdef WRAP___powidf2
/* libgcc powi convention: square from the low bit up; negative exponents
   reciprocate the rounded positive power, including its overflow/underflow. */
_Static_assert(INT_MAX == 2147483647 && INT_MIN == -2147483647-1, "requires SI exponent");
__attribute__((visibility("hidden"))) double __powidf2(double x, int n)
{
    unsigned bits = n < 0 ? 0u - (unsigned)n : (unsigned)n;
    struct environment old = enter();
    mpfr_t factor, product;
    mpfr_inits2(53, factor, product, (mpfr_ptr)0);
    mpfr_set_d(factor, x, MPFR_RNDN);
    mpfr_set_d(product, bits & 1 ? x : 1.0, MPFR_RNDN);
    while ((bits >>= 1) != 0) {
        int t = mpfr_sqr(factor, factor, MPFR_RNDN);
        mpfr_subnormalize(factor, t, MPFR_RNDN);
        if (bits & 1) {
            t = mpfr_mul(product, product, factor, MPFR_RNDN);
            mpfr_subnormalize(product, t, MPFR_RNDN);
        }
    }
    if (n < 0) {
        int t = mpfr_ui_div(product, 1, product, MPFR_RNDN);
        mpfr_subnormalize(product, t, MPFR_RNDN);
    }
    double result = mpfr_get_d(product, MPFR_RNDN);
    mpfr_clears(factor, product, (mpfr_ptr)0);
    leave(old);
    return result;
}
#endif
