"""Resident MayaZ-17M: preload a Model once, reuse it across calls, unload it explicitly or after an idle timeout.

    r = resident.get(engine="auto")        # this process's shared handle for (engine, weights); lazy
    r.preload()                            # open + device upload + one warm decision -> timings (ms)
    r.decide(qtype, state, question, options)  /  r.logits(item)  /  r.logits_raw(...)
    r.unload()                             # release now; the next call reloads
    r.stats()                              # loads, unloads, calls, handle, weights, last preload cost

What a loaded handle holds (released by unload, rebuilt by the next call or preload):
  cpu   mayaz_open: the packed f32 weights (panels, pre-scaled q, broadcast biases, rope tables, ~71 MB) and the
        decision arena. Nothing else is cached between calls.
  gpu   + the GPU handle (agx/vulkan/metal): the weights copied into GPU-visible memory and a GPU arena. The device,
        queue and compute pipelines are process-wide in the tier's runtime and are compiled on first use, so
        preload runs one decision; they stay with the process after unload (they hold no weights).
  auto  the cpu and gpu state above (decide_auto picks by length).
  npu   + the NPU handle (ane): fp16 weights written for Core ML and the compiled multifunction model.
Separate from all of this, the OS page cache may keep weights.f32's bytes after unload: a reload then skips the
disk but still repacks and re-uploads.

Idle timeout: idle=SECONDS (default $MAYAZ_IDLE, else 600). idle=None, 0 or MAYAZ_IDLE=keep keeps the model until
unload()/close() or exit. Calls on one handle are serialized by its lock; unload and eviction take the same lock, so
they never run inside a call. Before each call the weights are resolved again (mayaz_paths); a different file, or
the same path with a different size, mtime, ctime or inode (rewritten or replaced), reloads instead of reusing stale
state. (Bytes poked in place through a shared mmap, which need not touch mtime, are not detected: replace the file.) Different engines are
different handles.

A persistent local worker (bin/mayaz serve) holds one Resident behind a Unix socket so separate CLI invocations
reach the same loaded model; connect() returns a client for it, or None.
"""
from __future__ import annotations

import atexit
import json
import os
import socket
import threading
import time
from pathlib import Path

import mayaz_ctypes as mz
import mayaz_paths

DEFAULT_IDLE = 600.0


def idle_setting(idle="env"):
    """seconds, or None for keep-until-closed. 'env' reads MAYAZ_IDLE (keep/never/0 = keep)."""
    if idle == "env":
        v = os.environ.get("MAYAZ_IDLE", "").strip().lower()
        if not v:
            return DEFAULT_IDLE
        idle = None if v in ("keep", "never", "0", "none") else float(v)
    if idle is not None and float(idle) <= 0:
        return None
    return None if idle is None else float(idle)


def _weights_key(weights):
    p, how = mayaz_paths.weights_source(weights)
    st = p.stat()
    return (str(p), st.st_size, st.st_mtime_ns, st.st_ctime_ns, st.st_ino), how


def _rss_mb():
    try:
        for line in open("/proc/self/status"):
            if line.startswith("VmRSS:"):
                return int(line.split()[1]) / 1024
    except OSError:
        pass
    try:                                    # macOS: no /proc
        import subprocess
        out = subprocess.run(["ps", "-o", "rss=", "-p", str(os.getpid())], capture_output=True, text=True).stdout
        return int(out.split()[0]) / 1024
    except (OSError, ValueError, IndexError):
        return None


