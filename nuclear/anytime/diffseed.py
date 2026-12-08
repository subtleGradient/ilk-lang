"""Score-based (diffusion) seeds for the M05 alpha-centre search. Provenance: OURS.

Training data: only configurations our own v1/v2 searches produced (fit endpoints in
nuclear/theory/results/alpha-shape-gen-*), with their M05 E_LOCV4. No experimental data.

Model. The score is minus the gradient of a learned invariant energy
    U_sigma(x) = sum_b theta_b(sigma, n) B_b(x),
with B_b pair radial-basis sums and triplet (two-bond, bond-angle) sums. That makes the
score exactly equivariant to permutation, rotation and translation (an EGNN-like message
form restricted to radial/angular messages). Because the score is linear in theta,
denoising score matching per noise level is a weighted ridge regression with a closed form.
Sampling is annealed Langevin (Song & Ermon 2019) in the centre-of-mass-free subspace,
finished with a Tweedie denoise.

Leave-one-count-out: `propose --holdout n` trains on exposed counts {4..8} minus n only.
"""

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RESULTS = ROOT / "nuclear/theory/results"
MACHINES = ROOT / "nuclear/theory/machines"
COUNTS = (4, 5, 6, 7, 8)  # exposed, leave-one-out panel; 9+ never used here

PAIR_MU = np.arange(0.0, 7.01, 0.5)
PAIR_W = 0.5
TRI_NU = np.array([2.2, 2.9, 3.6])
TRI_W = 0.5
TRI_L = 4  # cos^0..cos^3
SIGMAS = np.geomspace(4.0, 0.05, 16)


# ---------------------------------------------------------------- data
def training_set(counts, temperature=2.0):
    """Fit endpoints (points + evaluation) of our searches; pilot/initial seeds excluded."""
    files = sorted(RESULTS.glob("alpha-shape-gen-*.jsonl")) + sorted(RESULTS.glob("alpha-shape-gen-v2-*/seeds-*.jsonl"))
    rows = []
    for f in files:
        lines = [json.loads(s) for s in f.read_text().splitlines()]
        if lines[0].get("mode") != "search":
            continue
        for r in lines:
            if r.get("count") in counts and "points" in r and "evaluation" in r:
                rows.append((r["count"], np.array(r["points"]), r["evaluation"]["E_LOCV4"], f.name))
    data = []
    for n in counts:
        sub = [r for r in rows if r[0] == n]
        if not sub:
            continue
        e = np.array([r[2] for r in sub])
        w = np.exp(-(e - e.min()) / temperature)
        w /= w.sum()  # each count contributes equal total weight
        for (c, p, en, name), wi in zip(sub, w):
            data.append(dict(n=c, x=p - p.mean(0), E=en, w=wi, src=name))
    return data


# ---------------------------------------------------------------- features
def _geometry(x):
    d = x[:, None, :, :] - x[:, :, None, :]          # d[b,i,j] = x_j - x_i
    r = np.linalg.norm(d, axis=-1)
    n = x.shape[1]
    eye = np.eye(n, dtype=bool)
    rs = np.where(eye, 1.0, r)
    e = d / rs[..., None]
    e[:, eye] = 0.0
    return r, rs, e, eye


def features(x, grad=True):
    """x: (B,n,3). Returns B (B,D) and dB/dx (B,D,n,3)."""
    r, rs, e, eye = _geometry(x)
    out, gout = [], []
    # pairs: B_k = sum_{i<j} phi_k(r_ij)
    t = (r[..., None] - PAIR_MU) / PAIR_W
    phi = np.exp(-0.5 * t * t)
    phi[:, eye] = 0.0
    # long-range confinement: sum r^2 and sum r (the large-sigma score is harmonic)
    phi = np.concatenate([phi, (r * r)[..., None], r[..., None]], axis=-1)
    phi[:, eye] = 0.0
    out.append(0.5 * phi.sum((1, 2)))
    if grad:
        dphi = np.concatenate([-t / PAIR_W * phi[..., :-2], 2 * r[..., None], np.ones_like(r)[..., None]], axis=-1)
        dphi[:, eye] = 0.0
        # dB/dx_m = sum_j dphi(r_mj) * (x_m - x_j)/r = -sum_j dphi e[m,j]
        gout.append(-np.einsum("bmjk,bmjc->bkmc", dphi, e))
    # triplets: B_{a,l} = sum_i sum_{j<k} g_a(r_ij) g_a(r_ik) cos^l(jik)
    C = np.einsum("bijc,bikc->bijk", e, e)
    for nu in TRI_NU:
        s = (r - nu) / TRI_W
        g = np.exp(-0.5 * s * s)
        g[:, eye] = 0.0
        gp = -s / TRI_W * g
        gp[:, eye] = 0.0
        GG = g[:, :, :, None] * g[:, :, None, :]       # (b,i,j,k)
        n = x.shape[1]
        offd = ~np.eye(n, dtype=bool)
        GG = GG * offd[None, None]
        for ell in range(TRI_L):
            P = C ** ell
            out.append(0.5 * (GG * P).sum((1, 2, 3)))
            if not grad:
                continue
            Pp = ell * C ** (ell - 1) if ell else np.zeros_like(C)
            A = gp[:, :, :, None] * g[:, :, None, :] * P * offd   # (b,i,j,k)
            Bc = GG * Pp
            # v_ijk = A e_ij + Bc (e_ik - C e_ij)/r_ij
            v = (np.einsum("bijk,bijc->bijc", A - Bc * C / rs[..., None], e)
                 + np.einsum("bijk,bikc->bijc", Bc / rs[..., None], e))
            gout.append((np.einsum("bimc->bmc", v) - np.einsum("bmjc->bmc", v))[:, None])
    F = np.concatenate([o[:, None] if o.ndim == 1 else o for o in out], axis=1)
    if not grad:
        return F
    return F, np.concatenate(gout, axis=1)


