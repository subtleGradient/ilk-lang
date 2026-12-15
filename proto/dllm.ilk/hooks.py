"""dllm.ilk's hooks for ilk: the only Python of this package that ilk loads (ilk/ilk.py, "Hooks").

Its files live in proto/dllm/ (the oracle lane's layout, proto/dllm/README.md):
- the executable spec: ref/spec.py (float64 oracle and the README sampler)
- the golden data: golden/rows.jsonl, golden/generations.jsonl, golden/traces.jsonl
- the binding: dllm_ctypes.py
- the weights resolver: dllm_paths.py

Evidence kinds (spec.ilk):
- denoise  golden N / golden-poisoned N / pairs N over rows.jsonl: top-1 id, its logit, the log-sum-exp and the
  confidence at every masked position, within tol abs; a top-1 may differ only where the oracle's top-1 and
  top-2 logits are within tol and the cell chose the top-2.
- generate golden N / golden-poisoned N over generations.jsonl: exact tokens; a divergence is accepted only at a
  step where the oracle's own margin is below the line's threshold (conf_margin < A when the cell committed a
  different position, logit_margin < B when it chose a different token for the same position), and then the
  oracle's trace is replayed up to and including that step and the rest must match (at most R replays). The
  thresholds and R are read from the evidence line itself, so spec.ilk stays the one place they are written.
"""
from __future__ import annotations

import importlib.util
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent               # proto/dllm.ilk
ROOT = HERE.parent / "dllm"                          # proto/dllm: ref/, golden/, dllm_paths.py, dllm_ctypes.py
SPEC = ROOT / "ref" / "spec.py"
GOLDEN = ROOT / "golden"
ROWS, GENS, TRACES = GOLDEN / "rows.jsonl", GOLDEN / "generations.jsonl", GOLDEN / "traces.jsonl"
# BD3LM (evidence kinds containing "bd3lm"): its own golden folder and weights, pinned by content
BD3 = GOLDEN / "bd3lm"
BSTEPS, BGENS, BTRACES, BSHA = BD3 / "steps.jsonl", BD3 / "generations.jsonl", BD3 / "traces.jsonl", BD3 / "weights.sha256"


def _module(name: str, path: Path):
    if name in sys.modules:
        return sys.modules[name]
    if str(path.parent) not in sys.path:
        sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def _paths():
    return _module("dllm_paths", ROOT / "dllm_paths.py")


def _ctypes():
    return _module("dllm_ctypes", ROOT / "dllm_ctypes.py")


def law_helpers(np) -> dict:
    """dllm's names for its laws: rms0 (RMSNorm over features, eps 1e-6), qknorm_rows (per head), silu, lse0
    (log-sum-exp over axis 0)."""

    def rms0(x, w, eps=1e-6):
        return x / np.sqrt((x * x).mean(0, keepdims=True) + eps) * w[:, None]

    def qknorm_rows(x, w, H, hd):
        y = x.copy()
        for h in range(H):
            y[h * hd:(h + 1) * hd] = rms0(x[h * hd:(h + 1) * hd], w)
        return y

    def silu(x):
        with np.errstate(over="ignore"):
            return x / (1.0 + np.exp(-x))

    def lse0(z):
        m = z.max(0)
        return m + np.log(np.exp(z - m).sum(0))

    def vchunks(E, h, D, V, n, C):
        """vocab_part: per chunk of C ids and column, (best logit, its lowest id, log Σ exp(z - best)), each [T, n]"""
        z = E[:V, :D] @ h[:D, :n]
        T = (V + C - 1) // C
        pz, pi, ls = np.empty((T, n)), np.empty((T, n)), np.empty((T, n))
        for t in range(T):
            c = z[t * C:min(V, t * C + C)]
            pz[t], pi[t] = c.max(0), t * C + np.argmax(c, 0)
            ls[t] = np.log(np.exp(c - c.max(0)).sum(0))
        return pz, pi, ls

    def vmerge(pz, pi, ls, T, n):
        """vocab_merge: (top, conf, zl, lse) [n] from the chunk partials"""
        pz, ls = pz[:T, :n], ls[:T, :n]
        m = pz.max(0)
        first = np.argmax(pz, 0)
        s = np.exp(pz - m + ls).sum(0)
        return pi[first, np.arange(n)], 1.0 / s, m, m + np.log(s)

    def maskcols0(x, lo, hi, mask):
        out = np.full(hi - lo, -1, np.int64)
        p = lo + np.flatnonzero(x[lo:hi] == mask)
        out[:len(p)] = p
        return out

    def commit0(x, at, cols, top, conf, n, k, step):
        """the min(k, n) most confident (ties: lower j first) written in that order"""
        x, at = x.copy(), at.copy()
        order = sorted(range(n), key=lambda j: (-conf[j], j))
        for j in order[:min(k, n)]:
            x[int(cols[j])], at[int(cols[j])] = top[j], step
        return x, at

    return dict(rms0=rms0, qknorm_rows=qknorm_rows, silu=silu, lse0=lse0, vchunks=vchunks, vmerge=vmerge,
                maskcols0=maskcols0, commit0=commit0)


