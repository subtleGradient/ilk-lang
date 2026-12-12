#!/usr/bin/env python3
"""The 2D strict solver's numerical-flux losses under refinement. A measurement of the discretization, not of physics; decides nothing.

planar2d's HLL fluxes and MC (or minmod) limiting are a discretization: they add no term to the equations, but they dissipate. A
barotropic medium has no energy equation, so whatever kinetic and internal energy the scheme loses is not booked anywhere. Here that
unbooked loss, (E(t) - E0 - booked)/E0, is followed on refinement. If it falls to zero with a definite order, it is discretization error.
If it tends to a nonzero limit, the flow has steepened into something the scheme resolves only by its own dissipation (shock-like). That
is reported as such, with no physical claim: no source law for shocks is given (proto/amtflow/AGENTS.md; SHATTER-STRICT.md section 6).

Runs: strict, base A, G1 random swirl, seed 0 (retired), l = 1, to t = 10; M 0.1, 0.3 and 0.6; 64 to 512 cells; MC and minmod. A run that
leaves the law's domain stops (Unresolved) and is reported as such.

    python shatter/flux2d.py PROCS          -> receipts/flux2d.json"""
import json
import multiprocessing as mp
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def job(a):
    import ensemble2d as E
    import planar2d as P
    from core1d import Law
    M, N, lim = a
    law = Law(); rho, u, v, L = E.make("G1", M, 1.0, 0, N, law, strict=True)
    r = P.Run(law, N, L, rho, u, v, limiter=lim, strict=True); rows = []
    def on(r):
        q = r.look(); rows.append(dict(t=r.t, unbooked=q["books"], booked=r.lost, E_kin=q["E_kinetic"], broken=q["broken"], mach_max=q["mach_max"]))
    on(r); stop = None
    try:
        r.run(10.0, 1.0, on)
    except P.Unresolved as e:
        stop = e.info
    return dict(M=M, N=N, limiter=lim, stop=stop, t_end=r.t, steps=r.steps, rows=rows, end=rows[-1])


if __name__ == "__main__":
    import math
    J = [(M, N, lim) for M in (0.1, 0.3, 0.6) for N in (64, 128, 256, 512) for lim in ("mc", "minmod")]
    J.sort(key=lambda j: -j[1])
    with mp.get_context("spawn").Pool(int(sys.argv[1])) as p:
        R = list(p.imap_unordered(job, J))
    S = {}
    for M in (0.1, 0.3, 0.6):
        for lim in ("mc", "minmod"):
            rr = sorted([q for q in R if q["M"] == M and q["limiter"] == lim], key=lambda q: q["N"])
            ok = [q for q in rr if q["stop"] is None]
            loss = [-q["end"]["unbooked"] for q in ok]
            S[f"M{M}|{lim}"] = dict(N=[q["N"] for q in rr], stopped=[q["N"] for q in rr if q["stop"]], loss_at_t10=loss,
                                    order=[math.log2(loss[i] / loss[i + 1]) if loss[i + 1] > 0 and loss[i] > 0 else None for i in range(len(loss) - 1)])
            print(f"M{M} {lim}", S[f"M{M}|{lim}"], flush=True)
    (HERE / "receipts").mkdir(exist_ok=True)
    (HERE / "receipts" / "flux2d.json").write_text(json.dumps(dict(summary=S, runs=R), indent=1, default=float) + "\n")
