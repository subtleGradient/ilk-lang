"""Boundary for the interlinear MayaZ-17M primitive: the pre-built libraries in mayaz.ilk/bin/<platform>/, one per
engine as the folder's manifest routes them (the routing resolver below is the only code here that reads it). The
platform folder is $MAYAZ_BIN when the runner (mayaz.ilk/bin/mayaz) started this process, otherwise the runner is
asked which folder fits this machine.

    m = Model()                                      # the cpu engine's library and the weights (mayaz_paths: explicit
                                                     # path, $MAYAZ_WEIGHTS, $MAYAZ_DATA/weights.f32, golden/weights.f32, ...)
    m = Model(engine="gpu")                          # any engine the folder routes; m.route says where it runs
    m.decide("choice", state, question, [(key, desc), ...])   -> {"choice", "probabilities", "confidence"}
    m.logits(item)                                   # a golden item (rendered ids) -> logits

Text goes through the upstream MayaZ renderer (refs/mayaz-src, tokenizers 0.23) exactly as the reference server
does; the primitive itself takes token ids. Lists above 64 options use the upstream tournament, with this
primitive as its score function. Temperatures come from temperatures.json.
"""
from __future__ import annotations

import ctypes
import json
import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import mayaz_paths  # noqa: E402  the one search order for the weights and the model directory

MODEL_DIR = mayaz_paths.model_dir()
SO = ".dylib" if sys.platform == "darwin" else ".so"
I32P = ctypes.POINTER(ctypes.c_int32)
UPSTREAM = HERE / "refs" / "mayaz-src" / "src"


def model_file(name):
    """The model directory's tokenizer.json and temperatures.json ($MAYAZ_MODEL_DIR, then the shared models folder),
    or the vendored, byte-identical copies when the model directory isn't on this machine (refs/mayaz-src ships both)."""
    return mayaz_paths.model_file(name)


# ---- ROUTING RESOLVER: the only code in this file that reads a platform folder's manifest or names an engine's
# library, driver or handle calls. platform.toml is TOML (tomllib); a folder published before it has a PLATFORM file
# of key=value lines, read under the rules it was published with.
@dataclass(frozen=True)
class Route:
    engine: str
    tier: str
    lib: Path
    driver: str
    handle: str = ""                  # the handle kind the driver takes after the model ("" for none)
    open: str = ""
    close: str = ""
    poison: str = ""
    selftest: str = "cpu"             # the engine whose self-test admits this one
    tol: float = 1e-4


def toml_loads(text: str) -> dict:
    """TOML: tomllib where Python has it (3.11+), else a reader of the subset `ilk build` writes ([table] headers,
    then `key = value` lines with a JSON-compatible string, array of strings or number)."""
    try:
        import tomllib
        return tomllib.loads(text)
    except ImportError:
        pass
    out = cur = {}
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("["):
            cur = out
            for part in s[1:s.rindex("]")].split("."):
                cur = cur.setdefault(json.loads(part) if part.startswith('"') else part.strip(), {})
            continue
        k, v = (x.strip() for x in s.split(" = ", 1))
        cur[json.loads(k) if k.startswith('"') else k] = json.loads(v) if v[:1] in '"[' else float(v)
    return out


def manifest(d: Path) -> dict:
    """A platform folder's manifest: platform.toml, else its legacy PLATFORM translated, else a refusal."""
    if (d / "platform.toml").is_file():
        return toml_loads((d / "platform.toml").read_text())
    if not (d / "PLATFORM").is_file():
        raise RuntimeError(f"{d}: no platform.toml (not a published platform folder)")
    kv = dict(l.split("=", 1) for l in (d / "PLATFORM").read_text().splitlines() if "=" in l and not l.startswith("#"))
    so = ".dylib" if kv.get("os") == "darwin" else ".so"
    bind = dict(x.split("=", 1) for x in kv.get("binding", "").split())
    devs = kv.get("devices", "").split()
    eng = {"cpu": {"tier": bind.get("decide", (kv.get("host", "").split() or ["c99"])[0]), "lib": f"libmayaz{so}",
                   "driver": "ilk_decide"}}
    for col, t in bind.items():        # the rules those folders were published under: auto rides the gpu handle
        if col.startswith("decide_") and t in devs:
            e = col[len("decide_"):]
            k = "npu" if e == "npu" else "gpu"
            eng[e] = {"tier": t, "lib": f"libmayaz_{t}{so}", "driver": f"ilk_{col}", "handle": k, "selftest": k,
                      "tol": 5e-2 if k == "npu" else 1e-4, **{x: f"mayaz_{k}_{x}" for x in ("open", "close", "poison")}}
    return {"id": d.name, "legacy": True, "unit": kv.get("unit"), "binding": kv.get("binding"),
            "host": {"os": kv.get("os"), "arch": kv.get("arch")}, "engine": eng}


