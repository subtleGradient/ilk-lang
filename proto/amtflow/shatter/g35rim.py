"""G35 half-speed replay: union-of-disks boundary and material balance."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

import cohere2 as c
from o3kh import events

TAU = 2*np.pi
GX, GW = np.polynomial.legendre.leggauss(12)


def expose(xy, tree, i):
    """Uncovered CCW angular intervals of support disk i, with endpoint owners."""
    js = tree.query_ball_point(xy[i], 2)
    js.remove(i)
    z = xy[js]-xy[i]
    z -= 32*np.rint(z/32)
    r = np.linalg.norm(z, axis=1)
    assert (r > 0).all()
    theta = np.arctan2(z[:, 1], z[:, 0])
    valid = r < 2
    half = np.arccos(r[valid]/2)
    starts = (theta[valid]-half) % TAU
    intervals = sorted(zip(starts, starts+2*half, np.array(js)[valid].tolist()))
    if not intervals:
        raise ValueError("isolated disk")
    # Sweep twice, reporting only second-pass breaks in the covering union.
    _, right, last = intervals[0]
    for shift in (0, TAU):
        for start, end, j in intervals:
            if shift and start+shift > right:
                yield i, right, start+shift, last, j
            if end+shift > right:
                right, last = end+shift, j


def boundaries(a):
    xy = a[:, :2]
    tree = cKDTree(xy, boxsize=32)
    d = tree.query(c.GRID)[0]
    possible = c.GRID[d >= 1-c.PAD]
    candidates = {j for js in tree.query_ball_point(possible, 1+c.PAD) for j in js}
    arcs = [arc for i in sorted(candidates) for arc in expose(xy, tree, i)]
    lookup = {(arc[0], arc[3]): arc for arc in arcs}
    assert len(arcs) == len(lookup)
    loops = []
    while lookup:
        key = first = next(iter(lookup))
        loop = []
        while True:
            arc = lookup.pop(key)
            loop.append(arc)
            key = (arc[-1], arc[0])
            if key == first:
                break
        loops.append(loop)
    return d, loops


def field(ctrl, points):
    """Mass-flux velocity of the matched control at the requested positions."""
    tree = cKDTree(ctrl[:, :2], boxsize=32)
    js = tree.query_ball_point(points, 1)
    owners = np.concatenate(js).astype(int)
    q = np.repeat(np.arange(len(points)), list(map(len, js)))
    delta = points[q]-ctrl[owners, :2]
    delta -= 32*np.rint(delta/32)
    r = np.linalg.norm(delta, axis=1)
    assert (r <= 1).all()
    w = (1-r)**4*(1+4*r)
    den = np.bincount(q, w, minlength=len(points))
    if (den <= 0).any():
        raise ValueError("empty matched control")
    return np.column_stack([np.bincount(q, w*ctrl[owners, j])/den for j in (2, 3)])


def geometry(loop, a):
    ids = np.array([arc[0] for arc in loop])
    lo, hi = np.array([arc[1:3] for arc in loop]).T
    point = lambda t: np.column_stack((np.cos(t), np.sin(t)))
    # Disk CCW is hole clockwise: reverse chord for positive circulation.
    chord = point(lo)-point(hi)
    assert np.all(abs(a[ids, :2]-16) < 14)
    area = .5*(np.sum((a[ids, 0]-16)*chord[:, 1]-(a[ids, 1]-16)*chord[:, 0])
               - np.sum(hi-lo))
    return ids, lo, hi, chord, area


def surface(loop, a, ctrl):
    ids, lo, hi, chord, area = geometry(loop, a)
    length = (hi-lo).sum()
    assert area > 0
    # Integrate the undisturbed shear-only flow along precisely the same curve.
    t = (lo[:, None]+hi[:, None]+(hi-lo)[:, None]*GX)/2
    xy = a[ids, None, :2] + np.stack((np.cos(t), np.sin(t)), axis=2)
    v = field(ctrl, xy.reshape(-1, 2)).reshape(xy.shape)
    baseline = np.sum((v[:, :, 0]*np.sin(t)-v[:, :, 1]*np.cos(t))*
                      GW*(hi-lo)[:, None]/2)
    gamma = np.sum(a[ids, 2:4]*chord)
    flux = np.sum(a[ids, 2]*chord[:, 1]-a[ids, 3]*chord[:, 0])
    return dict(area=area, perimeter=length, dA_dt=flux, gamma=gamma,
                background=baseline, excess=gamma-baseline, mean_tangent=gamma/length,
                exposed_owners=len(set(ids)))


def polygon(a, ids):
    xy = a[ids, :2]
    assert np.all(abs(xy-16) < 14)
    return .5*np.sum(a[ids, 2:4]*(np.roll(xy, -1, axis=0)-np.roll(xy, 1, axis=0)))


def annulus(a, ctrl, peak, ids):
    """Keep G35's sample positions; compare background and moving-frame velocities."""
    z = a[:, :2]-peak
    z -= 32*np.rint(z/32)
    r = np.linalg.norm(z, axis=1)
    keep = r <= r.min()+2
    tangent = z[keep, ::-1]*[-1, 1]/r[keep, None]
    v = a[keep, 2:4]
    bg = field(ctrl, a[keep, :2])
    frame = a[ids, 2:4].mean(axis=0)
    project = lambda w: np.sum(tangent*w, axis=1).mean()
    return dict(actual=project(v), moving=project(v-frame), background=project(bg-frame),
                excess=project(v-bg), label_excess=project(v-ctrl[keep, 2:4]))


