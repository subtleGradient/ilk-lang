#!/usr/bin/env python3
"""Replay the $lit leaf proof and its negative control. See impl/wasm/README.md."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PKG = HERE.parents[1]
ILK = PKG.parents[1] / "ilk"
LEAN = ILK / "lean"
LISTING = PKG / "impl/wasm/encode.ilk.wasm.htm"
RECEIPT = PKG / "ref/results/wasm-lit.json"
sys.path[:0] = [str(ILK), str(ILK / "mc")]
import labels
import prove as driver
import subset_gate
import wasm
import wasmgate


def leaf(module):
    m = wasm.decode(module)
    f = m.funcs()[6]
    if (m.of("import") or f.locals or f.rest is not None or
            m.of("type")[f.type].v != (("i32",) * 3, ("i32",))):
        raise ValueError("expected function 6: (i32,i32,i32) → i32, no locals or imports")
    spans = []
    if wasm.encode(m, spans) != module:
        raise ValueError("cannot recover code section offsets exactly")
    start, = (p + n for p, n, _, unit in spans if unit == ("locals", f))
    stop, = (p + n for p, n, _, unit in spans if unit == ("end", f))
    return start, module[start:stop]


def wat(text):
    return bytes(wasmgate.mclist.fmt_text("<ilk-mc>\n" + text, LISTING, "wasm")[1].words)


def literals(module):
    # Active segments are applied in order. Refuse a different instantiation
    # contract rather than trusting a particular segment index or disjointness.
    m = wasm.decode(module)
    if len(m.of("memory")) != 1 or m.of("start"):
        raise ValueError("expected one memory and no start function")
    table = bytearray(59)
    for segment in m.of("data"):
        mode, _, expr, data = segment.v
        if mode != 0 or len(expr) != 1 or expr[0].op.name != "i32.const":
            raise ValueError("expected active data with a constant offset")
        start = expr[0].imm[0] & 0xffffffff
        stop = start + len(data)
        if stop > m.of("memory")[0].v[0] * 65536:
            raise ValueError("segment out of bounds")
        lo, hi = max(288, start), min(347, stop)
        if lo < hi:
            table[lo - 288:hi - 288] = data[lo - start:hi - start]
    return table


def controls(original):
    source = LISTING.with_name("encode.wat").read_text()
    old = "(i32.add (local.get $pos) (local.get $len)))"
    if source.count(old) != 1:
        raise ValueError("expected one $lit result expression")
    changed = source.replace(old, old.replace("i32.add", "i32.sub"))
    mutant = wat(changed)
    start, body = leaf(original)
    off = start + len(body) - 2
    if original[off] != 0x6a or mutant != original[:off] + b"\x6b" + original[off + 1:]:
        raise ValueError("mutation must change only the leaf's i32.add")
    # The internal function needs an export for this independent runtime witness.
    for text, module, expected in [(source, original, 103), (changed, mutant, 97)]:
        probe = wat(text.replace("(func $lit (param", '(func $lit (export "lit") (param'))
        if leaf(probe)[1] != leaf(module)[1]:
            raise ValueError("probe changed the body")
        result = subprocess.check_output(["node", "-e", """
          const m = new WebAssembly.Module(require('fs').readFileSync(0));
          const {lit, memory} = new WebAssembly.Instance(m).exports;
          const table = Array.from(new Uint8Array(memory.buffer, 288, 59));
          console.log(JSON.stringify([lit(100, 200, 3), table]));
        """], input=probe)
        if json.loads(result) != [expected, list(literals(module))]:
            raise ValueError("unexpected $lit result or initialized table")
    return mutant


def inputs(module):
    files = [Path(__file__).resolve(), HERE / "Lit.lean", PKG / "laws/_flight.ilk.lean",
             ILK / "labels.py", *(ILK / "mc" / f for f in ("mclist.py", "wasmgate.py", "wasm.py", "wasm.toml"))]
    return {**labels.shared_inputs(), "module": labels.sha(module),
            **{str(f.relative_to(ILK.parent)): labels.sha(f.read_bytes()) for f in files}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--status", action="store_true", help="compare receipt inputs only; no proof replay")
    opts = parser.parse_args()
    module = wasmgate.check(LISTING)
    key = inputs(module)
    if opts.status:
        saved = json.loads(RECEIPT.read_text())["inputs"]
        changed = sorted(k for k in key.keys() | saved.keys() if key.get(k) != saved.get(k))
        if changed:
            raise SystemExit("stale $lit receipt: " + ", ".join(changed))
        print("$lit receipt inputs match; Lean not run. No encoder proof.")
        return
    mutant = controls(module)
    subset = subset_gate.load_subset()
    findings = subset_gate.check_files(driver.lib_files(), "lib", subset)
    if findings:
        raise ValueError(str(findings))
    subprocess.run(["lake", "build", "IlkLean.Wasm", "IlkLean.Linux"], cwd=LEAN, check=True)
    proof = (HERE / "Lit.lean").read_text()
    laws = (PKG / "laws/_flight.ilk.lean").read_text()
    names = ["Lit.witness", "Lit.copyStep", "Lit.run", "Lit.emit", "Lit.table",
             "Lit.pop", "Lit.returning", "Lit.internal"]
    for data in (module, mutant):
        _, body = leaf(data)
        src = ("import IlkLean.Wasm\nimport IlkLean.Linux\n" + laws + "\n"
               f"def litTable : IlkLean.Linux.Bytes := {list(literals(data))}\n"
               f"def litBytes : IlkLean.Wasm.Bytes := {list(body)}\n" + proof)
        findings = subset_gate.check_source(src, "pkg", subset)
        if findings:
            raise ValueError(str(findings))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "LitCheck.lean"
            path.write_text(src + "\n" + subset_gate.audit_text(names))
            p = subprocess.run(["lake", "env", "lean", str(path)], cwd=LEAN,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        if data == module:
            if p.returncode or subset_gate.audit_axioms(p.stdout, names, subset):
                raise RuntimeError(p.stdout[:3000])
            audit = [line for line in p.stdout.splitlines() if line.startswith("'Lit.")]
            print(p.stdout.strip())
        else:
            # Reject compiler failures, timeouts and unrelated proof errors as evidence.
            lines = src.splitlines()
            witness, = (i for i, line in enumerate(lines, 1) if "some 103 := rfl" in line)
            if p.returncode != 1 or not re.search(
                    rf"LitCheck\.lean:{witness}:\d+: error: Type mismatch\s+rfl\b", p.stdout):
                raise RuntimeError("expected witness rejection: " + p.stdout[:1000])
    offset, body = leaf(module)
    if inputs(wasmgate.check(LISTING)) != key:
        raise RuntimeError("inputs changed during proof replay")
    receipt = {"cells": {"encode/wasm": wasmgate.identity(module)}, "inputs": key,
               "scope": "function 6 ($lit) only; no encoder proof", "offset": offset, "body": body.hex(),
               "audit": audit, "mutant": {"sha256": labels.sha(mutant), "edit": "i32.add -> i32.sub",
                                           "node": [103, 97], "rejected": "Lit.witness"}}
    RECEIPT.write_text(json.dumps(receipt, indent=2) + "\n")
    print(wasmgate.identity(module), key["module"], offset, body.hex())
    print("$lit witness: 103; mutant: 97, rejected. No encoder proof.")


if __name__ == "__main__":
    main()