def design(nvals, F_or_G, conditioning):
    """Count conditioning: theta = theta0 + theta1*(n-6)/2 when 'linear'."""
    if conditioning == "none":
        return F_or_G
    z = ((np.asarray(nvals) - 6.0) / 2.0).reshape((-1,) + (1,) * (F_or_G.ndim - 1))
    return np.concatenate([F_or_G, F_or_G * z], axis=1)


# ---------------------------------------------------------------- training
def _noisy(data, sigma, reps, rng):
    by_n = {}
    for d in data:
        by_n.setdefault(d["n"], []).append(d)
    out = []
    for n, items in by_n.items():
        x0 = np.repeat(np.stack([d["x"] for d in items]), reps, axis=0)
        w = np.repeat([d["w"] for d in items], reps) / reps
        eps = rng.normal(size=x0.shape)
        eps -= eps.mean(1, keepdims=True)
        out.append((n, x0 + sigma * eps, eps, w))
    return out


def fit(data, conditioning="linear", ridge=1e-3, reps=16, seed=0):
    rng = np.random.default_rng(seed)
    thetas = []
    for sigma in SIGMAS:
        AtA, Atb = 0, 0
        for n, xt, eps, w in _noisy(data, sigma, reps, rng):
            _, G = features(xt)
            G = design(np.full(len(xt), n), G, conditioning)  # (B,D,n,3)
            A = sigma * G.reshape(len(xt), G.shape[1], -1)    # sigma*grad U ~ eps
            b = eps.reshape(len(xt), -1)
            AtA = AtA + np.einsum("bdk,bek,b->de", A, A, w)
            Atb = Atb + np.einsum("bdk,bk,b->d", A, b, w)
        D = AtA.shape[0]
        scale = np.trace(AtA) / D
        thetas.append(np.linalg.solve(AtA + ridge * scale * np.eye(D), Atb))
    return np.array(thetas)


def dsm_loss(theta, data, conditioning, reps=16, seed=1):
    rng = np.random.default_rng(seed)
    total = 0.0
    for sigma, th in zip(SIGMAS, theta):
        for n, xt, eps, w in _noisy(data, sigma, reps, rng):
            _, G = features(xt)
            G = design(np.full(len(xt), n), G, conditioning)
            res = sigma * np.einsum("bdmc,d->bmc", G, th) - eps
            total += float((w * (res ** 2).sum((1, 2))).sum())
    return total / len(SIGMAS)


def select_model(data, counts):
    """Inner leave-one-count-out on denoising loss only (no M05, no held-out count)."""
    grid = [(c, l) for c in ("none", "linear") for l in (1e-4, 1e-3, 1e-2)]
    scores = {}
    for cond, lam in grid:
        loss = 0.0
        for m in counts:
            tr = [d for d in data if d["n"] != m]
            te = [d for d in data if d["n"] == m]
            loss += dsm_loss(fit(tr, cond, lam, reps=4), te, cond, reps=4)
        scores[f"{cond}:{lam:g}"] = loss / len(counts)
    best = min(scores, key=scores.get)
    cond, lam = best.split(":")
    return cond, float(lam), scores


# ---------------------------------------------------------------- sampling
def score(theta_s, x, n, conditioning):
    _, G = features(x)
    G = design(np.full(len(x), n), G, conditioning)
    return -np.einsum("bdmc,d->bmc", G, theta_s)


