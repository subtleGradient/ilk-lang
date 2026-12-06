/* H-A6-replay-v1 method worker. No reference data or scoring. */
#define _POSIX_C_SOURCE 200809L
#include <errno.h>
#include <fenv.h>
#include <float.h>
#include <inttypes.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#if FLT_RADIX != 2 || DBL_MANT_DIG != 53 || DBL_MAX_EXP != 1024 || \
    DBL_MIN_EXP != -1021 || FLT_EVAL_METHOD != 0
#error "requires binary64 double with no excess evaluation precision"
#endif

typedef struct {
    uint64_t fadd, fsub, fmul, fdiv, fcmp, iadd, isub, imul, icmp;
} Ops;

#ifdef METER
#define CHARGE(v, op) ((void)++(v)->op)
#else
#define CHARGE(v, op) ((void)(v))
#endif

/* Each call represents one executed primitive. Compound expressions compose
   functions, so their counter increments are sequenced even for nested calls. */
#define PRIMITIVE(name, type, result, op, expr)                         \
    static inline result name(Ops *v, type a, type b)                   \
    { CHARGE(v, op); return (expr); }
PRIMITIVE(add, double, double, fadd, a + b)
PRIMITIVE(sub, double, double, fsub, a - b)
PRIMITIVE(mul, double, double, fmul, a * b)
PRIMITIVE(divide, double, double, fdiv, a / b)
PRIMITIVE(lt, double, int, fcmp, a < b)
PRIMITIVE(le, double, int, fcmp, a <= b)
PRIMITIVE(iadd, int, int, iadd, a + b)
PRIMITIVE(isub, int, int, isub, a - b)
PRIMITIVE(imul, int, int, imul, a * b)
PRIMITIVE(ilt, int, int, icmp, a < b)
PRIMITIVE(ieq, int, int, icmp, a == b)

static int finite_value(Ops *v, double x)
{
    return le(v, fabs(x), DBL_MAX);
}

typedef struct {
    double lo, hi, mid;
    int lo_count, hi_count, halvings;
} Rank;

typedef struct {
    int length, den, points, initial_lo_count, initial_hi_count, pivot_hits;
    Rank ranks[2];
    int rank_count;
} Grid;

typedef struct {
    Ops setup, solve;
    Grid grids[4];
    int grid_count;
    double extrap[2], hz;
    const char *status;
} Answer;

static double midpoint(Ops *v, double lo, double hi)
{
    return mul(v, 0.5, add(v, lo, hi));
}

/* A failed sweep publishes no count. All pivots, including the first and
   last, undergo the same finite test, tiny-pivot replacement and sign test. */
static int sturm(const double *d, Grid *g, double b2, double t, Ops *v, int *out)
{
    int negatives = 0;
    double pivot = sub(v, d[0], t);
    for (int i = 0; ; ) {
        if (!finite_value(v, pivot)) return 0;
        if (lt(v, fabs(pivot), 1e-100)) {
            pivot = -1e-100;
            g->pivot_hits = iadd(v, g->pivot_hits, 1);
        }
        negatives = iadd(v, negatives, lt(v, pivot, 0.0));
        if (++i == g->points) break;
        pivot = sub(v, sub(v, d[i], t), divide(v, b2, pivot));
    }
    *out = negatives;
    return 1;
}

