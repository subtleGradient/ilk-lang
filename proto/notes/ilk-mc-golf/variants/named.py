"""Named and derived fields, shared by H2 and H4: what a raw encoding field *means* instead of its bits.
Every filter here is checked injective over its whole domain when first used (engine.Enum), and each entry keeps
a raw fallback form, so a word whose fields have no name still has exactly one spelling."""
import struct
import engine as E
import table as T

EXT = ["uxtb", "uxth", "uxtw", "uxtx", "sxtb", "sxth", "sxtw", "sxtx"]
LEXT = ["uxtb", "uxth", "uxtw", "lsl", "sxtb", "sxth", "sxtw", "sxtx"]   # load/store option: 3 is spelled lsl
SHIFT = ["lsl", "lsr", "asr", "ror"]
LOGIC = ("and.v", "bic.v", "orr.v", "bit.v", "movi.b")
S32 = ("movi.s", "fmov.v")
VCOUNT = {7: 1, 10: 2, 6: 3, 2: 4}                                       # ld1/st1 opcode -> register count


def bitmask(N, r, k):
    """DecodeBitMasks for a 64-bit logical immediate, or None when reserved or not the canonical encoding."""
    x = (N << 6) | (~k & 0x3F)
    if x == 0:
        return None
    ln = x.bit_length() - 1
    if ln < 1:
        return None
    es = 1 << ln
    lv = es - 1
    S, R = k & lv, r & lv
    if S == lv or r & ~lv & 0x3F:
        return None
    e = (1 << (S + 1)) - 1
    e = ((e >> R) | (e << (es - R))) & ((1 << es) - 1)
    v = 0
    for j in range(0, 64, es):
        v |= e << j
    return v


def fp8(i):
    a, b, cd, efgh = i >> 7, (i >> 6) & 1, (i >> 4) & 3, i & 15
    bits = (a << 31) | ((b ^ 1) << 30) | ((0x1F if b else 0) << 25) | (cd << 23) | (efgh << 19)
    return repr(struct.unpack("<f", struct.pack("<I", bits))[0])


def imm5(i):
    """dup/ins imm5 -> (size log2, index) or None."""
    for sz in range(4):
        if i & (1 << sz):
            return (sz, i >> (sz + 1)) if sz < 4 and (i & ((1 << sz) - 1)) == 0 else None
    return None


EL = "bhsd"


def shape(sz, q):
    return f"{(8 << q) >> sz}{EL[sz]}"


class Shl(E.Filter):
    """shl: the element size lives in immh; show the shift amount (virtual _es/_sh, the form's fill joins them)."""
    rx = r"\d+"
    ph = "N"

    def render(self, v, ctx):
        es = shl_es(v["i"])
        return None if es is None else str(v["i"] - es)

    def parse(self, s, ctx):
        return {"_sh": int(s)}


def shl_es(i):
    h = i >> 3
    return None if h == 0 else 8 << (h.bit_length() - 1)


def shl_fill(v):
    es, sh = v.get("_es"), v.get("_sh")
    if es is None or sh is None or not 0 <= sh < es:
        return None
    v["i"] = es + sh
    return v


def imm5_fill(v):
    sz, ix = v.get("_sz"), v.get("_ix", 0)
    if sz is None or not 0 <= ix < (16 >> sz):
        return None
    v["i"] = ((ix << 1) | 1) << sz
    return v


