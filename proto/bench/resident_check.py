"""Resident-weights check (mayaz_resident): reuse, explicit unload, idle eviction, reload correctness, serialized
concurrent calls, keep-loaded, stale-weights reloads, and the one-time preload cost with a cold and a warm page cache.

    MAYAZ_BIN=mayaz.ilk/bin/<platform> .venv-ref/bin/python -I bench/resident_check.py cpu gpu auto [npu]   (from proto/)

Prints measurements. Concurrent results are checked against the engine's tolerance on the golden logits (1e-4; npu
5e-2, its fp16 \ev in spec.ilk, as bench selftest) and against the same handle's serial results. Uses a scratch copy of the
weights in $TMPDIR for the stale-weights part.
"""
import json, os, shutil, sys, tempfile, threading, time
from pathlib import Path
import numpy as np
P = str(Path(__file__).resolve().parent.parent); engines = sys.argv[1:] or ["cpu"]
S = tempfile.mkdtemp(prefix="mayaz-resident-"); os.makedirs(f"{S}/ext")
sys.path.insert(0, P)
import mayaz_resident as R
items = [json.loads(l) for l in open(f"{P}/golden/items.jsonl")]
def err(r):
    return max(float(np.abs(r.logits(it) - np.array(it["logits"])).max()) for it in items)
for eng in engines:
    print(f"===== engine {eng}")
    r = R.Resident(eng, idle=None)
    print("before preload: loaded", r.loaded, "rss", R._rss_mb())
    pre = r.preload(); print("preload", {k: (round(v, 1) if isinstance(v, float) else v) for k, v in pre.items() if k != "weights"})
    h = (r.model.m, r.model.ag)
    t = []
    for it in items:
        t0 = time.perf_counter(); r.logits(it); t.append((time.perf_counter() - t0) * 1e3)
    print(f"warm calls over 22 items: median {np.median(t):.2f} ms; same handle {h == (r.model.m, r.model.ag)}; loads {r.counts['loads']}; max|dlogit| {err(r):.2e}")
    rss = R._rss_mb(); r.unload(); print(f"unload: loaded {r.loaded}; rss {rss:.0f} -> {R._rss_mb():.0f} MB; unloads {r.counts['unloads']}")
    t0 = time.perf_counter(); e = err(r); print(f"call after unload: reload, loads {r.counts['loads']}, max|dlogit| {e:.2e} ({(time.perf_counter()-t0)*1e3:.0f} ms incl. reload + 22 items)")
    r.close()
    # idle eviction
    r = R.Resident(eng, idle=0.4); r.preload(); time.sleep(1.2)
    print(f"idle 0.4 s, slept 1.2 s: loaded {r.loaded}, evictions {r.counts['evictions']}")
    print(f"call after eviction: max|dlogit| {err(r):.2e}, loads {r.counts['loads']}")
    # busy is not idle: calls every 0.1 s for 1.5 s keep it loaded
    for _ in range(15): r.logits(items[0]); time.sleep(0.1)
    print(f"calls every 0.1 s for 1.5 s with idle 0.4: evictions still {r.counts['evictions']}, loaded {r.loaded}")
    # concurrency: 4 callers + an unloader on one handle
    tol = R.mz.route(R.mz.platform_dir(), eng).tol   # the engine's golden tolerance, from its route
    serial = {it["id"]: r.logits(it) for it in items[:5]}
    bad = []; dev = [0.0]; stop = threading.Event()
    def caller():
        for _ in range(15):
            for it in items[:5]:
                z = r.logits(it)
                dev[0] = max(dev[0], float(np.abs(z - serial[it["id"]]).max()))
                if np.abs(z - np.array(it["logits"])).max() > tol: bad.append(it["id"])
    def unloader():
        while not stop.is_set(): r.unload(); time.sleep(0.01)
    th = [threading.Thread(target=caller) for _ in range(4)]; u = threading.Thread(target=unloader)
    u.start(); [x.start() for x in th]; [x.join() for x in th]; stop.set(); u.join()
    print(f"4 callers x 75 calls while unloading every 10 ms: beyond tol {tol:g}: {len(bad)}, max |z - serial| {dev[0]:.1e}, loads {r.counts['loads']}, unloads {r.counts['unloads']}")
    r.close()
    # keep: no eviction
    r = R.Resident(eng, idle=None); r.preload(); time.sleep(0.6); print(f"keep (idle None), 0.6 s later: loaded {r.loaded}"); r.close()
