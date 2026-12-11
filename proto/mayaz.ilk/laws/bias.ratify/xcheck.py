"""G3(a) for mayaz:bias: the law's `maskBias` and `functional`, run in Lean, against rank 2 and rank 1.

    python3 xcheck.py LAWFILE SCOPE...      (cwd = repo root; NumPy, onnxruntime and Lean; ilk ratify runs it on tosh)

Three answers for every case, compared as IEEE single bit patterns over the whole Lq × Lq mask, global and local:
  Lean     `maskBias` of LAWFILE, evaluated by a generated driver
  rank 2   `mask_bias` of ../../hooks.py, which calls `masks` of proto/ref/spec.py
  rank 1   golden/mask.onnx, upstream's own mask nodes (proto/ref/mask_onnx.py), fed the padded row that upstream's
           render.collate builds: position 0 and segment -1 past token L
Cases: bias's `\\ev` lines as `ilk check` draws them, hand-picked edges and seeded random cases (bias_bounded.py uses
both lists too), and every case of each [[grid]] of each scope file (scope.toml says what they hold). A scope file without [[grid]] (a blind
draft's) gets L ≤ 2 over its `pos` and `seg` sets, when it has them.

`functional` is then decided on the [functional] cases: rank 2's two masks are written into a memory of 32-bit words by
rows of ld floats, every other word is poison, and Lean decides the law's own proposition on it. It must hold, and it
must fail when one defined word is changed. Nothing of `functional` is restated here: the driver only derives a decision
procedure for a `∀ m j, m < _ → j < _ → …`, and a `functional` it cannot decide is an error (exit 2). A law file
without `functional` (a blind draft) skips this.

Exit 0 all equal, 1 a difference, 2 broken. The last line is JSON: cases, and how they split."""
from __future__ import annotations

import importlib.util
import itertools
import json
import random
import re
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PKG = HERE.parent.parent
ROOT = PKG.parent.parent
ZERO, NINF, POISON = 0x00000000, 0xFF800000, 0x7FC0DEAD
BG, BL = 4096, 65536                                     # byte addresses of the two masks in the `functional` cases


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


sys.path.insert(0, str(ROOT / "ilk"))
ilk = load("ilk_tool", ROOT / "ilk" / "ilk.py")
prove = load("ilk_prove", ROOT / "ilk" / "prove.py")
mask_bias = load("ilk_hooks_mayaz", PKG / "hooks.py").law_helpers(np)["mask_bias"]


def ev_cases():
    """bias's `\\ev rand` cases as run_cell (ilk.py) draws them: (label, pos, seg, L, Lq). Only the domain forms
    bias uses are handled (int sets, derived ints, int distributions); anything else is an error, not a skip."""
    prog = ilk.parse(PKG)
    col = next(c for c in prog.columns if c.name == "bias")
    out = []
    for i, ev in enumerate(ilk.parse_ev(col.cell("ev"))):
        assert ev["kind"].startswith("rand"), ev["kind"]
        n = int(ev["kind"].split()[1])
        rng, pyr = np.random.default_rng(1000 + i), random.Random(1000 + i)
        enum, derived, dists = {}, [], {}
        for d in ev["domain"]:
            if "∈" in d:
                k, v = d.split("∈")
                enum[k.strip()] = [eval(x, {}) for x in v.strip().strip("{}").split(",")]
            elif "~" in d:
                k, v = d.split("~")
                fn, args = v.strip()[:-1].split("(")
                dists[k.strip()] = ilk.DIST[fn](*[float(a) for a in args.split(",")])
            else:
                k, v = d.split("=", 1)
                derived.append((k.strip(), v.strip()))
        size = int(np.prod([len(v) for v in enum.values()]))
        if size <= n:
            import itertools
            plan = [dict(zip(enum, combo)) for combo in itertools.product(*enum.values())]
        else:
            orders = {k: pyr.sample(v, len(v)) for k, v in enum.items()}
            plan = [{k: orders[k][j % len(orders[k])] for k in enum} for j in range(n)]
        for j, case in enumerate(plan):
            env = dict(case)
            for k, v in derived:
                env[k] = eval(v, {}, env)
            arrs = {}
            for p in col.sig:                     # signature order: the order run_cell draws in
                if p.kind == "in":
                    shape = tuple(int(eval(d, {}, env)) for d in p.dims)
                    arrs[p.name] = dists[p.name](rng, shape).astype(np.int32)
            out.append((f"ev{i}.{j} L={env['L']} Lq={env['Lq']}", arrs["pos"], arrs["seg"], env["L"], env["Lq"]))
    return out


