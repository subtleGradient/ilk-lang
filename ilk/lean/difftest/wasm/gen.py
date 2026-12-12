#!/usr/bin/env python3
"""gen: the cases of the WebAssembly differential test (README.md beside this file). Stdlib only.

    python3 gen.py [--phase 1|2|3|all] [-n RANDOM] [--seed S] [--only SUBJECT] [--shard I N] > cases.jsonl

One JSON object per line, one per test module: {"id", "family", "subjects", "wasm": hex, "lean": module for the model,
"writes": the cases may store, "fresh": each case needs a new instance (memory.grow), "cases": [...]}. A case is
{"f": function index, "args": [[type, value]], "win": [base, hex] (the memory's only nonzero bytes before the call),
"glob": [[type, value]] or null (the globals before the call)}. Values: i32 and i64 as unsigned decimal of their
bits, f64 as unsigned decimal of its bits (floats never cross a JavaScript boundary as floats: they enter as i64
bits and are reinterpreted inside the function).

Families, by the instructions they exercise (the subjects); each makes an edge set (enumerated pools) and RANDOM
random cases per subject (default 100000):
  unop, binop   integer operators, one function each, edge pools crossed and random bits
  const         i32.const, i64.const (and f64.const, phase 3) with edge and random immediates, 16 results per function
  locals        random moves between params and locals of both widths (local.get, local.set)
  globals       moves between mutable globals and params (global.get, global.set)
  select        both operand widths, edge conditions
  load, store   every load and store at edge and random offsets and alignments, in bounds and around the end of memory
  grow          memory.grow and memory.size, a fresh instance per case, within and beyond the maximum
  bulk          memory.copy (overlapping both ways) and memory.fill, at the ends of memory and beyond
  control       random structured programs (blocks, loops with counters, if/else, br, br_if, br_table, return, call,
                unreachable) with typed results, and a br_table ladder that reveals which label was taken
  simd          (phase 2) v128.load, v128.store, v128.const and the i8x16 operators, through memory
  float         (phase 3) f64.const, f64.reinterpret_i64, f64.eq, f64.lt, f64.trunc, i64.trunc_f64_u
"""
from __future__ import annotations

import argparse
import json
import random
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "mc"))
import wasm  # noqa: E402

M32, M64 = (1 << 32) - 1, (1 << 64) - 1
PAGE = 65536
PHASE1 = """unreachable block loop if else end br br_if br_table return call select local.get local.set global.get global.set
i32.load i64.load i32.load8_u i32.load16_u i32.store i32.store8 i32.store16 memory.size memory.grow memory.copy memory.fill
i32.const i64.const i32.clz i32.ctz i32.popcnt i32.add i32.sub i32.mul i32.and i32.or i32.shl i32.shr_u i64.add i64.sub
i64.mul i64.div_u i64.and i64.or i64.shl i64.shr_s i64.shr_u i32.eqz i32.eq i32.ne i32.lt_s i32.lt_u i32.gt_s i32.gt_u
i32.le_s i32.ge_s i32.ge_u i64.eqz i64.ne i64.lt_s i64.gt_u i64.le_u i64.ge_u i32.wrap_i64 i64.extend_i32_s
i64.extend_i32_u""".split()
PHASE2 = "v128.load v128.store v128.const i8x16.eq i8x16.lt_s i8x16.lt_u i8x16.ge_u v128.or v128.any_true i8x16.bitmask".split()
PHASE3 = "f64.const f64.reinterpret_i64 f64.eq f64.lt f64.trunc i64.trunc_f64_u".split()
UNOPS = {"i32.clz": ("i32", "i32"), "i32.ctz": ("i32", "i32"), "i32.popcnt": ("i32", "i32"), "i32.eqz": ("i32", "i32"),
         "i64.eqz": ("i64", "i32"), "i32.wrap_i64": ("i64", "i32"), "i64.extend_i32_s": ("i32", "i64"),
         "i64.extend_i32_u": ("i32", "i64")}
BINOPS = {n: ("i32", "i32") for n in "i32.add i32.sub i32.mul i32.and i32.or i32.shl i32.shr_u i32.eq i32.ne i32.lt_s i32.lt_u "
          "i32.gt_s i32.gt_u i32.le_s i32.ge_s i32.ge_u".split()}