def law_sources() -> list:
    return [SPEC]


def unit_sources() -> list:
    return [ROOT / "dllm_ctypes.py", ROWS, GENS, TRACES, BSTEPS, BGENS, BTRACES, BSHA]


def weights_file() -> Path:
    return _paths().weights_file()


def weights_index() -> Path:
    return _paths().weights_file().with_suffix(".toml")


def _jsonl(p: Path) -> list:
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


def _model(lib, symbol, weights, handle=None):
    """the binding on the cell `symbol`; a GPU driver (ilk_denoise_gpu__agx) takes its handle calls (`handle`, from
    the checker; derived from the symbol when timing)"""
    col = "generate" if "generate" in symbol else "denoise"
    kind = re.match(r"ilk_(?:denoise|generate)_(\w+?)__", symbol)
    if handle is None and kind:
        handle = {k: f"dllm_{kind.group(1)}_{k}" for k in ("open", "close", "poison")}
    return col, _ctypes().Model(lib, weights, handle=handle, **{col: symbol})


def _named(items, line):
    """the items whose ids the evidence line names (all when it names none)"""
    named = [it for it in items if re.search(r"(?<![\w-])" + re.escape(it["id"]) + r"(?![\w-])", line)]
    return named or items


# ---------------------------------------------------------------------------------------------------- denoise

def _row(m, r, tol, np):
    """-> (excess, max |Δ| per quantity, failure or None, flips)"""
    top, conf, zl, lse = m.denoise(r["ids"])
    pos = np.asarray(r["masked"])
    bad = [p for p in range(len(r["ids"])) if p not in set(r["masked"]) and (top[p] != -1 or conf[p] != -1)]
    if bad:
        return math.inf, {}, f"{r['id']}: position {bad[0]} is not masked but got top {top[bad[0]]}", 0
    errs = {"zl": 0.0, "lse": 0.0, "conf": 0.0}
    flips, fail = 0, None
    for j, p in enumerate(pos):
        ids, lg = r["top_ids"][j], r["top_logits"][j]
        if top[p] == r["top1"][j]:
            ref = lg[0]
        elif top[p] == ids[1] and lg[0] - lg[1] <= tol:
            ref, flips = lg[1], flips + 1           # a near-tie: the cell took the oracle's top-2
        else:
            fail = fail or f"{r['id']}: position {p}: top {top[p]}, oracle {r['top1'][j]} (top-1 - top-2 = {lg[0] - lg[1]:.2e})"
            continue
        errs["zl"] = max(errs["zl"], abs(float(zl[p]) - ref))
        errs["lse"] = max(errs["lse"], abs(float(lse[p]) - r["lse"][j]))
        errs["conf"] = max(errs["conf"], abs(float(conf[p]) - math.exp(ref - r["lse"][j])))
    exc = max(errs.values()) - tol
    if fail is None and not exc <= 0:
        fail = f"{r['id']}: " + ", ".join(f"|Δ{k}| {v:.2e}" for k, v in errs.items()) + f" > tol {tol:g}"
    return (math.inf if fail and exc <= 0 else exc), errs, fail, flips


