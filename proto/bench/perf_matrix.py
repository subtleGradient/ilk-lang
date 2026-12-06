"""MayaZ-17M performance matrix: every execution path on this host, with identical weights and golden inputs.

    MAYAZ_PYTHON=.venv-ref/bin/python
    $MAYAZ_PYTHON -I bench/perf_matrix.py run OUT.json [--quick] [--no-c] [--no-ref]      (from proto/, on each host)
    $MAYAZ_PYTHON -I bench/perf_matrix.py report OUT1.json OUT2.json ... > report-tables.md

`run` measures, per path (c99 cpu, native cpu, gpu, auto, npu, onnxruntime reference with 1 thread and all threads):
  - no preload, one decision: a fresh process opens the model lazily through mayaz_resident and makes one decision
    (short item synthetic/004, L=23; long item synthetic/020, L=565). Page cache: on Linux the weights file is dropped
    with posix_fadvise(DONTNEED) for "cold" runs and the drop is verified with mincore; "warm" runs verify residency.
    macOS cannot drop it without root: those runs are labelled with the measured residency only.
  - no preload, many decisions: a fresh process, lazy open, then the 22 golden items once in order (elapsed incl. load).
  - preloaded: one process, Resident.preload() (open + device upload + warm-up decision), then
      single latency per item (004 L23, 012 L71, 018 L272, 020 L565): warm-ups, then timed calls; median/p90/p99/max
      many decisions: the 22 golden items in order, repeated for >= 3 s: elapsed, decisions/s, call distribution
      sustained one item (012, L71) for 2 s: decisions/s
    Every call goes through Resident.logits (the public resident API: lock, weights stat, ctypes).
  - correctness: max |logit - onnxruntime golden| over all 22 items, against the engine's spec tolerance.
  - the engine actually used: the tier library that served it; for auto, per item, bitwise against cpu and gpu.
  - optional C-level `bench latency ENGINE` (no Python) for native cpu, gpu, auto and npu: raw text kept.
  - parallel handles: one process per physical core, each its own native cpu handle, item 012 for 3 s.
There is no batched entry point (decide takes one row; its K options are already side by side in that row), so
"many decisions" are always sequential single calls on one handle; a real batch is reported as unavailable.

`report` turns the JSON files into Markdown tables with ideal-limit estimates (see HOSTS and ideal() below for every
assumption) and potential-achieved percentages, as ranges.
"""
from __future__ import annotations

import json
import os
import platform
import re
import subprocess
import sys
import time
from pathlib import Path

P = Path(__file__).resolve().parent.parent          # proto/
sys.path.insert(0, str(P))
BIN = P / "mayaz.ilk" / "bin"
RUNNER = BIN / "mayaz"
ITEMS = [json.loads(l) for l in (P / "golden" / "items.jsonl").read_text().splitlines()]
BYID = {it["id"]: it for it in ITEMS}
SHORT, MED, LONGISH, LONG = "synthetic/004", "synthetic/012", "synthetic/018", "synthetic/020"
TOL = {"npu": 5e-2}                                  # spec.ilk decide_npu \ev; every other engine 1e-4


# ---------------------------------------------------------------- page cache control (Linux drop; residency anywhere)
def incore(path):
    """fraction of the file's pages in the OS page cache (mincore through a private mmap)"""
    import ctypes
    import mmap
    fd = os.open(path, os.O_RDONLY)
    try:
        n = os.fstat(fd).st_size
        mm = mmap.mmap(fd, n, access=mmap.ACCESS_COPY)
        libc = ctypes.CDLL(None)
        pg = os.sysconf("SC_PAGE_SIZE")
        cnt = (n + pg - 1) // pg
        vec = (ctypes.c_ubyte * cnt)()
        b = ctypes.c_char.from_buffer(mm)
        libc.mincore(ctypes.c_void_p(ctypes.addressof(b)), ctypes.c_size_t(n), vec)
        r = sum(v & 1 for v in vec) / cnt
        del b
        mm.close()
        return r
    finally:
        os.close(fd)


def drop(path):
    if not hasattr(os, "posix_fadvise"):
        return False
    fd = os.open(path, os.O_RDONLY)
    os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED)
    os.close(fd)
    return True


def warm(path):
    with open(path, "rb") as f:
        while f.read(1 << 22):
            pass


def loadavg():
    try:
        return [round(x, 2) for x in os.getloadavg()]
    except OSError:
        return None


