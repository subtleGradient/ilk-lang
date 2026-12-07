"""Free alpha-centre search on M05 at 03af72a. No masses, radii or shape lists as inputs."""

import argparse
import inspect
import itertools
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
from scipy.linalg import helmert
from scipy.optimize import minimize

import m05final_tournament as audit
from m05final_common import env_info, peak_rss_mib


EXPOSED = {4, 5, 6, 7, 8, 9, 10, 13, 14}
WIDTH = 1.43  # M05 packet width (fm)


def start_points(count, restart):
    """Cut a compact FCC fragment around a seeded offset. The cut is only a start."""
    rng = np.random.default_rng([105, count, restart])
    radius = int(np.ceil(count ** (1 / 3))) + 2
    sites = np.array(list(itertools.product(range(-radius, radius + 1), repeat=3)))
    sites = sites[sites.sum(axis=1) % 2 == 0]
    origin = np.full(3, 0.5) if restart == 0 else rng.uniform(-1, 1, size=3)
    order = np.argsort(((sites - origin) ** 2).sum(axis=1), kind="stable")
    points = sites[order[:count]].astype(float) * (np.sqrt(2) * WIDTH)
    if restart:
        points *= rng.uniform(0.85, 1.15)
        points += rng.normal(0, 0.25 * WIDTH, points.shape)
    return points - points.mean(axis=0)


def evaluate(points, grid):
    record = audit._eval(dict(na=len(points), pts=points, grid=[grid] * 3))
    for key in ("E_LOCV4", "E_C3", "rE", "norm"):
        if not np.isfinite(record[key]) or record["norm"] <= 0:
            raise ArithmeticError(f"invalid projected {key}: {record[key]}")
    return {key: record[key] for key in ("E_LOCV4", "E_C3", "rE", "norm", "reps", "s")}


def search(points, grid, maxiter):
    """BFGS on all internal Cartesian coordinates, including changes of scale."""
    basis = helmert(len(points))

    def energy(params):
        trial = basis.T @ params.reshape(-1, 3)
        return evaluate(trial, grid)["E_LOCV4"]

    result = minimize(energy, (basis @ points).ravel(), method="BFGS",
                      options=dict(eps=0.001, gtol=0.05, maxiter=maxiter))
    points = basis.T @ result.x.reshape(-1, 3)
    return points, dict(success=bool(result.success), message=result.message,
                        evaluations=result.nfev, iterations=result.nit,
                        max_gradient=float(np.max(np.abs(result.jac))))


def representative_count(points, grid):
    """Count the native rotation board, stopping before the first Hamiltonian contraction."""
    m05 = audit._W["m05"]
    kernel = m05.su4_proj_alphasq
    lines, first = inspect.getsourcelines(kernel)
    loop = first + next(i for i, s in enumerate(lines) if "for ie_rot, wt in reps.values():" in s)

    class Counted(Exception):
        pass

    def trace(frame, event, arg):
        if frame.f_code is kernel.__code__:
            if event == "line" and frame.f_lineno == loop:
                raise Counted(len(frame.f_locals["reps"]))
            return trace
        return None

    cfg = m05.prep_su4_cfg(audit._W["eng"], points)
    rm, weights = audit._grid((grid,) * 3)
    previous = sys.gettrace()
    try:
        sys.settrace(trace)
        kernel(audit._W["eng"], audit._W["ie4"], cfg, cfg, rm, weights)
    except Counted as receipt:
        return receipt.args[0]
    finally:
        sys.settrace(previous)
    raise RuntimeError("native loop not reached")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("pilot", "search", "work"))
    parser.add_argument("output", type=Path)
    parser.add_argument("--counts", default="4,5,6,7,8,9,10,13,14")
    parser.add_argument("--method", choices=("v1", "v2"), default="v1")
    parser.add_argument("--grids")
    parser.add_argument("--first-restart", type=int, default=0)
    parser.add_argument("--restarts", type=int, default=8)
    parser.add_argument("--iterations", type=int, default=100)
    parser.add_argument("--fast-receipt", type=Path,
                        help="use a compiled cell qualified on the exposed free-shape fixtures")
    args = parser.parse_args()
    counts = list(map(int, args.counts.split(",")))
    default_grids = "10,14,20,28,40,48,56" if args.method == "v2" else "6,10,14,20,28,40,48,56"
    grids = list(map(int, (args.grids or default_grids).split(",")))
    if not set(counts) <= EXPOSED:
        parser.error("replay only; target access remains closed")
    if not grids or sorted(set(grids)) != grids or min(grids) < 2:
        parser.error("use increasing, distinct Euler orders >= 2")
    if args.mode == "search" and len(grids) < 3:
        parser.error("search requires two optimization grids and a finer check")
    if args.first_restart < 0 or args.restarts < 1 or args.iterations < 1:
        parser.error("use a nonnegative start index and positive restart and iteration budgets")

    begin = time.monotonic()
    audit._init()
    backend = "upstream-python"
    if args.fast_receipt:
        if args.mode == "work":
            parser.error("the representative-board probe traces the upstream Python")
        from alpha_shape_gen_fast import checked_attach

        backend = checked_attach(args.fast_receipt)
    with args.output.open("x", buffering=1) as out:
        def write(**data):
            data.update(wall_s=time.monotonic() - begin, rss_MiB=peak_rss_mib())
            print(json.dumps(data, allow_nan=False), file=out)

        write(environment=env_info(), backend=backend, method=args.method, threads=int(os.getenv("M05CORE_THREADS", "1")),
              mode=args.mode, counts=counts, grids=grids,
              first_restart=args.first_restart, restarts=args.restarts, iterations=args.iterations)
        for count in counts:
            for restart in range(args.first_restart, args.first_restart + args.restarts):
                if args.method == "v2":
                    import alpha_shape_gen_v2 as v2

                    points = v2.start_points(count, restart)
                    write(count=count, restart=restart, family=v2.family(restart), initial_points=points.tolist())
                else:
                    points = start_points(count, restart)
                for index, grid in enumerate(grids):
                    metadata = dict(count=count, restart=restart, grid=grid)
                    if args.mode == "work":
                        write(**metadata, representatives=representative_count(points, grid))
                        continue
                    if args.mode == "pilot":
                        write(**metadata, points=points.tolist(), evaluation=evaluate(points, grid))
                        continue
                    try:
                        points, fit = search(points, grid, args.iterations)
                        current = evaluate(points, grid)
                    except (ArithmeticError, np.linalg.LinAlgError) as error:
                        write(**metadata, failure=str(error))
                        break
                    write(**metadata, fit=fit, points=points.tolist(), evaluation=current)
                    if index + 1 == len(grids):
                        break
                    try:
                        finer = evaluate(points, grids[index + 1])
                    except (ArithmeticError, np.linalg.LinAlgError) as error:
                        write(**metadata, checked_grid=grids[index + 1], failure=str(error))
                        break
                    energy_change = abs(finer["E_LOCV4"] - current["E_LOCV4"])
                    radius_change = abs(finer["rE"] - current["rE"])
                    # Reoptimize on the finer grid. Agreement of energies at
                    # one geometry alone is not evidence of a converged minimum.
                    if index and fit["success"] and previous_success and (
                        abs(previous["E_LOCV4"] - current["E_LOCV4"]) < 0.1
                        and abs(previous["rE"] - current["rE"]) < 0.001
                        and energy_change < 0.1 and radius_change < 0.001
                    ):
                        write(**metadata, checked_grid=grids[index + 1], accepted=finer)
                        break
                    previous, previous_success = current, fit["success"]
        write(complete=True)


if __name__ == "__main__":
    main()
