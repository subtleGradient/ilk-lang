"""Synthetic fixtures only; these do not import a solver or observed constants."""

import math
import unittest
from decimal import Decimal
from fractions import Fraction as Q

from check import CENTROID, GRIDS, WIDTH, binary64, evaluate


def hx(value):
    return float(value).hex()


def facts(**changes):
    return dict(dict(K=2**34, M=3, uK="0", uM="0", reference=2**33, uReference=2,
                     unit="Hz", observable=CENTROID, authorized_inputs=True,
                     reference_unit="Hz", prereg="intact", replay="verified"), **changes)


def rank(n, offset):
    # Choose an actual cell of the specified bisection tree, near a synthetic
    # displaced level. Same base cell on each mesh makes ratios exact.
    index = (1 - Q(1, 2*n*n)) // WIDTH + offset
    lo = -1 + index*WIDTH
    return dict(lo=hx(lo), hi=hx(lo+WIDTH), mid=hx(lo+WIDTH/2),
                elo_count=n-1, ehi_count=n)


def f_run():
    grids = []
    for (box, den), offset in zip(GRIDS, (1600, 400, 100, 100)):
        grids.append(dict(L=box, den=den, ranks=[rank(1, offset), rank(2, 2*offset)],
                          initial_lo_count=0, initial_hi_count=2))
    extrap = []
    for n in range(2):
        mid, fine = (binary64(g["ranks"][n]["mid"]) for g in grids[1:3])
        extrap.append(hx((4*fine-mid)/3))
    e1, e2 = map(binary64, extrap)
    return dict(method="F", hz=hx(2*2**34*Q(3, 4)*(e2-e1)), extrap=extrap, grids=grids)


