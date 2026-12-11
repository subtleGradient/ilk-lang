#!/usr/bin/env python3
"""Rebuild his asymmetric metric tensor U = S + A (REPORT-SHAPE §3.4, PP l.203) at the probe points of a run.

The stream stores the seven numbers it is built from in the `amt_probe` particles (refine and hero tiers), with the
full velocity gradient beside them:
  alpha_s2                his compliance alpha_s^2 (at M0 a diagnostic of the flow; it acts only at M2-M3)
  vperp_x, vperp_y, vperp_z   the velocity u/c at the point (NOT yet projected: v_perp is u minus its part along the
                              core tangent; this script projects it with the tangent from the probe stations)
  Omega_x, Omega_y, Omega_z   the vorticity w = curl u (c/fm)
  du{a}_d{b}              du_a/dx_b (c/fm)
Run constants (run.json params): alpha (fine-structure constant), t_planck_fm_c (1.6163e-20 fm/c).

  S00 = -alpha_s^2, S_ii = 1/alpha_s^2 (i = 1..3); A_0i = -A_i0 = -alpha v_perp_i / c; A_ij = -alpha t_p Omega_ij,
  with Omega_ij = (du_i/dx_j - du_j/dx_i) / 2 the rotation tensor (= -eps_ijk w_k / 2).
U is 4x4 (index 0 is time). A_ij is ~1e-19: everything is done in float64, never stored in float16/32.

    python3 proto/amtflow/handoff/amt_tensor.py ~/amtflow-data/streams/p.M0r2000.R1.A1.N256.s1 [record index]
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "amtstream"))
import amtstream as ams  # noqa: E402


def amt_tensors(rec, alpha, t_p):
    """rec: an `amt_probe` particles record -> (positions (P,3), U (P,4,4) float64, station (P,))"""
    names = rec.meta["attr_names"]
    A = rec.array("attrs").astype(np.float64)
    col = lambda k: A[:, names.index(k)]  # noqa: E731
    pos = rec.array("pos").astype(np.float64)
    st = col("station").astype(int)
    # core tangent per station from the station centres (every 9th point is a centre), closed curve
    centres = np.array([pos[st == k][0] for k in range(st.max() + 1)])
    tan = np.roll(centres, -1, 0) - np.roll(centres, 1, 0)
    tan /= np.linalg.norm(tan, axis=1)[:, None]
    T = tan[st]
    u = np.stack([col("vperp_x"), col("vperp_y"), col("vperp_z")], 1)
    vperp = u - (u * T).sum(1)[:, None] * T
    G = np.stack([np.stack([col(f"du{a}_d{b}") for b in "xyz"], 1) for a in "xyz"], 1)   # G[:, a, b] = du_a/dx_b
    Om = 0.5 * (G - G.transpose(0, 2, 1))
    a2 = col("alpha_s2")
    U = np.zeros((len(A), 4, 4))
    with np.errstate(divide="ignore"):
        U[:, 0, 0] = -a2
        for i in range(1, 4):
            U[:, i, i] = 1.0 / a2                       # infinite where alpha_s^2 = 0 (cavitated): kept as inf
    U[:, 0, 1:] = -alpha * vperp
    U[:, 1:, 0] = alpha * vperp
    U[:, 1:, 1:] += -alpha * t_p * Om
    return pos, U, st


if __name__ == "__main__":
    run = ams.open_run(Path(sys.argv[1]).expanduser())
    recs = run.records("particles", "amt_probe")
    if not recs:
        sys.exit("no amt_probe records (sweep tier): use a refine or hero run")
    rec = recs[int(sys.argv[2]) if len(sys.argv) > 2 else len(recs) // 2]
    prm = run.meta["params"]
    pos, U, st = amt_tensors(rec, float(prm["alpha"]), float(prm["t_planck_fm_c"]))
    k = 0
    print(f"{run.id} t = {rec.t / 0.37758:.2f} tau0: {len(U)} points; U at station {st[k]} centre {pos[k].round(3)} fm:")
    np.set_printoptions(precision=4, linewidth=120)
    print(U[k])
    off = ~np.eye(3, dtype=bool)
    print("spatial A_ij (off-diagonal) max |.|:", np.abs(U[:, 1:, 1:][:, off]).max(), "; points with alpha_s^2 <= 0 (S_ii = inf):",
          int((~np.isfinite(U[:, 1, 1])).sum()), "of", len(U))