def _golden_denoise(m, ev, np):
    kind, line, tol = ev["kind"].split()[0], ev["line"], ev["tol"]["abs"]
    rows = _named(_jsonl(ROWS), line.split("·")[0])
    runs = [(None, r) for r in rows]
    if kind == "pairs":
        lim = re.search(r"L\s*≤\s*(\d+)", line)
        short = [r for r in rows if not lim or r["L"] <= int(lim.group(1))]
        runs = [(a, b) for a in short for b in short if a is not b]
    worst, fails, mx, flips = -math.inf, [], {"zl": 0.0, "lse": 0.0, "conf": 0.0}, 0
    for prev, r in runs:
        if prev is not None:
            m.denoise(prev["ids"])
        if kind == "golden-poisoned":
            m.poison()
        exc, errs, fail, fl = _row(m, r, tol, np)
        worst = max(worst, exc)
        flips += fl
        for k, v in errs.items():
            mx[k] = max(mx[k], v)
        if fail:
            fails.append((f"{prev['id']} then " if prev else "") + fail)
    print(f"     {kind}: {len(runs)} denoising calls · max |Δ top-1 logit| {mx['zl']:.2e}, |Δ lse| {mx['lse']:.2e}, "
          f"|Δ conf| {mx['conf']:.2e} vs the float64 oracle · near-tie flips {flips} · failures {len(fails)}")
    return {"cases": len(runs), "worst": worst, "fails": fails[:5]}


# ---------------------------------------------------------------------------------------------------- generate

def _rule(line):
    num = r"([0-9.]+(?:e-?\d+)?)"
    c = re.search(r"conf_margin\s*<\s*" + num, line)
    lg = re.search(r"logit_margin\s*<\s*" + num, line)
    r = re.search(r"at most (\d+)", line)
    return (float(c.group(1)) if c else 0.0, float(lg.group(1)) if lg else 0.0, int(r.group(1)) if r else 0)


def _commits(at, x, s):
    ps = sorted(int(p) for p in np_where(at == s))
    return ps, [int(x[p]) for p in ps]


def np_where(mask):
    import numpy as np
    return np.flatnonzero(mask)


def _run_gen(m, g, trace, rule, poison_steps, np):
    """-> (ok, note): generate g; on a divergence apply the near-tie rule and replay the oracle's trace."""
    P, steps, bs = len(g["prompt_ids"]), g["steps"], g["block_size"]
    conf_tie, logit_tie, max_replays = rule
    x = np.array(g["prompt_ids"] + [m.mask_id] * g["max_new_tokens"], np.int32)
    at = np.full(len(x), -1, np.int32)

    def run(s0):
        if poison_steps:
            for s in range(s0, steps):
                m.poison()
                m.generate_canvas(x, P, steps, bs, s, s + 1, at)
        else:
            m.generate_canvas(x, P, steps, bs, s0, steps, at)

    run(0)
    notes = []
    for replay in range(max_replays + 1):
        if x[P:].tolist() == g["gen_ids"] and x[:P].tolist() == g["prompt_ids"]:
            return True, "; ".join(notes) or "exact"
        first = next((s for s in range(steps) if _commits(at, x, s) != (sorted(trace[s]["positions"]),
                      [t for _, t in sorted(zip(trace[s]["positions"], trace[s]["tokens"]))])), None)
        if first is None:
            return False, "tokens differ but every step's commits match the trace (inconsistent golden data)"
        t = trace[first]
        ps, toks = _commits(at, x, first)
        if ps != sorted(t["positions"]):
            margin, lim, what = t["conf_margin"], conf_tie, "position"
        else:
            margin = min(lm for p, tk, lm in zip(t["positions"], t["tokens"], t["logit_margin"]) if x[p] != tk)
            lim, what = logit_tie, "token"
        if margin is None or not margin < lim or replay == max_replays:
            why = "beyond the replay limit" if margin is not None and margin < lim else f"oracle margin {margin:.2e} ≥ {lim:g}"
            return False, (f"step {first}: {what} differs (cell {list(zip(ps, toks))}, oracle "
                           f"{list(zip(t['positions'], t['tokens']))}); {why}")
        notes.append(f"near-tie at step {first} ({what}, oracle margin {margin:.1e}): replayed")
        x[P:] = m.mask_id                       # the oracle's canvas after step `first`, then the cell resumes
        at[:] = -1
        for s in range(first + 1):
            for p, tk in zip(trace[s]["positions"], trace[s]["tokens"]):
                x[p], at[p] = tk, s
        run(first + 1)
    return False, "unreachable"