# ---------------------------------------------------------------- children (fresh processes)
def child(argv):
    """child MODE PATHKIND ENGINE  -> one JSON line on stdout. Env MAYAZ_BIN selects the platform folder."""
    t_start = time.perf_counter()
    mode, kind, engine = argv[:3]
    import numpy as np
    out = {"mode": mode, "kind": kind, "engine": engine}
    if kind == "ref":
        return child_ref(mode, engine, t_start, out)
    import mayaz_resident as R
    out["t_imports_ms"] = (time.perf_counter() - t_start) * 1e3
    tol = TOL.get(engine, 1e-4)
    if mode in ("single", "many"):                    # no preload: the first call loads the model
        r = R.Resident(engine, idle=None, warm=False)
        seq = [BYID[argv[3]]] if mode == "single" else ITEMS
        t0 = time.perf_counter()
        ts, err = [], 0.0
        for it in seq:
            a = time.perf_counter()
            z = r.logits(it)
            ts.append((time.perf_counter() - a) * 1e3)
            err = max(err, float(np.abs(z - np.array(it["logits"])).max()))
        el = (time.perf_counter() - t0) * 1e3
        pre = r.last_preload
        out.update(open_ms=pre["open_ms"], first_call_total_ms=ts[0], first_decision_ms=ts[0] - pre["open_ms"],
                   rest_ms=sum(ts[1:]), elapsed_ms=el, n=len(seq), max_dlogit=err, ok=err <= tol,
                   tier=r.model.tier, t_child_total_ms=(time.perf_counter() - t_start) * 1e3)
        r.close()
    elif mode == "preloaded":
        quick = len(argv) > 3 and argv[3] == "quick"
        r = R.Resident(engine, idle=None)
        out["preload"] = {k: v for k, v in r.preload().items() if k != "weights"}
        out["tier"] = r.model.tier
        lat = {}
        for iid in (SHORT, MED, LONGISH, LONG):
            it = BYID[iid]
            a = time.perf_counter()
            for _ in range(5):
                r.logits(it)
            per = (time.perf_counter() - a) / 5
            budget = 0.6 if quick else 1.5
            n = int(min(200, max(10, budget / max(per, 1e-6))))
            ts = []
            for _ in range(n):
                a = time.perf_counter()
                r.logits(it)
                ts.append((time.perf_counter() - a) * 1e6)
            lat[iid] = stats(ts) | {"L": it["n"], "K": it["k"]}
        out["latency_us"] = lat
        # many: the 22 items in order, whole passes, >= 3 s (>= 2 passes)
        ts, passes, t0 = [], 0, time.perf_counter()
        while passes < 2 or time.perf_counter() - t0 < (1.0 if quick else 3.0):
            for it in ITEMS:
                a = time.perf_counter()
                r.logits(it)
                ts.append((time.perf_counter() - a) * 1e6)
            passes += 1
        el = time.perf_counter() - t0
        out["many"] = {"passes": passes, "decisions": len(ts), "elapsed_s": el, "per_s": len(ts) / el,
                       "call_us": stats(ts), "mean_L": sum(it["n"] for it in ITEMS) / len(ITEMS)}
        it = BYID[MED]
        c, t0 = 0, time.perf_counter()
        while time.perf_counter() - t0 < (1.0 if quick else 2.0):
            r.logits(it)
            c += 1
        out["sustain"] = {"item": MED, "L": it["n"], "decisions": c, "per_s": c / (time.perf_counter() - t0)}
        err, worst = {}, 0.0
        zs = {}
        for it in ITEMS:
            z = r.logits(it)
            zs[it["id"]] = z
            e = float(np.abs(z - np.array(it["logits"])).max())
            err[it["id"]] = e
            worst = max(worst, e)
        out["max_dlogit"], out["ok"], out["tol"] = worst, worst <= tol, tol
        if engine == "auto":                          # which engine served each item: bitwise against cpu and gpu
            import mayaz_ctypes as mz
            used = {}
            mc, mg = mz.Model(engine="cpu"), mz.Model(engine="gpu")
            for it in ITEMS:
                zc, zg = mc.logits(it), mg.logits(it)
                z = zs[it["id"]]
                used[it["id"]] = ("cpu" if np.array_equal(z, zc) else "gpu" if np.array_equal(z, zg) else "neither")
            mc.close()
            mg.close()
            out["auto_used"] = used
        out["stats"] = {k: v for k, v in r.stats().items() if k in ("loads", "unloads", "calls", "tier")}
        r.close()
    elif mode == "spin":                              # parallel handles: one item for N seconds
        secs = float(argv[3])
        r = R.Resident(engine, idle=None)
        r.preload()
        it = BYID[MED]
        c, t0 = 0, time.perf_counter()
        while time.perf_counter() - t0 < secs:
            r.logits(it)
            c += 1
        out.update(decisions=c, elapsed_s=time.perf_counter() - t0)
        r.close()
    print(json.dumps(out))


