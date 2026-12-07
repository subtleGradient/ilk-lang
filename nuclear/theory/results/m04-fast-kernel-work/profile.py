#!/usr/bin/env python3
"""Profile the upstream M04 (03af72a), unmodified. One BLAS thread (set here, before NumPy loads).

    profile.py funcs  OUT.json          full main() with a timer around each module function
    profile.py calls  OUT.json          the call list: main() with the four Hamiltonian kernels stubbed out
    profile.py lines  SPEC...           line-level time of one call, SPEC = FUNC:INDEX of the call list
                                        (FUNC in slater box gordon r2 q2; INDEX counts that function's calls)

Also writes the printout next to OUT.json (funcs only).
"""
import json
import os
import sys

for _v in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import contextlib  # noqa: E402
import hashlib  # noqa: E402
import importlib.util  # noqa: E402
import io  # noqa: E402
import linecache  # noqa: E402
import platform  # noqa: E402
import resource  # noqa: E402
import time  # noqa: E402
from collections import defaultdict  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
M04 = ROOT / "repos/asymmetric-tensor/Nuclear Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py"
SHA = "7d8d41dd90788d25c5709f00ed635a2996aa0190c2a3ebb18595f24c7285582f"
KERNELS = {"slater": "slater_ie_covariant", "box": "delta_t_box_unified", "gordon": "delta_t_gordon_perp",
           "r2": "r2_ilam_cov", "q2": "q2_slater_batch"}
OTHERS = ("det_and_minors", "c3_full_svd", "batch_4center_mw", "batch_euler_states", "orb_f_mats",
          "solve_hw_spectrum", "eval_be2_gcm", "eval_be2_full_k", "run_full_k_cov")


def load():
    if hashlib.sha256(M04.read_bytes()).hexdigest() != SHA:
        raise SystemExit("M04 is not the pinned 03af72a file")
    spec = importlib.util.spec_from_file_location("m04", M04)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def rss_mib():
    v = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return v / (1024.0 ** 2) if sys.platform == "darwin" else v / 1024.0


def shape_of(func, args):
    """(n_p, n_n, rotations) of one kernel call."""
    if func in ("slater_ie_covariant",):
        cu, al = args[2], args[6]
    elif func in ("delta_t_box_unified", "delta_t_gordon_perp"):
        cu, al = args[1], args[5]
    elif func == "r2_ilam_cov":
        cu, al = args[1], args[3]
    elif func == "q2_slater_batch":
        cu, al = args[0], args[2]
    else:
        return None
    return len(cu[0]), len(cu[3]), len(al)


def run_main(m04):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        m04.main()
    return buf.getvalue()


def funcs(out):
    m04 = load()
    stack, total, own, calls = [], defaultdict(float), defaultdict(float), defaultdict(int)
    by_shape = defaultdict(lambda: [0, 0.0])
    by_stage = defaultdict(float)
    stage = [1]

    def wrap(name, fn):
        def timed(*args, **kw):
            frame = [0.0]
            stack.append(frame)
            t = time.perf_counter()
            try:
                return fn(*args, **kw)
            finally:
                dt = time.perf_counter() - t
                stack.pop()
                if stack:
                    stack[-1][0] += dt
                calls[name] += 1
                total[name] += dt
                own[name] += dt - frame[0]
                by_stage[f"{stage[0]}:{name}"] += dt - frame[0]
                shp = shape_of(name, args)
                if shp:
                    key = f"{name} p{shp[0]} n{shp[1]} E{shp[2]}"
                    by_shape[key][0] += 1
                    by_shape[key][1] += dt
        return timed

    for name in (*KERNELS.values(), *OTHERS):
        setattr(m04, name, wrap(name, getattr(m04, name)))
    m04.MultiWidthGCMEngine.prep_config = wrap("prep_config", m04.MultiWidthGCMEngine.prep_config)
    real_print = print

    def tee(*a, **k):
        if a and str(a[0]).startswith("[Stage"):
            stage[0] += 1
            real_print(*a, f"rss {rss_mib():.0f} MiB", file=sys.stderr, flush=True)
        real_print(*a, **k)

    m04.print = tee
    t, c = time.perf_counter(), time.process_time()
    text = run_main(m04)
    wall, cpu = time.perf_counter() - t, time.process_time() - c
    Path(out).with_suffix(".txt").write_text(text)
    res = {"host": platform.node(), "platform": platform.platform(), "numpy": np.__version__,
           "wall_s": wall, "cpu_s": cpu, "peak_rss_mib": rss_mib(), "load": os.getloadavg(),
           "calls": dict(calls), "cumulative_s": dict(total), "self_s": dict(own),
           "self_by_stage_s": dict(by_stage),
           "by_shape": {k: {"calls": v[0], "s": v[1]} for k, v in sorted(by_shape.items(), key=lambda kv: -kv[1][1])}}
    Path(out).write_text(json.dumps(res, indent=1))
    real_print(json.dumps({k: res[k] for k in ("wall_s", "cpu_s", "peak_rss_mib", "self_s")}, indent=1))


