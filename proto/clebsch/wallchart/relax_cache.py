"""Relaxed placements for /live: the nearest minimum of V from every placement, computed once, offline. UNRATIFIED, OURS.

Every visitor of /live/<nuclide> would otherwise relax the same placement in the browser. This relaxes them once and writes
one small file per nuclide, which server.ts serves at /live/relaxed/<card>.json and live.worker.js loads instead of relaxing.

The relaxation is the one of dynamics/dyn.py `quench` (damped BAOAB dynamics with the spin off, gamma = 0.5 c/fm, from rest,
so the same basin), but BATCHED: many nuclides go through one tensor, padded to a common A per bucket, with the padded knots
masked out of every pair term. The forces are dyn.System.forces written with a per-nuclide kind list and a pair mask;
`--check` compares the result with dyn.quench itself. Converged nuclides leave the batch. The dynamics run in float32 on
CUDA or MPS (float64 on the CPU); the residual force and V in the file are re-evaluated in float64.

    PYG='env DYN_DEVICE=cuda nice -n 10 uv run --no-project --index https://download.pytorch.org/whl/cu126 --index-strategy unsafe-best-match --with torch==2.7.1 --with numpy --with scipy python'
    $PYG proto/clebsch/wallchart/relax_cache.py [--amax 60] [--budget 3000] [--only 4He,12C] [--force]
         [--take 0,1 --of 3]      # this host does the batches whose index mod 3 is 0 or 1 (cake, MPS, takes the rest)
         [--work 4000]            # largest batch x pairs product (memory); --h 0.02; --check 4He,6Li,12C

Order: the paper's 25 assemblies, then every zoo nuclide, by A. It resumes: an entry is skipped when its file has the current
key. `--budget` stops after that many seconds. The cache is gitignored (data/live-relaxed/).

Key = RELAX_VERSION (the constant in live.ts) : source : hash of the placement. For the paper it is the hash of
data/assemblies.json, for the zoo the `sha256_16` of the nuclide in data/zoo/best.json. A zoo round that changes a shape
therefore changes its key, and the server stops serving the old file until this script has refreshed it. When
dynamics/dyn.py changes the model (constants, wall, Pauli), bump RELAX_VERSION in live.ts.

File: {"key", "version", "card", "A", "V_placement", "V_quench", "max_force", "max_torque", "rms_shift_fm",
       "max_turn_deg", "t_relax_fm_c", "kinds": "pnnp...", "c": [x, y, z, ...] (fm, mean-centred), "q": [w, x, y, z, ...]}
"""
import hashlib
import json
import math
import os
import re
import sys
import time
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "dynamics"))
import dyn  # noqa: E402

OUT = HERE / "data" / "live-relaxed"
ASSEMBLIES = HERE / "data" / "assemblies.json"
ZOO = HERE / "data" / "zoo"
VERSION = re.search(r'RELAX_VERSION\s*=\s*"([^"]+)"', (HERE / "live.ts").read_text()).group(1)
BUCKETS = [4, 6, 8, 10, 12, 14, 16, 20, 24, 28, 32, 40, 48, 60, 80, 100, 140, 200, 400]


def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def device():
    want = os.environ.get("DYN_DEVICE")
    if want:
        return torch.device(want)
    if torch.cuda.is_available():
        return torch.device("cuda")
    if getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