def child_ref(mode, threads, t_start, out):
    import numpy as np
    import onnxruntime as ort
    import mayaz_paths
    from ref.baseline import feed
    out["t_imports_ms"] = (time.perf_counter() - t_start) * 1e3
    out["ort"] = ort.__version__
    t0 = time.perf_counter()
    so = ort.SessionOptions()
    so.intra_op_num_threads = int(threads)
    so.log_severity_level = 3
    s = ort.InferenceSession(str(mayaz_paths.onnx_file()), so, providers=["CPUExecutionProvider"])
    open_ms = (time.perf_counter() - t0) * 1e3

    def run(it):
        return s.run(["logits"] if "logits" in [o.name for o in s.get_outputs()] else None, feed(it))[0].ravel()[:it["k"]]
    if mode in ("single", "many"):
        seq = [BYID[sys.argv[5]]] if mode == "single" else ITEMS
        ts, err = [], 0.0
        for it in seq:
            a = time.perf_counter()
            z = run(it)
            ts.append((time.perf_counter() - a) * 1e3)
            err = max(err, float(np.abs(z - np.array(it["logits"])).max()))
        out.update(open_ms=open_ms, first_decision_ms=ts[0], first_call_total_ms=open_ms + ts[0], rest_ms=sum(ts[1:]),
                   elapsed_ms=open_ms + sum(ts), n=len(seq), max_dlogit=err, ok=err <= 1e-4, tier="onnxruntime-cpu",
                   t_child_total_ms=(time.perf_counter() - t_start) * 1e3)
    elif mode == "preloaded":
        quick = len(sys.argv) > 5 and sys.argv[5] == "quick"
        a = time.perf_counter()
        run(ITEMS[0])
        out["preload"] = {"open_ms": open_ms, "first_call_ms": (time.perf_counter() - a) * 1e3}
        out["tier"] = "onnxruntime-cpu"
        lat = {}
        for iid in (SHORT, MED, LONGISH, LONG):
            it = BYID[iid]
            a = time.perf_counter()
            for _ in range(3):
                run(it)
            per = (time.perf_counter() - a) / 3
            n = int(min(200, max(10, (0.6 if quick else 1.5) / per)))
            ts = []
            for _ in range(n):
                a = time.perf_counter()
                run(it)
                ts.append((time.perf_counter() - a) * 1e6)
            lat[iid] = stats(ts) | {"L": it["n"], "K": it["k"]}
        out["latency_us"] = lat
        ts, passes, t0 = [], 0, time.perf_counter()
        while passes < 2 or time.perf_counter() - t0 < (1.0 if quick else 3.0):
            for it in ITEMS:
                a = time.perf_counter()
                run(it)
                ts.append((time.perf_counter() - a) * 1e6)
            passes += 1
        el = time.perf_counter() - t0
        out["many"] = {"passes": passes, "decisions": len(ts), "elapsed_s": el, "per_s": len(ts) / el,
                       "call_us": stats(ts), "mean_L": sum(it["n"] for it in ITEMS) / len(ITEMS)}
        it = BYID[MED]
        c, t0 = 0, time.perf_counter()
        while time.perf_counter() - t0 < (1.0 if quick else 2.0):
            run(it)
            c += 1
        out["sustain"] = {"item": MED, "L": it["n"], "decisions": c, "per_s": c / (time.perf_counter() - t0)}
        worst = max(float(np.abs(run(it) - np.array(it["logits"])).max()) for it in ITEMS)
        out["max_dlogit"], out["ok"], out["tol"] = worst, worst <= 1e-4, 1e-4
    print(json.dumps(out))


def stats(ts):
    import numpy as np
    a = np.array(ts)
    return {"n": len(ts), "median": float(np.median(a)), "p90": float(np.percentile(a, 90)),
            "p99": float(np.percentile(a, 99)), "min": float(a.min()), "max": float(a.max()), "mean": float(a.mean())}


# ---------------------------------------------------------------- the orchestrator
def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw).stdout.strip()


def host_info():
    info = {"hostname": platform.node(), "uname": " ".join(platform.uname()), "python": sys.version.split()[0],
            "cpu_count_logical": os.cpu_count()}
    import numpy
    info["numpy"] = numpy.__version__
    try:
        import onnxruntime
        info["onnxruntime"] = onnxruntime.__version__
    except ImportError:
        info["onnxruntime"] = None
    if sys.platform == "darwin":
        info["cpu"] = sh(["sysctl", "-n", "machdep.cpu.brand_string"])
        info["physical_cores"] = int(sh(["sysctl", "-n", "hw.perflevel0.physicalcpu"]) or 0)
        info["os"] = "macOS " + sh(["sw_vers", "-productVersion"])
        info["mem_gb"] = round(int(sh(["sysctl", "-n", "hw.memsize"])) / 2**30, 1)
    else:
        cpu = sh(["sh", "-c", "grep -m1 'model name' /proc/cpuinfo | cut -d: -f2"]) or sh(["sh", "-c", "tr -d '\\0' < /proc/device-tree/compatible"])
        info["cpu"] = cpu.strip()
        cores = sh(["sh", "-c", "sort -u /sys/devices/system/cpu/cpu*/topology/core_cpus_list | wc -l"])
        info["physical_cores"] = int(cores or 0)
        info["os"] = sh(["sh", "-c", ". /etc/os-release; echo $PRETTY_NAME"]) + " " + platform.release()
        info["mem_gb"] = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**30, 1)
        gpu = sh(["sh", "-c", "nvidia-smi --query-gpu=name,driver_version,clocks.max.sm,pcie.link.gen.max,pcie.link.width.max --format=csv,noheader 2>/dev/null"])
        info["gpu"] = gpu or None
        info["governor"] = sh(["sh", "-c", "cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null"])
    import mayaz_paths
    w = mayaz_paths.weights_file()
    info["weights"] = str(w)
    info["weights_sha256"] = mayaz_paths.weights_id(w)
    return info


def platforms():
    """-> {folder: verdict} for the folders that match this host, from the runner"""
    out = {}
    for line in sh([str(RUNNER), "platforms"]).splitlines():
        name, _, v = line.partition(" ")
        out[name] = v.strip()
    return out


