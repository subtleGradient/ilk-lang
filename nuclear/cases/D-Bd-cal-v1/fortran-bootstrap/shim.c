#include <float.h>
#include <stdlib.h>
#include <mpfr.h>

_Static_assert(FLT_RADIX == 2 && DBL_MANT_DIG == 53 && DBL_MAX_EXP == 1024 &&
               DBL_MIN_EXP == -1021 && sizeof(double) == 8 && DBL_HAS_SUBNORM == 1,
               "requires binary64 with subnormals");

/* MPFR manual: Emulating the IEEE 754 Double Precision Format.
   subnormalize needs the operation's ternary result to avoid double rounding. */
typedef int (*unary)(mpfr_ptr, mpfr_srcptr, mpfr_rnd_t);
static double rounded(double x, unary op)
{
    if (!mpfr_buildopt_tls_p()) abort();
    mpfr_exp_t emin = mpfr_get_emin(), emax = mpfr_get_emax();
    mpfr_flags_t flags = mpfr_flags_save();
    if (emin > -1073 || emax < 1024) abort();
    if (mpfr_set_emin(-1073) || mpfr_set_emax(1024)) abort();
    mpfr_t a;
    mpfr_init2(a, 53);
    mpfr_set_d(a, x, MPFR_RNDN);
    int inexact = op(a, a, MPFR_RNDN);
    mpfr_subnormalize(a, inexact, MPFR_RNDN);
    double result = mpfr_get_d(a, MPFR_RNDN);
    mpfr_clear(a);
    if (mpfr_set_emax(emax) || mpfr_set_emin(emin)) abort();
    mpfr_flags_restore(flags, MPFR_FLAGS_ALL);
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