class Resident:
    def __init__(self, engine="cpu", weights=None, lib=None, symbol=None, idle="env", warm=True):
        self.engine, self.weights_arg, self.lib, self.symbol, self.warm = engine, weights, lib, symbol, warm
        self.idle = idle_setting(idle)
        self.lock = threading.RLock()
        self.model = None
        self.key = None
        self.last_used = 0.0
        self.counts = {"loads": 0, "unloads": 0, "evictions": 0, "stale_reloads": 0, "calls": 0}
        self.last_preload = None
        self._closed = False
        self._stop = threading.Event()
        self._watch = None

    # ---- lifetime
    def preload(self) -> dict:
        """Load now (if not loaded) and return the one-time cost: open (CPU pack + device upload/compile) and the
        first decision (lazy pipeline compiles), in ms."""
        with self.lock:
            self._ensure()
            return dict(self.last_preload)

    def _load(self, key):
        rss0 = _rss_mb()
        t0 = time.perf_counter()
        m = mz.Model(self.lib, key[0], symbol=self.symbol, engine=self.engine)
        t1 = time.perf_counter()
        warm_ms = None
        if self.warm:
            items = _warm_items(self.engine)
            for item in items:          # auto: a short and a long row, so both of its paths are compiled
                m.logits(item)
            warm_ms = (time.perf_counter() - t1) * 1e3 if items else None
        self.model, self.key = m, key
        self.counts["loads"] += 1
        self.last_preload = {"open_ms": (t1 - t0) * 1e3, "first_call_ms": warm_ms, "weights": key[0],
                             "rss_mb_before": rss0, "rss_mb_after": _rss_mb()}
        self._start_watch()

    def _ensure(self):
        if self._closed:
            raise ValueError("this Resident is closed")
        key, _ = _weights_key(self.weights_arg)
        if self.model is not None and key != self.key:      # the weights moved or changed: never reuse
            self._release()
            self.counts["stale_reloads"] += 1
        if self.model is None:
            self._load(key)
        self.last_used = time.monotonic()
        return self.model

    def _release(self):
        if self.model is not None:
            self.model.close()
            self.model = None
            self.counts["unloads"] += 1

    def unload(self) -> bool:
        """Release the model now (waits for an active call). True if something was loaded."""
        with self.lock:
            was = self.model is not None
            self._release()
            return was

    def close(self):
        self._stop.set()
        with self.lock:
            self._release()
            self._closed = True

    @property
    def loaded(self) -> bool:
        return self.model is not None

    def _start_watch(self):
        if self.idle is None or (self._watch and self._watch.is_alive()):
            return
        self._watch = threading.Thread(target=self._watcher, name="mayaz-idle", daemon=True)
        self._watch.start()

    def _watcher(self):
        tick = min(max(self.idle / 4, 0.05), 5.0)
        while not self._stop.wait(tick):
            if self.model is None:
                continue
            if self.lock.acquire(blocking=False):     # busy means in use: not idle
                try:
                    if self.model is not None and time.monotonic() - self.last_used >= self.idle:
                        self._release()
                        self.counts["evictions"] += 1
                finally:
                    self.lock.release()

    # ---- calls: serialized per handle
    def _call(self, name, *a):
        with self.lock:
            m = self._ensure()
            try:
                return getattr(m, name)(*a)
            finally:
                self.counts["calls"] += 1
                self.last_used = time.monotonic()

    def logits_raw(self, *a):
        return self._call("logits_raw", *a)

    def logits(self, item):
        return self._call("logits", item)

    def decide(self, qtype, state, question, options):
        return self._call("decide", qtype, state, question, options)

    def stats(self) -> dict:
        with self.lock:
            m = self.model
            return {"engine": self.engine, "loaded": m is not None, "handle": m.m if m else None,
                    "device_handle": m.ag if m else None, "tier": m.tier if m else None,
                    "weights": self.key[0] if self.key else None, "idle_s": self.idle,
                    "preload": self.last_preload, "rss_mb": _rss_mb(), **self.counts}


_WARM = []


def _warm_items(engine):
    """golden items for the warm-up decision: the first, and for auto also the longest (none when the checkout's
    golden set isn't here)"""
    if not _WARM:
        p = mayaz_paths.GOLDEN / "items.jsonl"
        _WARM.append([json.loads(l) for l in p.read_text().splitlines()] if p.exists() else [])
    items = _WARM[0]
    if not items:
        return []
    return [items[0], max(items, key=lambda it: it["n"])] if engine == "auto" else [items[0]]


_SHARED: dict = {}
_SHARED_LOCK = threading.Lock()


def get(engine="cpu", weights=None, idle="env", symbol=None) -> Resident:
    """This process's shared Resident for (engine, symbol, weights path as resolved now). Lazy: nothing loads
    until preload() or the first call."""
    key = (engine, symbol, str(mayaz_paths.weights_file(weights)))
    with _SHARED_LOCK:
        r = _SHARED.get(key)
        if r is None or r._closed:
            r = _SHARED[key] = Resident(engine, weights, symbol=symbol, idle=idle)
        return r


@atexit.register
def _close_all():
    for r in list(_SHARED.values()):
        r.close()


# ---- the persistent local worker (bin/mayaz serve) and its client

def socket_path(engine="auto") -> Path:
    if os.environ.get("MAYAZ_WORKER"):
        return Path(os.environ["MAYAZ_WORKER"])
    base = Path(os.environ.get("XDG_RUNTIME_DIR") or f"/tmp/mayaz-ilk-{os.getuid()}")
    return base / "mayaz-ilk" / f"{engine}.sock"


def identity(engine) -> dict:
    """what a client and the worker must agree on before a decision is served: engine, platform folder, the engine's
    route there (tier and library, from the folder's manifest through mayaz_ctypes.route), weights"""
    key, _ = _weights_key(None)
    r = mz.route(mz.platform_dir(), engine)
    return {"engine": engine, "bin": os.environ.get("MAYAZ_BIN", ""), "tier": r.tier, "lib": str(r.lib),
            "weights": list(key)}