def route(d: Path, engine: str) -> Route:
    """The route of one engine in a platform folder, or a refusal that names the engine and the folder."""
    eng = manifest(d).get("engine", {})
    if engine not in eng:
        raise ValueError(f"{d.name}: no engine {engine!r} (it routes: {', '.join(eng) or 'none'})")
    r = eng[engine]
    return Route(engine, r["tier"], d / r["lib"], r["driver"], r.get("handle", ""), r.get("open", ""),
                 r.get("close", ""), r.get("poison", ""), r.get("selftest", "cpu"), float(r.get("tol", 1e-4)))


def engines(d: Path) -> list:
    """The engines a platform folder routes, in its manifest's order."""
    return list(manifest(d).get("engine", {}))


def defined_in(lib: ctypes.CDLL, sym: str):
    """The file that defines `sym` as `lib` resolves it (dladdr), or None: a symbol a library merely reaches
    through the library it links is not that library's."""
    class Info(ctypes.Structure):
        _fields_ = [("fname", ctypes.c_char_p), ("fbase", ctypes.c_void_p), ("sname", ctypes.c_char_p),
                    ("saddr", ctypes.c_void_p)]
    try:
        addr = ctypes.cast(getattr(lib, sym), ctypes.c_void_p)
    except AttributeError:
        return None
    dladdr = ctypes.CDLL(None).dladdr
    dladdr.argtypes = [ctypes.c_void_p, ctypes.POINTER(Info)]
    info = Info()
    return Path(info.fname.decode()).resolve() if dladdr(addr, ctypes.byref(info)) and info.fname else None


def load(r: Route) -> ctypes.CDLL:
    """The route's library, refusing unless its driver and handle calls are defined in it."""
    if not r.lib.is_file():
        raise RuntimeError(f"{r.lib.parent.name}: engine {r.engine}: its library {r.lib.name} is missing")
    lib = ctypes.CDLL(str(r.lib))
    for sym in [r.driver] + [s for s in (r.open, r.close, r.poison) if s]:
        if defined_in(lib, sym) != r.lib.resolve():
            raise RuntimeError(f"{r.lib.parent.name}: engine {r.engine}: {sym} is not defined in {r.lib.name}")
    return lib


def explicit(lib, symbol: str, handle: dict | None) -> Route:
    """A route chosen by hand (the checker, on a scratch build): a driver symbol, and its handle calls if it takes
    one ({"kind", "open", "close", "poison"}), as ilk derives them from the spec."""
    h = handle or {}
    return Route("(explicit)", symbol.split("__")[1] if "__" in symbol else "", Path(getattr(lib, "_name", "") or ""),
                 symbol, h.get("kind", ""), h.get("open", ""), h.get("close", ""), h.get("poison", ""))
# ---- END ROUTING RESOLVER


def platform_dir() -> Path:
    """The pre-built platform folder: $MAYAZ_BIN, or the runner's pick for this machine."""
    d = os.environ.get("MAYAZ_BIN")
    if not d:
        runner = HERE / "mayaz.ilk" / "bin" / "mayaz"
        d = subprocess.run([str(runner), "which"], capture_output=True, text=True, check=True).stdout.strip()
    return Path(d)


def _softmax(z, temperature):
    z = z / temperature
    e = np.exp(z - z.max())
    return e / e.sum()


def _temperature_for(temps, qtype, k):
    """the calibrated temperature for this type and number of options (as mayaz.runtime.temperature_for, without
    importing onnxruntime)"""
    if k < 2:
        raise ValueError(f"need at least 2 options, got {k}")
    b = "2" if k == 2 else "3-5" if k <= 5 else "6-20" if k <= 20 else "21+"
    return float(temps["by_key"].get(f"{qtype}|{b}", temps["by_bucket"].get(b, temps["global"])))


