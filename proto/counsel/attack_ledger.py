"""Attack 4: what the ledger claims vs the frozen build.

  H  every ledger hash vs ilk.cell_hash of the frozen .ilk (the binding rule)
  B  the binding the ledger implies vs the aliases in the frozen libmayaz.so
  X  a rebuild from the frozen .ilk (same gcc flags as ilk.write_build) vs the frozen .so, function by function
  R  a replay of every rand evidence line with the checker's own code and seeds, against the frozen .so;
     and the cases those seeds actually drew (what "rand N" covered of each domain)
  N  the exhaustive counts
  T  the bud rows for decide: "c99" vs "bound"
Nothing here writes outside proto/counsel/ (the rebuild goes to counsel/rebuild/).

Run: taskset -c 5 ../.venv-ref/bin/python -I attack_ledger.py
"""
import ctypes
import itertools
import json
import random
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import counsel_common as cc
import ilk  # read-only use: parse, cell_hash, binding, extract, run_cell, parse_ev

prog = ilk.parse(cc.FROZEN / "mayaz.ilk")
led = json.loads((cc.FROZEN / "ledger.json").read_text())


def hashes():
    print("==== H: ledger hash vs cell_hash(frozen .ilk)")
    bad = 0
    for key, rec in led["cells"].items():
        col, tier = key.split("/")
        h = ilk.cell_hash(prog.col(col), tier)
        ok = h == rec.get("hash")
        bad += not ok
        print(f"  {key:18s} ledger {rec.get('hash')} frozen {h} {'ok' if ok else 'MISMATCH'}")
    print(f"  mismatches: {bad}")


def nm_addr():
    out = subprocess.run(["nm", "-D", "--defined-only", str(cc.LIB_PATH)], capture_output=True, text=True).stdout
    return {l.split()[2]: int(l.split()[0], 16) for l in out.splitlines() if " T " in l}


def binding():
    print("==== B: binding implied by the ledger vs aliases in the frozen .so")
    want = ilk.binding(prog, led)
    addr = nm_addr()
    for c in prog.columns:
        if c.name.startswith("_"):
            continue
        actual = [t for t in ilk.MACHINE if addr.get(f"ilk_{c.name}__{t}") == addr.get(f"ilk_{c.name}")]
        print(f"  ilk_{c.name:12s} ledger -> {want.get(c.name, 'UNBOUND'):6s} .so alias -> {actual}")


def disasm(lib):
    out = subprocess.run(["objdump", "-d", "--no-show-raw-insn", str(lib)], capture_output=True, text=True).stdout
    funcs, cur = {}, None
    for line in out.splitlines():
        m = re.match(r"^[0-9a-f]+ <([^>]+)>:", line)
        if m:
            cur = m.group(1)
            funcs[cur] = []
        elif cur and "\t" in line:
            ins = line.split("\t", 1)[1].strip()
            ins = re.sub(r"\b[0-9a-f]{3,} <", "<", ins)          # branch targets: compare symbolically
            ins = re.sub(r"#?0x[0-9a-f]+\s*<", "<", ins)
            funcs[cur].append(ins)
    return funcs


def rebuild():
    print("==== X: rebuild from the frozen .ilk (gcc -O2 -march=armv8.4-a+fp16 -ffp-contract=off -fno-math-errno) vs frozen .so")
    bd = cc.COUNSEL / "rebuild"
    bd.mkdir(exist_ok=True)
    bind = ilk.binding(prog, led)
    full = {c.name: bind.get(c.name) or "c99" for c in prog.columns if not c.name.startswith("_")}
    c_src = ilk.extract(prog, "c99") + "\n/* the binding */\n"
    s_src = ilk.extract(prog, "t8103") + "\n// the binding\n"
    for c in prog.columns:
        if c.name.startswith("_"):
            continue
        if full[c.name] == "c99":
            c_src += f'{ilk.c_ret(c)} ilk_{c.name}({ilk.c_params(c)}) __attribute__((alias("ilk_{c.name}__c99")));\n'
        else:
            s_src += f".globl ilk_{c.name}\n.set ilk_{c.name}, ilk_{c.name}__{full[c.name]}\n"
    (bd / "c99.c").write_text(c_src)
    (bd / "t8103.s").write_text(s_src)
    lib = bd / "libmayaz.so"
    flags = ["gcc", "-O2", "-march=armv8.4-a+fp16", "-ffp-contract=off", "-fno-math-errno", "-shared", "-fPIC"]
    r = subprocess.run(flags + ["-o", str(lib), str(bd / "c99.c"), str(bd / "t8103.s"), "-lm"], capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2000:])
        return
    a, b = disasm(cc.LIB_PATH), disasm(lib)
    names = sorted(n for n in a if n.startswith("ilk_"))
    diff = [n for n in names if a[n] != b.get(n)]
    print(f"  {len(names)} ilk_ functions compared; differing: {diff or 'none'}")
    # an all-c99 build, to time a real portable decide (the ledger's 'c99' decide row is not one: see T)
    c_all = ilk.extract(prog, "c99") + "\n" + "".join(
        f'{ilk.c_ret(c)} ilk_{c.name}({ilk.c_params(c)}) __attribute__((alias("ilk_{c.name}__c99")));\n'
        for c in prog.columns if not c.name.startswith("_"))
    (bd / "allc99.c").write_text(c_all)
    r = subprocess.run(flags + ["-o", str(bd / "liballc99.so"), str(bd / "allc99.c"), "-lm"], capture_output=True, text=True)
    print(f"  all-c99 build: {'ok' if not r.returncode else r.stderr[-500:]}")