class Client:
    """The worker's Resident, over its socket: decide(), stats(), unload(), shutdown(). One request per line."""

    def __init__(self, path, engine):
        self.path, self.engine = Path(path), engine
        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.sock.connect(str(self.path))
        self.f = self.sock.makefile("rwb")
        hello = self._req({"op": "hello", "identity": identity(engine)})
        if not hello.get("ok"):
            self.close()
            raise RuntimeError(hello.get("error", "the worker refused"))
        self.tier = hello["result"]["tier"]     # where the worker runs this engine, as its route names it

    def _req(self, msg):
        self.f.write(json.dumps(msg).encode() + b"\n")
        self.f.flush()
        line = self.f.readline()
        if not line:
            raise ConnectionError(f"the worker at {self.path} closed the connection")
        return json.loads(line)

    def _ok(self, msg):
        r = self._req(msg)
        if not r.get("ok"):
            raise RuntimeError(r.get("error"))
        return r.get("result")

    def decide(self, qtype, state, question, options):
        return self._ok({"op": "decide", "args": [qtype, state, question, [list(o) for o in options]]})

    def stats(self):
        return self._ok({"op": "stats"})

    def preload(self):
        return self._ok({"op": "preload"})

    def unload(self):
        return self._ok({"op": "unload"})

    def shutdown(self):
        return self._ok({"op": "shutdown"})

    def close(self):
        try:
            self.f.close()
            self.sock.close()
        except OSError:
            pass


def connect(engine, path=None):
    """A Client for a running worker that serves this engine, platform folder and weights; else None (and the
    caller opens its own Model). A worker serving something else is refused, never reused."""
    p = Path(path) if path else socket_path(engine)
    if not p.exists():
        return None
    try:
        return Client(p, engine)
    except (OSError, RuntimeError, ConnectionError, ValueError):
        return None


def serve(engine, path=None, idle="env", preload=True, log=print):
    """Run the worker until shutdown (or SIGTERM): one Resident, a thread per connection, calls serialized."""
    import socketserver
    r = Resident(engine, idle=idle)
    me = identity(engine)
    p = Path(path) if path else socket_path(engine)
    if len(os.fsencode(str(p))) > 100:
        raise ValueError(f"socket path too long for AF_UNIX ({len(str(p))} bytes): {p}; set MAYAZ_WORKER to a shorter one")
    p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if p.exists():
        if connect(engine, p) is not None:
            raise RuntimeError(f"a worker already serves {p}")
        p.unlink()
    if preload:
        log(f"preload: {json.dumps(r.preload())}")

    class H(socketserver.StreamRequestHandler):
        def handle(self):
            for line in self.rfile:
                try:
                    msg = json.loads(line)
                    op = msg.get("op")
                    if op == "hello":
                        want = msg.get("identity")
                        mine = {**me, "weights": list(_weights_key(None)[0])}
                        res = {"ok": want == mine, "result": mine,
                               "error": None if want == mine else f"the worker serves {mine}, not {want}"}
                    elif op == "decide":
                        q, s, question, opts = msg["args"]
                        res = {"ok": True, "result": r.decide(q, s, question, [tuple(o) for o in opts])}
                    elif op == "stats":
                        res = {"ok": True, "result": r.stats()}
                    elif op == "preload":
                        res = {"ok": True, "result": r.preload()}
                    elif op == "unload":
                        res = {"ok": True, "result": r.unload()}
                    elif op == "shutdown":
                        res = {"ok": True, "result": True}
                        threading.Thread(target=srv.shutdown, daemon=True).start()
                    else:
                        res = {"ok": False, "error": f"unknown op {op!r}"}
                except Exception as e:            # the request failed; the worker stays up
                    res = {"ok": False, "error": f"{type(e).__name__}: {e}"}
                self.wfile.write(json.dumps(res, allow_nan=False).encode() + b"\n")
                self.wfile.flush()

    class S(socketserver.ThreadingMixIn, socketserver.UnixStreamServer):
        daemon_threads = True

    old = os.umask(0o177)
    try:
        srv = S(str(p), H)
    finally:
        os.umask(old)
    import signal
    for sig in (signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, lambda *_: threading.Thread(target=srv.shutdown, daemon=True).start())
    log(f"serving {engine} on {p} (idle {'keep' if r.idle is None else f'{r.idle:g} s'})")
    try:
        srv.serve_forever()
    finally:
        srv.server_close()
        p.unlink(missing_ok=True)
        r.close()