static const char *solve_grid(Answer *a, Grid *g, int length, int den)
{
    const double left = -1.0, right = -0.0625;
    double diagonal[64 * 128 - 1];
    Ops *setup = &a->setup, *solve = &a->solve;
    g->length = length;
    g->den = den;
    g->points = isub(setup, imul(setup, length, den), 1);
    g->initial_lo_count = g->initial_hi_count = -1;
    double s = divide(setup, 1.0, den);
    double inv_s2 = divide(setup, 1.0, mul(setup, s, s));
    double b = mul(setup, -0.5, inv_s2);
    double b2 = mul(setup, b, b);
    if (!finite_value(setup, b2)) return "nonfinite_grid";
    for (int i = 1; i <= g->points; ++i) {
        diagonal[i-1] = sub(setup, inv_s2, divide(setup, 1.0, mul(setup, i, s)));
        if (!finite_value(setup, diagonal[i-1])) return "nonfinite_grid";
    }
    if (!sturm(diagonal, g, b2, left, solve, &g->initial_lo_count) ||
        !sturm(diagonal, g, b2, right, solve, &g->initial_hi_count))
        return "nonfinite_pivot";
    int left_ok = ieq(solve, g->initial_lo_count, 0);
    int right_ok = ieq(solve, g->initial_hi_count, 2);
    if (!left_ok || !right_ok) return "initial_bracket_failed";

    for (int n = 1; n <= 2; ++n) {
        Rank *r = &g->ranks[g->rank_count++];
        *r = (Rank){left, right, NAN, g->initial_lo_count, g->initial_hi_count, 0};
        for (; r->halvings < 38; ++r->halvings) {
            double t = midpoint(solve, r->lo, r->hi);
            int count;
            if (!sturm(diagonal, g, b2, t, solve, &count)) return "nonfinite_pivot";
            if (ilt(solve, count, n)) {
                r->lo = t;
                r->lo_count = count;
            } else {
                r->hi = t;
                r->hi_count = count;
            }
        }
        left_ok = ieq(solve, r->lo_count, isub(solve, n, 1));
        right_ok = ieq(solve, r->hi_count, n);
        if (!left_ok || !right_ok) return "rank_bracket_failed";
        r->mid = midpoint(solve, r->lo, r->hi);
    }
    return NULL;
}

static void evaluate(char method, double k, double mass, Answer *a)
{
    *a = (Answer){.hz = NAN, .extrap = {NAN, NAN}, .status = "invalid_input"};
    Ops *setup = &a->setup, *solve = &a->solve;
    if (!finite_value(setup, k) || !lt(setup, 0.0, k)) return;
    double q = 1.0;
    if (method != 'U') {
        if (!finite_value(setup, mass) || !lt(setup, 0.0, mass)) return;
        q = divide(setup, mass, add(setup, mass, 1.0));
    }
    if (method == 'F') {
        static const int grids[][2] = {{48,32}, {48,64}, {48,128}, {64,128}};
        for (int i = 0; i < 4; ++i) {
            Grid *g = &a->grids[a->grid_count++];
            const char *error = solve_grid(a, g, grids[i][0], grids[i][1]);
            if (error) { a->status = error; return; }
        }
        for (int i = 0; i < 2; ++i) {
            double middle = a->grids[1].ranks[i].mid;
            double fine = a->grids[2].ranks[i].mid;
            a->extrap[i] = divide(solve, sub(solve, mul(solve, 4.0, fine), middle), 3.0);
        }
        double gap = sub(solve, a->extrap[1], a->extrap[0]);
        a->hz = mul(solve, mul(solve, mul(solve, 2.0, k), q), gap);
    } else {
        /* 3/4 is exactly representable in binary64. U never consumes M. */
        a->hz = mul(solve, 0.75, k);
        if (method == 'C') a->hz = mul(solve, a->hz, q);
    }
    a->status = finite_value(solve, a->hz) ? "ok" : "nonfinite_hz";
}

/* Volatile dispatch makes each timed call independently observable; in
   particular F's input-independent grids cannot be hoisted across calls. */
static void (*volatile run_once)(char, double, double, Answer *) = evaluate;

static int64_t monotonic_ns(void)
{
    struct timespec t;
    if (clock_gettime(CLOCK_MONOTONIC, &t)) { perror("clock_gettime"); exit(1); }
    return (int64_t)t.tv_sec * INT64_C(1000000000) + t.tv_nsec;
}

static int parse_number(const char *s, double *v)
{
    char *end;
    errno = 0;
    *v = strtod(s, &end);
    return end != s && *end == '\0' && !errno;
}

static void print_hex(double x)
{
    if (isfinite(x)) printf("\"%a\"", x);
    else fputs("null", stdout);
}

static void print_count(int n)
{
    if (n < 0) fputs("null", stdout);
    else printf("%d", n);
}