def run(argv):
    outp = Path(argv[0])
    quick, no_c, no_ref = "--quick" in argv, "--no-c" in argv, "--no-ref" in argv
    py = sys.executable
    import mayaz_paths
    weights = str(mayaz_paths.weights_file())
    res = {"date": time.strftime("%Y-%m-%d %H:%M %Z"), "host": host_info(), "load_start": loadavg(), "paths": {},
           "unavailable": {}}
    verd = platforms()
    res["platforms"] = verd
    native = sh([str(RUNNER), "which"])
    native = Path(native).name if native else None
    ok = [k for k, v in verd.items() if "self-test ok" in v]
    portable = next((k for k in ok if k.count("-") == 1), None)
    for d in {native, portable} - {None}:
        import mayaz_ctypes as mz                   # provenance through the resolver, not by reading the manifest
        m = mz.manifest(BIN / d)
        res.setdefault("folders", {})[d] = {k: m[k] for k in ("id", "unit", "binding", "legacy") if k in m}
    v = verd.get(native, "")
    gpu = re.search(r"gpu: (\S+)", v).group(1) if native else "none"
    npu = re.search(r"npu: (\S+)", v).group(1) if native else "none"
    paths = []                                       # (label, kind, engine, folder)
    if portable:
        paths.append(("c99-cpu", "lib", "cpu", portable))
    if native and native != portable:
        paths.append(("native-cpu", "lib", "cpu", native))
    else:
        res["unavailable"]["native-cpu"] = "no CPU-specific tier for this host (the c99 build is the native one)"
    if gpu != "none":
        paths += [("gpu", "lib", "gpu", native), ("auto", "lib", "auto", native)]
    else:
        res["unavailable"]["gpu"] = res["unavailable"]["auto"] = f"no GPU tier passes the self-test here ({v})"
    if npu != "none":
        paths.append(("npu", "lib", "npu", native))
    else:
        res["unavailable"]["npu"] = "no NPU tier on this platform"
    have_ort = res["host"]["onnxruntime"] is not None
    try:
        onnx = str(mayaz_paths.onnx_file())
    except Exception as e:                                         # noqa: BLE001
        onnx, have_ort = None, False
        res["unavailable"]["ref"] = f"no mayaz_fp32.onnx: {e}"
    if not have_ort and "ref" not in res["unavailable"]:
        res["unavailable"]["ref"] = "onnxruntime not installed in this Python"
    if have_ort and not no_ref:
        paths += [("ref-ort-1t", "ref", "1", None), (f"ref-ort-{res['host']['physical_cores']}t", "ref", str(res['host']['physical_cores']), None)]
    res["unavailable"]["batch"] = "no batched entry point: decide takes one row (its K options side by side); many = sequential calls"
    linux = hasattr(os, "posix_fadvise")

    def spawn(label, kind, engine, folder, args, cache):
        env = dict(os.environ)
        if folder:
            env["MAYAZ_BIN"] = str(BIN / folder)
        f = onnx if kind == "ref" else weights
        if cache == "cold":
            drop(f)
        elif cache == "warm":
            warm(f)
        frac = incore(f)
        a = time.perf_counter()
        p = subprocess.run([py, "-I", __file__, "child", args[0], kind, engine] + args[1:], capture_output=True,
                           text=True, env=env, cwd=str(P), timeout=600)
        wall = (time.perf_counter() - a) * 1e3
        if p.returncode:
            return {"error": p.stderr[-2000:], "cache": cache}
        d = json.loads(p.stdout.strip().splitlines()[-1])
        d.update(cache=cache if (cache != "cold" or frac < 0.01) else "cold-unverified", incore=frac,
                 process_wall_ms=wall, load=loadavg())
        return d

    for label, kind, engine, folder in paths:
        print(f"== {label} ({folder or 'onnxruntime'}) load {loadavg()}", file=sys.stderr, flush=True)
        R = {"kind": kind, "engine": engine, "folder": folder, "load_before": loadavg(), "noload": []}
        caches = (["warm"] * (2 if quick else 3) + ["cold"] * (1 if quick else 2)) if linux else ["asfound"] * (2 if quick else 3)
        for iid in (SHORT, LONG):
            for c in caches:
                R["noload"].append(spawn(label, kind, engine, folder, ["single", iid], c) | {"item": iid})
        for c in (caches[:1] + caches[-1:]) if linux else caches[:2]:
            R["noload"].append(spawn(label, kind, engine, folder, ["many"], c) | {"item": "all22"})
        R["preloaded"] = spawn(label, kind, engine, folder, ["preloaded"] + (["quick"] if quick else []), "warm" if linux else "asfound")
        if kind == "lib" and not no_c and label != "c99-cpu":
            env = dict(os.environ, MAYAZ_DATA=str(P / "golden"), MAYAZ_WEIGHTS=weights)
            a = time.perf_counter()
            R["c_bench_latency"] = sh([str(BIN / folder / "bench"), "latency", engine], env=env, timeout=900)
            R["c_bench_wall_s"] = time.perf_counter() - a
        R["load_after"] = loadavg()
        res["paths"][label] = R
        outp.write_text(json.dumps(res, indent=1))
    # parallel handles on the best CPU path
    cpu = "native-cpu" if "native-cpu" in res["paths"] else "c99-cpu"
    if cpu in res["paths"]:
        n = res["host"]["physical_cores"] or 1
        folder = res["paths"][cpu]["folder"]
        env = dict(os.environ, MAYAZ_BIN=str(BIN / folder))
        print(f"== parallel {n} x {cpu}", file=sys.stderr, flush=True)
        procs = [subprocess.Popen([py, "-I", __file__, "child", "spin", "lib", "cpu", "3"], stdout=subprocess.PIPE,
                                  text=True, env=env, cwd=str(P)) for _ in range(n)]
        outs = [json.loads(p.communicate()[0].strip().splitlines()[-1]) for p in procs]
        res["parallel"] = {"path": cpu, "processes": n, "item": MED, "decisions": sum(o["decisions"] for o in outs),
                           "per_s": sum(o["decisions"] / o["elapsed_s"] for o in outs), "load": loadavg()}
    res["load_end"] = loadavg()
    outp.write_text(json.dumps(res, indent=1))
    print(f"wrote {outp}", file=sys.stderr)


