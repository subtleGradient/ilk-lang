#!/usr/bin/env python3
"""Bounded strict-2 M3e instrument check. No campaign data or discovery seeds.

Run from the lane root: python proto/amtflow/diagnose/strict_parity.py cuda|mps
Exit 0 requires matched eager execution and, if supported, compiled execution.
An unsupported tier never inherits a pass from its fallback.
"""
import argparse
import fcntl
import hashlib
import json
import os
import platform
import sys
import time
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(ROOT / p) for p in ("elastic", "fast", "alt", ".")]
os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "0"
os.environ["TORCHINDUCTOR_COMPILE_THREADS"] = "1"
if os.environ.get("AMTFLOW_DEVICE"):
    raise SystemExit("unset AMTFLOW_DEVICE: this probe requires separate CPU and accelerator grids")

import numpy as np
import torch
import fused, gpuslot, m3e, solver, terms, ve
from strict import IDENTITY, Unresolved

N, STEPS, DT = 16, 32, 1 / 64
# Absolute errors in solver units, not divisors. State [u,b-I] is O(1) or smaller.
LIMITS = dict(velocity=2e-6, root_delta=2e-6, kinetic=2e-6, elastic=2e-8,
              dissipated=2e-8, filter_loss=2e-8, stress_max=2e-7, detC_min=2e-5)


def require(ok, why):
    if not ok:
        raise AssertionError(why)


def taylor_green():
    # sin(x) cos(y) cos(z), -cos(x) sin(y) cos(z). Exact coefficients avoid
    # host libm/FFT roundoff in the input. The negative kz half is implicit.
    g = solver.Grid(N, device="cpu", dtype=torch.float64)
    initial = torch.zeros(1, 3, *g.k2.shape, dtype=torch.complex64)
    for x in (-1, 1):
        for y in (-1, 1):
            initial[0, 0, x, y, 1] = -1j * x / 8
            initial[0, 1, x, y, 1] = 1j * y / 8
    torch.testing.assert_close(initial.to(g.cdt), solver.taylor_green(g), atol=1e-15, rtol=0)
    return initial


def trajectory(dev, dtype, initial):
    g = solver.Grid(N, device=dev, dtype=dtype)
    f = m3e.Elastic(g, initial.to(dev, g.cdt))
    model = m3e.Model("M3e", None, None)
    frames = []
    for i in range(STEPS + 1):
        if i:
            f.step(dt=DT)
        require(f.uh.device.type == dev and f.uh.dtype == g.cdt and f.steps == i and float(f.t) == i * DT,
                f"wrong device/precision/clock at {i}")
        s = model.scalars(f, None)
        rate = f.uh.real.new_tensor(f.elastic() / m3e.TR)
        q = f.uh.cpu().numpy().copy()
        frames.append(dict(velocity=q[:, :3], root_delta=q[:, 3:], kinetic=float(f.inner(f.uh, f.uh)) / 2,
                           elastic=f.elastic(), dissipated=float(f.dissipated(rate)), filter_loss=f.filtered,
                           stress_max=s["stress_max"], detC_min=s["detC_min"]))
    return {k: np.stack([row[k] for row in frames]) for k in LIMITS}


def compare(frames, ref):
    worst = {}
    for k, limit in LIMITS.items():
        a, b = frames[k], ref[k]
        require(a.shape == b.shape and len(a) == STEPS + 1, f"incomplete {k}")
        diff = np.abs(a - b)
        err = float(diff.max())
        require(err <= limit, f"{k}: max absolute error {err} exceeds {limit}")
        worst[k] = err
    return worst