def radial(a, ids):
    # Fixed material cohort, translating with its own centre of mass.
    xy, uv, acc = [a[ids, j:j+2] for j in (0, 2, 5)]
    centre = xy.mean(axis=0)
    x = xy-centre
    v = uv-uv.mean(axis=0)
    f = acc-acc.mean(axis=0)
    r = np.linalg.norm(x, axis=1)
    if np.any(r == 0):
        raise ValueError("undefined radial projection")
    er = x/r[:, None]
    vt = er[:, 0]*v[:, 1]-er[:, 1]*v[:, 0]
    ar = (er*f).sum(axis=1)
    centr = (vt**2/r).mean()
    mean_f = ar.mean()
    # A constant signed tangential speed that balances the mean inward term.
    need = np.sqrt(-mean_f/(1/r).mean()) if mean_f < 0 else None
    return dict(centre=centre.tolist(), radius=r.mean(), vr=(er*v).sum(axis=1).mean(),
                vt=vt.mean(), force=mean_f, centrifugal=centr, r_ddot=mean_f+centr,
                required_uniform_speed=need, inward_fraction=(ar < 0).mean())


def hit(prefix, n, rate):
    _, t, i, speed = Path(prefix+".log").read_text().splitlines()[0].split()
    t, i = float(t), int(i)
    prev, now = np.fromfile(prefix+".hit").reshape(2, n*n, 8)
    assert np.hypot(*prev[:, 2:4].T).max() < 1
    ids = np.flatnonzero(np.hypot(*now[:, 2:4].T) >= 1)
    assert i in ids
    d, loops = boundaries(prev)
    tree = cKDTree(prev[:, :2], boxsize=32)
    data = []
    for j in ids:
        p = prev[j]
        arcs = list(expose(prev[:, :2], tree, int(j)))
        # Radius of the largest ball around the centre certified covered
        # by its own or overlapping disks, using the possible-vacuum envelope.
        candidate = c.GRID[d >= 1-c.PAD]
        lower = None
        if len(candidate):
            z = candidate-p[:2]
            z -= 32*np.rint(z/32)
            lower = np.linalg.norm(z, axis=1).min()-c.PAD
        data.append(dict(id=int(j), xy=p[:2].tolist(), v=p[2:4].tolist(), rho=p[4],
                         acc=p[5:7].tolist(), arc_length=sum(b-a for _, a, b, *_ in arcs),
                         vacuum_distance_lower=lower))
    return dict(t=t, first_id=i, speed=float(speed), safe_t=t-1/rate,
                safe_d_upper=d.max()+c.PAD, safe_d_max=d.max(),
                safe_areas=[geometry(loop, prev)[-1] for loop in loops], parcels=data)