static void print_grid(const Grid *g)
{
    printf("{\"L\":%d,\"den\":%d,\"points\":%d,\"initial_lo_count\":",
           g->length, g->den, g->points);
    print_count(g->initial_lo_count);
    fputs(",\"initial_hi_count\":", stdout);
    print_count(g->initial_hi_count);
    printf(",\"pivot_hits\":%d,\"ranks\":[", g->pivot_hits);
    for (int i = 0; i < g->rank_count; ++i) {
        const Rank *r = &g->ranks[i];
        if (i) putchar(',');
        fputs("{\"lo\":", stdout); print_hex(r->lo);
        fputs(",\"hi\":", stdout); print_hex(r->hi);
        printf(",\"elo_count\":%d,\"ehi_count\":%d,\"halvings\":%d,\"mid\":",
               r->lo_count, r->hi_count, r->halvings);
        print_hex(r->mid); putchar('}');
    }
    fputs("]}", stdout);
}

#ifdef METER
static void print_ops(const Ops *v)
{
    printf("{\"fadd\":%" PRIu64 ",\"fsub\":%" PRIu64 ",\"fmul\":%" PRIu64
           ",\"fdiv\":%" PRIu64 ",\"fcmp\":%" PRIu64 ",\"iadd\":%" PRIu64
           ",\"isub\":%" PRIu64 ",\"imul\":%" PRIu64 ",\"icmp\":%" PRIu64 "}",
           v->fadd, v->fsub, v->fmul, v->fdiv, v->fcmp, v->iadd, v->isub,
           v->imul, v->icmp);
}
#endif

static void print_answer_fields(char method, const Answer *a)
{
    printf("\"method\":\"%c\",\"status\":\"%s\",\"hz\":", method, a->status);
    print_hex(a->hz);
    if (method == 'F') {
        fputs(",\"grids\":[", stdout);
        for (int i = 0; i < a->grid_count; ++i) {
            if (i) putchar(',');
            print_grid(&a->grids[i]);
        }
        fputs("],\"extrap\":[", stdout);
        print_hex(a->extrap[0]); putchar(','); print_hex(a->extrap[1]);
        putchar(']');
    }
#ifdef METER
    fputs(",\"counts\":{\"setup\":", stdout); print_ops(&a->setup);
    fputs(",\"solve\":", stdout); print_ops(&a->solve); putchar('}');
#else
    fputs(",\"counts\":null", stdout);
#endif
}

int main(int argc, char **argv)
{
    int warm = argc > 1 && strcmp(argv[argc-1], "--warm") == 0;
    int nargs = argc - warm;
    double k, mass = 0.0;
    if (nargs < 3 || strlen(argv[1]) != 1 || !strchr("CFU", argv[1][0]) ||
        nargs != (argv[1][0] == 'U' ? 3 : 4) || !parse_number(argv[2], &k) ||
        (nargs == 4 && !parse_number(argv[3], &mass))) {
        fputs("usage: hpilot C|F K M [--warm] | hpilot U K [--warm]\n", stderr);
        return 2;
    }
    if (fegetround() != FE_TONEAREST) {
        fputs("hpilot requires round-to-nearest\n", stderr);
        return 2;
    }
    char method = argv[1][0];
    Answer primer, samples[5];
    int64_t times[5];
    int n = warm ? 5 : 1, failed = 0;
    if (warm) {
        run_once(method, k, mass, &primer);
        if (strcmp(primer.status, "ok")) failed = 1;
    }
    for (int i = 0; i < n; ++i) {
        int64_t start = monotonic_ns();
        run_once(method, k, mass, &samples[i]);
        times[i] = monotonic_ns() - start;
        if (strcmp(samples[i].status, "ok")) failed = 1;
    }
    putchar('{');
    print_answer_fields(method, &samples[0]);
    if (warm) {
        fputs(",\"primer\":{", stdout);
        print_answer_fields(method, &primer);
        putchar('}');
    }
    fputs(",\"samples\":[", stdout);
    for (int i = 0; i < n; ++i) {
        if (i) putchar(',');
        printf("{\"wall_ns\":%" PRId64 ",", times[i]);
        print_answer_fields(method, &samples[i]);
        putchar('}');
    }
    puts("]}");
    if (fflush(stdout) || ferror(stdout)) return 1;
    return failed;
}