def boundaries(dev):
    """Compare the stop, first bad cell and untouched input, not just a raised exception."""
    results = {}

    def reject(name, call, x, quantity, location, index="cell_index", flow=None):
        before = x.cpu().numpy().tobytes()
        try:
            call()
        except Unresolved as e:
            require(e.state.get("quantity") == quantity and e.state.get(index) == location, f"{name}: {e.state}")
            require(x.cpu().numpy().tobytes() == before, f"{name}: input changed")
            results[name] = dict(quantity=quantity, **{index: location}, value=e.state.get("value", e.state.get("value_min")))
            if flow is not None:
                results[name].update(t=float(flow.t), step=flow.steps)
        else:
            raise AssertionError(f"{name}: accepted an invalid input")

    g = solver.Grid(N, device=dev)
    zero = torch.zeros_like(g.k2, dtype=g.cdt)[None, None].repeat(1, 3, 1, 1, 1)
    f = m3e.Elastic(g, zero)
    f.step(t_end=DT)
    require(float(f.t) == DT and not f.uh.cpu().numpy().any() and f.filtered == 0., "rest not preserved")
    results["rest_dt"] = float(f.t)
    pending = f._pend
    reject("stalled", lambda: f.step(dt=2**-40), f.uh, "dt", [0], "lane", f)
    candidate = f.uh.clone()
    candidate[0, -1, 0, 0, 0] = -1
    reject("filtered_sum", lambda: f.validate_candidate(candidate), candidate, "det(b)", [0, 0, 0], flow=f)
    require(f.steps == 1 and float(f.t) == DT and f._pend is pending, "failed clock changed books")
    # First midpoint of RK4: a positive, spatially constant
    # b_zz=2 relaxes at -3/(4 tr). A 4 tr step puts the midpoint at 1/2,
    # an 8 tr step at -1. Reject the latter without committing any part of it.
    f = m3e.Elastic(g, zero)
    f.uh[0, -1, 0, 0, 0] = 1
    reject("invalid_midpoint", lambda: f.step(dt=8 * m3e.TR), f.uh, "det(b)", [0, 0, 0], flow=f)
    require(f.steps == 0 and float(f.t) == 0. and f.filtered == 0. and float(f.diss) == 0.
            and f._pend is None, "failed step changed clock or books")

    B = f.one.expand(6, N, N, N)
    G = [[torch.zeros_like(B[0]) for _ in range(3)] for _ in range(3)]
    cell = [1, 2, 3]
    for name, component, value, quantity in (("singular", 5, 0., "det(b)"), ("negative_minor", 3, -1., "minor2(b)"),
                                              ("nonfinite", 0, float("nan"), "b00"),
                                              ("lost_rotation_rank", 0, 2**26, "det(tr(b)I-b)")):
        x = B.clone()
        x[(component, *cell)] = value
        reject(name, lambda: ve.local_rate(f.law, m3e.Pts, x, G), x, quantity, cell)

    a, b = terms.Throttle(0.5, 0), terms.Throttle(0.5, 1)
    a.wc, b.wc = 1., 0.
    alpha = np.float32(terms.M.ALPHA)
    below, above = (np.nextafter(alpha, np.float32(x)) for x in (0, np.inf))
    u2 = torch.tensor([0., float(below), float(alpha), float(above)], device=dev)
    w2 = torch.zeros_like(u2)
    # chi=1 isolates the same wall in reading b. chi=0/0 below must still stop.
    ones = torch.ones_like(u2)
    for label, throttle, w in (("M2a", a, w2), ("M2b", b, ones)):
        nu = throttle.nu(u2[:3], w[:3]).tolist()
        require(nu[0] == 0.5 and nu[1] > 0 and nu[2] == 0, f"{label} wall: {nu}")
        results[label] = nu
        reject(label + "_first_beyond", lambda: throttle.nu(u2, w), u2, "alpha_s^2", [3])
    reject("undefined_chi", lambda: b.nu(u2, w2), u2, "alpha_s^2", [0])

    # The standalone bench forms |u|² itself. These two vectors straddle the wall.
    bench = SimpleNamespace(g=m3e.Pts, throttle=(0.5, None, terms.M.ALPHA, 0.))
    u = torch.tensor([[1/16, 1/16], [np.sqrt(x - np.float32(1/256)) for x in (below, above)], [0., 0.]],
                     dtype=torch.float32, device=dev)
    require((u ** 2).sum(0).tolist() == [float(below), float(above)], "bench boundary inputs")
    G = [[w2[:2] for _ in range(3)] for _ in range(3)]
    G[0][1] = ones[:2]
    reject("bench_first_beyond", lambda: ve.Flow.viscosity(bench, u, G), u, "alpha_s^2", [1])
    return results


