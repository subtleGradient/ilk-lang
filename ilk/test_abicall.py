"""Tests for how `ilk check` calls a cell (ilk/abicall.c) and for its empty-size rule (cap_floors, empty_lines).
Stdlib only; the calls need gcc on AArch64 and are skipped elsewhere.

    python3 ilk/test_abicall.py        # also run by ilk/test_ilk.py"""
from __future__ import annotations

import ctypes
import platform
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ilk  # noqa: E402

A64 = platform.machine().lower() in ("arm64", "aarch64")

# Each cell is a leaf returning x0 + x1 (or the sum of ten arguments); the bad ones break one rule each.
CELLS = {
    "good":  "add x0, x0, x1\n ret",
    "x19":   "mov x19, x0\n add x0, x0, x1\n ret",                          # the gather mutant `t-in-register-t`
    "x29":   "mov x29, #0\n add x0, x0, x1\n ret",
    "d8":    "fmov d8, xzr\n add x0, x0, x1\n ret",
    "v8hi":  "mov v8.d[1], xzr\n add x0, x0, x1\n ret",                     # only the low half is callee-saved
    "fpcr":  "mov x9, #1 << 24\n msr fpcr, x9\n add x0, x0, x1\n ret",      # flush-to-zero left on
    "sp":    "sub sp, sp, #16\n add x0, x0, x1\n ret",
    "saved": "stp x19, x20, [sp, #-16]!\n mov x19, #7\n add x0, x0, x1\n ldp x19, x20, [sp], #16\n ret",
    "ten":   "add x0, x0, x1\n add x0, x0, x2\n add x0, x0, x3\n add x0, x0, x4\n add x0, x0, x5\n add x0, x0, x6\n"
             " add x0, x0, x7\n ldp x9, x10, [sp]\n add x0, x0, x9\n add x0, x0, x10\n ret",
}
BROKE = {"good": None, "x19": "x19-x29", "x29": "x19-x29", "d8": "d8-d15", "v8hi": None, "fpcr": "FPCR",
         "sp": "SP not restored", "saved": None, "ten": None}


@unittest.skipUnless(A64 and shutil.which("gcc"), "needs gcc on AArch64")
class SentinelCall(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="abicall-"))
        src = "".join(f'__asm__(".text\\n.p2align 2\\n.globl {ilk.SYM}c_{n}\\n{ilk.SYM}c_{n}:\\n {body.replace(chr(10), "\\n")}\\n");\n'
                      for n, body in CELLS.items())
        (cls.tmp / "cells.c").write_text(src)
        so = cls.tmp / f"cells{ilk.SO}"
        subprocess.run(["gcc", *ilk.cflags(), "-o", so, cls.tmp / "cells.c"], check=True)
        cls.lib = ctypes.CDLL(str(so))

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp)

    def test_each_rule(self):
        for name, want in BROKE.items():
            n = 10 if name == "ten" else 2
            call = ilk.cell_call(self.lib, f"c_{name}", "cpu")
            x0, broke = call([ctypes.c_long(i + 1) for i in range(n)])
            with self.subTest(cell=name):
                self.assertEqual(x0, sum(range(1, n + 1)))
                if want is None:
                    self.assertIsNone(broke)
                else:
                    self.assertIn(want, broke or "")

    def test_negative_return_and_pointers(self):
        call = ilk.cell_call(self.lib, "c_good", "base")
        self.assertEqual(call([ctypes.c_long(-5), ctypes.c_long(2)])[0], -3)
        self.assertEqual(call([ctypes.c_void_p(None), ctypes.c_long(4)])[0], 4)

    def test_device_tiers_get_a_plain_call(self):
        call = ilk.cell_call(self.lib, "c_x19", "device")
        self.assertEqual(call([ctypes.c_long(1), ctypes.c_long(2)]), (3, None))


def column(cap: str, ev: str, sig="out y[R, ld] · in r[ld] · int R · int L · int ld") -> ilk.Column:
    params, ret = ilk.parse_sig(sig, "test")
    return ilk.Column("c", "", params, ret, 1, tiers={"cap": cap, "ev": ev, "law": "y[:R, :L] = y[:R, :L] * r[None, :L]"})


EV = "rand 12: R ∈ {1, 64, 256}; L ∈ {1, 17, 96}; ld = (L + 15) // 16 * 16 · tol abs 0, rel 1.2e-7"


class EmptySizes(unittest.TestCase):
    def zeros(self, cap, tier="aarch64", ev=EV):
        c = column(cap, ev)
        return [ln["line"].split()[1] for ln in ilk.empty_lines(c, tier, ilk.parse_ev(ev))]

    def test_every_positive_size_gets_a_zero_case(self):
        self.assertEqual(self.zeros("leaf"), ["R", "L"])
        line = ilk.empty_lines(column("leaf", EV), "aarch64", ilk.parse_ev(EV))[0]
        self.assertEqual(line["kind"], "rand 4")
        self.assertIn("R ∈ {0}", line["domain"])
        self.assertIn("ld = (L + 15) // 16 * 16", line["domain"])   # derived names follow

    def test_floors(self):
        self.assertEqual(self.zeros("leaf · pre: R ≥ 1 · L ≥ 1"), [])
        self.assertEqual(self.zeros("pre: R, L >= 1"), [])
        self.assertEqual(self.zeros("1 <= R <= 8, L ≥ 2"), [])
        self.assertEqual(self.zeros("pre: R ≥ 0 · 0 ≤ L"), ["R", "L"])       # a floor of 0 is no floor
        self.assertEqual(self.zeros("pre: ld ≥ ceil16(L)"), ["R", "L"])       # not a number

    def test_tier_scope(self):
        cap = "leaf · pre (aarch64, x86_64_v3): R ≥ 1 · pre: L ≥ 1"
        self.assertEqual(self.zeros(cap, "aarch64"), [])
        self.assertEqual(self.zeros(cap, "c99"), ["R"])
        self.assertEqual(self.zeros("pre (t8103): R ≥ 1", "aarch64_amx"), ["R", "L"])   # a tier's old name scopes nothing

    def test_only_sizes(self):
        c = column("leaf", "rand 2: R ∈ {1}; L ∈ {1}; ld ∈ {16}; k ∈ {3} · tol abs 0, rel 0",
                   sig="out y[R, ld] · in r[ld] · int R · int L · int ld · int k")
        self.assertEqual(ilk.sizes(c), {"R", "L", "ld"})                    # k is not a size: no zero case
        self.assertEqual(self.zeros("leaf", ev="rand 2: R ∈ {1}; L ∈ {1}; ld ∈ {16} · tol abs 0, rel 0"), ["R", "L", "ld"])

    def test_floors_reach_derived_ints(self):
        line = ilk.empty_lines(column("pre (aarch64): ld ≥ 4", EV), "aarch64", ilk.parse_ev(EV))[1]
        self.assertEqual(line["floors"], {"ld": 4})                         # run_cell skips L = 0 when ld follows it to 0

    def test_sets_with_zero_or_names_are_left_alone(self):
        self.assertEqual(self.zeros("leaf", ev="rand 3: R ∈ {0, 4}; L ∈ {n0}; ld = 16 · tol abs 0, rel 0"), [])
        self.assertEqual(self.zeros("leaf", ev="golden 1: items · tol abs 0, rel 0"), [])


if __name__ == "__main__":
    unittest.main()
