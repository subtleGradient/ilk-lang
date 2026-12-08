"""Hand-derived synthetic answers; no physical packet, grader or reference read."""
import unittest
import math
from fractions import Fraction

from atom import evaluate
from oracle import exact, pack, registered, verify


class Synthetic(unittest.TestCase):
    def test_packet_binding_and_ulp_boundary(self):
        p = dict(case="he3ion", method="bohr", scale="1.5")
        raw = pack(p)
        for invalid in (dict(p, scale="1.50"), dict(p, q="2"), dict(p, scale=1.5)):
            with self.assertRaises(ValueError):
                registered(p, pack(invalid))
        receipt = evaluate(raw)
        for n in (8, 9):
            receipt[-1] = (4.5 + n * math.ulp(4.5)).hex()
            if n == 8:
                verify(p, raw, receipt)
            else:
                with self.assertRaises(ValueError):
                    verify(p, raw, receipt)

    def test_routes(self):
        for case in ("he3ion", "he4ion", "he4neutral"):
            routes = (("bohr", 12), ("reduced", 9)) if case != "he4neutral" else (
                ("screened", 3255), ("sheet", 3471))
            for method, answer in routes:
                p = dict(case=case, method=method, scale="5120000000" if case == "he4neutral" else "4")
                if method != "bohr":
                    p["q"] = "3"
                with self.subTest(case=case, method=method):
                    self.assertEqual(exact(p)[1], Fraction(answer))
                    raw = pack(p)
                    receipt = evaluate(raw)
                    verify(p, raw, receipt)
                    receipt[-1] = float(answer + 1).hex()
                    with self.assertRaises(ValueError):
                        verify(p, raw, receipt)


if __name__ == "__main__":
    unittest.main()
