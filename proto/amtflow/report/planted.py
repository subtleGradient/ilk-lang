"""Planted stratum evidence for the rule tests and the SYNTHETIC fallback verdicts (random, labelled by the caller)."""
from __future__ import annotations

import numpy as np

try:
    from . import schema as S
    from . import verdicts as V
except ImportError:
    import schema as S
    import verdicts as V

GRIDS = [144, 192, 256]
T = np.arange(0, 20.0001, 0.05)
CONTROLS = {k: True for k in ["chaos", "ladder", "swaps", "mirror", "seeds", "negative_control"]}
SIGN = {"H": 1.0, "Wr": -1.0, "as_min": 1.0}


def smooth_noise(rng, n_seeds):
    """Seed-to-seed chaos: a random smooth curve per seed, growing with t (0 at t = 0, ~1 at t = 20)."""
    k = np.arange(1, 6)
    a = rng.normal(0, 1, (n_seeds, len(k))) / k
    ph = rng.uniform(0, 2 * np.pi, (n_seeds, len(k)))
    base = (a[:, :, None] * np.sin(k[None, :, None] * T[None, None, :] / 4 + ph[:, :, None])).sum(1)
    return base / 1.5 * (T / T[-1])[None, :]


def plant(effect=0.0, chaos=0.002, shrink=0.0, seeds=8, effect_metrics=None, d_pn=None, d_same=None, seed=1,
          neg_pass=True, synthetic=False, controls=None, stratum=("M0r2000", "R1", "A1"), runs=("planted",)):
    """effect: ln(p/n) planted on effect_metrics (all primary scalars by default); chaos: amplitude of seed-to-seed
    log noise; shrink: an extra p-only log effect of size shrink * (144/N)^2 (discretisation, vanishes as N grows)."""
    rng = np.random.default_rng(seed)
    metrics = S.PRIMARY_SCALARS
    em = set(effect_metrics or metrics)
    # the same seeds' chaos at every grid (a seed fixes the perturbation), fresh per metric and kind
    noise = {(m, k): smooth_noise(rng, seeds) for m in metrics for k in ("p", "n", "p'", "n'")}
    res = []
    for N in GRIDS:
        disc = 0.002 * (144 / N) ** 2                      # monotone discretisation error, converged
        under = shrink * (144 / N) ** 2
        p, n, same, num, mir = {}, {}, {}, {}, {}
        for i, m in enumerate(metrics):
            base = SIGN.get(m, 1.0) * (1 + i) * (1 + 0.1 * np.sin(T / 3))
            e = effect if m in em else 0.0
            p[m] = base[None] * np.exp(e + under + disc + chaos * noise[(m, "p")])
            n[m] = base[None] * np.exp(disc + chaos * noise[(m, "n")])
            pp = base[None] * np.exp(e + under + disc + chaos * noise[(m, "p'")])
            nn = base[None] * np.exp(disc + chaos * noise[(m, "n'")])
            same[m] = np.concatenate([np.log(p[m] / pp), np.log(n[m] / nn)])
            num[m] = np.full(len(T), disc * 0.1)
            mir[m] = np.full(len(T), 1e-6)
        dpn = d_pn if d_pn is not None else 0.02 + abs(effect) * 0.5 + under
        ds = d_same if d_same is not None else 0.02
        D = {"D_sh": {"pn": np.full(len(T), dpn) * (T / 20 + 0.5), "pp": np.full(len(T), ds) * (T / 20 + 0.5),
                      "nn": np.full(len(T), ds) * (T / 20 + 0.5), "num": np.full(len(T), 0.005)}}
        life = [(20.0, True)] * seeds
        res.append(V.Res(N, T, p, n, same, num, mir, D, life, life))
    ev = V.StratumEvidence(stratum=tuple(stratum), res=res, horizon=20.0, controls=dict(controls or CONTROLS),
                           negative_control_pass=neg_pass, synthetic=synthetic, runs=list(runs))
    return V.finish_evidence(ev)