def edge_cases():
    i32 = lambda xs: np.array(xs, np.int32)  # noqa: E731
    top = 2 ** 30 - 1
    cases = [
        ("no tokens L=0 Lq=4", i32([]), i32([]), 0, 4),
        ("no padding L=Lq=4, all shared", i32([0, 1, 2, 3]), i32([0, 0, 0, 0]), 4, 4),
        ("window boundary 63/64/65", i32([0, 63, 64, 65, 129, 128]), i32([0] * 6), 6, 8),
        ("pos near 2^30", i32([top, top - 64, top - 65, 0, 64, top]), i32([0, 0, 0, 0, 0, 1]), 6, 8),
        ("extreme segments", i32([5] * 7), i32([-2 ** 31, 2 ** 31 - 1, -1, 0, 5, 5, -7]), 7, 8),
        ("one option, negatives", i32([3, 3, 3, 3, 3]), i32([1, -1, 1, -2, 0]), 5, 12),
    ]
    rs = np.random.default_rng(2026_12_09)
    for k in range(24):
        Lq = int(rs.choice([4, 8, 12, 16, 36, 64]))
        L = int(rs.integers(0, Lq + 1))
        cases.append((f"rand{k} L={L} Lq={Lq}", rs.integers(0, 200, L).astype(np.int32),
                      rs.integers(-3, 4, L).astype(np.int32), L, Lq))
    return cases


def read_scope(path):
    text = Path(path).read_text()
    if text.startswith("+++\n"):                         # an agent's file: front matter first
        text = text[text.index("\n+++\n", 3) + 5:]
    return tomllib.loads(text)


def grids(scope):
    """[(L, Lq, [(pos, seg)])]: every combination of the last for each of the L tokens is a case."""
    sets = scope.get("sets", {})
    out = []
    for g in scope.get("grid") or [{"L": [0, 1, 2], "Lq": [2, 4], "pos": "pos", "seg": "seg"}]:
        if g["pos"] in sets and g["seg"] in sets:
            vals = list(itertools.product(sets[g["pos"]], sets[g["seg"]]))
            out += [(L, Lq, vals) for L in g["L"] for Lq in g["Lq"] if L <= Lq]
    return out


def grid_cases(L, vals):
    """(pos, seg) arrays [n, L], in the order the Lean driver counts: token 0 is the lowest digit."""
    n = len(vals) ** L
    idx = np.arange(n)[:, None] // (len(vals) ** np.arange(L, dtype=np.int64))[None, :] % len(vals)
    v = np.array(vals, np.int64).reshape(-1, 2)
    return v[idx, 0].reshape(n, L), v[idx, 1].reshape(n, L)


def bits(a):
    return np.asarray(a, np.float32).view(np.uint32)


def rank2(pos, seg, L, Lq):
    """[n, 2, Lq, Lq] u32."""
    return np.stack([np.stack([bits(mask_bias(p, s, L, Lq, loc)) for loc in (False, True)]) for p, s in zip(pos, seg)])


def rank1(session, pos, seg, L, Lq):
    n = len(pos)
    if Lq == 0:
        return np.zeros((n, 2, 0, 0), np.uint32)
    p, s = np.zeros((n, Lq), np.int64), np.full((n, Lq), -1, np.int64)      # render.collate
    p[:, :L], s[:, :L] = pos, seg
    out = []
    for i in range(0, n, 4096):
        g, loc = session.run(None, {"position_ids": p[i:i + 4096], "segment_ids": s[i:i + 4096]})
        out.append(np.concatenate([bits(g), bits(loc)], 1))
    return np.concatenate(out)


