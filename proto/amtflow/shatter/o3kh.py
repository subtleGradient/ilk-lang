"""Analyse one O3KH binary trajectory; arguments N recipe, raw data on stdin."""
import hashlib
import json
import sys

import numpy as np
from scipy.spatial import cKDTree

import cohere2 as c


def flow(a):
    """Angular extrema and transverse modes for the two original sheets."""
    x, y, u, v = a[:, :4].T
    cells = (2*x).astype(int)*64 + (2*y).astype(int)
    count = np.bincount(cells, minlength=4096)
    valid = count > 0
    # Missing bins excluded from every stencil that touches them.
    velocity = np.full((2, 4096), np.nan)
    for dest, data in zip(velocity, (u, v)):
        dest[valid] = np.bincount(cells, data, minlength=4096)[valid]/count[valid]
    ux, uy = velocity.reshape(2, 64, 64)
    pairs = []
    for dx, dy in [(3, 0), (2, 2), (0, 3), (-2, 2)]:
        tangent = (dx*uy-dy*ux)/np.hypot(dx, dy)
        pairs.append((np.roll(tangent, (-dx, -dy), (0, 1))
                      - np.roll(tangent, (dx, dy), (0, 1)))/2)
    low, high = np.min(pairs, axis=0), np.max(pairs, axis=0)
    score = np.maximum(low, 0) + np.minimum(high, 0)
    sheets = []
    for centre in (0, 16):
        strip = np.abs((y-centre+16) % 32-16) < 3
        if not strip.any():
            raise ValueError("unresolved empty modal band")
        bins = np.abs(((np.arange(64)+.5)/2-centre+16) % 32-16) < 8
        values = score[:, bins]
        strongest = values.flat[np.nanargmax(abs(values))]
        X = x[strip]*(2*np.pi/32)
        modes = [2*abs(np.mean(v[strip]*np.exp(1j*k*X))) for k in (2, 4)]
        sheets.append([strongest, *modes])
    return sheets


def events(d, a):
    """Same torus envelope and annulus as COHERE2; O3 size gates."""
    if d.max() < 1.25:
        return
    excluded = set()
    for pixels, spans in c.components(d >= 1-c.PAD, c.EIGHT):
        if spans:
            excluded.update(pixels)
    for pixels, _ in c.components(d > 1+c.PAD, c.FOUR):
        if pixels & excluded or len(pixels)*c.P**2 < .25:
            continue
        peak = max(pixels, key=lambda k: (d[k], -k))
        if d[peak] < 1.25:
            continue
        z = a[:, :2] - c.GRID[peak]
        z -= c.L*np.rint(z/c.L)
        r = np.linalg.norm(z, axis=1)
        band = r <= r.min()+2
        x, y = z[band].T
        u, v = a[band, 2:4].T
        spin = np.mean((x*v-y*u)/r[band])
        yield pixels, [len(pixels)*c.P**2, spin, d[peak]-1, *c.GRID[peak]]


def spectral(rows):
    onset = []
    info = []
    for j in range(2):
        spin, two, four = rows[:, j].T
        active = abs(spin) >= .25
        first = next((i for i in range(len(rows)-2)
                      if four[i] >= .12 and active[i:i+3].all()), None)
        take = None
        if first is not None:
            onset.append((first, j))
            dominates = (two > four) & (two >= .12)
            take = next((i for i in range(first+1, len(rows)-2)
                         if dominates[i:i+3].all()), None)
        info.append(dict(peak_score=spin[abs(spin).argmax()],
                         peak_modes=[two.max(), four.max()],
                         late_modes=[two[-49:].mean(), four[-49:].mean()],
                         late_active_frames=int(active[-49:].sum()),
                         onset=first/2 if first is not None else None,
                         onset_score=spin[first] if first is not None else None,
                         takeover=take/2 if take is not None else None,
                         age=(take-first)/2 if take is not None else None))
    return dict(sheets=info, first_sheet=min(onset)[1] if onset else None)


def analyse(n, recipe, stream):
    pressure = .04 if recipe < 4 else .16
    mass = 32**2*np.exp(pressure-.5)
    sha = hashlib.sha256()
    modes, distances, bulk, energy, momentum = [], [], [], [], []
    tracks, prev = [], []
    out = dict(N=n, case=recipe % 4, pressure=pressure, mass=mass)
    for frame in range(193):
        raw = stream.read(n*n*64)
        if len(raw) != n*n*64:
            raise EOFError((n, recipe, frame))
        sha.update(raw)
        a = np.frombuffer(raw, np.float64).reshape(-1, 8)
        if not np.isfinite(a).all():
            raise ValueError((n, recipe, frame, np.argwhere(~np.isfinite(a))[0]))
        u, v, r = a[:, 2:5].T
        energy.append(mass*np.mean((u*u+v*v)/2 + np.exp(.5) - (1.5+np.log(r))/r))
        momentum.append(mass*a[:, 2:4].mean(axis=0))
        bulk.append(np.mean(r >= np.exp(-.5)))
        if frame in (0, 192):
            out["initial" if frame == 0 else "final"] = dict(
                energy=energy[-1], bulk=bulk[-1], rho=[r.min(), r.mean(), r.max()])
        modes.append(flow(a))
        d = cKDTree(a[:, :2], boxsize=32).query(c.GRID)[0]
        distances.append(d.max())
        prev = c.link(tracks, prev, list(events(d, a)), frame/2)
    if stream.read(1):
        raise ValueError("trailing data")
    persistent, spinning = [], []
    for j, track in enumerate(tracks):
        if len(track) >= 49 and track[-1][0] == 96:
            area, spin = np.array(track[-49:]).T[1:3]
            if area.max() <= 2*area.min():
                persistent.append(j)
                if spin.min() >= .25 or spin.max() <= -.25:
                    spinning.append(j)
    d = np.array(distances)
    error = abs(np.array(energy)-energy[0]).max()/energy[0]
    out.update(spectral(np.array(modes)))
    out.update(sha256=sha.hexdigest(), min_bulk=min(bulk), max_rel_energy_error=error,
               books_bulk_pass=bool(bulk[-1] >= .9 and error <= .001),
               max_momentum_change=np.linalg.norm(momentum-momentum[0], axis=1).max(),
               max_d=d.max(), max_d_time=d.argmax()/2, late_max_d=d[-49:].max(),
               witness_frames=int((d > 1+c.PAD).sum()), tracks=tracks,
               persistent=persistent, spinning=spinning)
    return out


if __name__ == "__main__":
    print(json.dumps(analyse(int(sys.argv[1]), int(sys.argv[2]), sys.stdin.buffer),
                     indent=2, allow_nan=False))
