#!/usr/bin/env python3
"""Run 2 of ALT-PREREG.md section 4.2: the phase fluid (P3, M05). Run, ref and table held; checks and one diagnostic only.

    python alt/phase2d.py run [--device cuda|mps|cpu] [--level 0|1] [--cells a,b] [--variants base,mirror,turn] [--data DIR]
    python alt/phase2d.py ref [--data DIR]          float64 CPU reference: seed 0 of every cell at 512^2 (one core)
    python alt/phase2d.py checks [--device ...]     planted: Bogoliubov dispersion (RR7), Galilean boost of sound and of a stored state (RR5, RR6)
    python alt/phase2d.py table                     receipts/p3-*.jsonl -> receipts/p3.json: razor verdicts

Medium: i psi_t = -1/2 kappa lap psi + (c^2/kappa)(|psi|^2 - 1) psi, periodic box 16 c t_r, c = 1. xi = kappa/c in {0.1, 1, 10}.
Split-step Fourier (Strang). Families G2, G4, G6 (prereg 4.2 and 6), M in {0.3, 0.6, 0.9, 1.2}, seeds 0-7, mirrored and turned
starts for the razor checks. Every run is a recipe; T0 through amtstream, T1 (|psi|^2 at 128^2, q16, <= 64 frames) when it holds a
vortex."""
import hashlib
import json
import math
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent.parent / "amtstream")]
from quarantine import held  # noqa: E402
REC = HERE / "receipts"
PREREG = "f97b45ae8eeec8e8a16583ff7150d65eb0cfc9cfcbcb6cbd93d56cff6087b1dd"
LBOX, T_END, FDT = 16.0, float(os.environ.get("ALT_T_END", 64.0)), 0.5   # ALT_T_END: smoke and profiling only
FAMS, MACHS, XIS = ["G2", "G4", "G6"], [0.3, 0.6, 0.9, 1.2], [0.1, 1.0, 10.0]
HOLE = 0.05
NORM_TOL = {"f32": 1e-3, "f64": 1e-9}        # a numerical-resolution mark (stop, never repair); A6
NBASE = {0.1: 512, 1.0: 256, 10.0: 128}
BOXES = {0.1: 8.0, 1.0: 16.0, 10.0: 16.0}    # amendment A2: box 8 at xi = 0.1 so dx = xi/6.4


def use_box(xi):
    global LBOX
    LBOX = BOXES[xi]      # amendment A2: grid per xi (flow scale 1 by >= 8 points, xi by >= 3.2); level 1 doubles it


def step_for(N, xi):
    """amendment A2: dt = min(0.25 min(dx, xi)/c, dx^2/(2 pi kappa)); the second keeps the fastest mode's phase per step at pi/4. At pi/2
    the high-k power grew exponentially in float64 (smoke, G6 xi 0.1: 4e-22 to 0.08 by t = 8): the split-step Fourier instability
    (Weideman and Herbst 1986, from memory)"""
    dx = BOXES.get(xi, LBOX) / N
    return min(0.25 * min(dx, xi), dx * dx / (2 * math.pi * xi))


def code_sha():
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def cells():
    return [(f, M, xi) for f in FAMS for M in MACHS for xi in XIS]


def cell_id(f, M, xi):
    return f"{f}-M{M}-xi{xi}"


def recipe(f, M, xi, seed, N, dt, variant, device, prec):
    r = dict(path="P3", medium="GP", family=f, M=M, xi=xi, seed=seed, N=N, dt=dt, L=BOXES[xi], T=T_END, frame_dt=FDT, variant=variant,
             device=device, precision=prec, label="diagnostic",
             code_sha256=code_sha(), commit=os.environ.get("AMTFLOW_COMMIT"), prereg_sha256=PREREG)
    r["sha256"] = hashlib.sha256(json.dumps(r, sort_keys=True).encode()).hexdigest()
    return r


# ------------------------------------------------------------------------------------------------------------- starts (numpy f64)

def kgrid(N):
    k = 2 * np.pi * np.fft.fftfreq(N, d=LBOX / N)
    return np.meshgrid(k, k, indexing="ij")


def rfield(N, rng, k0):
    """Gaussian random scalar field, spectrum E(k) ~ k^4 exp(-2k^2/k0^2) (2D: amplitude ~ sqrt(E(k)/k)), drawn on the 512 grid's
    modes so 1024 gets the same field; zero mean, unit rms."""
    n0 = 512
    KX, KY = kgrid(n0)
    K = np.hypot(KX, KY)
    amp = np.sqrt(np.where(K > 0, K ** 3 * np.exp(-2 * K ** 2 / k0 ** 2), 0))
    c = amp * (rng.normal(size=K.shape) + 1j * rng.normal(size=K.shape))
    f0 = np.fft.ifft2(c).real
    if N != n0:
        F = np.fft.fft2(f0)
        G = np.zeros((N, N), complex)
        h = min(N, n0) // 2
        G[:h, :h], G[:h, -h:], G[-h:, :h], G[-h:, -h:] = F[:h, :h], F[:h, -h:], F[-h:, :h], F[-h:, -h:]
        f0 = np.fft.ifft2(G).real * (N / n0) ** 2
    return f0 / f0.std()


