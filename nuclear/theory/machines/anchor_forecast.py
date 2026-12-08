"""Run or assemble the preregistered heavy-anchor forecast without measured joins."""

import os

# Apply before importing NumPy (including any indirect imports).
THREAD_ENV = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
              "MKL_NUM_THREADS", "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS")
for variable in THREAD_ENV:
    os.environ[variable] = "1"

import argparse
from datetime import datetime, timezone
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import multiprocessing as mp
import platform
import resource
import socket
import sys
import time

import numpy as np
import scipy
from scipy.optimize import minimize

import anchor_slater as AS
from anchor_slater_gates import BOUNDS, GATE_LBFGS, H_GRAD, STARTS, grid_kw
from anchor_forecast_controls import electron_correction
from anchor_forecast_occupations import NEUTRON_PAIRS, ROSTER

ROOT = AS.ROOT
RESULTS = ROOT / "nuclear/theory/results"
MANIFEST = RESULTS / "anchor-forecast-inputs.json"
GATES = RESULTS / "anchor-slater-scale-work/gates-cake.json"
CALCULATOR = Path(AS.__file__)
CALCULATOR_SHA256 = "01519bc97b9c4fa11283cddd8454bb1c8cbed96b3d7f57a59c3b947b5c5c51ba"
LANES = {
    "cake": ("78Ni", "90Zr", "100Sn", "132Sn", "146Gd", "208Pb"),
    "tosh": ("48Ca", "68Ni", "40Ca", "66Ni", "206Pb", "56Ni"),
}
RADII = ("rE", "r_p", "r_n", "r_p_int", "r_n_int", "skin_int")
RSS_LIMIT_MIB = 8192
CORE_HOUR_LIMIT = 48
WORKERS_PER_HOST = 4


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


def verify_freeze(*, full=False):
    files = json.loads(MANIFEST.read_text())["sha256"]
    for relative, digest in files.items():
        # Remote runs need only the solver's executable inputs, not the score's datasets.
        if full or relative.endswith(".py") or ROOT / relative == GATES:
            if sha(ROOT / relative) != digest:
                raise ValueError(f"Frozen input changed: {relative}")
    if sha(CALCULATOR) != CALCULATOR_SHA256:
        raise ValueError("Calculator differs from the release hash")
    gates = json.loads(GATES.read_text())
    if not gates["all_pass"] or gates["anchor_slater_sha256_16"] != CALCULATOR_SHA256[:16]:
        raise ValueError("No passing gate receipt for the frozen calculator")
    return sha(MANIFEST)


def utc():
    return datetime.now(timezone.utc).isoformat()


def dump(path, value):
    # Exclusive creation prevents accidentally replacing a reserved receipt.
    with path.open("x") as file:
        json.dump(value, file, indent=2, allow_nan=False)
        file.write("\n")


def init_worker():
    # A fixed pool of four processes on each host, capped at five CPU hours per
    # process, bounds the complete minimization work to forty core-hours.
    resource.setrlimit(resource.RLIMIT_CPU, (18000, 18000))
    if sys.platform == "linux":
        memory = RSS_LIMIT_MIB * 1024**2
        resource.setrlimit(resource.RLIMIT_AS, (memory, memory))


