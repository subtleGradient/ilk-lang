#!/usr/bin/env python3
"""Replay the checked Flight stream, access bounds and targeted controls."""
import argparse
import json
import os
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


def function(module, index, params, results, locals_):
    m = wasm.decode(module)
    f = m.funcs()[index]
    if (m.of("import") or tuple(f.locals) != locals_ or f.rest is not None or
            m.of("type")[f.type].v != (params, results)):
        raise ValueError(f"unexpected signature, imports, locals or undecoded bytes for function {index}")
    spans = []
    if wasm.encode(m, spans) != module:
        raise ValueError("cannot recover code section offsets exactly")
    start, = (p + n for p, n, _, unit in spans if unit == ("locals", f))
    stop, = (p + n for p, n, _, unit in spans if unit == ("end", f))
    return start, module[start:stop]


def candidate(module, index, symbol):
    """Small normal form for symbolic execution; Lean checks every entry."""
    code = []
    blocks = []
    for pc, ins in enumerate(wasm.decode(module).funcs()[index].body):
        op, args = ins.op.name, ins.imm
        if op in ("block", "loop", "if"):
            blocks.append((pc, None))
            text = ".loop .empty"
        elif op == "else":
            blocks[-1] = (blocks[-1][0], pc)
            text = ""
        elif op == "end":
            start, alt = blocks.pop()
            kind = code[start]
            if kind == "block":
                code[start] = f".block .empty {pc}"
            elif kind == "if":
                code[start] = f".if_ .empty {alt or pc} {pc}"
                if alt is not None:
                    code[alt] = f".else_ {pc}"
            text = ".end_"
        elif op == "br_table":
            text = f".brTable {list(args[0])} {args[1]}"
        elif op == "v128.const":
            text = f".v128Const {int.from_bytes(args[0], 'little')}"
        elif op in ("v128.load", "v128.store"):
            text = f".{op[5:]} .v128 {args[1]}"
        elif op in ("v128.or", "v128.any_true", "i8x16.bitmask", "i8x16.eq", "i8x16.lt_u", "i8x16.lt_s", "i8x16.ge_u"):
            text = {"v128.or": ".vOr", "i8x16.bitmask": ".vBitmask",
                    "v128.any_true": ".vAnyTrue", "i8x16.lt_s": ".vRel .ltS", "i8x16.ge_u": ".vRel .geU",
                    "i8x16.eq": ".vRel .eq", "i8x16.lt_u": ".vRel .ltU"}[op]
        elif op == "f64.const":
            text = f".f64Const {args[0]}"
        elif op.startswith("f64.") or op in ("i32.wrap_i64", "i64.trunc_f64_u", "memory.fill"):
            text = "." + re.sub(r"[._](.)", lambda m: m[1].upper(), op)
        elif op.startswith(("i32.", "i64.")):
            ty, name = op.split(".")
            if name == "const":
                text = f".{ty}Const {args[0] % (1 << int(ty[1:]))}"
            elif name.startswith(("load", "store")):
                action = name[:4] if name.startswith("load") else "store"
                suffix = name[len(action):].replace("_", "")
                text = f".{action} .{ty}{'_' if suffix else ''}{suffix} {args[1]}"
            elif name in ("extend_i32_u", "extend_i32_s"):
                text = ".i64ExtendI32 " + ("true" if name.endswith("_s") else "false")
            elif name == "eqz":
                text = f".iEqz .w{ty[1:]}"
            elif name in ("ctz", "clz", "popcnt"):
                text = f".iUn .w32 .{name}"
            else:
                group = "iRel" if name in ("eq", "ne", "lt_u", "gt_u", "ge_u", "ge_s", "lt_s", "gt_s", "le_s", "le_u") else "iBin"
                text = f".{group} .w{ty[1:]} .{name.replace('_u', 'U').replace('_s', 'S')}"
        else:
            name = {"return": "ret", "br_if": "brIf", "memory.copy": "memoryCopy"}.get(op, op)
            text = "." + name.replace(".get", "Get").replace(".set", "Set")
            if args:
                text += f" {args[0]}"
        code.append(op if op in ("block", "if") else text)
    return f"def {symbol} : List IlkLean.Wasm.Instr := [" + ", ".join(code + [".end_"]) + "]\n"


def leaf(module):
    return function(module, 6, ("i32",) * 3, ("i32",), ())


def callers(module):
    m = wasm.decode(module)
    if len(m.funcs()) != 14 or m.of("table") or m.of("element"):
        raise ValueError("expected exactly fourteen defined functions and no tables")
    exports = {e.v for e in m.of("export")}
    if (m.of("memory")[0].v != (2, None) or not {
            (b"memory", 2, 0), (b"prepare", 0, 0), (b"start", 0, 1),
            (b"out", 0, 2), (b"number", 0, 3), (b"next", 0, 5)} <= exports):
        raise ValueError("unexpected Flight exports or memory limits")
    globals_ = [g.v for g in m.of("global")]
    if len(globals_) != 11 or any(
            (ty, mut) != ("i32", 1) or len(expr) != 1 or expr[0].op.name != "i32.const"
            or expr[0].imm != (0,) for ty, mut, expr in globals_):
        raise ValueError("expected eleven mutable zero i32 globals")
    return {"prepare": function(module, 0, ("i32",), ("i32",), ()),
            "start": function(module, 1, ("i32",), ("i32",), ("i32",)),
            "out": function(module, 2, (), ("i32",), ()),
            "wrapper": function(module, 3, ("i64",), ("i32",), ()),
            "ensure": function(module, 4, ("i32", "i64"), (), ("i64",) * 2),
            "next": function(module, 5, (), ("i32",), ("i32",) * 8),
            "hex": function(module, 7, ("i32",) * 2, ("i32",), ("i32",)),
            "textrow": function(module, 8, ("i32",) * 2, ("i32",), ("i32",) * 4 + ("v128", "i32")),
            "quote": function(module, 9, ("i32",) * 4, ("i32",), ("i32",) * 4 + ("v128", "i32"))}


def wat(text):
    return bytes(wasmgate.mclist.fmt_text("<ilk-mc>\n" + text, LISTING, "wasm")[1].words)


def literals(module, first=288, stop_at=347):
    # Active segments are applied in order. Refuse a different instantiation
    # contract rather than trusting a particular segment index or disjointness.
    m = wasm.decode(module)
    if len(m.of("memory")) != 1 or m.of("start"):
        raise ValueError("expected one memory and no start function")
    table = bytearray(stop_at - first)
    for segment in m.of("data"):
        mode, _, expr, data = segment.v
        if mode != 0 or len(expr) != 1 or expr[0].op.name != "i32.const":
            raise ValueError("expected active data with a constant offset")
        start = expr[0].imm[0] & 0xffffffff
        stop = start + len(data)
        if stop > m.of("memory")[0].v[0] * 65536:
            raise ValueError("segment out of bounds")
        if not any(a <= start and stop <= b for a, b in ((0, 200), (256, 512), (1024, 10896))):
            raise ValueError("active data outside the modeled initial image")
        lo, hi = max(first, start), min(stop_at, stop)
        if lo < hi:
            table[lo - first:hi - first] = data[lo - start:hi - start]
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


def wrong_address(original):
    source = LISTING.with_name("encode.wat").read_text()
    old = "(call $lit (local.get $pos) (i32.const 288) (i32.const 4))"
    if source.count(old) != 1:
        raise ValueError("expected one null call")
    mutant = wat(source.replace(old, old.replace("288", "292")))
    start, code = callers(original)["next"]
    off, = (i for i, (x, y) in enumerate(zip(original, mutant, strict=True)) if x != y)
    if not start <= off < start + len(code):
        raise ValueError("expected one changed byte in next")
    for data, expected in [(original, b"0:null\n"), (mutant, b"0:true\n")]:
        result = subprocess.check_output(["node", "-e", """
          const m = new WebAssembly.Module(require('fs').readFileSync(0));
          const {prepare, start, next, out, memory} = new WebAssembly.Instance(m).exports;
          const base = prepare(32);
          const input = new DataView(memory.buffer, base, 32);
          input.setUint32(0, 0x31544c46, true);
          input.setUint32(4, 1, true);
          if (start(1024) !== 0) throw Error('start');
          const length = next();
          process.stdout.write(Buffer.from(memory.buffer, out(), length));
        """], input=data)
        if result != expected:
            raise ValueError(f"unexpected root output {result!r}")
    return mutant, off


def wrong_cursor(original):
    source = LISTING.with_name("encode.wat").read_text()
    branch = source.index("(br_if $node ")
    save = "(global.set $i (local.get $i))"
    at = source.index(save, branch)
    mutant = wat(source[:at] + source[at:].replace(save, "(global.set $i (local.get $a))", 1))
    off, = (i for i, (x, y) in enumerate(zip(original, mutant, strict=True)) if x != y)
    start, code = callers(original)["next"]
    if not start <= off < start + len(code) or (original[off], mutant[off]) != (1, 4):
        raise ValueError("expected a single saved-cursor local index change in next")

    # Read each piece before its buffer is reused. Bound the calls even on a bad cursor.
    probe = """
      const m = new WebAssembly.Module(require('fs').readFileSync(0));
      function run(tag, chunk) {
        const {prepare, start, next, out, memory} = new WebAssembly.Instance(m).exports;
        const a = prepare(32);
        const input = new DataView(memory.buffer, a, 32);
        input.setUint32(0, 0x31544c46, true);
        input.setUint32(4, 1, true);
        input.setUint8(16, tag);
        if (start(chunk) !== 0) throw Error('start');
        const pieces = [];
        for (let i = 0; i < 3; ++i) {
          const n = next();
          pieces.push(Buffer.from(memory.buffer, out(), n).toString('utf8'));
          if (!n) break;
        }
        return pieces;
      }
      console.log(JSON.stringify(JSON.parse(process.argv[1]).map(args => run(...args))));
    """
    cases = []
    expected = []
    for tag, text in [(0, "null"), (1, "false"), (2, "true"), (7, '"$undefined"')]:
        head = "0:" + text
        n = len(head)
        for chunk in (0, 1, n - 1, n, n + 1, 2**31, 2**32 - 1):
            cases.append([tag, chunk])
            expected.append([head, "\n", ""] if chunk <= n else [head + "\n", ""])
    traces = json.loads(subprocess.check_output(["node", "-e", probe, json.dumps(cases)], input=original))
    if traces != expected:
        raise ValueError(f"unexpected fixed-root stream: {traces!r}")
    changed, = json.loads(subprocess.check_output(["node", "-e", probe, "[[0,6]]"], input=mutant))
    if changed != ["0:null", "null\n", ""]:
        raise ValueError(f"unexpected resumed null: {changed!r}")
    return mutant, {"sha256": labels.sha(mutant), "offset": off, "edit": "save $a instead of $i",
                    "chunk": 6, "node": [traces[cases.index([0, 6])], changed],
                    "rejected": "Resume.yieldPath", "original_node_cases": len(cases)}


