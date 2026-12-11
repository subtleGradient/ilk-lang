#!/usr/bin/env python3
"""The core tracker through a trefoil reconnection, offline, on the fields of dump_trefoil.py: numbers per time."""
import sys, time
from pathlib import Path
import numpy as np, torch
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import solver as S, topo, cores  # noqa: E402
torch.set_num_threads(4)
g = S.Grid(192, 2 * np.pi, "cpu")
F, fr = float(sys.argv[1]), float(sys.argv[2])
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