def integrate_grad(N, gx, gy):
    """theta whose gradient is the potential part of (gx, gy) (periodic)"""
    KX, KY = kgrid(N)
    K2 = KX ** 2 + KY ** 2
    K2[0, 0] = 1
    th = (-1j * (KX * np.fft.fft2(gx) + KY * np.fft.fft2(gy)) / K2)
    th[0, 0] = 0
    return np.fft.ifft2(th).real


def start(f, M, xi, seed, N):
    kappa = xi
    rng = np.random.default_rng([20261211, 2, FAMS.index(f), int(M * 10), int(xi * 10), seed])
    x = np.arange(N) * LBOX / N
    X, Y = np.meshgrid(x, x, indexing="ij")
    KX, KY = kgrid(N)
    if f == "G2":
        phi = rfield(N, rng, 2 * np.pi)
        gx, gy = (np.fft.ifft2(1j * K * np.fft.fft2(phi)).real for K in (KX, KY))
        s = np.sqrt((gx ** 2 + gy ** 2).mean())
        th = phi * (M / kappa) / s                      # velocity kappa grad theta, rms M c
        return np.exp(1j * th)
    if f == "G4":
        d = 0.25
        s = np.tanh(np.sin(2 * np.pi * X / LBOX) * LBOX / (2 * np.pi * d))   # +1 left of L/2 moving right, -1 right of it: they meet at L/2
        sx = s - s.mean()
        th = integrate_grad(N, sx * M / kappa, np.zeros_like(sx))
        mask = np.exp(-(np.minimum(np.abs(X - LBOX / 2), np.minimum(X, LBOX - X)) / (4 * d)) ** 2)
        th = th + 1e-3 * mask * rfield(N, rng, 2 * np.pi)
        return np.exp(1j * th)
    if f == "G6":
        rho = np.ones((N, N))
        npulse = 1 if seed < 4 else 2
        for _ in range(npulse):
            cx, cy = rng.uniform(0, LBOX, 2)
            dx_ = (X - cx + LBOX / 2) % LBOX - LBOX / 2
            dy_ = (Y - cy + LBOX / 2) % LBOX - LBOX / 2
            rho = rho + M * np.exp(-(dx_ ** 2 + dy_ ** 2) / 1.0)
        th = 1e-3 * rfield(N, rng, 2 * np.pi)
        return np.sqrt(rho) * np.exp(1j * th)
    raise ValueError(f)


# ------------------------------------------------------------------------------------------------------------- solver (torch)

class GP:
    def __init__(self, N, xi, dt, B, device, prec):
        import torch
        self.t = torch
        self.N, self.kappa, self.dt, self.B = N, xi, dt, B
        self.cdt = torch.complex128 if prec == "f64" else torch.complex64
        self.rdt = torch.float64 if prec == "f64" else torch.float32
        self.dev = torch.device(device)
        KX, KY = kgrid(N)
        self.kx = torch.tensor(KX, dtype=self.rdt, device=self.dev)
        self.ky = torch.tensor(KY, dtype=self.rdt, device=self.dev)
        k2 = KX ** 2 + KY ** 2
        self.lin = torch.tensor(np.exp(-1j * dt * 0.5 * xi * k2), dtype=self.cdt, device=self.dev)
        self.g = 1.0 / xi                               # c^2/kappa
        self.dx = LBOX / N

    def nl(self, psi, h):
        r = (psi.real ** 2 + psi.imag ** 2) - 1
        return psi * self.t.polar(self.t.ones_like(r), -h * self.g * r)

    def steps(self, psi, n):
        fft2, ifft2 = self.t.fft.fft2, self.t.fft.ifft2
        psi = self.nl(psi, 0.5 * self.dt)
        for i in range(n):
            psi = ifft2(fft2(psi) * self.lin)
            psi = self.nl(psi, self.dt if i < n - 1 else 0.5 * self.dt)
        return psi

    def grad(self, psi):
        P = self.t.fft.fft2(psi)
        return self.t.fft.ifft2(1j * self.kx * P), self.t.fft.ifft2(1j * self.ky * P)

    def books(self, psi):
        gx, gy = self.grad(psi)
        rho = psi.real ** 2 + psi.imag ** 2
        dA = self.dx ** 2
        norm = rho.sum((-1, -2)) * dA
        E = (0.5 * self.kappa * (gx.abs() ** 2 + gy.abs() ** 2) + 0.5 * self.g * (rho - 1) ** 2).sum((-1, -2)) * dA
        jx = self.kappa * (psi.conj() * gx).imag.sum((-1, -2)) * dA
        jy = self.kappa * (psi.conj() * gy).imag.sum((-1, -2)) * dA
        return norm, E, jx, jy

    def windings(self, psi):
        # angle(0) is a library convention, not an observation of zero winding.
        bad = (psi == 0) | ~self.t.isfinite(psi)
        if bool(bad.any()):
            raise BlowUp(f"unresolved: undefined phase at lane/cell {bad.nonzero()[0].tolist()}")
        th = self.t.angle(psi)
        w = lambda a: self.t.remainder(a + math.pi, 2 * math.pi) - math.pi
        dxp = w(self.t.roll(th, -1, -2) - th)
        dyp = w(self.t.roll(th, -1, -1) - th)
        circ = dxp + self.t.roll(dyp, -1, -2) - self.t.roll(dxp, -1, -1) - dyp
        return self.t.round(circ / (2 * math.pi)).to(self.t.int8)


