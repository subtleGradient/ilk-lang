#!/usr/bin/env python3
"""m3e.py against ve.py: the same flow (n at A2, core widened 1.5 times) advanced by the campaign's stepper and by the bench's, in
float64. They share the constitutive formula and nothing else (compact against full spectra, rotational against advective form,
steppers, energy books). Energies must agree to 2e-6; the peak stress is one point's value, so its difference is grid error and must
shrink with the grid. Last line: the campaign's energy check in float32, which aborts a run at 1e-2.

    python elastic/m3e_check.py"""
import sys
from pathlib import Path
import torch
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import m3e, nucleon as NU, solver as S, ve  # noqa: E402

T = 2 * NU.TAU0
ic = NU.build("n", amp="A2", sigma_ratio=1.5)


def campaign(N, cfl, dt, ic=ic, h=None):
    g = S.Grid(N, 4.0, "cpu", dt)
    uh = S.blobs(g, *(q[None] for q in ic["w"])); m = m3e.Model("M3e", ic["Gamma"], ic["M"]); f = m.flow(g, uh)
    K0, worst = 0.5 * float(f.inner(uh, uh)), 0.0
    h = h or T
    for k in range(1, round(T / h) + 1):
        target = float(f.t.new_tensor(k * h))
        while float(f.t) < target:
            f.step(cfl=cfl, t_end=target, dt_max=m.dt_max(f, cfl))
        K, E = 0.5 * float(f.inner(f.uh, f.uh)), f.elastic()
        lost = float(f.dissipated(torch.as_tensor(E / m3e.TR)))
        e = (K0 - K - E - lost) / lost                        # run.py's energy_budget_err
        if float(f.t) > NU.TAU0:
            worst = max(worst, abs(e))
    return f, m, uh, K, E, (K0 - K - E - lost) / K0, worst


if __name__ == "__main__":
    ds = []
    for N in (48, 72):
        f, m, uh, K, E, bud, _ = campaign(N, 0.2, torch.float64)
        b = ve.Box(3, N, 4.0); v = ve.Flow(b, f.g.phys(uh)[0], ve.Law("alm", m3e.MU, m3e.TR, "sqrt")); v.run(T, cfl=0.2)
        r, s = v.look(), m.scalars(f, None)
        d = [K / r["K"] - 1, E / r["E_el"] - 1, s["stress_max"] / r["smax"] - 1]; ds.append(d)
        print(f"N {N}: relative difference K {d[0]:+.1e}  E_el {d[1]:+.1e}  peak stress {d[2]:+.1e}   det C min {s['detC_min']:.5f} / {r['detC_min']:.5f}   ledger {bud:+.1e} / {r['budget']:+.1e} of K0   filter {f.filtered:.1e} / {r['lost_num']:.1e}", flush=True)
        assert max(abs(d[0]), abs(d[1])) < 2e-6
    assert abs(ds[1][2]) < 0.5 * abs(ds[0][2])
    for N, cfl, dt in ((72, 0.4, torch.float64), (72, 0.4, torch.float32), (96, 0.4, torch.float32)):
        *_, bud, w = campaign(N, cfl, dt, NU.build("n", amp="A2"), 0.05 * NU.TAU0)
        print(f"campaign energy check, n, N {N}, {dt}: worst error over 1..2 tau0 {w:.1e} of the dissipated energy", flush=True)
