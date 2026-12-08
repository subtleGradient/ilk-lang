// Closed intervals. All endpoint operations are directed MPFR at 256 bits.
#include <mpfr.h>
#include <algorithm>
#include <cmath>
#include <stdexcept>

struct Real {
    mpfr_t v;
    Real() { mpfr_init2(v, 256); mpfr_set_zero(v, 0); }
    Real(const Real& b) : Real() { mpfr_set(v, b.v, MPFR_RNDN); }
    Real& operator=(const Real& b) { mpfr_set(v, b.v, MPFR_RNDN); return *this; }
    ~Real() { mpfr_clear(v); }
};

struct I {
    Real lo, hi;
    I(double x=0) {
        if (!std::isfinite(x)) throw std::runtime_error("nonfinite input");
        mpfr_set_d(lo.v, x, MPFR_RNDN);
        mpfr_set_d(hi.v, x, MPFR_RNDN);
    }
};

static I decimal(const char* s) {
    I t;
    if (mpfr_set_str(t.lo.v, s, 10, MPFR_RNDD) || mpfr_set_str(t.hi.v, s, 10, MPFR_RNDU))
        throw std::runtime_error("bad decimal literal");
    // Include both the printed decimal and its source binary64 literal.
    I binary(mpfr_get_d(t.lo.v, MPFR_RNDN));
    mpfr_min(t.lo.v, t.lo.v, binary.lo.v, MPFR_RNDD);
    mpfr_max(t.hi.v, t.hi.v, binary.hi.v, MPFR_RNDU);
    return t;
}
static I operator+(const I& a, const I& b) {
    I t;
    mpfr_add(t.lo.v, a.lo.v, b.lo.v, MPFR_RNDD);
    mpfr_add(t.hi.v, a.hi.v, b.hi.v, MPFR_RNDU);
    return t;
}
static I operator-(const I& a, const I& b) {
    I t;
    mpfr_sub(t.lo.v, a.lo.v, b.hi.v, MPFR_RNDD);
    mpfr_sub(t.hi.v, a.hi.v, b.lo.v, MPFR_RNDU);
    return t;
}
static I operator-(const I& a) { return I(0)-a; }
static I operator*(const I& a, const I& b) {
    I t;
    Real x;
    mpfr_set_inf(t.lo.v, 1);
    mpfr_set_inf(t.hi.v, -1);
    for (const Real* p : {&a.lo, &a.hi}) for (const Real* q : {&b.lo, &b.hi}) {
        mpfr_mul(x.v, p->v, q->v, MPFR_RNDD);
        mpfr_min(t.lo.v, t.lo.v, x.v, MPFR_RNDD);
        mpfr_mul(x.v, p->v, q->v, MPFR_RNDU);
        mpfr_max(t.hi.v, t.hi.v, x.v, MPFR_RNDU);
    }
    return t;
}
static int sign(const I& a) {
    if (!mpfr_number_p(a.lo.v) || !mpfr_number_p(a.hi.v) || mpfr_greater_p(a.lo.v,a.hi.v))
        throw std::runtime_error("invalid interval");
    if (mpfr_sgn(a.lo.v)>0) return 1;
    if (mpfr_sgn(a.hi.v)<0) return -1;
    return 0;
}
static I operator/(const I& a, const I& b) {
    if (!sign(b)) throw std::runtime_error("uncertain or singular divisor/pivot");
    I inv;
    mpfr_ui_div(inv.lo.v, 1, b.hi.v, MPFR_RNDD);
    mpfr_ui_div(inv.hi.v, 1, b.lo.v, MPFR_RNDU);
    return a*inv;
}
static I exponential(const I& a) {
    I t;
    mpfr_exp(t.lo.v, a.lo.v, MPFR_RNDD);
    mpfr_exp(t.hi.v, a.hi.v, MPFR_RNDU);
    return t;
}
static I root(const I& a) {
    if (mpfr_sgn(a.lo.v)<0) throw std::runtime_error("uncertain square root");
    I t;
    mpfr_sqrt(t.lo.v, a.lo.v, MPFR_RNDD);
    mpfr_sqrt(t.hi.v, a.hi.v, MPFR_RNDU);
    return t;
}
static I positive_part(I a) {
    if (mpfr_sgn(a.lo.v)<0) mpfr_set_zero(a.lo.v, 0);
    if (mpfr_sgn(a.hi.v)<0) mpfr_set_zero(a.hi.v, 0);
    return a;
}
static I power(const I& a, unsigned n) {
    I result(1);
    for (unsigned j=0; j<n; ++j) result=result*a;
    return result;
}
static double upper_abs(const I& a) {
    (void)sign(a);
    double bound=std::max(-mpfr_get_d(a.lo.v, MPFR_RNDD), mpfr_get_d(a.hi.v, MPFR_RNDU));
    if (!std::isfinite(bound)) throw std::runtime_error("unrepresentable absolute bound");
    return bound;
}
