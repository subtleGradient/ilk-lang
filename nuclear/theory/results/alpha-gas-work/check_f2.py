"""Monte-Carlo check of PHEM overlap factors f_k^2 and normalisation (independent of the algebra).
Sample uniform points on the hypersphere of n-1 mass-weighted Jacobi 3-vectors, compute
cos(phi_ij) = |r_ij|/(sqrt2 rho), and compare <P_k(12) S_k> / <P_k(12)^2> with f_k^2."""
import sys, numpy as np
sys.path.insert(0, sys.argv[1])
from alpha_gas import phem_basis
from scipy.special import eval_jacobi
rng = np.random.default_rng(1)
for n in (3, 4, 5, 7):
    D = 3*(n-1); a, b = (D-5)/2, 0.5
    M = 400000
    # random particle positions -> remove CM -> normalise rho=1 : uniform on hypersphere of CM-free space
    x = rng.normal(size=(M, n, 3)); x -= x.mean(axis=1, keepdims=True)
    rho = np.sqrt((x**2).sum(axis=(1, 2))); x /= rho[:, None, None]
    pairs = [(i, j) for i in range(n) for j in range(i+1, n)]
    z = {p: 2*(((x[:, p[0]]-x[:, p[1]])**2).sum(-1)/2) - 1 for p in pairs}   # cos2phi = 2cos^2-1
    _, _, _, _, f2 = phem_basis(n, 5)
    out = []
    for k in range(6):
        P = {p: eval_jacobi(k, a, b, z[p]) for p in pairs}
        S = sum(P.values())
        out.append((k, np.mean(P[(0, 1)]*S)/np.mean(P[(0, 1)]**2), f2[k]))
    print(n, " ".join(f"K={2*k}: MC {m:+.3f} vs {f:+.3f}" for k, m, f in out))