# stale weights: a copy in MAYAZ_WEIGHTS; touch -> reload; changed content -> reload with new logits
w = f"{S}/ext/res.f32"; shutil.copy(f"{P}/golden/weights.f32", w); os.environ["MAYAZ_WEIGHTS"] = w
r = R.Resident("cpu", idle=None); z0 = r.logits(items[0]); h0 = r.model.m
os.utime(w, None); time.sleep(0.01); z1 = r.logits(items[0])
print(f"touched weights: stale_reloads {r.counts['stale_reloads']}, loads {r.counts['loads']}, same logits {np.array_equal(z0, z1)}")
a = np.fromfile(w, np.float32); a[-65536:] *= 2; a.tofile(w)    # rewritten: the bilinear block scaled
z2 = r.logits(items[0])
print(f"changed weights: stale_reloads {r.counts['stale_reloads']}, logits changed {not np.allclose(z0, z2)}")
shutil.copy(f"{P}/golden/weights.f32", f"{S}/ext/MayaZ.weights"); os.environ["MAYAZ_WEIGHTS"] = f"{S}/ext/MayaZ.weights"; z3 = r.logits(items[0])
print(f"MAYAZ_WEIGHTS moved to identical bytes elsewhere: stale_reloads {r.counts['stale_reloads']}, logits back {np.allclose(z0, z3)}")
r.close()
# shared registry: one handle per engine+weights
a1, a2, b = R.get("cpu"), R.get("cpu"), R.get("gpu") if "gpu" in engines else None
print("get('cpu') reused:", a1 is a2, "| cpu vs gpu distinct:", b is not a1)
del os.environ['MAYAZ_WEIGHTS']; shutil.rmtree(S)

# ---- preload cost, cold and warm page cache; reload leak check
import mayaz_paths
def drop(path):
    fd = os.open(path, os.O_RDONLY); os.fsync(fd) if False else None
    os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED); os.close(fd)
def incore(path):   # pages of the file in the page cache, via mincore through mmap
    import mmap, ctypes
    fd = os.open(path, os.O_RDONLY); n = os.fstat(fd).st_size; mm = mmap.mmap(fd, n, access=mmap.ACCESS_COPY)
    libc = ctypes.CDLL(None); pg = os.sysconf("SC_PAGE_SIZE"); cnt = (n + pg - 1) // pg
    vec = (ctypes.c_ubyte * cnt)(); b = ctypes.c_char.from_buffer(mm)
    libc.mincore(ctypes.c_void_p(ctypes.addressof(b)), ctypes.c_size_t(n), vec)
    r = sum(v & 1 for v in vec) / cnt; del b; mm.close(); os.close(fd); return r
w = str(mayaz_paths.weights_file())
page_cache = hasattr(os, "posix_fadvise")     # Linux: drop the file from the page cache for the cold run
if not page_cache:
    print("(no posix_fadvise here: preload cost measured with whatever the page cache holds)")
for eng in engines:
    for cache in (("cold", "warm", "warm") if page_cache else ("any", "any")):
        if cache == "cold": drop(w)
        frac = incore(w) if page_cache else float("nan")
        r = R.Resident(eng, idle=None); pre = r.preload(); r.close()
        print(f"{eng:5} {cache} page cache ({frac:.0%} resident): open {pre['open_ms']:.1f} ms, first decision(s) {pre['first_call_ms']:.1f} ms")
rss = []
r = R.Resident("cpu", idle=None)
for i in range(60):
    r.preload(); r.unload()
    if i in (9, 59): rss.append(R._rss_mb())
print(f"cpu 60 load/unload cycles: RSS after 10 {rss[0]:.0f} MB, after 60 {rss[1]:.0f} MB")
if "gpu" in engines:
    r = R.Resident("gpu", idle=None); rss = []
    for i in range(60):
        r.preload(); r.unload()
        if i in (9, 59): rss.append(R._rss_mb())
    print(f"gpu 60 load/unload cycles: RSS after 10 {rss[0]:.0f} MB, after 60 {rss[1]:.0f} MB")