class SyntheticChecker(unittest.TestCase):
    def test_three_own_formulas(self):
        for run in (dict(method="U", hz=hx(3*2**32)), dict(method="C", hz=hx(9*2**30)), f_run()):
            with self.subTest(method=run["method"]):
                out = evaluate(run, facts())
                self.assertEqual(out["fidelity"], "pass", out)
                self.assertEqual(out["signed_residual_hz"], str(binary64(run["hz"]) - 2**33))

    def test_guard_boundaries(self):
        p = 3*2**32
        run = dict(method="U", hz=hx(p))
        for sign in (1, -1):
            for dist, status in (("999999996", "pass"), ("999999996.0000000001", "unresolved"),
                                 ("1000000004", "unresolved"), ("1000000004.0000000001", "miss")):
                # Preserve a sub-binary64 quantum in the printed reference.
                ref = str(Decimal(p) - sign*Decimal(dist))
                out = evaluate(run, facts(reference=ref))
                self.assertEqual(out["margin_hz"], "4")
                self.assertEqual(out["signed_residual_hz"], str(sign*Q(dist)))
                self.assertEqual(out["accuracy"], status)

    def test_derivatives_use_only_allowed_inputs_and_count_B_once(self):
        for method, model, propagated in (("U", 75, Q(3, 4)*2),
                                          ("C", 50, Q(3, 4)*(Q(2, 3)*2+Q(100, 9)*3))):
            out = evaluate(dict(method=method, hz=hx(model+1)),
                           facts(K=100, M=2, uK=2, uM=3, uReference="0.125"))
            self.assertEqual(out["numerical_error_hz"], "1")
            self.assertEqual(out["margin_hz"], str(1 + 2*(Q(1, 8)+propagated)))

    def test_khz_conversion(self):
        run = dict(method="C", hz=hx(9*2**30))
        a = evaluate(run, facts(reference="8234.12", uReference="0.2", uK="0.0123"))
        b = evaluate(run, facts(reference="8.23412", uReference="0.0002", uK="0.0123",
                                reference_unit="kHz"))
        self.assertEqual(a, b)
        self.assertEqual(a["signed_residual_hz"], str(9*2**30-Q("8234.12")))

    def test_four_hz_gates(self):
        for run in (dict(method="U", hz=hx(3*2**32)), dict(method="C", hz=hx(9*2**30)), f_run()):
            # Choose dyadic K so F conversion below is exactly representable.
            external = facts()
            if run["method"] == "F":
                external["M"] = 1
                e1, e2 = map(binary64, run["extrap"])
                p = 2**34*(e2-e1)
            else:
                p = binary64(run["hz"])
            for delta in (-4, 4):
                boundary = p+delta
                # If F conversion is not binary64, choose adjacent inside/outside.
                edge = float(boundary)
                direction = math.copysign(math.inf, delta)
                if abs(Q(edge)-p) > 4:
                    edge = math.nextafter(edge, -direction)
                outside = math.nextafter(edge, direction)
                self.assertLessEqual(abs(Q(edge)-p), 4)
                self.assertGreater(abs(Q(outside)-p), 4)
                self.assertEqual(evaluate(run | {"hz": hx(edge)}, external)["fidelity"], "pass")
                self.assertEqual(evaluate(run | {"hz": hx(outside)}, external)["fidelity"], "fail")

    def test_reversed_dropped_mass_and_half_frequency(self):
        for method, value in (("C", -9*2**30), ("F", -9*2**30), ("C", 3*2**32),
                              ("F", 3*2**32), ("U", 9*2**30), ("U", 3*2**31)):
            run = f_run() if method == "F" else dict(method=method)
            out = evaluate(run | dict(hz=hx(value)), facts(reference=abs(value)))
            self.assertEqual(out["fidelity"], "fail")
            self.assertIsNone(out["accuracy"])
            self.assertEqual(out["signed_residual_hz"], str(value-abs(value)))

    def test_second_rank_convergence(self):
        # rank 2 mid and fine offsets are 800, 200, so change ratio is
        # (coarse-800)/600. Vary just the coarse mesh to hit both endpoints.
        for offset, status in ((2599, "fail"), (2600, "pass"), (3800, "pass"), (3801, "fail"),
                               (800, "fail"), (200, "fail")):
            run = f_run()
            run["grids"][0]["ranks"][1] = rank(2, offset)
            self.assertEqual(evaluate(run, facts())["fidelity"], status)
        for shift, status in ((int(Q(1, 10**9)/WIDTH), "pass"),
                              (int(Q(1, 10**9)/WIDTH)+1, "fail")):
            run = f_run()
            run["grids"][3]["ranks"][1] = rank(2, 200+shift)
            self.assertEqual(evaluate(run, facts())["fidelity"], status)

    def test_second_rank_level_and_model_frequency(self):
        run = f_run()
        for grid, shift in zip(run["grids"], (3200, 800, 200, 200)):
            grid["ranks"][1] = rank(2, shift+3000)
        mid, fine = (binary64(g["ranks"][1]["mid"]) for g in run["grids"][1:3])
        run["extrap"][1] = hx((4*fine-mid)/3)
        self.assertEqual(evaluate(run, facts())["reason"], "rank 2: level error")
        for grid, shift in zip(run["grids"], (3200, 800, 200, 200)):
            grid["ranks"][1] = rank(2, shift+2000)
        mid, fine = (binary64(g["ranks"][1]["mid"]) for g in run["grids"][1:3])
        run["extrap"][1] = hx((4*fine-mid)/3)
        e1, e2 = map(binary64, run["extrap"])
        # Pick an integer synthetic K with 3Kq/4 integral and the serialized
        # conversion within 4 Hz of model + 10 MHz. Hit the guard exactly,
        # then cross it by one representable frequency.
        relative_error = Q(8, 3)*(e2-e1)-1
        k = 16*round(10**7/(9*relative_error))
        edge = Q(9, 16)*k + 10**7
        run["hz"] = hx(edge)
        out = evaluate(run, facts(K=k))
        self.assertEqual(out["numerical_error_hz"], str(10**7))
        self.assertEqual(out["fidelity"], "pass")
        run["hz"] = hx(math.nextafter(float(edge), math.inf))
        self.assertEqual(evaluate(run, facts(K=k))["reason"], "own-model frequency error")

    def test_incomplete_or_inconsistent_evidence(self):
        for mutate in (lambda r: r["grids"].pop(),
                       lambda r: r["grids"][0].pop("initial_hi_count"),
                       lambda r: r["grids"][2].update(initial_lo_count=False),
                       lambda r: r["grids"][2].update(initial_hi_count=3),
                       lambda r: r["grids"][1].update(den=32),
                       lambda r: r["grids"][3]["ranks"].pop(),
                       lambda r: r["grids"][0]["ranks"][1].update(ehi_count=3),
                       lambda r: r["grids"][0]["ranks"][1].update(lo=hx(-1)),
                       lambda r: r["grids"][0]["ranks"][1].update(mid=hx(-1)),
                       lambda r: r["extrap"].reverse(),
                       lambda r: r["extrap"].__setitem__(1, hx(-0.125))):
            run = f_run()
            mutate(run)
            out = evaluate(run, facts())
            self.assertEqual(out["fidelity"], "fail")
            self.assertIsNone(out["accuracy"])
            self.assertIsNotNone(out["signed_residual_hz"])

    def test_unknown_invalid_noncomparable(self):
        run = dict(method="C", hz=hx(9*2**30))
        for key in ("replay", "prereg", "unit", "observable", "authorized_inputs", "uM",
                    "uK", "reference", "reference_unit", "uReference"):
            outside = facts()
            del outside[key]
            self.assertEqual(evaluate(run, outside)["accuracy"], "unresolved", key)
        for change in (dict(unit="kHz"), dict(observable="probe"), dict(authorized_inputs=False),
                       dict(reference_unit="angular frequency")):
            self.assertEqual(evaluate(run, facts(**change))["accuracy"], "noncomparable")
        for change in (dict(prereg="violated"), dict(replay="broken")):
            self.assertEqual(evaluate(run, facts(**change))["accuracy"], "invalid")
        self.assertIsNone(evaluate(run, facts(M=None))["accuracy"])
        self.assertIsNone(evaluate(dict(method="U"), facts())["accuracy"])

    def test_lossless_binary64(self):
        self.assertEqual(binary64("bfe0000000000000"), Q(-1, 2))
        self.assertEqual(binary64("0x0000000000000001"), Q(1, 2**1074))
        for bad in ("nan", "inf", 1.2, "0x1.00000000000001p0", "0x1p-1075",
                    "7ff0000000000000"):
            with self.assertRaises(ValueError):
                binary64(bad)


if __name__ == "__main__":
    unittest.main()
