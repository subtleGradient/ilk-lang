"""smoke: relax one charge on one grid with the float64 reference, printing observables per lap."""
import sys, time
sys.path.insert(0, __file__.rsplit("/tools/", 1)[0] + "/ref")
import numpy as np
import spec as S

N, h, Q, R = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
zeta, gamma = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (0.0, 0.0)
laps, seed = (int(sys.argv[7]), int(sys.argv[8])) if len(sys.argv) > 8 else (10, 0)
n = S.init(N, h, Q, seed, R)
v = np.zeros_like(n); E = None; dt = 0.02; t = time.time()
print("init", {k: round(x, 4) for k, x in S.observe(n, h, zeta, gamma).items()}, flush=True)
for lap in range(laps):
    n, v, E, dt = S.flow(n, v, h, zeta, gamma, dt, 200, E)
    print(lap, round(time.time() - t, 1), round(dt, 4), {k: round(x, 4) for k, x in S.observe(n, h, zeta, gamma).items()}, flush=True)
