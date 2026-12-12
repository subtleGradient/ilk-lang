#!/usr/bin/env python3
"""wasmtime_run: the differential test's cases (gen.py) in Wasmtime, through its Python embedding (the `wasmtime`
wheel pinned in tools/wasm-toolchain). Writes the same lines as engines.mjs.

    python3 wasmtime_run.py CASES OUT
"""
import json
import sys

import wasmtime

M32, M64 = (1 << 32) - 1, (1 << 64) - 1
ENGINE = "wasmtime " + __import__("importlib.metadata").metadata.version("wasmtime")


def arg(t, v):
    v = int(v)
    if t == "i32":
        return wasmtime.Val.i32(v - (1 << 32) if v >> 31 else v)
    if t == "i64":
        return wasmtime.Val.i64(v - (1 << 64) if v >> 63 else v)
    raise ValueError(t)


def res(t, x):
    if isinstance(x, wasmtime.Val):
        x = x.value
    if t == "i32":
        return f"i32:{x & M32}"
    if t == "i64":
        return f"i64:{x & M64}"
    if t == "f64":
        import struct
        return "f64:%d" % struct.unpack("<Q", struct.pack("<d", x))[0]
    raise ValueError(t)


def main():
    engine = wasmtime.Engine()
    with open(sys.argv[1]) as fin, open(sys.argv[2], "w") as fout:
        for line in fin:
            if not line.strip():
                continue
            m = json.loads(line)
            try:
                mod = wasmtime.Module(engine, bytes.fromhex(m["wasm"]))
            except Exception as ex:
                fout.write(json.dumps({"id": m["id"], "engine": ENGINE, "error": str(ex)}) + "\n")
                continue
            store = wasmtime.Store(engine)
            inst = wasmtime.Instance(store, mod, [])
            out, prev = [], None
            for c in m["cases"]:
                if m["fresh"]:
                    store = wasmtime.Store(engine)
                    inst = wasmtime.Instance(store, mod, [])
                ex = inst.exports(store)
                mem = ex.get("memory") if "memory" in ex else None
                if mem is not None:
                    size = mem.data_len(store)
                    if m["writes"] or m["fresh"]:
                        mem.write(store, bytes(size), 0)
                    elif prev:
                        mem.write(store, bytes(prev[1]), prev[0])
                    if c["win"]:
                        w = bytes.fromhex(c["win"][1])
                        mem.write(store, w, c["win"][0])
                        prev = (c["win"][0], len(w))
                if c["glob"]:
                    for j, (t, v) in enumerate(c["glob"]):
                        ex[f"g{j}"].set_value(store, arg(t, v))
                ps, rs = m["lean"]["types"][m["lean"]["funcs"][c["f"]]["type"]]
                trapped, r = 0, []
                try:
                    x = ex[f"f{c['f']}"](store, *[arg(t, v) for t, v in c["args"]])
                    if len(rs) == 1:
                        r = [res(rs[0], x)]
                    elif rs:
                        r = [res(t, y) for t, y in zip(rs, x)]
                except wasmtime.Trap:
                    trapped = 1
                win, chg, pages = "", [], 0
                if mem is not None:
                    size = mem.data_len(store)
                    pages = size // 65536
                    if c["win"]:
                        lo, n = c["win"][0], len(c["win"][1]) // 2
                        win = mem.read(store, lo, lo + n).hex()
                    if m["writes"] or m["fresh"]:
                        data = mem.read(store, 0, size)
                        lo = c["win"][0] if c["win"] else 0
                        hi = lo + (len(c["win"][1]) // 2 if c["win"] else 0)
                        step = 4096
                        for a in range(0, size, step):
                            blk = data[a:a + step]
                            if blk.count(0) == len(blk):
                                continue
                            for b in range(a, a + len(blk)):
                                if data[b] and not (lo <= b < hi):
                                    chg.append([b, data[b]])
                g = [res(t, ex[f"g{j}"].value(store)) for j, (t, _) in enumerate(m["lean"]["globals"])]
                out.append([trapped, r, win, chg, pages, g])
            fout.write(json.dumps({"id": m["id"], "engine": ENGINE, "out": out}) + "\n")


if __name__ == "__main__":
    main()
