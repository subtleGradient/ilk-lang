"""Energy Minimization Search (EMS) seeds for the M05 alpha-centre search. Provenance: OURS, written from the paper
(arXiv:2612.07853, Eqs. 2-6); the plan and its verdict rule are .tasks/task-ems-fit.md.

  emsseed.py sample --holdout N OUT.json     train without count N, propose centre clouds (needs torch; no M05)
  emsseed.py screen --count N --arm ems|screen [--samples S.json] --fast-receipt R OUT.json
                                             128 M05 energies at Euler order 10, keep the lowest diverse starts
  emsseed.py search STARTS.json --index I --fast-receipt R OUT.jsonl     one unchanged v3 start + frozen fine check
  emsseed.py batch DIR --fast-receipt R --jobs J N:ARM:K ...             the searches of several STARTS files

What differs from diffseed.py: one landscape for the whole search instead of 16 noise levels. The energy is
E(x) = sum_i z_i^2 / 2, with z_i an MLP of centre i's own surroundings (the paper's squared-norm energy, summed over
local pieces), so it is invariant to rotation, translation and relabelling, and applies to any number of centres.
"""
import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MACHINES = HERE.parent / "theory/machines"
sys.path[:0] = [str(HERE), str(MACHINES)]
import diffseed  # noqa: E402  (training set and pair signature; nothing of its model)

COUNTS = (4, 5, 6, 7, 8, 9)
BUDGET = 128        # M05 energies each arm may spend on choosing starts
DIVERSE = 0.15      # fm, as diffseed


# ---------------------------------------------------------------- model and training (torch)
def build(torch, centres, spread):
    nn = torch.nn
    mu = torch.cat([torch.arange(0, 7.01, 0.5), torch.arange(8, 16.1, 1.0)])
    width = torch.cat([torch.full((15,), 0.5), torch.full((9,), 1.0)])
    nu = torch.tensor([2.2, 2.9, 3.6])

    class Block(nn.Module):
        def __init__(self, d, h):
            super().__init__()
            self.norm = nn.LayerNorm(d, elementwise_affine=False)
            self.f = nn.Sequential(nn.SiLU(), nn.Linear(d, h), nn.SiLU(), nn.Linear(h, h), nn.SiLU(), nn.Linear(h, d))

        def forward(self, x):
            return x + self.f(self.norm(x))

    class Energy(nn.Module):
        def __init__(self, d=128, blocks=3):
            super().__init__()
            for k, v in dict(mu=mu, width=width, nu=nu).items():
                self.register_buffer(k, v)
            self.register_buffer("mean", torch.zeros(len(mu) + 14))
            self.register_buffer("std", torch.ones(len(mu) + 14))
            self.net = nn.Sequential(nn.Linear(len(mu) + 14, d), *[Block(d, 2 * d) for _ in range(blocks)],
                                     nn.Linear(d, 1))

        def local(self, u):
            """u [B,n,3] in units of `spread`: each centre's surroundings, [B,n,D]."""
            x = u * spread
            n = x.shape[1]
            off = ~torch.eye(n, dtype=torch.bool, device=x.device)
            d = x[:, None] - x[:, :, None]
            r = torch.sqrt((d * d).sum(-1) + 1e-8)
            pair = torch.exp(-0.5 * ((r[..., None] - self.mu) / self.width) ** 2) * off[..., None]
            e = d / r[..., None]
            cos = torch.einsum("bijc,bikc->bijk", e, e)
            g = torch.exp(-2 * (r[..., None] - self.nu) ** 2) * off[..., None]
            tri = [0.5 * torch.einsum("bija,bika,bijk->bia", g, g, cos ** l * off) for l in range(4)]
            out = torch.sqrt(((x - x.mean(1, keepdim=True)) ** 2).sum(-1, keepdim=True) + 1e-8)
            return torch.cat([pair.sum(2), *tri, out / spread, (out / spread) ** 2], -1)

        def forward(self, u):
            z = self.net((self.local(u) - self.mean) / self.std).squeeze(-1)
            return 0.5 * (z * z).sum(-1)

    return Energy()


def force(torch, model, u, graph=False):
    u = u.detach().requires_grad_(True)
    energy = model(u)
    return energy, torch.autograd.grad(energy.sum(), u, create_graph=graph)[0]


