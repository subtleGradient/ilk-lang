"""H0: today's syntax (proto/notes/ilk-mc-listing-design.md §4, as rendered by ilk/mc/mclist.py): encoding names with
a `.form` suffix and a `.shape` suffix, one-letter registers a-z A-F = 0-31, raw encoding fields in Arm operand
order, trailing zero numeric fields dropped, labels L1.. in address order. Strict: one spelling per word.
`mcgolf rt` checks that this variant renders the corpus byte-identically to mclist.render_body."""
import engine as E
import table as T

mc = T.mc


class V(E.Variant):
    name = "h0"
    ext = ".htm"

    def reg_name(self, kind, r):
        return E.LETTERS[r]

    def enum(self, *a, **k):
        return E.Enum(*a, fold=self.lenient and self.fold_case, **k)

    # --- filters (args: the pattern letter, or nothing for shapes) ---
    def f_R(self, a, e):
        k = e.kinds[a]
        return self.enum([a], [5], lambda r: self.reg_name(k, r), ph=k)

    def f_U(self, a, e):
        return E.Dec(a, e.width(a))

    def f_S(self, a, e):
        return E.Dec(a, e.width(a), signed=True)

    def f_C(self, a, e):
        return self.enum([a], [4], lambda c: T.COND[c], ph="lt")

    def f_VE(self, a, e):
        return self.enum(list("MmHL"), [1, 4, 1, 1], lambda M, m, H, L: f"{self.reg_name('V', M << 4 | m)}{H << 1 | L}", ph="Vi")

    def f_L(self, a, e):
        return E.Label(e.kinds[a], a, self.lenient, self.label_rx)

    def f_ARR(self, a, e):
        return self.enum(["q", "z"], [1, 2], lambda q, z: mc.ARR.get((q, z), f"q{q}z{z}"), ph="T")

    def f_FARR(self, a, e):
        return self.enum(["q", "s"], [1, 1], lambda q, s: mc.FARR.get((q, s), f"q{q}s{s}"), ph="T")

    def f_Q(self, a, e):
        return self.enum(["q"], [1], lambda q: ("64", "128")[q], ph="T")

    def f_QL(self, a, e):
        return self.enum(["q"], [1], lambda q: ("8b", "16b")[q], ph="T")

    # --- forms ---
    def op(self, e):
        return e.op

    def generic(self, e, op=None, regs="R"):
        """`op[.shape] field field ...`, trailing numeric fields droppable."""
        op = op or self.op(e)
        shape = [k for _, k in e.fields if k in E.SHAPE_KINDS]
        t = op + (f".{{{shape[0]}}}" if shape else "")
        fl = [(l, k) for l, k in e.fields if k not in E.SHAPE_KINDS]
        holes = []
        for l, k in fl:
            if k in E.REG_KINDS:
                holes.append(f"{{{regs}:{l}}}")
            elif k in ("B26", "B19", "ADR"):
                holes.append(f"{{L:{'i' if k != 'ADR' else 'A'}}}")
            else:
                holes.append(f"{{{k}:{l}}}")
        j = len(fl)
        while j and fl[j - 1][1] in ("U", "S"):
            j -= 1
        holes = holes[:j] + [h[:-1] + "?}" for h in holes[j:]]
        return " ".join([t] + holes)

    def build(self):
        for e in T.ENTRIES:
            self.add(e, self.generic(e))
