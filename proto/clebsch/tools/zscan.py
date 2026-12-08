"""zscan: does the cavitation load (zeta) keep a Q=1 knot from unwinding on a coarse lattice? float64 reference,
arrested Newton flow; prints E/NORM, Hopf charge, the largest neighbour chord and the peak load per lap."""
import sys, time
sys.path.insert(0, __file__.rsplit("/tools/", 1)[0] + "/ref")
import numpy as np
import spec as S
N, h, Q, zeta = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
laps = int(sys.argv[5]) if len(sys.argv) > 5 else 12
n = S.init(N, h, Q, 0, 1.2)
e, s, q = S.density(n, h, 0, 0)
if zeta * s.max() >= 1:                      # start below cavitation: widen the knot until the peak load fits
    R = 1.2
    while zeta * S.density(n, h, 0, 0)[1].max() >= 0.9:
        R *= 1.1; n = S.init(N, h, Q, 0, R)
    print(f"zeta={zeta}: initial R widened to {R:.2f}")
v = np.zeros_like(n); E = None; dt = 0.005; t = time.time()
for lap in range(laps):
    n, v, E, dt = S.flow(n, v, h, zeta, 0.0, dt, 50, E)
    o = S.observe(n, h, zeta, 0.0)
    d = np.sqrt(((n[:, 1:] - n[:, :-1]) ** 2).sum(0)).max()
    print(f"zeta={zeta} lap {lap} {time.time()-t:5.0f}s E/NORM {o['E_norm']:.4f} Q {o['Q']:.3f} chord {d:.3f} "
          f"load {o['load_max']:.3f} r {o['r_rms']:.3f} dt {dt:.4f}", flush=True)