LEAN = """
def tok (a : Array Int) (i : Nat) : Int := a.getD i 0
def sym (w : BitVec 32) : String :=
  if w = 0x00000000#32 then "o" else if w = 0xFF800000#32 then "X" else "(" ++ toString w.toNat ++ ")"
def both (pos seg : Nat → Int) (L Lq : Nat) : String :=
  String.join ([false, true].flatMap fun loc => (List.range Lq).flatMap fun m => (List.range Lq).map fun j =>
    sym (maskBias pos seg L loc m j))
def one (pos seg : Array Int) (L Lq : Nat) : IO Unit := IO.println ("=" ++ both (tok pos) (tok seg) L Lq)
def grid (vp vs : Array Int) (L Lq : Nat) : IO Unit := do
  for k in List.range (vp.size ^ L) do
    let d := fun i => k / vp.size ^ i % vp.size
    let pos := (List.range L).toArray.map fun i => vp.getD (d i) 0
    let seg := (List.range L).toArray.map fun i => vs.getD (d i) 0
    one pos seg L Lq
"""
FUNCTIONAL = """
instance {n k : Nat} {P : Nat → Nat → Prop} [∀ m j, Decidable (P m j)] : Decidable (∀ m j, m < n → j < k → P m j) :=
  decidable_of_iff (∀ m, m < n → ∀ j, j < k → P m j)
    ⟨fun h m j hm hj => h m hm j hj, fun h m hm j hj => h m j hm hj⟩
instance (bg bl L Lq ld : Nat) (pos seg : Nat → Int) (word : Nat → BitVec 32) :
    Decidable (functional bg bl L Lq ld pos seg word) := by delta functional; infer_instance
def mem (bg bl : Array Nat) (a : Nat) : BitVec 32 :=
  if a %% 4 ≠ 0 then %(poison)d#32
  else if %(bl)d ≤ a then BitVec.ofNat 32 (bl.getD ((a - %(bl)d) / 4) %(poison)d)
  else if %(bg)d ≤ a then BitVec.ofNat 32 (bg.getD ((a - %(bg)d) / 4) %(poison)d) else %(poison)d#32
def law (pos seg : Array Int) (L Lq ld : Nat) (bg bl : Array Nat) : IO Unit :=
  IO.println ("?" ++ toString (decide (functional %(bg)d %(bl)d L Lq ld (tok pos) (tok seg) (mem bg bl))))
""" % {"poison": POISON, "bg": BG, "bl": BL}


def ints(a, typ="Int"):
    return "(#[" + ", ".join(str(int(x)) for x in a) + f"] : Array {typ})"


