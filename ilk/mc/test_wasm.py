"""Tests for the WebAssembly listings (wasm.py, and mclist.py for the file). Stdlib only.

    python3 ilk/mc/test_wasm.py                         # from the repository root
    WASM_SEQS=1000000 WASM_JOBS=8 python3 ilk/mc/test_wasm.py Random   # the million sequences (run it on tosh)

The random modules: instruction sequences drawn from every row of wasm.toml with random immediates, balanced blocks
(block, loop, if, else), branches to every depth and past it, and, in a share of them, bytes that are not canonical: padded
LEB128s in instructions and fields, locals split into runs, an opcode outside the table, an unneeded data count section,
custom sections at every place. "Valid" here means every instruction decodes and the blocks nest; the sequences are
not type-checked, because the round trip does not depend on types (engines' validation is wasmcheck.py's business)."""
import os
import random
import struct
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import mclist  # noqa: E402
import wasm  # noqa: E402
from wasm import Field, Func, Ins, Module  # noqa: E402

HELLO = ROOT / "proto/hello.ilk/demo/hello.wasi.ilk.wasm.htm"
VALS = ["i32", "i64", "f32", "f64"]
INTS = [0, 1, -1, 63, 64, -64, -65, 127, 128, 255, 256, 65536, 2**31 - 1, -2**31, 2**20 + 3]
LEBMAX = {"u": 5, "s32": 5, "s33": 5, "s64": 10}


def pad_u(v, n):
    """v as an unsigned LEB128 of exactly n bytes (n at least its shortest length)."""
    out = bytearray()
    for i in range(n):
        b = v & 0x7F
        v >>= 7
        out.append(b | (0x80 if i < n - 1 else 0))
    assert v == 0
    return bytes(out)


def pad_s(v, n):
    out = bytearray()
    for i in range(n):
        b = v & 0x7F
        v >>= 7
        out.append(b | (0x80 if i < n - 1 else 0))
    return bytes(out)


def leb_len(b):
    return len(b)