def minimize_one(job):
    name, reading, grid, start = job
    nucleus = ROSTER[name]
    start_wall, start_cpu = time.perf_counter(), time.process_time()
    calc = AS.AnchorSlater(nucleus.z, nucleus.n, occupation=nucleus.occupation(),
                           **grid_kw(grid), **AS.READINGS[reading])
    if (calc.Z, calc.N, calc.K) != (nucleus.z, nucleus.n, 0):
        raise ValueError(f"{name}: inconsistent occupation or radial freedom")
    setup = time.perf_counter() - start_wall
    calls = 0
    objective_wall = 0.0
    objective_cpu = 0.0

    def energy(x):
        nonlocal calls, objective_wall, objective_cpu
        calls += 1
        wall, cpu = time.perf_counter(), time.process_time()
        value = calc.energy(*x)
        objective_wall += time.perf_counter() - wall
        objective_cpu += time.process_time() - cpu
        return value

    def value_and_gradient(x):
        axes = H_GRAD * np.eye(2)
        gradient = [(energy(x + axis) - energy(x - axis)) / (2 * H_GRAD) for axis in axes]
        return energy(x), np.array(gradient)

    x = start
    attempts = []
    for _ in range(4):  # Same success/restart policy as the release gates.
        result = minimize(value_and_gradient, x, jac=True, method="L-BFGS-B",
                          bounds=BOUNDS, options=GATE_LBFGS)
        x = result.x
        attempts.append({
            "success": bool(result.success), "status": int(result.status),
            "message": str(result.message), "iterations": int(result.nit),
            "widths_fm": x.tolist(), "E_MeV": float(result.fun),
            "gradient_MeV_per_fm": result.jac.tolist(),
        })
        if result.success:
            break
    values = calc.energy(*x, detail=True)
    binding = float(-values["E"])
    atomic = binding + electron_correction(nucleus.z)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024**2 if sys.platform == "darwin" else 1024)
    if rss > RSS_LIMIT_MIB:
        raise RuntimeError(f"Memory budget exceeded: {rss} MiB")
    return {
        "name": name, "reading": reading, "grid_name": grid, "start_fm": list(start),
        "m05_file_sha256": calc.m.FILE_SHA256,
        "B_nuc_MeV": binding, "B_AME_MeV": atomic,
        "B_nuc_per_A_MeV": binding / nucleus.a, "B_AME_per_A_MeV": atomic / nucleus.a,
        **values,
        "success": bool(result.success),
        "interior": bool(all(lo + 1e-3 < v < hi - 1e-3 for v, (lo, hi) in zip(x, BOUNDS))),
        "attempts": attempts, "n_objective_evaluations": calls,
        "setup_s": setup, "wall_s": time.perf_counter() - start_wall,
        "cpu_s": time.process_time() - start_cpu,
        "objective_wall_s_per_eval": objective_wall / calls,
        "objective_cpu_s_per_eval": objective_cpu / calls,
        "peak_rss_MiB": rss,
    }


def jobs(names):
    return list(product(names, AS.READINGS, AS.GRIDS, STARTS))


def run(lane, output):
    freeze = verify_freeze()
    start, wall, cpu = utc(), time.perf_counter(), time.process_time()
    lane_jobs = jobs(LANES[lane])
    with mp.get_context("fork").Pool(WORKERS_PER_HOST, initializer=init_worker) as pool:
        rows = []
        for row in pool.imap(minimize_one, lane_jobs):
            rows.append(row)
            print(f"{lane} {len(rows)}/{len(lane_jobs)}: "
                  f"{row['name']} {row['reading']} {row['grid_name']} {row['start_fm']}", flush=True)
    dump(output, {
        "lane": f"anchor-fc-{lane}", "hostname": socket.gethostname(), "platform": platform.platform(),
        "python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
        "prereg_manifest_sha256": freeze, "started_utc": start, "finished_utc": utc(),
        "workers": WORKERS_PER_HOST, "thread_env": {k: os.environ[k] for k in THREAD_ENV},
        "wall_s": time.perf_counter() - wall, "parent_cpu_s": time.process_time() - cpu, "minimizations": rows,
    })


def interval(values):
    return [min(values), max(values)]


def difference(heavy, light, key, divisor=1, *, square=False):
    def transformed(x):
        return x**2 if square else x
    lo_h, hi_h = map(transformed, heavy["ranges"][key])
    lo_l, hi_l = map(transformed, light["ranges"][key])
    return {
        "value": (transformed(heavy["fine"][key]) - transformed(light["fine"][key])) / divisor,
        "range": [(lo_h - hi_l) / divisor, (hi_h - lo_l) / divisor],
        "endpoints_converged": heavy["converged"] and light["converged"],
    }


def summarize(rows):
    ranges = {key: interval([r[key] for r in rows]) for key in (
        "E", "B_nuc_MeV", "B_AME_MeV", *RADII
    )}
    spread_ok = {
        key: bounds[1] - bounds[0] <= (0.05 if key == "E" else 0.001)
        for key, bounds in ranges.items() if key == "E" or key in RADII
    }
    optimizer_ok = all(r["success"] and r["interior"] for r in rows)
    grid_ok = all(
        tuple(row["grid"][key] for key in ("nq", "nx", "n_so", "r_so_fm")) == AS.GRIDS[row["grid_name"]]
        and abs(row["grid"]["dr_so_fm"] - (row["grid"]["r_so_fm"] - 1e-3) / (row["grid"]["n_so"] - 1)) < 1e-12
        for row in rows
    )
    return {
        "fine": min((r for r in rows if r["grid_name"] == "fine"), key=lambda r: r["E"]),
        "ranges": ranges, "optimizer_ok": optimizer_ok, "grid_ok": grid_ok, "spread_ok": spread_ok,
        "converged": optimizer_ok and grid_ok and all(spread_ok.values()),
    }


