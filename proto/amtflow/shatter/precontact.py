#!/usr/bin/env python3
"""Conditional intact Euler instrument. Run `python3 precontact.py K` or `... S`.
Outputs JSON to stdout. No continuation at contact.
"""
import hashlib
import json
import math
import platform
import sys
from pathlib import Path


def require(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def cutoff(law):
    require(law in ("K", "S"), f"unknown law {law}")
    return math.exp(-0.5) if law == "K" else 0.5


def derivative(f, h):
    return [(b-a)/(2*h) for a, b in zip(f, f[2:])]


def predict(f, df, ddf, s):
    return [a + s*(b + s*c/2) for a, b, c in zip(f, df, ddf)]


def cubic(f, i, w):
    """Value and derivative in cell units, centered Hermite slopes."""
    d = f[i+1] - f[i]
    l = (f[i+1] - f[i-1])/2
    r = (f[i+2] - f[i])/2
    a, b = l + r - 2*d, 3*d - 2*l - r
    return f[i] + w*(l + w*(b + w*a)), l + w*(2*b + 3*w*a)


def certify(margin, rate, accel, dt):
    """Certify the entire predictor slab via Bernstein control values."""
    for s in (0, dt):
        # J_t is linear in time. Check all four spatial Bezier controls.
        v = [a+s*b for a, b in zip(rate, accel)]
        for i in range(1, len(v)-2):
            require(0 < v[i] < math.inf and 0 < v[i+1] < math.inf
                    and v[i] + (v[i+1]-v[i-1])/6 > 0
                    and v[i+1] - (v[i+2]-v[i])/6 > 0, f"expansion at {i=} {s=}")
    # Quadratic time controls: start, start + dt/2 * initial derivative, end.
    for m in (margin, [a-dt*b/2 for a, b in zip(margin, rate)],
              [a-dt*(b+dt*c/2) for a, b, c in zip(margin, rate, accel)]):
        second = [(r-c)-(c-l) for l, c, r in zip(m, m[1:], m[2:])]
        for i, (a, b) in enumerate(zip(second, second[1:])):
            # Cubic second derivative is linear; test both ends.
            require(0 < 2*a-b < math.inf and 0 < 2*b-a < math.inf,
                    f"nonconvex cell {i+1}: {a=} {b=}")
        require(m[2] < m[0] and m[-1] > m[-3], "minimum outside supported cells")


def minimum(m):
    # Strict convexity already proved. Bracket the unique zero of the
    # spatial derivative, including the case of equal adjacent samples.
    i = next(j for j in range(1, len(m)-2) if m[j+2] >= m[j])
    lo, hi = 0., 1.
    for _ in range(54):
        w = (lo+hi)/2
        if cubic(m, i, w)[1] < 0:
            lo = w
        else:
            hi = w
    return cubic(m, i, hi)[0], i, hi


def detect(law, y, density, u, dt):
    """Initial position labels on an increasing regular grid. Return at first touch."""
    rb, h = cutoff(law), y[1]-y[0]
    x, J = y[:], [1.]*len(y)
    t = 0.
    step = 0
    last = None
    try:
        require(0 < h < math.inf and 0 < dt < math.inf and len(y) == len(density) == len(u)
                and all(b-a == h for a, b in zip(y, y[1:])), "bad grid")
        while True:
            require(len(y) >= 9 and t < t+dt < math.inf, "lost grid or stalled clock")
            for i, (r, j, p, v) in enumerate(zip(density, J, x, u)):
                require(0 < j < math.inf and rb < r/j < math.inf and math.isfinite(v)
                        and math.isfinite(p) and (not i or p > x[i-1]),
                        f"bad state {i=} {r=} {j=} {p=} {v=}")
            rho = [r/j for r, j in zip(density, J)]
            P = [0.5+math.log(r) if law == "K" else r-0.5 for r in rho]
            require(min(P) > 0, f"initial/accepted pressure {min(P)}")
            # J_t = u_y; R u_t = -P_y; P_t = -rho*a²*u_y/J.
            du = derivative(u, h)
            acc = [-p/r for p, r in zip(derivative(P, h), density[1:-1])]
            pt = [-(1 if law == "K" else r)*v/j for r, v, j in zip(rho[1:-1], du, J[1:-1])]
            jerk = [-p/r for p, r in zip(derivative(pt, h), density[2:-2])]
            rate, accel = du[1:-1], derivative(acc, h)
            margin = [r/rb-j for r, j in zip(density[2:-2], J[2:-2])]
            flat = all(min(f) == max(f) for f in (margin, rate, accel))
            if flat:
                require(0 < rate[0] < math.inf and 0 < rate[0]+dt*accel[0] < math.inf,
                        "nonexpanding flat patch")
            else:
                certify(margin, rate, accel, dt)

            def trial(s):
                # A sign test on the polynomial only. No EOS or dynamics
                # evaluated on a nonpositive-pressure trial.
                m = [a-s*(b+s*c/2) for a, b, c in zip(margin, rate, accel)]
                return (m[0], None, None) if flat else minimum(m)

            require(trial(0)[0] > 0, "nonpositive reconstructed start")
            last = dict(time=t, y=y, R=density, x=x, J=J, u=u)
            if trial(dt)[0] <= 0:
                lo, hi = 0., dt
                while lo < (lo+hi)/2 < hi:
                    mid = (lo+hi)/2
                    if trial(mid)[0] > 0:
                        lo = mid
                    else:
                        hi = mid
                require(t+hi > t, "unresolved contact increment")
                if flat:
                    return dict(status="unresolved: simultaneous", time=t+hi, step=step,
                                last_time=t, last_J=J[2], last_P=P[2])
                _, i, w = trial(hi)
                position = predict(x[2:-2], u[2:-2], acc[1:-1], hi)
                velocity = predict(u[2:-2], acc[1:-1], jerk, hi)
                place, dx = cubic(position, i, w)
                _, dv = cubic(velocity, i, w)
                require(0 < dx < math.inf and 0 < dv < math.inf and math.isfinite(place)
                        and all(a < b for a, b in zip(position, position[1:])), "bad trace")
                return dict(status="isolated", time=t+hi, label=y[i+2]+w*h, x=place,
                            slope=dv/dx, step=step)

            x, u, J = (predict(x[2:-2], u[2:-2], acc[1:-1], dt),
                       predict(u[2:-2], acc[1:-1], jerk, dt),
                       predict(J[2:-2], rate, accel, dt))
            density, y = density[2:-2], y[2:-2]
            step, t = step+1, t+dt
    except (ArithmeticError, ValueError, StopIteration) as exc:
        context = dict(law=law, h=h, dt=dt, step=step, time=t, reason=str(exc),
                       y=y, R=density, x=x, J=J, u=u, last=last)
        Path(f"unresolved-precontact-{law}.json").write_text(json.dumps(context))
        raise


def reference(law):
    def speed(b):
        return math.sqrt(1 - 0.5*(b-1 if law == "K" else math.log(b)))

    h = 0.02/256
    t = h/3 * math.fsum((1 if i in (0, 256) else 4 if i % 2 else 2)/speed(1+i*h)
                        for i in range(257))
    return (t, 0.125, 0.125-0.375*t, speed(1.02)/1.02)


def run(law, n, steps, phase, A):
    y = [(i+phase)/n for i in range(-n, n+1)]
    z = [p-0.125 for p in y]
    r = 1.02*cutoff(law)
    density = [r/(1-A*r*p*p) if law == "K" else r*math.exp(A*p*p) for p in z]
    u = [p-0.375 for p in z]
    return detect(law, y, density, u, 1/steps)


def difference(a, b):
    return max(abs(x-y) for x, y in zip(a, b))


def campaign(law):
    exact = reference(law)
    rows, gates = {}, {}
    grids = dict(space=[(n, 1024) for n in (64, 128, 256, 512)],
                 time=[(256, s) for s in (512, 1024, 2048, 4096)])
    phases = (0, 0.5, 0.25)
    fields = ("time", "label", "x", "slope")
    for axis, sequence in grids.items():
        endpoints = []
        for phase in phases:
            outputs = []
            for n, steps in sequence:
                key = f"{n}/{steps}/{phase}"
                if key not in rows:
                    event = run(law, n, steps, phase, 0.125)
                    flat = run(law, n, steps, phase, 0.)
                    rows[key] = dict(event=event, flat=flat)
                event, flat = rows[key].values()
                require(event["status"] == "isolated" and event["slope"] > 0, key)
                require(flat["status"] == "unresolved: simultaneous"
                        and not set(fields[1:]).intersection(flat)
                        and abs(flat["time"]-0.02) < 1e-12, key)
                outputs.append(tuple(event[f] for f in fields))
            endpoints.append(outputs[-1])
            delta = [difference(a, b) for a, b in zip(outputs, outputs[1:])]
            passed = (max(delta) < 1e-7 if axis == "time" and law == "K" else
                      all(0 < b < 0.6*a for a, b in zip(delta, delta[1:])))
            gates[f"{axis}/{phase}"] = dict(delta=delta, passed=passed)
        error = max(difference(a, exact) for a in endpoints)
        spread = max(difference(a, b) for a in endpoints for b in endpoints)
        gates[axis] = dict(error=error, spread=spread, passed=max(error, spread) < 1e-6)
    return dict(law=law, python=platform.python_version(),
                sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                fields=fields, exact=exact, rows=rows, gates=gates,
                passed=all(g["passed"] for g in gates.values()))


if __name__ == "__main__":
    result = campaign(sys.argv[1])
    print(json.dumps(result, allow_nan=False, indent=2))
    sys.exit(0 if result["passed"] else 1)