class Gen:
    """Random modules (wasm.Module) for the round trip. odd: how often a non-canonical encoding is drawn."""

    def __init__(self, rnd, odd=0.05):
        self.r, self.odd = rnd, odd
        self.ops = list(wasm.table()[0].values())
        self.body_ops = [o for o in self.ops if o.name not in ("else", "end")]

    def u(self, v, kind="u"):
        """The canonical or (sometimes) a padded LEB of v."""
        c = wasm.uleb(v) if kind == "u" else wasm.sleb(v)
        if self.r.random() < self.odd:
            n = self.r.randint(len(c), LEBMAX[kind])
            return pad_u(v, n) if kind == "u" else pad_s(v, n)
        return c

    def idx(self, hi=6):
        return self.r.choice([0, 0, 1, 2, self.r.randrange(hi + 1), self.r.randrange(200)])

    def imm(self, op, depth, ntypes):
        r, k = self.r, op.imm
        if k == "-" or k in ("mem", "mm"):
            return ()
        if k == "bt":
            x = r.random()
            return ("",) if x < 0.5 else (r.choice(VALS),) if x < 0.8 else (r.randrange(ntypes),)
        if k == "l":
            return (r.randrange(depth + 2),)
        if k == "lt":
            return (tuple(r.randrange(depth + 2) for _ in range(r.randrange(4))), r.randrange(depth + 1))
        if k in ("f", "loc", "glo", "tab", "d", "e", "dm"):
            return (self.idx(),)
        if k == "ci":
            return (r.randrange(ntypes), r.choice([0, 0, 1]))
        if k == "sel":
            return ((r.choice(VALS + ["funcref"]),),)
        if k in wasm.NATURAL:
            nat = wasm.NATURAL[k]
            return (r.choice([nat, nat, nat, 0, r.randrange(nat + 2)]), r.choice([0, 0, 8, 4096, r.getrandbits(32)]))
        if k == "i32":
            return (r.choice(INTS + [r.getrandbits(32) - 2**31]),)
        if k == "i64":
            return (r.choice(INTS + [r.getrandbits(64) - 2**63, 2**63 - 1, -2**63]),)
        if k == "f32":
            return (r.choice([0, 0x3FC00000, 0x7FC00000, 0xFF800000, 0x7F800001, 0x80000000, 1, r.getrandbits(32)]),)
        if k == "f64":
            return (r.choice([0, 0x3FF8000000000000, 0x7FF8000000000000, 0xFFF0000000000000, 1, r.getrandbits(64)]),)
        if k == "v16":
            return (bytes(r.getrandbits(8) for _ in range(16)),)
        if k == "ln":
            return (r.randrange(4),)
        if k == "ht":
            return (r.choice([0x70, 0x6F]),)
        if k in ("et", "tt"):
            return (self.idx(), r.choice([0, 1]))
        raise AssertionError(k)

    def raw(self, op, imm):
        """Bytes for (op, imm) with padded LEBs: the same instruction, not canonical. None when it has no LEB."""
        k = op.imm
        pre = op.prefix() if op.code < 0x100 else bytes([op.code >> 8]) + self.u(op.code & 0xFF)
        if k in ("l", "f", "loc", "glo", "tab", "d", "e"):
            body = self.u(imm[0])
        elif k in ("ci", "et", "tt"):
            body = self.u(imm[0]) + self.u(imm[1])
        elif k in wasm.NATURAL:
            body = self.u(imm[0]) + self.u(imm[1])
        elif k == "i32":
            body = self.u(imm[0], "s32")
        elif k == "i64":
            body = self.u(imm[0], "s64")
        elif k == "lt":
            body = self.u(len(imm[0])) + b"".join(self.u(d) for d in imm[0]) + self.u(imm[1])
        elif k == "bt" and isinstance(imm[0], int):
            body = self.u(imm[0], "s33")
        elif k == "mem":
            body = self.u(0)
        elif k == "mm":
            body = self.u(0) + self.u(0)
        elif k == "dm":
            body = self.u(imm[0]) + self.u(0)
        else:
            return None
        b = pre + body
        return b if b != wasm.enc(Ins(op, imm)) else None

    def body(self, n, ntypes):
        r, out, stack = self.r, [], []
        for _ in range(n):
            x = r.random()
            if stack and x < 0.08:
                if stack[-1] == "if" and r.random() < 0.5:
                    stack[-1] = "else"
                    out.append(Ins(wasm.table()[1]["else"][0]))
                    continue
                stack.pop()
                out.append(Ins(wasm.table()[1]["end"][0]))
                continue
            op = r.choice(self.body_ops)
            imm = self.imm(op, len(stack), ntypes)
            ins = Ins(op, imm)
            if r.random() < self.odd * 4:
                ins.raw = self.raw(op, imm)
            out.append(ins)
            if op.name in ("block", "loop", "if"):
                stack.append(op.name)
        out += [Ins(wasm.table()[1]["end"][0]) for _ in stack]
        return out

    def module(self, nfuncs=3, length=20):
        r, m = self.r, Module()
        odd = lambda: r.random() < self.odd
        types = [((), ()), (("i32",), ("i32",)), (("i32", "i64"), ()), ((), ("f32", "f64")), (("f64",), ("i32",))]
        types += [(tuple(r.choice(VALS) for _ in range(r.randrange(3))), tuple(r.choice(VALS) for _ in range(r.randrange(3))))
                  for _ in range(r.randrange(3))]
        place = lambda: r.choice([0] + wasm.ORDER)
        customs = [Field("custom", (b"c%d" % i, bytes(r.getrandbits(8) for _ in range(r.randrange(40))), place()))
                   for i in range(r.choice([0, 0, 1, 2]))]
        fs = [Field("type", t) for t in types]
        fs += [Field("import", (b"env", b"f", 0, 1)), Field("import", (b"env", b"g", 3, ("i32", 1)))]
        fs += [Field("table", ("funcref", (2, None))), Field("table", ("externref", (0, 4)))]
        fs += [Field("memory", (1, r.choice([None, 2])))]
        fs += [Field("global", ("i32", 1, [Ins(wasm.table()[1]["i32.const"][0], (r.choice(INTS),))])),
               Field("global", ("f64", 0, [Ins(wasm.table()[1]["f64.const"][0], (r.getrandbits(64),))]))]
        fs += [Field("export", (b"memory", 2, 0)), Field("export", ("".join(r.choice("ab<&\"\\\x00é€") for _ in range(r.randrange(1, 6))).encode(), 0, 1))]
        fs += [Field("start", 1)] if r.random() < 0.3 else []
        fs += [Field("elem", (0, 0, [Ins(wasm.table()[1]["i32.const"][0], (0,))], (1, 2))), Field("elem", (1, 0, None, (2,))),
               Field("elem", (3, 0, None, (1,))), Field("elem", (2, 1, [Ins(wasm.table()[1]["i32.const"][0], (1,))], (1,)))]
        funcs = []
        for i in range(nfuncs):
            f = Func(r.randrange(len(types)))
            f.locals = [r.choice(VALS) for _ in range(r.choice([0, 0, 1, 3, 8]))]
            if f.locals and odd():
                f.locals_raw = wasm.uleb(len(f.locals)) + b"".join(b"\x01" + bytes([wasm.VALB[t]]) for t in f.locals)
                if f.locals_raw == wasm.enc_locals(f.locals):
                    f.locals_raw = None
            if odd():
                f.type_raw = pad_u(f.type, r.randint(2, 5))
            f.body = self.body(r.randrange(length + 1), len(types))
            if r.random() < self.odd:
                f.rest = b"\xfd" + bytes(r.getrandbits(8) for _ in range(r.randrange(8)))
                f.body = [i for i in f.body]            # the rest stands for the final end, and the blocks it leaves open
            funcs.append(f)
        datas = [Field("data", (0, 0, [Ins(wasm.table()[1]["i32.const"][0], (16,))], bytes(r.getrandbits(8) for _ in range(r.randrange(90))))),
                 Field("data", (1, 0, None, b"text <&> \"q\" \\ \n" * r.randrange(4))),
                 Field("data", (0, 0, [Ins(wasm.table()[1]["i32.const"][0], (0,))], b"x"))]
        for f in fs + datas:
            if f.kind in ("export", "data") and odd():
                f.raw = self.raw_field(f)
        need = any(i.op.name in ("memory.init", "data.drop") for f in funcs for i in f.body)
        dc = [Field("datacount", len(datas))] if need or r.random() < 0.3 else []
        order = {1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: [], 9: [], 12: dc, 10: funcs, 11: datas}
        for f in fs:
            order[wasm.SECB[f.kind]].append(f)
        by = {}
        for c in customs:
            by.setdefault(c.v[2], []).append(c)
        m.fields += by.get(0, [])
        for sid in wasm.ORDER:
            m.fields += order[sid] + by.get(sid, [])
        return m

    def raw_field(self, f):
        if f.kind == "export":
            nm, k, i = f.v
            return self.u(len(nm)) + nm + bytes([k]) + pad_u(i, self.r.randint(2, 5))
        flag, mem, e, data = f.v
        if flag == 1:
            return pad_u(1, 2) + wasm.uleb(len(data)) + data
        return wasm.uleb(2) + b"\0" + wasm._enc_expr(e) + wasm.uleb(len(data)) + data     # memory 0 written out


