"""H3: maximal golf. One token per concept in o200k, cl100k and Qwen3 (measured 2026-12-10 with `mcgolf tok`):
 - ops are whole English words that are one token at a line start, and their case says what they work on: `add` a
   64-bit register, `Add` four floats, `ADD` four 32-bit ints. The shape is written only when it is not 4s/16b;
 - registers are one letter (a-z A-F = 0-31, as H0), one token with its space;
 - a number is glued to the register before it (`add b b15`, `mov a5`), which saves the token a space costs;
 - labels are G..Z (registers stop at F), then L21...
No wrapper lines, `# ` notes, `.gen`/`.endgen`. Strict. Words without a golfed form keep their H0 spelling."""
import engine as E
import table as T
from variants import h0, h2
from variants.named import Named2, fix, ret_fill, shl_fill, imm5_fill, imm5, shl_es


def both(a, b):
    return (lambda v: (a is None or a(v)) and (b is None or b(v))) if a or b else None


def chain(a, b):
    """a (defaults) first, so a later fill sees them."""
    return (lambda v: (b or (lambda x: x))(a(v))) if a else b


class V(Named2, h0.V):
    name = "h3"
    ext = ".txt"
    head = []
    foot = []
    label_rx = r"[G-Z]|L[1-9][0-9]*"

    def label_name(self, j):
        return chr(ord("G") + j) if j < 20 else f"L{j + 1}"

    def note(self, text):
        return "# " + text

    def read_note(self, line):
        return line[2:] if line.startswith("# ") else None

    gen_open, read_gen_open = h2.V.gen_open, h2.gen_open_rx
    gen_close = ".endgen"

    def f_VL(self, a, e):
        f = super().f_VL(a, e)
        f.rx = r"[a-zA-F](?:-[a-zA-F])?"
        return f

    def build(self):
        z = lambda *ls: (lambda v: all(v[l] == 0 for l in ls))   # noqa: E731
        F = {}

        def add(n, t, when=None, fill=None):
            F.setdefault(n, []).append((t, when, fill))

        def vec(n, op, args, dflt, when=None, fill=None, shape=None):
            """The default shape is silent; any other is `op.T`."""
            add(n, f"{op} {args}", both(lambda v: all(v.get(k) == x for k, x in dflt.items()), when), chain(fix(**dflt), fill))
            if shape:
                add(n, f"{op}.{{{shape}}} {args}", when, fill)
        # 64-bit registers
        add("subs.r", "cmp {R:n} {R:m}", lambda v: v["d"] == 31 and z("h", "i")(v), fix(d=31, h=0, i=0))
        add("orr.r", "mov {R:d} {R:m}", lambda v: v["n"] == 31 and z("h", "i")(v), fix(n=31, h=0, i=0))
        for n, op in (("add.r", "add"), ("sub.r", "sub"), ("subs.r", "subs"), ("orr.r", "or")):
            add(n, f"{op} {{R:d}} {{R:n}} {{R:m}}", z("h", "i"), fix(h=0, i=0))
            add(n, f"{op} {{R:d}} {{R:n}} {{R:m}}<<{{U:i}}", z("h"), fix(h=0))
        add("subs.i", "cmp {R:n}{SHI:i h 12}", lambda v: v["d"] == 31, fix(d=31))
        add("subs.iw", "cmpw {R:n}{SHI:i h 12}", lambda v: v["d"] == 31, fix(d=31))
        for n, op in (("add.i", "add"), ("sub.i", "sub"), ("subs.i", "subs"), ("subs.iw", "subw")):
            add(n, f"{op} {{R:d}} {{R:n}}{{SHI:i h 12}}")
        add("and.i", "and {R:d} {R:n}{BM}")
        add("ubfm", "lsl {R:d} {R:n}{LSL}", lambda v: v["k"] != 63 and v["r"] == (v["k"] + 1) % 64,
            lambda v: dict(v, r=(v["k"] + 1) % 64))
        add("ubfm", "shr {R:d} {R:n}{U:r}", lambda v: v["k"] == 63, fix(k=63))
        for n, op in (("movz", "mov"), ("movz.w", "movw"), ("movn.w", "movn"), ("movk.w", "movk")):
            add(n, f"{op} {{R:d}}{{SHI:i h 16}}")
        add("madd", "mul {R:d} {R:n} {R:m}", lambda v: v["a"] == 31, fix(a=31))
        add("udiv", "div {R:d} {R:n} {R:m}")
        add("csinv.w", "mask {R:d} {CI:c}", lambda v: v["n"] == 31 and v["m"] == 31 and v["c"] < 14, fix(n=31, m=31))
        add("csel", "sel {R:d} {R:n} {R:m} {C:c}")
        add("b", "go {L:i}")
        add("b.c", "if {C:c} {L:i}")
        add("cbnz", "if {R:t} {L:i}")
        add("cbz", "unless {R:t} {L:i}")
        add("ret", "ret", lambda v: v["n"] == 30, ret_fill)
        for n, op in (("ldr.wr", "get"), ("str.wr", "put")):
            add(n, f"{op} {{R:t}} {{R:n}} {{R:m}}", lambda v: v["o"] == 3 and v["S"] == 1, fix(o=3, S=1))
        for n, op, s in (("ldr.xi", "ldr", "U8"), ("str.xi", "str", "U8"), ("ldrb.i", "ldb", "U"), ("strb.i", "stb", "U")):
            add(n, f"{op} {{R:t}} {{R:n}}{{{s}:i?}}")
        for n, op in (("ldp.x", "ldp"), ("stp.x", "stp"), ("ldp.d+", "ldp.dp"), ("ldp.d", "ldp.d"), ("stp.d", "stp.d"),
                      ("stp.d!", "stp.dw")):
            add(n, f"{op} {{R:t}} {{R:a}} {{R:n}}{{B8:i?}}")
        # four floats: Capitalised; four ints: UPPERCASE
        F4, I4 = dict(q=1, s=0), dict(q=1, z=2)
        for n, op in (("fadd", "Add"), ("fsub", "Sub"), ("fmul", "Mul"), ("fdiv", "Div"), ("fmax", "Max"),
                      ("fmla", "Plus"), ("fmls", "Minus")):
            vec(n, op, "{R:d} {R:n} {R:m}", F4, shape="FARR")
        for n, op in (("fabs", "Abs"), ("fcvtzs", "Int"), ("frintn", "Round"), ("fsqrt", "Root"), ("fcmlt.0", "Neg")):
            vec(n, op, "{R:d} {R:n}", F4, shape="FARR")
        for n, op in (("fmla.e", "Plus"), ("fmul.e", "Mul")):
            vec(n, op, "{R:d} {R:n} {VE}", F4, shape="FARR")
        for n, op in (("add.v", "ADD"), ("sub.v", "SUB"), ("cmeq.v", "EQ"), ("cmge.v", "GE")):
            vec(n, op, "{R:d} {R:n} {R:m}", I4, shape="ARR")
        for n, op in (("cmeq.0", "EQ"), ("cmge.0", "GE"), ("abs.v", "ABS")):
            vec(n, op, "{R:d} {R:n}", I4, shape="ARR")
        vec("orr.v", "MOV", "{R:d} {R:n}", dict(q=1), lambda v: v["n"] == v["m"], lambda v: dict(v, m=v["n"]), "QL")
        for n, op in (("and.v", "AND"), ("orr.v", "OR"), ("bic.v", "OFF"), ("bit.v", "BIT")):
            vec(n, op, "{R:d} {R:n} {R:m}", dict(q=1), shape="QL")
        add("shl.v", "LEFT {R:d} {R:n}{SHL}", lambda v: v["q"] == 1 and shl_es(v["i"]) == 32, lambda v: shl_fill(dict(v, q=1, _es=32)))
        s4 = lambda v: v["q"] == 1 and imm5(v["i"]) and imm5(v["i"])[0] == 2   # noqa: E731
        add("dup.g", "ALL {R:d} {R:n}", lambda v: s4(v) and imm5(v["i"])[1] == 0, lambda v: imm5_fill(dict(v, q=1, _sz=2)))
        add("dup.e", "ALL {R:d} {R:n}{I5X}", s4, lambda v: imm5_fill(dict(v, q=1, _sz=2)))
        add("ins.g", "SET {R:d}{I5X} {R:n}", lambda v: imm5(v["i"]) and imm5(v["i"])[0] == 2, lambda v: imm5_fill(dict(v, _sz=2)))
        add("movi.s", "MOV {R:d}{SHI:i h 8}", lambda v: v["q"] == 1, fix(q=1))
        add("movi.b", "MOV.{T} {R:d}{U:i}")
        add("fmov.v", "Set {R:d} {FP8}", lambda v: v["q"] == 1, fix(q=1))
        for n, op in (("ld1", "LD"), ("st1", "ST")):
            vec(n, op, "{VL} {R:n}", I4, shape="ARR")
        for n, op in (("ld1+", "LD"), ("st1+", "ST")):
            vec(n, op, "{VL} {R:n}+", I4, lambda v: v["m"] == 31, fix(m=31), "ARR")
            vec(n, op, "{VL} {R:n}+{R:m}", I4, shape="ARR")
        vec("ld1r+", "REP", "{R:t} {R:n}+", I4, lambda v: v["m"] == 31, fix(m=31), "ARR")
        for e in T.ENTRIES:
            for t, w, f in F.get(e.name, []):
                self.add(e, t, w, f)
            self.add(e, self.generic(e))