def frames(n, i):
    return np.memmap(f"{n}-{i}.bin", mode="r", dtype=np.float64).reshape(-1, n*n, 8)


def analyse(n, i):
    prefix = f"{n}-{i}"
    ctrl = frames(n, 7)
    if i == 6:
        # Mirror the positive shear-only run with the corresponding lattice IDs.
        ctrl = ctrl.reshape(len(ctrl), n, n, 8)[:, ::-1].reshape(len(ctrl), n*n, 8).copy()
        ctrl[:, :, 1] = 32-ctrl[:, :, 1]
        ctrl[:, :, 3] *= -1
    a = frames(n, i)
    audit = hit(prefix, n, 64 if n == 96 else 96)
    assert (len(a)-1)/8 < audit["t"]
    series = []
    excluded = []
    for k in range(32, len(a)):
        d, loops = boundaries(a[k])
        detected = list(events(d, a[k]))
        if len(loops) != 1 or len(detected) != 1:
            if detected:
                excluded.append(k/8)
            continue
        loop = loops[0]
        s = surface(loop, a[k], ctrl[k]) if i != 4 else None
        if i == 4:
            # Rest is an exact zero-velocity background.
            ids, lo, hi, chord, area = geometry(loop, a[k])
            s = dict(area=area, gamma=np.sum(a[k, ids, 2:4]*chord),
                     dA_dt=np.sum(a[k, ids, 2]*chord[:, 1]-a[k, ids, 3]*chord[:, 0]))
        series.append((k, loop, dict(t=k/8, clearance_xy=detected[0][1][-2:], **s)))
    if not series:
        return dict(N=n, case=i, hit=audit, samples=[])
    peak, loop, _ = max(series, key=lambda z: z[2]["area"])
    chain = np.array([arc[0] for arc in reversed(loop)])
    owners = np.unique(chain)
    rest = frames(n, 4)
    for k, arcs, row in series:
        row["material"] = radial(a[k], owners)
        if i != 4:
            row["annulus"] = annulus(a[k], ctrl[k], row["clearance_xy"], owners)
        row["still_exposed"] = len(set(owners) & {e[0] for e in arcs})/len(owners)
        row["loop_gamma"] = polygon(a[k], chain)
        row["control_loop_gamma"] = polygon(ctrl[k], chain) if i != 4 else 0
        row["release_loop_gamma"] = polygon(rest[k], chain)
        row["interaction"] = row["loop_gamma"]-row["control_loop_gamma"]-row["release_loop_gamma"]
    # Short post-peak impulse on the fixed labels; compare independently
    # sampled accelerations to the observed radial velocity change.
    budget = [radial(a[k], owners) for k in range(peak, peak+9)]
    impulse = {name: float(np.sum(np.array([b[name] for b in budget])*
                                  np.array([1]+[2]*7+[1])/16))
               for name in ("centrifugal", "force", "r_ddot")}
    impulse["observed"] = budget[-1]["vr"]-budget[0]["vr"]
    return dict(N=n, case=i, hit=audit, peak=peak/8, owners=owners.tolist(),
                excluded_times=excluded, impulse=impulse, chain=chain.tolist(),
                launch_loop_gamma=polygon(a[0], chain),
                control_launch_gamma=polygon(ctrl[0], chain) if i != 4 else 0,
                sha256=hashlib.sha256(a).hexdigest(), samples=[z[2] for z in series])


if __name__ == "__main__":
    import sys
    print(json.dumps(analyse(int(sys.argv[1]), int(sys.argv[2])), allow_nan=False))