def array_cases(original):
    # Bracket prepare transitions and the first next-time grow for a single
    # piece of the longest tokens. Check the page count after each return.
    sizes = (0, 1, 4, 4088, 4089, 4090, 4672, 6772, 6773, 8185, 8186)
    cases = [[n, chunk] for n in sizes for chunk in (0, 4, 7, 8, 2**32 - 1)]
    cases.extend([[20000, chunk] for chunk in (65536, 131072, 2**32 - 1)])
    probe = r"""
      const m = new WebAssembly.Module(require('fs').readFileSync(0));
      for (const [n, chunk] of JSON.parse(process.argv[1])) {
        const {prepare, start, next, out, memory} = new WebAssembly.Instance(m).exports;
        const size = 32 + 16*n;
        const arena = prepare(size);
        const base = 65632 + 16*n;
        let pages = Math.ceil((base + 65536 + 16)/65536);
        if (arena !== 65536 || memory.buffer.byteLength !== pages*65536) throw Error('prepare');
        const v = new DataView(memory.buffer, arena, size);
        v.setUint32(0, 0x31544c46, true);
        v.setUint32(4, n+1, true);
        v.setUint8(16, 5);
        v.setUint32(20, n, true);
        const items = [];
        for (let j = 0; j < n; ++j) {
          const tag = n >= 4088 ? 7 : [0, 1, 2, 7][j%4];
          v.setUint8(32 + 16*j, tag);
          items.push(tag === 7 ? '$undefined' : [null, false, true][tag]);
        }
        if (start(chunk)) throw Error('start');
        const pieces = [];
        let child = 0, finished = false;
        for (let i = 0; i < n+3; ++i) {
          let used = i ? 0 : n ? 3 : 4;
          while (child < n) {
            pages = Math.max(pages, Math.ceil((base + used + 120)/65536));
            used += (child ? 1 : 0) + JSON.stringify(items[child]).length;
            if (++child === n) ++used;
            if (used >= (chunk || 1)) break;
          }
          if (!finished && used < (chunk || 1)) {
            ++used;  // terminal newline, possibly alone after a cut
            finished = true;
          }
          const len = next();
          if (len !== used) throw Error(`length ${n}/${chunk}/${i}`);
          if (memory.buffer.byteLength !== pages*65536) throw Error(`pages ${n}/${chunk}/${i}`);
          if (!len) break;
          const addr = out();
          if (addr !== base) throw Error('out');
          pieces.push(Buffer.from(memory.buffer, addr, len).toString());
        }
        if (pieces.length >= n+3 || pieces.join('') !== '0:' + JSON.stringify(items) + '\n')
          throw Error(`array stream ${n}/${chunk}`);
      }
    """
    subprocess.run(["node", "-e", probe, json.dumps(cases)], input=original, check=True)
    return cases


def string_cases(original):
    # Values, not keys. Count JS units independently of the encoded byte length.
    cases = [("A", n) for n in (0, 15, 16, 17, 1023, 1024, 1025)]
    cases += [(c, n) for c in ("€", "😀") for n in (511, 512, 1023, 1024)]
    cases += [("ed", n) for n in (1023, 3068, 3069, 11000)]
    cases += [('$"\\\n\x1f', 3), ("3072-edge", 2), ("3072-edge", 3), ("3072-edge", 4)]
    cases += [("\x00", 1023), ("ascii-cycle", 1023), ("ascii-cycle", 1024)]
    cases += [(c, n) for c in ("¢", "€", "😀", "\ud7ff", "ed", "low")
              for n in range(16 - (3 if c in ("ed", "low") else len(c.encode())) + 1, 16)]
    # Cover every ED lane with counting enabled and disabled, plus tail-only ED.
    cases += [(c, base + lane) for c in ("block-high", "block-low", "ordinary-ed")
              for base in (1024, 3072) for lane in range(16)]
    probe = r"""
      const m = new WebAssembly.Module(require('fs').readFileSync(0));
      const results = [];
      for (const [c, n] of JSON.parse(process.argv[1])) {
        const low = c === 'low' || c === 'block-low';
        const lone = low || c === 'ed' || c === 'block-high';
        const suffix = c.startsWith('block-') || c === 'ordinary-ed' ? 'B'.repeat(16) : '';
        const split = ['¢', '€', '😀', '\ud7ff'].includes(c) && n < 16;
        const str = lone ? 'A'.repeat(n) + (low ? '\udfff' : '\ud800') + suffix :
                    c === 'ordinary-ed' ? 'A'.repeat(n) + '\ud7ff' + suffix :
                    split ? 'A'.repeat(n) + c + '"' :
                    c === 'ascii-cycle' ? Array.from({length:n},(_,i)=>String.fromCharCode(i%128)).join('') :
                    c === '3072-edge' ? '€'.repeat(1023) + 'a'.repeat(n) : c.repeat(n);
        const bytes = lone ? Buffer.concat([Buffer.alloc(n,65),Buffer.from(low ? [237,191,191] : [237,160,128]),Buffer.from(suffix)])
                           : Buffer.from(str);
        const text = !lone && str.length >= 1024;
        const expected = text ? `1:T${bytes.length.toString(16)},${str}0:"$1"\n`
                              : '0:' + JSON.stringify((str.startsWith('$') ? '$' : '') + str) + '\n';
        for (const chunk of [1, 0xffffffff]) {
          const {prepare,start,next,out,memory} = new WebAssembly.Instance(m).exports;
          const a = prepare(32+bytes.length);
          const v = new DataView(memory.buffer,a);
          v.setUint32(0,0x31544c46,true);
          v.setUint32(4,1,true);
          v.setUint32(8,bytes.length,true);
          v.setUint8(16,4);
          v.setUint32(20,bytes.length,true);
          new Uint8Array(memory.buffer,a+32,bytes.length).set(bytes);
          if (start(chunk)) throw Error('start');
          const pieces = [];
          for (let i=0;i<4;++i) {
            const len = next();
            if (!len) break;
            pieces.push(Buffer.from(new Uint8Array(memory.buffer,out(),len)));
          }
          if (pieces.length === 4) throw Error('no zero');
          results.push([bytes.length,str.length,chunk,pieces.map(p=>p.length),
                        Buffer.concat(pieces).equals(Buffer.from(expected))]);
        }
      }
      console.log(JSON.stringify(results));
    """
    def run(data, inputs):
        return json.loads(subprocess.check_output(
            ["node", "-e", probe, json.dumps(inputs)], input=data))

    rows = run(original, cases)
    if len(rows) != 2 * len(cases) or not all(r[-1] for r in rows):
        raise ValueError(f"string mismatch: {[r for r in rows if not r[-1]]}")
    source = LISTING.with_name("encode.wat").read_text()
    old = "(i32.lt_u (local.get $len) (i32.const 1024))"
    if source.count(old) != 1:
        raise ValueError(old)
    mutant = wat(source.replace(old, old.replace("1024", "1025")))
    off, = (i for i, (x, y) in enumerate(zip(original, mutant, strict=True)) if x != y)
    start, code = callers(original)["textrow"]
    changed = run(mutant, [("A", 1024)])
    if not start <= off < start + len(code) or any(r[-1] for r in changed):
        raise ValueError("expected textrow threshold mismatch")
    return {"cases": cases, "columns": ["bytes", "units", "chunk", "pieces", "exact"], "rows": rows,
            "node_mutant": {"sha256": labels.sha(mutant), "offset": off,
                            "edit": "byte shortcut 1024 -> 1025", "rows": changed}}


def wrong_reset(original):
    source = LISTING.with_name("encode.wat").read_text()
    reset = "(global.set $tid (i32.const 0))"
    at = source.index(reset, source.index("(block $scanned"))
    mutant = wat(source[:at] + source[at:].replace(reset, reset.replace("0", "1"), 1))
    off, = (i for i, (x, y) in enumerate(zip(original, mutant, strict=True)) if x != y)
    start, code = callers(original)["next"]
    if not start <= off < start + len(code) or (original[off], mutant[off]) != (0, 1):
        raise ValueError("expected just the model ID reset in next")

    # Put unrelated bytes on both sides of the slice. A resumed scan and
    # an uncut one must both refer to the ID emitted before the reset.
    probe = r"""
      const moduleBytes = require('fs').readFileSync(0);
      const m = new WebAssembly.Module(moduleBytes);
      const results = [];
      for (const chunk of [0, 1031, 1032, 0xffffffff]) {
        const {prepare, start, next, out, memory} = new WebAssembly.Instance(m).exports;
        const heap = Buffer.from('prefix' + 'x'.repeat(1024) + 'suffix');
        const arena = prepare(32 + heap.length);
        const v = new DataView(memory.buffer, arena);
        v.setUint32(0, 0x31544c46, true);
        v.setUint32(4, 1, true);
        v.setUint32(8, heap.length, true);
        v.setUint8(16, 4);
        v.setUint32(20, 1024, true);
        v.setUint32(24, 6, true);
        new Uint8Array(memory.buffer, arena + 32, heap.length).set(heap);
        if (start(chunk)) throw Error('start');
        const pieces = [];
        for (;;) {
          const n = next();
          if (!n) break;
          if (pieces.length === 3) throw Error('no zero');
          pieces.push(Buffer.from(memory.buffer, out(), n).toString('utf8'));
        }
        const row = '1:T400,' + 'x'.repeat(1024);
        if (!pieces.join('').startsWith(row)) throw Error('wrong text slice');
        results.push([chunk, pieces.map(x => x.length), pieces.join('').slice(row.length)]);
      }
      console.log(JSON.stringify(results));
    """
    def run(data):
        return json.loads(subprocess.check_output(["node", "-e", probe], input=data))

    good, bad = run(original), run(mutant)
    cuts = [(0, [1031, 6, 1]), (1031, [1031, 7]), (1032, [1037, 1]), (2**32-1, [1038])]
    for rows, ref in ((good, 1), (bad, 2)):
        if rows != [[chunk, sizes, f'0:"${ref}"\n'] for chunk, sizes in cuts]:
            raise ValueError(f"wrong ID reset observation: {rows}")
    return mutant, {"sha256": labels.sha(mutant), "offset": off, "edit": "model ID reset 0 -> 1",
                    "node": [good, bad], "rejected": "Quote.switchRoute"}