BINOPS.update({n: ("i64", "i64") for n in "i64.add i64.sub i64.mul i64.div_u i64.and i64.or i64.shl i64.shr_s i64.shr_u".split()})
BINOPS.update({n: ("i64", "i32") for n in "i64.ne i64.lt_s i64.gt_u i64.le_u i64.ge_u".split()})
LOADS = {"i32.load": ("i32", 4, 2), "i64.load": ("i64", 8, 3), "i32.load8_u": ("i32", 1, 0), "i32.load16_u": ("i32", 2, 1)}
STORES = {"i32.store": ("i32", 4, 2), "i32.store8": ("i32", 1, 0), "i32.store16": ("i32", 2, 1)}
OFFSETS = [0, 1, 2, 3, 4, 7, 8, 15, 16, 31, 100, 4095, 4096, 65520, 65528, 65532, 65535, 65536, 65537, 1 << 31, M32]


def pool(w):
    """Edge values of a w-bit integer, as unsigned."""
    m = (1 << w) - 1
    vs = {0, 1, 2, 3, m, m - 1, 1 << (w - 1), (1 << (w - 1)) - 1, (1 << (w - 1)) + 1, 0x55555555 & m, 0xAAAAAAAA & m,
          0x0F0F0F0F0F0F0F0F & m, 0x8000000080000000 & m, 0xFFFFFFFF, 0x100000000 & m, 0x7FFFFFFF, 0x80000000}
    for k in range(w):
        vs |= {1 << k, ((1 << k) - 1) & m, (m << k) & m}
    for x in (5, 7, 10, 31, 32, 33, 63, 64, 65, 100, 255, 256, 1000, 65535, 65536):
        vs |= {x & m, (-x) & m}
    return sorted(vs)


P32, P64 = pool(32), pool(64)


class R:
    def __init__(self, seed):
        self.r = random.Random(seed)

    def val(self, w):
        r = self.r
        k = r.randrange(8)
        p = P32 if w == 32 else P64
        if k < 3:
            return r.choice(p)
        if k == 3:
            return r.getrandbits(r.randrange(1, w + 1))
        if k == 4:
            return (r.choice(p) + r.randrange(-3, 4)) & ((1 << w) - 1)
        return r.getrandbits(w)

    def typed(self, t):
        return self.val(32 if t == "i32" else 64)


def assemble(wat: str) -> bytes:
    b, _, errs, _ = wasm.read_body([(i + 1, l) for i, l in enumerate(wat.split("\n"))])
    if errs:
        raise SystemExit(f"gen: does not read: {errs[:3]}\n{wat[:2000]}")
    return b


def lean_module(b: bytes) -> dict:
    """The module as the model takes it (WasmDiff.lean): types, functions with body bytes, memory limits, globals."""
    m = wasm.decode(b)
    types = [[list(f.v[0]), list(f.v[1])] for f in m.of("type")]
    if m.of("import"):
        raise ValueError("imports")
    mems = m.of("memory")
    lo, hi = (mems[0].v if mems else (0, 0))
    funcs = []
    for f in m.funcs():
        body = b"".join(i.raw or wasm.enc(i) for i in f.body) + (f.rest if f.rest is not None else b"\x0b")
        funcs.append({"type": f.type, "locals": list(f.locals), "body": body.hex()})
    glob = []
    for g in m.of("global"):
        t, _, e = g.v
        ins = e[0] if len(e) == 1 else None
        if ins is None or not ins.op.name.endswith(".const"):
            raise ValueError("global init")
        v = ins.imm[0] & (M32 if t in ("i32", "f32") else M64)
        glob.append([t, str(v)])
    exports = {f.v[0].decode(): f.v[2] for f in m.of("export") if f.v[1] == 0}
    return {"types": types, "funcs": funcs, "min": lo, "max": hi if hi is not None else 65536, "globals": glob,
            "exports": exports, "data": [[d.v[2][0].imm[0], d.v[3].hex()] for d in m.of("data") if d.v[0] == 0]}


def with_exports(b: bytes) -> bytes:
    """The module with every function exported as f<index> and its memory as "memory", for the engines' drivers."""
    m = wasm.decode(b)
    have = {f.v[0] for f in m.of("export")}
    new = [wasm.Field("export", (f"f{i}".encode(), 0, i)) for i in range(len(m.funcs()))]
    if m.of("memory") and b"memory" not in have:
        new.append(wasm.Field("export", (b"memory", 2, 0)))
    at = max((k for k, f in enumerate(m.fields) if not isinstance(f, wasm.Func) and f.kind in ("type", "import", "table", "memory", "global", "export")), default=-1)
    m.fields[at + 1:at + 1] = new
    return wasm.encode(m)