def align(torch, x, eps, rounds=3):
    """Relabel and rotate (or reflect) each shape onto its noise cloud. It is the same shape, so the same answer; the
    pairing only stops the target from averaging over orientations and labels. Ours, not in the paper."""
    from scipy.optimize import linear_sum_assignment

    turn = torch.linalg.qr(torch.randn(len(x), 3, 3, device=x.device))[0]
    x = x @ turn
    for _ in range(rounds):
        cost = torch.cdist(eps, x).square().cpu().numpy()
        order = torch.tensor(np.stack([linear_sum_assignment(c)[1] for c in cost]), device=x.device)
        x = torch.gather(x, 1, order[..., None].expand(-1, -1, 3))
        a, _, b = torch.linalg.svd(x.transpose(1, 2) @ eps)
        x = x @ a @ b
    return x


def train(torch, data, counts, args, device):
    centred = {n: [d for d in data if d["n"] == n] for n in counts}
    spread = float(np.sqrt(np.mean([np.average([(d["x"] ** 2).mean() for d in c], weights=[d["w"] for d in c])
                                    for c in centred.values()])))
    sets = {n: (torch.tensor(np.stack([d["x"] for d in c]) / spread, dtype=torch.float32, device=device),
                torch.tensor([d["w"] for d in c], dtype=torch.float32, device=device),
                torch.tensor([d["E"] for d in c], dtype=torch.float32, device=device)) for n, c in centred.items()}
    model = build(torch, counts, spread).to(device)

    def corrupt(u, eps, gamma):
        return gamma * u + (1 - gamma) * eps

    def draw(n, size):
        x, w, energy = sets[n]
        i = torch.multinomial(w, size, replacement=True)
        eps = torch.randn(size, n, 3, device=device)
        eps = eps - eps.mean(1, keepdim=True)
        return align(torch, x[i], eps) if args.align else x[i], energy[i], eps, torch.rand(size, 1, 1, device=device)

    def negative(n, u, energy):
        """Wrong answers: one centre knocked out of place, or an endpoint at least 1 MeV higher."""
        bad = u.clone()
        rows = torch.arange(len(u), device=device)
        bad[rows, torch.randint(n, (len(u),), device=device)] += torch.randn(len(u), 3, device=device) * args.knock
        x, _, e = sets[n]
        j = torch.randint(len(x), (len(u),), device=device)
        use = (e[j] > energy + 1) & (torch.rand(len(u), device=device) < 0.5)
        bad = torch.where(use[:, None, None], x[j], bad)
        return bad - bad.mean(1, keepdim=True)

    with torch.no_grad():
        feats = torch.cat([model.local(corrupt(u, eps, g)).flatten(0, 1) for u, _, eps, g in
                           (draw(n, 4096) for n in counts)])
        model.mean.copy_(feats.mean(0))
        model.std.copy_(feats.std(0) + 1e-3)
    ema = {k: v.detach().clone() for k, v in model.state_dict().items()}
    opt = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.01)
    log = []
    for step in range(args.steps):
        for group in opt.param_groups:
            group["lr"] = args.lr * min(1, (step + 1) / 500) * (0.5 + 0.5 * np.cos(np.pi * step / args.steps))
        total = match = rank = 0.0
        for n in counts:
            u, energy, eps, gamma = draw(n, args.batch)
            e_pos, grad = force(torch, model, corrupt(u, eps, gamma), graph=True)
            target = args.lam * (1 - gamma) * (eps - u)                              # Eq. 3
            l_match = ((grad - target) ** 2).mean()
            l_rank = 0.0
            if args.beta:
                e_neg = model(corrupt(negative(n, u, energy), eps, gamma))            # same noise and gamma, Eq. 4
                l_rank = torch.nn.functional.softplus(e_pos - e_neg).mean()
            total = total + (l_match + args.beta * l_rank) / len(counts)
            match += float(l_match.detach()) / len(counts)
            rank += float(l_rank) / len(counts)
        opt.zero_grad(set_to_none=True)
        total.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 10.0)
        opt.step()
        with torch.no_grad():
            for k, v in model.state_dict().items():
                ema[k].lerp_(v, 0.002)
        if (step + 1) % max(1, args.steps // 10) == 0:
            log.append(dict(step=step + 1, match=match, rank=rank))
            print(log[-1], flush=True)
    model.load_state_dict(ema)
    return model.eval(), spread, log


def descend(torch, model, n, count, args, device):
    u = torch.randn(count, n, 3, device=device)
    u = u - u.mean(1, keepdim=True)
    for _ in range(args.descent):
        u = (u - args.eta * force(torch, model, u)[1]).detach()                       # Eq. 6
        if args.heat:                                                                # Eq. 7, at temperature `heat`
            kick = torch.randn_like(u)
            u = u + (2 * args.eta * args.heat) ** 0.5 * (kick - kick.mean(1, keepdim=True))
    return u, model(u).detach()


def sample(args):
    import torch

    began = time.monotonic()
    torch.manual_seed(args.seed)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    counts = [n for n in range(4, 9) if n != args.holdout]
    data = diffseed.training_set(counts)
    if args.model and args.model.exists():
        saved = torch.load(args.model, map_location=device, weights_only=True)
        if saved["counts"] != counts:
            raise SystemExit("that model was trained for another held-out count")
        spread, log = saved["spread"], saved["log"]
        model = build(torch, counts, spread).to(device)
        model.load_state_dict(saved["state"])
        model.eval()
    else:
        model, spread, log = train(torch, data, counts, args, device)
        if args.model:
            torch.save(dict(state=model.state_dict(), spread=spread, log=log, counts=counts), args.model)
    trained = time.monotonic() - began
    u, energy = descend(torch, model, args.holdout, args.draws, args, device)
    # Keep BUDGET candidates by learned energy, skipping repeats of one shape: the energy costs no M05 evaluation.
    x = (u * spread).double().cpu().numpy()
    energy = energy.cpu().numpy()
    good = [i for i in np.argsort(energy) if np.isfinite(x[i]).all()]
    kept, sigs = [], []
    for i in good:
        sig = diffseed.pair_signature(x[i])
        if not sigs or np.sqrt(((np.array(sigs) - sig) ** 2).mean(1)).min() > args.repeat:
            kept.append(int(i))
            sigs.append(sig)
        if len(kept) == BUDGET:
            break
    distinct = len(kept)
    kept += [int(i) for i in good if i not in set(kept)][:BUDGET - distinct]
    record = dict(holdout=args.holdout, train_counts=counts, n_train=len(data), spread=spread, device=device,
                  torch=torch.__version__, parameters=sum(p.numel() for p in model.parameters()), log=log,
                  options={k: v for k, v in vars(args).items() if k not in ("out", "run", "model")}, distinct=distinct,
                  train_s=trained, wall_s=time.monotonic() - began, learned=energy[kept].tolist(),
                  nearest=np.percentile([diffseed.pair_signature(x[i])[0] for i in kept], [5, 50, 95]).tolist(),
                  samples=x[kept].tolist())
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(record) + "\n")
    print({k: record[k] for k in ("holdout", "distinct", "nearest", "train_s", "wall_s")}, flush=True)


