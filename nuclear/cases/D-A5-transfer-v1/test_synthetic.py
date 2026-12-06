import copy
import unittest

from check import check
from worker import deliver, IDS


class Synthetic(unittest.TestCase):
    def setUp(self):
        self.rows = {key: dict(value=v, u="0.01", unit=unit) for key, v, unit
                     in zip(IDS, ("1000", "2", "3"), ("Hz", "1", "1"))}

    def test_controls(self):
        for d in ("1", "2", "3"):
            self.rows[IDS[2]]["value"] = d
            for method in ("exposed_reduced_mass", "upstream_invariant_leading_law"):
                raw = deliver(self.rows, method)
                expected = (int(d)-2)*1000/(2*(int(d)+1)) if method.startswith("exposed") else 0
                self.assertEqual(float.fromhex(raw["shift_Hz"]), expected)
                metered = deliver(self.rows, method, True)
                verdict = check(self.rows, method, [raw]*6, metered)
                for k in ("counts_verified", "arithmetic_ok", "within_gas",
                          "deliveries_identical", "nulls_ok"):
                    self.assertTrue(verdict[k])
                metered["counts"]["setup"]["cmp"] -= 1
                self.assertFalse(check(self.rows, method, [raw]*6, metered)["counts_verified"])

    def test_invalid(self):
        for key in IDS:
            for field, bad in (("value", "0"), ("value", "-1"), ("value", "inf"),
                               ("value", "nan"), ("u", "nan"), ("u", "0"),
                               ("unit", "kHz"), ("unit", "u")):
                rows = copy.deepcopy(self.rows)
                rows[key][field] = bad
                with self.assertRaises(ValueError):
                    deliver(rows, "exposed_reduced_mass")
        self.rows["extra"] = {}
        with self.assertRaises(ValueError):
            deliver(self.rows, "exposed_reduced_mass")


if __name__ == "__main__":
    unittest.main()