def check(dev, out):
    available = torch.cuda.is_available() if dev == "cuda" else torch.backends.mps.is_available()
    if not available:
        out.update(status="unsupported", reason=f"torch {dev} unavailable")
        return
    if dev == "cuda":
        out.update(device=torch.cuda.get_device_name(0), capability=torch.cuda.get_device_capability(0),
                   cuda=torch.version.cuda)
    else:
        out.update(device=torch.backends.mps.get_name() if hasattr(torch.backends.mps, "get_name") else "Metal",
                   macos=platform.mac_ver()[0])
    initial = taylor_green()
    out["initial_sha256"] = hashlib.sha256(initial.numpy().tobytes()).hexdigest()
    cpu = trajectory("cpu", torch.float32, initial)
    double = trajectory("cpu", torch.float64, initial)
    stops = boundaries("cpu")
    out["reference"] = dict(cpu32_vs_cpu64=compare(cpu, double), cpu32_boundaries=stops)
    out["tiers"] = tiers = {}
    eager = None
    for mode in ("eager", "compiled"):
        tier = tiers[mode] = {}
        try:
            if mode == "compiled":
                from torch._dynamo.utils import counters
                start = counters["stats"]["unique_graphs"]
                selected = fused.install(dev)
                tier["selected"] = selected
                if selected.startswith("eager:"):
                    require(dev == "cuda" and out["capability"][0] < 7, "unexpected eager fallback")
                    tier.update(status="unsupported", reason=selected, fallback="eager")
                    mode = "fallback"
                    tier = tiers[mode] = dict(selected="eager")
                else:
                    require(selected == "compiled:" + dev, "unexpected compilation tier")
            else:
                tier["selected"] = "eager"
            frames = trajectory(dev, torch.float32, initial)
            if mode == "compiled":
                tier["graphs"] = counters["stats"]["unique_graphs"] - start
                require(tier["graphs"] >= 2, "no compilation evidence for both point kernels")
            tier.update(samples=len(frames["velocity"]), vs_cpu32=compare(frames, cpu), vs_cpu64=compare(frames, double))
            if mode != "eager":
                require(eager is not None, "missing eager reference")
                tier["vs_device_eager"] = compare(frames, eager)
            actual = boundaries(dev)
            require(actual == stops, f"boundary mismatch: {actual}")
            tier["matched_cpu32_boundaries"] = list(actual)
            if mode == "eager":
                eager = frames
            tier["status"] = "pass"
        except Exception as e:
            tier.update(status="failed", reason=f"{type(e).__name__}: {e}"[:1200])
        finally:
            fused.uninstall()
        print(mode, tier["status"], tier.get("reason", ""), flush=True)
    second = "fallback" if tiers["compiled"]["status"] == "unsupported" else "compiled"
    out["status"] = "pass" if all(tiers[m]["status"] == "pass" for m in ("eager", second)) else "failed"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("device", choices=("cuda", "mps"))
    dev = parser.parse_args().device
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    files = ("solver.py", "strict.py", "terms.py", "measure.py", "nucleon.py", "elastic/m3e.py",
             "elastic/ve.py", "fast/fused.py", "run.py", "alt/gpuslot.py", "diagnose/strict_parity.py")
    out = dict(scope="diagnostic only", identity=IDENTITY, requested=dev, host=platform.node().split(".")[0],
               platform=platform.platform(), torch=torch.__version__, python=platform.python_version(),
               timestamp=time.strftime("%FT%T%z"), commit=os.getenv("AMTFLOW_COMMIT"),
               sources={p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in files},
               recipe=dict(ic="Taylor-Green exact complex64", N=N, steps=STEPS, dt=DT, limits_abs=LIMITS,
                           mu=m3e.MU, tr=m3e.TR, accelerator_precision="float32", numpy=np.__version__,
                           torch_threads=torch.get_num_threads(), mps_cpu_fallback=False))
    try:
        require(IDENTITY == "strict-2", "expected strict-2")
        with open(gpuslot.LOCK, "a") as lock:
            if gpuslot.flag_fresh() or (dev == "cuda" and gpuslot.free_mib() < 2560):
                raise BlockingIOError("big job waiting or less than 2.5 GiB free")
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            out["lock"] = "amtflow-env/gpu.lock exclusive"
            check(dev, out)
    except BlockingIOError as e:
        out.update(status="busy", reason=str(e))
    except Exception as e:
        out.update(status="failed", reason=f"{type(e).__name__}: {e}"[:1200])
    path = HERE / "receipts" / f"strict-2-{dev}-{(out['commit'] or 'local')[:7]}.json"
    path.parent.mkdir(exist_ok=True)
    if path.exists():
        path = path.with_name(f"{path.stem}-{time.time_ns()}.json")
    path.write_text(json.dumps(out, indent=2, allow_nan=False) + "\n")
    print(path, out["status"], out.get("reason", ""))
    return {"pass": 0, "unsupported": 5, "busy": 75}.get(out["status"], 1)


if __name__ == "__main__":
    sys.exit(main())
