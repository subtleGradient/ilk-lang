"""where a run's time goes: step, meter (short, full), core hand-over, core job (CPU)"""
import sys, time, tempfile
from pathlib import Path
import numpy as np, torch
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import solver as S, measure as M, nucleon as NU, cores
dev = S.pick_device(); sync = (lambda: torch.cuda.synchronize()) if dev.type == "cuda" else torch.mps.synchronize
for N in map(int, sys.argv[1:] or ["144"]):
    ic = NU.build("n"); g = S.Grid(N, 4.0, dev)
    f = S.Flow(g, S.blobs(g, *(q[None] for q in ic["w"])), ic["Gamma"] / 2000)
    m = M.Meter(g, 30.0, 30.0, ic["X0"].mean(0))
    def T(fn, n):
        fn(); sync(); t = time.time()
        for _ in range(n): fn()
        sync(); return (time.time() - t) / n * 1e3
    print(f"N {N}: step {T(lambda: f.step(cfl=0.5, t_end=99.), 5):.0f} ms, sample {T(lambda: m.sample(f), 3):.0f} ms, full {T(lambda: m.sample(f, full=True), 3):.0f} ms", end=", ", flush=True)
    w = g.curl(f.uh)
    t = time.time(); a = np.concatenate([g.phys(q)[0].cpu().numpy() for q in (f.uh, w, w)]).astype(np.float16); p = tempfile.mktemp(suffix=".npy"); np.save(p, a)
    t1 = time.time(); cores.core_job(p, 4.0, ic["sigma"], ic["Gamma"], 1.0, ic["sigma"]); print(f"hand-over {1e3*(t1-t):.0f} ms, core job {1e3*(time.time()-t1):.0f} ms", flush=True)