def roundtrip(b: bytes):
    """bytes -> text -> bytes; returns (text lines, bytes again, errors)."""
    lines = wasm.render_body(b, {}, mclist.item_line)
    again, _, errs, _ = wasm.read_body([(i + 1, l) for i, l in enumerate(lines)])
    return lines, again, errs


def run_seqs(seed, count, length=12):
    """count random sequences (one function body each), 25 to a module; returns (sequences, instructions, failures)."""
    g, n, ins, bad = Gen(random.Random(seed)), 0, 0, []
    while n < count:
        k = min(25, count - n)
        m = g.module(k, length)
        b = wasm.encode(m)
        try:
            lines, again, errs = roundtrip(b)
        except wasm.Bad as ex:
            bad.append((seed, n, f"decode: {ex} at {ex.at}"))
            n += k
            continue
        if errs or again != b:
            bad.append((seed, n, str(errs[:2]) if errs else "bytes differ"))
        n += k
        ins += sum(len(f.body) for f in m.funcs())
    return n, ins, bad


class Hello(unittest.TestCase):
    def test_listing_reads_and_is_canonical(self):
        lst = mclist.read_file(HELLO, "wasm")
        self.assertEqual(lst.words[:8], wasm.MAGIC)
        self.assertEqual(mclist.render_listing(HELLO, lst.cell, lst.words, [], lst.items, "wasm"), HELLO.read_text())

    def test_notes_stay_with_their_units(self):
        lst = mclist.read_file(HELLO, "wasm")
        self.assertTrue(any("iovec" in t for its in lst.items.values() for _, _, t in its))


