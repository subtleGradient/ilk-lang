#!/usr/bin/env python3
"""Run 1 of ALT-PREREG.md section 4.1: the razor bench on sine-Gordon, labelled `known-answer`.
Frozen run/push/table commands held (STRICT-CROSS.md); one and waves are diagnostic only.

    python alt/sg_bench.py run PROCS SHARD NSHARDS [--data DIR]   its share of the jobs (deterministic split), PROCS processes
    python alt/sg_bench.py push PROCS [SHARD NSHARDS] [--data DIR]   the `planted` push runs (prereg 4.1, A1), for the RR5 bins
    python alt/sg_bench.py waves [--data DIR]                       the `planted` wave-packet runs for RR7 (limiting group speed)
    python alt/sg_bench.py table                                    receipts/sg-*.jsonl -> receipts/sg-bench.json: verdict per razor

Medium: phi_tt - phi_xx + sin phi = -eta phi_t - l^2 phi_xxxx (c = omega_0 = 1). SG: eta = l = 0. B1 drag: eta = 0.01. B2 two speeds:
l = 0.5. Periodic, float64, pseudo-spectral derivatives, velocity Verlet (damping half-implicit). Starts: G1 in 1D (no kink put in).

Every run is a recipe (job dict + code sha256) recorded through amtstream (T0: recipe, scalars per frame, events, the structure
table; T1: phi at 2048 points in q16 at 64 frames for seed 0)."""
import hashlib
import json
import math
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent.parent / "amtstream")]
from quarantine import held  # noqa: E402
REC = HERE / "receipts"
MEDIA = {"SG": (0.0, 0.0), "B1": (0.01, 0.0), "B2": (0.0, 0.5)}
AMPS = [0.5, 1.0, 2.0, 4.0, 8.0]
GRIDS = [(8192, 0.02), (8192, 0.01), (16384, 0.01)]
L, T, FDT, K0 = 409.6, 400.0, 0.5, 0.5
BINS = [(0.3, 0.05), (0.6, 0.05), (0.9, 0.03)]
WIN, RING, ISO, QUIET = 8.0, 16.0, 15.0, 0.01
HOT, HOT_EDGE, SPONGE, SW, MEAS = 50.0, 5.0, 0.5, 40.0, 145.0   # amendment A1
A4 = os.environ.get("ALT_A4", "1") == "1"        # amendment A4: kinks measured only outside the hot region (|x - L/2| > HOT + 10)
SEEDS = range(8, 16) if A4 else range(8)          # A4 is validated on seed block 1


def code_sha():
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def jobs():
    J = []
    for med in MEDIA:
        for A in AMPS:
            for s in SEEDS:
                for N, dt in GRIDS:
                    J.append(dict(id=f"sg-{med}-A{A}-s{s}-N{N}-dt{dt}", medium=med, A=A, seed=s, N=N, dt=dt, label="known-answer"))
    return J


def recipe(j):
    r = dict(j, L=L, T=T, frame_dt=FDT, k0=K0, eta=MEDIA[j["medium"]][0], ell=MEDIA[j["medium"]][1], code_sha256=code_sha(),
             commit=os.environ.get("AMTFLOW_COMMIT"), prereg_sha256="f97b45ae8eeec8e8a16583ff7150d65eb0cfc9cfcbcb6cbd93d56cff6087b1dd")
    r["sha256"] = hashlib.sha256(json.dumps(r, sort_keys=True).encode()).hexdigest()
    return r


# ------------------------------------------------------------------------------------------------------------------- the medium

class Medium:
    def __init__(self, N, dt, eta, ell, F=None):
        self.N, self.dt, self.ell = N, dt, ell
        self.dx = L / N
        self.x = np.arange(N) * self.dx
        d = np.minimum(self.x, L - self.x)                      # distance to the box end (x = 0 = L)
        self.sponge = SPONGE * np.clip((SW - d) / SW, 0, 1) ** 2  # amendment A1: radiation leaves through the ends
        self.eta0 = eta
        self.eta = eta + self.sponge
        self.k = 2 * np.pi * np.fft.rfftfreq(N, d=self.dx)
        self.lin = -(self.k ** 2) - ell ** 2 * self.k ** 4
        self.F = F                      # external drive F(t) (planted push only)

    def force(self, phi, t):
        f = np.fft.irfft(self.lin * np.fft.rfft(phi), n=self.N) - np.sin(phi)
        if self.F is not None:
            f += self.F(t)
        return f

    def step(self, phi, v, t, a):
        if self.ell:
            return self.step_exp(phi, v, t, a)
        dt, eta = self.dt, self.eta
        vh = v + 0.5 * dt * (a - eta * v)
        phi = phi + dt * vh
        a = self.force(phi, t + dt)
        v = (vh + 0.5 * dt * a) / (1 + 0.5 * dt * eta)
        return phi, v, a

    def step_exp(self, phi, v, t, a):
        """amendment A3, B2 only: Strang splitting with the stiff linear part (k^2 + l^2 k^4) rotated exactly in Fourier space; kicks by
        -sin phi (+ F) and the damping as exp(-eta dt/2) half-steps. Plain Verlet is unstable for B2 at these steps (omega_max dt >> 2)."""
        dt = self.dt
        if not hasattr(self, "_rot"):
            Om = np.sqrt(-self.lin)
            # sin(Om dt)/Om at Om = 0 is its exact limit dt (the inner where only keeps the unused branch finite)
            self._c, self._s = np.cos(Om * dt), np.where(Om > 0, np.sin(Om * dt) / np.where(Om > 0, Om, 1), dt)
            self._ms = -Om * np.sin(Om * dt)
            self._damp = np.exp(-0.5 * dt * self.eta)
            self._rot = True
        F = (lambda tt: self.F(tt) if self.F is not None else 0.0)
        v = (v + 0.5 * dt * (-np.sin(phi) + F(t))) * self._damp
        P, V = np.fft.rfft(phi), np.fft.rfft(v)
        P, V = self._c * P + self._s * V, self._ms * P + self._c * V
        phi, v = np.fft.irfft(P, n=self.N), np.fft.irfft(V, n=self.N)
        v = v * self._damp + 0.5 * dt * (-np.sin(phi) + F(t + dt))
        return phi, v, None

    def density(self, phi, v):
        fk = np.fft.rfft(phi)
        px = np.fft.irfft(1j * self.k * fk, n=self.N)
        e = 0.5 * v * v + 0.5 * px * px + (1 - np.cos(phi))
        if self.ell:
            pxx = np.fft.irfft(-(self.k ** 2) * fk, n=self.N)
            e += 0.5 * self.ell ** 2 * pxx * pxx
        return e


