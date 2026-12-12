#!/usr/bin/env python3
"""amtflow: the fast torch tier (CUDA float32 on the GTX 1080, MPS float32 on the M4, CPU float64 for debugging).

Many independent runs per GPU: every field is [B, 3, N, N, N], and nu, dt, t are per run. The state is the truncated
velocity spectrum in compact form, [B, 3, 2K+1, 2K+1, K+1] with K = (N-1)//3, which is 30% of the full half spectrum.
The law is ../ref/spec.py; check.py holds this file to it.

    g = Grid(128, L=TAU, device="cuda")
    s = Flow(g, uh, nu=[...])                 # uh = g.compact(...), or tubes(g, curves...)
    s.run(t_end, cfl=0.8, every=..., on=callback)

Plug points: Flow(terms=[...]) adds forces (a term sees u, w on the grid and returns a force on the grid, or adds to the
spectrum), Flow(decay=...) replaces nu k^2 by any real linear decay rate, and an initial condition is any spectrum.
"""
from __future__ import annotations

from strict import STRICT, Unresolved, require_valid
import math

import numpy as np
import torch

TAU = 2 * math.pi
DIAGS = ["energy", "enstrophy", "helicity", "w_max", "u_max", "s_max", "div_rms", "two_ss"]


def pick_device(name=None):
    if name:
        return torch.device(name)
    return torch.device("cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu")


class Grid:
    def __init__(self, N, L=TAU, device=None, dtype=torch.float32):
        self.N, self.L, self.K = N, float(L), (N - 1) // 3
        self.dev, self.dt = pick_device(device), dtype
        self.cdt = torch.complex64 if dtype == torch.float32 else torch.complex128
        self.dx, self.k0 = self.L / N, TAU / self.L
        K = self.K
        k = torch.cat([torch.arange(0, K + 1), torch.arange(-K, 0)]).to(self.dev, dtype) * self.k0
        self.k1, self.kz1 = k, k[: K + 1]
        self.kx, self.ky, self.kz = k[:, None, None], k[None, :, None], self.kz1[None, None, :]
        self.k2 = self.kx ** 2 + self.ky ** 2 + self.kz ** 2
        self.k2i = torch.where(self.k2 > 0, 1 / torch.where(self.k2 > 0, self.k2, torch.ones_like(self.k2)), 0 * self.k2)
        self.wt = torch.full((K + 1,), 2.0, device=self.dev, dtype=dtype)     # Parseval weight of the half spectrum
        self.wt[0] = 1.0

    # ---- transforms
    def phys(self, fh):
        """compact spectrum [..., 2K+1, 2K+1, K+1] -> grid"""
        N, K = self.N, self.K
        full = torch.zeros(*fh.shape[:-3], N, N, N // 2 + 1, dtype=self.cdt, device=self.dev)
        lo, hi = slice(0, K + 1), slice(K + 1, 2 * K + 1)
        Lo, Hi = slice(0, K + 1), slice(N - K, N)
        for a, A in ((lo, Lo), (hi, Hi)):
            for b, B in ((lo, Lo), (hi, Hi)):
                full[..., A, B, : K + 1] = fh[..., a, b, :]
        return torch.fft.irfftn(full, s=(N, N, N), dim=(-3, -2, -1), norm="forward")

    def compact(self, f):
        """grid -> truncated compact spectrum"""
        N, K = self.N, self.K
        F = torch.fft.rfftn(f, dim=(-3, -2, -1), norm="forward")
        out = torch.empty(*F.shape[:-3], 2 * K + 1, 2 * K + 1, K + 1, dtype=self.cdt, device=self.dev)
        lo, hi = slice(0, K + 1), slice(K + 1, 2 * K + 1)
        Lo, Hi = slice(0, K + 1), slice(N - K, N)
        for a, A in ((lo, Lo), (hi, Hi)):
            for b, B in ((lo, Lo), (hi, Hi)):
                out[..., a, b, :] = F[..., A, B, : K + 1]
        return out

    # ---- spectral operators on compact [B, 3, ...]
    def project(self, fh):
        d = (self.kx * fh[:, 0] + self.ky * fh[:, 1] + self.kz * fh[:, 2]) * self.k2i
        out = torch.stack([fh[:, 0] - self.kx * d, fh[:, 1] - self.ky * d, fh[:, 2] - self.kz * d], 1)
        out[..., 0, 0, 0] = 0
        return out

    def curl(self, uh):
        x, y, z = uh[:, 0], uh[:, 1], uh[:, 2]
        return torch.stack([self.ky * z - self.kz * y, self.kz * x - self.kx * z, self.kx * y - self.ky * x], 1) * 1j

    def uncurl(self, wh):
        """the zero-mean solenoidal velocity whose curl is the solenoidal part of wh"""
        return self.curl(wh) * self.k2i

    def clean(self, u):
        return self.project(self.compact(u))

    def sphere(self):
        """the alternative dealiasing rule: also drop the corners, |k| > K"""
        m = (self.k2 <= (self.K * self.k0) ** 2 * (1 + 1e-6)).to(self.dt)
        P = self.project
        self.project = lambda fh: P(fh) * m


def cross(a, b):
    return torch.stack([a[:, 1] * b[:, 2] - a[:, 2] * b[:, 1], a[:, 2] * b[:, 0] - a[:, 0] * b[:, 2],
                        a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]], 1)


