"""Portable inference for the development race. Outputs empirical charge radii in fm."""

import numpy as np

from radius import baseline, _smooth

NAMES = ("baseline", "neighbor", "interpolation", "trend", "shell", "shell_kernel", "compact", "tosh", "gold",
         "cake1", "cake4", "cake16", "cake64")


def features(z, n):
    magic = np.array([2, 8, 20, 28, 50, 82, 126])
    a = z+n
    asym = (n-z)/a
    p, q = [np.min(np.abs(v[:, None]-magic), axis=1) for v in (z,n)]
    return np.column_stack((np.ones_like(z), np.cbrt(a), asym, asym**2, 1/np.cbrt(a),
                            np.minimum(p*q/(1+p+q), 12)/10, z%2, n%2))


def fit(name, rows):
    z, n, r, f = np.asarray(rows).T
    s = dict(z=z, n=n, delta=r-baseline(z, n))
    if name == "baseline":
        return {}
    if name in ("shell", "shell_kernel"):
        x = features(z,n)
        coef = np.linalg.solve(x.T @ x + .1*np.eye(x.shape[1]), x.T @ s["delta"])
        if name == "shell":
            return dict(coef=coef)
        s["coef"] = coef
        s["delta"] -= x @ coef
    elif name == "compact":
        held = np.zeros_like(r)
        for fold in np.unique(f):
            test = f == fold
            if (~test).any():
                held[test], _ = _smooth(z[test], n[test], z[~test], n[~test], s["delta"][~test])
        norm = held @ held
        s["scale"] = np.clip(held @ s["delta"] / norm, 0, 1) if norm else 0.
    elif name == "gold":
        s["delta"] = r - .94 * np.cbrt(z+n)
    elif name == "interpolation":
        s["delta"] = r.copy()
    elif name == "trend" or name.startswith("cake"):
        x = np.column_stack((np.ones_like(z), np.cbrt(z+n)))
        coef = np.linalg.lstsq(x, r, rcond=None)[0]
        if name == "trend":
            return dict(coef=coef)
        # Reproduce cake's anchored float32 stencil with its upper halo.
        anchors = np.zeros((max(118, int(z.max()))+65, max(184, int(n.max()))+65), np.float32)
        ix = (z.astype(int), n.astype(int))
        anchors[ix] = r - x @ coef
        surface = anchors.copy()
        for _ in range(int(name[4:])):
            t = np.pad(surface, 1, mode="edge")
            surface = (.1*surface + .35*(t[1:-1, :-2]+t[1:-1, 2:])
                       + .1*(t[:-2, 1:-1]+t[2:, 1:-1]))
            surface[ix] = anchors[ix]
        return dict(coef=coef, surface=surface)
    elif name not in ("neighbor","tosh"):
        raise ValueError(name)
    return s


def predict(name, s, z, n):
    z, n = np.asarray(z), np.asarray(n)
    if name == "baseline":
        return baseline(z, n)
    if name in ("shell", "shell_kernel"):
        out = baseline(z,n) + features(z,n) @ s["coef"]
        if name == "shell_kernel":
            out += _smooth(z, n, s["z"], s["n"], s["delta"])[0]
        return out
    if name == "trend" or name.startswith("cake"):
        a, b = s["coef"]
        values = a + b*np.cbrt(z+n)
        if name.startswith("cake"):
            surface = s["surface"]
            inside = (z < len(surface)) & (n < surface.shape[1])
            values[inside] += surface[z[inside].astype(int), n[inside].astype(int)]
        return values
    tz, tn, d = s["z"], s["n"], s["delta"]
    if name == "compact":
        return baseline(z,n) + s["scale"] * _smooth(z, n, tz, tn, d)[0]
    if name in ("neighbor","interpolation"):
        out = np.empty(len(z))
        for k in np.unique(z):
            idx, chain = z == k, tz == k
            if chain.any():
                order = np.argsort(tn[chain])
                out[idx] = np.interp(n[idx], tn[chain][order], d[chain][order])
            elif name == "interpolation":
                dist = (tz-k)**2 + (tn-n[idx,None])**2
                out[idx] = d[np.argmin(dist, axis=1)]
            else:
                dist = 4*(tz-k)**2 + (tn-n[idx,None])**2
                near = np.argsort(dist, axis=1, kind="stable")[:, :4]
                w = 1/np.take_along_axis(dist, near, axis=1)
                out[idx] = (w*d[near]).sum(axis=1)/w.sum(axis=1)
        return out if name == "interpolation" else baseline(z,n) + out
    if name not in ("gold", "tosh"):
        raise ValueError(name)
    out = np.empty(len(z))
    for start in range(0, len(z), 256):
        idx = slice(start, start+256)
        dz, dn = tz-z[idx,None], tn-n[idx,None]
        if name == "tosh":
            w = np.exp(-.5*((dz/2)**2+(dn/4)**2))
            out[idx] = (w*d).sum(axis=1)/(.1+w.sum(axis=1))
            continue
        members = []
        for hz in (2,4,6,8):
            for hn in (3,6,9):
                x, y = dz/hz, dn/hn
                w = (1+x*x+y*y)**-3
                w /= w.sum(axis=1, keepdims=True)
                mx, my, md = [(w*v).sum(axis=1) for v in (x,y,d)]
                x, y = x-mx[:,None], y-my[:,None]
                a, b, c, u, v = [(w*t).sum(axis=1) for t in (x*x,x*y,y*y,x*d,y*d)]
                a, c = a+.01, c+.01
                members.append(md-(mx*(c*u-b*v)+my*(a*v-b*u))/(a*c-b*b))
        out[idx] = np.mean(members, axis=0)
    trend = baseline(z,n) if name == "tosh" else .94*np.cbrt(z+n)
    return trend + out
