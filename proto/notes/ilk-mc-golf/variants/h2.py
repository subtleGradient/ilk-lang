"""H2: close to standard Arm (GNU) assembly: Arm mnemonics with their usual aliases (mov, cmp, lsl, lsr, mul,
csetm), commas, `#` immediates, `[base, offset]` addressing, `v0.4s` vector registers, `{v0.16b}` lists, `//`
comments, `.word`/`.float` data. Strongest pretraining prior; more tokens. Lenient like H4 (also reads H4 and H1
lines); the formatter canonicalises. Words with no Arm spelling here keep an H1-style raw fallback line."""
import re
import engine as E
import table as T
from variants import h4
from variants.named import fix, ret_fill, shl_fill, imm5_fill, imm5, post_fill

ARM = {"add.v": "add", "sub.v": "sub", "cmeq.v": "cmeq", "cmge.v": "cmge", "abs.v": "abs", "and.v": "and",
       "bic.v": "bic", "orr.v": "orr", "bit.v": "bit"}


def gen_open_rx(self, line):
    m = re.fullmatch(r'\.gen ([a-z0-9_]+)((?: [a-z]+="[^"<>&]*")*)', line)
    return m and (m.group(1), [(k, self.gen_attr_in(k, v)) for k, v in re.findall(r' ([a-z]+)="([^"]*)"', m.group(2))])