# ------------------------------------------------------------------------------------------- initial conditions

def blobs(g: Grid, X, A, a, chunk=512, raw=False):
    """compact velocity spectrum of S Gaussian vortex blobs per run (spec.k_blobs): the exact truncated Fourier
    series of the periodic Biot-Savart velocity, as one matrix product over the blobs. X, A [B,S,3]; a [B,S].
    raw: the spectrum of the Gaussian sum itself (for velocity puffs: project it)."""
    X, A, a = (torch.as_tensor(np.asarray(q), dtype=g.dt, device=g.dev) for q in (X, A, a))
    B, S, _ = X.shape
    n, m = 2 * g.K + 1, g.K + 1
    out = []
    for b in range(B):
        re = torch.zeros(3, n * n, m, dtype=g.dt, device=g.dev)
        im = torch.zeros_like(re)
        for s in range(0, S, chunk):
            x, al, w = X[b, s:s + chunk], A[b, s:s + chunk], a[b, s:s + chunk]
            def ph(k, q):                                          # e^{-ikq} e^{-k^2 a^2/4}, real and imaginary parts
                t, d = k[:, None] * q[None], torch.exp(-(k[:, None] * w[None]) ** 2 / 4)
                return torch.cos(t) * d, -torch.sin(t) * d
            xr, xi = ph(g.k1, x[:, 0])
            yr, yi = ph(g.k1, x[:, 1])
            zr, zi = ph(g.kz1, x[:, 2])
            pr = (xr[:, None] * yr[None] - xi[:, None] * yi[None]).reshape(n * n, -1)
            pi = (xr[:, None] * yi[None] + xi[:, None] * yr[None]).reshape(n * n, -1)
            for c in range(3):
                qr, qi = pr * al[:, c], pi * al[:, c]
                re[c] += qr @ zr.T - qi @ zi.T
                im[c] += qr @ zi.T + qi @ zr.T
        out.append(torch.complex(re, im).reshape(3, n, n, m) / g.L ** 3)
    out = torch.stack(out)
    return out if raw else g.project(g.uncurl(out))