class Out:
    def __init__(self, stream, shard=None):
        self.s, self.n, self.shard = stream, 0, shard

    def module(self, family, subjects, wat, cases, writes=False, fresh=False):
        self.n += 1
        if self.shard and (self.n - 1) % self.shard[1] != self.shard[0]:
            return
        b = with_exports(assemble(wat))
        self.s.write(json.dumps({"id": f"{family}-{self.n}", "family": family, "subjects": subjects, "wasm": b.hex(),
                                 "lean": lean_module(b), "writes": writes, "fresh": fresh, "cases": cases}) + "\n")


def case(f, args, win=None, glob=None):
    return {"f": f, "args": [[t, str(v)] for t, v in args], "win": win, "glob": glob}


def chunks(xs, k):
    for i in range(0, len(xs), k):
        yield xs[i:i + k]


# ------------------------------------------------------------------------------------------------ families
def fam_unop(out, r, n, only):
    for name, (ti, to) in UNOPS.items():
        if only and name not in only:
            continue
        w = 32 if ti == "i32" else 64
        vals = (P32 if w == 32 else P64) + [r.val(w) for _ in range(n)]
        wat = f"(module (func (param {ti}) (result {to}) local.get 0 {name}))"
        for cs in chunks(vals, 4096):
            out.module("unop", [name], wat, [case(0, [(ti, v)]) for v in cs])


def fam_binop(out, r, n, only):
    for name, (ti, to) in BINOPS.items():
        if only and name not in only:
            continue
        w = 32 if ti == "i32" else 64
        p = P32 if w == 32 else P64
        edge = [(a, b) for a in p[::3] for b in p[::3]] if w == 64 else [(a, b) for a in p[::2] for b in p[::2]]
        rnd = [(r.val(w), r.val(w)) for _ in range(n)]
        wat = f"(module (func (param {ti} {ti}) (result {to}) local.get 0 local.get 1 {name}))"
        for cs in chunks(edge + rnd, 4096):
            out.module("binop", [name], wat, [case(0, [(ti, a), (ti, b)]) for a, b in cs])


def fam_const(out, r, n, only, kinds=("i32", "i64")):
    for t in kinds:
        name = f"{t}.const"
        if only and name not in only:
            continue
        w = 32 if t == "i32" else 64
        p = P32 if w == 32 else P64
        vals = p + [r.val(w) for _ in range(n)]
        for mod in chunks(vals, 16 * 64):
            funcs = []
            for fv in chunks(mod, 16):
                if t == "f64":
                    lits = " ".join(f"f64.const {wasm.fnum(v, 64)}" for v in fv)       # exact bits, NaN payloads too
                else:
                    sgn = lambda v: v - (1 << w) if v >> (w - 1) else v
                    lits = " ".join(f"{t}.const {sgn(v)}" for v in fv)
                funcs.append(f"(func (result {' '.join([t] * len(fv))}) {lits})")
            out.module("const", [name], "(module " + "\n".join(funcs) + ")", [case(i, []) for i in range(len(funcs))])


