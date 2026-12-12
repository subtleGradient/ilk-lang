"""G35D finite / extruded pilot. On tosh under the AMT GPU lock; see G35D.md."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import cupy as cp
import numpy as np

kernel = Path(__file__).with_suffix(".cu").read_bytes()
module = cp.RawModule(code=kernel.decode(), options=("--std=c++17",))
index, density, force, probe = (module.get_function(s) for s in
                                ("index3", "density3", "force3", "probe"))
cells = cp.arange(32**3+1, dtype=cp.int32)


def launch(f, n, *args):
    f(((n+127)//128,), (128,), (*args, np.int32(n)))


def assemble(x, v, mass):
    n = len(x)
    key = cp.empty(n, dtype=cp.int32)
    launch(index, n, x, key)
    order = cp.argsort(key)
    x, v = x[order], v[order]
    start = cp.searchsorted(key[order], cells).astype(cp.int32)
    rho = cp.empty(n)
    g = cp.empty_like(rho)
    a = cp.empty_like(x)
    for f in (density, force):
        launch(f, n, x, start, rho, g, a, np.float64(mass*21/(2*np.pi)))
    return x, v, start, rho, a


def check():
    # Cluster straddles the box seams. Independent dense periodic CPU sums.
    x = np.random.default_rng(517).normal(size=(300, 3)) % 32
    q, _, bins, rho, a = assemble(cp.asarray(x), cp.zeros_like(x), .04)
    x = q.get()
    dx = x[:, None, :] - x[None, :, :]
    dx -= 32*np.rint(dx/32)
    r = np.linalg.norm(dx, axis=-1)
    t = np.where(r < 1, 1-r, 0)
    w = .04*21/(2*np.pi)
    ref = (w*t**4*(1+4*r)).sum(axis=1)
    g = (.5+np.log(ref))/ref**2
    f = np.einsum("ij,ijk->ik", 20*w*t**3*(g[:, None]+g), dx)
    test = cp.asarray(np.ascontiguousarray((x+.4) % 32))
    d = cp.empty(len(x))
    launch(probe, len(x), q, bins, test, d, np.float64(0))
    delta = test.get()[:, None] - x[None]
    delta -= 32*np.rint(delta/32)
    dist = np.linalg.norm(delta, axis=-1).min(axis=1)
    errors = [abs(rho.get()-ref).max(), abs(a.get()-f).max(), abs(dist-d.get()).max()]
    if not all(e < 1e-10 for e in errors):
        raise ArithmeticError(errors)
    return list(map(float, errors))


def cube_grid(n):
    return cp.ascontiguousarray(cp.indices((n,)*3, dtype=cp.float64).reshape(3, -1).T)


grid = (cube_grid(64)+.5)/2
child = (cube_grid(2)-.5)/2


def clearance(x, bins):
    # Refine every possibly uncovered cube. If no such cubes touch any
    # periodic seam, material coverage separates this vacuum from all copies.
    q = grid
    lower = 0.
    where = None
    for pitch in (.5, .25, .125):
        pad = np.sqrt(3)*pitch/2
        d = cp.empty(len(q))
        launch(probe, len(q), x, bins, q, d, np.float64((1-pad)**2))
        i = int(cp.argmax(d))
        if float(d[i]) > 1+lower:
            lower, where = float(d[i])-1, q[i].get().tolist()
        if not float(d[i]):
            return dict(radius=0., upper=0., centre=None, enclosed=False)
        keep = q[d>0]
        if pitch == .125:
            upper = None if float(d[i]) >= 2 else float(d[i])+pad-1
            enclosed = lower>0 and bool(cp.all((keep>pitch/2) & (keep<32-pitch/2)))
            return dict(radius=lower, upper=upper, centre=where, enclosed=enclosed)
        if len(keep)>500_000:
            raise MemoryError("detector work budget")
        q = (keep[:, None, :]+child*pitch).reshape(-1, 3)


def run(n, rate, extrude, end):
    direct = check()
    h = 32/n
    mass = h**3*np.exp(.16-.5)
    x = (cube_grid(n)+.5)*h
    X,Y,Z = (x-16).T
    v = cp.zeros_like(x)
    region = (abs(X)<8) & (abs(Y)<6)
    if not extrude:
        region &= abs(Z)<6
    v[:,0] = cp.where(region, .45*cp.sign(X), 0.)
    v[:,1] = .20*cp.tanh(32*cp.sin(2*np.pi*X/32)/(1.6*np.pi))
    tag = f"g35d-{n}-{rate}-{'channel' if extrude else 'finite'}"
    record = dict(N=n, rate=rate, extruded=extrude, direct=direct, device=cp.cuda.runtime.getDeviceProperties(0)["name"].decode(),
                  cupy=cp.__version__, sha256=hashlib.sha256(kernel+Path(__file__).read_bytes()).hexdigest(),
                  frames=[], stop=None)
    tick = time.monotonic()
    x,v,bins,rho,a = assemble(x, v, mass)
    top = 0.
    for step in range(rate*end+1):
        if step:
            half = v+a/(2*rate)
            x,v,bins,rho,a = assemble((x+half/rate) % 32, half, mass)
            v += a/(2*rate)
        t = step/rate
        speed = float(cp.sqrt(cp.max(cp.sum(v*v, axis=1))))
        if not np.isfinite(speed):
            raise FloatingPointError((step,speed))
        if speed >= 1.:
            record["stop"] = [t,speed]
            break
        top = max(top, speed)
        if step%(rate//8):
            continue
        kinetic = cp.mean(v*v, axis=0).get()/2
        energy = float(cp.mean(np.exp(.5)-(1.5+cp.log(rho))/rho))+kinetic.sum()
        momentum = cp.mean(v, axis=0).get()
        if not step:
            e0,p0=energy,momentum
        eerr = float(abs(energy-e0)/e0)
        perr = float(np.linalg.norm(momentum-p0))
        if not (eerr < .001 and perr < 1e-5):
            raise ArithmeticError((step,eerr,perr))
        frame = dict(t=t, speed=speed, kinetic=kinetic.tolist(), energy=float(energy),
                     de=eerr, dp=perr, **clearance(x,bins))
        record["frames"].append(frame)
        if step%rate==0:
            print(tag, t, speed, frame["radius"], kinetic[-1], round(time.monotonic()-tick,2), flush=True)
    record.update(seconds=time.monotonic()-tick, top=top)
    Path(tag+".json").write_text(json.dumps(record,allow_nan=False,indent=1)+"\n")
    print(tag, record["stop"], "largest", max(f["radius"] for f in record["frames"]), flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("n", type=int, choices=(96,128))
    p.add_argument("rate", type=int, choices=(96,192))
    p.add_argument("--extrude", action="store_true")
    p.add_argument("--end", type=int, default=10)
    args=p.parse_args()
    cp.get_default_memory_pool().set_limit(size=3*1024**3)
    run(args.n,args.rate,args.extrude,args.end)
