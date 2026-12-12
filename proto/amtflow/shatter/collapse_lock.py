"""First-turn instrument; equations and stopping rules in COLLAPSE-LOCK.md."""
import json
import math
import numpy as np
from scipy.integrate import solve_ivp


def run(model, tol):
    G = 0 if model == "fluid" else 1/137.035999084
    rate = 0 if isinstance(model, str) else 1/model

    def terms(y):
        x, q, m1, m3, m4, time, heat = y
        r = np.exp(x)
        gamma = np.hypot(1, q)
        elastic = G*(m4+4*m1-5)/2
        stored = G*r**3*(5/3-2*m1+m4-2*m3/3)/2
        return r, gamma, elastic, stored

    def rhs(s, y):
        r, gamma, p, w = terms(y)
        v = y[1]/gamma
        moments = [rate*r*(1-m)-j*v*m for j, m in zip((1,3,4), y[2:5])]
        return [v, -3*y[1]*v*gamma/(gamma+1)+p-.5, *moments, r, r*rate*w]

    def turn(s, y):
        return y[1]

    def limit(s, y):
        return y[0]-math.log(.001)

    def balance(s, y):
        return terms(y)[2]-.5

    def fast(s, y):
        r, gamma, _, _ = terms(y)
        return abs(y[1])/gamma-rate*r

    turn.direction = 1
    turn.terminal = limit.terminal = True
    events = [turn, limit, balance] + ([fast] if rate else [])
    sol = solve_ivp(rhs, (0,100), [0,0,1,1,1,0,0], method="DOP853",
                    events=events, rtol=tol, atol=tol*1e-2, dense_output=True)
    if sol.status != 1:
        raise ArithmeticError((model, tol, sol.message, sol.t[-1], sol.y[:,-1]))
    history = sol.sol(np.linspace(0, sol.t[-1], 8193))
    r, gamma, p, stored = terms(history)
    error = np.max(abs(6*(r**3*(gamma-1+1/6)+stored+history[6])-1))
    if not error < 1e-6:
        raise ArithmeticError((model, tol, error))
    # 1-|v| would round to zero near the speed-only endpoint.
    deficit = 1/(gamma*(gamma+abs(history[1])))
    return dict(model=model, tol=tol, stop="turn" if len(sol.t_events[0]) else "limit",
                radius=r[-1], time=history[5,-1], min_speed_deficit=min(deficit),
                elastic_end=p[-1], heat_fraction=6*history[6,-1], error=error,
                events={name: dict(t=rows[0,5], radius=np.exp(rows[0,0]))
                        for name, rows in zip(("turn","limit","balance","fast"),sol.y_events)
                        if len(rows)})


if __name__ == "__main__":
    results = []
    for model in ("fluid", .1, 1., 10., "solid"):
        a,b = [run(model, tol) for tol in (1e-9,1e-11)]
        assert a["stop"] == b["stop"] and abs(a["radius"]/b["radius"]-1) < .001
        results.extend((a,b))
    print(json.dumps(results, indent=1, allow_nan=False))