def _golden_generate(m, ev, np):
    kind, line = ev["kind"].split()[0], ev["line"]
    gens = _named(_jsonl(GENS), line.split("·")[0])
    traces = {}
    for t in _jsonl(TRACES):
        traces.setdefault(t["id"], []).append(t)
    rule = _rule(line)
    fails, exact, replayed = [], 0, 0
    import time
    for g in gens:
        t0 = time.time()
        ok, note = _run_gen(m, g, sorted(traces[g["id"]], key=lambda t: t["step"]), rule, kind == "golden-poisoned", np)
        print(f"       {'ok  ' if ok else 'FAIL'} {g['id']:14s} {note}  ({time.time() - t0:.0f}s)", flush=True)
        if ok:
            exact += note == "exact"
            replayed += note != "exact"
        else:
            fails.append(f"{g['id']}: {note}")
    print(f"     {kind}: {len(gens)} generations · exact {exact} · near-tie replays {replayed} · failures {len(fails)}")
    return {"cases": len(gens), "worst": 0.0 if fails else -math.inf, "fails": fails[:5]}


def golden(lib, symbol, handle, ev, weights) -> dict:
    import numpy as np
    if "bd3lm" in ev["kind"].split()[0]:
        return _golden_bd3lm(lib, symbol, ev, np)
    col, m = _model(lib, symbol, weights, handle)
    try:
        return (_golden_generate if col == "generate" else _golden_denoise)(m, ev, np)
    finally:
        m.close()


# ---------------------------------------------------------------------------------------------------- BD3LM

def _bd3lm_weights():
    """The BD3LM packed weights (dllm_paths.bd3lm_weights_file), refused unless their sha256 is the one golden/bd3lm
    pins (weights.sha256 is a unit source, so the evidence holds for these weights' content)."""
    w = _paths().bd3lm_weights_file()
    want = BSHA.read_text().split()[0]
    got = _paths().weights_id(w)
    if got != want:
        raise RuntimeError(f"BD3LM weights {w} have sha256 {got[:16]}…, golden/bd3lm pins {want[:16]}…")
    return w


def _kv(m, on: int):
    import ctypes
    m.lib.dllm_set.restype = ctypes.c_long
    m.lib.dllm_set.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_long]
    if m.lib.dllm_set(m.h, b"kv_cache", on) < 0:
        raise RuntimeError("dllm_set kv_cache refused: the handle has no K/V cache (weights not opened as BD3LM)")


def _bd3lm_step(m, r, tol):
    """one golden/bd3lm/steps.jsonl item: denoise(ids, T0, T1, bs) -> (excess, errs, failure, flips)"""
    lo, hi = r["T0"], r["T1"]
    top, conf, zl, lse = m.denoise(r["ids"], lo, hi, r["block_size"])
    masked = set(r["masked"])
    bad = [p for p in range(lo, hi) if p not in masked and (top[p - lo] != -1 or conf[p - lo] != -1)]
    if bad:
        return math.inf, {}, f"{r['id']}: position {bad[0]} is not masked but got top {top[bad[0] - lo]}", 0
    errs = {"zl": 0.0, "lse": 0.0, "conf": 0.0}
    flips, fail = 0, None
    for j, p in enumerate(r["masked"]):
        ids, lg = r["top_ids"][j], r["top_logits"][j]
        t = int(top[p - lo])
        if t == r["top1"][j]:
            ref = lg[0]
        elif t == ids[1] and lg[0] - lg[1] <= tol:
            ref, flips = lg[1], flips + 1
        else:
            fail = fail or f"{r['id']}: position {p}: top {t}, oracle {r['top1'][j]} (top-1 - top-2 = {lg[0] - lg[1]:.2e})"
            continue
        errs["zl"] = max(errs["zl"], abs(float(zl[p - lo]) - ref))
        errs["lse"] = max(errs["lse"], abs(float(lse[p - lo]) - r["lse"][j]))
        errs["conf"] = max(errs["conf"], abs(float(conf[p - lo]) - math.exp(ref - r["lse"][j])))
    exc = max(errs.values()) - tol
    if fail is None and not exc <= 0:
        fail = f"{r['id']}: " + ", ".join(f"|Δ{k}| {v:.2e}" for k, v in errs.items()) + f" > tol {tol:g}"
    return (math.inf if fail and exc <= 0 else exc), errs, fail, flips


