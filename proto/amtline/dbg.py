import sys, numpy as np
sys.path[:0]=["amtline","amtline.ilk","amtflow/shatter","amtstream"]
import hooks, lines
core = hooks._core1d()
L = core.Law(broken="Y"); a0 = 137.04
s = core.Run(L, a0, N=600, n0=40, rout=1000.0, gamma_factor=0.5, strict=False)
law = np.array([[L.pc, L.de, L.tresca_k, L.heal, L.tr, L.place, L.mu, L.alpha, 1.0, L.cl]], np.float32)
geo = np.array([[a0, 0.5]], np.float32); ro = np.array([1000.0], np.float32)
T = 2 * np.pi * a0 / s.uw
for nst in (1, 2, 5, 20, 100):
    tm = np.array([0.0, 1e9], np.float32)
    r, st = lines.call_crun((law, geo, ro, tm), 1, 600, 40, 2, (0, 0, 0, 0, 0), nst - 1, regularized=True)
    s = core.Run(L, a0, N=600, n0=40, rout=1000.0, gamma_factor=0.5, strict=False)
    for _ in range(nst): s.step()
    print(nst, "native steps", r[0, 2, 0], "t", r[0, 1, 0], "oracle t", s.t, "dt oracle", s.dt(0.4), "G native", r[0,1,2], "G oracle", s.l[0] / s.G0, "a", r[0,1,1], s.r[0])
