#!/usr/bin/env python3
"""crun against core1d.Run on the real S1 jobs of shatter/sweep1d.py (numba oracle): worst relative difference of every record field and the final state, per job.

    python amtline/compare_crun.py [TURNS] [N] [EVERY_NTH_JOB] [--tier T]

Runs each job for TURNS turns (marks every half turn) with the oracle (numba) and natively, from the same float32 recipe."""
import math, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amtline.ilk"), str(HERE.parent / "amtflow" / "shatter"), str(HERE.parent / "amtstream")]
import hooks, lines, sweep1d  # noqa: E402

turns = float(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else 2.0
N = int(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else 600
nth = int(sys.argv[3]) if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else 12
tier = sys.argv[sys.argv.index("--tier") + 1] if "--tier" in sys.argv else None
J = [j for j in sweep1d.jobs()][::nth]
core = hooks._core1d()
AX = ("pc", "de", "tresca_k", "heal", "tr", "place", "mu", "alpha")
worst = []
groups = {}
for j in J:
    L = j["law"]
    key = (hooks.PRESS.index(L["press"]), hooks.LOAD.index(L["load"]), hooks.TEST.index(L["test"]), hooks.BROKEN.index(L["broken"]), int(bool(j.get("ideal"))))
    groups.setdefault(key, []).append(j)
for modes, js in groups.items():
    for s in range(0, len(js), 8):
        jb = js[s:s + 8]
        B, R = len(jb), 1 + int(2 * turns)
        pcv = np.array([j["law"]["pc"] for j in jb], np.float32)
        law = np.array([[j["law"][a] for a in AX if a not in ("alpha", "pc")] + [j["cq"]] for j in jb], np.float32)
        alp = np.array([j["law"]["alpha"] for j in jb], np.float32); clv = np.array([j["law"]["cl"] for j in jb], np.float32)
        geo = np.array([[j["a0"], j["gf"]] for j in jb], np.float32)
        ro = np.full(B, 1000.0, np.float32)
        tm = np.zeros((B, R), np.float32)
        for b, j in enumerate(jb):
            uw = core.wall_speed(j["law"]["press"], j["law"]["pc"])
            T = 2 * math.pi * j["a0"] / uw
            tm[b] = np.arange(R) * 0.5 * T
        t0 = time.time()
        want_r, want_s = hooks.k_crun(pcv.astype(np.float64), law.astype(np.float64), alp.astype(np.float64), clv.astype(np.float64), geo.astype(np.float64), ro.astype(np.float64), tm.astype(np.float64), B, N, 40 * N // 600, R, *modes[:4], modes[4], 10 ** 7)
        to = time.time() - t0
        t0 = time.time()
        got_r, got_s = lines.call_crun((pcv, law.ravel(), alp, clv, geo.ravel(), ro, tm.ravel()), B, N, 40 * N // 600, R, modes, 10 ** 7, tier, regularized=True)
        tn = time.time() - t0
        want_r, want_s = want_r.reshape(B, R + 1, hooks.NC), want_s.reshape(B, -1)
        for b, j in enumerate(jb):
            sc = np.abs(want_r[b]).max(axis=0) + 1e-300
            PRIM = [0, 1, 2, 3, 4, 8, 12, 13, 14, 16, 17]                      # t a G u_wall rho_wall J E_radial E_swirl E_internal E_outer E_total
            e = float(np.max(np.abs(got_r[b] - want_r[b])[:, PRIM] / sc[PRIM]))
            eb = float(np.max(np.abs(got_r[b] - want_r[b])[:, [9, 10, 11]]))     # books (in Es0), lost, lostq: noise-level quantities, judged in absolute terms
            es = float(np.max(np.abs(got_s[b] - want_s[b])[16:] / (np.abs(want_s[b]).max() + 1e-300)))
            worst.append((max(e, es), j["id"], int(want_r[b, R, 0]), int(got_r[b, R, 0]), int(want_r[b, R, 1]), int(got_r[b, R, 1]), to / B, tn / B, eb))
for w in sorted(worst, reverse=True)[:15]:
    print(f"err {w[0]:.1e} (books/lost abs {w[8]:.1e}) {w[1]:40s} steps {w[2]}/{w[3]} dead {w[4]}/{w[5]}  oracle {w[6]:.2f}s native {w[7]:.3f}s per job")
print(len(worst), "jobs; above 1e-9:", sum(w[0] > 1e-9 for w in worst), "; median", np.median([w[0] for w in worst]), "; oracle total %.0fs native %.1fs" % (sum(w[6] for w in worst), sum(w[7] for w in worst)))
