"""The v2 start ladder with the adjoint gradient (OURS), on exposed counts only.

  --engine      cpu: the adjoint in double (fastsearch_adj.c). gpu: FP32 central differences (fastsearch_gpu.py).
                auto: cpu or gpu, whichever was measured faster on this host. gpu-adj: FP32 reverse mode
                (fastsearch_gpu_adj.py). cpu, gpu and auto are what the frozen v3 rule names: keep their meaning.
                Accepted fits and checks are always CPU double.
  --jobs K      K starts at once (one process each; give each fewer kernel threads).
  --mode grad   v2's grids, BFGS options and acceptance rule; only the gradient changes (adjoint, not differences).
  --mode warm   grad + the inverse Hessian carried from one grid to the next.
  --mode fast   warm + long axis on z and unequal (coprime) Euler orders for the optimization levels; the final
                fit and its check run on v2's isotropic grids.
Writes JSONL rows shaped like alpha_shape_gen.py's, one file per run (per start with --jobs > 1).
"""
import argparse
import json
import multiprocessing
import os
import sys
import time
from pathlib import Path

import numpy as np
from scipy.linalg import helmert
from scipy.optimize import minimize

import fastsearch as fs
from alpha_shape_gen import EXPOSED, evaluate
from alpha_shape_gen_v2 import family, start_points
from m05final_common import env_info, peak_rss_mib

LADDER = (10, 14, 20, 28, 40, 48, 56)
RESULTS_DIR = fs.ROOT / "nuclear/theory/results"


def long_axis_z(points):
    """Rigid proper rotation putting the cloud's longest principal axis on z (the energy's exact value is
    invariant; its Euler-quadrature error is several times smaller in this frame)."""
    points = points - points.mean(axis=0)
    _, vectors = np.linalg.eigh(points.T @ points)
    if np.linalg.det(vectors) < 0:
        vectors[:, 0] *= -1
    return points @ vectors


def evaluate_orders(points, orders):
    record = fs.audit._eval(dict(na=len(points), pts=points, grid=list(orders)))
    return {key: record[key] for key in ("E_LOCV4", "E_C3", "rE", "norm", "reps", "s")}


_GPU = {}


def engine_for(engine, count, orders):
    if engine != "auto":
        return engine
    if sys.platform != "darwin":
        return "gpu"                                  # tosh: faster at every level measured
    return "gpu" if count >= 8 and orders[1] >= 14 else "cpu"     # cake: Metal pays a process start per call


def gradient(engine, points, orders):
    if engine == "cpu":
        value, slope, _ = fs.value_and_gradient(points, orders)
        return value, slope
    if engine not in _GPU:
        backend = "metal" if sys.platform == "darwin" else "cuda"
        if engine == "gpu":
            from fastsearch_gpu import Gpu
        else:
            from fastsearch_gpu_adj import GpuAdjoint as Gpu
        _GPU[engine] = Gpu(backend)
    return _GPU[engine].value_and_gradient(points, orders)


def search(points, orders, maxiter, hess_inv0, engine):
    basis = helmert(len(points))

    def both(params):
        value, slope = gradient(engine, basis.T @ params.reshape(-1, 3), orders)
        if not np.isfinite(value) or not np.isfinite(slope).all():
            raise ArithmeticError("invalid projected energy or gradient")
        return value, (basis @ slope).ravel()

    options = dict(gtol=0.05, maxiter=maxiter)
    if hess_inv0 is not None:
        options["hess_inv0"] = hess_inv0
    result = minimize(both, (basis @ points).ravel(), method="BFGS", jac=True, options=options)
    inverse = (result.hess_inv + result.hess_inv.T) / 2
    try:
        np.linalg.cholesky(inverse)
    except np.linalg.LinAlgError:
        inverse = None
    largest = float(np.max(np.abs(result.jac)))
    # FP32 energy noise can stall the line search below the gradient tolerance; the tolerance is the criterion
    return basis.T @ result.x.reshape(-1, 3), dict(
        success=bool(result.success) or largest <= 0.05, message=result.message, engine=engine,
        evaluations=result.nfev, iterations=result.nit, max_gradient=largest), inverse


