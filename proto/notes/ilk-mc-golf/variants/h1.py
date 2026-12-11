"""H1: H0 with Arm register names: x0..x30, xzr or sp (as the field says), w0..w30, wzr, wsp, v0..v31, d0..d31;
by-element registers `v28[1]`. Everything else as H0 (raw fields, encoding names, strict)."""
import engine as E
from variants import h0

REG = {"X": ("x", "xzr"), "XS": ("x", "sp"), "W": ("w", "wzr"), "WS": ("w", "wsp"), "V": ("v", None), "D": ("d", None)}


def arm_reg(kind, r):
    p, r31 = REG[kind]
    return r31 if r == 31 and r31 else f"{p}{r}"


class V(h0.V):
    name = "h1"

    def reg_name(self, kind, r):
        return arm_reg(kind, r)

    def f_VE(self, a, e):
        return self.enum(list("MmHL"), [1, 4, 1, 1], lambda M, m, H, L: f"v{M << 4 | m}[{H << 1 | L}]", ph="v[i]")
