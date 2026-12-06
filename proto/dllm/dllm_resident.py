"""Resident dllm: load an engine's 2.4 GB of weights once and reuse them across completions; a local worker
(`bin/dllm serve`) holds one behind a Unix socket so separate `bin/dllm complete` calls share it.

The same pattern as proto/mayaz_resident.py (Resident with lazy load, idle eviction, stale-weights reload; serve;
connect -> Client that is refused unless the worker serves the same engine, platform folder and weights), over
dllm_engine instead of mayaz_ctypes, plus streaming: a completion's per-step events come back as lines before its
result, so `complete --watch` works through the worker too.

    r = Resident("cpu");  r.complete(req, on_step) -> result;  r.stats();  r.unload();  r.close()
    serve("cpu")           run the worker (foreground)
    c = connect("cpu")     a Client, or None when no matching worker is running
    c.complete(req, on_step), c.stats(), c.preload(), c.unload(), c.shutdown(), c.close()

A request: {"prompt_ids": [...], "max_new": 128, "steps": 128, "block": 64, "temperature": 0.0, "seed": 0,
"stop": true, "watch": false}. The result: {"gen_ids", "steps", "seconds", "path" ("generate" when the engine ran
the whole sampler in one call, "loop" when this side ran the README's loop over denoise), "engine", "tier",
"label"}. Idle: DLLM_IDLE seconds (default 600; keep/0 = never unload).
"""
from __future__ import annotations

import json
import os
import socket
import threading
import time
from pathlib import Path

import dllm_engine
import dllm_paths

DEFAULT_IDLE = 600.0


def idle_setting(idle="env"):
    if idle == "env":
        v = os.environ.get("DLLM_IDLE", "").strip().lower()
        if not v:
            return DEFAULT_IDLE
        idle = None if v in ("keep", "never", "0", "none") else float(v)
    if idle is not None and float(idle) <= 0:
        return None
    return None if idle is None else float(idle)


def _weights_key(weights=None):
    p = dllm_paths.weights_file(weights)
    st = p.stat()
    return (str(p), st.st_size, st.st_mtime_ns, st.st_ctime_ns, st.st_ino)


def _rss_mb():
    try:
        for line in open("/proc/self/status"):
            if line.startswith("VmRSS:"):
                return int(line.split()[1]) / 1024
    except OSError:
        pass
    return None