def contrasts_and_order(endpoints):
    contrasts = {}
    for label, (heavy, light, divisor) in NEUTRON_PAIRS.items():
        d = difference(endpoints[heavy], endpoints[light], "B_AME_MeV", divisor)
        lo, hi = d["range"]
        contrasts[label] = {**d, "spread_ok": (hi - lo) * divisor <= 0.10}
    d = difference(endpoints["48Ca"], endpoints["40Ca"], "rE", square=True)
    contrasts["Ca shift"] = {**d, "spread_ok": d["range"][1] - d["range"][0] <= 0.01}
    contrasts["Pb-Ca skin"] = difference(endpoints["208Pb"], endpoints["48Ca"], "skin_int")
    ordering = {}
    for name, nuc in ROSTER.items():
        own = endpoints[name]
        margins = {"B_nuc > 0": {
            "value": own["fine"]["B_nuc_MeV"], "range": own["ranges"]["B_nuc_MeV"],
            "endpoints_converged": own["converged"],
        }}
        for lighter, other in ROSTER.items():
            if other.a < nuc.a and (other.z == nuc.z or other.n == nuc.n):
                d = difference(own, endpoints[lighter], "B_nuc_MeV")
                margins[lighter] = {**d, "spread_ok": d["range"][1] - d["range"][0] <= 0.10}
        ordering[name] = margins
    return contrasts, ordering


def assemble(shard_paths, output):
    freeze = verify_freeze()
    shards = [json.loads(path.read_text()) for path in shard_paths]
    by_key = {}
    source = {}
    for path, shard in zip(shard_paths, shards):
        lane = shard["lane"].removeprefix("anchor-fc-")
        if lane not in LANES or lane in source or shard["prereg_manifest_sha256"] != freeze:
            raise ValueError(f"Wrong lane or preregistration in {path}")
        rows = shard.pop("minimizations")
        got_jobs = [(r["name"], r["reading"], r["grid_name"], tuple(r["start_fm"])) for r in rows]
        if got_jobs != jobs(LANES[lane]):
            raise ValueError(f"Unexpected or missing jobs in {path}")
        expected_m05 = sha(AS.M05_PATH)
        if any(r["m05_file_sha256"] != expected_m05 for r in rows):
            raise ValueError(f"Unexpected M05 calculation input in {path}")
        source[lane] = {**shard, "file": path.name, "sha256": sha(path)}
        by_key.update(zip(got_jobs, rows))
    if set(by_key) != set(jobs(ROSTER)):
        raise ValueError("Expected all 288 preregistered jobs exactly once")
    core_hours = (sum(r["cpu_s"] for r in by_key.values())
                  + sum(s["parent_cpu_s"] for s in source.values())) / 3600
    peak_rss = max(r["peak_rss_MiB"] for r in by_key.values())
    if core_hours > CORE_HOUR_LIMIT or peak_rss > RSS_LIMIT_MIB:
        raise ValueError("Forecast budget exceeded")
    readings = {}
    for reading in AS.READINGS:
        endpoints = {
            name: summarize([by_key[name, reading, grid, start] for grid in AS.GRIDS for start in STARTS])
            for name in ROSTER
        }
        contrasts, ordering = contrasts_and_order(endpoints)
        readings[reading] = {"endpoints": endpoints, "contrasts": contrasts, "ordering": ordering}
    dump(output, {
        "assembled_utc": utc(), "prereg_manifest_sha256": freeze, "shards": source,
        "minimizations": len(by_key), "core_hours": core_hours, "peak_rss_MiB": peak_rss,
        "roster": {name: {
            "id": nuc.id, "Z": nuc.z, "N": nuc.n, "A": nuc.a, "split": nuc.split, "exposure": nuc.exposure,
            "occupation_n_l_2j": dict(zip(("protons", "neutrons"), nuc.occupation())),
        } for name, nuc in ROSTER.items()},
        "readings": readings,
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    run_parser = sub.add_parser("run")
    run_parser.add_argument("lane", choices=LANES)
    run_parser.add_argument("output", type=Path)
    assemble_parser = sub.add_parser("assemble")
    assemble_parser.add_argument("output", type=Path)
    assemble_parser.add_argument("shards", nargs=2, type=Path)
    args = parser.parse_args()
    if args.command == "run":
        run(args.lane, args.output)
    else:
        assemble(args.shards, args.output)