def fam_locals(out, r, n, only):
    if only and not ({"local.get", "local.set"} & set(only)):
        return
    per = 64
    for _ in range(-(-n // (per * 8))):
        funcs, cases = [], []
        for fi in range(per):
            params = [r.r.choice(("i32", "i64")) for _ in range(r.r.randrange(1, 5))]
            locs = [r.r.choice(("i32", "i64")) for _ in range(r.r.randrange(0, 6))]
            allv = params + locs
            body = []
            for _ in range(r.r.randrange(1, 12)):            # moves between slots of one type
                src = r.r.randrange(len(allv))
                same = [j for j, t in enumerate(allv) if t == allv[src]]
                body.append(f"local.get {src} local.set {r.r.choice(same)}")
            res = [r.r.randrange(len(allv)) for _ in range(r.r.randrange(1, 5))]
            body.append(" ".join(f"local.get {j}" for j in res))
            funcs.append(f"(func (param {' '.join(params)}) (result {' '.join(allv[j] for j in res)})"
                         f"{' (local ' + ' '.join(locs) + ')' if locs else ''} {' '.join(body)})")
            for _ in range(8):
                cases.append(case(fi, [(t, r.typed(t)) for t in params]))
        out.module("locals", ["local.get", "local.set"], "(module " + "\n".join(funcs) + ")", cases)


def fam_globals(out, r, n, only):
    if only and not ({"global.get", "global.set"} & set(only)):
        return
    gts = ["i32", "i64", "i32", "i64", "i32", "i64"]
    per = 64
    for _ in range(-(-n // (per * 8))):
        funcs, cases = [], []
        for fi in range(per):
            body = []
            for _ in range(r.r.randrange(1, 8)):
                k = r.r.randrange(3)
                src = r.r.randrange(len(gts))
                dsts = [j for j, t in enumerate(gts) if t == gts[src]]
                if k == 0:
                    body.append(f"global.get {src} global.set {r.r.choice(dsts)}")
                elif k == 1:
                    body.append(f"local.get {0 if gts[src] == 'i32' else 1} global.set {src}")
                else:
                    body.append(f"global.get {src} local.set {0 if gts[src] == 'i32' else 1}")
            body.append("local.get 0 local.get 1 global.get 0 global.get 1")
            funcs.append(f"(func (param i32 i64) (result i32 i64 i32 i64) {' '.join(body)})")
            for _ in range(8):
                cases.append(case(fi, [("i32", r.val(32)), ("i64", r.val(64))],
                                  glob=[[t, str(r.typed(t))] for t in gts]))
        gl = "\n".join(f'(global (export "g{j}") (mut {t}) {t}.const 0)' for j, t in enumerate(gts))
        out.module("globals", ["global.get", "global.set"], "(module " + gl + "\n" + "\n".join(funcs) + ")", cases)


def fam_select(out, r, n, only):
    if only and "select" not in only:
        return
    for t in ("i32", "i64"):
        conds = [0, 1, 2, M32, 1 << 31, 0x100] + [r.val(32) if r.r.random() < 0.5 else r.r.choice((0, 1)) for _ in range(n // 2)]
        wat = f"(module (func (param {t} {t} i32) (result {t}) local.get 0 local.get 1 local.get 2 select))"
        for cs in chunks(conds, 4096):
            out.module("select", ["select"], wat, [case(0, [(t, r.typed(t)), (t, r.typed(t)), ("i32", c)]) for c in cs])


def window_near(r, ea, size, span=64):
    """A random window holding [ea, ea + size) where it is in memory, else near the end of memory."""
    lo = max(0, min(ea - r.r.randrange(0, 24), PAGE - span)) if ea < PAGE else PAGE - span
    return [lo, bytes(r.r.getrandbits(8) for _ in range(span)).hex()]


def mem_cases(r, n, offsets, size, mk_args):
    """(function index, args, window) for loads and stores: in bounds mostly, around the end of memory, far out."""
    out = []
    for i in range(n):
        fi = r.r.randrange(len(offsets))
        off = offsets[fi]
        k = r.r.randrange(10)
        if k < 6:
            ea = r.r.randrange(0, PAGE - size + 1)
        elif k < 9:
            ea = PAGE - size + r.r.randrange(-3, 4)               # the last bytes of memory and just past them
        else:
            ea = r.r.choice((PAGE, PAGE + 1, 1 << 32, (1 << 32) + 7, r.r.getrandbits(33)))
        addr = (ea - off) % (1 << 32) if r.r.random() < 0.9 else r.val(32)
        ea = addr + off
        out.append((fi, mk_args(addr), window_near(r, ea, size)))
    return out


def fam_load(out, r, n, only):
    for name, (t, size, nat) in LOADS.items():
        if only and name not in only:
            continue
        offs = OFFSETS + [r.r.randrange(0, 70000) for _ in range(11)]
        funcs = [f"(func (param i32) (result {t}) local.get 0 {name} offset={o} align={1 << r.r.randrange(nat + 1)})" for o in offs]
        cs = mem_cases(r, n + len(offs) * 50, offs, size, lambda a: [("i32", a)])
        for part in chunks(cs, 4096):
            out.module("load", [name], "(module (memory 1)\n" + "\n".join(funcs) + ")",
                       [case(fi, args, win) for fi, args, win in part])


def fam_store(out, r, n, only):
    for name, (t, size, nat) in STORES.items():
        if only and name not in only:
            continue
        offs = OFFSETS + [r.r.randrange(0, 70000) for _ in range(11)]
        funcs = [f"(func (param i32 {t}) local.get 0 local.get 1 {name} offset={o} align={1 << r.r.randrange(nat + 1)})" for o in offs]
        cs = mem_cases(r, n + len(offs) * 50, offs, size, lambda a: [("i32", a), (t, r.typed(t))])
        for part in chunks(cs, 4096):
            out.module("store", [name], "(module (memory 1)\n" + "\n".join(funcs) + ")",
                       [case(fi, args, win) for fi, args, win in part], writes=True)


def fam_grow(out, r, n, only):
    if only and not ({"memory.grow", "memory.size"} & set(only)):
        return
    wat = ("(module (memory 1 4)\n(func (param i32) (result i32 i32) local.get 0 memory.grow memory.size)\n"
           "(func (result i32) memory.size)\n"
           "(func (param i32 i32) (result i32 i32) local.get 0 memory.grow drop0 local.get 1 memory.grow memory.size))")
    wat = wat.replace(" drop0", " local.set 0")
    deltas = list(range(0, 8)) + [M32, 1 << 31, 65536, 65535] + [r.val(32) if r.r.random() < 0.2 else r.r.randrange(6) for _ in range(n)]
    cases = []
    for d in deltas:
        k = r.r.randrange(4)
        if k == 0:
            cases.append(case(1, [], window_near(r, r.r.randrange(PAGE), 1)))
        elif k == 1:
            cases.append(case(2, [("i32", d), ("i32", r.r.randrange(5))], window_near(r, r.r.randrange(PAGE), 1)))
        else:
            cases.append(case(0, [("i32", d)], window_near(r, r.r.randrange(PAGE), 1)))
    for part in chunks(cases, 2048):
        out.module("grow", ["memory.grow", "memory.size"], wat, part, fresh=True)


def fam_bulk(out, r, n, only):
    for name in ("memory.copy", "memory.fill"):
        if only and name not in only:
            continue
        wat = f"(module (memory 1) (func (param i32 i32 i32) local.get 0 local.get 1 local.get 2 {name}))"
        cs = []
        for _ in range(n):
            base = r.r.choice((0, 1000, PAGE - 1024, r.r.randrange(PAGE - 1024)))
            win = [base, bytes(r.r.getrandbits(8) for _ in range(1024)).hex()]
            k = r.r.randrange(10)
            ln = r.r.choice((0, 1, 2, 3, 7, 8, 16, 17, 64, 100, 512, 1000, 1024)) if k < 8 else r.val(32)
            def pos():
                j = r.r.randrange(6)
                if j < 3:
                    return base + r.r.randrange(0, 1024)
                if j == 3:
                    return PAGE - r.r.randrange(0, 1100)
                if j == 4:
                    return PAGE + r.r.randrange(0, 3)
                return r.val(32)
            d = pos()
            s = pos() if name == "memory.copy" else r.val(32)
            if name == "memory.copy" and r.r.random() < 0.3:
                s = (d + r.r.randrange(-40, 41)) % (1 << 32)       # overlapping, both directions
            cs.append(case(0, [("i32", d % (1 << 32)), ("i32", s % (1 << 32)), ("i32", ln)], win))
        for part in chunks(cs, 1024):
            out.module("bulk", [name], wat, part, writes=True)


# ------------------------------------------------------------------------------------------------ control
class Prog:
    """A random structured function body of i32 code. Labels: (kind, arity); branches only to block and if labels
    (a loop is entered again only through its own counter), so every program ends."""

    def __init__(self, r, nparams, nlocals, callees):
        self.r, self.np, self.nl, self.callees = r, nparams, nlocals, callees     # callees: [(index, nparams)]
        self.used = set()

    def expr(self, depth=0):
        r = self.r.r
        k = r.randrange(10 if depth < 3 else 3)
        if k == 0:
            return f"i32.const {r.choice((0, 1, 2, -1, 7, 100, 0x7fffffff, -0x80000000, r.randrange(-1000, 1000)))}"
        if k < 3:
            return f"local.get {r.randrange(self.np + self.nl)}"
        if k < 6:
            op = r.choice(("i32.add", "i32.sub", "i32.mul", "i32.and", "i32.or", "i32.shl", "i32.shr_u", "i32.eq",
                           "i32.lt_s", "i32.gt_u"))
            return f"{self.expr(depth + 1)} {self.expr(depth + 1)} {op}"
        if k == 6:
            self.used.add("select")
            return f"{self.expr(depth + 1)} {self.expr(depth + 1)} {self.expr(depth + 1)} select"
        if k == 7 and self.callees:
            g, n = r.choice(self.callees)
            self.used.add("call")
            return " ".join(self.expr(depth + 1) for _ in range(n)) + f" call {g}"
        if k == 8:
            return f"{self.expr(depth + 1)} i32.eqz"
        return f"local.get {r.randrange(self.np + self.nl)}"

    def stmts(self, labels, depth, last_free=True):
        r = self.r.r
        out = []
        for i in range(r.randrange(1, 4 if depth < 3 else 2)):
            out.append(self.stmt(labels, depth, any(k == "loop" for k, _ in labels)))
        if last_free and r.random() < 0.35:
            out.append(self.exit(labels))
        return " ".join(out)

    def exit(self, labels):
        """A last statement that leaves: br, br_if (then falls through), br_table, return or unreachable."""
        r = self.r.r
        k = r.randrange(10)
        targets = [d for d, (kind, ar) in enumerate(labels) if kind != "loop"]
        if k == 0:
            self.used.add("unreachable")
            return "unreachable"
        if k == 1:
            self.used.add("return")
            return f"{self.expr()} return"
        if not targets:
            return ""
        d = r.choice(targets)
        arity = labels[d][1]
        val = f"{self.expr()} " if arity else ""
        if k < 5:
            self.used.add("br")
            return f"{val}br {d}"
        if k < 8:
            self.used.add("br_if")
            same = [t for t in targets if labels[t][1] == arity]
            tail = f" local.set {self.np + self.nl - 1}" if arity else ""      # the scratch local takes the value left
            return f"{val}{self.expr()} br_if {r.choice(same)}{tail}"
        same = [t for t in targets if labels[t][1] == arity]
        self.used.add("br_table")
        ls = " ".join(str(r.choice(same)) for _ in range(r.randrange(0, 6)))
        return f"{val}{self.expr()} br_table {ls} {r.choice(same)}".replace("  ", " ")

    def stmt(self, labels, depth, in_loop):
        r = self.r.r
        k = r.randrange(9 if depth < 4 else 2)
        x = r.randrange(self.np + self.nl - 2)              # never the loop counter or the scratch local
        if k < 2:
            return f"{self.expr()} local.set {x}"
        if k < 4:
            self.used.add("block")
            res = r.random() < 0.5
            inner = self.stmts([("block", 1 if res else 0)] + labels, depth + 1)
            if res:
                return f"block (result i32) {inner} {self.expr()} end local.set {x}"
            return f"block {inner} end"
        if k < 6:
            self.used.add("if")
            res = r.random() < 0.5
            lab = [("if", 1 if res else 0)] + labels
            a = self.stmts(lab, depth + 1)
            if res:
                b = self.stmts(lab, depth + 1)
                self.used.add("else")
                return f"{self.expr()} if (result i32) {a} {self.expr()} else {b} {self.expr()} end local.set {x}"
            if r.random() < 0.5:
                self.used.add("else")
                return f"{self.expr()} if {a} else {self.stmts(lab, depth + 1)} end"
            return f"{self.expr()} if {a} end"
        if k < 7 and not in_loop:                           # no loop inside a loop: one counter, which nothing else sets
            self.used.add("loop")
            c = self.np + self.nl - 2                       # the loop counter: a local of its own
            body = self.stmts([("loop", 0)] + labels, depth + 1, last_free=False)
            return (f"i32.const {r.randrange(1, 4)} local.set {c} loop {body} local.get {c} i32.const 1 i32.sub "
                    f"local.set {c} local.get {c} br_if 0 end")
        if k < 8 and depth < 3:
            self.used.add("block")
            return f"block {self.stmts([('block', 0)] + labels, depth + 1)} end"
        return f"{self.expr()} local.set {x}"


def fam_control(out, r, n, only):
    want = {"block", "loop", "if", "else", "end", "br", "br_if", "br_table", "return", "call", "unreachable"}
    if only and not (want & set(only)):
        return
    per, calls = 4, 6
    cnt = {k: 0 for k in want}
    loops = 0
    while min(cnt.values()) < n and loops < 50 * n:          # until every control instruction has n cases
        loops += 1
        funcs, cases, used, nps = [], [], set(), []
        for fi in range(per):
            np_ = r.r.randrange(1, 4)
            nl = 3 + r.r.randrange(0, 3)                    # the last two locals: the loop counter, the scratch
            p = Prog(r, np_, nl, [(g, nps[g]) for g in range(fi)])     # a function calls only those before it
            body = p.stmts([], 0) + f" {p.expr()}"
            used |= p.used
            funcs.append(f"(func (param {' '.join(['i32'] * np_)}) (result i32) (local {' '.join(['i32'] * nl)}) {body})")
            nps.append(np_)
        for _ in range(calls):
            fi = r.r.randrange(per)
            cases.append(case(fi, [("i32", r.val(32)) for _ in range(nps[fi])]))
        for k in used | {"end"}:
            if k in cnt:
                cnt[k] += len(cases)
        out.module("control", sorted(used | {"end", "local.get", "local.set", "i32.const"}), "(module " + "\n".join(funcs) + ")", cases)
    # the ladder: which label br_table takes is visible in the result
    for _ in range(max(1, n // 400)):
        funcs = []
        for fi in range(16):
            k = r.r.randrange(1, 9)
            ls = " ".join(str(r.r.randrange(0, k + 1)) for _ in range(r.r.randrange(0, 10)))
            body = "block (result i32) " * k + f"i32.const 1000 local.get 0 br_table {ls} {r.r.randrange(0, k + 1)}"
            for j in range(k):
                body += f" end i32.const {10 ** (j % 6) + j} i32.add"
            funcs.append(f"(func (param i32) (result i32) {body})")
        cs = [case(r.r.randrange(16), [("i32", r.r.choice((0, 1, 2, 3, 4, 5, 8, 9, 100, M32, r.val(32))))]) for _ in range(400)]
        out.module("control", ["br_table", "block", "end"], "(module " + "\n".join(funcs) + ")", cs)


# ------------------------------------------------------------------------------------------------ simd (phase 2)
BYTE_POOL = [0, 1, 0x7F, 0x80, 0x81, 0xFE, 0xFF, 0x20, 0x22, 0x5C, 0xED, 0xF0, 0xC0, 0xBF, 0x40, 0x3F]


def vbytes(r, n=16):
    k = r.r.randrange(4)
    if k == 0:
        return bytes(r.r.choice(BYTE_POOL) for _ in range(n))
    if k == 1:
        return bytes([r.r.choice(BYTE_POOL)] * n)
    return bytes(r.r.getrandbits(8) if r.r.random() < 0.6 else r.r.choice(BYTE_POOL) for _ in range(n))


def fam_simd(out, r, n, only):
    want = set(PHASE2)
    if only and not (want & set(only)):
        return
    # lane-wise operators: a at base, b at base + 16, the result stored at base + 32 (or returned as an i32)
    for name in ("i8x16.eq", "i8x16.lt_s", "i8x16.lt_u", "i8x16.ge_u", "v128.or", "v128.any_true", "i8x16.bitmask"):
        if only and name not in only:
            continue
        if name in ("v128.any_true", "i8x16.bitmask"):
            wat = f"(module (memory 1) (func (param i32) (result i32) local.get 0 v128.load {name}))"
        else:
            wat = (f"(module (memory 1) (func (param i32) local.get 0 local.get 0 v128.load local.get 0 v128.load offset=16 "
                   f"{name} v128.store offset=32))")
        cs = []
        for i in range(n + 2000):
            base = r.r.randrange(0, PAGE - 48)
            a = vbytes(r)
            b = bytes(a[j] if r.r.random() < 0.3 else x for j, x in enumerate(vbytes(r)))      # equal lanes are likely
            if i < 256:                                                                        # edge: every byte against
                a = bytes([i] * 16)                                                            # the pool, lane by lane
                b = bytes(BYTE_POOL)
            win = [base, (a + b + bytes(16)).hex()]
            cs.append(case(0, [("i32", base)], win))
        for part in chunks(cs, 4096):
            out.module("simd", [name, "v128.load"] + ([] if "any" in name or "bitmask" in name else ["v128.store"]), wat, part,
                       writes=name not in ("v128.any_true", "i8x16.bitmask"))
    # loads and stores at edge and random offsets, in bounds and around the end of memory: v128.load copies through
    # v128.store at a fixed place, and the other way round
    if not only or {"v128.load", "v128.store"} & set(only):
        offs = OFFSETS + [r.r.randrange(0, 70000) for _ in range(11)]
        for which in ("load", "store"):
            if which == "load":
                funcs = [f"(func (param i32 i32) local.get 1 local.get 0 v128.load offset={o} align={1 << r.r.randrange(5)} v128.store)" for o in offs]
            else:
                funcs = [f"(func (param i32 i32) local.get 0 local.get 1 v128.load v128.store offset={o} align={1 << r.r.randrange(5)})" for o in offs]
            cs = []
            for fi, args, win in mem_cases(r, n + len(offs) * 50, offs, 16, lambda a: [("i32", a)]):
                fixed = win[0] + 48 if win[0] + 64 <= PAGE else win[0]                         # in the window
                cs.append(case(fi, args + [("i32", fixed)], win))
            for part in chunks(cs, 4096):
                out.module("simd", ["v128.load", "v128.store"], "(module (memory 1)\n" + "\n".join(funcs) + ")", part, writes=True)
    if not only or "v128.const" in only:
        vals = [bytes([x] * 16) for x in BYTE_POOL] + [vbytes(r) for _ in range(n)]
        for mod in chunks(vals, 16 * 64):
            funcs = []
            for fv in chunks(mod, 16):
                body = " ".join(f"local.get 0 v128.const i32x4 {' '.join(hex(w) for w in struct.unpack('<4I', v))} v128.store offset={16 * j}"
                                for j, v in enumerate(fv))
                funcs.append(f"(func (param i32) {body})")
            out.module("const", ["v128.const", "v128.store"], "(module (memory 1)\n" + "\n".join(funcs) + ")",
                       [case(i, [("i32", 1024)], [1024, bytes(256).hex()]) for i in range(len(funcs))], writes=True)


# ------------------------------------------------------------------------------------------------ floats (phase 3)
def f64pool():
    import math
    b = lambda x: struct.unpack("<Q", struct.pack("<d", x))[0]
    vs = {0, 1 << 63, b(1.0), b(-1.0), b(0.5), b(-0.5), b(0.999999), b(-0.999999), b(1.5), b(2.5), b(-1.5), b(1e300),
          b(math.inf), b(-math.inf), 0x7FF8000000000000, 0xFFF8000000000000, 0x7FF0000000000001, 0x7FF4000000000000,
          0x7FFFFFFFFFFFFFFF, 0xFFF0000000000001, 1, 0x000FFFFFFFFFFFFF, 0x0010000000000000, 0x8000000000000001,
          0x7FEFFFFFFFFFFFFF, 0xFFEFFFFFFFFFFFFF, b(2.0 ** 52), b(2.0 ** 53), b(2.0 ** 63), b(2.0 ** 64), b(-(2.0 ** 63))}
    for x in (2.0 ** 52, 2.0 ** 53, 2.0 ** 63, 2.0 ** 64, 1.0, 0.5, 4503599627370495.5, 1e16, 1e19, 1.8446744073709552e19):
        for d in (-3, -2, -1, 1, 2, 3):
            vs.add((b(x) + d) & M64)
            vs.add((b(-x) + d) & M64)
    return sorted(vs)


FP = None


def fval(r):
    global FP
    FP = FP or f64pool()
    k = r.r.randrange(6)
    if k < 2:
        return r.r.choice(FP)
    if k == 2:                                  # a random value of a random size, either sign
        return (r.r.getrandbits(1) << 63) | (r.r.randrange(0, 2047) << 52) | r.r.getrandbits(52)
    if k == 3:                                  # around integers and the conversion's edges
        import math
        x = r.r.choice((1.0, 2.0 ** 52, 2.0 ** 63, 2.0 ** 64, 1e10)) * r.r.uniform(-1.5, 1.5)
        return struct.unpack("<Q", struct.pack("<d", x))[0]
    return r.r.getrandbits(64)


def fam_float(out, r, n, only):
    shapes = {
        "f64.reinterpret_i64": ("(param i64) (result f64) local.get 0 f64.reinterpret_i64", 1),
        "f64.trunc": ("(param i64) (result f64) local.get 0 f64.reinterpret_i64 f64.trunc", 1),
        "i64.trunc_f64_u": ("(param i64) (result i64) local.get 0 f64.reinterpret_i64 i64.trunc_f64_u", 1),
        "f64.eq": ("(param i64 i64) (result i32) local.get 0 f64.reinterpret_i64 local.get 1 f64.reinterpret_i64 f64.eq", 2),
        "f64.lt": ("(param i64 i64) (result i32) local.get 0 f64.reinterpret_i64 local.get 1 f64.reinterpret_i64 f64.lt", 2),
    }
    for name, (sig, k) in shapes.items():
        if only and name not in only:
            continue
        global FP
        FP = FP or f64pool()
        edge = [(a,) for a in FP] if k == 1 else [(a, b) for a in FP for b in FP[::2]]
        rnd = []
        for _ in range(n):
            a = fval(r)
            rnd.append((a,) if k == 1 else (a, a if r.r.random() < 0.1 else (a ^ (1 << 63)) if r.r.random() < 0.1 else fval(r)))
        subj = list(dict.fromkeys([name, "f64.reinterpret_i64"]))
        for part in chunks(edge + rnd, 4096):
            out.module("float", subj, f"(module (func {sig}))", [case(0, [("i64", v) for v in vs]) for vs in part])
    if not only or "f64.const" in only:
        fam_const(out, r, n, only, kinds=("f64",))


# ------------------------------------------------------------------------------------------------ main
FAMILIES = {1: [fam_unop, fam_binop, fam_const, fam_locals, fam_globals, fam_select, fam_load, fam_store, fam_grow, fam_bulk,
                fam_control], 2: [fam_simd], 3: [fam_float]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", default="1")
    ap.add_argument("-n", type=int, default=100000)
    ap.add_argument("--seed", default="wasm-difftest-1")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--shard", nargs=2, type=int)
    a = ap.parse_args()
    out = Out(sys.stdout, tuple(a.shard) if a.shard else None)
    phases = [1, 2, 3] if a.phase == "all" else [int(a.phase)]
    for ph in phases:
        for fam in FAMILIES.get(ph, []):
            fam(out, R(f"{a.seed}:{fam.__name__}"), a.n, a.only)


if __name__ == "__main__":
    main()