# ------------------------------------------------------------------------------------------------ the batched system
class Batch:
    """B nuclides padded to A knots. kinds (B, A) in {0 = n, 1 = p}, valid (B, A) bool. Spin off (S = 0)."""

    def __init__(self, kinds, valid, dev, dt):
        self.dev, self.dt = dev, dt
        t = lambda a: torch.tensor(np.asarray(a, float), dtype=dt, device=dev)
        self.kinds = torch.tensor(kinds, device=dev)
        self.valid = torch.tensor(valid, device=dev)
        self.B, self.A = self.kinds.shape
        kc = dyn.kind_consts("off")
        tab = lambda key: t([kc[0][key], kc[1][key]])[self.kinds]
        self.M = torch.where(self.valid, tab("M"), torch.ones_like(tab("M")))
        self.I1, self.I3, self.rt, self.ds = tab("I1"), tab("I3"), tab("rt"), tab("ds")
        LOC, TAN = dyn.templates()
        self.LOC, self.TAN = t(LOC)[self.kinds], t(TAN)[self.kinds]       # (B, A, T, NS, 3)
        iu = np.triu_indices(self.A, 1)
        self.I, self.J = torch.tensor(iu[0], device=dev), torch.tensor(iu[1], device=dev)
        I, J = self.I, self.J
        mask = (self.valid[:, I] & self.valid[:, J]).to(dt)                # (B, P)
        self.mask = mask
        self.fac = self.ds[:, I] * self.ds[:, J] / (4 * math.pi * dyn.N_TAU) * mask
        self.sig2 = self.rt[:, I] ** 2 + self.rt[:, J] ** 2
        self.rsum = self.rt[:, I] + self.rt[:, J]
        self.like = (self.kinds[:, I] == self.kinds[:, J]).to(dt)
        self.pp = ((self.kinds[:, I] == 1) & (self.kinds[:, J] == 1)).to(dt) * mask
        self.kw = dyn.K_WALL / dyn.N_TAU
        self.pauli = dyn.PAULI

    def forces(self, x, R):
        """dyn.System.forces with the pair mask; -> V (B,), F (B, A, 3), tau (B, A, 3)."""
        I, J = self.I, self.J
        X = x[:, :, None, None, :] + torch.einsum("baij,batsj->batsi", R, self.LOC)
        T = torch.einsum("baij,batsj->batsi", R, self.TAN)
        Xi, Xj, Ti, Tj = X[:, I], X[:, J], T[:, I], T[:, J]
        df = Xi[:, :, :, :, None, :] - Xj[:, :, :, None, :, :]
        r2 = (df * df).sum(-1)
        u = r2 + self.sig2[:, :, None, None, None]
        d = u.sqrt()
        RE2 = dyn.R_E ** 2
        g = RE2 / (u + RE2)
        fS = g * torch.exp(-d / dyn.R_2PI) / d
        fM = g * torch.exp(-d / dyn.R_PI) / d
        base = -1.0 / (u + RE2) - 0.5 / u
        fSp = fS * (base - 0.5 / (d * dyn.R_2PI))
        fMp = fM * (base - 0.5 / (d * dyn.R_PI))
        tdot = torch.einsum("zptak,zptck->zptac", Ti, Tj)
        e3 = R[..., :, 2]
        s = (e3[:, I] * e3[:, J]).sum(-1)
        cS = -dyn.G_S + dyn.C_FB * torch.clamp(-s, min=0.0) + self.pauli * dyn.G_S * 0.5 * (1.0 + s) * self.like
        fac = self.fac[:, :, None, None, None]
        cSx = cS[:, :, None, None, None]
        r = r2.clamp(min=1e-30).sqrt()
        pen = torch.clamp(self.rsum[:, :, None, None, None] - r, min=0.0) * self.mask[:, :, None, None, None]
        v = fac * (cSx * fS - dyn.G_M * tdot * fM + dyn.G_B / (u * u)) + self.kw * 0.5 * pen * pen
        dvdu = fac * (cSx * fSp - dyn.G_M * tdot * fMp - 2 * dyn.G_B / (u * u * u)) - self.kw * pen / (2 * r)
        Fab = -2.0 * dvdu[..., None] * df
        Fia, Fjb = Fab.sum(4), -Fab.sum(3)
        Gia = (-(fac * dyn.G_M * fM)[..., None] * Tj[:, :, :, None, :, :]).sum(4)
        Gjb = (-(fac * dyn.G_M * fM)[..., None] * Ti[:, :, :, :, None, :]).sum(3)
        F = torch.zeros_like(x)
        tau = torch.zeros_like(x)
        armi = Xi - x[:, I, None, None, :]
        armj = Xj - x[:, J, None, None, :]
        F.index_add_(1, I, Fia.sum((2, 3)))
        F.index_add_(1, J, Fjb.sum((2, 3)))
        ti = torch.cross(armi, Fia, dim=-1).sum((2, 3)) + torch.cross(Ti, -Gia, dim=-1).sum((2, 3))
        tj = torch.cross(armj, Fjb, dim=-1).sum((2, 3)) + torch.cross(Tj, -Gjb, dim=-1).sum((2, 3))
        sumS = fS.sum((2, 3, 4)) * self.fac
        dcs = -dyn.C_FB * (s < 0).to(x.dtype) + 0.5 * self.pauli * dyn.G_S * self.like
        cr = torch.cross(e3[:, I], e3[:, J], dim=-1)
        ti = ti - (dcs * sumS)[..., None] * cr
        tj = tj + (dcs * sumS)[..., None] * cr
        tau.index_add_(1, I, ti)
        tau.index_add_(1, J, tj)
        dc = x[:, I] - x[:, J]
        dc2 = (dc * dc).sum(-1) + dyn.R2_EP
        q = self.pp * dyn.ALPHA * dyn.HBAR_C / dc2.sqrt()
        fC = (q / dc2)[..., None] * dc
        F.index_add_(1, I, fC)
        F.index_add_(1, J, -fC)
        V = v.sum((2, 3, 4)).sum(1) + q.sum(1)
        return V, F, tau

    def drift(self, R, L, h):
        """the exact free gyrostat flow with S = 0 (SPEC 5)"""
        e3 = R[..., :, 2]
        I1, I3 = self.I1[..., None], self.I3[..., None]
        c = (e3 * L).sum(-1) * (1 / self.I3 - 1 / self.I1)
        return dyn.rodrigues(L / I1 * h) @ R @ dyn.rotz_t(c * h)