# ---------------------------------------------------------------- M05 side (numpy)
def attach(receipt):
    import fastsearch
    from alpha_shape_gen_fast import checked_attach

    fastsearch.setup()
    return checked_attach(receipt)


def screen(args):
    began = time.monotonic()
    backend = attach(args.fast_receipt)
    from alpha_shape_gen import evaluate
    from alpha_shape_gen_v2 import start_points
    from m05final_common import env_info

    if args.arm == "ems":
        source = json.loads(args.samples.read_text())
        if source["holdout"] != args.count:
            raise SystemExit("samples were trained for another held-out count")
        clouds = [np.array(p) for p in source["samples"]]
    else:
        clouds = [start_points(args.count, i) for i in range(BUDGET)]
    if len(clouds) != BUDGET:
        raise SystemExit("each arm gets exactly BUDGET candidates")

    def order10(points):
        try:
            return evaluate(points, 10)["E_LOCV4"]
        except (ArithmeticError, np.linalg.LinAlgError):
            return float("inf")

    energy = np.array([order10(p) for p in clouds])
    chosen = []
    for i in np.argsort(energy, kind="stable"):
        sig = diffseed.pair_signature(clouds[i])
        if np.isfinite(energy[i]) and all(
                np.sqrt(np.mean((sig - diffseed.pair_signature(clouds[j])) ** 2)) > DIVERSE for j in chosen):
            chosen.append(int(i))
        if len(chosen) == args.keep:
            break
    finite = np.where(np.isfinite(energy), energy, None).tolist()
    record = dict(count=args.count, arm=args.arm, backend=backend, environment=env_info(), E10=finite, chosen=chosen,
                  chosen_E10=energy[chosen].tolist(), starts=[clouds[i].tolist() for i in chosen],
                  wall_s=time.monotonic() - began)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(record) + "\n")
    print(args.count, args.arm, "kept", len(chosen), "best", round(energy.min(), 2), "median",
          round(float(np.median(energy)), 2), "kept mean", round(float(energy[chosen].mean()), 2), flush=True)