def _bd3lm_denoise(m, ev, kind):
    tol, line = ev["tol"]["abs"], ev["line"]
    items = _jsonl(BSTEPS)
    _kv(m, 0 if "nocache" in kind else 1)
    runs = [(None, r) for r in items]
    if kind.startswith("pairs"):
        runs = [(a, b) for a in items for b in items if a is not b]
    worst, fails, mx, flips = -math.inf, [], {"zl": 0.0, "lse": 0.0, "conf": 0.0}, 0
    for prev, r in runs:
        if prev is not None:
            m.denoise(prev["ids"], prev["T0"], prev["T1"], prev["block_size"])
        if "poisoned" in kind:
            m.poison()
        exc, errs, fail, fl = _bd3lm_step(m, r, tol)
        worst = max(worst, exc)
        flips += fl
        for k, v in errs.items():
            mx[k] = max(mx[k], v)
        if fail:
            fails.append((f"{prev['id']} then " if prev else "") + fail)
    print(f"     {kind}: {len(runs)} block steps · max |Δ top-1 logit| {mx['zl']:.2e}, |Δ lse| {mx['lse']:.2e}, "
          f"|Δ conf| {mx['conf']:.2e} vs the float64 oracle · near-tie flips {flips} · failures {len(fails)}")
    return {"cases": len(runs), "worst": worst, "fails": fails[:5]}