def functional_cases(scope):
    """[(pos, seg, L, Lq, ld, bg words, bl words, must hold)]: every grid point once as rank 2 writes it, and once with
    one defined word changed (the position moves from case to case, so that all of them are hit over the run)."""
    f, sets = scope.get("functional"), scope.get("sets", {})
    if not f:
        return []
    vals = list(itertools.product(sets[f["pos"]], sets[f["seg"]]))
    out, k = [], 0
    for L, Lq, ld in itertools.product(f["L"], f["Lq"], f["ld"]):
        if not L <= Lq <= ld:
            continue
        pos, seg = grid_cases(L, vals)
        step = max(1, len(pos) // 4)                     # a few value choices per size: values are the grids' job
        for p, s in zip(pos[::step], seg[::step]):
            mem = np.full((2, Lq, ld), POISON, np.uint32)
            mem[:, :, :Lq] = rank2([p], [s], L, Lq)[0]
            out.append((p, s, L, Lq, ld, mem[0].reshape(-1), mem[1].reshape(-1), True))
            bad = mem.copy()
            w, m, j = k % 2, k // 2 % Lq, k // (2 * Lq) % Lq
            bad[w, m, j] ^= NINF
            out.append((p, s, L, Lq, ld, bad[0].reshape(-1), bad[1].reshape(-1), False))
            k += 1
    return out


def run_lean(law_text, tail):
    lake = prove.find_tool("lake")
    if not lake:
        print("xcheck: Lean not found", file=sys.stderr)
        sys.exit(2)
    with tempfile.TemporaryDirectory(prefix="bias-xcheck-") as tmp:
        f = Path(tmp) / "xcheck.lean"
        f.write_text("\n".join([prove.PRELUDE.strip(), "namespace mayaz.bias", law_text, "end mayaz.bias", "open mayaz.bias",
                                "namespace xcheck", *tail, "end xcheck"]) + "\n")
        r = subprocess.run([lake, "env", "lean", str(f)], cwd=prove.LEAN_DIR, capture_output=True, text=True)
    if r.returncode:
        print("\n".join(ln[:300] for ln in (r.stdout + r.stderr).splitlines() if ln[:1] not in ("=", "?"))[:3000])
        sys.exit(2)
    return r.stdout.splitlines()


def main(argv):
    import onnxruntime as ort
    law_text, scopes = Path(argv[1]).read_text(), [read_scope(p) for p in argv[2:]]
    session = ort.InferenceSession(str(PKG.parent / "golden" / "mask.onnx"), providers=["CPUExecutionProvider"])
    has_functional = bool(re.search(r"^(def|abbrev)\s+functional\b", law_text, re.M))
    singles = ev_cases()
    n_ev = len(singles)
    singles += edge_cases()
    work = [(label, [p.astype(np.int64)], [s.astype(np.int64)], L, Lq,
             f"#eval one {ints(p)} {ints(s)} {L} {Lq}") for label, p, s, L, Lq in singles]
    for sc in scopes:
        for L, Lq, vals in grids(sc):
            pos, seg = grid_cases(L, vals)
            work.append((f"grid L={L} Lq={Lq} {len(vals)} values", pos, seg, L, Lq,
                         f"#eval grid {ints(v[0] for v in vals)} {ints(v[1] for v in vals)} {L} {Lq}"))
    fcases = [c for sc in scopes for c in functional_cases(sc)] if has_functional else []
    tail = [LEAN] + [w[-1] for w in work]
    if fcases:
        tail += [FUNCTIONAL] + [f"#eval law {ints(p)} {ints(s)} {L} {Lq} {ld} {ints(g, 'Nat')} {ints(b, 'Nat')}"
                                for p, s, L, Lq, ld, g, b, _ in fcases]
    out = run_lean(law_text, tail)
    masks, laws = [ln[1:] for ln in out if ln.startswith("=")], [ln[1:] for ln in out if ln.startswith("?")]
    total = sum(len(w[1]) for w in work)
    if len(masks) != total or len(laws) != len(fcases):
        print(f"xcheck: Lean printed {len(masks)} masks of {total} and {len(laws)} verdicts of {len(fcases)}")
        return 2
    k, diffs, cells = 0, [], 0
    table = {"o": ZERO, "X": NINF}
    for label, pos, seg, L, Lq, _ in work:
        r2 = rank2(pos, seg, L, Lq)
        r1 = rank1(session, np.array(pos, np.int64).reshape(len(pos), L), np.array(seg, np.int64).reshape(len(pos), L), L, Lq)
        for i in range(len(pos)):
            line = masks[k]
            k += 1
            toks = line if "(" not in line else re.findall(r"o|X|\(\d+\)", line)
            got = np.array([table[t] if t in table else int(t[1:-1]) % 2**32 for t in toks], np.uint32)
            want = r2[i].reshape(-1)
            cells += want.size
            for who, other in (("Lean law", got), ("rank 1 (upstream)", r1[i].reshape(-1))):
                if got.shape != want.shape or not np.array_equal(other, want):
                    at = np.argwhere((other != want).reshape(2, Lq, Lq))[0].tolist() if other.shape == want.shape else "?"
                    diffs.append(f"{who} differs from rank 2: {label} pos={list(map(int, pos[i]))[:8]} "
                                 f"seg={list(map(int, seg[i]))[:8]} L={L} Lq={Lq} at [mask, m, j] {at}")
    wrong = [c for c, got in zip(fcases, laws) if got != str(c[-1]).lower()]
    diffs += [f"functional is {str(not c[-1]).lower()} on rank 2's masks{'' if c[-1] else ' with one word changed'}: "
              f"pos={c[0].tolist()} seg={c[1].tolist()} L={c[2]} Lq={c[3]} ld={c[4]}" for c in wrong]
    for d in diffs[:5]:
        print("DIFF", d)
    print(json.dumps({"cases": total + len(fcases), "ev": n_ev, "edge": len(singles) - n_ev, "grid": total - len(singles),
                      "cells": cells, "functional": len(fcases), "differ": len(diffs), "rank1": "golden/mask.onnx"}))
    return 1 if diffs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