class V(h4.V):
    name = "h2"
    ext = ".s"
    accept = ("h4", "h1")
    head = []
    foot = []

    def note(self, text):
        return "// " + text

    def read_note(self, line):
        m = re.fullmatch(r"(?://|;)\s?(.*)", line)
        if m:
            return m.group(1)
        m = re.fullmatch(r"<ilk-note>([^<]*)</ilk-note>", line)
        return m.group(1) if m else None

    def data(self, w, kind):
        if kind == "d":
            s = T.a64_float(w)
            return f".float {s}" if s else f".word 0x{w:08x}"
        return f".inst 0x{w:08x}"

    def gen_open(self, use, attrs):
        return f".gen {use}" + "".join(f' {k}="{self.gen_attr_out(k, v)}"' for k, v in attrs)

    def read_gen_open(self, line):
        return gen_open_rx(self, line) or super().read_gen_open(line)

    gen_close = ".endgen"

    def read_gen_close(self, line):
        return line in (".endgen", "</ilk-gen>")

    def build(self):
        F = {}

        def add(n, t, when=None, fill=None):
            F.setdefault(n, []).append((t, when, fill))
        z = lambda *ls: (lambda v: all(v[l] == 0 for l in ls))   # noqa: E731
        d31 = lambda v: v["d"] == 31                               # noqa: E731
        for n, op in (("add.e", "add"), ("sub.e", "sub")):
            add(n, f"{op} {{R:d}}, {{R:n}}, {{R:m}}, {{EXT:o}}", z("i"), fix(i=0))
            add(n, f"{op} {{R:d}}, {{R:n}}, {{R:m}}, {{EXT:o}} #{{U:i}}")
        add("subs.r", "cmp {R:n}, {R:m}", lambda v: d31(v) and z("h", "i")(v), fix(d=31, h=0, i=0))
        add("subs.r", "cmp {R:n}, {R:m}, {SH:h} #{U:i}", d31, fix(d=31))
        add("orr.r", "mov {R:d}, {R:m}", lambda v: v["n"] == 31 and z("h", "i")(v), fix(n=31, h=0, i=0))
        for n, op in (("add.r", "add"), ("subs.r", "subs"), ("orr.r", "orr"), ("sub.r", "sub")):
            add(n, f"{op} {{R:d}}, {{R:n}}, {{R:m}}", z("h", "i"), fix(h=0, i=0))
            add(n, f"{op} {{R:d}}, {{R:n}}, {{R:m}}, {{SH:h}} #{{U:i}}")
        add("add.i", "mov {R:d}, {R:n}", lambda v: z("i", "h")(v) and 31 in (v["d"], v["n"]), fix(i=0, h=0))
        for n in ("subs.i", "subs.iw"):
            add(n, "cmp {R:n}, #{U:i}", lambda v: d31(v) and v["h"] == 0, fix(d=31, h=0))
            add(n, "cmp {R:n}, #{U:i}, lsl #12", lambda v: d31(v) and v["h"] == 1, fix(d=31, h=1))
        for n, op in (("add.i", "add"), ("sub.i", "sub"), ("subs.i", "subs"), ("subs.iw", "subs")):
            add(n, f"{op} {{R:d}}, {{R:n}}, #{{U:i}}", z("h"), fix(h=0))
            add(n, f"{op} {{R:d}}, {{R:n}}, #{{U:i}}, lsl #12", lambda v: v["h"] == 1, fix(h=1))
        add("and.i", "and {R:d}, {R:n}, #{BM}")
        add("ubfm", "lsl {R:d}, {R:n}, #{LSL}", lambda v: v["k"] != 63 and v["r"] == (v["k"] + 1) % 64,
            lambda v: dict(v, r=(v["k"] + 1) % 64))
        add("ubfm", "lsr {R:d}, {R:n}, #{U:r}", lambda v: v["k"] == 63, fix(k=63))
        add("ubfm", "ubfm {R:d}, {R:n}, #{U:r}, #{U:k}")
        for n in ("movz", "movz.w"):
            add(n, "mov {R:d}, #{U:i}", z("h"), fix(h=0))
            add(n, "movz {R:d}, #{U:i}, lsl #{H16:h?}")
        for n, op in (("movn.w", "movn"), ("movk.w", "movk")):
            add(n, f"{op} {{R:d}}, #{{U:i}}, lsl #{{H16:h?}}")
        add("madd", "mul {R:d}, {R:n}, {R:m}", lambda v: v["a"] == 31, fix(a=31))
        add("madd", "madd {R:d}, {R:n}, {R:m}, {R:a}")
        add("udiv", "udiv {R:d}, {R:n}, {R:m}")
        add("msub", "msub {R:d}, {R:n}, {R:m}, {R:a}")
        add("csinv.w", "csetm {R:d}, {CI:c}", lambda v: v["n"] == 31 and v["m"] == 31 and v["c"] < 14,
            lambda v: dict(v, n=31, m=31, c=v["c"]))
        add("csinv.w", "csinv {R:d}, {R:n}, {R:m}, {C:c}")
        add("csel", "csel {R:d}, {R:n}, {R:m}, {C:c}")
        add("adr", "adr {R:d}, {L:A}")
        add("b", "b {L:i}")
        add("b.c", "b.{C:c} {L:i}")
        add("cbz", "cbz {R:t}, {L:i}")
        add("cbnz", "cbnz {R:t}, {L:i}")
        add("ret", "ret", lambda v: v["n"] == 30, ret_fill)
        add("ret", "ret {R:n}")
        add("svc", "svc #{U:i}")
        for n, op in (("ldr.wr", "ldr"), ("str.wr", "str")):
            add(n, f"{op} {{R:t}}, [{{R:n}}, {{R:m}}]", lambda v: v["o"] == 3 and v["S"] == 0, fix(o=3, S=0))
            add(n, f"{op} {{R:t}}, [{{R:n}}, {{R:m}}, lsl #2]", lambda v: v["o"] == 3 and v["S"] == 1, fix(o=3, S=1))
            add(n, f"{op} {{R:t}}, [{{R:n}}, {{R:m}}, {{LEXT:o}} #{{S2:S}}]")
        add("ldp.d+", "ldp {R:t}, {R:a}, [{R:n}], #{B8:i}")
        for n, op in (("ldp.d", "ldp"), ("stp.d", "stp"), ("ldp.x", "ldp"), ("stp.x", "stp")):
            add(n, f"{op} {{R:t}}, {{R:a}}, [{{R:n}}]", z("i"), fix(i=0))
            add(n, f"{op} {{R:t}}, {{R:a}}, [{{R:n}}, #{{B8:i}}]")
        add("stp.d!", "stp {R:t}, {R:a}, [{R:n}, #{B8:i}]!")
        for n, op, s in (("ldr.xi", "ldr", "U8"), ("str.xi", "str", "U8"), ("ldrb.i", "ldrb", "U"), ("strb.i", "strb", "U")):
            add(n, f"{op} {{R:t}}, [{{R:n}}]", z("i"), fix(i=0))
            add(n, f"{op} {{R:t}}, [{{R:n}}, #{{{s}:i}}]")
        add("orr.v", "mov {R:d}.{QL}, {R:n}.{QL}", lambda v: v["n"] == v["m"], lambda v: dict(v, m=v["n"]))
        add("shl.v", "shl {R:d}.{SHLT}, {R:n}.{SHLT}, #{SHL}", None, shl_fill)
        add("dup.g", "dup {R:d}.{I5T}, {R:n}", lambda v: imm5(v["i"]) and imm5(v["i"])[1] == 0, imm5_fill)
        add("dup.e", "dup {R:d}.{I5T}, {R:n}.{I5E}[{I5X}]", None, imm5_fill)
        add("ins.g", "mov {R:d}.{I5E}[{I5X}], {R:n}", None, imm5_fill)
        add("movi.s", "movi {R:d}.{T}, #{U:i}", z("h"), fix(h=0))
        add("movi.s", "movi {R:d}.{T}, #{U:i}, lsl #{H8:h}")
        add("movi.b", "movi {R:d}.{T}, #{U:i}")
        add("fmov.v", "fmov {R:d}.{T}, #{FP8}")
        for n in ("fmla.e", "fmul.e"):
            add(n, f"{n[:4]} {{R:d}}.{{FARR}}, {{R:n}}.{{FARR}}, {{VR}}.{{FEL}}[{{VI}}]")
        for n in ("ld1", "st1"):
            add(n, f"{n} {{{{{{VLT}}}}}}, [{{R:n}}]")
        add("ld1r+", "ld1r {{{R:t}.{ARR}}}, [{R:n}], #{PI}", lambda v: v["m"] == 31, post_fill)
        for n in ("ld1+", "st1+"):
            add(n, f"{n[:3]} {{{{{{VLT}}}}}}, [{{R:n}}], #{{PI}}", lambda v: v["m"] == 31, post_fill)
            add(n, f"{n[:3]} {{{{{{VLT}}}}}}, [{{R:n}}], {{R:m}}")
        add("ld1r+", "ld1r {{{R:t}.{ARR}}}, [{R:n}], {R:m}")
        for e in T.ENTRIES:
            if e.name in F:
                pass
            elif any(k in ("ARR", "FARR", "Q", "QL") for _, k in e.fields):
                op = ARM.get(e.name, e.name.split(".")[0])
                sk = next(k for _, k in e.fields if k in ("ARR", "FARR", "Q", "QL"))
                regs = [l for l, k in e.fields if k == "V"]
                tail = {"cmeq.0": ", #0", "cmge.0": ", #0", "fcmlt.0": ", #0.0"}.get(e.name, "")
                add(e.name, f"{op} " + ", ".join(f"{{R:{l}}}.{{{sk}}}" for l in regs) + tail)
            for t, w, f in F.get(e.name, []):
                self.add(e, t, w, f)
            self.add(e, self.generic(e))             # raw fallback
