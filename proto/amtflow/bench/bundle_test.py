"""helicity of the laid-down flows against linking numbers (GOVERNING section 4: H(0) = Gamma^2 Lk_rib + axial term, 3 %)"""
import sys
from pathlib import Path
import numpy as np, torch
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import solver as S, nucleon as NU, prov
g = S.Grid(int(sys.argv[1]) if len(sys.argv) > 1 else 128, 4.0, "cpu")
def H(ic, parts="wv"):
    uh = 0
    if ic["w"] is not None and "w" in parts: uh = uh + S.blobs(g, *(q[None] for q in ic["w"]))
    if ic["v"] is not None and "v" in parts: uh = uh + g.project(S.blobs(g, *(q[None] for q in ic["v"]), raw=True))
    d = S.diag(g, uh)[0].double().numpy() * g.L ** 3
    return d[2], d[0]
rows = []
for name, kw in [("n", {}), ("p", {}), ("n:bundle", {}), ("p:bundle", {}), ("n:X_tw", {}), ("p:X_tw", {}), ("n:X_oval", {}), ("p:X_oval", {}), ("n", dict(reading="R2")), ("p", dict(reading="R2")),
                 ("n", dict(reading="R2", amp="A2")), ("p", dict(reading="R2", amp="A2")), ("n:X_sgn", dict(reading="R2", amp="A2")), ("n_bar", dict(reading="R2", amp="A2")), ("n", dict(reading="R3")), ("ring3", dict())]:
    ic = NU.build(name, **kw); p = ic["params"]["ic_params"]; G2 = ic["Gamma"] ** 2
    h, E = H(ic); hw, Ew = H(ic, "w") if ic["w"] is not None else (0.0, 0.0); hv, _ = H(ic, "v") if ic["v"] is not None else (0.0, 0.0)
    r = dict(ic=name, **kw, H_over_G2=h / G2, H_swirl_over_G2=hw / G2, H_axial_over_G2=hv / G2, H_cross_over_G2=(h - hw - hv) / G2, Lk_rib=p.get("Lk_rib"), Wr=p.get("Wr"), Tw=p.get("Tw"), E=E, E_swirl=Ew)
    rows.append(r); print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)
prov.write(HERE / "receipts" / "helicity-ic.json", dict(rows=rows, grid=g.N), torch.device("cpu"))