def call_list(m04):
    """Every Hamiltonian-kernel call of main(), in order, with the kernels stubbed (n = 1, everything else 0)."""
    seen = []

    def stub(name, real_name):
        def fn(*args, **kw):
            seen.append((name, args))
            e = shape_of(real_name, args)[2]
            one, zero = np.ones(e, complex), np.zeros(e, complex)
            if name == "slater":
                # the 8Be WKB integrals need a well at short range, or they divide by zero
                well = -10.0 if len(args[2][0]) == 4 and np.ptp(np.real(args[2][0])[:, 2]) < 6.0 else 0.0
                return one, zero + well, zero + well, zero.copy()
            if name == "box":
                return zero
            if name == "gordon":
                rot_only = args[9] if len(args) > 9 else kw.get("rot_only", False)
                return zero if rot_only else (zero, zero.copy())
            return one.copy(), zero
        return fn

    real = {n: getattr(m04, r) for n, r in KERNELS.items()}
    saved = {n: getattr(m04, n) for n in ("solve_hw_spectrum", "eval_be2_gcm", "eval_be2_full_k")}
    for n, r in KERNELS.items():
        if n != "q2":
            setattr(m04, r, stub(n, r))
    # zero matrices cannot be solved, so the spectrum and B(E2) steps are stubbed too (q2 calls are not listed)
    m04.solve_hw_spectrum = lambda *a, **k: (-28.0, 1.7, 0.0, 0.3)
    m04.eval_be2_gcm = lambda *a, **k: (0.0,) * 6
    m04.eval_be2_full_k = lambda *a, **k: (0.0,) * 5
    # the printed ledgers divide by stubbed zeros; only the call list matters
    with np.errstate(all="ignore"):
        try:
            run_main(m04)
        except Exception as exc:  # reported: the list must reach the last stage
            import traceback
            traceback.print_exc(limit=-3, file=sys.stderr)
            print(f"call list stopped by {type(exc).__name__}", file=sys.stderr)
    for n, r in KERNELS.items():
        setattr(m04, r, real[n])
    for n, f in saved.items():
        setattr(m04, n, f)
    return seen


def calls_cmd(out):
    m04 = load()
    t = time.perf_counter()
    seen = call_list(m04)
    count = defaultdict(int)
    rows = []
    for name, args in seen:
        p, n, e = shape_of(KERNELS[name], args)
        rows.append({"f": name, "i": count[name], "p": p, "n": n, "E": e})
        count[name] += 1
    Path(out).write_text(json.dumps(rows))
    summary = defaultdict(int)
    for r in rows:
        summary[(r["f"], r["p"], r["n"], r["E"])] += 1
    for k, v in sorted(summary.items()):
        print(f"{k[0]:7s} p{k[1]} n{k[2]} E{k[3]:<4d} x{v}")
    print(f"{len(rows)} calls, {time.perf_counter() - t:.1f} s")


def lines(specs):
    m04 = load()
    seen = defaultdict(list)
    for name, args in call_list(m04):
        seen[name].append(args)
    for spec in specs:
        name, idx = spec.split(":")
        args = seen[name][int(idx)]
        fn = getattr(m04, KERNELS[name])
        targets = {fn.__code__, m04.det_and_minors.__code__, m04.c3_full_svd.__code__,
                   m04.batch_4center_mw.__code__}
        spent = defaultdict(float)
        stack = []

        def local(frame, event, arg):
            now = time.perf_counter()
            top = stack[-1]
            if top[0] is not None:
                spent[(top[2], top[0])] += now - top[1]
            if event == "return":
                stack.pop()
                if stack:
                    stack[-1][1] = time.perf_counter()  # the caller's line resumes; callee time is excluded
            else:
                top[0] = frame.f_lineno
                top[1] = time.perf_counter()
            return local

        def trace(frame, event, arg):
            code = frame.f_code
            nested = code.co_filename == str(M04) and code.co_firstlineno > 1169 and code.co_name in (
                "spec_int", "fast_pn_spec", "sp_m_e", "vls", "same_3b", "pair_l2", "two_b", "comb", "tan_proj",
                "df_mats", "co_mask")
            if code in targets or nested:
                if stack and stack[-1][0] is not None:
                    spent[(stack[-1][2], stack[-1][0])] += time.perf_counter() - stack[-1][1]
                stack.append([None, time.perf_counter(), code.co_name])
                return local
            return None

        fn(*args)  # warm
        t = time.perf_counter()
        sys.settrace(trace)
        fn(*args)
        sys.settrace(None)
        wall = time.perf_counter() - t
        p, n, e = shape_of(KERNELS[name], args)
        print(f"\n== {spec}: {fn.__name__} p{p} n{n} E{e}: {wall:.3f} s, peak RSS so far {rss_mib():.0f} MiB")
        for (func, line), s in sorted(spent.items(), key=lambda kv: -kv[1])[:16]:
            print(f"  {100 * s / wall:5.1f}%  L{line:<5d}{func:20s} {linecache.getline(str(M04), line).strip()[:80]}")


if __name__ == "__main__":
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == "funcs":
        funcs(rest[0])
    elif cmd == "calls":
        calls_cmd(rest[0])
    else:
        lines(rest)