# ---------------------------------------------------------------- ideal limits (estimates; every number an assumption)
# peak FP32 FLOP/s and bytes/s. "practical" is the fraction of peak a hand-tuned kernel plausibly sustains on these
# small shapes (d=256): it turns each ideal into a range [100 % of peak, practical]. Sources: vendor specs and
# well-known microarchitecture rates; anything marked "assumed" was not measured here.
HOSTS = {
    "tosh": {
        "match": ["i7-7700K"],
        "desc": "Intel i7-7700K (4C/8T Kaby Lake, AVX2 2xFMA256) + NVIDIA GTX 1080 (8 GB GDDR5X), DDR4 dual channel",
        "cpu_peak": 4 * 4.4e9 * 32,            # 4 cores x 4.4 GHz all-core turbo x 32 FP32 FLOP/cycle = 563 GFLOP/s
        "cpu_peak_1core": 4.5e9 * 32,          # 144 GFLOP/s
        "dram_bw": 38.4e9,                     # DDR4-2400 x 2 channels (assumed: DIMM speed not read)
        "cpu_weights_cached": False,           # 8 MB L3 < 19.2 MB of non-embedding weights
        "gpu_peak": 2560 * 2 * 1.733e9,        # 8.87 TFLOP/s at boost clock
        "gpu_bw": 320e9, "gpu_weights_cached": False,   # 2 MB L2
        "gpu_fixed": (5e-6, 20e-6),            # one submit + fence round trip over PCIe, assumed range
        "link_bw": 15.75e9,                    # PCIe 3.0 x16 (assumed width; nvidia-smi reports it when available)
        "storage_bw": 3.2e9,                   # Samsung 960 EVO NVMe seq read (spec); weights on btrfs on it, assumed
    },
    "cake": {
        "match": ["Apple M4", "T8132"],
        "desc": "Apple M4 (Mac mini, 4P+6E, 10-core GPU, 16-core Neural Engine), LPDDR5X-7500 120 GB/s unified",
        "cpu_peak": 2.0e12,                    # P-cluster AMX/SME FP32 outer products (public microbenchmarks; assumed +-25 %)
        "cpu_peak_1core": 4.4e9 * 32,          # NEON: 4 x 128-bit FMA pipes = 32 FLOP/cycle, 141 GFLOP/s
        "dram_bw": 120e9,
        "cpu_weights_cached": None,            # 16 MB P L2 + SLC vs 19.2 MB: maybe partly; range covers both
        "gpu_peak": 4.26e12, "gpu_bw": 120e9, "gpu_weights_cached": False,
        "gpu_fixed": (5e-6, 20e-6),            # Metal command buffer commit + wait, assumed range
        "link_bw": None,                       # unified memory: no host/device copy needed
        "npu_peak": 19e12,                     # 38 TOPS marketing (INT8) -> ~19 TFLOP/s FP16, assumed
        "npu_bw": 120e9, "npu_fixed": (20e-6, 100e-6),   # Core ML / ANE dispatch, assumed range
        "storage_bw": 3.0e9,                   # internal SSD (assumed)
    },
    "gold": {
        "match": ["Apple M1", "t8103"],
        "desc": "Apple M1 (MacBook Air, 4P+4E, 7/8-core GPU) under Asahi Linux, LPDDR4X-4266 68 GB/s unified",
        "cpu_peak": 1.5e12,                    # P-cluster AMX FP32 (public microbenchmarks; assumed +-25 %)
        "cpu_peak_1core": 3.2e9 * 32,          # NEON 102 GFLOP/s
        "dram_bw": 68.25e9, "cpu_weights_cached": None,  # 12 MB P L2 + 8 MB SLC
        "gpu_peak": 2.6e12, "gpu_bw": 68.25e9, "gpu_weights_cached": False,
        "gpu_fixed": (5e-6, 30e-6), "link_bw": None,
        "storage_bw": 2.5e9,
    },
}
PRACTICAL = 0.7                                       # sustained fraction of peak compute (assumed)
PRACTICAL_BW = 0.85                                   # sustained fraction of peak bandwidth (assumed)
NONEMB_FLOATS = 17684480 - 12894208                   # weights.toml: every tensor but the token embeddings
D, LAYER_MACS = 256, 256 * 768 + 256 * 256 + 256 * 768 + 384 * 256
GLOBAL_LAYERS = (0, 3, 6, 7)                          # 7 = the head layer


