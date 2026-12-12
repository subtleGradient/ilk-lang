#!/usr/bin/env python3
"""Conditional smooth release. Run `python3 smooth_opening.py S` or `... K` in scratch."""
import hashlib
import json
import math
import platform
import sys
from pathlib import Path

GRIDS = (128, 256, 512, 1024)
TIMES = tuple(2.0**-m for m in range(5, 11))
CASES = ((1, 1), (0.5, 1), (1, 0.25), (2, 1))


class Unresolved(Exception):
    pass


def gaps(law, g, k, n, *, signed, probes=None):
    """Row j follows C- from label j, intersecting C+ labels i=j-1,...,-j.
    Each node stores (time, position, velocity, sound speed).
    """
    ab = 1.0 if law == "S" else math.exp(0.25)
    plus, minus, faces, old = [], [], [], []
    minimum = math.inf
    domain = "signed" if signed else "strict"
    for j in range(n + 1):
        i = j
        row = []
        try:
            x = j / (16 * n)
            p = k * x*x
            u = g*x
            # H = integral from rho_b to rho of a d(log rho).
            if law == "S":
                h, a = math.log1p(2*p), 1.0
            else:
                h, a = -2*ab*math.expm1(-p/2), ab*math.exp(-p/2)
            plus.append(u+h)
            minus.append(u-h)
            if not (0 < a < math.inf and math.isfinite(u+h)
                    and (j == 0 or (h > 0 and minus[j] > minus[j-1]))):
                raise ArithmeticError(f"initial {a=} {u=} {h=} {minus[-1]=}")
            row.append((0., x, u, a))
            for i in range(j-1, -j-1, -1):
                # P=0 reflects the incoming invariant unchanged. The final
                # intersection uses the material trajectory instead of C+.
                face = i == -j
                rp = plus[i] if i >= 0 else minus[-i]
                rm = minus[j]
                u, h = (rp+rm)/2, (rp-rm)/2
                a = 1.0 if law == "S" else ab-h/2
                if not (0 < a < math.inf and math.isfinite(h)
                        and (h == 0 if face else signed or h > 0)):
                    raise ArithmeticError(f"state {h=} {a=}")
                if not face:
                    if law == "S":
                        rho, pressure = math.exp(h)/2, math.expm1(h)/2
                    else:
                        rho, pressure = 1/(a*a), -2*math.log1p(-h/(2*ab))
                    if not (0 < rho < math.inf and math.isfinite(pressure)):
                        raise ArithmeticError(f"{rho=} {pressure=}")
                    minimum = min(minimum, pressure)
                tl, xl, ul, al = old[-1] if face else old[j-1-i]
                tr, xr, ur, ar = row[-1]
                left = (ul+u)/2 if face else (ul+al+u+a)/2
                right = (ur-ar+u-a)/2
                if not (math.isfinite(left-right) and right < 0 < left):
                    raise ArithmeticError(f"slopes {left=} {right=}")
                t = tl + (xr-xl + right*(tl-tr))/(left-right)
                x = xl + left*(t-tl)
                if not (max(tl, tr) < t < math.inf and xl < x < xr):
                    raise ArithmeticError(f"intersection {t=} {x=} {tl=} {tr=} {xl=} {xr=}")
                row.append((t, x, u, a))
                if probes is not None and i == 1-j:
                    probes.append((t, x, pressure))  # last interior node before the face
            old = row
            faces.append(row[-1])
        except (ArithmeticError, ValueError) as error:
            # Save both parents' rows before exiting, including the valid prefix.
            stop(domain, law, g, k, n, j, i, str(error), old, row, faces)

    result = []
    for t in TIMES:
        for (t0, x0, u0, _), (t1, x1, u1, _) in zip(faces, faces[1:]):
            if t0 <= t <= t1:
                dt = t1-t0
                z = (t-t0)/dt
                x = x0 + (x1-x0)*z*z*(3-2*z) + dt*z*(1-z)*((1-z)*u0-z*u1)
                if not x0 <= x <= x1:
                    stop(domain, law, g, k, n, n, -n, f"sample {t=} {x=}", old, [], faces)
                result.append(2*x)
                break
        else:
            stop(domain, law, g, k, n, n, -n, f"missing {t=}", old, [], faces)
    return result, minimum