# ------------------------------------------------------------------------------------------------------------- instruments (numpy)

def vortices(wind, dx):
    """plaquette windings -> (positions at plaquette centres, charges)"""
    i, j = np.nonzero(wind)
    return np.stack([(i + 0.5) * dx, (j + 0.5) * dx], 1), wind[i, j].astype(int)


def holes(rho, wind):
    """connected regions of rho < HOLE (4-connected, not wrapped across the box edge); per region: centroid, area, net winding,
    number of vortex plaquettes"""
    from scipy import ndimage
    lab, n = ndimage.label(rho < HOLE)
    if n == 0:
        return []
    idx = np.arange(1, n + 1)
    area = ndimage.sum(np.ones_like(rho), lab, idx)
    cx, cy = (np.array(v) for v in zip(*ndimage.center_of_mass(np.ones_like(rho), lab, idx)))
    wl = ndimage.sum(wind.astype(float), lab, idx)
    wa = ndimage.sum(np.abs(wind).astype(float), lab, idx)
    return [dict(c=(float(a), float(b)), area=int(s), net=int(round(u)), nv=int(round(v))) for a, b, s, u, v in zip(cx, cy, area, wl, wa)]


def circulation(psi_np, gx, gy, kappa, pos, dx, r):
    """Gamma/(2 pi kappa) on a circle of radius r around pos: the mass current j = kappa Im(psi* grad psi) and the density are
    interpolated to the loop and divided there; if the density on the loop falls to the hole level the measurement is unresolved (None),
    never clipped (Tom's rule)."""
    N = psi_np.shape[0]
    rho = np.abs(psi_np) ** 2
    jx = kappa * (np.conj(psi_np) * gx).imag
    jy = kappa * (np.conj(psi_np) * gy).imag
    n = max(64, int(2 * np.pi * r / dx * 2))
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    px, py = pos[0] + r * np.cos(a), pos[1] + r * np.sin(a)

    def interp(f):
        u, v = px / dx, py / dx
        i0, j0 = np.floor(u).astype(int), np.floor(v).astype(int)
        fu, fv = u - i0, v - j0
        i0, j0, i1, j1 = i0 % N, j0 % N, (i0 + 1) % N, (j0 + 1) % N
        return f[i0, j0] * (1 - fu) * (1 - fv) + f[i1, j0] * fu * (1 - fv) + f[i0, j1] * (1 - fu) * fv + f[i1, j1] * fu * fv
    rl = interp(rho)
    if not np.isfinite(rl).all() or rl.min() <= HOLE:
        return None
    tx, ty = -np.sin(a), np.cos(a)
    gamma = float(((interp(jx) * tx + interp(jy) * ty) / rl).sum() * (2 * np.pi * r / n) / (2 * np.pi * kappa))
    return gamma if math.isfinite(gamma) else None


def core_radius(rho, pos, dx, rmax):
    """radius where the azimuthal mean of rho first reaches 1/2"""
    N = rho.shape[0]
    for r in np.arange(0.25 * dx, rmax, 0.25 * dx):
        a = np.linspace(0, 2 * np.pi, 32, endpoint=False)
        i = np.round((pos[0] + r * np.cos(a)) / dx - 0.5).astype(int) % N
        j = np.round((pos[1] + r * np.sin(a)) / dx - 0.5).astype(int) % N
        if rho[i, j].mean() >= 0.5:
            return float(r)
    return None


# ------------------------------------------------------------------------------------------------------------- one batch

class BlowUp(Exception):
    """non-finite energy, or more phase windings than 1 in 50 plaquettes: grid-scale noise, not vortices. The batch stops."""


def gpuslot_check(slot):
    if slot is not None:
        import gpuslot
        gpuslot.check(slot)


def transform(psi, variant):
    if variant == "mirror":
        return np.roll(psi[::-1, :], 1, 0)          # x -> -x on the periodic grid (point i -> N - i)
    if variant == "turn":
        return np.ascontiguousarray(np.rot90(psi))
    return psi