def growth_boundary(original):
    # Change only $ensure's ceil-division bias. A one-byte deficit then
    # requests zero pages. The reserved slack can hide this in output bytes.
    start, body = callers(original)["ensure"]
    bias = bytes.fromhex("42 ff ff 03")  # i64.const 65535
    if body.count(bias) != 1:
        raise ValueError("expected a single page rounding constant in ensure")
    offset = start + body.index(bias) + 1
    mutant = original[:offset] + b"\xfe" + original[offset+1:]
    probe = r"""
      const m = new WebAssembly.Module(require('fs').readFileSync(0));
      const results = [];
      for (const scan of [true, false]) for (const over of [0, 1, 2]) {
        const {prepare,start,next,out,memory} = new WebAssembly.Instance(m).exports;
        const pages = () => memory.buffer.byteLength / 65536;
        // Both layouts prepare three pages. In the scan, accumulate two
        // rows before reserving the third. In the model, yield after "$2"
        // and vary the inline token before "$3" by a byte on either side.
        const B = scan ? 99328 : 98288, chunk = scan ? 97000 : 10;
        const first = scan ? 32400 : 1024, last = scan ? 32416+over : 16366;
        const inline = 'x'.repeat(1+over);
        const nodes = [[4,first],[4,first],scan ? [0,0] : [4,inline.length],[4,last]];
        const heap = 32 + 16*nodes.length, size = B - 65536 - 64;
        const arena = prepare(size);
        if (out() !== B || pages() !== 3 || heap+last > size) throw Error('layout');
        const v = new DataView(memory.buffer, arena);
        v.setUint32(0,0x31544c46,true);
        v.setUint32(4,nodes.length+1,true);
        v.setUint32(8,size-heap,true);
        v.setUint8(16,5);
        v.setUint32(20,nodes.length,true);
        nodes.forEach(([tag,len],j) => {
          v.setUint8(32+16*j,tag);
          v.setUint32(36+16*j,len,true);
        });
        new Uint8Array(memory.buffer,arena+heap,size-heap).fill(120);
        if (start(chunk)) throw Error('start');
        const row = (id,n) => `${id}:T${n.toString(16)},${'x'.repeat(n)}`;
        const rows = row(1,first)+row(2,first)+row(3,last);
        const model = `0:["$1","$2",${scan ? 'null' : JSON.stringify(inline)},"$3"]\n`;
        const goal = B + (scan ? 2*row(1,first).length+last+48 : inline.length+3+6*last+120);
        if (goal !== 3*65536+over) throw Error('boundary');
        const trace = [];
        let bytes = '';
        for (;;) {
          const n = next();
          trace.push([n,pages()]);
          if (!n) break;
          if (trace.length > 8 || out() !== B) throw Error('restart');
          bytes += Buffer.from(memory.buffer,out(),n).toString('latin1');
        }
        if (bytes !== rows+model) throw Error('mixed stream');
        results.push([scan ? 'scan' : 'model',over,trace]);
      }
      console.log(JSON.stringify(results));
    """
    def run(data):
        return json.loads(subprocess.check_output(["node", "-e", probe], input=data))

    good, bad = run(original), run(mutant)
    for runs, bias_error in ((good, 0), (bad, 1)):
        if [(p, d) for p, d, _ in runs] != [(p, d) for p in ("scan", "model") for d in range(3)]:
            raise ValueError(f"missing growth probes: {runs}")
        for phase, over, trace in runs:
            pages = 3 + int(over > bias_error)
            expected = [pages, 5, 5] if phase == "scan" else [3, 3, 3, 3, pages, pages, pages]
            if [p for _, p in trace] != expected:
                raise ValueError(f"unexpected growth: {runs}")
    if [[n for n, _ in t] for _, _, t in good] != [[n for n, _ in t] for _, _, t in bad]:
        raise ValueError("growth control changed piece lengths")
    return mutant, {"sha256": labels.sha(mutant), "offset": offset, "edit": "page bias 65535 -> 65534",
                    "node": [good, bad], "rejected": "Next.rounding"}


def mixed_ids(original):
    # Only change the model's third hex argument. Rows 1, 2 and 3, the
    # counter, and both earlier references still agree with the original.
    source = LISTING.with_name("encode.wat").read_text()
    call = "(call $hex (i32.add (local.get $pos) (i32.const 2)) (global.get $tid))"
    if source.count(call) != 1:
        raise ValueError(call)
    changed = call.replace("(global.get $tid)",
                           "(i32.add (global.get $tid) (i32.eq (global.get $tid) (i32.const 3)))")
    mutant = wat(source.replace(call, changed))
    probe = r"""
      const m = new WebAssembly.Module(require('fs').readFileSync(0));
      const results = [];
      const text = 'x'.repeat(1024), heap = Buffer.from('$ok' + text);
      const nodes = [[4,1024,3],[0],[4,3,0],[4,1024,3],[2],[7],[1],[4,1024,3]];
      const base = 32 + 16*nodes.length;
      for (const chunk of [0, 6, 1031, 2062, 3094, 0xffffffff]) {
        const {prepare,start,next,out,memory} = new WebAssembly.Instance(m).exports;
        const arena = prepare(base + heap.length);
        const v = new DataView(memory.buffer, arena);
        v.setUint32(0,0x31544c46,true);
        v.setUint32(4,nodes.length+1,true);
        v.setUint32(8,heap.length,true);
        v.setUint8(16,5);
        v.setUint32(20,nodes.length,true);
        nodes.forEach(([tag,len=0,off=0],j) => {
          v.setUint8(32+16*j,tag);
          v.setUint32(36+16*j,len,true);
          v.setUint32(40+16*j,off,true);
        });
        new Uint8Array(memory.buffer,arena+base,heap.length).set(heap);
        if (start(chunk)) throw Error('start');
        const pieces = [];
        for (;;) {
          const n = next();
          if (!n) break;
          if (pieces.length >= 12) throw Error('no zero');
          pieces.push(Buffer.from(memory.buffer,out(),n).toString('utf8'));
        }
        const rows = [1,2,3].map(i => `${i}:T400,${text}`).join('');
        if (!pieces.join('').startsWith(rows)) throw Error('changed text rows');
        results.push([chunk,pieces.map(p=>p.length),pieces.join('').slice(rows.length)]);
      }
      console.log(JSON.stringify(results));
    """
    def run(data):
        return json.loads(subprocess.check_output(["node", "-e", probe], input=data))

    good, bad = run(original), run(mutant)
    model = '0:["$1",null,"$$ok","$2",true,"$undefined",false,"$3"]\n'
    if ([c for c, _, _ in good] != [0, 6, 1031, 2062, 3094, 2**32-1]
            or any(out != model for _, _, out in good)
            or bad != [[c, sizes, model.replace("$3", "$4")] for c, sizes, _ in good]):
        raise ValueError(f"mixed ID observation: {good}, {bad}")
    return mutant, {"sha256": labels.sha(mutant), "edit": "third reference ID 3 -> 4",
                    "node": [good, bad], "rejected": "Quote.refPrefix"}


def text_array_cases(original):
    # Shared heap slice, distinct row IDs. Exercise both hex-width transitions
    # in the same stream, including cuts between pass-zero rows and references.
    cases = [[256, size, chunk] for size in (4095, 4096) for chunk in (1, 65536, 2**32 - 1)]
    probe = r"""
      const m = new WebAssembly.Module(require('fs').readFileSync(0));
      const rows = [];
      for (const [n, size, chunk] of JSON.parse(process.argv[1])) {
        const {prepare, start, next, out, memory} = new WebAssembly.Instance(m).exports;
        const heap = 32 + n*16;
        const arena = prepare(heap + size);
        const v = new DataView(memory.buffer, arena, heap + size);
        v.setUint32(0, 0x31544c46, true);
        v.setUint32(4, n+1, true);
        v.setUint32(8, size, true);
        v.setUint8(16, 5);
        v.setUint32(20, n, true);
        const payload = 'x'.repeat(size);
        new Uint8Array(memory.buffer, arena+heap, size).fill(120);
        const headers = [], refs = [];
        for (let j = 0; j < n; ++j) {
          v.setUint8(32+16*j, 4);
          v.setUint32(36+16*j, size, true);
          const id = (j+1).toString(16);
          headers.push(`${id}:T${size.toString(16)},${payload}`);
          refs.push('$'+id);
        }
        if (start(chunk)) throw Error('start');
        const pieces = [];
        for (;;) {
          const len = next();
          if (!len) break;
          if (pieces.length >= 2*n+3) throw Error('no zero');
          pieces.push(Buffer.from(new Uint8Array(memory.buffer, out(), len)));
        }
        const want = Buffer.from(headers.join('') + '0:' + JSON.stringify(refs) + '\n');
        if (!Buffer.concat(pieces).equals(want)) throw Error(`text rows: ${size}/${chunk}`);
        rows.push([n, size, chunk, pieces.length, want.length]);
      }
      console.log(JSON.stringify(rows));
    """
    rows = json.loads(subprocess.check_output(["node", "-e", probe, json.dumps(cases)], input=original))
    if [row[:3] for row in rows] != cases:
        raise ValueError("incomplete text-array replay")
    return {"columns": ["strings", "bytes_each", "chunk", "pieces", "bytes_out"], "rows": rows}


