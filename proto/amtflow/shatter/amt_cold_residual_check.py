"""Manufactured AMTGRID1 comparisons frozen in COLD-RESIDUAL.md."""
import json
from itertools import product
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import numpy as np

import amt_record
import amt_sample
import amt_cold_residual as reader


SHAPE = (5, 6, 7, 8)
CENTER = (2, 3, 2, 4)
T, X, _, _ = np.ogrid[tuple(slice(-i, n-i) for i, n in zip(CENTER, SHAPE))]
T, X = T/8, X/4


def components(out):
    return np.concatenate([out["dI2"], out["AZ_lower"], list(out["Z"].values()),
                           *(v for row in out["balances"].values() for v in row.values())])


class ResidualChecks(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)

    def record(self, name, *, q=1., slip=0., rotation=0., null=0., skew=False):
        data = np.zeros((10, *SHAPE))
        data[0], data[4], data[5], data[9] = q, slip, null, rotation+null
        path = self.folder/name
        amt_record.write(path, data[4 if skew else 0:].swapaxes(0, 1), shape=SHAPE,
                         dct=.125, dx=.25, skew_only=skew)
        return path

    def close(self, actual, expected):
        np.testing.assert_allclose(actual, expected, atol=2e-14, rtol=0)

    def test_flat_and_null(self):
        for path in (self.record("flat"), self.record("null", null=1/8+(T+X)/16)):
            out = reader.residual(path, CENTER)
            self.close(components(out["stencil_radius"]), 0)
            self.close(out["AZ_lower"], 0)
            self.close(list(out["Z"].values()), 0)
            self.close(out["I2_minus_4"], 0)
            for row in out["balances"].values():
                self.close(list(row.values()), 0)

    def test_rotation_cli(self):
        path = self.record("turn", q=.75, rotation=1/8+T/16)
        out = json.loads(subprocess.check_output(
            [sys.executable, "-B", reader.__file__, str(path), *map(str, CENTER)]))
        self.close(components(out["stencil_radius"]), 0)
        self.close(out["AZ_lower"], [-1/64, 0, 0, 0])
        self.close(out["dI2"], [1/32, 0, 0, 0])
        self.assertEqual(out["Z"], {"012": 1/16, "013": 0, "023": 0, "123": 0})
        expected = {"partial": 0, "LC": 0, "eta-half": -1/128, "S-half": -1/96,
                    "eta-metric": -101/24576, "S-metric": -55/8192}
        self.assertEqual(out["balances"].keys(), expected.keys())
        delta = (3/4)**2 + 3*(4/3)**2 - 4 + 1/32
        for name, value in expected.items():
            row = out["balances"][name]
            metric = name.endswith("metric")
            self.close(row["trace"], [9/8192 if metric else 0, 0, 0, 0])
            self.close(row["output_sym"], [1/384 if metric else 0, 0, 0, 0])
            self.close(row["linear"], [value, 0, 0, 0])
            # On this jet ∇·η⁻¹ = (−9/2048 + 1/128,0,0,0) for metric only.
            coeff = -3/128 + delta*(value + (7/2048 if metric else 0))
            self.close(row["hyper_coefficient"], [coeff, 0, 0, 0])
        print("rotation D0", {k: v["linear"][0] for k, v in out["balances"].items()})

    def test_signed_slip(self):
        for a, s in ((1, 1), (1, -1), (-1, 1)):
            path = self.record(f"slip{a},{s}", slip=a/8+s*X/16)
            out = reader.residual(path, CENTER)
            self.close(out["I2_minus_4"], -1/32)
            row = out["balances"]["partial"]
            self.close(row["linear"], [s/16, 0, 0, 0])
            self.close(row["hyper_coefficient"], [-3*s/512, -a*s/32, 0, 0])
        tiny = reader.residual(self.record("tiny", slip=2.**-30+X/16), CENTER)
        self.assertEqual(tiny["I2_minus_4"], -2.**-59)

    def test_symmetric_load(self):
        rows = reader.residual(self.record("time", q=.75+T/16), CENTER)["balances"]
        self.close(rows["partial"]["linear"], [-1/16, 0, 0, 0])
        for key, row in rows.items():
            if key != "partial":
                self.close(list(row.values()), list(rows["LC"].values()))
        path = self.record("space", q=.75+X/16)
        errors = []
        for stride in (2, 1):
            out = reader.residual(path, CENTER, stride)
            actual = out["balances"]["partial"]["linear"]
            self.close(actual, [0, -1/16/(.75**2-(stride/64)**2), 0, 0])
            errors.append(abs(actual[1]+1/9))
        ratio = errors[0]/errors[1]
        print("spatial error ratio", ratio)
        self.assertTrue(3.9 < ratio < 4.1)

    def test_hidden_alternation(self):
        path = self.record("alternate", slip=np.where((X*4) % 2, -1/64, 1/64))
        for stride, radius in ((1, 1/8), (2, 0)):
            out = reader.residual(path, CENTER, stride)
            self.close(out["balances"]["partial"]["linear"], 0)
            self.close(out["stencil_radius"]["balances"]["partial"]["linear"],
                       [radius, 0, 0, 0])

    def test_all_one_sided_stencils(self):
        rng = np.random.default_rng(421)
        samples = rng.uniform(-1/64, 1/64, size=(10, *SHAPE))
        samples[0] += .75
        path = self.folder/"mixed"
        amt_record.write(path, samples.swapaxes(0, 1), shape=SHAPE, dct=.125, dx=.25)
        out = reader.residual(path, CENTER)
        center, radius = components(out), components(out["stencil_radius"])

        # Decode full lower entries independently, use the actual 16 one-sided
        # jets, and apply the same point operator. No radius identity here.
        u = np.moveaxis(amt_sample.lower(samples), (0, 1), (-2, -1))
        base = u[CENTER]
        m, a = (base+base.T)/2-reader.ETA, (base-base.T)/2
        delta = np.sum(base*reader.RAISE*base)-4
        direct = []
        for signs in product((-1, 1), repeat=4):
            du = np.empty((4, 4, 4))
            for i, sign in enumerate(signs):
                index = list(CENTER)
                index[i] += sign
                du[i] = (u[tuple(index)]-base)*sign*(4 if i else 8)
            transposed = du.swapaxes(1, 2)
            direct.append(components(reader._balances(delta, m, a, (du+transposed)/2,
                                                       (du-transposed)/2)))
        worst = max(np.max(abs(np.min(direct, axis=0)-(center-radius))),
                    np.max(abs(np.max(direct, axis=0)-(center+radius))))
        print("16 stencil endpoint error", worst)
        self.assertLess(worst, 2e-14)

    def test_guards(self):
        path = self.record("guards")
        for stride in (0, -1, 3, 1.5):
            with self.assertRaises(ValueError):
                reader.residual(path, CENTER, stride)
        with self.assertRaises(ValueError):
            reader.residual(self.record("skew", skew=True), CENTER)
        grid = np.memmap(path, mode="r+", dtype=amt_record.F64, offset=amt_record.HEADER.size,
                         shape=(SHAPE[0], 10, *SHAPE[1:]))
        grid[2, 6, 3, 2, 5] = np.nan
        grid.flush()
        with self.assertRaisesRegex(ValueError, "2, 3, 2, 5"):
            reader.residual(path, CENTER)


if __name__ == "__main__":
    unittest.main()