def pairs(it, local):
    import numpy as np
    pos, seg = np.array(it["position_ids"]), np.array(it["segment_ids"])
    ok = (seg[:, None] >= 0) & (seg[None, :] >= 0) & ((seg[:, None] == 0) | (seg[None, :] == 0) | (seg[:, None] == seg[None, :]))
    if local:
        ok &= np.abs(pos[:, None] - pos[None, :]) <= 64
    ok |= np.eye(len(pos), dtype=bool)
    return int(ok.sum())


def flops(it, dense=False):
    """FP32 FLOPs of one decision as specified: 8 layers of projections on every token, attention over the allowed
    (masked) pairs (dense=True: every pair), and the head. Softmax/LN/GELU are counted as negligible."""
    L = it["n"]
    f = 8 * 2 * L * LAYER_MACS
    if dense:
        f += 8 * 4 * D * L * L
    else:
        g, l = pairs(it, False), pairs(it, True)
        f += sum(4 * D * (g if i in GLOBAL_LAYERS else l) for i in range(8))
    f += 2 * 512 * 256 * (1 + it["k"]) + 2 * 256 * 256 * it["k"]
    return f


def weight_bytes(it, fp16=False):
    return (NONEMB_FLOATS + it["n"] * D) * (2 if fp16 else 4)


def ideal(hw, dev, it):
    """-> (t_low, t_high) seconds: best plausible latency of one warm decision on a dedicated device.
    low: 100 % of peak, weights cache-resident where that is possible, low fixed cost.
    high: PRACTICAL of peak compute, weights streamed from memory at PRACTICAL_BW, high fixed cost."""
    F = flops(it)
    if dev == "cpu":
        peak, bw, cached, fixed = hw["cpu_peak"], hw["dram_bw"], hw["cpu_weights_cached"], (0, 0)
        B = weight_bytes(it)
    elif dev == "gpu":
        peak, bw, cached, fixed = hw["gpu_peak"], hw["gpu_bw"], hw["gpu_weights_cached"], hw["gpu_fixed"]
        B = weight_bytes(it)
    else:
        peak, bw, cached, fixed = hw["npu_peak"], hw["npu_bw"], None, hw["npu_fixed"]
        B = weight_bytes(it, fp16=True)
    lo = max(F / peak, 0 if cached is not False else B / bw) + fixed[0]
    hi = max(F / (PRACTICAL * peak), B / (PRACTICAL_BW * bw)) + fixed[1]
    return lo, hi


def ideal_rate(hw, dev, items):
    """-> (rate_high, rate_low) decisions/s for a batched stream of these items on a dedicated device: weights read
    once per batch, so compute-bound: peak / mean FLOPs (high) and PRACTICAL x that (low)."""
    F = sum(flops(it) for it in items) / len(items)
    peak = hw[f"{dev}_peak"]
    return peak / F, PRACTICAL * peak / F


def ideal_firstload(hw, dev, it, cold):
    """-> (low, high) s for open + first decision with nothing preloaded, excluding interpreter and driver/context
    start-up. low: weights pre-packed and mmapped, only the needed bytes touched (non-embedding weights + L rows);
    high: the whole 70.7 MB file read once. cold adds the storage read; a discrete GPU adds the upload."""
    need, whole = weight_bytes(it), 17684480 * 4
    lo_d, hi_d = ideal(hw, dev, it)
    lo = need / hw["dram_bw"] + lo_d
    hi = whole / (PRACTICAL_BW * hw["dram_bw"]) + hi_d
    if cold:
        lo += need / hw["storage_bw"]
        hi += whole / (PRACTICAL_BW * hw["storage_bw"])
    if dev == "gpu" and hw.get("link_bw"):
        lo += need / hw["link_bw"]
        hi += need / (PRACTICAL_BW * hw["link_bw"])
    return lo, hi


def pct(lo, hi):
    if lo is None:
        return "unknown"
    a, b = sorted((lo, hi))
    f = lambda x: f"{x:.0f}" if x >= 10 else f"{x:.1f}" if x >= 1 else f"{x:.2f}"
    return f"{f(a)}–{f(b)} %"