def run(engine, req: dict, on_step=None) -> dict:
    """One completion on an open engine: the engine's own generate when it has one and nothing needs the steps,
    else the shared loop over denoise (which can report each step and stop after the answer's block)."""
    prompt = [int(t) for t in req["prompt_ids"]]
    max_new, steps, block = int(req.get("max_new", 128)), int(req.get("steps", 128)), int(req.get("block", 64))
    temp, seed, stop = float(req.get("temperature", 0.0)), int(req.get("seed", 0)), bool(req.get("stop", True))
    err = dllm_engine.check_shape(max_new, steps, block)
    if err:
        raise ValueError(err)
    t0 = time.perf_counter()
    gen = None
    if temp > 0 or not (req.get("watch") and on_step):
        gen = engine.generate(prompt, max_new, steps, block, temp, seed)
    if gen is not None:
        gen, n, path = list(gen), steps, "generate"
        if stop:   # the whole canvas came back: the answer is the blocks up to the first stop token
            for i, t in enumerate(gen):
                if t in dllm_engine.STOP_IDS:
                    nb = i // block + 1
                    gen, n = gen[:nb * block], nb * (steps // (max_new // block))
                    break
    else:
        if temp > 0:
            raise ValueError(f"temperature > 0 needs an engine with its own sampler; {engine.label} has none")
        gen, n = dllm_engine.diffuse(engine.denoise, prompt, max_new, steps, block,
                                     on_step=on_step if req.get("watch") else None, stop=stop)
        path = "loop"
    dt = time.perf_counter() - t0
    return {"gen_ids": gen, "steps": n, "seconds": dt, "path": path, "engine": engine.engine,
            "tier": engine.tier, "label": engine.label}


class Resident:
    def __init__(self, engine="cpu", weights=None, idle="env"):
        self.engine_name, self.weights_arg = engine, weights
        self.idle = idle_setting(idle)
        self.lock = threading.RLock()
        self.engine = None
        self.key = None
        self.last_used = 0.0
        self.counts = {"loads": 0, "unloads": 0, "evictions": 0, "stale_reloads": 0, "calls": 0}
        self.last_preload = None
        self._closed = False
        self._stop = threading.Event()
        self._watch = None

    def preload(self) -> dict:
        with self.lock:
            self._ensure()
            return dict(self.last_preload)

    def _ensure(self):
        if self._closed:
            raise ValueError("this Resident is closed")
        key = _weights_key(self.weights_arg)
        if self.engine is not None and key != self.key:     # the weights moved or changed: never reuse
            self._release()
            self.counts["stale_reloads"] += 1
        if self.engine is None:
            rss0, t0 = _rss_mb(), time.perf_counter()
            self.engine = dllm_engine.open_engine(self.engine_name, key[0])
            self.key = key
            self.counts["loads"] += 1
            self.last_preload = {"open_ms": (time.perf_counter() - t0) * 1e3, "weights": key[0],
                                 "rss_mb_before": rss0, "rss_mb_after": _rss_mb()}
            self._start_watch()
        self.last_used = time.monotonic()
        return self.engine

    def _release(self):
        if self.engine is not None:
            self.engine.close()
            self.engine = None
            self.counts["unloads"] += 1

    def unload(self) -> bool:
        with self.lock:
            was = self.engine is not None
            self._release()
            return was

    def close(self):
        self._stop.set()
        with self.lock:
            self._release()
            self._closed = True

    def _start_watch(self):
        if self.idle is None or (self._watch and self._watch.is_alive()):
            return
        self._watch = threading.Thread(target=self._watcher, name="dllm-idle", daemon=True)
        self._watch.start()

    def _watcher(self):
        tick = min(max(self.idle / 4, 0.05), 5.0)
        while not self._stop.wait(tick):
            if self.engine is None:
                continue
            if self.lock.acquire(blocking=False):     # busy means in use: not idle
                try:
                    if self.engine is not None and time.monotonic() - self.last_used >= self.idle:
                        self._release()
                        self.counts["evictions"] += 1
                finally:
                    self.lock.release()

    def complete(self, req: dict, on_step=None) -> dict:
        with self.lock:
            e = self._ensure()
            try:
                return run(e, req, on_step)
            finally:
                self.counts["calls"] += 1
                self.last_used = time.monotonic()

    def stats(self) -> dict:
        with self.lock:
            e = self.engine
            return {"engine": self.engine_name, "loaded": e is not None, "tier": e.tier if e else None,
                    "label": e.label if e else None, "weights": self.key[0] if self.key else None,
                    "idle_s": self.idle, "preload": self.last_preload, "rss_mb": _rss_mb(), **self.counts}


# ---- the persistent local worker (bin/dllm serve) and its client

def socket_path(engine="cpu") -> Path:
    if os.environ.get("DLLM_WORKER"):
        return Path(os.environ["DLLM_WORKER"])
    base = Path(os.environ.get("XDG_RUNTIME_DIR") or f"/tmp/dllm-ilk-{os.getuid()}")
    return base / "dllm-ilk" / f"{engine}.sock"


def identity(engine) -> dict:
    """what a client and the worker must agree on: engine, platform folder, weights"""
    return {"engine": engine, "bin": os.environ.get("DLLM_BIN", "") if engine != "oracle" else "",
            "weights": list(_weights_key(None))}


class Client:
    def __init__(self, path, engine):
        self.path, self.engine = Path(path), engine
        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.sock.connect(str(self.path))
        self.f = self.sock.makefile("rwb")
        hello = self._req({"op": "hello", "identity": identity(engine)})
        if not hello.get("ok"):
            self.close()
            raise RuntimeError(hello.get("error", "the worker refused"))

    def _req(self, msg, on_event=None):
        self.f.write(json.dumps(msg).encode() + b"\n")
        self.f.flush()
        while True:
            line = self.f.readline()
            if not line:
                raise ConnectionError(f"the worker at {self.path} closed the connection")
            r = json.loads(line)
            if "event" in r:
                if on_event:
                    on_event(r["event"])
                continue
            return r

    def _ok(self, msg, on_event=None):
        r = self._req(msg, on_event)
        if not r.get("ok"):
            raise RuntimeError(r.get("error"))
        return r.get("result")

    def complete(self, req, on_step=None):
        ev = (lambda e: on_step(e["step"], e["block"], e["canvas"], e["committed"])) if on_step else None
        return self._ok({"op": "complete", "req": {**req, "watch": bool(req.get("watch") and on_step)}}, ev)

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
    """A Client for a running worker serving this engine, platform folder and weights; else None."""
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
        raise ValueError(f"socket path too long for AF_UNIX ({len(str(p))} bytes): {p}; set DLLM_WORKER to a shorter one")
    p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if p.exists():
        if connect(engine, p) is not None:
            raise RuntimeError(f"a worker already serves {p}")
        p.unlink()
    if preload:
        log(f"preload: {json.dumps(r.preload())}")

    class H(socketserver.StreamRequestHandler):
        def send(self, obj):
            self.wfile.write(json.dumps(obj, allow_nan=False).encode() + b"\n")
            self.wfile.flush()

        def handle(self):
            for line in self.rfile:
                try:
                    msg = json.loads(line)
                    op = msg.get("op")
                    if op == "hello":
                        want = msg.get("identity")
                        mine = {**me, "weights": list(_weights_key(None))}
                        res = {"ok": want == mine, "result": mine,
                               "error": None if want == mine else f"the worker serves {mine}, not {want}"}
                    elif op == "complete":
                        step = lambda s, b, canvas, committed: self.send(  # noqa: E731
                            {"event": {"step": s, "block": b, "canvas": canvas, "committed": committed}})
                        res = {"ok": True, "result": r.complete(msg["req"], step)}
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
                except (BrokenPipeError, ConnectionResetError):
                    return
                except Exception as e:            # the request failed; the worker stays up
                    res = {"ok": False, "error": f"{type(e).__name__}: {e}"}
                self.send(res)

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
