#!/usr/bin/env python3
"""Closure probe 3 (SHATTER-CLOSURE.md section 4; task-shatter-planar-audit): one generic opening, G4 at 1.2 c, l = 1, seed 0, under
A and B and both cuts. Planted? No, generic start, but a probe: it decides nothing. Per sample: the P = 0 area against the true vacuum
area (rho < 1 % of the cut-off), the mass inside the P = 0 set, the flow speed on the cells just outside it (the wall), and at the void's
birth the share of its cells where the breaking test fires by itself (not by the rule that a void is broken).

    python shatter/probe2d.py [N] --regularized          -> receipts/probe2d.json

Gated: planar2d's regularized path, a diagnostic (proto/amtflow/STRICT-GATES.md)."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ensemble2d as E  # noqa: E402
import planar2d as P  # noqa: E402
from core1d import Law  # noqa: E402

# GATE (2026-12-12, Tom's no-fudge rule, proto/amtflow/AGENTS.md): the probe runs planar2d's regularized path (strict=False), and its
# "P = 0 void" is the pressure cut-off itself. Strict G4 at 1.2 c leaves the law's domain (SHATTER-STRICT section 4).
# Register: proto/amtflow/STRICT-GATES.md
if "--regularized" not in sys.argv:
    raise SystemExit("gated: this probe reads the pressure cut-off and the density floor of the regularized path; in strict mode G4 at "
                     "M = 1.2 stops at the opening interface instead (receipts/dt2d.json, receipts/flux2d.json). Re-run with "
                     "`[N] --regularized` for the historical diagnostic (receipts/probe2d.json)")

_pos = [a for a in sys.argv[1:] if not a.startswith("-")]
N = int(_pos[0]) if _pos else 128
res = {}
for vn, law in (("A", Law()), ("B", Law(load="shear"))):
    for cut in ("any", "broken"):
        rho, u, v, L = E.make("G4", 1.2, 1.0, 0, N, law, strict=False); r = P.Run(law, N, L, rho, u, v, cut=cut, strict=False); rows = []; birth = {}

        def on(r):
            vm = r.void_mask(); rr, uu, vv = r.prim(); rc = r.rc
            if vm.any() and not birth:
                _, own = P.state_fields(r.U, r.C, r.kind, law.pc, P.LOAD[law.load], P.TEST[law.test], law.de, law.tresca_k, law.alpha, law.tr, r.dx, r.floor,
                                        np.zeros_like(r.clip))                       # the test by itself, tension pressure, no forcing
                birth.update(t=r.t, cells=int(vm.sum()), test_fires=float(own[vm].mean()))
            edge = ndimage.binary_dilation(vm) & ~vm if vm.any() else vm
            rows.append(dict(t=round(r.t, 4), A_P0=float(vm.sum() * r.dx ** 2), A_vacuum=float((rr < 0.01 * rc).sum() * r.dx ** 2),
                             mass_in=float(rr[vm].sum() * r.dx ** 2), wall_speed=float(np.hypot(uu, vv)[edge].mean()) if edge.any() else None,
                             broken=float(r.brk.mean()), tension=r.look()["tension"], books=r.look()["books"]))
        on(r); r.run(30.0, 0.5, on)
        res[f"{vn}|cut={cut}"] = dict(birth=birth, peak_A_P0=max(q["A_P0"] for q in rows), peak_A_vacuum=max(q["A_vacuum"] for q in rows), rows=rows)
        q = res[f"{vn}|cut={cut}"]
        print(vn, cut, "birth", birth, "peak P=0 area %.3f vacuum %.3f" % (q["peak_A_P0"], q["peak_A_vacuum"]),
              "mass in P=0 at peak %.3f" % max(rows, key=lambda q: q["A_P0"])["mass_in"], "wall speed at peak", max(rows, key=lambda q: q["A_P0"])["wall_speed"], flush=True)
(HERE / "receipts").mkdir(exist_ok=True); (HERE / "receipts" / "probe2d.json").write_text(json.dumps(dict(N=N, family="G4", M=1.2, scale=1.0, seed=0, runs=res), indent=1) + "\n")
