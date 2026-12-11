#!/usr/bin/env python3
"""The core tracker through a trefoil reconnection, offline, on the fields of dump_trefoil.py: numbers per time."""
import sys, time
from pathlib import Path
import numpy as np, torch
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import solver as S, topo, cores, prov  # noqa: E402
torch.set_num_threads(4)
g = S.Grid(192, 2 * np.pi, "cpu")
F, fr = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (cores.FILTER, 0.45)
rows = []
cores.FILTER = F
for p in sorted(Path("out/trefdump").glob("uh*.npy")):
    t = float(p.stem[2:]); uh = torch.as_tensor(np.load(p))[None]
    sg = 0.13
    wh = g.curl(uh)
    a = np.concatenate([g.phys(q)[0].numpy() for q in (uh, wh, wh * torch.exp(-g.k2 * (F * sg) ** 2 / 4))])
    np.save("/dev/shm/tt.npy", a); t0 = time.time()
    C = cores.core_job("/dev/shm/tt.npy", g.L, sg, 1.0, 1.0, (sg ** 2 + 4 * t / 2000) ** 0.5, frac=fr)
    v = C["values"]
    print(f"t {t:4.1f} n {v['ncomp']} det {v['adet']} Wr {v['Wr']:+.2f} lk {C['links']} gap/2s {v['dmin']/2/sg:.2f} Gc {v['Gc']:.2f} sig {v['sigma_core']:.3f} ax {v['axial_flux']:+.3f} "
          f"len {[(round(l['length'],1), 'c' if l['closed'] else 'o', l['det']) for l in C['lines']]} {time.time()-t0:.1f}s", flush=True)
    rows.append(dict(t=t, **v, lengths=[l["length"] for l in C["lines"]], closed=[l["closed"] for l in C["lines"]], dets=[l["det"] for l in C["lines"]]))
# verdict: one trefoil, then two unlinked unknots for good; the change inside t' = 1.8-6 (bench/trefoil.py for the sources)
knot = lambda r: r["ncomp"] == 1 and r["adet"] == 3 and r["closed"] == [True]
two = lambda r: r["closed"] == [True, True] and r["dets"] == [1, 1] and r["link"] < 0.2
i = next(k for k, r in enumerate(rows) if not knot(r)); j = next(k for k, r in enumerate(rows) if all(two(q) for q in rows[k:]))
res = dict(t_last_trefoil=rows[i - 1]["t"], t_first_change=rows[i]["t"], t_two_rings_from=rows[j]["t"], t_end=rows[-1]["t"],
           stretch_before=rows[i - 1]["core_length"] / rows[0]["core_length"], Gc_min=min(r["Gc"] for r in rows), writhe_start=rows[0]["Wr"])
ok = 1.8 <= res["t_first_change"] <= 6 and res["stretch_before"] > 1.05 and res["t_end"] - res["t_two_rings_from"] >= 2
print(res, "PASS" if ok else "FAIL")
prov.write(HERE / "receipts" / "tracker-trefoil-n192.json", dict(result=res, passed=bool(ok), FILTER=F, frac=fr, rows=rows,
           note="FILTER and frac were chosen on this very data set (three settings tried); bench/trefoil.py at N 256 is the independent check"), torch.device("cpu"))
