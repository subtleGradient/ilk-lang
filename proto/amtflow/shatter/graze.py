"""Score one GRAZE arm from pre-hit states; reuse G35RIM exposed-circle geometry."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

import cohere2 as c
import g35rim as g
from o3kh import events


def angular(a):
    xy = a[:, :2]-a[:, :2].mean(axis=0)
    return np.mean(xy[:, 0]*a[:, 3]-xy[:, 1]*a[:, 2])


def control(a, case, k):
    if k >= len(a):
        return None
    if case not in (3, 6):
        return a[k]
    n = int(np.sqrt(len(a[k])))
    frame = a[k].reshape(n, n, 8)[:, ::-1].reshape(-1, 8).copy()
    frame[:, 0] = (32-frame[:, 0]) % 32
    frame[:, 2] *= -1
    frame[:, 5] *= -1
    return frame


def stats(a, ids):
    sample = a[ids]
    z = sample[:, :2]-sample[:, :2].mean(axis=0)
    inv = 1/np.linalg.norm(z, axis=1)
    info = g.radial(a, ids)
    info["specific_L"] = angular(sample)
    # mean |v-v_cm|² < 1-|v_cm|² for lab speeds <1; also
    # each relative speed is bounded by 1+|v_cm|.
    cm = np.linalg.norm(sample[:, 2:4].mean(axis=0))
    info["ceiling_at_cm"] = min(inv.max()*(1-cm**2), inv.mean()*(1+cm)**2)
    info["ceiling_any_cm"] = inv.max()
    return info


def diagnose(n, case, a, k, loop):
    """Use identical IDs on all backgrounds, never continue a truncated control."""
    ids = np.unique([arc[0] for arc in loop])
    release = g.frames(n, 0)
    streams = g.frames(n, 1 if case < 4 else 4) if case else None
    combined = case in (2, 3, 5, 6)
    cohort = []
    for j in range(k, min(k+9, len(a))):
        state = stats(a[j], ids)
        state["t"] = j/8
        if combined:
            bg = control(streams, case, j)
            if bg is not None:
                state["J"] = stats(bg, ids)
            if j < len(release):
                state["R"] = stats(release[j], ids)
        cohort.append(state)
    owners, _, _, chord, area = g.geometry(loop, a[k])
    gamma = np.sum(a[k, owners, 2:4]*chord)
    info = dict(t=k/8, area=area, gamma=gamma, ids=ids.tolist(),
                launch_specific_L=angular(a[0, ids]), cohort=cohort)
    if combined:
        bg = control(streams, case, k)
        if bg is not None:
            try:
                info.update(g.surface(loop, a[k], bg))
            except ValueError as err:
                if str(err) != "empty matched control":
                    raise
                info["background_unavailable"] = str(err)
    if len(cohort) == 9:
        impulse = {key: np.dot([1]+7*[2]+[1], [s[key] for s in cohort])/16
                   for key in ("force", "centrifugal", "r_ddot")}
        impulse["observed"] = cohort[-1]["vr"]-cohort[0]["vr"]
        info["impulse"] = impulse
    return info


def analyse(n, case):
    a = g.frames(n, case)
    log = Path(f"{n}-{case}.log").read_text().splitlines()
    hit = None
    if log[0].startswith("hit "):
        _, t, idx, speed = log[0].split()
        hit = [float(t), int(idx), float(speed)]
        assert (len(a)-1)/8 < hit[0] <= len(a)/8
    else:
        assert len(a) == 129 and float(log[-1]) < 1
    tracks, prev, loops, energy, bulk, maxima = [], [], {}, [], [], []
    mass = 32**2*np.exp(.12-.5)
    for k, frame in enumerate(a):
        u, v, r = frame[:, 2:5].T
        if not np.isfinite(frame).all() or np.any(u*u+v*v >= 1):
            raise ValueError((n, case, k))
        energy.append(mass*np.mean((u*u+v*v)/2+np.exp(.5)-(1.5+np.log(r))/r))
        bulk.append(np.mean(r >= np.exp(-.5)))
        d, boundary = g.boundaries(frame)
        maxima.append([float(d.max()), k/8, *c.GRID[d.argmax()]])
        current = list(events(d, frame))
        prev = c.link(tracks, prev, current, k/8)
        if len(boundary) == len(current) == 1:
            loops[k] = boundary[0]
    longest = max(tracks, key=lambda t: (len(t), max(z[3] for z in t), -t[0][0]), default=[])
    persistent = []
    for j, track in enumerate(tracks):
        if len(track) >= 65 and track[-1][0] == 16:
            areas = [s[1] for s in track[-65:]]
            if max(areas) <= 2*min(areas):
                persistent.append(j)
    exact = [(g.geometry(loops[k], a[k])[-1], k) for k in
             (round(e[0]*8) for e in longest) if k in loops]
    peak = None
    if exact:
        _, k = max(exact)
        peak = diagnose(n, case, a, k, loops[k])
    return dict(N=n, case=case, hit=hit, max_speed_including_stop=float(log[-1]),
                last_sample=(len(a)-1)/8, launch_L=mass*angular(a[0]),
                E0=energy[0], max_rel_error=max(abs(np.array(energy)-energy[0]))/energy[0],
                min_bulk=min(bulk), last_bulk=bulk[-1], max_d_txy=max(maxima),
                tracks=len(tracks), longest=longest, persistent=persistent,
                censored_at_stop=bool(longest and hit and longest[-1][0] == (len(a)-1)/8),
                single_loop_area_time=exact, peak=peak, sha256=hashlib.sha256(a).hexdigest())


if __name__ == "__main__":
    print(json.dumps(analyse(int(sys.argv[1]), int(sys.argv[2])), allow_nan=False))
