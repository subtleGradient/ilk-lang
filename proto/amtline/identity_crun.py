#!/usr/bin/env python3
"""crun's contract, checked: (1) the bits do not depend on the batch (the same runs alone, in a group, or in a different order), (2) a run continued from its stored
state is the run done in one call, bit for bit (the determinism check of sweep1d.py, by construction), (3) the hash of the records of 12 real S1 jobs, equal on
every tier and host.   python amtline/identity_crun.py [tier ...]"""
import hashlib, math, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amtline.ilk"), str(HERE.parent / "amtflow" / "shatter"), str(HERE.parent / "amtstream")]
import hooks, lines, sweep1d  # noqa: E402
core = hooks._core1d()
AX = ("pc", "de", "tresca_k", "heal", "tr", "place", "mu", "alpha")
J = [j for j in sweep1d.jobs() if j["law"]["press"] == "K" and j["law"]["load"] == "P" and j["law"]["test"] == "state" and j["law"]["broken"] == "T" and not j.get("ideal")][:12]
N, R = 200, 7
def arrays(jb):
    B = len(jb)
    pcv = np.array([j["law"]["pc"] for j in jb], np.float32)
    law = np.array([[j["law"][a] for a in AX if a not in ("alpha", "pc")] + [j["cq"]] for j in jb], np.float32)
    alp = np.array([j["law"]["alpha"] for j in jb], np.float32); clv = np.array([j["law"]["cl"] for j in jb], np.float32)
    geo = np.array([[j["a0"], j["gf"]] for j in jb], np.float32); ro = np.full(B, 1000.0, np.float32)
    T = np.array([2 * math.pi * j["a0"] / core.wall_speed("K", j["law"]["pc"]) for j in jb])
    tm = (np.arange(R)[None, :] * 0.3 * T[:, None]).astype(np.float32)
    return pcv, law, alp, clv, geo, ro, tm
modes = (0, 0, 0, 1, 0)
for tier in sys.argv[1:] or [None]:
    pcv, law, alp, clv, geo, ro, tm = arrays(J)
    r_all, s_all = lines.call_crun((pcv, law.ravel(), alp, clv, geo.ravel(), ro, tm.ravel()), len(J), N, N // 15, R, modes, 10 ** 7, tier, regularized=True)
    # (1) reversed order, and alone
    rev = J[::-1]; a = arrays(rev)
    r_rev, s_rev = lines.call_crun((a[0], a[1].ravel(), a[2], a[3], a[4].ravel(), a[5], a[6].ravel()), len(J), N, N // 15, R, modes, 10 ** 7, tier, regularized=True)
    same_order = np.array_equal(r_all[::-1], r_rev) and np.array_equal(s_all[::-1], s_rev)
    one = [lines.call_crun((pcv[i:i + 1], law[i:i + 1].ravel(), alp[i:i + 1], clv[i:i + 1], geo[i:i + 1].ravel(), ro[i:i + 1], tm[i:i + 1].ravel()), 1, N, N // 15, R, modes, 10 ** 7, tier, regularized=True) for i in range(len(J))]
    same_alone = all(np.array_equal(r_all[i], one[i][0][0]) and np.array_equal(s_all[i], one[i][1][0]) for i in range(len(J)))
    # (2) continue from the stored state: marks 0..3 then 3..6
    k = 3
    r1, s1 = lines.call_crun((pcv, law.ravel(), alp, clv, geo.ravel(), ro, tm[:, :k + 1].ravel()), len(J), N, N // 15, k + 1, modes, 10 ** 7, tier, regularized=True)
    r2, s2 = lines.call_crun((pcv, law.ravel(), alp, clv, geo.ravel(), ro, tm[:, k:].ravel()), len(J), N, N // 15, R - k, modes, 10 ** 7, tier, state=s1, regularized=True)
    mask = np.ones(s_all.shape[1], bool); mask[13:16] = False               # the record counts are the call's own
    same_resume = np.array_equal(s2[:, mask], s_all[:, mask]) and np.array_equal(r2[:, 1:R - k], r_all[:, k + 1:R]) and np.array_equal(r1[:, :k + 1], r_all[:, :k + 1])
    h = hashlib.sha256(r_all.tobytes() + s_all.tobytes()).hexdigest()[:24]
    print(f"tier {tier or lines.bound_tier():10s} {len(J)} jobs N={N}: reversed order identical {same_order}; each alone identical {same_alone}; continued from state identical {same_resume}; sha256 {h}")
    if not same_resume:
        bad = np.nonzero(~np.isclose(s2[:, mask], s_all[:, mask], rtol=0, atol=0))
        print("  state slots that differ (run, slot):", list(zip(bad[0][:6], np.nonzero(mask)[0][bad[1][:6]])), " first run: t", s2[0, 0], s_all[0, 0], "steps", s2[0, 1], s_all[0, 1])
        print("  records:", np.array_equal(r2[:, 1:R - k], r_all[:, k + 1:R]), np.array_equal(r1[:, :k + 1], r_all[:, :k + 1]), "max rec diff", np.nanmax(np.abs(r2[:, 1:R - k] - r_all[:, k + 1:R])))
