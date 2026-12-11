#!/usr/bin/env python3
"""The step bound against an eight times smaller one, on the readings with the largest strain. Prints differences only."""
import sys
from rung0b import *  # noqa
J = {j["id"]: j for j in jobs()}
for i in ("hM_rc.K.line.N800", "hM_rc.Q.ring.N800", "hM_rc.S.line.N800", "vs-spin_rc.K.line.N800", "vs-curv_rc.I.line.N800", "vs-curv_rc.K.line.N800"):
    o = []
    for cfl in (0.4, 0.05):
        s = make(J[i]); s.dead = None; r = []; s.run(12 * TAU0, TAU0, lambda s: r.append((s.L[0], s.a)), cfl=cfl); o.append(np.array(r)); n = s.steps if cfl == 0.4 else n
    m = min(map(len, o)); d = np.abs(o[0][:m] / o[1][0] - o[1][:m] / o[1][0]).max(0); print(i, f"steps {n}, largest change in G {d[0]:.1e}, in radius {d[1]:.1e}", flush=True)