def search(args):
    began = time.monotonic()
    source = json.loads(args.starts.read_text())
    backend = attach(args.fast_receipt)
    import alpha_shape_gen_pool as pool
    import fastsearch_run as fr
    from alpha_shape_gen import evaluate
    from m05final_common import env_info

    count = source["count"]
    if count not in COUNTS:
        raise SystemExit("exposed counts only")
    fr.start_points = lambda n, i: np.array(source["starts"][i])     # the only substitution in the v3 start
    fr.family = lambda i: source["arm"]
    rows = []
    with args.out.open("w", buffering=1) as out:
        def write(**row):
            row["wall_s"] = time.monotonic() - began
            rows.append(row)
            print(json.dumps(row, allow_nan=False), file=out)

        write(environment=env_info(), backend=backend, count=count, arm=source["arm"], index=args.index,
              engine=args.engine, threads=os.getenv("M05CORE_THREADS"), load=os.getloadavg())
        fr.run_start(count, args.index, "warm", args.engine, write)
        end = dict(status="local_failure")
        for i, row in enumerate(rows):
            if "accepted" in row and row["double_max_gradient"] <= pool.CERTIFICATE:
                fit = rows[i - 1]
                end = dict(status="needs_grid_check", points=fit["points"], fit_grid=fit["grid"],
                           fit=fit["evaluation"], checks=[dict(grid=row["checked_grid"], **row["accepted"])])
        pool.check_endpoint(end, count, evaluate)
        write(complete=True)
    end.update(count=count, arm=source["arm"], index=args.index, wall_s=time.monotonic() - began,
               gradients=sum(r["fit"]["evaluations"] for r in rows if "fit" in r))
    args.out.with_suffix(".end.json").write_text(json.dumps(end) + "\n")
    print(count, source["arm"], args.index, end["status"], end.get("E_LOCV4"), round(end["wall_s"], 1), flush=True)


def batch(args):
    env = dict(os.environ, M05CORE_THREADS=str(args.threads), OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               VECLIB_MAXIMUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
    jobs = []
    for spec in args.spec:
        n, arm, k = spec.split(":")
        starts = args.dir / f"starts-{n}-{arm}.json"
        have = len(json.loads(starts.read_text())["starts"])
        jobs.append([(starts, i, args.dir / f"run-{n}-{arm}-{i:02d}.jsonl") for i in range(min(int(k), have))])
    # Interleave the arms, so a change in the host's load falls on both.
    order = [job for group in zip(*[j + [None] * (max(map(len, jobs)) - len(j)) for j in jobs]) for job in group if job]

    def run(job):
        starts, i, out = job
        if not out.with_suffix(".end.json").exists():
            cmd = [sys.executable, "-u", str(Path(__file__).resolve()), "search", str(starts), "--index", str(i),
                   "--engine", args.engine, "--fast-receipt", str(args.fast_receipt), str(out)]
            done = subprocess.run(cmd, env=env, capture_output=True, text=True)
            print(done.stdout.strip() or done.stderr[-1500:], flush=True)

    with ThreadPoolExecutor(args.jobs) as threads:
        list(threads.map(run, order))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="run", required=True)
    p = sub.add_parser("sample")
    p.add_argument("--holdout", type=int, choices=COUNTS, required=True)
    for name, value in dict(steps=3000, batch=128, descent=300, draws=4096, seed=0, align=0).items():
        p.add_argument(f"--{name}", type=int, default=value)
    # lam, beta: the paper's graph-colouring values. eta * lam = 0.2: each step closes a fifth of the gap.
    for name, value in dict(lam=4.0, beta=1.0, lr=1e-3, eta=0.05, knock=1.0, repeat=0.05, heat=0.3).items():
        p.add_argument(f"--{name}", type=float, default=value)
    p.add_argument("--model", type=Path, help="trained weights: loaded when present, else written")
    p.add_argument("out", type=Path)
    p = sub.add_parser("screen")
    p.add_argument("--count", type=int, choices=COUNTS, required=True)
    p.add_argument("--arm", choices=("ems", "screen"), required=True)
    p.add_argument("--samples", type=Path)
    p.add_argument("--keep", type=int, default=16)
    p.add_argument("--fast-receipt", type=Path, required=True)
    p.add_argument("out", type=Path)
    p = sub.add_parser("search")
    p.add_argument("starts", type=Path)
    p.add_argument("--index", type=int, required=True)
    p.add_argument("--engine", default="auto")
    p.add_argument("--fast-receipt", type=Path, required=True)
    p.add_argument("out", type=Path)
    p = sub.add_parser("batch")
    p.add_argument("dir", type=Path)
    p.add_argument("--fast-receipt", type=Path, required=True)
    p.add_argument("--engine", default="auto")
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--threads", type=int, default=1)
    p.add_argument("spec", nargs="+")
    args = ap.parse_args()
    dict(sample=sample, screen=screen, search=search, batch=batch)[args.run](args)


if __name__ == "__main__":
    main()