def tube(X, gamma, a, n=None):
    """blobs (X, A, a) of a closed vortex tube: X [n,3] points at equal steps of a periodic parameter; A = gamma X' dq
    by spectral differentiation. `a` is a number or [n] (a varying core). Sample densely: spacing < a/2."""
    X = np.asarray(X, np.float64)
    q = np.fft.fftfreq(len(X), 1 / len(X))
    if len(X) % 2 == 0:
        q[len(X) // 2] = 0
    D = np.fft.ifft(1j * q[:, None] * np.fft.fft(X, axis=0), axis=0).real * TAU / len(X)
    return X, gamma * D, np.broadcast_to(np.asarray(a, np.float64), (len(X),)).copy()


def join(*parts):
    """several tubes -> one run's blobs, with the leading batch axis"""
    return tuple(np.concatenate([p[i] for p in parts])[None] for i in range(3))


def pad_batch(runs):
    """runs of different blob counts -> one batch (zero-strength padding)"""
    S = max(r[0].shape[1] for r in runs)
    X, A, a = np.zeros((len(runs), S, 3)), np.zeros((len(runs), S, 3)), np.ones((len(runs), S))
    for i, (x, al, w) in enumerate(runs):
        n = x.shape[1]
        X[i, :n], A[i, :n], a[i, :n] = x[0], al[0], w[0]
    return X, A, a


def taylor_green(g: Grid, B=1):
    x = torch.arange(g.N, device=g.dev, dtype=g.dt) * g.dx * g.k0
    X, Y, Z = x[:, None, None], x[None, :, None], x[None, None, :]
    u = torch.stack([torch.sin(X) * torch.cos(Y) * torch.cos(Z), -torch.cos(X) * torch.sin(Y) * torch.cos(Z),
                     torch.zeros(g.N, g.N, g.N, device=g.dev, dtype=g.dt)])
    return g.clean(u[None].expand(B, 3, g.N, g.N, g.N))


# ------------------------------------------------------------------------------------------- the flow

class Term:
    """A force added to the momentum equation. Override either method; return None for no contribution.
    prov: where the term comes from (Lean theorem, tex line, module line, or OURS)."""
    prov = "OURS"

    def phys(self, flow, u, w):          # -> force on the grid [B,3,N,N,N] (projected with the rest)
        return None

    def spec(self, flow, uh, u, w):      # -> force spectrum, compact (projected with the rest)
        return None


class Flow:
    def __init__(self, g: Grid, uh, nu, terms=(), decay=None, tracers=None):
        self.g, self.uh, self.terms = g, uh, list(terms)
        self.B = uh.shape[0]
        self.nu = self._per_run(nu)
        self.decay = decay if decay is not None else self.nu * g.k2            # broadcast [B,1,2K+1,2K+1,K+1]
        self.t = torch.zeros(self.B, 1, 1, 1, 1, device=g.dev, dtype=g.dt)
        self.X = None if tracers is None else torch.as_tensor(np.asarray(tracers), dtype=g.dt, device=g.dev)
        self.steps, self.w_max = 0, None
        self.diss, self._pend = torch.zeros_like(self.t), None      # energy dissipated per unit volume so far; last step's (dt, rate)

    def extra_rate(self):
        """energy lost per unit volume and time beyond viscosity (a state that stores energy elsewhere overrides this)"""
        return 0.0

    def inner(self, a, b):
        """volume mean of a.b over the first three components, from compact spectra: [B, 1, 1, 1, 1]"""
        a, b = a[:, :3], b[:, :3]
        return ((a.real * b.real + a.imag * b.imag).sum(1) * self.g.wt).sum((-3, -2, -1)).reshape(-1, 1, 1, 1, 1)

    def dissipated(self, rate_now):
        """time integral of the dissipation rate up to now (trapezoid over the solver's own steps), given the rate now"""
        return self.diss if self._pend is None else self.diss + self._pend[0] * (self._pend[1] + rate_now) / 2

    def _per_run(self, v):
        v = torch.as_tensor(np.asarray(v, np.float64), dtype=self.g.dt)
        return v.reshape(-1, 1, 1, 1, 1).expand(self.B, 1, 1, 1, 1).to(self.g.dev)

    def fields(self, uh=None):
        uh = (self.uh if uh is None else uh)[:, :3]                 # a state may carry more than the velocity (M3)
        return self.g.phys(uh), self.g.phys(self.g.curl(uh))

    def nonlin(self, uh, uw=None):
        u, w = uw if uw is not None else self.fields(uh)
        f = cross(u, w)
        for T in self.terms:
            e = T.phys(self, u, w)
            if e is not None:
                f = f + e
        fh = self.g.compact(f)
        for T in self.terms:
            e = T.spec(self, uh, u, w)
            if e is not None:
                fh = fh + e
        return self.g.project(fh)

    def cfl_dt(self, u, cfl):
        """dt = cfl dx / max sum|u_i|. RK4 on the truncated operator is stable to 2.83/(pi 2/3) = 1.35."""
        um = u.abs().sum(1).amax((-3, -2, -1))
        if not STRICT:
            um = um.clamp_min(1e-12)    # legacy replay only
        return cfl * self.g.dx / um.reshape(-1, 1, 1, 1, 1)         # strict: u = 0 gives dt = inf (no advective limit); dt_max or t_end bound it

    def validate_candidate(self, q):
        require_valid("state spectrum", q, torch.isfinite(q), index="mode_index")
        for term in self.terms:
            if hasattr(term, "validate_candidate"):
                term.validate_candidate(*self.fields(q))

    def step(self, dt=None, cfl=0.8, t_end=None, dt_max=None):
        g, uh = self.g, self.uh
        uw = self.fields(uh)
        if dt is None:
            dt = self.cfl_dt(uw[0], cfl)
            if dt_max is not None:
                dt = dt.clamp_max(dt_max)
        else:
            dt = self._per_run(dt)
        if t_end is not None:
            dt = torch.minimum(dt, (t_end - self.t).clamp_min(0))
        if STRICT:
            # In a batch only lanes already at the sampling time may wait.
            waiting = (self.t == t_end) if t_end is not None else torch.zeros_like(self.t, dtype=torch.bool)
            advancing = torch.isfinite(self.t + dt) & (self.t + dt > self.t)
            require_valid("dt", dt.flatten(), (advancing | (waiting & (dt == 0))).flatten(), index="lane")
            if not bool(advancing.any()):
                raise Unresolved("no active lane can advance", quantity="dt", step=self.steps)
        self.w_max = (uw[1] ** 2).sum(1).amax((-3, -2, -1)).sqrt()
        X0 = self.X
        if X0 is not None:
            v0 = sample(g, uw[0], X0)
        E = torch.exp(-self.decay * dt / 2)
        k = self.nonlin(uh, uw)
        del uw
        rate = self.inner(uh, self.decay[:, :3] * uh[:, :3]) + sum(getattr(T, "power", 0.0) for T in self.terms) + self.extra_rate()
        acc = E * uh + (dt / 6) * (E * k)                  # carries E once; the second E is applied at the end
        q = E * (uh + dt / 2 * k)
        k = self.nonlin(q)
        acc += (dt / 3) * k
        q = E * uh + dt / 2 * k
        k = self.nonlin(q)
        acc += (dt / 3) * k
        q = E * (E * uh + dt * k)
        k = self.nonlin(q)
        candidate = E * acc + (dt / 6) * k
        if STRICT:
            self.validate_candidate(candidate)
            require_valid("dissipation rate", rate, torch.isfinite(rate), index="lane_index")
        if X0 is not None:                                 # Heun along the path
            h = dt.reshape(-1, 1, 1)
            u1 = g.phys(candidate[:, :3])
            X1 = X0 + h / 2 * (v0 + sample(g, u1, X0 + h * v0))
            if STRICT:
                require_valid("tracer", X1, torch.isfinite(X1), index="tracer_index")
        if self._pend is not None:
            self.diss = self.dissipated(rate)
        self._pend = (dt, rate)
        self.uh = candidate
        self.t = self.t + dt
        self.steps += 1
        if X0 is not None:
            self.X = X1
        return dt

    def run(self, t_end, cfl=0.8, every=None, on=None, dt_max=None, max_steps=10 ** 9):
        """advance every run to t_end; call on(self) at multiples of `every` (hit exactly), and at the end"""
        t0 = float(self.t.max())
        if STRICT:
            if not math.isfinite(t_end) or t_end < t0 or (every is not None and not (0 < every < math.inf)):
                raise Unresolved("invalid sampling interval", quantity="t_end", value=t_end)
            i = 0
            while True:
                i += 1
                s = min(t0 + i * every, t_end) if every else t_end
                target = float(self.t.new_tensor(s))
                if not math.isfinite(target) or target <= float(self.t.min()) or target < float(self.t.max()):
                    raise Unresolved("sampling clock cannot advance", quantity="target", value=s)
                while float(self.t.min()) < target:
                    if self.steps >= max_steps:
                        raise Unresolved("step budget exhausted", quantity="steps", value=self.steps, target=target)
                    self.step(cfl=cfl, t_end=target, dt_max=dt_max)
                if on:
                    on(self)
                if target == float(self.t.new_tensor(t_end)):
                    return
        stops = [t_end] if not every else [t0 + every * (i + 1) for i in range(int(round((t_end - t0) / every)))]
        for s in stops:
            while self.steps < max_steps:
                self.step(cfl=cfl, t_end=s, dt_max=dt_max)
                lo = float(self.t.min())
                if not math.isfinite(lo) or not bool(torch.isfinite(self.w_max).all()):
                    raise FloatingPointError(f"blow-up at step {self.steps}, t = {self.t.flatten().tolist()}")
                if lo >= s - 1e-6 * max(1.0, abs(s)):
                    break
            if on:
                on(self)

    # ---- diagnostics
    def diag(self):
        return diag(self.g, self.uh)


def strain2(g: Grid, uh):
    """S:S on the grid, one velocity-gradient component at a time (S = sym grad u)"""
    k = (g.kx, g.ky, g.kz)
    out = 0
    for i in range(3):
        out = out + g.phys(1j * k[i] * uh[:, i]) ** 2
        for j in range(i):
            out = out + g.phys(0.5j * (k[i] * uh[:, j] + k[j] * uh[:, i])) ** 2 * 2
    return out


def diag(g: Grid, uh):
    """[B, 8] in the order of DIAGS (spec.k_diag)"""
    u = g.phys(uh)
    u2 = (u ** 2).sum(1)
    wh = g.curl(uh)
    w = g.phys(wh)
    w2, h = (w ** 2).sum(1), (u * w).sum(1)
    del u, w
    ss = strain2(g, uh)
    d = g.kx * uh[:, 0] + g.ky * uh[:, 1] + g.kz * uh[:, 2]
    m = lambda q: q.mean((-3, -2, -1))
    x = lambda q: q.amax((-3, -2, -1)).sqrt()
    return torch.stack([m(u2) / 2, m(w2) / 2, m(h), x(w2), x(u2), x(ss),
                        ((d.real ** 2 + d.imag ** 2) * g.wt).sum((-3, -2, -1)).sqrt(), 2 * m(ss)], 1)


def hist(g: Grid, uh, M=96, lo=-48, per=4):
    """counts of |w| and |S| = sqrt(S:S) in log2 bins of width 1/per (spec.k_hist): [B, 2, M]"""
    w2 = (g.phys(g.curl(uh)) ** 2).sum(1)
    out = []
    for q in (w2, strain2(g, uh)):
        i = (per * 0.5 * torch.log2(q.clamp_min(1e-30) if not STRICT else q) - lo).floor().clamp(0, M - 1).long().flatten(1)
        if i.device.type == "mps":                        # Metal's bincount serialises on a crowded bin
            i = i.cpu()
        out.append(torch.stack([torch.bincount(r, minlength=M) for r in i]))
    return torch.stack(out, 1)


def spectrum(g: Grid, uh):
    """shell energy E(k), k = 0..K in units of 2pi/L: [B, K+1] (corners beyond K dropped)"""
    e = 0.5 * ((uh.real ** 2 + uh.imag ** 2).sum(1) * g.wt).flatten(1)
    s = (g.k2.sqrt() / g.k0 + 0.5).floor().long().flatten().clamp_max(2 * g.K)
    return torch.stack([torch.zeros(2 * g.K + 1, device=g.dev, dtype=g.dt).index_add_(0, s, r) for r in e])[:, : g.K + 1]


def sample(g: Grid, f, X, chunk=1 << 16):
    """tricubic Lagrange interpolation of f [B, C, N, N, N] at X [B, P, 3] (box units, periodic): [B, P, C]"""
    B, C, N = f.shape[0], f.shape[1], g.N
    F, out = f.reshape(B, C, -1), []
    for s in range(0, X.shape[1], chunk):
        q = X[:, s:s + chunk] / g.dx
        i = q.floor()
        t = q - i
        W = torch.stack([-t * (t - 1) * (t - 2) / 6, (t + 1) * (t - 1) * (t - 2) / 2, -(t + 1) * t * (t - 2) / 2,
                         (t + 1) * t * (t - 1) / 6], -1)
        J = (i.long()[..., None] + torch.arange(-1, 3, device=g.dev)) % N
        idx = ((J[:, :, 0, :, None, None] * N + J[:, :, 1, None, :, None]) * N + J[:, :, 2, None, None, :]).flatten(1)
        w = W[:, :, 0, :, None, None] * W[:, :, 1, None, :, None] * W[:, :, 2, None, None, :]
        v = torch.gather(F, 2, idx[:, None].expand(B, C, idx.shape[1])).reshape(B, C, q.shape[1], 64)
        out.append((v * w.reshape(B, 1, q.shape[1], 64)).sum(-1).transpose(1, 2))
    return torch.cat(out, 1)


def circulation(g: Grid, uh, loops):
    """line integral of u along closed loops [B, n_loops, n_pts, 3] (trapezoid, equal parameter steps)"""
    X = torch.as_tensor(np.asarray(loops), dtype=g.dt, device=g.dev)
    B, M, P, _ = X.shape
    v = sample(g, g.phys(uh), X.reshape(B, M * P, 3)).reshape(B, M, P, 3)
    d = (torch.roll(X, -1, 2) - torch.roll(X, 1, 2)) / 2
    return (v * d).sum((-1, -2))


# ------------------------------------------------------------------------------------------- columns (for check.py)

def _np(x):
    return x.detach().cpu().numpy()


def columns(device, dtype=torch.float32):
    """the ILK columns as float arrays in, float arrays out: name -> f(**signature) -> array"""
    def G(N):
        return Grid(int(N), TAU, device, dtype)

    def T(g, a, *shape):
        return torch.as_tensor(np.asarray(a), dtype=g.dt, device=g.dev).reshape(*shape)

    def U(g, u, B):
        return g.clean(T(g, u, B, 3, g.N, g.N, g.N))

    def rhs(u, nu, B, N):
        g = G(N)
        f = Flow(g, U(g, u, B), nu)
        return _np(g.phys(f.nonlin(f.uh) - f.decay * f.uh))

    def step(u, nu, dt, B, N, steps):
        g = G(N)
        f = Flow(g, U(g, u, B), nu)
        for _ in range(steps):
            f.step(dt=dt)
        return _np(g.phys(f.uh))

    return dict(
        clean=lambda u, B, N: _np(G(N).phys(U(G(N), u, B))),
        rhs=rhs, step=step,
        blobs=lambda X, A, a, B, S, N: _np(G(N).phys(blobs(G(N), X.reshape(B, S, 3), A.reshape(B, S, 3), a.reshape(B, S)))),
        diag=lambda u, B, N: _np(diag(G(N), U(G(N), u, B))),
        hist=lambda u, B, N, M, lo, per: _np(hist(G(N), U(G(N), u, B), M, lo, per)),
        sample=lambda u, X, B, N, P: _np(sample(G(N), T(G(N), u, B, 3, N, N, N), T(G(N), X, B, P, 3))),
    )