def sample(theta, n, count, conditioning, steps=80, eta=0.05, seed=0):
    rng = np.random.default_rng([307, n, seed])
    x = rng.normal(size=(count, n, 3)) * SIGMAS[0]
    x -= x.mean(1, keepdims=True)
    for sigma, th in zip(SIGMAS, theta):
        alpha = eta * sigma ** 2
        for _ in range(steps):
            z = rng.normal(size=x.shape)
            z -= z.mean(1, keepdims=True)
            x = x + 0.5 * alpha * score(th, x, n, conditioning) + np.sqrt(alpha) * z
    x = x + SIGMAS[-1] ** 2 * score(theta[-1], x, n, conditioning)
    return x - x.mean(1, keepdims=True)


def learned_energy(theta_s, x, n, conditioning):
    F = features(x, grad=False)
    return design(np.full(len(x), n), F, conditioning) @ theta_s


# ---------------------------------------------------------------- M05 hooks
def m05(fast_receipt):
    sys.path.insert(0, str(MACHINES))
    import m05final_tournament as audit
    from alpha_shape_gen import evaluate

    audit._init()
    backend = "upstream-python"
    if fast_receipt:
        from alpha_shape_gen_fast import checked_attach
        backend = checked_attach(Path(fast_receipt))
    return evaluate, backend


def pair_signature(x):
    r = np.linalg.norm(x[:, None] - x[None], axis=-1)
    return np.sort(r[np.triu_indices(len(x), 1)])


def propose(args):
    t0 = time.monotonic()
    n = args.holdout
    if n not in COUNTS:
        raise SystemExit("holdout must be an exposed count in 4..8")
    train_counts = [c for c in COUNTS if c != n]
    data = training_set(train_counts)
    cond, lam, scores = select_model(data, train_counts)
    theta = fit(data, cond, lam)
    t_fit = time.monotonic() - t0
    xs = sample(theta, n, args.samples, cond, seed=args.seed)
    t_sample = time.monotonic() - t0 - t_fit
    U = learned_energy(theta[-1], xs, n, cond)
    rec = dict(holdout=n, train_counts=train_counts, n_train=len(data), conditioning=cond, ridge=lam,
               inner_dsm=scores, fit_s=t_fit, sample_s=t_sample, samples=args.samples,
               nn_dist=[float(pair_signature(x)[0]) for x in xs])
    if args.dry:
        sig = np.array([pair_signature(x) for x in xs])
        # Diagnostics compare with TRAINING counts only; the held-out count's data is never read.
        train_rg = {c: round(float(np.sqrt((max((d for d in data if d["n"] == c), key=lambda d: d["w"])["x"] ** 2)
                                           .sum(1).mean())), 3) for c in train_counts}
        print(json.dumps(dict(cond=cond, lam=lam, scores=scores, fit_s=t_fit, sample_s=t_sample,
                              n_train=len(data), nn=np.percentile(sig[:, 0], [5, 50, 95]).round(3).tolist(),
                              rg=np.percentile(np.sqrt((xs ** 2).sum(2).mean(1)), [5, 50, 95]).round(3).tolist(),
                              train_best_rg=train_rg, mean_sig=sig.mean(0).round(2).tolist())))
        return
    # Screening is counted as search cost. Grid 10 = v2's first optimization order.
    evaluate, backend = m05(args.fast_receipt)
    sys.path.insert(0, str(MACHINES))
    import alpha_shape_gen_v2 as v2
    t1 = time.monotonic()
    E = []
    for x in xs:
        try:
            E.append(evaluate(x, 10)["E_LOCV4"])
        except (ArithmeticError, np.linalg.LinAlgError):
            E.append(float("inf"))
    E = np.array(E)
    t_screen = time.monotonic() - t1
    v2E = [evaluate(v2.start_points(n, i), 10)["E_LOCV4"] for i in range(8)]
    order = np.argsort(E)
    chosen = []
    for i in order:
        if not np.isfinite(E[i]):
            break
        if all(np.sqrt(np.mean((pair_signature(xs[i]) - pair_signature(xs[j])) ** 2)) > 0.15 for j in chosen):
            chosen.append(int(i))
        if len(chosen) == args.keep:
            break
    rec.update(backend=backend, screen_s=t_screen, screen_evals=len(xs), E10_samples=E.tolist(),
               U_samples=U.tolist(), v2_seed_E10=v2E, chosen=chosen,
               chosen_E10=E[chosen].tolist(), proposals=[xs[i].tolist() for i in chosen],
               wall_s=time.monotonic() - t0)
    args.out.write_text(json.dumps(rec, allow_nan=False if np.isfinite(E).all() else True) + "\n")
    print(json.dumps({k: rec[k] for k in ("holdout", "conditioning", "ridge", "chosen_E10", "v2_seed_E10", "wall_s")}))