def batch(f, M, xi, seeds, N, device, prec, variant, data, slot=None):
    """In-memory diagnostics only. No evidence streams, even for CPU references."""
    if data is not None:
        raise SystemExit("P3 batch: evidence held; see STRICT-CROSS.md")
    import torch
    import amtstream as ams
    from scipy.spatial import cKDTree
    use_box(xi)
    dx = LBOX / N
    dt = step_for(N, xi) * (0.5 if variant == "halfstep" else 1.0)
    B = len(seeds)
    psi0 = np.stack([transform(start(f, M, xi, s, N), variant) for s in seeds])
    sim = GP(N, xi, dt, B, device, prec)
    psi = torch.tensor(psi0, dtype=sim.cdt, device=sim.dev)
    rcs = [recipe(f, M, xi, s, N, dt, variant, device, prec) for s in seeds]
    W0 = sim.windings(psi).cpu().numpy()
    gen = [dict(vortex_plaquettes=int(np.abs(W0[b]).sum()), min_rho=float((np.abs(psi0[b]) ** 2).min())) for b in range(B)]
    n0, E0, jx0, jy0 = (v.cpu().numpy() for v in sim.books(psi))
    if not np.all(np.isfinite(n0) & (n0 > 0)):
        raise BlowUp(f"unresolved: invalid initial norm {n0.tolist()}")
    nsteps = int(round(FDT / dt))
    nf = int(round(T_END / FDT))
    rec = [dict(frames=[], tracks={}, nxt=0, prev=None, holes=[], circ=[], cores=[]) for _ in range(B)]
    writers = [None] * B
    t0 = time.time()
    for fr in range(nf + 1):
        gpuslot_check(slot)
        if fr:
            psi = sim.steps(psi, nsteps)
        t = fr * nsteps * dt
        nrm, E, jx, jy = (v.cpu().numpy() for v in sim.books(psi))
        # Tom's rule (2026-12-12): no state repair. A2's per-frame norm restoration is removed; a lane whose norm drifts past NORM_TOL is
        # a numerically unresolved run and the batch stops (BlowUp carries the diagnostics).
        if fr and (np.abs(nrm - n0) / n0 > NORM_TOL[prec]).any():
            raise BlowUp(f"unresolved: norm drift {(np.abs(nrm - n0) / n0).tolist()} > {NORM_TOL[prec]} at t = {fr * nsteps * dt:.2f} ({prec})")
        W = sim.windings(psi).cpu().numpy()
        rho_all = (psi.real ** 2 + psi.imag ** 2).cpu().numpy()
        nv_now = np.abs(W).reshape(B, -1).sum(1)
        if not np.isfinite(E).all() or (nv_now > N * N // 50).any():
            raise BlowUp(f"t = {fr * nsteps * dt:.2f}: E finite {np.isfinite(E).tolist()}, windings {nv_now.tolist()}")
        heavy = fr % 8 == 0
        if heavy:
            gx_all, gy_all = (g.cpu().numpy() for g in sim.grad(psi))
            psi_np = psi.cpu().numpy()
        for b in range(B):
            R = rec[b]
            pos, q = vortices(W[b], dx)
            H = holes(rho_all[b], W[b])
            # tracks: nearest same-sign vortex of the previous frame within 0.75 (periodic), vectorised; a contested previous vortex
            # goes to the nearest claimant, the others start new tracks
            ids = -np.ones(len(pos), int)
            if R["prev"] is not None and len(pos) and len(R["prev"][0]):
                ppos, pq, pid = R["prev"]
                for sgn in (1, -1):
                    cm, pm = np.nonzero(q == sgn)[0], np.nonzero(pq == sgn)[0]
                    if not len(cm) or not len(pm):
                        continue
                    tree = cKDTree(np.mod(ppos[pm], LBOX), boxsize=LBOX)
                    dd, ii = tree.query(np.mod(pos[cm], LBOX), k=1, distance_upper_bound=0.75)
                    okm = np.isfinite(dd)
                    order = np.argsort(dd)
                    taken = set()
                    for o_ in order:
                        if okm[o_] and ii[o_] not in taken:
                            taken.add(ii[o_]); ids[cm[o_]] = pid[pm[ii[o_]]]
            new = ids < 0
            ids[new] = R["nxt"] + np.arange(new.sum())
            R["nxt"] += int(new.sum())
            for k_, tid in enumerate(ids):
                tr = R["tracks"].setdefault(int(tid), [t, t, int(q[k_])])
                tr[1] = t
            R["prev"] = (pos, q, ids)
            spinless = [h for h in H if h["nv"] == 0]
            R["frames"].append(dict(t=t, norm=float(nrm[b]), E=float(E[b]), jx=float(jx[b]), jy=float(jy[b]), nplus=int((q > 0).sum()),
                                    nminus=int((q < 0).sum()), net=int(q.sum()), holes=len(H), spinless=len(spinless),
                                    spinless_area=int(sum(h["area"] for h in spinless))))
            if spinless:
                R["holes"].append((t, [h["c"] for h in spinless]))
            if heavy and len(pos):
                # isolated vortices: no other within 8 xi (and 8 dx); circulation at r = max(4 xi, 4 dx); core radius
                r = max(4 * xi, 4 * dx)
                tree = cKDTree(np.mod(pos, LBOX), boxsize=LBOX)
                pairs = tree.query(np.mod(pos, LBOX), k=2)[0][:, 1] if len(pos) > 1 else np.full(len(pos), np.inf)
                iso = np.nonzero(pairs > 2 * r)[0][:40]
                for k_ in iso:
                    if r < LBOX / 4:
                        g_ = circulation(psi_np[b], gx_all[b], gy_all[b], xi, pos[k_], dx, r)
                        if g_ is None:
                            R["circ_unresolved"] = R.get("circ_unresolved", 0) + 1
                        else:
                            R["circ"].append(dict(t=t, q=int(q[k_]), circ=g_))
                        cr = core_radius(rho_all[b], pos[k_], dx, r)
                        if cr is not None:
                            R["cores"].append(dict(t=t, q=int(q[k_]), r=cr / xi))
            if data and variant in ("base", "mirror", "turn") and writers[b] is None and fr == 0:
                sid = "alt-p3-" + rcs[b]["sha256"][:16]
                import shutil
                shutil.rmtree(Path(data) / "streams" / sid, ignore_errors=True)
                writers[b] = ams.Writer(Path(data) / "streams", label=f"P3-{cell_id(f, M, xi)}-s{seeds[b]}-{variant}-N{N}", run_id=sid, series="alt-P3",
                                        synthetic=False, solver="proto/amtflow/alt/phase2d.py", device=f"{device} {prec}", seed=seeds[b],
                                        t_units="t_r", units=dict(length="c t_r", speed="c"), params=rcs[b], extra=dict(label_kind=rcs[b]["label"]))
            w = writers[b]
            if w is not None:
                fd = R["frames"][-1]
                w.scalars({k: fd[k] for k in ("norm", "E", "jx", "jy", "nplus", "nminus", "net", "holes", "spinless")}, t=t, step=fr * nsteps)
                if fr % 2 == 0 and fr // 2 < 64 and len(R["tracks"]) and N >= 128:
                    rr = rho_all[b].reshape(128, N // 128, 128, N // 128).mean((1, 3))
                    w.field("rho", rr.astype(np.float32), t=t, step=fr * nsteps, grid=ams.grid([128, 128], spacing=LBOX / 128, axes=("x", "y"), units="c t_r"),
                            units="rho_0", enc="q16", compress=True)
    out = []
    for b in range(B):
        R = rec[b]
        F_ = R["frames"]
        tr = R["tracks"]
        life = [v[1] - v[0] for v in tr.values()]
        long_ = [v for v in tr.values() if v[1] - v[0] >= 30]
        dq = np.diff([x["nplus"] for x in F_]); dm = np.diff([x["nminus"] for x in F_])
        # spinless holes: how long the longest-lived one lasts (centroid tracks within 1.0)
        sp_life = spinless_life(R["holes"])
        o = dict(id=f"P3-{cell_id(f, M, xi)}-s{seeds[b]}-{variant}-N{N}", recipe=rcs[b]["sha256"], family=f, M=M, xi=xi, seed=seeds[b], N=N, dt=dt,
                 variant=variant, label=rcs[b]["label"], device=device, precision=prec, gen=gen[b],
                 norm_drift=float(max(abs(x["norm"] - n0[b]) for x in F_) / n0[b]), circ_unresolved=R.get("circ_unresolved", 0),
                 E_drift=(float(max(abs(x["E"] - E0[b]) for x in F_) / abs(E0[b])) if E0[b] != 0 else None),
                 P_drift=float(max(math.hypot(x["jx"] - jx0[b], x["jy"] - jy0[b]) for x in F_)),
                 broke=bool(any(x["holes"] for x in F_[1:])), first_hole_t=next((x["t"] for x in F_[1:] if x["holes"]), None),
                 nvort_max=int(max(x["nplus"] + x["nminus"] for x in F_)), nvort_end=int(F_[-1]["nplus"] + F_[-1]["nminus"]),
                 net_always_zero=bool(all(x["net"] == 0 for x in F_)), pair_frac=float(np.mean(dq == dm)) if dq.size else None,
                 tracks=len(tr), long_tracks=len(long_), life_max=float(max(life)) if life else 0.0,
                 spinless_max_life=sp_life, spinless_end=F_[-1]["spinless"],
                 circ=R["circ"][:400], cores=R["cores"][:400],
                 counts=[(x["t"], x["nplus"], x["nminus"], x["holes"], x["spinless"]) for x in F_],
                 wall_s=time.time() - t0)
        if writers[b] is not None:
            writers[b].event("summary", {k: o[k] for k in ("broke", "nvort_max", "nvort_end", "long_tracks", "life_max", "spinless_max_life", "E_drift", "norm_drift")}, t=T_END)
            writers[b].event("structures", dict(circ=o["circ"], cores=o["cores"], tracks={str(k): v for k, v in list(tr.items())[:3000]}), t=T_END)
            writers[b].close()
        out.append(o)
    return out


def spinless_life(hl):
    """the longest life of a spinless hole: centroid tracks, matched frame to frame within 1.0 (periodic, KD-tree)"""
    from scipy.spatial import cKDTree
    best, act_pos, act_t0, last_t = 0.0, np.zeros((0, 2)), np.zeros(0), None
    for t, cs in hl:
        cs = np.mod(np.asarray(cs, float).reshape(-1, 2), LBOX)
        if last_t is None or t - last_t > FDT + 1e-9 or not len(act_pos):
            new_t0 = np.full(len(cs), t)
        else:
            tree = cKDTree(act_pos, boxsize=LBOX)
            dd, ii = tree.query(cs, k=1, distance_upper_bound=1.0)
            new_t0 = np.full(len(cs), t)
            ok = np.isfinite(dd)
            new_t0[ok] = act_t0[ii[ok]]
        act_pos, act_t0, last_t = cs, new_t0, t
        if len(new_t0):
            best = max(best, float((t - new_t0).max()))
    return best


# ------------------------------------------------------------------------------------------------------------- drivers

@held("P3")
def run(device, level, cell_list, data, prec="f32", variants=("base",), seeds=tuple(range(8))):
    import gpuslot
    REC.mkdir(exist_ok=True)
    path = REC / f"p3-{device}-{prec}-L{level}.jsonl"
    done = {json.loads(l)["id"] for l in path.open()} if path.exists() else set()
    for (f, M, xi) in cell_list:
        N = NBASE[xi] * 2 ** level
        for variant in variants:
            ss = [s for s in seeds if f"P3-{cell_id(f, M, xi)}-s{s}-{variant}-N{N}" not in done]
            if not ss:
                continue
            if device == "cpu":
                try:
                    outs = batch(f, M, xi, ss, N, device, prec, variant, data)
                except BlowUp as e:
                    outs = str(e)
            else:
                while True:
                    try:
                        with gpuslot.Slot(turn_s=300) as sl:
                            print(f"slot after {sl.waited:.0f}s wait", flush=True)
                            try:
                                outs = batch(f, M, xi, ss, N, device, prec, variant, data, sl)
                            except BlowUp as e:
                                outs = str(e)
                        break
                    except gpuslot.Yield:
                        print("yielded the GPU to an exclusive job; the batch re-runs later", flush=True)
                        time.sleep(60)
            if isinstance(outs, str):
                with path.open("a") as fo:
                    for s_ in ss:
                        fo.write(json.dumps(dict(id=f"P3-{cell_id(f, M, xi)}-s{s_}-{variant}-N{N}", blew=outs, family=f, M=M, xi=xi, seed=s_, N=N,
                                                 variant=variant, precision=prec, device=device)) + "\n")
                print(cell_id(f, M, xi), variant, "BLOW-UP", outs, flush=True)
                continue
            with path.open("a") as fo:
                for o in outs:
                    fo.write(json.dumps(o, default=float) + "\n")
            o = outs[0]
            print(cell_id(f, M, xi), variant, f"{o['wall_s']:.0f}s", "broke", sum(x["broke"] for x in outs), "vmax", max(x["nvort_max"] for x in outs),
                  "vend", [x["nvort_end"] for x in outs], "Edrift", f"{max(x['E_drift'] for x in outs):.1e}", flush=True)


def checks(device, N=512):
    """planted: (1) Bogoliubov dispersion: the frequency of standing waves 1 + eps cos(k x) (zero crossings of the mode amplitude), and
    the group speed d omega/dk between neighbouring modes, against c; (2) a sound pulse in a medium moving at v (Galilean): fore and aft
    speeds; (3) a planted vortex in a medium moving at v: core width along and across the motion. Two grids: N = 512 and 256."""
    import torch
    rows = {}
    xi = 0.1
    use_box(xi)
    dx = LBOX / N
    dt = step_for(N, xi)
    sim = GP(N, xi, dt, 1, device, "f32")
    x = np.arange(N) * dx
    X, Y = np.meshgrid(x, x, indexing="ij")
    disp = []
    for m in (2, 3, 8, 9, 32, 33, 64, 65):
        kk = 2 * np.pi * m / LBOX
        cosx = np.cos(kk * X)
        psi = torch.tensor((1 + 1e-4 * cosx)[None], dtype=sim.cdt, device=sim.dev)
        om_th = math.sqrt(kk ** 2 + (0.5 * xi * kk ** 2) ** 2)
        T_run = 6 * math.pi / om_th
        nst = max(1, int(T_run / dt / 400))
        amp, ts = [], []
        for st in range(400):
            amp.append(float(((psi.abs() ** 2 - 1)[0].cpu().numpy() * cosx).sum())); ts.append(st * nst * dt)
            psi = sim.steps(psi, nst)
        amp = np.array(amp); ts = np.array(ts)
        sc = np.nonzero(np.sign(amp[1:]) != np.sign(amp[:-1]))[0]
        tc = ts[sc] + (ts[sc + 1] - ts[sc]) * amp[sc] / (amp[sc] - amp[sc + 1])
        om = math.pi / float(np.mean(np.diff(tc)))
        disp.append(dict(m=m, k=kk, k_xi=kk * xi, omega=om, omega_theory=om_th, phase_speed=om / kk))
    for i in range(0, len(disp), 2):
        a_, b_ = disp[i], disp[i + 1]
        a_["group_speed"] = (b_["omega"] - a_["omega"]) / (b_["k"] - a_["k"])
    rows["dispersion"] = disp
    # (2) sound pulse in a medium moving at v along x: fore and aft front speeds
    gal = []
    for vv in (0.0, 0.3, 0.6, 0.9):
        m = round(vv * LBOX / (2 * np.pi * xi))
        v_ = m * 2 * np.pi * xi / LBOX
        env = 1e-2 * np.exp(-((X - LBOX / 2) ** 2) / (2 * 0.3 ** 2))
        psi = torch.tensor((np.sqrt(1 + env) * np.exp(1j * v_ * X / xi))[None], dtype=sim.cdt, device=sim.dev)
        cs = []
        for fr in range(9):
            if fr:
                psi = sim.steps(psi, int(round(0.25 / dt)))
            d = (psi.abs() ** 2 - 1).cpu().numpy()[0].mean(1)
            c0 = LBOX / 2 + v_ * fr * 0.25
            xr = (x - c0 + LBOX / 2) % LBOX - LBOX / 2
            fore = xr[np.argmax(np.where(xr > 0, d, -1))]
            aft = xr[np.argmax(np.where(xr < 0, d, -1))]
            cs.append((fr * 0.25, LBOX / 2 + v_ * fr * 0.25 + fore, LBOX / 2 + v_ * fr * 0.25 + aft))
        tt, xf, xa = np.array(cs).T
        cf = float(np.polyfit(tt[2:], xf[2:], 1)[0]); ca = float(np.polyfit(tt[2:], xa[2:], 1)[0])
        gal.append(dict(v=v_, fore_lab=cf, aft_lab=ca))
    rows["galilean_sound"] = gal
    # (3) a vortex dipole formed by a G4 evidence state is not needed: GP is exactly Galilean, so a boosted state's species have the same
    # shape (no contraction). Measured: the core radius of a planted vortex in a medium moving at v, along x and along y.
    cores = []
    for vv in (0.0, 0.3, 0.6, 0.9):
        m = round(vv * LBOX / (2 * np.pi * xi))
        v_ = m * 2 * np.pi * xi / LBOX
        # a +/- vortex pair far apart, relaxed briefly in imaginary time is not needed for the radius; use tanh cores
        def vort(cx, cy, s):
            r = np.hypot(X - cx, Y - cy)
            return np.tanh(r / (math.sqrt(2) * xi)) * np.exp(1j * s * np.arctan2(Y - cy, X - cx))
        psi0 = vort(LBOX / 4, LBOX / 2, 1) * vort(3 * LBOX / 4, LBOX / 2, -1) * np.exp(1j * v_ * X / xi)
        psi = torch.tensor(psi0[None], dtype=sim.cdt, device=sim.dev)
        psi = sim.steps(psi, int(round(2.0 / dt)))
        rho = (psi.abs() ** 2).cpu().numpy()[0]
        W = sim.windings(psi).cpu().numpy()[0]
        pos, q = vortices(W, dx)
        k_ = int(np.argmax(q > 0))
        p = pos[k_]
        i0, j0 = int(p[0] / dx), int(p[1] / dx)
        line_x = rho[(i0 + np.arange(-40, 41)) % N, j0]
        line_y = rho[i0, (j0 + np.arange(-40, 41)) % N]
        wx = float((line_x < 0.5).sum() * dx); wy = float((line_y < 0.5).sum() * dx)
        cores.append(dict(v=v_, width_along=wx, width_across=wy))
    rows["galilean_cores"] = cores
    REC.mkdir(exist_ok=True)
    (REC / f"p3-checks-strict-N{N}.json").write_text(json.dumps(dict(label="planted", N=N, **rows), indent=1, default=float) + "\n")
    print(json.dumps(rows, indent=1, default=float))


@held("P3")
def table():
    rows = []
    for p in sorted(REC.glob("p3-*.jsonl")):
        rows += [json.loads(l) for l in p.open() if l.strip()]
    out_blew = [r["id"] for r in rows if r.get("blew")]
    rows = [r for r in rows if not r.get("blew")]
    base = [r for r in rows if r["variant"] == "base" and r["precision"] == "f32"]
    out = dict(prereg_sha256=PREREG, n_runs=len(rows), n_base=len(base), blew=out_blew)
    gen_ok = [r for r in base if r["gen"]["vortex_plaquettes"] == 0 and r["gen"]["min_rho"] > 0.5]
    out["generic_at_t0"] = f"{len(gen_ok)}/{len(base)}"
    ev = gen_ok
    out["E1"] = dict(runs_that_broke=sum(r["broke"] for r in ev), runs=len(ev),
                     by_cell={c: sum(r["broke"] for r in ev if cell_id(r["family"], r["M"], r["xi"]) == c) for c in sorted({cell_id(r["family"], r["M"], r["xi"]) for r in ev})})
    out["E2"] = dict(norm_drift_max=max(r["norm_drift"] for r in ev), E_drift_max=max(r["E_drift"] for r in ev),
                     books_fail=[r["id"] for r in ev if r["norm_drift"] > 1e-5 or r["E_drift"] > 0.01])
    out["E3"] = dict(runs_with_vortex_30=sum(r["long_tracks"] > 0 for r in ev), runs_with_spinless_30=sum(r["spinless_max_life"] >= 30 for r in ev))
    nlong = sum(r["long_tracks"] for r in ev)
    nsp = sum(r["spinless_max_life"] >= 30 for r in ev)
    out["E4"] = dict(long_vortex_tracks=nlong, long_spinless_holes=nsp, spin_frac=(nlong / (nlong + nsp)) if nlong + nsp else None)
    C = [c for r in ev for c in r["circ"]]
    if C:
        dev = np.array([abs(abs(c["circ"]) - 1) for c in C])
        out["RR2"] = dict(n=len(C), within_1pct=float(np.mean(dev < 0.01)), dev_median=float(np.median(dev)), dev_p95=float(np.percentile(dev, 95)),
                          sign_match=float(np.mean([np.sign(c["circ"]) == c["q"] for c in C])))
        hist, edges = np.histogram([c["circ"] for c in C], bins=np.linspace(-3, 3, 61))
        out["E5"] = dict(hist=hist.tolist(), edges=edges.tolist(), families=sorted({r["family"] for r in ev if r["circ"]}))
    for xi in XIS:
        K = [c for r in ev if r["xi"] == xi for c in r["cores"]]
        if K:
            rp = [k["r"] for k in K if k["q"] > 0]; rm = [k["r"] for k in K if k["q"] < 0]
            bys = {}
            for r in ev:
                if r["xi"] == xi and len(r["cores"]) >= 3:
                    bys[r["id"]] = float(np.median([k["r"] for k in r["cores"]]))
            v = np.array(list(bys.values()))
            out[f"cores_xi{xi}"] = dict(n=(len(rp), len(rm)), r_plus=float(np.median(rp)) if rp else None, r_minus=float(np.median(rm)) if rm else None,
                                        seed_spread=float((v.max() - v.min()) / np.median(v)) if v.size > 1 else None)
    out["RR4"] = dict(net_zero_all=all(r["net_always_zero"] for r in rows), pair_frac_min=min(r["pair_frac"] for r in rows))
    # mirrored and turned: frame counts swapped/equal before chaos (t <= 10)
    by = {r["id"]: r for r in rows}
    mir = []
    for r in rows:
        if r["variant"] in ("mirror", "turn"):
            b = by.get(r["id"].replace(f"-{r['variant']}-", "-base-"))
            if b:
                early = [(a, c) for a, c in zip(b["counts"], r["counts"]) if a[0] <= 10]
                same = all(a[1] == c[1] and a[2] == c[2] for a, c in early)    # n+ = n- always (periodic box), so a swap is equality
                mir.append(dict(id=r["id"], variant=r["variant"], early_equal=same, end=(b["nvort_end"], r["nvort_end"])))
    out["RR3_RR10"] = dict(n=len(mir), early_equal_frac=float(np.mean([m["early_equal"] for m in mir])) if mir else None, rows=mir)
    ck = REC / "p3-checks.json"
    if ck.exists():
        out["checks"] = json.loads(ck.read_text())
    (REC / "p3.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    for k, v in out.items():
        if k not in ("checks", "E5", "RR3_RR10"):
            print(k, v if not isinstance(v, dict) else {a: b for a, b in v.items() if a not in ("by_cell", "rows", "books_fail")})


class _Null:
    def __enter__(self):
        return self

    def __exit__(self, *a):
        pass


def slot(dev):
    import gpuslot
    return _Null() if dev == "cpu" else gpuslot.Slot(turn_s=600)


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    import memguard
    memguard.start()
    a = sys.argv[1:]
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d
    data = opt("--data", None)
    dev = opt("--device", "cuda")
    if a[0] == "run":
        N = int(opt("--level", "0"))
        cl = cells()
        if "--cells" in a:
            want = opt("--cells", "").split(",")
            cl = [c for c in cl if cell_id(*c) in want or c[0] in want]
        variants = tuple(opt("--variants", "base").split(","))
        seeds = tuple(int(s) for s in opt("--seeds", "0,1,2,3,4,5,6,7").split(","))
        run(dev, N, cl, data, prec=opt("--prec", "f32"), variants=variants, seeds=seeds)
    elif a[0] == "ref":
        run("cpu", 0, cells(), data, prec="f64", seeds=(0,))
    elif a[0] == "checks":
        with slot(dev):
            checks(dev, int(opt("--N", "512")))
    elif a[0] == "table":
        table()
    elif a[0] == "one":
        with slot(dev) as sl:
            o = batch(a[1], float(a[2]), float(a[3]), [0], int(a[4]), dev, "f32", "base", None, None if dev == "cpu" else sl)[0]
        print({k: v for k, v in o.items() if k not in ("counts", "circ", "cores")}, "circ", o["circ"][:3], "cores", o["cores"][:3])