def _i32(a, name="array"):
    """int32 view for the C boundary. Refuses non-integers and values outside int32 instead of wrapping or
    truncating them (opposing counsel F19)."""
    a = np.asarray(a)
    if a.dtype.kind not in "iu" or a.ndim != 1:
        raise TypeError(f"{name}: expected a 1-d integer array, got {a.dtype} with shape {a.shape}")
    if a.size and (int(a.min()) < -2**31 or int(a.max()) >= 2**31):
        raise ValueError(f"{name}: values outside int32")
    a = np.ascontiguousarray(a, np.int32)
    return a, a.ctypes.data_as(I32P)


class Model:
    def __init__(self, lib=None, weights=None, symbol=None, engine="cpu", handle=None, share=None, adapter=None,
                 _merged=None):
        """weights: the packed weights file; None takes mayaz_paths' search order (self.weights is the one used).
        engine: any engine the platform folder routes ("cpu", "gpu", "auto", "npu", ...), reached through its
        manifest; self.route says which tier, library and driver. Under the runner, an engine its self-tests did not
        admit here ($MAYAZ_ENGINES) is refused. symbol (with lib): a driver chosen by hand, such as one tier's cell
        (ilk_decide_npu__ane), with `handle` its handle calls if it takes one. share: another Model whose model and
        handle this one uses (refused unless the handle is the same kind).
        adapter: a mayaz-lora-v1 directory (adapters/lora.py). Its base sha256 must match `weights` (else
        AdapterMismatch); the merged weights exist only in memory, and decide() uses the adapter's temperature.
        Without an adapter the model is the unmodified base."""
        if _merged:                             # the adapter's in-memory blob: a /proc/self/fd path, not resolvable
            self.weights, self.weights_from = _merged, "adapter-merged"
        else:
            self.weights, self.weights_from = mayaz_paths.weights_source(weights)   # first: a bad path fails here
        self.adapter = None
        if adapter is not None:
            sys.path.insert(0, str(HERE / "adapters"))
            from lora import InMemoryFile, merged_blob
            base, base_from = self.weights, self.weights_from
            blob, self.adapter = merged_blob(Path(base), Path(adapter))
            mem = InMemoryFile(blob)
            del blob
            try:
                self.__init__(lib, None, symbol, engine, handle=handle, share=share, _merged=mem.path)
            finally:
                mem.close()                     # mayaz_open has read every byte; nothing stays on disk
            self.weights, self.weights_from = base, base_from   # the base the adapter was checked against
            self.adapter = json.loads((Path(adapter) / "adapter.json").read_text())
            return
        if symbol is None:
            admitted = os.environ.get("MAYAZ_ENGINES")
            if admitted is not None and "MAYAZ_BIN" in os.environ and engine not in admitted.split():
                raise ValueError(f"engine {engine!r} is not usable on this machine (usable: {admitted or 'none'})")
            self.route = route(platform_dir(), engine)
            lib = load(self.route)
        else:
            lib = lib if isinstance(lib, ctypes.CDLL) else ctypes.CDLL(str(lib))
            self.route = explicit(lib, symbol, handle)
        self.lib, self.tier, self.kind = lib, self.route.tier, self.route.handle or None
        self.lib.mayaz_open.restype = ctypes.c_void_p
        self.lib.mayaz_open.argtypes = [ctypes.c_char_p]
        self.lib.mayaz_close.argtypes = [ctypes.c_void_p]
        self.ag, self.owner, self.m = None, None, None
        if share is not None and (share.kind or "") != (self.kind or ""):
            raise ValueError(f"engine {self.route.engine} takes {'a ' + self.kind if self.kind else 'no'} handle; "
                             f"engine {share.route.engine}'s is {'a ' + share.kind if share.kind else 'none'}")
        if share is not None:
            self.weights, self.weights_from = share.weights, share.weights_from
        self.m = share.m if share is not None else self.lib.mayaz_open(str(self.weights).encode())
        if not self.m:
            raise RuntimeError(f"mayaz_open failed for {self.weights} ({self.weights_from}): not MayaZ-17M packed weights?")
        self.fn = getattr(self.lib, self.route.driver)
        self.fn.restype = ctypes.c_long
        if share is not None:
            self.ag, self.owner = share.ag, share
        elif self.kind:
            r = self.route
            getattr(self.lib, r.open).restype = ctypes.c_void_p
            getattr(self.lib, r.open).argtypes = [ctypes.c_void_p]
            getattr(self.lib, r.close).argtypes = [ctypes.c_void_p]
            getattr(self.lib, r.poison).argtypes = [ctypes.c_void_p]
            self.ag = getattr(self.lib, r.open)(self.m)
            if not self.ag:
                self.lib.mayaz_close(self.m)
                self.m = None
                raise RuntimeError(f"{r.open} failed ({r.tier} tier, {r.lib})")
        self.fn.argtypes = [ctypes.c_void_p] + ([ctypes.c_void_p] if self.kind else []) + \
            [I32P, I32P, I32P, I32P, I32P, ctypes.POINTER(ctypes.c_float), ctypes.c_long, ctypes.c_long, ctypes.c_long, ctypes.c_long]
        self.temps = json.loads(model_file("temperatures.json").read_text())
        self._enc = None

    def poison(self):
        """evidence hook: NaN in every arena this decision may use"""
        if not self.m:
            raise ValueError("this Model is closed")
        self.lib.mayaz_poison.argtypes = [ctypes.c_void_p]
        self.lib.mayaz_poison(self.m)
        if self.ag:
            getattr(self.lib, self.route.poison)(self.ag)

    def close(self):
        if self.owner is not None:            # a shared handle and model belong to the Model that opened them
            self.ag = self.m = self.owner = None
            return
        if self.ag:
            getattr(self.lib, self.route.close)(self.ag)
            self.ag = None
        if self.m:
            self.lib.mayaz_close(self.m)
            self.m = None

    def logits_raw(self, ids, pos, seg, q_start, q_end, opt_start, opt_end):
        """One decision on a rendered row. One call at a time per Model: the arena belongs to the handle."""
        if not self.m:
            raise ValueError("this Model is closed")
        names = ("ids", "positions", "segments", "opt_start", "opt_end")
        keep = [_i32(x, n) for x, n in zip((ids, pos, seg, opt_start, opt_end), names)]
        if not (len(keep[0][0]) == len(keep[1][0]) == len(keep[2][0])):     # opposing counsel F18
            raise ValueError("ids, positions and segments must have the same length")
        if len(keep[3][0]) != len(keep[4][0]):
            raise ValueError("opt_start and opt_end must have the same length")
        k = len(opt_start)
        z = np.zeros(k, np.float32)
        head = (self.m, self.ag) if self.kind else (self.m,)
        r = self.fn(*head, keep[0][1], keep[1][1], keep[2][1], keep[3][1], keep[4][1],
                    z.ctypes.data_as(ctypes.POINTER(ctypes.c_float)), len(ids), q_start, q_end, k)
        if r:
            raise ValueError(f"decide refused the row (code {r})")
        return z

    def logits(self, it):
        return self.logits_raw(it["input_ids"], it["position_ids"], it["segment_ids"], it["q_start"], it["q_end"],
                               it["opt_start"], it["opt_end"])

    # ---- text level
    def _encoder(self):
        if self._enc is None:
            if str(UPSTREAM) not in sys.path:
                sys.path.insert(0, str(UPSTREAM))
            from mayaz.model.render import TextEncoder, render_item  # noqa: F401
            from mayaz.text import option_text  # noqa: F401
            self._enc = TextEncoder(model_file("tokenizer.json"))
        return self._enc

    def decide(self, qtype, state, question, options):
        tok = self._encoder()                      # first: it puts the upstream renderer on the path (review D1)
        from mayaz.model.render import render_item
        from mayaz.model.tournament import tournament
        from mayaz.text import option_text
        item = {"type": qtype, "state": state, "question": question,
                "options": [{"key": k, "text": option_text(qtype, k, d)} for k, d in options]}
        by = {o["key"]: o for o in item["options"]}

        def score(sub):
            if len(sub) == 1:
                return np.ones(1)
            r = render_item({**item, "options": [by[k] for k in sub]}, tok)
            z = self.logits_raw(r.input_ids, r.position_ids, r.segment_ids, r.q_start, r.q_end, r.opt_start, r.opt_end)
            t = self.adapter["temperature"] if self.adapter else _temperature_for(self.temps, qtype, len(z))
            return _softmax(z.astype(np.float64), t)

        keys = list(by)
        p = tournament(keys, score, direct_max=64)
        i = int(np.argmax(p))
        return {"choice": keys[i], "probabilities": dict(zip(keys, p.tolist())), "confidence": float(p[i])}