def gram_schmidt(R):
    a = R[..., :, 0]
    a = a / a.norm(dim=-1, keepdim=True)
    b = R[..., :, 1] - (R[..., :, 1] * a).sum(-1, keepdim=True) * a
    b = b / b.norm(dim=-1, keepdim=True)
    return torch.stack([a, b, torch.cross(a, b, dim=-1)], -1)


def integrate(kinds, valid, x0, R0, dev, dt, h, gamma, tmax, tol, stall, chunk, log):
    """Damped dynamics (dyn.py run() with the spin off) for the batch until each item has |F|, |tau| < tol, or stalls (its |F|
    stops improving: the noise floor of float32), or tmax. Converged items leave the batch. -> per item (x, R, t, why)."""
    B, A = kinds.shape
    tt = lambda a: torch.tensor(np.asarray(a), dtype=dt, device=dev)
    idx = np.arange(B)
    out = [None] * B
    cur = Batch(kinds, valid, dev, dt)
    x, R = tt(x0), tt(R0)
    p, L = torch.zeros_like(x), torch.zeros_like(x)
    c = math.exp(-gamma * h)
    t = 0.0
    F_, tau_ = cur.forces(x, R)[1:]
    ref = np.full(B, np.inf)       # the |F| each item last improved on by 20 %, and how many chunks ago
    since = np.zeros(B, int)
    while len(idx) and t < tmax:
        Minv = (1.0 / cur.M)[..., None]
        for n in range(chunk):
            p = p + 0.5 * h * F_
            L = L + 0.5 * h * tau_
            x = x + 0.5 * h * p * Minv
            R = cur.drift(R, L, 0.5 * h)
            p, L = c * p, c * L
            x = x + 0.5 * h * p * Minv
            R = cur.drift(R, L, 0.5 * h)
            if n % 50 == 49:
                R = gram_schmidt(R)
            _, F_, tau_ = cur.forces(x, R)
            p = p + 0.5 * h * F_
            L = L + 0.5 * h * tau_
        R = gram_schmidt(R)
        t += chunk * h
        fm = F_.norm(dim=-1).amax(1).cpu().numpy()
        tm = tau_.norm(dim=-1).amax(1).cpu().numpy()
        conv = (fm < tol) & (tm < tol)
        better = fm < 0.8 * ref[idx]
        ref[idx] = np.where(better, fm, ref[idx])
        since[idx] = np.where(better, 0, since[idx] + 1)
        stalled = (since[idx] >= stall) & ~conv
        gone = conv | stalled | (t >= tmax)
        if log:
            log(f"  t = {t:.0f} fm/c, {len(idx)} in the batch, max |F| {fm.max():.2e}, {int(conv.sum())} converged, {int(stalled.sum())} stalled")
        if gone.any():
            for j in np.nonzero(gone)[0]:
                why = "conv" if conv[j] else "stall" if stalled[j] else "tmax"
                out[idx[j]] = (x[j].cpu().double().numpy(), R[j].cpu().double().numpy(), t, why)
            keep = np.nonzero(~gone)[0]
            if len(keep) == 0:
                break
            k = torch.tensor(keep, device=dev)
            idx = idx[keep]
            cur = Batch(kinds[idx], valid[idx], dev, dt)
            x, R, p, L, F_, tau_ = x[k], R[k], p[k], L[k], F_[k], tau_[k]
    return out