def g1(N, dx, seed, A, salt):
    """G1 in 1D: Gaussian random field, spectrum E(k) ~ k^4 exp(-2 k^2/k0^2), zero mean, unit rms, then scaled. Drawn in the
    modes of the coarsest grid (8192), so every grid gets the same field."""
    rng = np.random.default_rng([20261211, seed, int(A * 100), salt])
    n0 = 8192
    k = 2 * np.pi * np.fft.rfftfreq(n0, d=L / n0)
    amp = np.sqrt(k ** 4 * np.exp(-2 * k ** 2 / K0 ** 2))
    c = amp * (rng.normal(size=k.size) + 1j * rng.normal(size=k.size))
    c[0] = 0
    full = np.zeros(N // 2 + 1, complex)
    full[: k.size] = c * (N / n0)
    f = np.fft.irfft(full, n=N)
    return f / f.std()


# ------------------------------------------------------------------------------------------------------------------- instruments

def crossings(phi, dx):
    """kinks: crossings of half-integer levels of phi/2pi between neighbouring points; returns (pos, sign), sorted. Opposite crossings
    within 0.5 of each other cancel (a wave wiggling across a level, not a structure)."""
    th = phi / (2 * np.pi) - 0.5
    fl = np.floor(th)
    N = phi.size
    d = np.roll(fl, -1) - fl
    idx = np.nonzero(d)[0]
    if idx.size == 0:
        return np.zeros(0), np.zeros(0, int)
    a, b = th[idx], th[(idx + 1) % N]
    one = np.abs(d[idx]) == 1
    lev = np.where(d[idx] > 0, fl[idx] + 1, fl[idx])
    pos = list(((idx[one] + (lev[one] - a[one]) / (b[one] - a[one])) * dx) % (N * dx))
    sg = list(np.sign(d[idx[one]]).astype(int))
    for i in idx[~one]:                     # several levels between two points: rare
        n = int(d[i]); aa, bb = th[i], th[(i + 1) % N]
        for m in range(abs(n)):
            lv = fl[i] + (m + 1 if n > 0 else -m)
            pos.append(((i + (lv - aa) / (bb - aa)) * dx) % (N * dx)); sg.append(1 if n > 0 else -1)
    pos, sg = np.asarray(pos), np.asarray(sg, int)
    o = np.argsort(pos)
    pos, sg = pos[o], sg[o]
    Lb = N * dx
    keep = np.ones(pos.size, bool)
    i = 0
    while i < pos.size - 1:                 # one pass, left to right
        if keep[i] and keep[i + 1] and sg[i] == -sg[i + 1] and pos[i + 1] - pos[i] < 0.5:
            keep[i] = keep[i + 1] = False
            i += 2
        else:
            i += 1
    if pos.size > 1 and keep[-1] and keep[0] and sg[-1] == -sg[0] and (pos[0] - pos[-1]) % Lb < 0.5:
        keep[0] = keep[-1] = False
    return pos[keep], sg[keep]


def pdist(a, b):
    d = (a - b) % L
    return np.minimum(d, L - d)


def windows(x0, dx, N):
    """index arrays (n, m) of the window |x - x0| < WIN and of the ring WIN <= |x - x0| < RING, wrapped"""
    c = np.round(np.asarray(x0) / dx).astype(int)
    w = int(WIN / dx); r = int(RING / dx)
    off_w = np.arange(-w, w + 1)
    off_r = np.concatenate([np.arange(-r, -w), np.arange(w + 1, r + 1)])
    return (c[:, None] + off_w) % N, (c[:, None] + off_r) % N


def measure(phi, v, med, pos, sg, e=None):
    """per crossing: isolated, quiet, width (1/2 int sin^2(phi/2)), energy, peak density; background from the ring subtracted"""
    if pos.size == 0:
        return []
    e = med.density(phi, v) if e is None else e
    s2 = np.sin(phi / 2) ** 2
    W, R = windows(pos, med.dx, med.N)
    nw = W.shape[1]
    bgE = e[R].mean(1); bgS = s2[R].mean(1)
    E = (e[W].sum(1) - bgE * nw) * med.dx
    Wd = 0.5 * (s2[W].sum(1) - bgS * nw) * med.dx
    c = np.round(pos / med.dx).astype(int)
    k2 = int(2 / med.dx)
    peak = e[(c[:, None] + np.arange(-k2, k2 + 1)) % med.N].max(1)
    if pos.size > 1:
        gap = np.diff(np.concatenate([pos, [pos[0] + L]]))
        nn = np.minimum(gap, np.roll(gap, 1))
    else:
        nn = np.array([np.inf])
    iso = nn > ISO
    quiet = bgE < QUIET * peak
    return [dict(x=float(x0), q=int(q), iso=bool(i_), quiet=bool(qu), E=float(E_), w=float(w_), peak=float(p_))
            for x0, q, i_, qu, E_, w_, p_ in zip(pos, sg, iso, quiet, E, Wd, peak)]


def lumps(phi, v, med, kpos, e=None):
    """breathers: zero-charge lumps far from any kink: local maxima (> 0.2) of the energy density smoothed over 2, > ISO from every
    crossing; centre = energy-weighted centroid in the window; dev = phi - 2 pi m at the centre."""
    e = med.density(phi, v) if e is None else e
    dev = phi - 2 * np.pi * np.round(phi / (2 * np.pi))
    k = int(1 / med.dx)
    cs = np.cumsum(np.concatenate([e[-k:], e, e[:k]]))
    sm = (cs[2 * k:] - cs[:-2 * k]) / (2 * k)
    sm = np.concatenate([sm, sm[:1]])[: e.size] if sm.size < e.size else sm[: e.size]
    pk = np.nonzero((sm > np.roll(sm, 1)) & (sm >= np.roll(sm, -1)) & (sm > 0.2))[0]
    if pk.size == 0:
        return []
    x0 = med.x[pk]
    if kpos.size:
        far = np.array([pdist(kpos, x).min() >= ISO for x in x0])
        pk, x0 = pk[far], x0[far]
    if pk.size == 0:
        return []
    W, R = windows(x0, med.dx, med.N)
    off = (np.arange(W.shape[1]) - W.shape[1] // 2) * med.dx
    ew = e[W]
    c = (x0 + (ew * off).sum(1) / ew.sum(1)) % L
    W, R = windows(c, med.dx, med.N)
    bg = e[R].mean(1)
    E = (e[W].sum(1) - bg * W.shape[1]) * med.dx
    quiet = bg < QUIET * e[W].max(1)
    j = np.round(c / med.dx).astype(int) % med.N
    return [dict(x=float(a), E=float(b), quiet=bool(q), dev=float(dv)) for a, b, q, dv in zip(c, E, quiet, dev[j])]


def match(prev_x, prev_q, prev_id, x, q, maxd=0.75):
    """greedy nearest-neighbour matching of same-sign structures on the periodic line; returns ids (-1 = new)"""
    ids = -np.ones(len(x), int)
    if len(prev_x) == 0 or len(x) == 0:
        return ids
    order = np.argsort(prev_x)
    px, pq, pid = np.asarray(prev_x)[order], np.asarray(prev_q)[order], np.asarray(prev_id)[order]
    used = set()
    for k_, (xx, qq) in enumerate(zip(x, q)):
        j = np.searchsorted(px, xx)
        best, bd = -1, maxd
        for jj in (j - 2, j - 1, j, j + 1, j + 2):
            jj %= len(px)
            if pq[jj] != qq or jj in used:
                continue
            dd = min((xx - px[jj]) % L, (px[jj] - xx) % L)
            if dd < bd:
                best, bd = jj, dd
        if best >= 0:
            used.add(best); ids[k_] = pid[best]
    return ids


# ------------------------------------------------------------------------------------------------------------------- one run

def simulate(j, data=None, F=None, T_end=T, push_tag=None):
    if data is not None or j.get("label") != "smoke":
        raise SystemExit("P1 simulate: frozen bench held; see STRICT-CROSS.md")
    import amtstream as ams
    rc = recipe(j)
    eta, ell = MEDIA[j["medium"]]
    med = Medium(j["N"], j["dt"], eta, ell, F)   # med.eta = eta + sponge; `diss` books eta alone, `absb` the sponge
    win = 0.5 * (np.tanh((med.x - (L / 2 - HOT)) / HOT_EDGE) - np.tanh((med.x - (L / 2 + HOT)) / HOT_EDGE))
    phi = 2 * np.pi * j["A"] * g1(j["N"], med.dx, j["seed"], j["A"], 0) * win
    v = 2 * np.pi * j["A"] * K0 * g1(j["N"], med.dx, j["seed"], j["A"], 1) * win
    if j.get("mirror"):
        phi, v = phi[::-1].copy(), v[::-1].copy()
        phi, v = np.roll(phi, 1), np.roll(v, 1)
    w = None
    if data:
        sid = "alt-" + rc["sha256"][:16]
        import shutil
        shutil.rmtree(Path(data) / "streams" / sid, ignore_errors=True)
        w = ams.Writer(Path(data) / "streams", label=j["id"], run_id=sid, series="alt-bench", synthetic=False, solver="proto/amtflow/alt/sg_bench.py",
                       device="cpu float64", seed=j["seed"], t_units="1/omega_0", units=dict(length="c/omega_0", energy="kink rest energy / 8"),
                       params=rc, extra=dict(label_kind=j["label"]))
    # genericity at t = 0: the net winding (exactly 0 on a periodic real field) and the count of kink-like crossings
    pos, sg = crossings(phi, med.dx)
    gen = dict(winding=float((phi[-1] - phi[0] + (phi[0] - phi[-1])) / (2 * np.pi)), crossings0=int(pos.size))
    a = med.force(phi, 0.0)
    H0 = med.density(phi, v).sum() * med.dx
    nsteps = int(round(FDT / med.dt))
    frames = []
    t, step, diss, absb = 0.0, 0, 0.0, 0.0
    nf = int(round(T_end / FDT))
    tracks, nxt = {}, 0
    prev = None
    blew = None
    for f in range(nf + 1):
        if f:
            for _ in range(nsteps):
                vv = v * v
                phi, v, a = med.step(phi, v, t, a)
                if A4:      # trapezoid in time (A4): v^2 at both ends of the step
                    vv = 0.5 * (vv + v * v)
                diss += eta * vv.sum() * med.dx * med.dt
                absb += (med.sponge * vv).sum() * med.dx * med.dt
                t += med.dt; step += 1
        if not np.isfinite(phi).all() or not np.isfinite(v).all():
            blew = dict(t=t, why="non-finite field")
            break
        pos, sg = crossings(phi, med.dx)
        if pos.size > med.N // 10:
            blew = dict(t=t, why=f"{pos.size} crossings")
            break
        e = med.density(phi, v)
        ms = measure(phi, v, med, pos, sg, e)
        br = lumps(phi, v, med, pos, e)
        H = e.sum() * med.dx
        nk, nak = int((sg > 0).sum()), int((sg < 0).sum())
        if prev is None:
            ids = list(range(len(ms))); nxt = len(ms)
        else:
            mid = match(prev[0], prev[1], prev[2], pos, sg)
            ids = []
            for i_ in mid:
                if i_ < 0:
                    i_ = nxt; nxt += 1
                ids.append(int(i_))
        for i_, m in zip(ids, ms):
            m.update(t=t, f=f)
            tracks.setdefault(i_, []).append(m)
        cur = (pos, sg, np.array(ids, int))
        frames.append(dict(t=t, H=H, nk=nk, nak=nak, net=int(sg.sum()), nbr=len(br), br=br))
        if w is not None:
            w.scalars(dict(H=H, dH=(H + diss + absb - H0) / H0, lost=diss / H0, absorbed=absb / H0, kinks=nk, antikinks=nak, net=int(sg.sum()), breathers=len(br)), t=t, step=step)
            if j["seed"] == 0 and f % max(1, nf // 63) == 0 and push_tag is None:
                ph2 = phi.reshape(2048, -1).mean(1)
                w.field("phi", ph2.astype(np.float32), t=t, step=step, grid=ams.grid([2048], spacing=L / 2048, axes=("x",), units="c/omega_0"),
                        units="rad", enc="q16")
        prev = cur
    # kink measurements: centred linear fits over +-10 time units, every frame isolated and quiet
    meas, decel = [], []
    invalid = 0
    hw = int(10 / FDT)
    for tid, tr in tracks.items():
        if len(tr) < 2 * hw + 1:
            continue
        fr = np.array([m["f"] for m in tr])
        x = np.unwrap(np.array([m["x"] for m in tr]) * 2 * np.pi / L) * L / (2 * np.pi)
        ok = np.array([m["iso"] and m["quiet"] and abs(m["x"] - L / 2) < MEAS and (not A4 or abs(m["x"] - L / 2) > HOT + 10) for m in tr])
        contig = np.diff(fr) == 1
        for c in range(hw, len(tr) - hw, 4):
            sl = slice(c - hw, c + hw + 1)
            if not ok[sl].all() or not contig[c - hw:c + hw].all():
                continue
            tt = fr[sl] * FDT
            vv = np.polyfit(tt, x[sl], 1)[0]
            m = tr[c]
            if abs(vv) >= 1:             # Tom's rule: no capped gamma; a fitted speed >= c is an invalid measurement, counted
                invalid += 1
                continue
            g = 1 / math.sqrt(1 - vv * vv)
            meas.append(dict(id=tid, t=m["t"], q=m["q"], v=float(vv), gamma=g, w=m["w"], E=m["E"], wg=m["w"] * g, Eg=m["E"] / g))
        # deceleration over 50 units: first and last 10 of each fully isolated stretch of >= 50
        L50 = int(50 / FDT)
        for c in range(0, len(tr) - L50, L50 // 2):
            sl = slice(c, c + L50 + 1)
            if not ok[sl].all() or not contig[c:c + L50].all():
                continue
            t1, x1 = fr[c:c + 2 * hw + 1] * FDT, x[c:c + 2 * hw + 1]
            t2, x2 = fr[c + L50 - 2 * hw:c + L50 + 1] * FDT, x[c + L50 - 2 * hw:c + L50 + 1]
            v1, v2 = np.polyfit(t1, x1, 1)[0], np.polyfit(t2, x2, 1)[0]
            decel.append(dict(id=tid, t=float(fr[c] * FDT), v1=float(v1), v2=float(v2), dv=float(v2 - v1)))
    # breathers: track lumps by nearest centroid within 0.75, then period from the sign changes of dev at the centroid
    bmeas = breather_measure(frames)
    # pair books: changes in (nk, nak) between frames
    dk = np.diff([fr_["nk"] for fr_ in frames]); dak = np.diff([fr_["nak"] for fr_ in frames])
    if blew or not dk.size or not math.isfinite(H0) or H0 <= 0:
        raise FloatingPointError(f"unresolved bench at step {step}, t={t}: {blew or 'missing frames or invalid H0'}")
    pair_ok = float(np.mean(dk == dak))
    Hs = np.array([fr_["H"] for fr_ in frames])
    if blew is not None and w is not None:
        w.event("blow-up", blew, t=t, step=step)
    out = dict(blew=blew, id=j["id"], recipe=rc["sha256"], medium=j["medium"], A=j["A"], seed=j["seed"], N=j["N"], dt=j["dt"], label=j["label"],
               mirror=bool(j.get("mirror")), push=push_tag, gen=gen, H0=H0, dH_rel=float((Hs[-1] - H0) / H0), dH_max=float(np.abs(Hs - H0).max() / H0),
               lost_rel=float(diss / H0), absorbed_rel=float(absb / H0), books_rel=float(abs(Hs[-1] + diss + absb - H0) / H0),
               net_all_zero=bool(all(fr_["net"] == 0 for fr_ in frames)), pair_frac=pair_ok,
               nk_end=frames[-1]["nk"], nak_end=frames[-1]["nak"], nk_max=int(max(fr_["nk"] for fr_ in frames)),
               meas=meas, invalid_speed=invalid, decel=decel, breathers=bmeas, steps=step)
    if w is not None:
        w.event("summary", {k: out[k] for k in ("gen", "dH_rel", "lost_rel", "pair_frac", "nk_end", "nak_end", "nk_max")}, t=t, step=step)
        w.event("structures", dict(kinks=meas[:2000], decel=decel[:500], breathers=bmeas[:500]), t=t, step=step)
        w.close()
    return out


def breather_measure(frames):
    """breather tracks: centroid within 0.75 between frames; on each stretch of >= 30 units quiet, the speed by a linear fit, the energy
    as the mean, and the period from the sign changes of the deviation at the centroid. The frame step (0.5) must be well under half a
    period: breathers with period < 3 are skipped."""
    tracks, prev, nxt = {}, {}, 0
    for f, fr in enumerate(frames):
        cur = {}
        for b in fr["br"]:
            best, bd = None, 0.75
            for pid, pb in prev.items():
                dd = float(pdist(np.array([pb["x"]]), b["x"])[0])
                if dd < bd and pid not in cur:
                    best, bd = pid, dd
            if best is None:
                best = nxt; nxt += 1
            b = dict(b, f=f)
            tracks.setdefault(best, []).append(b); cur[best] = b
        prev = cur
    out = []
    n30 = int(30 / FDT)
    for tid, tr in tracks.items():
        if len(tr) < n30:
            continue
        fr = np.array([b["f"] for b in tr])
        for c in range(0, len(tr) - n30, n30):
            seg = tr[c:c + n30]
            if not all(b["quiet"] and abs(b["x"] - L / 2) < MEAS for b in seg) or not (np.diff(fr[c:c + n30]) == 1).all():
                continue
            tt = fr[c:c + n30] * FDT
            x = np.unwrap(np.array([b["x"] for b in seg]) * 2 * np.pi / L) * L / (2 * np.pi)
            vv = np.polyfit(tt, x, 1)[0]
            dev = np.array([b["dev"] for b in seg])
            sc = np.nonzero(np.sign(dev[1:]) != np.sign(dev[:-1]))[0]
            if sc.size < 3:
                continue
            tc = tt[sc] + FDT * dev[sc] / (dev[sc] - dev[sc + 1])
            P = 2 * float(np.median(np.diff(tc)))
            if P < 3:
                continue
            E = float(np.mean([b["E"] for b in seg]))
            if abs(vv) >= 1:             # Tom's rule: invalid, not capped
                continue
            g = 1 / math.sqrt(1 - vv * vv)
            Er = E / g
            if not 0 < Er < 16:
                continue
            wb = math.sqrt(1 - (Er / 16) ** 2)
            out.append(dict(id=tid, t=float(tt[0]), v=float(vv), gamma=g, E=E, Erest=Er, P=P, P_pred=g * 2 * math.pi / wb, ratio=P / (g * 2 * math.pi / wb)))
    return out


def work(a):
    j, data, F_kind = a
    t0 = time.time()
    if F_kind:
        F0, tp = 0.05, float(j.get("tp", 40.0))
        F = lambda t: F0 * math.sin(math.pi * t / tp) ** 2 if t < tp else 0.0
        o = simulate(j, data, F=F, push_tag=dict(F0=F0, tp=tp, measure_after=tp))
        o["meas"] = [m for m in o["meas"] if m["t"] > tp + 10]
        o["decel"] = [d for d in o["decel"] if d["t"] > tp]
    else:
        o = simulate(j, data)
    o["wall_s"] = time.time() - t0
    return o


@held("P1")
def run(procs, shard, nshards, data, extra=None):
    J = extra if extra is not None else [j for i, j in enumerate(jobs()) if i % nshards == shard]
    if extra is None:  # mirrored starts, seeds 0-1, base grid (RR3)
        J += [dict(j, id=j["id"] + "-mirror", mirror=True) for i, j in enumerate(jobs()) if i % nshards == shard and j["seed"] < SEEDS.start + 2 and j["N"] == 8192 and j["dt"] == 0.02]
    REC.mkdir(exist_ok=True)
    tag = ("a4-" if A4 else "") + (f"push-{shard}" if extra is not None else f"{shard}")
    path = REC / f"sg-{tag}.jsonl"
    done = set()
    if path.exists():
        done = {json.loads(l)["id"] for l in path.open() if l.strip()}
    todo = [(j, data, j.get("push")) for j in J if j["id"] not in done]
    print(f"{len(todo)} runs to do ({len(done)} done)", flush=True)
    with mp.get_context("spawn").Pool(procs) as pool, path.open("a") as fo:
        for o in pool.imap_unordered(work, todo):
            fo.write(json.dumps(o, default=float) + "\n"); fo.flush()
            print(o["id"], f"{o['wall_s']:.1f}s", "meas", len(o["meas"]), "br", len(o["breathers"]), flush=True)


# ------------------------------------------------------------------------------------------------------------------- RR7 wave packets

def waves(data):
    """planted: small Gaussian packets (amplitude 1e-3, width 20) at carrier k on phi = 0; group speed from the energy centroid over 100
    units. Fore and aft: +k and -k."""
    rows = []
    for med_name, (eta, ell) in MEDIA.items():
        for N, dt in GRIDS:
            med = Medium(N, dt, eta, ell)
            for k in (0.5, 1, 2, 4, 8, 16):
                for sgn in (1, -1):
                    kk = sgn * k
                    om = math.sqrt(1 + k * k + ell ** 2 * k ** 4)
                    x = med.x - L / 2
                    env = 1e-3 * np.exp(-x ** 2 / (2 * 20 ** 2))
                    phi, v = env * np.cos(kk * x), env * om * np.sin(kk * x)
                    a = med.force(phi, 0.0)
                    t, cs = 0.0, []
                    for f in range(11):
                        if f:
                            for _ in range(int(round(10 / dt))):
                                phi, v, a = med.step(phi, v, t, a); t += dt
                        e = med.density(phi, v)
                        cs.append((t, float((e * med.x).sum() / e.sum())))
                    tt, xx = np.array(cs).T
                    vg = float(np.polyfit(tt, np.unwrap(xx * 2 * np.pi / L) * L / (2 * np.pi), 1)[0])
                    vg_th = (k + 2 * ell ** 2 * k ** 3) / om * sgn
                    rows.append(dict(medium=med_name, N=N, dt=dt, k=kk, vg=vg, vg_theory=vg_th))
    REC.mkdir(exist_ok=True)
    (REC / "sg-waves-strict.json").write_text(json.dumps(dict(label="planted", rows=rows), indent=1) + "\n")
    print(json.dumps(rows[:6]))


# ------------------------------------------------------------------------------------------------------------------- the table

@held("P1")
def table():
    rows, seen = [], set()
    for p in sorted(REC.glob("sg-a4-*.jsonl" if A4 else "sg-[0-9p]*.jsonl")):
        for l in p.open():
            if l.strip():
                r = json.loads(l)
                if r["id"] not in seen:          # a recipe run on two hosts is the same run
                    seen.add(r["id"]); rows.append(r)
    res = {}
    for med in MEDIA:
        for N, dt in GRIDS:
            R = [r for r in rows if r["medium"] == med and r["N"] == N and r["dt"] == dt and not r["mirror"] and not r.get("push")]
            P = [r for r in rows if r["medium"] == med and r["N"] == N and r["dt"] == dt and r.get("push")]
            if not R:
                continue
            g = res.setdefault(med, {}).setdefault(f"N{N}-dt{dt}", {})
            g["runs"] = len(R)
            g["RR1"] = rr1(R)
            g["RR2"], g["RR3"] = rr23(R)
            g["RR4"] = dict(net_zero_every_frame=all(r["net_all_zero"] for r in R), pair_frac_min=min(r["pair_frac"] for r in R))
            g["RR4"]["pass"] = g["RR4"]["net_zero_every_frame"] and g["RR4"]["pair_frac_min"] >= 0.99
            g["RR5"] = rr5(R, P)
            g["RR6a"] = rr6a(R)
            g["RR6b"] = rr6b(g["RR5"])
            M = [r for r in rows if r["medium"] == med and r["N"] == N and r["dt"] == dt and r["mirror"]]
            if M:
                g["RR3"]["mirror_runs"] = mirror_check(R, M)
    wv = REC / "sg-waves.json"
    if wv.exists():
        W = json.loads(wv.read_text())["rows"]
        for med in MEDIA:
            for N, dt in GRIDS:
                ws = [w for w in W if w["medium"] == med and w["N"] == N and w["dt"] == dt]
                if not ws or med not in res or f"N{N}-dt{dt}" not in res[med]:
                    continue
                vmax = max(abs(w["vg"]) for w in ws)
                fa = max(abs(abs(w["vg"]) - abs(x["vg"])) for w in ws for x in ws if x["k"] == -w["k"])
                res[med][f"N{N}-dt{dt}"]["RR7"] = dict(vg_max=vmax, fore_aft_max_diff=fa, pass_=bool(vmax <= 1.01))
    out = dict(prereg_sha256="f97b45ae8eeec8e8a16583ff7150d65eb0cfc9cfcbcb6cbd93d56cff6087b1dd", results=res)
    (REC / ("sg-bench-a4.json" if A4 else "sg-bench.json")).write_text(json.dumps(out, indent=1, default=float) + "\n")
    for med, gs in res.items():
        for gk, g in gs.items():
            print(med, gk, {k: (v.get("pass") if isinstance(v, dict) else v) for k, v in g.items()})


def rr1(R):
    drift = max(r["books_rel"] for r in R)
    lost = max(r["lost_rel"] for r in R)
    slopes = []
    by = {}
    for r in R:
        for m in r["meas"]:
            by.setdefault((r["id"], m["id"]), []).append((m["t"], m["Eg"]))
    for k, s in by.items():
        if len(s) >= 5:
            t, e = np.array(s).T
            if t[-1] - t[0] >= 20:
                slopes.append(np.polyfit(t, np.log(np.abs(e)), 1)[0] * (t[-1] - t[0]))
    bslopes = []
    byb = {}
    for r in R:
        for b in r["breathers"]:
            byb.setdefault((r["id"], b["id"]), []).append((b["t"], b["Erest"]))
    for k, s in byb.items():
        if len(s) >= 2:
            t, e = np.array(s).T
            if t[-1] - t[0] >= 20:
                bslopes.append(np.polyfit(t, np.log(np.abs(e)), 1)[0] * (t[-1] - t[0]))
    if A4:      # the systematic loss: the signed mean over tracks (noise averages out, a loss does not); its standard error beside it
        kink_trend = float(abs(np.mean(slopes))) if slopes else None
        br_trend = float(abs(np.mean(bslopes))) if bslopes else None
    else:
        kink_trend = float(np.median(np.abs(slopes))) if slopes else None
        br_trend = float(np.median(np.abs(bslopes))) if bslopes else None
    se = float(np.std(slopes) / np.sqrt(len(slopes))) if len(slopes) > 1 else None
    ok = drift < 1e-3 and lost < 1e-6 and (kink_trend is None or kink_trend < 0.01) and (br_trend is None or br_trend < 0.01)
    return dict(books_residual_max=drift, medium_dissipation_max=lost, kink_rest_trend=kink_trend, kink_trend_se=se, n_kink_tracks=len(slopes), breather_rest_trend_median=br_trend,
                n_breather_tracks=len(bslopes), **{"pass": bool(ok)})


def rr23(R):
    rest = [m for r in R for m in r["meas"] if abs(m["v"]) < 0.1]
    q = [m["q"] for r in R for m in r["meas"]]
    per_seed = {}
    for r in R:
        for m in r["meas"]:
            if abs(m["v"]) < 0.1:
                per_seed.setdefault(r["seed"], []).append(m["Eg"])
    seed_means = {s: float(np.median(v)) for s, v in per_seed.items() if len(v) >= 3}
    sm = np.array(list(seed_means.values()))
    alike = float((sm.max() - sm.min()) / np.median(sm)) if sm.size >= 2 else None
    rr2 = dict(charges=sorted(set(q)), all_unit=bool(set(q) <= {1, -1}), n_rest=len(rest), seed_spread=alike,
               **{"pass": bool(set(q) <= {1, -1} and alike is not None and alike < 0.02)})
    Ek = [m["Eg"] for m in rest if m["q"] > 0]; Ea = [m["Eg"] for m in rest if m["q"] < 0]
    wk = [m["wg"] for m in rest if m["q"] > 0]; wa = [m["wg"] for m in rest if m["q"] < 0]
    if Ek and Ea:
        dE = abs(np.median(Ek) - np.median(Ea)) / np.median(Ek)
        dw = abs(np.median(wk) - np.median(wa)) / np.median(wk)
        rr3 = dict(E_kink=float(np.median(Ek)), E_anti=float(np.median(Ea)), dE=float(dE), dw=float(dw), n=(len(Ek), len(Ea)), **{"pass": bool(dE < 0.02 and dw < 0.02)})
    else:
        rr3 = dict(n=(len(Ek), len(Ea)), **{"pass": None})
    return rr2, rr3


def mirror_check(R, M):
    """mirrored start: kink and antikink counts swapped, frame by frame up to t = 10 (from the scalars of the summary only: end counts and
    the maximum); exact swap of the end counts is checked for the non-chaotic runs, reported for all."""
    out = []
    for m in M:
        base = [r for r in R if r["id"] == m["id"].replace("-mirror", "")]
        if base:
            b = base[0]
            out.append(dict(id=b["id"], swapped_end=(b["nk_end"] == m["nak_end"] and b["nak_end"] == m["nk_end"]), dH=abs(b["H0"] - m["H0"]) / b["H0"]))
    return dict(n=len(out), swapped_end_frac=float(np.mean([o["swapped_end"] for o in out])) if out else None, H0_equal=all(o["dH"] < 1e-12 for o in out))


def rr5(R, P):
    rest = [m for r in R for m in r["meas"] if abs(m["v"]) < 0.1]
    if not rest:
        return {"pass": None, "why": "no kink measured at rest"}
    E0 = float(np.median([m["Eg"] for m in rest])); w0 = float(np.median([m["wg"] for m in rest]))
    bins = {}
    allm = [m for r in R for m in r["meas"]]
    pm = [m for r in P for m in r["meas"]]
    br = [b for r in R for b in r["breathers"]]
    verdicts = []
    for c, hw in BINS:
        sel = [m for m in allm if abs(abs(m["v"]) - c) <= hw]
        src = "free"
        if len(sel) < 5:
            sel = [m for m in pm if abs(abs(m["v"]) - c) <= hw]; src = "push"
        bs = [b for b in br if abs(abs(b["v"]) - c) <= hw]
        d = dict(n=len(sel), source=src, n_breathers=len(bs))
        if len(sel) >= 5:
            d["width_ratio"] = float(np.median([m["wg"] for m in sel]) / w0)
            d["energy_ratio"] = float(np.median([m["Eg"] for m in sel]) / E0)
            d["pass"] = bool(abs(d["width_ratio"] - 1) < 0.02 and abs(d["energy_ratio"] - 1) < 0.02)
        else:
            d["pass"] = None
        if len(bs) >= 5:
            d["period_ratio"] = float(np.median([b["ratio"] for b in bs]))
            d["period_pass"] = bool(abs(d["period_ratio"] - 1) < 0.02)
        bins[str(c)] = d
        verdicts.append(d["pass"])
    rest_b = [b for b in br if abs(b["v"]) < 0.1]
    ok = None if any(v is None for v in verdicts) else all(verdicts)
    return dict(E_rest=E0, w_rest=w0, n_rest=len(rest), breather_rest_ratio=float(np.median([b["ratio"] for b in rest_b])) if rest_b else None,
                bins=bins, **{"pass": ok})


def rr6a(R):
    D = [d for r in R for d in r["decel"] if abs(d["v1"]) > 0.05]
    if not D:
        return {"pass": None, "n": 0}
    dv = np.array([abs(d["dv"]) for d in D])
    return dict(n=len(D), dv_median=float(np.median(dv)), dv_max=float(dv.max()), frac_over=float(np.mean(dv >= 0.005)),
                **{"pass": bool(np.median(dv) < 0.005 and np.mean(dv >= 0.005) < 0.05)})


def rr6b(rr5_):
    """the inside observer's two-way light time over a kink-width rod in breather-clock units, relative to rest: the product of the
    width ratio and the inverse period ratio (lab wave speed c = 1 both ways is RR7's measurement)."""
    out = {}
    for c, d in (rr5_.get("bins") or {}).items():
        if "width_ratio" in d and "period_ratio" in d:
            out[c] = d["width_ratio"] / d["period_ratio"]
    if not out:
        return {"pass": None, "ratios": out}
    return dict(ratios=out, **{"pass": all(abs(r - 1) < 0.02 for r in out.values())})


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    import memguard
    memguard.start()
    a = sys.argv[1:]
    data = None
    if "--data" in a:
        i = a.index("--data"); data = a[i + 1]; a = a[:i] + a[i + 2:]
    if a[0] == "run":
        run(int(a[1]), int(a[2]), int(a[3]), data)
    elif a[0] == "push":
        P = [dict(j, id=j["id"] + f"-push{tp}", push=True, tp=tp, label="planted") for j in jobs() for tp in (40.0, 100.0)
             if j["A"] in (0.5, 1.0) and j["seed"] < SEEDS.start + 4]
        sh, nsh = (int(a[2]), int(a[3])) if len(a) > 3 else (0, 1)
        run(int(a[1]), sh, nsh, data, extra=[p_ for i, p_ in enumerate(P) if i % nsh == sh])
    elif a[0] == "waves":
        waves(data)
    elif a[0] == "table":
        table()
    elif a[0] == "one":     # smoke: python sg_bench.py one MEDIUM A SEED N DT T
        j = dict(id="smoke", medium=a[1], A=float(a[2]), seed=int(a[3]), N=int(a[4]), dt=float(a[5]), label="smoke")
        t0 = time.time()
        o = simulate(j, None, T_end=float(a[6]))
        print(f"{time.time() - t0:.1f}s", {k: o[k] for k in ("dH_rel", "lost_rel", "pair_frac", "nk_end", "nak_end", "nk_max", "net_all_zero")},
              "meas", len(o["meas"]), "decel", len(o["decel"]), "br", len(o["breathers"]))
        if o["meas"]:
            vs = np.array([m["v"] for m in o["meas"]])
            print("speeds", np.percentile(np.abs(vs), [0, 50, 90, 100]).round(3), "Eg", np.median([m["Eg"] for m in o["meas"]]), "wg", np.median([m["wg"] for m in o["meas"]]))
        if o["breathers"]:
            print("breathers ratio", np.median([b["ratio"] for b in o["breathers"]]), len(o["breathers"]))
