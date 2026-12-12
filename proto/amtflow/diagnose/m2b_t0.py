#!/usr/bin/env python3
"""Where is alpha_s^2 < 0 at t = 0 in M2b, and what is prescribed against OURS? Builds the initial field exactly as run.py does
(Run.open, fresh, in a scratch data folder; nothing else is run), then reports for the proton or neutron at A1/A2:
  the peak |u| against the nominal wall speed v_s, where it sits (distance from the core centre line, in core radii),
  the load decomposition of alpha_s^2 = 1 - (1-chi) u^2 - chi u^2 / v_s^2 at its minimum (the Ma^2 part and the M_s^2 part),
  chi = w^2/(w^2 + w_c^2) with w_c = 0.05 w0, and the volume where alpha_s^2 < 0.
    python3 m2b_t0.py RUN_ID  (e.g. p.M2b.R1.A2.N96.s0.f64)   on tosh, CPU"""
import argparse
import os
import sys
import tempfile
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent.parent / "amtstream")]
os.environ.setdefault("AMTFLOW_GPULOCK", "held")
import measure as M  # noqa: E402
import nucleon as NU  # noqa: E402
import run  # noqa: E402

rid = sys.argv[1]
data = tempfile.mkdtemp(prefix="m2b-t0-")
a = argparse.Namespace(id=rid, tier="sweep", t_end=0.05, data=data, cfl=0.5, stage="S0", pair_with=None, fresh=True, keep_going=False,
                       root=None, ckpt=None, status=None, receipts=None, control=None, resume=False, spec=None, check_ids=None)
r = run.Run(a)
r.open()
g, f = r.g, r.flow
u, w = f.fields()
u2, w2 = (u ** 2).sum(1)[0], (w ** 2).sum(1)[0]
wc = r.meter.wc
chi = w2 / (w2 + wc * wc)
VS2 = M.ALPHA
ma, ms = (1 - chi) * u2, chi * u2 / VS2
a2 = 1 - ma - ms
vs = VS2 ** 0.5
i = int(torch.argmin(a2)); iz, iy, ix = np.unravel_index(i, a2.shape)
um = u2.sqrt()
j = int(torch.argmax(um)); jz = np.unravel_index(j, a2.shape)
dx = g.L / g.N
X0 = np.asarray(r.ic["X0"])                                    # the centre line of the knot, fm
def dist_core(idx):
    p = (np.array(idx) + 0.0) * dx
    d = np.linalg.norm(((X0 - p[None]) + g.L / 2) % g.L - g.L / 2, axis=1)
    return float(d.min())
sig = r.sig
print(f"{rid}: Gamma {r.Gam:.6f} fm c, sigma_core {sig:.5f} fm, nominal wall speed v_s = sqrt(alpha) = {vs:.5f} c, w0 = {r.st['w0'] if 'w0' in r.st else float(w2.max().sqrt()):.4g} c/fm, w_c = 0.05 w0 = {wc:.4g} (OURS)")
print(f"prescribed Gamma/(2 pi sigma) = {r.Gam / 2 / np.pi / sig:.5f} c = {r.Gam / 2 / np.pi / sig / vs:.3f} v_s; a single Gaussian tube's peak swirl is 0.638 of that = {0.638 * r.Gam / 2 / np.pi / sig / vs:.3f} v_s")
print(f"actual peak |u| = {float(um.max()):.5f} c = {float(um.max()) / vs:.3f} v_s at distance {dist_core(jz) / sig:.2f} sigma from the centre line (grid {jz})")
print(f"alpha_s^2 min = {float(a2.min()):.4f} at distance {dist_core((iz, iy, ix)) / sig:.2f} sigma: |u| = {float(um[iz, iy, ix]):.5f} c = {float(um[iz, iy, ix]) / vs:.3f} v_s, chi = {float(chi[iz, iy, ix]):.4f}, Ma^2 part {float(ma[iz, iy, ix]):.3e}, M_s^2 part {float(ms[iz, iy, ix]):.4f}")
neg = a2 < 0
print(f"volume with alpha_s^2 < 0: {float(neg.float().mean()) * 100:.3f} % ({int(neg.sum())} of {a2.numel()} cells); there |u|/v_s ranges {float(um[neg].min()) / vs:.3f} .. {float(um[neg].max()) / vs:.3f}; chi >= {float(chi[neg].min()):.3f}")
for lo in (0.5, 0.8, 1.0):
    print(f"  cells with |u| > {lo} v_s: {float((um > lo * vs).float().mean()) * 100:.3f} % of the volume")
print(f"M_s^2 alone (chi -> 1 everywhere) would give alpha_s^2 < 0 over {float((1 - u2 / VS2 < 0).float().mean()) * 100:.3f} %  (this is M2a's reading)")
