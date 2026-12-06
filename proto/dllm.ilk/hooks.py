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
    return [ROOT / "dllm_ctypes.py", ROWS, GENS, TRACES]


def weights_file() -> Path:
    return _paths().weights_file()


def weights_index() -> Path:
    return _paths().weights_file().with_suffix(".toml")


def _jsonl(p: Path) -> list:
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


def _model(lib, symbol, weights, handle=None, threads=None):
    """the binding on the cell `symbol`; a GPU driver (ilk_denoise_gpu__agx) takes its handle calls (`handle`, from
    the checker; derived from the symbol when timing); threads: None for the binding's default (workloads: what a
    runner would choose), evidence passes it"""
    col = "generate" if "generate" in symbol else "denoise"
    kind = re.match(r"ilk_(?:denoise|generate)_(\w+?)__", symbol)
    if handle is None and kind:
        handle = {k: f"dllm_{kind.group(1)}_{k}" for k in ("open", "close", "poison")}
    return col, _ctypes().Model(lib, weights, handle=handle, threads=threads, **{col: symbol})


def _threads_n(line):
    """the second handle's count: `threads = auto` is 0 (the library's own choice), else the number"""
    m = re.search(r"threads\s*=\s*(auto|\d+)\s+and", line)
    return 0 if not m or m.group(1) == "auto" else int(m.group(1))


def _golden_threads(lib, symbol, weights, ev, np):
    """golden-threads: the named items on a handle with threads = 1, then on one with threads = N (auto: what the
    library chooses here, or 4 where that is 1, so threads still run), the arena NaN before every call or step;
    every output must have the same bits. One handle at a time (memory)."""
    kind, line = ev["kind"].split()[0], ev["line"]
    n = _threads_n(line)
    col = "generate" if "generate" in symbol else "denoise"
    items = _named(_jsonl(GENS if col == "generate" else ROWS), line.split("·")[0])

    def run(threads, poison):
        _, m = _model(lib, symbol, weights, threads=threads)
        try:
            if threads and m.threads != threads:
                raise RuntimeError(f"the library opened {m.threads} threads, not {threads} (no dllm_open_threads?)")
            if not threads and m.threads < 2:
                m.close()
                _, m = _model(lib, symbol, weights, threads=4)
            used.append(m.threads)
            out = []
            for it in items:
                if col == "denoise":
                    if poison:
                        m.poison()
                    out.append([np.asarray(a).view(np.uint32).copy() for a in m.denoise(it["ids"])])
                else:
                    P, steps, bs = len(it["prompt_ids"]), it["steps"], it["block_size"]
                    x = np.array(it["prompt_ids"] + [m.mask_id] * it["max_new_tokens"], np.int32)
                    at = np.full(len(x), -1, np.int32)
                    for st in range(steps):
                        if poison:
                            m.poison()
                        m.generate_canvas(x, P, steps, bs, st, st + 1, at)
                    out.append([x, at])
            return out
        finally:
            m.close()

    used = []
    one, many = run(1, False), run(n, True)
    n = used[-1]
    fails = [f"{it['id']}: threads = {n} differs from threads = 1 in {('top conf zl lse' if col == 'denoise' else 'x at').split()[k]}"
             for it, a, b in zip(items, one, many) for k in range(len(a)) if not np.array_equal(a[k], b[k])]
    print(f"     {kind}: {len(items)} {'rows' if col == 'denoise' else 'generations'} · threads 1 vs {n} (poisoned) · "
          f"bit-identical {len(items) - len({f.split(':')[0] for f in fails})} · failures {len(fails)}")
    return {"cases": len(items), "worst": 0.0 if fails else -math.inf, "fails": fails[:5]}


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
    """golden, golden-poisoned, pairs: on a handle with threads = 1 (dllm_open's cage); golden-threads: 1 vs N."""
    import numpy as np
    if ev["kind"].split()[0] == "golden-threads":
        return _golden_threads(lib, symbol, weights, ev, np)
    col, m = _model(lib, symbol, weights, handle, threads=1)
    try:
        return (_golden_generate if col == "generate" else _golden_denoise)(m, ev, np)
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