def report(files):
    import numpy as np
    out = []
    w = out.append
    devof = {"c99-cpu": "cpu", "native-cpu": "cpu", "gpu": "gpu", "auto": None, "npu": "npu"}
    for fn in files:
        r = json.loads(Path(fn).read_text())
        h = r["host"]
        ident = (h.get("cpu") or "") + " " + h["uname"]
        key = next((k for k, v in HOSTS.items() if any(m in ident for m in v["match"])), None)
        hw = HOSTS.get(key)
        busy = max((r.get("load_start") or [0])[0], max((p.get("load_before") or [0])[0] for p in r["paths"].values()))
        w(f"\n### {h['hostname']} — {r['date']}\n")
        w(f"- hardware: {hw['desc'] if hw else h.get('cpu')}; {h.get('physical_cores')} physical cores used for the parallel run; {h['mem_gb']} GB")
        w(f"- OS/runtime: {h['os']}; Python {h['python']}, numpy {h['numpy']}, onnxruntime {h['onnxruntime'] or 'absent'}"
          + (f"; GPU {h['gpu']}" if h.get("gpu") else "") + (f"; governor {h['governor']}" if h.get("governor") else ""))
        w(f"- weights: sha256 {h['weights_sha256'][:16]}… ({h['weights']})")
        for d, u in r.get("folders", {}).items():
            w(f"- folder `{d}`: " + u.replace("\n", "; "))
        w(f"- load average (1/5/15 min): start {r['load_start']}, end {r['load_end']}" +
          ("  **→ provisional: host busy (load > 1)**" if busy > 1 else ""))
        for k, v in r["unavailable"].items():
            w(f"- unavailable: **{k}** — {v}")
        # preloaded single latency
        w("\n**Preloaded, warm (one process; Resident.preload, then timed calls through Resident.logits). µs.**\n")
        w("| path | tier | preload open ms | first call ms | L=23 med / p90 / p99 / max | L=71 med / p99 | L=272 med / p99 | L=565 med / p90 / p99 / max | max\\|Δlogit\\| (tol) |")
        w("|---|---|---|---|---|---|---|---|---|")
        for lab, p in r["paths"].items():
            q = p.get("preloaded", {})
            if "error" in q or not q:
                w(f"| {lab} | error | | | | | | | {q.get('error', '')[-120:]!r} |")
                continue
            lt = q["latency_us"]
            a, b, c, d = (lt[x] for x in (SHORT, MED, LONGISH, LONG))
            tier = q.get("tier") or ("onnxruntime" if p["kind"] == "ref" else f"cpu lib of {p['folder']}")
            fc = q["preload"].get("first_call_ms")
            w(f"| {lab} | {tier} | {q['preload']['open_ms']:.1f} | {fc if fc is None else round(fc, 1)} | "
              f"{a['median']:.0f} / {a['p90']:.0f} / {a['p99']:.0f} / {a['max']:.0f} | {b['median']:.0f} / {b['p99']:.0f} | "
              f"{c['median']:.0f} / {c['p99']:.0f} | {d['median']:.0f} / {d['p90']:.0f} / {d['p99']:.0f} / {d['max']:.0f} | "
              f"{q['max_dlogit']:.1e} ({q['tol']:g}) {'ok' if q['ok'] else 'FAIL'} |")
        for lab, p in r["paths"].items():
            au = p.get("preloaded", {}).get("auto_used")
            if au:
                cnt = {e: sum(1 for v in au.values() if v == e) for e in ("cpu", "gpu", "neither")}
                cpu_items = [f"{k.split('/')[1]}(L={BYID[k]['n']})" for k, v in au.items() if v == "cpu"]
                w(f"\nauto served {cnt['gpu']} of 22 golden items on the GPU, {cnt['cpu']} on the CPU"
                  + (f" ({', '.join(cpu_items)})" if cpu_items else "") + (f", {cnt['neither']} matched neither bitwise" if cnt['neither'] else "") + ".")
        # many / sustained
        w("\n**Many decisions, preloaded: sequential single calls on one handle (no real batch exists).**\n")
        w("| path | 22-item passes | decisions | elapsed s | decisions/s | call med / p99 / max µs | one item L=71 for 2 s: decisions/s |")
        w("|---|---|---|---|---|---|---|")
        for lab, p in r["paths"].items():
            q = p.get("preloaded", {})
            if "many" not in q:
                continue
            m = q["many"]
            w(f"| {lab} | {m['passes']} | {m['decisions']} | {m['elapsed_s']:.2f} | {m['per_s']:.1f} | "
              f"{m['call_us']['median']:.0f} / {m['call_us']['p99']:.0f} / {m['call_us']['max']:.0f} | {q['sustain']['per_s']:.1f} |")
        if r.get("parallel"):
            pp = r["parallel"]
            w(f"\nparallel handles: {pp['processes']} processes × {pp['path']} on synthetic/012 (L=71) for 3 s: "
              f"**{pp['per_s']:.0f} decisions/s** in total (load after: {pp['load']}).")
        # no preload
        w("\n**No preload: a fresh process; the first call loads (Resident, lazy). ms. Cache = weights file page-cache state, verified with mincore.**\n")
        w("| path | item | cache (resident) | runs | open (lib+pack+device) | first decision | open+first | process wall (incl. Python start) | 22 items incl. load |")
        w("|---|---|---|---|---|---|---|---|---|")
        for lab, p in r["paths"].items():
            groups = {}
            for x in p["noload"]:
                if "error" in x:
                    groups.setdefault((x.get("item"), "error"), []).append(x)
                    continue
                groups.setdefault((x["item"], x["cache"]), []).append(x)
            for (iid, cache), xs in groups.items():
                if cache == "error":
                    w(f"| {lab} | {iid} | error | {len(xs)} | {xs[0]['error'][-100:]!r} | | | | |")
                    continue
                rng = lambda k: f"{min(x[k] for x in xs):.1f}–{max(x[k] for x in xs):.1f}" if len(xs) > 1 else f"{xs[0][k]:.1f}"
                inc = f"{min(x['incore'] for x in xs):.0%}–{max(x['incore'] for x in xs):.0%}"
                if iid == "all22":
                    w(f"| {lab} | 22 golden | {cache} ({inc}) | {len(xs)} | {rng('open_ms')} | {rng('first_decision_ms')} | | {rng('process_wall_ms')} | {rng('elapsed_ms')} |")
                else:
                    w(f"| {lab} | L={BYID[iid]['n']} | {cache} ({inc}) | {len(xs)} | {rng('open_ms')} | {rng('first_decision_ms')} | {rng('first_call_total_ms')} | {rng('process_wall_ms')} | |")
        # ideal vs measured
        if not hw:
            w("\n(no hardware model for this host: ideal limits unknown)")
            continue
        w("\n**Ideal limits (estimates) and potential achieved.** Latency: 100 × ideal / measured median; throughput: "
          "100 × measured / ideal. Ranges come from the assumption ranges (see Assumptions); *estimates, not measurements*.\n")
        w("| path | workload | measured | ideal (low–high) | potential achieved |")
        w("|---|---|---|---|---|")
        for lab, p in r["paths"].items():
            q = p.get("preloaded", {})
            dev = devof.get(lab)
            if lab == "auto" and q.get("auto_used"):
                dev = "mixed"
            if "latency_us" not in q:
                continue
            for iid in (SHORT, LONG):
                it = BYID[iid]
                meas = q["latency_us"][iid]["median"] / 1e6
                if dev in ("cpu", "gpu", "npu") or (dev is None and p["kind"] == "ref"):
                    dv = dev or "cpu"
                    lo, hi = ideal(hw, dv, it)
                    w(f"| {lab} | 1 decision L={it['n']}, warm | {meas*1e6:.0f} µs | {lo*1e6:.1f}–{hi*1e6:.1f} µs ({dv}) | {pct(100*lo/meas, 100*hi/meas)} |")
                elif dev == "mixed":
                    used = q["auto_used"][iid]
                    lo, hi = ideal(hw, used, it)
                    w(f"| {lab} | 1 decision L={it['n']}, warm (served by {used}) | {meas*1e6:.0f} µs | {lo*1e6:.1f}–{hi*1e6:.1f} µs | {pct(100*lo/meas, 100*hi/meas)} |")
            m = q["many"]["per_s"]
            dv = dev if dev in ("cpu", "gpu", "npu") else "cpu" if p["kind"] == "ref" else None
            if dev == "mixed":                   # the device's best engine is the yardstick: max of cpu and gpu peaks
                dv = "gpu" if hw["gpu_peak"] >= hw["cpu_peak"] else "cpu"
            if dv:
                hi_r, lo_r = ideal_rate(hw, dv, ITEMS)
                w(f"| {lab} | 22 golden items, sequential stream | {m:.1f} /s | {lo_r:.0f}–{hi_r:.0f} /s batched ({dv}) | {pct(100*m/hi_r, 100*m/lo_r)} |")
            # first load, cold and warm, short item
            for x_cache in ("cold", "warm", "asfound"):
                xs = [x for x in p["noload"] if x.get("item") == SHORT and x.get("cache") == x_cache]
                if not xs or not dv or dev == "mixed":
                    continue
                meas = float(np.median([x["first_call_total_ms"] for x in xs])) / 1e3
                lo, hi = ideal_firstload(hw, dv, BYID[SHORT], x_cache == "cold")
                note = " (cache state unverified: estimate assumes warm)" if x_cache == "asfound" else ""
                w(f"| {lab} | open + first decision L=23, {x_cache} page cache{note} | {meas*1e3:.1f} ms | {lo*1e3:.2f}–{hi*1e3:.2f} ms | {pct(100*lo/meas, 100*hi/meas)} |")
        if r.get("parallel"):
            pp = r["parallel"]
            hi_r, lo_r = ideal_rate(hw, "cpu", [BYID[MED]])
            w(f"| {pp['path']} ×{pp['processes']} processes | L=71 stream, all cores | {pp['per_s']:.0f} /s | {lo_r:.0f}–{hi_r:.0f} /s (cpu) | {pct(100*pp['per_s']/hi_r, 100*pp['per_s']/lo_r)} |")
        cb = [(lab, p["c_bench_latency"]) for lab, p in r["paths"].items() if p.get("c_bench_latency")]
        for lab, txt in cb:
            sel = [l for l in txt.splitlines() if l.startswith("#") or any(i in l for i in (SHORT, MED, LONGISH, LONG))]
            w(f"\nC-level `bench latency` for {lab} (no Python; 5 warm + 50 timed per item; µs):\n\n```\n" + "\n".join(sel) + "\n```")
    print("\n".join(out))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "child":
        child(sys.argv[2:])
    elif cmd == "run":
        run(sys.argv[2:])
    elif cmd == "report":
        report(sys.argv[2:])
    else:
        print(__doc__)
        sys.exit(2)