def replay():
    print("==== R: replay every rand evidence line (checker code, checker seeds) on the frozen .so; cases drawn")
    lib = ctypes.CDLL(str(cc.LIB_PATH))
    ns = ilk.law_namespace()
    for c in prog.columns:
        if c.name.startswith("_"):
            continue
        evs = ilk.parse_ev(c.cell("ev"))
        for tier in ilk.MACHINE:
            if ilk.resolve(c, tier) != tier:
                continue
            for i, ev in enumerate(evs):
                if not ev["kind"].startswith("rand"):
                    continue
                n, w, f = ilk.run_cell(lib, c, tier, ev, ns, seed=1000 + i)
                print(f"  {c.name}/{tier:5s} ev{i}: {n} cases, worst excess {w:+.2e}, fails {f[:1]}")
    # what the seeds drew (only the python-random choices: shapes, strides, null/alias), per column
    for c in prog.columns:
        if c.name.startswith("_"):
            continue
        for i, ev in enumerate(ilk.parse_ev(c.cell("ev"))):
            m = re.match(r"rand\s+(\d+)", ev["kind"])
            if not m:
                continue
            pyr = random.Random(1000 + i)
            enum, arrsrc = {}, {}
            for d in ev["domain"]:
                if "∈" in d:
                    k, v = d.split("∈")
                    items = [x.strip() for x in v.strip().strip("{}").split(",")]
                    if any(p.name == k.strip() and p.kind != "int" for p in c.sig):
                        arrsrc[k.strip()] = items
                    else:
                        enum[k.strip()] = items
            drawn = []
            for _ in range(int(m.group(1))):
                ints = {k: pyr.choice(v) for k, v in enum.items()}
                for p in c.sig:
                    if p.kind != "int" and p.name in arrsrc:
                        ints[p.name] = pyr.choice(arrsrc[p.name])
                drawn.append(tuple(ints.items()))
            keys = list(enum) + [p.name for p in c.sig if p.kind != "int" and p.name in arrsrc]
            space = list(itertools.product(*[(enum.get(k) or arrsrc.get(k)) for k in keys]))
            seen = set(tuple(v for _, v in d) for d in drawn)
            unseen_vals = {k: sorted(set(enum.get(k) or arrsrc.get(k)) - {dict(d)[k] for d in drawn}) for k in keys}
            unseen_vals = {k: v for k, v in unseen_vals.items() if v}
            print(f"  {c.name} ev{i}: {len(seen)} distinct of {len(space)} combinations of {keys}; "
                  f"values never drawn: {unseen_vals or 'none'}")
            if c.name == "gemm" and i == 0:
                for d in sorted(seen):
                    print("     ", dict(zip(keys, d)))


def counts():
    print("==== N: exhaustive counts")
    for lo, hi, claim, name in ((-87.33654, 0.0, 1118743641, "expneg"), (-10000.0, 10000.0, 2352513026, "gelu")):
        n = 0
        for start in range(0, 1 << 32, 1 << 26):
            x = np.arange(start, start + (1 << 26), dtype=np.uint64).astype(np.uint32).view(np.float32)
            with np.errstate(invalid="ignore"):
                n += int((np.isfinite(x) & (x >= np.float32(lo)) & (x <= np.float32(hi))).sum())
        # the checker compares in float64 with the float64 bound
        print(f"  {name} [{lo}, {hi}]: {n} float32 values (ledger cases {claim}) {'ok' if n == claim else 'differs'}")


def timing():
    print("==== T: the ledger's decide bud rows ('c99' vs 'bound')")
    addr = nm_addr()
    print(f"  ilk_decide__c99 at {addr['ilk_decide__c99']:#x}, ilk_decide at {addr['ilk_decide']:#x}: "
          f"{'the same function' if addr['ilk_decide__c99'] == addr['ilk_decide'] else 'different'}")
    it = {i["id"]: i for i in cc.items()}["synthetic/020"]
    rows = {}
    for label, path in (("frozen .so (bound)", cc.LIB_PATH), ("all-c99 rebuild", cc.COUNSEL / "rebuild" / "liballc99.so")):
        if not Path(path).exists():
            continue
        mz = cc.boundary()
        m = mz.Model(path, cc.WEIGHTS)
        m.logits(it)
        ts = []
        reps = 9 if "bound" in label else 3
        for _ in range(reps):
            t0 = time.perf_counter()
            m.logits(it)
            ts.append(time.perf_counter() - t0)
        m.close()
        rows[label] = float(np.median(ts)) * 1e6
        print(f"  decide synthetic/020 (565 tok) via {label:20s}: median {rows[label]:10.0f} µs")
    print(f"  ledger: c99 {led['bud']['decide synthetic/020 (565 tok)']['us']['c99']} µs, "
          f"bound {led['bud']['decide synthetic/020 (565 tok)']['us']['bound']} µs")


if __name__ == "__main__":
    which = sys.argv[1:] or ["H", "B", "X", "R", "N", "T"]
    for w in which:
        {"H": hashes, "B": binding, "X": rebuild, "R": replay, "N": counts, "T": timing}[w]()