def run_start(count, restart, mode, engine, write):
    points = start_points(count, restart)
    write(count=count, restart=restart, family=family(restart), initial_points=points.tolist())
    if mode == "fast":
        schedule = [(7, 14, 9), (9, 14, 16)] + [(n,) * 3 for n in LADDER[2:]]
    else:
        schedule = [(n,) * 3 for n in LADDER]
    inverse = previous = None
    previous_success = False
    for index, orders in enumerate(schedule):
        if mode == "fast":
            rotated = long_axis_z(points)
            if inverse is not None:
                # the inverse Hessian rotates with the frame
                left, _, right = np.linalg.svd((points - points.mean(0)).T @ rotated)
                block = np.kron(np.eye(count - 1), left @ right)
                inverse = block.T @ inverse @ block
                inverse = (inverse + inverse.T) / 2
            points = rotated
        meta = dict(count=count, restart=restart, grid=orders[1] if mode == "fast" else orders[0], orders=orders)
        started = time.monotonic()
        try:
            chosen = engine_for(engine, count, orders)
            points, fit, out_inverse = search(points, orders, 100, inverse if mode != "grad" else None, chosen)
            if chosen.startswith("gpu") and not fit["success"]:          # one restart from where the noise stalled it
                points, fit, out_inverse = search(points, orders, 100, None, chosen)
            inverse = out_inverse
            current = evaluate(points, orders[0]) if len(set(orders)) == 1 else evaluate_orders(points, orders)
        except (ArithmeticError, np.linalg.LinAlgError) as error:
            write(**meta, failure=str(error))
            return None
        write(**meta, fit=fit, points=points.tolist(), evaluation=current, level_s=time.monotonic() - started)
        if len(set(orders)) > 1:
            # unequal orders count as an earlier level for the agreement test, never as the accepted fit
            previous, previous_success = current, fit["success"]
            continue
        # v2's acceptance; the finer energy is computed only when the other conditions leave it able to accept
        # (v2 computes it at every level and discards it otherwise)
        if previous is not None and fit["success"] and previous_success and (
                abs(previous["E_LOCV4"] - current["E_LOCV4"]) < 0.1 and abs(previous["rE"] - current["rE"]) < 0.001):
            finer_order = schedule[index + 1][0]
            started = time.monotonic()
            finer = evaluate(points, finer_order)
            if abs(finer["E_LOCV4"] - current["E_LOCV4"]) < 0.1 and abs(finer["rE"] - current["rE"]) < 0.001:
                # certificate in double: the adjoint gradient of the accepted fit on its own grid
                _, slope, _ = fs.value_and_gradient(points, orders)
                helm = helmert(count)
                certificate = float(np.max(np.abs(helm @ (slope - slope.mean(axis=0)))))
                write(**meta, checked_grid=finer_order, accepted=finer, double_max_gradient=certificate,
                      check_s=time.monotonic() - started)
                return dict(finer, grid=finer_order, points=points.tolist(), double_max_gradient=certificate)
        previous, previous_success = current, fit["success"]
    return None


def run_file(task):
    path, cases, mode, engine = task
    fs.setup()
    begin = time.monotonic()
    with path.open("x", buffering=1) as out:
        def write(**data):
            data.update(wall_s=time.monotonic() - begin, rss_MiB=peak_rss_mib())
            print(json.dumps(data, allow_nan=False), file=out)

        write(environment=env_info(), mode=mode, engine=engine, threads=os.getenv("M05CORE_THREADS"),
              load=os.getloadavg(), provenance="OURS optimizer on UPSTREAM-EXACT E_LOCV4")
        for count, restart in cases:
            started, cpu = time.monotonic(), time.process_time()
            best = run_start(count, restart, mode, engine, write)
            write(count=count, restart=restart, start_s=time.monotonic() - started,
                  start_cpu_s=time.process_time() - cpu, result=best, load=os.getloadavg())
            print(count, restart, round(time.monotonic() - started, 1), best and best["E_LOCV4"], flush=True)
        write(complete=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--mode", choices=("grad", "warm", "fast"), required=True)
    parser.add_argument("--engine", choices=("cpu", "gpu", "gpu-adj", "auto"), default="cpu")
    parser.add_argument("--counts", default="6,8")
    parser.add_argument("--seeds", default="0,1,2,3,4,5,6,7")
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    counts = list(map(int, args.counts.split(",")))
    if not set(counts) <= EXPOSED:
        parser.error("exposed counts only")
    cases = [(n, int(s)) for n in counts for s in args.seeds.split(",")]
    if args.jobs == 1:
        run_file((args.output, cases, args.mode, args.engine))
        return
    tasks = [(args.output.with_suffix(f".{n}-{s}.jsonl"), [(n, s)], args.mode, args.engine) for n, s in cases]
    started = time.monotonic()
    with multiprocessing.get_context("spawn").Pool(args.jobs, maxtasksperchild=1) as pool:
        pool.map(run_file, tasks, chunksize=1)
    print("batch", len(tasks), "starts", round(time.monotonic() - started, 1), "s with", args.jobs, "at once")


if __name__ == "__main__":
    main()