def quote_controls(original, quoting, subset):
    # Replay only the named witness, and prove the changed observation too.
    source = LISTING.with_name("encode.wat").read_text()
    cases = [
        ("shortEscape", "(i32.or (i32.const 92) (i32.shl (local.get $e)", "92", "93",
         "check [34] false [(0,2),(1,2),(3,1)] 100 [34,93,34,34]"),
        ("block16", "(i32.ge_s (i32.sub (local.get $end) (local.get $src)) (i32.const 16))",
         "16", "17", "check (List.replicate 16 65) false "
         "((0,2) :: (List.range 17).map (fun j => (j+1,1))) 900"),
        ("lastLane", "(i32.ctz (local.get $m))", "ctz", "clz",
         "check (List.replicate 15 65 ++ [34]) false [(0,2),(1,16),(17,1)] 160 "
         "([34] ++ List.replicate 15 65 ++ [34,34])"),
        ("surrogate", "(i32.ge_u (i32.load8_u offset=1 (local.get $src)) (i32.const 0xa0))",
         "0xa0", "0xa1", "check [237,160,128] false [(0,2),(1,1),(2,2),(4,1)] 140 [34,237,160,128,34]"),
        ("hexBoundary", "(i32.sub (i32.const 35) (i32.clz (local.get $v)))", "35", "34", "boundary 513 511"),
        ("threshold", "(i32.lt_u (local.get $len) (i32.const 1024))", "1024", "1025", "atThreshold 0"),
    ]
    results = []
    for name, old, a, b, observation in cases:
        if source.count(old) != 1:
            raise ValueError(old)
        data = wat(source.replace(old, old.replace(a, b)))
        off, = (i for i, (x, y) in enumerate(zip(original, data, strict=True)) if x != y)
        target = {"threshold": "textrow", "hexBoundary": "hex"}.get(name, "quote")
        start, code = callers(data)[target]
        if not start <= off < start + len(code):
            raise ValueError(f"expected one changed byte in {target}")
        witness, = re.findall(rf"^theorem {name} .*? := by decide \+kernel$", quoting, re.M | re.S)
        witness = " ".join(witness.split())
        src = "import IlkLean.Wasm\n"
        if target == "quote":
            src += ("import IlkLean.Linux\n" + (PKG / "laws/_flight.ilk.lean").read_text()
                    + f"\ndef quoteTable : IlkLean.Linux.Bytes := {list(literals(data, 256, 512))}\n"
                    + "namespace Lit\nabbrev Word := BitVec 32\nend Lit\n")
            definitions = quoting.split("theorem empty")[0]
        else:
            file = {"textrow": "Text.lean", "hex": "Hex.lean"}[target]
            definitions = (HERE / file).read_text().split(f"theorem {name}")[0]
        src += f"def {target}Bytes : IlkLean.Wasm.Bytes := {list(code)}\n" + definitions
        src += f"theorem changed : {observation} = true := by decide +kernel\n"
        line = src.count("\n") + 1
        src += witness + "\nend Quote\n"
        findings = subset_gate.check_source(src, "pkg", subset)
        if findings:
            raise ValueError(str(findings))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "QuoteCheck.lean"
            path.write_text(src)
            p = subprocess.run(["lake", "env", "lean", str(path)], cwd=LEAN,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        rejection = r".*decide.*false"
        if target == "textrow":
            rejection = r"(?:.*decide.*false|\(kernel\) application type mismatch.*decide \(atThreshold 1 = true\))"
        if p.returncode != 1 or p.stdout.count("error:") != 1 or not re.search(
                rf"QuoteCheck\.lean:{line}:\d+: error: {rejection}", p.stdout, re.S):
            raise RuntimeError(f"expected Quote.{name} rejection: " + p.stdout[:1000])
        results.append({"sha256": labels.sha(data), "offset": off, "edit": f"{a} -> {b}",
                        "observed": observation, "rejected": "Quote." + name})
    return results


def wrong_key(original):
    source = LISTING.with_name("encode.wat").read_text()
    old = "(local.get $a) (i32.const 0)))\n                  (i32.store8 (local.get $pos) (i32.const 58))"
    if source.count(old) != 1:
        raise ValueError("expected one key quote followed by a colon")
    mutant = wat(source.replace(old, old.replace("const 0", "const 1")))
    off, = (i for i, (x, y) in enumerate(zip(original, mutant, strict=True)) if x != y)
    start, code = callers(original)["next"]
    if not start <= off < start + len(code) or (original[off], mutant[off]) != (0, 1):
        raise ValueError("expected one changed key flag in next")
    # Reuse identical heap slices as key and value. Only the value can
    # acquire a dollar or an ID. A nested empty object closes two parents.
    probe = r"""
      const m = new WebAssembly.Module(require('fs').readFileSync(0));
      const runs = [];
      for (const chunk of [0, 9, 1031, 0xffffffff]) {
        const {prepare,start,next,out,memory} = new WebAssembly.Instance(m).exports;
        const short = '$"\n', long = 'x'.repeat(1024);
        const nodes = [[6,3],[8,3],[4,3],[8,1024,3],[5,2],[4,1024,3],
                       [6,1],[8,0],[6,0],[8,1,3],[4,1024,3]];
        const header = 16*(nodes.length+1);
        const addr = prepare(header+1027);
        const v = new DataView(memory.buffer,addr);
        v.setUint32(0,0x31544c46,true);
        v.setUint32(4,nodes.length,true);
        v.setUint32(8,1027,true);
        nodes.forEach(([tag,n,b=0],j)=>{
          v.setUint8(16+16*j,tag);
          v.setUint32(20+16*j,n,true);
          v.setUint32(24+16*j,b,true);
        });
        new Uint8Array(memory.buffer,addr+header,1027).set(Buffer.from(short+long));
        if (start(chunk)) throw Error('start');
        const lengths = [];
        let bytes = '';
        for (;;) {
          const n = next();
          lengths.push(n);
          if (!n) break;
          if (lengths.length > 12) throw Error('restart');
          bytes += Buffer.from(memory.buffer,out(),n).toString('latin1');
        }
        const rows = [1,2].map(i=>`${i}:T400,${long}`).join('');
        if (!bytes.startsWith(rows)) throw Error('key changed text rows');
        runs.push([chunk,lengths,bytes.slice(rows.length)]);
      }
      console.log(JSON.stringify(runs));
    """
    traces = []
    for data, extra in ((original, ""), (mutant, "$")):
        runs = json.loads(subprocess.check_output(["node", "-e", probe], input=data))
        model = "0:" + json.dumps({extra+'$"\n': '$$"\n', extra+"x"*1024: ["$1", {extra: {}}],
                                   extra+"x": "$2"}, separators=(",", ":")) + "\n"
        if [r[0] for r in runs] != [0, 9, 1031, 2**32-1] or any(r[2] != model for r in runs):
            raise ValueError(f"unexpected object model: {runs}")
        lengths = runs[0][1]
        if lengths[:2] != [1031, 1031] or len(lengths) != 8 or lengths[-2:] != [1, 0]:
            raise ValueError(f"unexpected key yield: {lengths}")
        traces.append({"pieces": [row[:2] for row in runs], "model": model.replace("x"*1024, "<1024 x>")})
    return mutant, {"sha256": labels.sha(mutant), "offset": off, "edit": "key dollar flag 0 -> 1",
                    "node": traces, "rejected": "Quote.keyFlag"}


def wrong_pop(original):
    source = LISTING.with_name("encode.wat").read_text()
    old = "(i32.sub (global.get $sp) (i32.const 1))"
    if source.count(old) != 1:
        raise ValueError("expected one stack pop")
    mutant = wat(source.replace(old, old.replace("const 1", "const 0")))
    off, = (i for i, (x, y) in enumerate(zip(original, mutant, strict=True)) if x != y)
    start, code = callers(original)["next"]
    if not start <= off < start + len(code) or (original[off], mutant[off]) != (1, 0):
        raise ValueError("expected a single changed pop constant")
    # [[text,[[]]],text]: the empty leaf should close two parents before
    # the next yield. The following sibling must resume in the root frame.
    probe = r"""
      const m = new WebAssembly.Module(require('fs').readFileSync(0));
      const results = [];
      for (const chunk of [1, 10, 0xffffffff]) {
        const {prepare,start,next,out,memory} = new WebAssembly.Instance(m).exports;
        const a = prepare(112+1024);
        const v = new DataView(memory.buffer,a);
        v.setUint32(0,0x31544c46,true);
        v.setUint32(4,6,true);
        v.setUint32(8,1024,true);
        [[5,2],[5,2],[4,1024],[5,1],[5,0],[4,1024]].forEach(([tag,n],j) => {
          v.setUint8(16+16*j,tag);
          v.setUint32(20+16*j,n,true);
        });
        new Uint8Array(memory.buffer,a+112,1024).fill(120);
        if (start(chunk)) throw Error('start');
        const lengths = [];
        let bytes = '';
        for (;;) {
          const n = next();
          lengths.push(n);
          if (!n) break;
          if (lengths.length > 6) throw Error('restart');
          bytes += Buffer.from(memory.buffer,out(),n).toString('latin1');
        }
        const rows = [1,2].map(i=>`${i}:T400,${'x'.repeat(1024)}`).join('');
        if (!bytes.startsWith(rows)) throw Error('changed rows');
        results.push([chunk,lengths,bytes.slice(rows.length)]);
      }
      console.log(JSON.stringify(results));
    """
    runs = [json.loads(subprocess.check_output(["node", "-e", probe], input=data))
            for data in (original, mutant)]
    for traces, model in zip(runs, ('0:[["$1",[[]]],"$2"]\n', '0:[["$1",[[]],"$2"\n'), strict=True):
        if [row[0] for row in traces] != [1, 10, 2**32-1] or any(row[2] != model for row in traces):
            raise ValueError(f"unexpected pop traces: {runs}")
    if runs[0][0][1] != [1031, 1031, 8, 6, 6, 1, 0] or runs[1][0][1] != [1031, 1031, 8, 5, 5, 1, 0]:
        raise ValueError(f"unexpected close boundary: {runs}")
    return mutant, {"sha256": labels.sha(mutant), "offset": off, "edit": "pop subtracts zero",
                    "node": runs, "rejected": "Flat.popAt"}


def wrong_count(original):
    source = LISTING.with_name("encode.wat").read_text()
    old = "(i32.sub (i32.load (local.get $top)) (i32.const 1))"
    if source.count(old) != 1:
        raise ValueError("expected one container decrement")
    mutant = wat(source.replace(old, old.replace("i32.sub", "i32.add")))
    off, = (i for i, (x, y) in enumerate(zip(original, mutant, strict=True)) if x != y)
    start, code = callers(original)["next"]
    if not start <= off < start + len(code) or (original[off], mutant[off]) != (0x6b, 0x6a):
        raise ValueError("expected one changed subtraction in next")
    runs = []
    for data in (original, mutant):
        result = subprocess.check_output(["node", "-e", """
          const m = new WebAssembly.Module(require('fs').readFileSync(0));
          const {prepare, start, next, out, memory} = new WebAssembly.Instance(m).exports;
          const a = prepare(64);
          const v = new DataView(memory.buffer, a, 64);
          v.setUint32(0, 0x31544c46, true);
          v.setUint32(4, 3, true);
          v.setUint8(16, 5);
          v.setUint32(20, 2, true);
          v.setUint8(48, 2);
          if (start(7)) throw Error('start');
          const pieces = [];
          for (let i = 0; i < 4; i++) {
            const n = next();
            pieces.push(Buffer.from(memory.buffer, out(), n).toString());
            if (!n) break;
          }
          console.log(JSON.stringify(pieces));
        """], input=data)
        runs.append(json.loads(result))
    if runs != [["0:[null", ",true]\n", ""], ["0:[null", ",true\n", ""]]:
        raise ValueError(f"unexpected array traversal traces: {runs!r}")
    return mutant, {"sha256": labels.sha(mutant), "offset": off, "edit": "remaining sub -> add",
                    "chunk": 7, "node": runs, "rejected": "Flat.subtractAt"}


def number_bodies(module):
    result = ("i32",)
    return {"utoa": function(module, 10, ("i64", "i32"), result, ("i32",) * 3 + ("i64",)),
            "umulh": function(module, 11, ("i64",) * 2, ("i64",), ("i64",) * 6),
            "rop": function(module, 12, ("i64",) * 3, ("i64",), ("i64",)),
            "num": function(module, 13, ("i32", "i64"), result,
                            ("i64",) * 2 + ("i32",) * 4 + ("i64",) * 9 + ("i32",) * 5 + ("f64",))}


def body_defs(bodies):
    src = ""
    for name, (_, body) in bodies.items():
        chunks = [str(list(body[i:i+64])) for i in range(0, len(body), 64)]
        src += f"\ndef {name}Bytes : IlkLean.Wasm.Bytes := " + " ++ ".join(chunks) + "\n"
    return src


def value_types(types):
    if not set(types) <= {"i32", "i64", "f64", "v128"}:
        raise ValueError("unexpected Flight value type")
    return "[" + ",".join("." + t for t in types) + "]"


def type_table(module):
    pairs = [f"({value_types(ps)},{value_types(rs)})" for ps, rs in (t.v for t in wasm.decode(module).of("type"))]
    return "\ndef flightTypes : List (List IlkLean.Wasm.ValTy × List IlkLean.Wasm.ValTy) := [" + ",".join(pairs) + "]\n"


def checked_module(module, shifted=False):
    # Independent of the proof's hand-written function records. The body
    # names below are in function-index order (including the test wrapper).
    m = wasm.decode(module)
    names = "prepare start out wrapper ensure next lit hex textrow quote utoa umulh rop num".split()
    # The control has exactly two changed bytes in function 13; all
    # other bytes, including types, initial data and exports, are shared.
    if shifted:
        names[13] = "shiftedNum"
    records = []
    for name, f in zip(names, m.funcs(), strict=True):
        ps, rs = m.of("type")[f.type].v
        records.append(f"⟨{value_types(ps)},{value_types(rs)},{value_types(f.locals)},"
                       f"(decodeBody {name}Bytes).getD []⟩")
    decoded = "".join(f"theorem decoded{i} : (decodeBody {name}Bytes).isSome = true := by decide +kernel\n"
                      for i, name in enumerate(names))
    symbol = "shifted" if shifted else "checked"
    if shifted:
        decoded = "theorem shiftedDecoded : (decodeBody shiftedNumBytes).isSome = true := by decide +kernel\n"
    return ("\nnamespace Quote\nopen IlkLean.Wasm\n" + decoded + "def " + symbol + " : Module := ⟨flightTypes,[" +
            ",\n".join(records) + "],65536⟩\nend Quote\n")


def numeric_source(module):
    src = body_defs(number_bodies(module))
    src += f"def pairsTable : IlkLean.Linux.Bytes := {list(literals(module, 0, 200))}\n"
    # Keep the kernel term shallow: 32 little-endian 128-bit entries per row.
    table = literals(module, 1024, 1024 + 617 * 16)
    words = [int.from_bytes(table[i:i+16], "little") for i in range(0, len(table), 16)]
    rows = [words[i:i+32] for i in range(0, len(words), 32)]
    src += f"def powersTable : List (List Nat) := {rows}\n"
    src += candidate(module, 13, "numBody") + candidate(module, 10, "digitBody")
    return src + (HERE / "Number.lean").read_text() + (HERE / "Product.lean").read_text() + (HERE / "Digits.lean").read_text()


def num_source(module):
    src = "import IlkLean.Wasm\nimport IlkLean.Linux\n" + (PKG / "laws/_flight.ilk.lean").read_text()
    src += body_defs({"lit": leaf(module), **callers(module)})
    src += f"def litTable : IlkLean.Linux.Bytes := {list(literals(module))}\n"
    src += f"def quoteTable : IlkLean.Linux.Bytes := {list(literals(module, 256, 512))}\n"
    src += candidate(module, 5, "fastBody") + candidate(module, 1, "startBody")
    src += (HERE / "Lit.lean").read_text() + (HERE / "Steps.lean").read_text()
    src += (HERE / "Next.lean").read_text().split("def outer :")[0] + "end Next\n"
    src += (HERE / "Resume.lean").read_text().split("abbrev Key")[0] + "end Resume\n"
    return src + type_table(module) + (HERE / "QuoteBase.lean").read_text() + numeric_source(module)


def number_control(original):
    source = LISTING.with_name("encode.wat").read_text()
    old = "(i32.and (f64.lt (local.get $x)"
    if source.count(old) != 1:
        raise ValueError("expected one integer fast-path gate")
    mutant = wat(source.replace(old, old.replace("i32.and", "i32.or")))
    off, = (i for i, (a, b) in enumerate(zip(original, mutant, strict=True)) if a != b)
    start, body = number_bodies(original)["num"]
    if not start <= off < start + len(body) or (original[off], mutant[off]) != (0x71, 0x72):
        raise ValueError("expected i32.and -> i32.or")
    probe = r"""
      const m = new WebAssembly.Module(require('fs').readFileSync(0));
      const {prepare, number, memory, out} = new WebAssembly.Instance(m).exports;
      prepare(32);
      const bits = new DataView(new ArrayBuffer(8));
      console.log(JSON.stringify([-0, NaN, Infinity, -Infinity, 10, 1.5, -1.5, 0.1].map(x => {
        bits.setFloat64(0,x);
        const n = number(bits.getBigInt64(0));
        return Buffer.from(memory.buffer,out(),n).toString();
      })));
    """
    runs = [json.loads(subprocess.check_output(["node", "-e", probe], input=m)) for m in (original, mutant)]
    same = ['"$-0"', '"$NaN"', '"$Infinity"', '"$-Infinity"', '10']
    if runs != [same + ['1.5', '-1.5', '0.1'], same + ['1', '-1', '0']]:
        raise ValueError(f"unexpected integer gate traces: {runs}")
    return mutant, {"sha256": labels.sha(mutant), "offset": off, "edit": "integer gate and -> or",
                    "node": runs, "rejected": "Decimal.testGate"}


def number_stream(module):
    # The deepest live frame ends at byte 11776, immediately before the
    # formatter scratch. Reuse a text slice on either side of that walk.
    probe = r"""
      const mod = new WebAssembly.Module(require('fs').readFileSync(0));
      const text = 'x'.repeat(98000);
      const nodes = [[5,4],[4,text.length]];
      for (let i=0; i<63; ++i) nodes.push([5,1]);
      const samples = [0,-0,10,-10,99999999,100000000,100000001,9007199254740991,
                       -9007199254740991,Infinity,-Infinity,NaN];
      nodes.push([3,0,-9007199254740991], [5,samples.length]);
      for (const x of samples) nodes.push([3,0,x]);
      nodes.push([4,text.length]);
      const size = 16*(nodes.length+1), a = Buffer.alloc(size+text.length);
      a.writeUInt32LE(0x31544c46); a.writeUInt32LE(nodes.length,4); a.writeUInt32LE(text.length,8);
      nodes.forEach(([tag,n,x],i)=>{
        const p = 16*(i+1); a[p]=tag; a.writeUInt32LE(n,p+4);
        if (Number.isNaN(x)) a.writeBigUInt64LE(0xfff0000000000001n,p+8);
        else if (tag===3) a.writeDoubleLE(x,p+8);
      });
      a.write(text,size);
      const rows = [1,2].map(i=>`${i}:T${text.length.toString(16)},${text}`).join('');
      const deep = '['.repeat(63)+'-9007199254740991'+']'.repeat(63);
      const values = samples.map(x=>Object.is(x,-0)?'$-0':Number.isFinite(x)?x:'$'+x);
      const model = `0:["$1",${deep},${JSON.stringify(values)},"$2"]\n`;
      const expected = Buffer.from(rows+model);
      const traces = [];
      for (const chunk of [0,1,17,98009,0xffffffff]) {
        const {prepare, memory, start, out, next} = new WebAssembly.Instance(mod).exports;
        const p = prepare(a.length); new Uint8Array(memory.buffer,p,a.length).set(a);
        if (start(chunk)) throw Error('start');
        const parts = [], lengths = [];
        for (let j=0; j<=2*nodes.length+2; ++j) {
          const n = next(); lengths.push(n);
          if (!n) break;
          parts.push(Buffer.from(new Uint8Array(memory.buffer,out(),n)));
        }
        if (lengths.at(-1)!==0 || !Buffer.concat(parts).equals(expected)) throw Error('number stream');
        traces.push([chunk,lengths,memory.buffer.byteLength/65536]);
      }
      console.log(JSON.stringify({model,bytes:expected.length,traces}));
    """
    return json.loads(subprocess.check_output(["node", "-e", probe], input=module))


def split_control(original):
    source = LISTING.with_name("encode.wat").read_text()
    old = "(i64.div_u (local.get $v) (i64.const 100000000))"
    if source.count(old) != 1:
        raise ValueError("expected one eight-digit split")
    mutant = wat(source.replace(old, old.replace("100000000", "100000001")))
    off, = (i for i, (a, b) in enumerate(zip(original, mutant, strict=True)) if a != b)
    start, body = number_bodies(original)["utoa"]
    if not start <= off < start + len(body) or mutant[off] != original[off] + 1:
        raise ValueError("expected a one-byte divisor increment in utoa")
    probe = r"""
      const m = new WebAssembly.Module(require('fs').readFileSync(0));
      const {prepare, number, memory, out} = new WebAssembly.Instance(m).exports;
      prepare(32);
      const bits = new DataView(new ArrayBuffer(8));
      const samples = [99999999, 100000000, 100000001, -100000000];
      console.log(JSON.stringify(samples.map(x => {
        bits.setFloat64(0,x);
        const n = number(bits.getBigInt64(0));
        return Buffer.from(memory.buffer,out(),n).toString();
      })));
    """
    runs = [json.loads(subprocess.check_output(["node", "-e", probe], input=m)) for m in (original, mutant)]
    if runs != [['99999999', '100000000', '100000001', '-100000000'],
                ['99999999', '000000000', '100000001', '-000000000']]:
        raise ValueError(f"unexpected utoa split traces: {runs}")
    return mutant, {"sha256": labels.sha(mutant), "offset": off, "edit": "utoa divisor 100000000 -> 100000001",
                    "node": runs, "rejected": "Decimal.divisor"}


def arithmetic_control(original):
    source = LISTING.with_name("encode.wat").read_text()
    old = "(i64.or (i64.add (call $umulh"
    if source.count(old) != 1:
        raise ValueError("expected one rop sticky bit")
    mutant = wat(source.replace(old, old.replace("i64.or", "i64.xor")))
    off, = (i for i, (a, b) in enumerate(zip(original, mutant, strict=True)) if a != b)
    start, body = number_bodies(original)["rop"]
    if not start <= off < start + len(body) or (original[off], mutant[off]) != (0x84, 0x85):
        raise ValueError("expected i64.or -> i64.xor in rop")
    probe = r"""
      const m = new WebAssembly.Module(require('fs').readFileSync(0));
      const {prepare, number, memory, out} = new WebAssembly.Instance(m).exports;
      prepare(32);
      const bits = new DataView(new ArrayBuffer(8));
      console.log(JSON.stringify([1, 0.1, 0.013, Number.MIN_VALUE].map(x => {
        bits.setFloat64(0,x);
        const n = number(bits.getBigInt64(0));
        return Buffer.from(memory.buffer,out(),n).toString();
      })));
    """
    runs = [json.loads(subprocess.check_output(["node", "-e", probe], input=m)) for m in (original, mutant)]
    if runs != [["1", "0.1", "0.013", "5e-324"], ["1", "0.1", "0.012999999999999999", "4e-324"]]:
        raise ValueError(f"unexpected rop traces: {runs}")
    return mutant, {"sha256": labels.sha(mutant), "offset": off, "edit": "rop sticky or -> xor",
                    "node": runs, "rejected": "Decimal.roundBit"}


def tie_control(original):
    source = LISTING.with_name("encode.wat").read_text()
    old = "(i64.and (local.get $s) (i64.const 1))"
    if source.count(old) != 1:
        raise ValueError("expected one midpoint parity test")
    mutant = wat(source.replace(old, old.replace("const 1", "const 0")))
    off, = (i for i, (a, b) in enumerate(zip(original, mutant, strict=True)) if a != b)
    start, body = number_bodies(original)["num"]
    if not start <= off < start + len(body) or (original[off], mutant[off]) != (1, 0):
        raise ValueError("expected parity mask 1 -> 0 in num")
    probe = r"""
      const m = new WebAssembly.Module(require('fs').readFileSync(0));
      const {prepare, number, memory, out} = new WebAssembly.Instance(m).exports;
      prepare(32);
      const bits = new DataView(new ArrayBuffer(8));
      console.log(JSON.stringify([0.25, 0.5, 0.75, -0.75].map(x => {
        bits.setFloat64(0, Math.sign(x)*(2**50+Math.abs(x)));
        const n = number(bits.getBigInt64(0));
        return Buffer.from(memory.buffer,out(),n).toString();
      })));
    """
    runs = [json.loads(subprocess.check_output(["node", "-e", probe], input=m)) for m in (original, mutant)]
    prefix = "1125899906842624."
    expected = [[prefix+"2", prefix+"5", prefix+x, "-"+prefix+x] for x in ("8", "7")]
    if runs != expected:
        raise ValueError(f"unexpected nearest-even traces: {runs}")
    return mutant, {"sha256": labels.sha(mutant), "offset": off, "edit": "num midpoint parity mask 1 -> 0",
                    "node": runs, "rejected": "Decimal.tieMask"}


def layout_control(original):
    source = LISTING.with_name("encode.wat").read_text()
    old = "(i32.gt_s (local.get $n) (i32.const -6))"
    if source.count(old) != 1:
        raise ValueError("expected one fixed fraction threshold")
    mutant = wat(source.replace(old, old.replace("-6", "-5")))
    off, = (i for i, (a, b) in enumerate(zip(original, mutant, strict=True)) if a != b)
    start, body = number_bodies(original)["num"]
    if not start <= off < start + len(body) or (original[off], mutant[off]) != (122, 123):
        raise ValueError("expected -6 -> -5 in num")
    probe = r"""
      const m = new WebAssembly.Module(require('fs').readFileSync(0));
      const {prepare, number, memory, out} = new WebAssembly.Instance(m).exports;
      prepare(32);
      const bits = new DataView(new ArrayBuffer(8));
      console.log(JSON.stringify([1e-7, 1e-6, -1e-6, 1e-5, 1e20, 1e21].map(x => {
        bits.setFloat64(0, x);
        const n = number(bits.getBigInt64(0));
        return Buffer.from(memory.buffer,out(),n).toString();
      })));
    """
    runs = [json.loads(subprocess.check_output(["node", "-e", probe], input=m)) for m in (original, mutant)]
    if runs != [["1e-7", x, "-"+x, "0.00001", "1"+"0"*20, "1e+21"] for x in ("0.000001", "1e-6")]:
        raise ValueError(f"unexpected fixed/scientific traces: {runs}")
    return mutant, {"sha256": labels.sha(mutant), "offset": off, "edit": "num fixed threshold -6 -> -5",
                    "node": runs, "rejected": "Decimal.layoutLimit"}


def scratch_control(original):
    # Move both the backwards writer and the copy end. A byte-only test
    # cannot see this: the last digit lands just past the scratch area.
    source = LISTING.with_name("encode.wat").read_text()
    if source.count("(i32.const 11808)") != 6:
        raise ValueError("unexpected scratch endpoints")
    mutant = wat(source.replace("(i32.const 11808)", "(i32.const 11809)", 2))
    offsets = [i for i, (x, y) in enumerate(zip(original, mutant, strict=True)) if x != y]
    start, body = number_bodies(original)["num"]
    if len(offsets) != 2 or not all(start <= i < start + len(body) and mutant[i] == original[i]+1 for i in offsets):
        raise ValueError("expected two changed scratch endpoints in num")
    probe = r"""
      const mod = new WebAssembly.Module(require('fs').readFileSync(0));
      console.log(JSON.stringify([42,1.5].map(x => {
        const {prepare,memory,start,next,out} = new WebAssembly.Instance(mod).exports;
        const a = Buffer.alloc(32); a.writeUInt32LE(0x31544c46); a.writeUInt32LE(1,4);
        a[16]=3; a.writeDoubleLE(x,24);
        const p=prepare(32); new Uint8Array(memory.buffer,p,32).set(a);
        if (start(64)) throw Error('start');
        const n=next(), text=Buffer.from(memory.buffer,out(),n).toString();
        if (!n || next()) throw Error('terminal');
        return [text,new Uint8Array(memory.buffer)[11808]];
      })));
    """
    runs = [json.loads(subprocess.check_output(["node", "-e", probe], input=m)) for m in (original, mutant)]
    if runs != [[["0:42\n", last], ["0:1.5\n", 0]] for last in (0, 50)]:
        raise ValueError(f"unexpected scratch traces: {runs}")
    return mutant, {"sha256": labels.sha(mutant), "offsets": offsets, "node": runs,
                    "edit": "integer scratch end 11808 -> 11809", "rejected": "Decimal.toDigits"}


def number_controls(module, subset):
    shifted, scratch = scratch_control(module)
    mutant, control = number_control(module)
    split, split_mutant = split_control(module)
    arithmetic, sticky = arithmetic_control(module)
    parity, tie = tie_control(module)
    boundary, layout = layout_control(module)
    for data, target, stop in ((shifted, scratch, "theorem fallback "),
                               (mutant, control, "theorem conversion "),
                               (split, split_mutant, "theorem splitEight "),
                               (arithmetic, sticky, "theorem ropRun "),
                               (parity, tie, "def scene "),
                               (boundary, layout, "theorem signedWord ")):
        src = num_source(data)
        if data == boundary:
            trim = (HERE / "Trim.lean").read_text()
            src = (src[:src.index("theorem negZero ")] + "end Decimal\n" + trim[:trim.index("theorem lastDec ")]
                   + trim[trim.index("theorem layoutLimit "):])
        if data == parity:
            src = src[:src.index("theorem negZero ")] + "end Decimal\n" + (HERE / "Select.lean").read_text()
        src = src[:src.index(stop)] + "end Decimal\n"
        names = ["Decimal." + name for name in re.findall(r"^theorem (\w+)", src.split("namespace Decimal\n", 1)[1], re.M)]
        findings = subset_gate.check_source(src, "pkg", subset)
        if findings:
            raise ValueError(str(findings))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "NumberCheck.lean"
            path.write_text(src + "\n" + subset_gate.audit_text(names))
            p = subprocess.run(["lake", "env", "lean", str(path)], cwd=LEAN,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        name = target["rejected"].split(".")[1]
        marker = ":= rfl" if data in (mutant, shifted) else "refine rfl"
        line = src[:src.index(marker, src.index(f"theorem {name} "))].count("\n") + 1
        if p.returncode != 1 or not re.search(
                rf"NumberCheck\.lean:{line}:\d+: error: Type mismatch\s+rfl\b", p.stdout):
            raise RuntimeError(f"expected Decimal.{name} rejection: " + p.stdout[:1500])
    scratch["region_rejection"] = "Quote.denyShift; Quote.shiftSite: function 10 [11807,11809)"
    return control, split_mutant, sticky, tie, layout, scratch, shifted


def inputs(module):
    files = [Path(__file__).resolve(), HERE / "Lit.lean", HERE / "Next.lean", HERE / "Resume.lean",
             HERE / "Flat.lean", HERE / "Array.lean", HERE / "QuoteBase.lean", HERE / "Quote.lean", HERE / "Scan.lean",
             HERE / "Window.lean", HERE / "Scalar.lean", HERE / "Wtf.lean", HERE / "ED.lean", HERE / "Loop.lean",
             HERE / "Text.lean", HERE / "Classify.lean", HERE / "Row.lean", HERE / "Hex.lean", HERE / "Emit.lean",
             HERE / "Root.lean", HERE / "Mixed.lean", HERE / "Nested.lean", HERE / "Number.lean",
             HERE / "Steps.lean", HERE / "Product.lean", HERE / "Digits.lean", HERE / "NumberNode.lean",
             HERE / "Scale.lean", HERE / "Bounds.lean", HERE / "Grid.lean", HERE / "Select.lean",
             HERE / "WindowLaw.lean", HERE / "Decision.lean", HERE / "Shortest.lean", HERE / "Trim.lean",
             HERE / "Tables.lean", HERE / "Pieces.lean", HERE / "Fixed.lean", HERE / "Scientific.lean", HERE / "Layout.lean",
             HERE / "Access.lean", HERE / "Whole.lean", HERE / "Regions.lean", HERE / "Passage.lean", HERE / "Exports.lean",
             HERE / "Flow.lean", HERE / "Traversal.lean",
             HERE / "RegionFrame.lean", HERE / "RegionControl.lean", HERE / "RegionGrowth.lean", PKG / "laws/_flight.ilk.lean",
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
        print("$lit receipt inputs match; Lean not run. No ledger verdict.")
        return
    mutant = controls(module)
    wrong, changed_byte = wrong_address(module)
    cursor, cursor_control = wrong_cursor(module)
    count, count_control = wrong_count(module)
    nested, pop_control = wrong_pop(module)
    object_bytes, key_control = wrong_key(module)
    reset, reset_control = wrong_reset(module)
    third, third_control = mixed_ids(module)
    growth, growth_control = growth_boundary(module)
    numeric_stream = number_stream(module)
    arrays = array_cases(module)
    strings = string_cases(module)
    text_arrays = text_array_cases(module)
    subset = subset_gate.load_subset()
    findings = subset_gate.check_files(driver.lib_files(), "lib", subset)
    if findings:
        raise ValueError(str(findings))
    subprocess.run(["lake", "build", "IlkLean.Wasm", "IlkLean.Linux"], cwd=LEAN, check=True)
    number_mutant, split_mutant, sticky, tie, layout, scratch, shifted = number_controls(module, subset)
    proof = (HERE / "Lit.lean").read_text()
    laws = (PKG / "laws/_flight.ilk.lean").read_text()
    names = ["Lit.witness", "Lit.copyStep", "Lit.run", "Lit.emit", "Lit.table",
             "Lit.pop", "Lit.returning", "Lit.internal"]
    steps = (HERE / "Steps.lean").read_text()
    extra = steps + (HERE / "Next.lean").read_text()
    caller_names = ["Next." + name for name in re.findall(r"^theorem (\w+)", steps.split("end Next")[0] + (HERE / "Next.lean").read_text(), re.M)]
    resume = (HERE / "Resume.lean").read_text()
    resume_names = ["Resume." + name for name in re.findall(r"^theorem (\w+)", resume, re.M)]
    passage = (HERE / "Passage.lean").read_text()
    flat = (HERE / "Flat.lean").read_text() + "\n" + (HERE / "Array.lean").read_text()
    flat_names = ["Flat." + name for name in re.findall(r"^theorem (\w+)", steps.split("namespace Flat")[1] + flat, re.M)]
    quote_base = (HERE / "QuoteBase.lean").read_text()
    quoting = "\n".join((HERE / name).read_text() for name in
                         ("Quote.lean", "Scan.lean", "Window.lean", "Scalar.lean", "Wtf.lean", "ED.lean", "Loop.lean",
                          "Text.lean", "Classify.lean", "Row.lean", "Hex.lean", "Emit.lean", "Root.lean", "Mixed.lean"))
    quote_mutants = quote_controls(module, quote_base + quoting, subset)
    for data in (module, mutant, wrong, cursor, count, nested, growth, reset, third, object_bytes):
        _, body = leaf(data)
        src = ("import IlkLean.Wasm\nimport IlkLean.Linux\n" + laws + "\n"
               f"def litTable : IlkLean.Linux.Bytes := {list(literals(data))}\n"
               f"def litBytes : IlkLean.Wasm.Bytes := {list(body)}\n" + proof)
        audited = names
        if data != mutant:
            src += body_defs(callers(data))
            src += candidate(data, 5, "fastBody") + extra
            audited = names + caller_names
            if data == growth:
                # Stop before the symbolic shift, which can exhaust reduction
                # depth on a wrong bias. Check the exact PC 26 step instead.
                src = src[:src.index("theorem request ")] + "end Next\n"
                audited = names + caller_names[:caller_names.index("Next.rounding")+1]
            if data in (module, cursor, count, nested, reset, third, object_bytes):
                src += "\n" + candidate(data, 1, "startBody") + resume
                audited += resume_names
                if data in (module, count, nested, reset, third, object_bytes):
                    src += "\n" + passage + flat
                    audited += ["Quote." + name for name in re.findall(r"^theorem (\w+)", passage, re.M)]
                    audited += flat_names
                if data in (module, reset, third, object_bytes):
                    src += f"\ndef quoteTable : IlkLean.Linux.Bytes := {list(literals(data, 256, 512))}\n"
                    src += candidate(data, 7, "hexBody") + candidate(data, 9, "quoteBody") + candidate(data, 8, "textBody")
                    numbers = numeric_source(data) + (HERE / "Tables.lean").read_text()
                    if data == module:
                        # Exhaust the exponent domain once, on the checked table.
                        numbers += "\n".join((HERE / name).read_text() for name in
                                             ("Scale.lean", "Bounds.lean", "Grid.lean", "Select.lean",
                                              "WindowLaw.lean", "Decision.lean", "Shortest.lean", "Trim.lean",
                                              "Pieces.lean", "Fixed.lean", "Scientific.lean", "Layout.lean"))
                    # The key control stops before numeric dispatch; the ID
                    # controls only need the reference and pass-switch prefixes.
                    tail = quoting
                    if data == module:
                        tail += (HERE / "NumberNode.lean").read_text()
                    if data in (module, object_bytes):
                        tail += (HERE / "Nested.lean").read_text()
                    if data == module:
                        tail += checked_module(data) + (HERE / "Access.lean").read_text() + (HERE / "Whole.lean").read_text()
                        tail += (HERE / "Regions.lean").read_text() + (HERE / "Exports.lean").read_text()
                        tail += (HERE / "Flow.lean").read_text() + (HERE / "Traversal.lean").read_text()
                        tail += (HERE / "RegionFrame.lean").read_text()
                        tail += body_defs({"shiftedNum": number_bodies(shifted)["num"]}) + checked_module(shifted, shifted=True)
                        tail += (HERE / "RegionControl.lean").read_text()
                    src += type_table(data) + quote_base + numbers + tail
                    audited += ["Decimal." + name for name in re.findall(r"^theorem (\w+)", numbers, re.M)]
                    audited += ["Quote." + name for name in re.findall(r"^theorem (\w+)", quote_base + tail, re.M)]
                    if data == object_bytes:
                        src = src[:src.index("theorem enterKey ")] + "end Quote\n"
                        audited = audited[:audited.index("Quote.keyFlag")+1]
        findings = subset_gate.check_source(src, "pkg", subset)
        if findings:
            raise ValueError(str(findings))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "LitCheck.lean"
            path.write_text(src + "\n" + subset_gate.audit_text(audited))
            cmd = ["lake", "env", "lean"]
            if data == module:
                cmd += ["-R", d, "-o", str(path.with_suffix(".olean"))]
            p = subprocess.run(cmd + [str(path)], cwd=LEAN,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            if data == module and not p.returncode:
                # This separate execution is a sample, never a theorem or axiom.
                growth_path = Path(d) / "Growth.lean"
                growth_path.write_text("import LitCheck\n" + (HERE / "RegionGrowth.lean").read_text())
                sample = subprocess.check_output(["lake", "env", "lean", "--run", str(growth_path)],
                                                 cwd=LEAN, env={**os.environ, "LEAN_PATH": d}, text=True).strip()
                if sample != "growth region witness: 12008,6,1,0; pages 3 -> 4":
                    raise RuntimeError(sample)
        if data == module:
            if p.returncode:
                raise RuntimeError(p.stdout[:5000])
            findings = subset_gate.audit_axioms(p.stdout, audited, subset)
            if findings:
                raise RuntimeError(str(findings))
            audit = [line for line in p.stdout.splitlines() if line.startswith(("'Lit.", "'Next.", "'Resume.", "'Flat.", "'Quote.", "'Decimal."))]
            print(p.stdout.strip())
        elif data == mutant:
            # Reject compiler failures, timeouts and unrelated proof errors as evidence.
            lines = src.splitlines()
            witness, = (i for i, line in enumerate(lines, 1) if "some 103 := rfl" in line)
            if p.returncode != 1 or not re.search(
                    rf"LitCheck\.lean:{witness}:\d+: error: Type mismatch\s+rfl\b", p.stdout):
                raise RuntimeError("expected witness rejection: " + p.stdout[:1000])
        elif data == object_bytes:
            line = src[:src.index("  refine rfl", src.index("theorem keyFlag "))].count("\n") + 1
            if p.returncode != 1 or not re.search(
                    rf"LitCheck\.lean:{line}:\d+: error: Type mismatch\s+rfl\b", p.stdout):
                raise RuntimeError("expected Quote.keyFlag rejection: " + p.stdout[:1200])
        elif data == third:
            site = src.index("    have c : Steps formatter 5", src.index("theorem refPrefix "))
            line = src[:src.index("      refine rfl", site)].count("\n") + 1
            if p.returncode != 1 or not re.search(
                    rf"LitCheck\.lean:{line}:\d+: error: Type mismatch\s+rfl\b", p.stdout):
                raise RuntimeError("expected Quote.refPrefix rejection: " + p.stdout[:1200])
        elif data == reset:
            switch = src.index("    have switch : Clean M 17", src.index("theorem switchRoute "))
            line = src[:src.index("      refine rfl", switch)].count("\n") + 1
            if p.returncode != 1 or not re.search(
                    rf"LitCheck\.lean:{line}:\d+: error: Type mismatch\s+rfl\b", p.stdout):
                raise RuntimeError("expected Quote.switchRoute rejection: " + p.stdout[:1200])
        elif data == growth:
            line = src[:src.index("  refine rfl", src.index("theorem rounding "))].count("\n") + 1
            if p.returncode != 1 or not re.search(
                    rf"LitCheck\.lean:{line}:\d+: error: Type mismatch\s+rfl\b", p.stdout):
                raise RuntimeError("expected Next.rounding rejection: " + p.stdout[:1200])
        elif data == nested:
            site = src.index("    have one : step", src.index("theorem popAt "))
            line = src[:src.index("      refine rfl", site)].count("\n") + 1
            if p.returncode != 1 or not re.search(
                    rf"LitCheck\.lean:{line}:\d+: error: Type mismatch\s+rfl\b", p.stdout):
                raise RuntimeError("expected Flat.popAt rejection: " + p.stdout[:1200])
        elif data == count:
            line = src[:src.index("  refine rfl", src.index("theorem subtractAt "))].count("\n") + 1
            if p.returncode != 1 or not re.search(
                    rf"LitCheck\.lean:{line}:\d+: error: Type mismatch\s+rfl\b", p.stdout):
                raise RuntimeError("expected Flat.subtractAt rejection: " + p.stdout[:1000])
        else:
            # The candidate must still decode. Only the checked call arguments disagree.
            theorem = "enter" if data == wrong else "yieldPath"
            line = src[:src.index("| mk x y =>", src.index(f"theorem {theorem} "))].count("\n") + 1
            if p.returncode != 1 or not re.search(
                    rf"LitCheck\.lean:{line}:\d+: error: Type mismatch\s+rfl\b", p.stdout):
                raise RuntimeError(f"expected {theorem} rejection: " + p.stdout[:1000])
    offset, body = leaf(module)
    if inputs(wasmgate.check(LISTING)) != key:
        raise RuntimeError("inputs changed during proof replay")
    receipt = {"cells": {"encode/wasm": wasmgate.identity(module)}, "inputs": key,
               "scope": ("Quote.wholeEncoder: checked 14 bodies and fresh image, prepare/upload/start/next/out through zero "
                         "on the nested domain below; live page bounds for every memory access including scratch, "
                         "growth and preservation outside logged writes; Quote.regionalEncoder adds the region whitelist "
                         "for inspectStream-certified runs only, not universally; "
                         "Quote.longStrings discharges StringRule including SIMD and text emission; "
                         "Quote.bySegments derives the same whitelist without replay given one open local rule "
                         "(DispatchRule from model PC 188 after separator handling); "
                         "fresh canonical fixed roots, canonical flat literal arrays with n+1 < 2^27 nodes, "
                         "well-formed one-node string roots with aligned output base + text row bytes "
                         "+ 6*fieldA + 122 <= 2^32, and nonempty flat mixed arrays of strings and fixed "
                         "literals with n+1 < 2^27 nodes, B+65552 <= 2^32 and B+encoded length+6*max "
                         "string bytes+14*n+122 <= 2^32 (B = aligned output base); "
                         "well-formed mixed arrays, objects, strings, fixed literals, all binary64 numbers "
                         "including signed zero, infinities and all NaN payloads with < 2^27 total nodes, "
                         "at most 64 live frames, B+65552 <= 2^32 and B+encoded length+6*max key or string bytes"
                         "+120 <= 2^32, including empty containers, quoted keys and multi-level closes; "
                         "both passes indexed by preceding text count across cache refresh, growth and yields; initialized tables, "
                         "assuming required growth succeeds; "
                          "all i32 chunks, exported calls through zero, concatenation to draft Flight.encode; "
                           "uploaded in-bounds heap slices for every addressable node; "
                           "internal valid WTF-8 quote through return, "
                          "all lengths fitting disjoint source and sixfold reservation, exact draft Flight.quote "
                           "and confined stores; internal textrow through return equals draft Flight.isTextRow "
                           "for readable valid WTF-8 below 2^31 bytes; nonzero unsigned i32 hex; pass-zero PC 36-80 "
                           "text row against textRowsGo and pass-one PC 253-348 reference against scalar "
                           "(from PC 137 at depth zero), assuming matching slices, nonwrapping ID and capacity; "
                           "finite exported string/key/text-array stream witnesses; "
                         "internal num special paths through return, finite sign and integer gate, exact integers "
                         "below 2^53 through utoa, scratch, copy and return against draft numberText, "
                         "utoa below 10^17; unsigned high product, rop for 63-bit limbs and even inputs; "
                         "Schubfach unpack, scaling and all three products through PC 217 with initialized powers, "
                         "floor and rounding interval at k for 0 < m < 2^53 and -1074 <= e <= 971; "
                         "PC 217 to 322 including tens, units and nearest-even, normalized coefficient equals draft "
                         "Flight.shortest for the same domain, PC 67 through 322 on finite nonzero gate misses; "
                         "with digit table, scratch digits and trailing-zero loop to PC 356 plus layout dispatch; "
                         "fixed and scientific layout through return against draft toStringPos; all binary64 numberText "
                         "at p >= 65536, p+25 in memory and below 2^32, with caller and initialized tables, "
                         "writes only scratch [11776,11808) and output; no unrestricted encoder proof"),
               "callers": {name: {"offset": start, "bytes": len(code), "sha256": labels.sha(code)}
                           for name, (start, code) in {**callers(module), **number_bodies(module)}.items()},
               "offset": offset, "body": body.hex(),
                "audit": audit,
                "number_mutant": number_mutant,
                "split_mutant": split_mutant,
                "arithmetic_mutant": sticky,
                "tie_mutant": tie,
                "layout_mutant": layout,
                "scratch_mutant": scratch,
                "region_sample": sample,
                "number_stream": numeric_stream,
                "quote_mutants": quote_mutants,
                "string_node_cases": strings,
               "text_array_cases": text_arrays,
               "array_node_cases": arrays,
               "array_mutant": count_control,
               "pop_mutant": pop_control,
               "key_mutant": key_control,
               "resume_mutant": cursor_control,
               "reset_mutant": reset_control,
               "third_reference_mutant": third_control,
               "growth_mutant": growth_control,
               "caller_mutant": {"sha256": labels.sha(wrong), "offset": changed_byte,
                                 "edit": "null source 288 -> 292", "node": ["0:null\n", "0:true\n"],
                                 "rejected": "Next.enter"},
               "mutant": {"sha256": labels.sha(mutant), "edit": "i32.add -> i32.sub",
                                           "node": [103, 97], "rejected": "Lit.witness"}}
    RECEIPT.write_text(json.dumps(receipt, indent=2) + "\n")
    print(wasmgate.identity(module), key["module"], offset, body.hex())
    print(receipt["scope"])
    print("Rejected scratch endpoint, leaf, address, saved-cursor, array-counter, nested pop, key dollar, integer gate, utoa divisor, rop sticky bit, tie parity, fixed threshold, growth rounding, ID reset, third ID, escape, SIMD threshold, ctz, surrogate, hex width and text threshold mutants.")


if __name__ == "__main__":
    main()
