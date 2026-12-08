"""Price D-Bd-cal-v1 v2 method T against the W0 source-gas schedule (UNRATIFIED). No physics is run.

Recorded counts come from runs/v2/<T attempt>/result.json `gas.per_completed_evaluation`. Unrecorded work is
bounded from the loop structure of strict-forward/primary.cpp (sha256 b8ea3acc..., the source schedule.json
pins). Bounds take every data-dependent loop at its maximum trip count and every conditional branch as taken.
Prices: nuclear/working-decisions.md "Meter calibration only" (W0/v1-UNRATIFIED):
add/sub/mul/FP-compare/integer data 1, divide and sqrt 4, exp 32; abs, negation, casts, branches, loop control,
indexing and memory 0. Usage, from this directory: python3 -I gas_bound.py  (prints JSON; see gas-T.md)
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = dict(add=1, sub=1, mul=1, cmp=1, div=4, sqrt=4, exp=32)
CAP = 10**8
NODES, N = 960, 1920   # strict_t: nodes=960, n=2*nodes


def price(c):
    return sum(P[k] * v for k, v in c.items())


def attempt(host, method):
    attempts = json.loads((HERE / "schedule.json").read_text())["attempts"]
    return json.loads((HERE / attempts[host][method] / "result.json").read_text())["gas"]


def recorded():
    rows = {}
    for host in ("cake", "tosh"):
        per = attempt(host, "T")["per_completed_evaluation"]
        assert all(v == per["forward/cold"] for v in per.values()), "trials differ"
        rows[host] = per["forward/cold"]
    assert rows["cake"] == rows["tosh"], "hosts differ"
    r = rows["cake"]
    assert r["gaussian_requests"] == NODES * 28 + (1 + 2 * NODES) * 5   # matches the source's exp call sites
    return r, {
        "gaussian_dot_products": dict(add=r["gaussian_dot_products"]["add"], mul=r["gaussian_dot_products"]["mul"]),
        "gaussian_requests_as_exp": dict(exp=r["gaussian_requests"]),
        "spectral_bounds": dict(add=r["spectral_bounds"]["add"], sub=r["spectral_bounds"]["sub"],
                                cmp=r["spectral_bounds"]["comparisons"]),
    }


def reduction(n):
    """reduce(): bulge-chasing steps and rotations with `y != 0` true every time (an upper bound), priced."""
    steps = rotations = 0
    for i in range(n - 2):
        p = i + 1
        while p + 1 < n:
            q = p + 1
            steps += 1
            rotations += (p != i + 1) + (q + 1 < n) + (q + 2 < n)
            p += 2
    # per step: y!=0, max(|kept|,|y|); u, v, c, s divides; sqrt; u*u, v*v, scale*norm, u*u+v*v;
    # l,m,h,k: 8 mul 2 add 2 sub; d[p], e[p], d[q]: 6 mul 1 add 2 sub.  Per rotation: 4 mul 1 add 1 sub.
    step = dict(cmp=2, div=4, sqrt=1, mul=17, add=4, sub=4)
    return dict(steps=steps, rotations=rotations,
                steps_gas=price({k: v * steps for k, v in step.items()}),
                rotations_gas=price(dict(mul=4 * rotations, add=rotations, sub=rotations)))


def unrecorded(red):
    pockets = 1 + 2 * NODES                      # `left`, then `local` and `right` per node
    terms = 5 * pockets + 28 * NODES
    out = {
        # strict_t outside the metered dot products
        "assembly_exp_arguments": dict(mul=2 * 5 * pockets + NODES * 28),   # (r*r)*alpha; square*bank
        "assembly_exp_guards": dict(cmp=2 * terms),                         # isfinite, < -750
        "assembly_pocket_tail": {k: v * pockets for k, v in dict(cmp=1, add=1, div=1, mul=3).items()},
        # per node (overcounts by one mul): square, kd*(l+r), k*local1, 6*k*local0 /square, sqrt(8)*vt,
        # 2*vt, -kd*right, .5*(r+r); six adds; one sub; sqrt(8)
        "assembly_nodes": {k: v * NODES for k, v in dict(mul=10, add=6, sub=1, div=1, sqrt=1).items()},
        "assembly_grid_and_constants": dict(mul=NODES + 6, add=NODES + 2, sub=2, div=NODES + 3),
        "assembly_finite_check": dict(cmp=3 * N),
        # strict_lowest
        "selection_finite_checks": dict(cmp=2 * 3 * N),
        "reduction_steps": red["steps_gas"],
        "reduction_rotations": red["rotations_gas"],
        # <=160 iterations: mid, three exits (+1 sub), a0-mid, isnan, pivot<=0; per pivot step:
        # pivot>0, a[j]-mid, off*off, /pivot, minus
        "selection_bisection": dict(add=160, sub=160 * 2 + 160 * (N - 1) * 2, mul=160 + 160 * (N - 1),
                                    div=160 * (N - 1), cmp=160 * 5 + 160 * (N - 1)),
    }
    return {k: v if isinstance(v, int) else price(v) for k, v in out.items()}


def c_partial():
    """C's recorded outer counts, priced; its potential calls and everything else stay unpriced."""
    r = attempt("cake", "C")["per_completed_evaluation"]["forward/cold"]
    assert r == attempt("tosh", "C")["per_completed_evaluation"]["forward/cold"]
    o, b = r["outer_scalar"], r["spectral_bounds"]
    g = (o["binary64_add"] + 4 * o["binary64_div"] + o["binary64_mul"] + o["integer_add"] + o["integer_mul"]
         + o["integer_sub"] + o["mixing_comparisons"] + b["add"] + b["sub"] + b["comparisons"])
    n = r["band_words_copied"] // 3
    red = reduction(n)
    return dict(n=n, recorded_outer_and_bounds_priced=g, av18pw_calls_unpriced=r["av18pw_calls"],
                reduction_upper_bound=red, reduction_bound_gas=red["steps_gas"] + red["rotations_gas"],
                reduction_bound_over_cap=round((red["steps_gas"] + red["rotations_gas"]) / CAP, 1))


def main():
    raw, rec = recorded()
    red = reduction(N)
    rec_g = {k: price(v) for k, v in rec.items()}
    unrec_g = unrecorded(red)
    r, u = sum(rec_g.values()), sum(unrec_g.values())
    req = raw["gaussian_requests"]
    print(json.dumps(dict(
        schedule="W0/v1-UNRATIFIED (nuclear/working-decisions.md#meter-calibration-only)",
        prices=P, cap=CAP, n=N, recorded_counts=raw, recorded_priced=rec_g, recorded_total=r,
        reduction_shape=dict(steps=red["steps"], rotations=red["rotations"]),
        unrecorded_upper_bounds=unrec_g, unrecorded_bound_total=u,
        bound_per_evaluation=r + u, within_cap=r + u <= CAP,
        sensitivity=dict(exp_as_two_directed_mpfr_calls=r + u + 32 * req,
                         exp_as_two_calls_at_all_six_precisions=r + u + 11 * 32 * req),
        C_partial=c_partial()), indent=1))


if __name__ == "__main__":
    main()