class Named:
    """Mixin: filters for named/derived fields. Needs reg_name() and enum() from the variant."""

    def f_EXT(self, a, e):
        return self.enum([a], [3], lambda o: EXT[o], ph="uxtx")

    def f_LEXT(self, a, e):
        return self.enum([a], [3], lambda o: LEXT[o], ph="lsl")

    def f_SH(self, a, e):
        return self.enum([a], [2], lambda h: SHIFT[h], ph="lsl")

    def f_BM(self, a, e):
        def fn(N, r, k):
            v = bitmask(N, r, k)
            return f"0x{v:x}" if v is not None else f"{N}:{r}:{k}"
        return self.enum(["N", "r", "k"], [1, 6, 6], fn, ph="mask", rx=r"0x[0-9a-fA-F]+|\d+:\d+:\d+")

    def f_SHI(self, a, e):
        """`imm` or `imm<<S`: an immediate with its hw/sh shift field. a = 'i h unit'."""
        i, h, unit = a.split()
        unit = int(unit)

        def fn(iv, hv):
            return str(iv) if hv == 0 else f"{iv}<<{unit * hv}"
        f = E.Filter()
        f.ph, f.rx = "N", r"(?:0x[0-9a-fA-F]+|\d+)(?:<<\d+)?"
        f.render = lambda v, ctx: fn(v[i], v[h])
        wi, wh = e.width(i), e.width(h)

        def parse(s, ctx):
            x, _, sh = s.partition("<<")
            x, sh = E.number(x), int(sh or 0)
            if sh % unit or not 0 <= sh // unit < 1 << wh:
                raise E.HoleError(f"shift must be one of {', '.join(str(unit * j) for j in range(1 << wh))}")
            if not 0 <= x < 1 << wi:
                raise E.HoleError(f"{x} does not fit in {wi} bits; use <<{unit}")
            return {i: x, h: sh // unit}
        f.parse = parse
        return f

    def f_LSL(self, a, e):           # ubfm as lsl: the amount is 63 - imms
        return self.enum(["k"], [6], lambda k: str(63 - k), ph="N")

    def f_FP8(self, a, e):
        f = self.enum(["i"], [8], fp8, ph="float", rx=r"[-+]?\d+(?:\.\d+)?(?:e[-+]?\d+)?")
        base = f.parse

        def parse(s, ctx):
            try:
                r = base(repr(float(s)), ctx)
            except ValueError:
                return None
            if r is None:
                raise E.HoleError(f"{s} is not an 8-bit float immediate (±n/16 * 2^e, n 16..31, e -3..4)")
            return r
        f.parse = parse
        return f

    def f_S2(self, a, e):           # ldr/str register offset: S means "shift by 2"
        return self.enum([a], [1], lambda S: str(2 * S), ph="N")

    def f_SHLT(self, a, e):          # shl's shape, from immh and Q (op suffix in H4, register suffix in H2)
        f = self.enum(["q", "i"], [1, 7], lambda q, i: shape((shl_es(i) or 8).bit_length() - 4, q) if shl_es(i) else None, ph="T",
                      rx=r"\d+[bhsd]", partial=True)
        f.parse = lambda s, ctx: next(({"q": q, "_es": es} for q in (0, 1) for es in (8, 16, 32, 64)
                                       if shape(es.bit_length() - 4, q) == s.lower()), None)
        f.letters = ["q", "i"]
        return f

    def f_SHL(self, a, e):
        return Shl()

    def f_I5T(self, a, e):           # dup's shape from imm5 and Q
        f = self.enum(["q", "i"], [1, 5], lambda q, i: shape(imm5(i)[0], q) if imm5(i) and (imm5(i)[0] < 3 or q) else None,
                      ph="T", rx=r"\d+[bhsd]", partial=True)
        f.parse = lambda s, ctx: next(({"q": q, "_sz": sz} for q in (0, 1) for sz in range(4) if shape(sz, q) == s.lower()), None)
        return f

    def f_I5E(self, a, e):           # ins's element letter from imm5
        f = self.enum(["i"], [5], lambda i: EL[imm5(i)[0]] if imm5(i) else None, ph="b|h|s|d",
                      rx="[bhsdBHSD]", partial=True)
        f.parse = lambda s, ctx: {"_sz": EL.index(s.lower())} if s.lower() in EL else None
        return f

    def f_I5X(self, a, e):           # the element index from imm5
        f = E.Filter()
        f.ph, f.rx = "N", r"\d+"
        f.render = lambda v, ctx: str(imm5(v["i"])[1]) if imm5(v["i"]) else None
        f.parse = lambda s, ctx: {"_ix": int(s)}
        return f

    def f_T(self, a, e):             # vector shape as the meaning, for Q-only entries
        tab = {0: "8b", 1: "16b"} if e.name in LOGIC else {0: "2s", 1: "4s"} if e.name in S32 else None
        if tab is None:
            return self.f_Q(a, e)
        return self.enum(["q"], [1], lambda q: tab[q], ph="T")

    def f_VL(self, a, e):            # ld1/st1 register list from (t, o): v0 or v0-v3
        def fn(t, o):
            n = VCOUNT.get(o)
            return None if n is None else (self.vreg(t) if n == 1 else f"{self.vreg(t)}-{self.vreg((t + n - 1) % 32)}")
        f = self.enum(["t", "o"], [5, 4], fn, ph="vN-vM", rx=r"[vV]\d+(?:-[vV]\d+)?")
        return f

    def vreg(self, r):
        return self.reg_name("V", r)


def ret_fill(v):
    v["n"] = 30
    return v


def fix(**kw):
    def f(v):
        v.update(kw)
        return v
    return f


class Named2(Named):
    """More named filters (scaled offsets, shift amounts, Arm-style register lists)."""

    def f_B8(self, a, e):            # signed offset in bytes, field scaled by 8
        return E.Dec(a, e.width(a), signed=True, scale=8, ph="N")

    def f_U8(self, a, e):
        return E.Dec(a, e.width(a), scale=8, ph="N")

    def f_H16(self, a, e):
        return self.enum([a], [e.width(a)], lambda h: str(16 * h), ph="0|16|32|48" if e.width(a) == 2 else "0|16")

    def f_H8(self, a, e):
        return self.enum([a], [2], lambda h: str(8 * h), ph="0|8|16|24")

    def f_CI(self, a, e):            # csetm's condition is the inverse of the encoded one
        return self.enum([a], [4], lambda c: T.COND[c ^ 1] if c < 14 else None, ph="lt")

    def f_VR(self, a, e):            # by-element register M:mmmm
        return self.enum(["M", "m"], [1, 4], lambda M, m: self.vreg(M << 4 | m), ph="vN")

    def f_VI(self, a, e):
        return self.enum(["H", "L"], [1, 1], lambda H, L: str(H << 1 | L), ph="i")

    def f_FEL(self, a, e):
        return self.enum(["s"], [1], lambda s: "sd"[s], ph="s|d")

    def f_VLT(self, a, e):           # {v0.16b-v1.16b} without the braces
        import table as _T
        arr = _T.mc.ARR

        def fn(t, o, q, z):
            n = VCOUNT.get(o)
            if n is None or (q, z) not in arr:
                return None
            s = arr[(q, z)]
            return f"{self.vreg(t)}.{s}" + ("" if n == 1 else f"-{self.vreg((t + n - 1) % 32)}.{s}")
        return self.enum(["t", "o", "q", "z"], [5, 4, 1, 2], fn, ph="vN.T-vM.T", rx=r"[vV]\d+\.\w+(?:-[vV]\d+\.\w+)?")

    def f_PI(self, a, e):            # ld1/st1/ld1r with Rm = 31: post-increment by the bytes moved, derived
        f = E.Filter()
        f.ph, f.rx = "N", r"\d+"
        f.render = lambda v, ctx: str(post_bytes(v))
        f.parse = lambda s, ctx: {"_pb": int(s)}
        return f


def post_bytes(v):
    return VCOUNT[v["o"]] * (8 << v["q"]) if "o" in v else 1 << v["z"]


def post_fill(v):
    if v.get("_pb") != post_bytes(v):
        raise E.HoleError(f"the post-increment must be the bytes moved: {post_bytes(v)}")
    v["m"] = 31
    return v