def relax_batch(items, A, dev, dt, h=0.02, gamma=0.5, tmax=1500.0, tol=5e-3, chunk=250, stall=10, log=None):
    """items: [(kinds list, C (A_i, 3), F (A_i, 3, 3))]. Returns per item a dict (x, R, V0, V, t, fmax, tmax_).
    Runs in `dt` (float32 on a GPU). An item whose |F| stops improving (float32's noise floor, or a minimum on a kink of
    the spin-axis term, e.g. 7Be, 8Be) is accepted as it stands and its true residual is recorded; `--polish` continues those in float64."""
    B = len(items)
    kinds = np.zeros((B, A), int)
    valid = np.zeros((B, A), bool)
    x0 = np.zeros((B, A, 3))
    R0 = np.tile(np.eye(3), (B, A, 1, 1))
    for b, (k, C, F) in enumerate(items):
        n = len(k)
        kinds[b, :n], valid[b, :n] = k, True
        x0[b, :n], R0[b, :n] = C, F
        x0[b, n:] = 60.0 * (1 + np.arange(A - n))[:, None] * np.array([1.0, 0.7, 0.4])   # padded knots: far away, masked
    f64 = torch.float64
    ev = dev if dev.type != "mps" else torch.device("cpu")           # MPS has no float64
    bat64 = Batch(kinds, valid, ev, f64)
    V0 = bat64.forces(torch.tensor(x0, dtype=f64, device=ev), torch.tensor(R0, dtype=f64, device=ev))[0].cpu().numpy()
    out = integrate(kinds, valid, x0, R0, dev, dt, h, gamma, tmax, tol, stall, chunk, log)
    if dt != f64 and POLISH:
        again = [b for b in range(B) if out[b][3] != "conv"]
        if again:
            if log:
                log(f"  {len(again)} item(s) stalled at the float32 noise floor: finishing them in float64")
            sub = integrate(kinds[again], valid[again], np.stack([out[b][0] for b in again]), np.stack([out[b][1] for b in again]),
                            ev, f64, h, gamma, 600.0, 2e-3, 40, chunk, log)
            for b, o in zip(again, sub):
                out[b] = (o[0], o[1], out[b][2] + o[2], o[3])
    xs = np.stack([o[0] for o in out])
    Rs = np.stack([o[1] for o in out])
    Rt = torch.linalg.svd(torch.tensor(Rs, dtype=f64))
    Rs = (Rt[0] @ Rt[2]).numpy()
    for b in range(B):
        n = valid[b].sum()
        xs[b, :n] -= xs[b, :n].mean(0)
    V1, F1, T1 = bat64.forces(torch.tensor(xs, dtype=f64, device=ev), torch.tensor(Rs, dtype=f64, device=ev))
    res = []
    for b in range(B):
        n = int(valid[b].sum())
        res.append(dict(x=xs[b, :n], R=Rs[b, :n], V0=float(V0[b]), V=float(V1[b]), t=out[b][2], why=out[b][3],
                        fmax=float(F1[b, :n].norm(dim=-1).max()), tmax_=float(T1[b, :n].norm(dim=-1).max())))
    return res


# ------------------------------------------------------------------------------------------------ what is relaxed
def r6(a):
    return [round(float(x), 6) for x in np.asarray(a).reshape(-1)]


def items():
    """(card, source, hash, trefoils, name) of every placement /live can start from, paper first, then zoo by A."""
    doc = json.loads(ASSEMBLIES.read_text())
    h = hashlib.sha256(ASSEMBLIES.read_bytes()).hexdigest()[:16]
    seen = set()
    for n in sorted(doc["nuclides"], key=lambda n: (n["A"], n["Z"])):
        v = next((v for v in n["variants"] if v.get("default")), n["variants"][0])
        card = f"nuc-{n['Z']}-{n['N']}"
        seen.add(card)
        yield card, "paper", h, v["trefoils"], n["id"]
    idx = json.loads((ZOO / "best.json").read_text())
    for e in sorted(idx["nuclides"], key=lambda e: (e["A"], e["Z"])):
        if e["card_id"] in seen or e["A"] > int(arg("--amax", 10**6)) or not (ZOO / "best" / f"{e['card_id']}.json").exists():
            continue
        shape = json.loads((ZOO / "best" / f"{e['card_id']}.json").read_text())
        yield e["card_id"], "zoo", e["sha256_16"], shape["trefoils"], e["card_id"]


POLISH = "--polish" in sys.argv   # finish float32-stalled items in float64 (slow; the stall is a kink or the noise floor, so the result barely moves)


def bucket(a):
    return next(b for b in BUCKETS if a <= b)


def unpack(tr):
    kinds = [1 if t["kind"] == "p" else 0 for t in tr]
    C = np.array([t["centre"] for t in tr], float)
    F = np.array([t["frame"] for t in tr], float)
    return kinds, C - C.mean(0), F


