#!/usr/bin/env python3
"""ops: the instructions the WebAssembly encoder uses, from its listing (what task-flight-wasm-model must cover), with
how many times each appears and in which functions.

    python3 proto/flight.ilk/ref/wasm/ops.py [--md]
"""
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "ilk/mc"))
import mclist  # noqa: E402
import wasm  # noqa: E402

LISTING = ROOT / "proto/flight.ilk/impl/wasm/encode.ilk.wasm.htm"


def main():
    m = wasm.decode(bytes(mclist.read_file(LISTING, "wasm").words))
    count, where = Counter(), defaultdict(set)
    for fi, f in enumerate(m.funcs()):
        for ins in f.body:
            count[ins.op] += 1
            where[ins.op].add(fi)
        count[wasm.table()[1]["end"][0]] += 1          # the body's own end
    for g in m.of("global"):
        for ins in g.v[2]:
            count[ins.op] += 1
    ops = sorted(count, key=lambda o: (o.cls, o.code))
    if "--md" in sys.argv:
        print("| class | instructions (times used) |\n|---|---|")
        by = defaultdict(list)
        for o in ops:
            by[o.cls].append(f"`{o.name}` ({count[o]})")
        for c, xs in by.items():
            print(f"| {c} | {', '.join(xs)} |")
    else:
        for o in ops:
            print(f"{o.code:6x} {o.name:22s} {o.cls:6s} {count[o]:5d}")
    print(f"{len(ops)} distinct instructions, {sum(count.values())} in all, {len(m.funcs())} functions")


if __name__ == "__main__":
    main()