class Formats(unittest.TestCase):
    def test_floats_read_back(self):
        r = random.Random(3)
        for _ in range(20000):
            b = r.getrandbits(32)
            t = wasm.fnum(b, 32)
            self.assertEqual(wasm._float(t, 1, 32), b, t)
            q = r.getrandbits(64)
            t = wasm.fnum(q, 64)
            self.assertEqual(wasm._float(t, 1, 64), q, t)

    def test_f32_rounds_once(self):
        from fractions import Fraction
        half = Fraction(1, 2 ** 150)                    # halfway between 0 and the smallest f32: ties to even, 0
        dec = lambda q: format(q.numerator * 10 ** 120 // q.denominator, "d") + "e-120"
        self.assertEqual(wasm._float(dec(half), 1, 32), 0)
        # just above it, though its nearest f64 is exactly the halfway point: rounding through the f64 would give 0
        above = half * (1 + Fraction(1, 2 ** 70))
        self.assertEqual(float(above), float(half))
        self.assertEqual(wasm._float(dec(above) if dec(above) != dec(half) else dec(above + Fraction(1, 10 ** 120)), 1, 32), 1)
        self.assertEqual(wasm._float("7.006492321624087e-46", 1, 32), 1)
        self.assertEqual(wasm._float("16777217", 1, 32), 0x4B800000)        # ties to even
        self.assertEqual(wasm._float("16777219", 1, 32), 0x4B800002)

    def test_a_constant_reads_as_its_taker_does(self):
        op = lambda n: wasm.table()[1][n][0]
        def text(b, after):
            f = Func(0, [], [Ins(op("v128.const"), (b,))] + ([Ins(op(after))] if after else []))
            return [t for _, t, u in wasm._body_lines(f, []) if u is f.body[0]][0]
        self.assertEqual(text(struct.pack("<4f", 1.6, 0.5, 255, 1), "f32x4.mul"), "v128.const f32x4 1.6 0.5 255.0 1.0")
        self.assertEqual(text(struct.pack("<4f", 1.6, 0.5, 255, 1), "i8x16.eq"), "v128.const i32x4 0x3fcccccd 0x3f000000 0x437f0000 0x3f800000")
        self.assertEqual(text(bytes(16), None), "v128.const i32x4 0x00000000 0x00000000 0x00000000 0x00000000")
        r = random.Random(9)
        for _ in range(3000):                           # every bit pattern survives, NaN payloads and -0.0 too
            b = b"".join(struct.pack("<I", r.choice([r.getrandbits(32), 0x7FC00000, 0x7F800001, 0xFFABCDEF, 0x80000000])) for _ in range(4))
            t = text(b, "f32x4.add")
            again, _, errs, _ = wasm.read_body([(1, "(module (type (func)) (func (type 0)"), (2, t), (3, "f32x4.add"), (4, "))")])
            self.assertFalse(errs)
            self.assertEqual(wasm.decode(again).funcs()[0].body[0].imm[0], b, t)

    def test_strings_hold_no_markup(self):
        s = wasm.wstr(bytes(range(256)))
        self.assertNotIn("<", s)
        self.assertNotIn("&", s)
        self.assertEqual(wasm.unstring(s, 1), bytes(range(256)))


class Reading(unittest.TestCase):
    def fmt(self, body):
        text = "<ilk-mc>\n" + body
        return mclist.fmt_text(text, "/tmp/x.ilk.wasm.htm", "wasm")

    def errors(self, body):
        with self.assertRaises(mclist.ListingError) as cm:
            self.fmt(body)
        return [m for _, m in cm.exception.errors]

    def test_folded_and_flat_are_one(self):
        a = self.fmt("(module (func (result i32) (i32.add (i32.const 1) (i32.const 2))))")[0]
        b = self.fmt("(module (type (func (result i32))) (func (type 0)\n i32.const 1\n i32.const 2\n i32.add))")[0]
        self.assertEqual(a.replace('cell="x"', ""), b.replace('cell="x"', ""))

    def test_names_and_labels(self):
        t = self.fmt("(module (func $f (param $a i32) (local $b i32) (block $out (br_if $out (local.get $a)) (local.set $b (i32.const 1)))))")[0]
        self.assertIn("block $L1", t)
        self.assertIn("br_if $L1", t)
        self.assertIn("local.set 1", t)

    def test_branch_to_the_body_is_a_depth(self):
        t = self.fmt("(module (func block br 1 end))")[0]
        self.assertIn("br 1", t)

    def test_comments_become_notes(self):
        t = self.fmt("(module\n ;; the answer\n (func (result i32) i32.const 42))")[0]
        self.assertIn("<ilk-note>the answer</ilk-note>", t)

    def test_wasm_tools_comments_are_dropped(self):
        t = self.fmt("(module (type (;0;) (func)) (func (;0;) (type 0) block ;; label = @1\n br 0 (;@1;)\n end))")[0]
        self.assertNotIn("(;", t)
        self.assertIn("br $L1", t)

    def test_slash_comment_is_refused(self):
        self.assertTrue(any("`;;`" in m for m in self.errors("(module (func // hi\n))")))

    def test_unknown_instruction_suggests(self):
        self.assertTrue(any("i32.add" in m for m in self.errors("(module (func i32.adds))")))

    def test_bytes_must_match(self):
        ok = self.fmt('(module (func call 0 (@bytes "\\10\\80\\80\\00")))')[0]
        self.assertIn('call 0 (@bytes "\\10\\80\\80\\00")', ok)
        self.assertTrue(any("another instruction" in m for m in self.errors('(module (func call 0 (@bytes "\\10\\81\\00")))')))

    def test_canonical_bytes_annotation_is_dropped(self):
        t = self.fmt('(module (func call 0 (@bytes "\\10\\00")))')[0]
        self.assertNotIn("@bytes", t)

    def test_unclosed_block(self):
        self.assertTrue(any("not closed" in m for m in self.errors("(module (func block))")))

    def test_framing_is_refused(self):
        for bad in (b"\x01\x84\x00\x01\x60\x00\x00",     # a type section whose size is padded
                    b"\x01\x01\x00"):                        # an empty type section
            with self.assertRaises(wasm.Bad) as cm:
                wasm.decode(wasm.MAGIC + bad)
            self.assertIn("framing", str(cm.exception))


class Random(unittest.TestCase):
    def test_roundtrip(self):
        count = int(os.environ.get("WASM_SEQS", "3000"))
        jobs = int(os.environ.get("WASM_JOBS", "1"))
        per = -(-count // jobs)
        if jobs > 1:
            from multiprocessing import Pool
            with Pool(jobs) as p:
                res = p.starmap(run_seqs, [(1000 + j, min(per, count - j * per)) for j in range(jobs)])
        else:
            res = [run_seqs(1000, count)]
        n, ins = sum(r[0] for r in res), sum(r[1] for r in res)
        bad = [b for r in res for b in r[2]]
        print(f"\nwasm random round trip: {n} sequences, {ins} instructions, {len(bad)} failures")
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