def bd3lm_steps(L, P, steps, bs):
    """the number of forward steps of the BD3LM schedule (impl/c99/_bd3lm.c dllm_bd3lm_steps)"""
    nb = -(-(L - P) // bs)
    spb = -(-steps // nb)
    total, T0 = 0, P
    while T0 < L:
        cur = min(bs - T0 % bs, L - T0)
        total += min(cur, spb)
        T0 += cur
    return total


def _run_gen_bd3lm(m, g, trace, rule, poison_steps, np):
    """-> (ok, note): as _run_gen, for the BD3LM schedule: the cell's step count comes from the schedule, the oracle
    may have stopped earlier (its trace is shorter: later steps must commit nothing), the canvas after the golden
    tokens must still be masks."""
    P, steps, bs, n = len(g["prompt_ids"]), g["steps"], g["block_size"], len(g["gen_ids"])
    L = P + g["max_new_tokens"]
    total = bd3lm_steps(L, P, steps, bs)
    conf_tie, logit_tie, max_replays = rule
    x = np.array(g["prompt_ids"] + [m.mask_id] * g["max_new_tokens"], np.int32)
    at = np.full(len(x), -1, np.int32)

    def run(s0):
        if poison_steps:
            for s in range(s0, total):
                m.poison()
                m.generate_canvas(x, P, steps, bs, s, s + 1, at)
        else:
            m.generate_canvas(x, P, steps, bs, s0, total, at)

    def oracle(s):
        if s >= len(trace):
            return [], []
        t = trace[s]
        return sorted(t["positions"]), [tk for _, tk in sorted(zip(t["positions"], t["tokens"]))]

    run(0)
    notes = []
    for replay in range(max_replays + 1):
        if x[P:P + n].tolist() == g["gen_ids"] and bool((x[P + n:] == m.mask_id).all()):
            return True, "; ".join(notes) or "exact"
        first = next((s for s in range(total) if _commits(at, x, s) != oracle(s)), None)
        if first is None:
            return False, "tokens differ but every step's commits match the trace (inconsistent golden data)"
        if first >= len(trace):
            return False, f"step {first}: the cell kept going after the oracle stopped at <|im_end|>"
        t = trace[first]
        ps, toks = _commits(at, x, first)
        if ps != sorted(t["positions"]):
            margin, lim, what = t["conf_margin"], conf_tie, "position"
        else:
            margin = min(lm for p, tk, lm in zip(t["positions"], t["tokens"], t["logit_margin"]) if x[p] != tk)
            lim, what = logit_tie, "token"
        if margin is None or not margin < lim or replay == max_replays:
            why = "beyond the replay limit" if margin is not None and margin < lim else f"oracle margin {margin:.2e} ≥ {lim:g}"
            return False, (f"step {first}: {what} differs (cell {list(zip(ps, toks))}, oracle "
                           f"{list(zip(t['positions'], t['tokens']))}); {why}")
        notes.append(f"near-tie at step {first} ({what}, oracle margin {margin:.1e}): replayed")
        x[P:] = m.mask_id
        at[:] = -1
        for s in range(first + 1):
            for p, tk in zip(trace[s]["positions"], trace[s]["tokens"]):
                x[p], at[p] = tk, s
        run(first + 1)
    return False, "unreachable"


def _bd3lm_generate(m, ev, kind, np):
    import time
    line = ev["line"]
    gens = [g for g in _jsonl(BGENS) if g["stop"] == "block"]
    gens = _named(gens, line.split("·")[0])
    traces = {}
    for t in _jsonl(BTRACES):
        traces.setdefault(t["id"], []).append(t)
    _kv(m, 0 if "nocache" in kind else 1)
    rule = _rule(line)
    fails, exact, replayed = [], 0, 0
    for g in gens:
        t0 = time.time()
        ok, note = _run_gen_bd3lm(m, g, sorted(traces[g["id"]], key=lambda t: t["step"]), rule, "poisoned" in kind, np)
        print(f"       {'ok  ' if ok else 'FAIL'} {g['id']:14s} {note}  ({time.time() - t0:.0f}s)", flush=True)
        if ok:
            exact += note == "exact"
            replayed += note != "exact"
        else:
            fails.append(f"{g['id']}: {note}")
    print(f"     {kind}: {len(gens)} generations · exact {exact} · near-tie replays {replayed} · failures {len(fails)}")
    return {"cases": len(gens), "worst": 0.0 if fails else -math.inf, "fails": fails[:5]}


def _golden_bd3lm(lib, symbol, ev, np):
    kind = ev["kind"].split()[0]
    col, m = _model(lib, symbol, _bd3lm_weights())
    try:
        if not m.info("block_diffusion"):
            raise RuntimeError("the BD3LM weights' index lacks block_diffusion = true (re-export: spec.py --bd3lm --export)")
        return (_bd3lm_generate(m, ev, kind, np) if col == "generate" else _bd3lm_denoise(m, ev, kind))
    finally:
        m.close()


def workload(lib, symbol, ident, weights):
    """One item to time (ilk profile, ilk bud). Returns (label, run, close).
    - L128, L512, ...: one denoising step over a row of that length, its last 64 positions masked (spec.py --time)
    - gen<N>[:<golden id>]: an N-token generation (block 64, one token per step) from a golden prompt (chat-dfs)
    - a rows.jsonl id: one denoising step over that row"""
    import numpy as np
    col, m = _model(lib, symbol, weights)
    if ident.startswith("gen"):
        n, _, gid = ident[3:].partition(":")
        g = {x["id"]: x for x in _jsonl(GENS)}[gid or "chat-dfs"]
        n = int(n)
        gm = m
        if col != "generate":                   # one handle at a time: 1.8 GB each
            m.close()
            try:                                # the same tier's generate (a GPU tier's with its handle)
                _, gm = _model(lib, symbol.replace("denoise", "generate"), weights)
            except AttributeError:
                _, gm = _model(lib, "ilk_generate", weights)
        return (f"{n}-token generation from {g['id']} ({n} steps, block 64)",
                lambda: gm.generate(g["prompt_ids"], n, n, 64), gm.close)
    if ident.startswith("L") and ident[1:].isdigit():
        L = int(ident[1:])
        ids = np.random.default_rng(0).integers(0, 151643, L).astype(np.int32)
        ids[-min(64, L):] = m.mask_id
        return f"one step, L={L}, {min(64, L)} masked", lambda: m.denoise(ids), m.close
    r = {x["id"]: x for x in _jsonl(ROWS)}[ident]
    return f"one step, L={r['L']}, {len(r['masked'])} masked", lambda: m.denoise(r["ids"]), m.close
