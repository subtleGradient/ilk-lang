"""H4: H1 (Arm register names) plus named or derived fields instead of raw encoding numbers, and a lenient reader.

Named: shifts and extends by name (`lsl 2`, `uxtx`), shifted immediates as `65408<<16`, logical masks as hex,
`lsl`/`lsr` for ubfm, ld1/st1 register lists `v0-v1` (no opcode number), dup/ins shapes and lane indices,
shl shift amounts, fmov floats, ldp/stp/ldr/str offsets in bytes, `ret` for `ret x30`, `b.ge`.
Lenient: any spacing, commas and `#` optional, upper or lower case, `//` or `;` comments, any label names, and
lines in H2 (Arm assembly) or H1 spelling are read too. The formatter (`./check`) rewrites the file canonically."""
import re
import engine as E
import table as T
from variants import h1
from variants.named import Named2, fix, ret_fill, shl_fill, imm5_fill, imm5, post_fill

B = T.BY_NAME


class V(Named2, h1.V):
    name = "h4"
    lenient = True
    accept = ("h2", "h1")

    def read_note(self, line):
        t = super().read_note(line)
        if t is not None:
            return t
        m = re.fullmatch(r"(?://|;)\s?(.*)", line)
        return m.group(1) if m else None

    def split_comment(self, line):
        m = re.match(r"(.*?)\s*(?://|;)\s?(.*)$", line)
        return (m.group(1), m.group(2)) if m and m.group(1) else (line, None)

    def read_data(self, line):
        m = re.fullmatch(r"\.(?:word|inst|float)\s+(\S+)", line, re.I)
        if m:
            import struct
            k = line.split()[0].lower()
            a = m.group(1)
            if k == ".float":
                return struct.unpack("<I", struct.pack("<f", float(a)))[0], "d"
            return E.number(a) & 0xFFFFFFFF, ("x" if k == ".inst" else "d")
        m = re.fullmatch(r"\.([wi])\s+(?:0x)?([0-9a-fA-F]{1,8})", line)
        if m:
            return int(m.group(2), 16), ("d" if m.group(1) == "w" else "x")
        return super().read_data(line)

    def build(self):
        named = {}

        def add(n, t, when=None, fill=None):
            named.setdefault(n, []).append((t, when, fill))
        z = lambda *ls: (lambda v: all(v[l] == 0 for l in ls))   # noqa: E731
        for n in ("add.e", "sub.e"):
            add(n, f"{n} {{R:d}} {{R:n}} {{R:m}} {{EXT:o}} {{U:i?}}")
        for n, op in (("add.r", "add"), ("subs.r", "subs"), ("orr.r", "orr"), ("sub.r", "sub")):
            add(n, f"{op} {{R:d}} {{R:n}} {{R:m}}", z("h", "i"), fix(h=0, i=0))
            add(n, f"{op} {{R:d}} {{R:n}} {{R:m}} {{SH:h}} {{U:i}}")
        for n in ("add.i", "subs.i", "subs.iw", "sub.i"):
            add(n, f"{n} {{R:d}} {{R:n}} {{SHI:i h 12}}")
        add("and.i", "and.i {R:d} {R:n} {BM}")
        add("ubfm", "lsl {R:d} {R:n} {LSL}", lambda v: v["k"] != 63 and v["r"] == (v["k"] + 1) % 64,
            lambda v: dict(v, r=(v["k"] + 1) % 64))
        add("ubfm", "lsr {R:d} {R:n} {U:r}", lambda v: v["k"] == 63, fix(k=63))
        for n in ("movz", "movz.w", "movn.w", "movk.w"):
            add(n, f"{n} {{R:d}} {{SHI:i h 16}}")
        add("b.c", "b.{C:c} {L:i}")
        add("ret", "ret", lambda v: v["n"] == 30, ret_fill)
        for n in ("ldr.wr", "str.wr"):
            add(n, f"{n} {{R:t}} {{R:n}} {{R:m}}", lambda v: v["o"] == 3 and v["S"] == 0, fix(o=3, S=0))
            add(n, f"{n} {{R:t}} {{R:n}} {{R:m}} {{LEXT:o}} {{S2:S}}")
        for n, op in (("ldp.d+", "ldp.dp"), ("ldp.d", "ldp.d"), ("stp.d", "stp.d"), ("stp.d!", "stp.dw"),
                      ("stp.x", "stp"), ("ldp.x", "ldp")):
            add(n, f"{op} {{R:t}} {{R:a}} {{R:n}} {{B8:i?}}")
        for n, op in (("ldr.xi", "ldr.x"), ("str.xi", "str.x")):
            add(n, f"{op} {{R:t}} {{R:n}} {{U8:i?}}")
        add("shl.v", "shl.{SHLT} {R:d} {R:n} {SHL}", None, shl_fill)
        add("dup.g", "dup.{I5T} {R:d} {R:n}", lambda v: imm5(v["i"]) and imm5(v["i"])[1] == 0, imm5_fill)
        add("dup.e", "dup.{I5T} {R:d} {R:n} {I5X}", None, imm5_fill)
        add("ins.g", "ins.{I5E} {R:d} {I5X} {R:n}", None, imm5_fill)
        add("movi.s", "movi.{T} {R:d} {SHI:i h 8}")
        add("movi.b", "movi.{T} {R:d} {U:i?}")
        add("fmov.v", "fmov.{T} {R:d} {FP8}")
        for n, op in (("ld1", "ld1"), ("st1", "st1")):
            add(n, f"{op}.{{ARR}} {{VL}} {{R:n}}")
        add("ld1r+", "ld1r.p.{ARR} {R:t} {R:n} {PI}", lambda v: v["m"] == 31, post_fill)
        for n, op in (("ld1+", "ld1.p"), ("st1+", "st1.p")):
            add(n, f"{op}.{{ARR}} {{VL}} {{R:n}} {{PI}}", lambda v: v["m"] == 31, post_fill)
            add(n, f"{op}.{{ARR}} {{VL}} {{R:n}} {{R:m}}")
        for e in T.ENTRIES:
            for t, w, f in named.get(e.name, []):
                self.add(e, t, w, f)
            self.add(e, self.generic(e))             # raw fallback: every word keeps a spelling