def stop(domain, law, g, k, n, j, i, reason, old, row, faces):
    path = Path(f"unresolved-{domain}-{law}-{g}-{k}-{n}.json")
    info = dict(domain=domain, law=law, g=g, k=k, N=n, step=j, label=i, reason=reason,
                previous=old, prefix=row, faces=faces)
    with path.open("x") as out:
        json.dump(info, out, allow_nan=False)
    raise Unresolved(info)


def sign_check(law, g, k, n):
    probes = []
    ds, _ = gaps(law, g, k, n, signed=True, probes=probes)
    slopes = []
    for t, gap in zip(TIMES, ds):
        for j, ((t0, x0, p0), (t1, x1, p1)) in enumerate(zip(probes, probes[1:]), 1):
            if t0 <= t <= t1:
                z = (t-t0)/(t1-t0)
                pressure = p0 + z*(p1-p0)
                distance = x0 + z*(x1-x0) - gap/2
                if not 0 < distance < math.inf:
                    stop("probe", law, g, k, n, j, 1-j, f"{t=} {distance=}", probes, [], ds)
                slopes.append(pressure/distance)
                break
        else:
            stop("probe", law, g, k, n, n, 1-n, f"missing {t=}", probes, [], ds)
    return dict(g=g, k=k, N=n, right_Px=slopes, max_adjacent_P=max(p for _, _, p in probes))


def measure(law, g, k, signed):
    raw, minima, stops = [], [], []
    for n in GRIDS:
        try:
            ds, minimum = gaps(law, g, k, n, signed=signed)
            raw.append(ds)
            minima.append(minimum)
        except Unresolved as error:
            stops.append(error.args[0])
            raw.append(None)
            minima.append(None)
    if stops:
        return dict(g=g, k=k, gap=raw, unresolved=stops, limit_pass=None)
    ab = 1 if law == "S" else math.exp(0.25)
    ratios = [[d/(ab*g*t*t) for t, d in zip(TIMES, ds)] for ds in raw]
    grid = []
    for values in zip(*ratios):
        a, b, c = [abs(y-x) for x, y in zip(values, values[1:])]
        grid.append(min(values) > 0 and a > 2*b and b > 2*c and 0 < c < 1e-4)
    errors = [abs(r-1) for r in ratios[-1]]
    limit = None
    if all(grid):
        limit = errors[-1] < 0.01 and all(x > y for x, y in zip(errors, errors[1:]))
    return dict(g=g, k=k, gap=raw, minimum_P=minima, fixed_time_pass=grid,
                finest_R=ratios[-1], limit_pass=limit)


if __name__ == "__main__":
    if sys.argv[1:] in (["S", "sign"], ["K", "sign"]):
        law = sys.argv[1]
        rows = [sign_check(law, g, k, n) for g, k in CASES for n in GRIDS]
        print(json.dumps(dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                              law=law, domain="signed", t=TIMES, rows=rows), allow_nan=False))
        sys.exit(0 if all(r["max_adjacent_P"] < 0 and max(r["right_Px"]) < 0 for r in rows) else 1)
    if sys.argv[1:] not in (["S"], ["K"]):
        raise SystemExit("Specify S or K")
    law = sys.argv[1]
    cases = {name: [measure(law, g, k, signed) for g, k in CASES]
             for name, signed in (("strict", False), ("signed", True))}
    print(json.dumps(dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                          python=platform.python_version(), law=law, N=GRIDS, t=TIMES,
                          cases=cases), allow_nan=False))
    sys.exit(0 if all(c["limit_pass"] for group in cases.values() for c in group) else 1)