def screen(args):
    """No-learning comparator: same screening budget over frozen-v2 seeds 0..samples-1."""
    t0 = time.monotonic()
    n = args.holdout
    evaluate, backend = m05(args.fast_receipt)
    import alpha_shape_gen_v2 as v2
    xs = np.array([v2.start_points(n, i) for i in range(args.samples)])
    E = []
    for x in xs:
        try:
            E.append(evaluate(x, 10)["E_LOCV4"])
        except (ArithmeticError, np.linalg.LinAlgError):
            E.append(float("inf"))
    E = np.array(E)
    chosen = []
    for i in np.argsort(E):
        if all(np.sqrt(np.mean((pair_signature(xs[i]) - pair_signature(xs[j])) ** 2)) > 0.15 for j in chosen):
            chosen.append(int(i))
        if len(chosen) == args.keep:
            break
    rec = dict(holdout=n, method="v2-seed screen", backend=backend, screen_evals=len(xs), E10_samples=E.tolist(),
               chosen=chosen, chosen_E10=E[chosen].tolist(), proposals=[xs[i].tolist() for i in chosen],
               wall_s=time.monotonic() - t0)
    args.out.write_text(json.dumps(rec) + "\n")
    print(json.dumps({k: rec[k] for k in ("holdout", "chosen", "chosen_E10", "wall_s")}))


def search(args):
    """Exact v2 protocol (alpha_shape_gen.main --method v2) from a diffusion proposal."""
    sys.path.insert(0, str(MACHINES))
    import alpha_shape_gen as asg
    import alpha_shape_gen_v2 as v2
    prop = json.loads(args.proposals.read_text())
    n = prop["holdout"]
    pts = [np.array(p) for p in prop["proposals"]]
    v2.start_points = lambda count, seed: pts[seed]
    v2.family = lambda seed: "diffseed"
    sys.argv = ["alpha_shape_gen.py", "search", str(args.out), "--method", "v2", "--counts", str(n),
                "--first-restart", str(args.index), "--restarts", "1"]
    if args.fast_receipt:
        sys.argv += ["--fast-receipt", str(args.fast_receipt)]
    asg.main()
    # Fine checks with the frozen pool rule (counted as cost).
    import alpha_shape_gen_pool as pool
    rows = [json.loads(s) for s in args.out.read_text().splitlines()]
    endpoints = {}
    for i, row in enumerate(rows):
        if "accepted" in row:
            fitrow = rows[i - 1]
            endpoints = dict(status="needs_grid_check", points=fitrow["points"], fit_grid=fitrow["grid"],
                             fit=fitrow["evaluation"], checks=[dict(grid=row["checked_grid"], **row["accepted"])])
    t = time.monotonic()
    if endpoints:
        pool.check_endpoint(endpoints, n, asg.evaluate)
    else:
        endpoints = dict(status="local_failure")
    endpoints["fine_check_s"] = time.monotonic() - t
    endpoints["fine_check_evals"] = max(0, len(endpoints.get("checks", [])) - 1)
    args.out.with_suffix(".fine.json").write_text(json.dumps(endpoints) + "\n")
    print(n, args.index, endpoints["status"], endpoints.get("E_LOCV4"))


def selftest(args):
    rng = np.random.default_rng(0)
    x = rng.normal(size=(2, 6, 3)) * 2
    F, G = features(x)
    h = 1e-6
    num = np.zeros_like(G)
    for m in range(6):
        for c in range(3):
            xp, xm = x.copy(), x.copy()
            xp[:, m, c] += h
            xm[:, m, c] -= h
            num[:, :, m, c] = (features(xp, False) - features(xm, False)) / (2 * h)
    R = np.linalg.qr(rng.normal(size=(3, 3)))[0]
    perm = rng.permutation(6)
    inv = np.abs(features(x[:, perm] @ R.T + 1.3, False) - F).max()
    print("grad err", float(np.abs(num - G).max() / np.abs(G).max()), "invariance err", float(inv))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("propose")
    p.add_argument("--holdout", type=int, required=True)
    p.add_argument("--samples", type=int, default=128)
    p.add_argument("--keep", type=int, default=4)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--fast-receipt")
    p.add_argument("--dry", action="store_true", help="train+sample only; no M05")
    p.add_argument("out", type=Path)
    s = sub.add_parser("search")
    s.add_argument("proposals", type=Path)
    s.add_argument("--index", type=int, required=True)
    s.add_argument("--fast-receipt")
    s.add_argument("out", type=Path)
    q = sub.add_parser("screen")
    q.add_argument("--holdout", type=int, required=True)
    q.add_argument("--samples", type=int, default=128)
    q.add_argument("--keep", type=int, default=4)
    q.add_argument("--fast-receipt")
    q.add_argument("out", type=Path)
    sub.add_parser("selftest")
    a = ap.parse_args()
    if getattr(a, "out", None):
        a.out.parent.mkdir(parents=True, exist_ok=True)
    dict(propose=propose, screen=screen, search=search, selftest=selftest)[a.cmd](a)


if __name__ == "__main__":
    main()