def check(names, dev, dt):
    """the batched relaxation against dyn.quench on the same nuclides"""
    todo = [it for it in items() if it[4] in names]
    res = relax_batch([unpack(it[3]) for it in todo], max(len(it[3]) for it in todo), dev, dt, log=print)
    for it, r in zip(todo, res):
        kinds, C, F = unpack(it[3])
        s = dyn.System(kinds, pauli=dyn.PAULI)
        x1, R1, info = dyn.quench(s, C, F)
        print(f"{it[4]}: batched V {r['V']:.4f}, dyn.quench V {info['V_quench']:.4f}, diff {r['V'] - info['V_quench']:+.2e} MeV; "
              f"|F| {r['fmax']:.1e} (dyn {info['max_force']:.1e}); max centre diff {np.abs(r['x'] - x1).max():.2e} fm")


def main():
    dev = device()
    dt = torch.float32 if dev.type in ("cuda", "mps") and os.environ.get("RELAX_DTYPE", "float32") == "float32" else torch.float64
    if "--check" in sys.argv:
        return check(set(arg("--check").split(",")), dev, dt)
    OUT.mkdir(parents=True, exist_ok=True)
    amax = int(arg("--amax", 10**6))
    budget = float(arg("--budget", 10**9))
    only = set(arg("--only", "").split(",")) - {""}
    force = "--force" in sys.argv
    take = {int(i) for i in arg("--take", "0").split(",")}
    of = int(arg("--of", 1))
    work = int(arg("--work", 4000))
    h = float(arg("--h", 0.02))
    t0 = time.time()
    todo = []
    skipped = 0
    for card, src, hsh, tr, name in items():
        if len(tr) > amax or (only and name not in only and card not in only):
            continue
        key = f"{VERSION}:{src}:{hsh}"
        path = OUT / f"{card}.json"
        if path.exists() and not force and json.loads(path.read_text()).get("key") == key:
            skipped += 1
            continue
        todo.append((bucket(len(tr)), len(tr), card, key, tr, name))
    todo.sort(key=lambda r: (r[0], r[1]))
    batches = []
    for bk in sorted({r[0] for r in todo}):
        rows = [r for r in todo if r[0] == bk]
        P = max(1, bk * (bk - 1) // 2)
        size = max(1, work // P)
        batches += [rows[i:i + size] for i in range(0, len(rows), size)]
    mine = [b for i, b in enumerate(batches) if i % of in take]
    print(f"device {dev} {dt}; {len(todo)} to relax in {len(batches)} batches ({sum(len(b) for b in mine)} of them in {len(mine)} batches here), {skipped} up to date", flush=True)
    done = failed = 0
    for batch in mine:
        if time.time() - t0 > budget:
            print("budget used up")
            break
        A = batch[0][0]
        t1 = time.time()
        try:
            res = relax_batch([unpack(r[4]) for r in batch], A, dev, dt, h=h, log=lambda s: print(s, flush=True))
        except Exception as e:  # keep going: the browser relaxes what is missing
            failed += len(batch)
            print(f"batch of {len(batch)} (A <= {A}) FAILED {e!r}", flush=True)
            continue
        for (bk, n, card, key, tr, name), r in zip(batch, res):
            kinds, C, F = unpack(tr)
            q = np.array([dyn.mat_to_quat(m) for m in r["R"]])
            R0 = F
            turn = np.degrees(np.arccos(np.clip((np.einsum("aji,aji->a", R0, r["R"]) - 1) / 2, -1, 1))).max()
            rec = dict(key=key, version=VERSION, card=card, A=n, kinds="".join("p" if k else "n" for k in kinds), V_placement=r["V0"],
                       V_quench=r["V"], max_force=r["fmax"], max_torque=r["tmax_"], rms_shift_fm=float(np.sqrt(((r["x"] - C) ** 2).sum(-1).mean())),
                       max_turn_deg=float(turn), t_relax_fm_c=r["t"], c=r6(r["x"]), q=r6(q))
            path = OUT / f"{card}.json"
            tmp = path.with_suffix(".tmp")
            tmp.write_text(json.dumps(rec, separators=(",", ":")))
            tmp.rename(path)
            done += 1
        print(f"batch of {len(batch)} (A <= {A}): {time.time() - t1:.0f} s, {(time.time() - t1) / len(batch):.1f} s per nuclide; "
              f"worst |F| {max(r['fmax'] for r in res):.1e}", flush=True)
    print(f"done {done}, up to date {skipped}, failed {failed}, {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
