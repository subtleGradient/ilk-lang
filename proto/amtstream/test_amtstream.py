#!/usr/bin/env python3
"""The container evidence of proto/amtstream.ilk: round-trip laws per record type and encoding, crash safety, and
verify on corrupted chunks. Light (a few seconds, small arrays); runs on gold.

  python3 proto/amtstream/test_amtstream.py        # needs numpy; prints one line per law, exit 1 on a failure
"""
from __future__ import annotations

import gzip
import json
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import amtstream as ams  # noqa: E402

RNG = np.random.default_rng(2026)
G = ams.grid([6, 5, 4], spacing=[0.5, 0.25, 0.125], origin=[-1, -2, -3], periodic=[True, False, False], units="fm")


def writer(root, **kw):
    return ams.Writer(root, label="t", params={"a": 1, "b": [1, 2]}, synthetic=True, solver="test", device="cpu",
                      seed=1, t_units="fm/c", **kw)


class RoundTrip(unittest.TestCase):
    """Exact for f32 (float32 input) and raw; f16 and q16 within the stated max_abs_err, which bounds the measured."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def reopen(self, w):
        return ams.open_run(w.dir)

    def check_close(self, got, want, part_meta, exact):
        want = np.asarray(want, np.float64)
        got = np.asarray(got, np.float64)
        self.assertEqual(got.shape, want.shape)
        if exact:
            self.assertTrue(np.array_equal(got, want), "not bit-exact")
            return 0.0
        q = part_meta["quant"]
        err = float(np.abs(got - want).max())
        self.assertLessEqual(err, q["max_abs_err"])
        self.assertLessEqual(abs(err - q["measured"]), 1e-12 + 1e-9 * err)
        return err

    def test_field_every_encoding(self):
        for gz in (False, True):
            w = writer(self.root / f"gz{gz}", compress=gz)
            cases = {}
            for comp in ([3, 3], [3], []):
                x = (RNG.normal(0, 1, comp + G["shape"]) * np.arange(1, int(np.prod(comp or [1])) + 1).reshape(comp + [1, 1, 1] if comp else [1, 1, 1]) ** 2).astype(np.float32)
                for enc in ("f32", "f16", "q16"):
                    rec = w.field(f"F{len(comp)}{enc}", x, t=0.5, step=3, grid=G, units="1", enc=enc, comp_shape=comp)
                    cases[rec["seq"]] = (x, enc)
            w.close()
            run = self.reopen(w)
            for seq, (x, enc) in cases.items():
                r = run.records()[seq]
                self.assertEqual(r.meta["grid"], G)
                self.check_close(r.array(), x, r.meta["parts"]["data"], exact=enc == "f32")
            self.assertEqual(run.verify(), [])

    def test_q16_per_component_bound(self):
        """Components of very different size keep their own scale: the small one stays precise."""
        x = np.stack([RNG.normal(0, 1e4, G["shape"]), RNG.normal(0, 1e-3, G["shape"])]).astype(np.float32)
        w = writer(self.root)
        w.field("mixed", x, t=0, step=0, grid=G, units="1", enc="q16", comp_shape=[2])
        r = self.reopen(w).records()[0]
        y = r.array()
        self.assertLess(float(np.abs(y[1] - x[1]).max()), 1e-7)
        self.check_close(y, x, r.meta["parts"]["data"], exact=False)

    def test_float64_input_f32(self):
        x = RNG.normal(0, 1, [3] + G["shape"])
        w = writer(self.root)
        w.field("v", x, t=0, step=0, grid=G, units="c", enc="f32")
        r = self.reopen(w).records()[0]
        q = r.meta["parts"]["data"]["quant"]
        self.assertLessEqual(float(np.abs(r.array().astype(np.float64) - x).max()), q["max_abs_err"])

    def test_slice(self):
        pg = ams.grid([6, 5], spacing=0.5, origin=-1, axes=("x", "y"))
        x = RNG.normal(0, 3, [3, 3, 6, 5]).astype(np.float32)
        w = writer(self.root)
        w.slice("Uxy", x, t=1, step=2, axis="z", index=2, position=-2.75, grid=pg, units="1", enc="f32", comp_shape=[3, 3])
        w.slice("Uxy_q", x, t=1, step=2, axis="z", index=2, position=-2.75, grid=pg, units="1", enc="q16", comp_shape=[3, 3])
        run = self.reopen(w)
        a, b = run.records("slice")
        self.check_close(a.array(), x, a.meta["parts"]["data"], exact=True)
        self.check_close(b.array(), x, b.meta["parts"]["data"], exact=False)
        self.assertEqual((a.meta["axis"], a.meta["index"], a.meta["position"]), ("z", 2, -2.75))

    def test_polylines(self):
        verts = RNG.normal(0, 1, (30, 3)).astype(np.float32)
        offs = [0, 10, 10, 30]                       # an empty line in the middle is legal
        at = RNG.normal(0, 1, (30, 2)).astype(np.float32)
        w = writer(self.root)
        w.polylines("core", verts, offs, t=0, step=0, units="fm", attrs_v=at, attr_names=["k", "w"], line_ids=[4, 5, 9],
                    closed=[1, 0, 0])
        w.polylines("core_q", verts, offs, t=0, step=1, units="fm", attrs_v=at, attr_names=["k", "w"], enc="q16")
        run = self.reopen(w)
        a, b = run.records("polylines")
        self.check_close(a.array("verts"), verts, a.meta["parts"]["verts"], exact=True)
        self.check_close(a.array("attrs"), at, a.meta["parts"]["attrs"], exact=True)
        self.assertEqual(a.array("offsets").tolist(), offs)
        self.assertEqual(a.array("line_ids").tolist(), [4, 5, 9])
        self.assertEqual([len(v) for v, _ in a.lines()], [10, 0, 20])
        self.check_close(b.array("verts"), verts, b.meta["parts"]["verts"], exact=False)
        with self.assertRaises(ValueError):
            w2 = writer(self.root / "bad")
            w2.polylines("x", verts, [0, 40], t=0, step=0, units="fm")

    def test_mesh_epochs(self):
        w = writer(self.root, compress=True)
        v = RNG.normal(size=(5, 3))
        a = RNG.normal(size=(5, 2))
        f = np.array([[0, 2, 1], [2, 3, 4]])
        for bad in (None, [[0, 1, 5]], [[0, 1, -1]], [[0, 0, 1]], [[0.5, 1, 2]]):
            with self.assertRaises(ValueError):
                w.mesh("m", v, bad, t=0, step=0, units="m")
        with self.assertRaises(ValueError):
            w.mesh("m", v, f, attrs_v=a, attr_names=["one"], t=0, step=0, units="m")
        w.mesh("m", v, f, t=0, step=0, units="m")
        with self.assertRaises(ValueError):
            w.mesh("m", v[:-1], t=1, step=1, units="m")
        w.mesh("m", v+1, t=1, step=1, units="m", attrs_v=a, attr_names=["a", "b"])
        w.mesh("m", v, f[:, ::-1], t=2, step=2, units="m")
        run = self.reopen(w)
        first, second, third = run.records("mesh")
        self.assertEqual(first.meta["epoch"], second.meta["epoch"])
        self.assertNotIn("faces", second.meta["parts"])
        self.assertNotIn("attrs", first.mesh())
        self.assertEqual(third.meta["epoch"], third.seq)
        np.testing.assert_array_equal(second.mesh()["verts"], v+1)
        np.testing.assert_array_equal(second.mesh()["attrs"], a)
        np.testing.assert_array_equal(second.mesh()["faces"], f)
        np.testing.assert_array_equal(third.mesh()["faces"], f[:, ::-1])
        w._log.close()
        with ams.Writer.reopen(w.dir, resume_from_t=1) as resumed:
            resumed.mesh("m", v+2, t=2, step=2, units="m")
        np.testing.assert_array_equal(run.refresh().records("mesh")[-1].mesh()["faces"], f)
        self.assertEqual(run.verify(), [])

    def test_particles_join_by_id(self):
        w = writer(self.root)
        ids = RNG.permutation(1000)[:50]
        traj = {}
        for step in range(3):
            pos = RNG.normal(0, 1, (50, 3)).astype(np.float32)
            order = RNG.permutation(50)             # tracers may come out in any order: ids join them
            w.particles("tr", ids[order], pos[order], t=step * 0.1, step=step, units="fm", attrs=pos[order, :1], attr_names=["x"])
            for i, p in zip(ids, pos):
                traj.setdefault(int(i), []).append(p)
        run = self.reopen(w)
        got = {}
        for r in run.records("particles"):
            for i, p in zip(r.array("ids"), r.array("pos")):
                got.setdefault(int(i), []).append(p)
        self.assertEqual(sorted(got), sorted(traj))
        for i in traj:
            self.assertTrue(np.array_equal(np.array(got[i]), np.array(traj[i])))

    def test_scalars_hist_events(self):
        w = writer(self.root)
        vals = [{"E": 1.5, "res": float("nan")}, {"E": float("inf"), "res": 1e-300}, {"E": -2.0}]
        for i, v in enumerate(vals):
            w.scalars(v, t=i * 0.5, step=i, units={"E": "MeV"})
        counts, edges = np.histogram(RNG.normal(size=500), bins=11)
        w.hist("h", counts, edges, t=1.0, step=2, units="1")
        w.event("reconnection", {"lines": [1, 2], "note": "x"}, t=0.7, step=1)
        w.close()
        run = self.reopen(w)
        s = run.scalars()
        self.assertTrue(np.array_equal(s["E"], [1.5, np.inf, -2.0]))
        self.assertTrue(np.isnan(s["res"][0]) and s["res"][1] == 1e-300 and np.isnan(s["res"][2]))
        h = run.records("hist")[0]
        self.assertTrue(np.array_equal(h.array("counts"), counts) and np.array_equal(h.array("edges"), edges))
        self.assertEqual(run.events()[0]["data"], {"lines": [1, 2], "note": "x"})
        self.assertEqual(run.end["data"]["status"], "ok")
        for line in (w.dir / "records.jsonl").read_text().splitlines():
            json.loads(line, parse_constant=lambda c: self.fail(f"non-standard JSON constant {c}"))

    def test_time_range_and_stride(self):
        w = writer(self.root)
        x = RNG.normal(0, 1, [3] + G["shape"]).astype(np.float32)
        for step in range(5):
            w.field("v", x + step, t=step * 0.25, step=step, grid=G, units="c", enc="q16")
        run = self.reopen(w)
        self.assertEqual([r.step for r in run.records("field", "v", t0=0.25, t1=0.75)], [1, 2, 3])
        r = run.records()[2]
        self.assertTrue(np.array_equal(r.array(stride=2), r.array()[:, ::2, ::2, ::2]))
        self.assertEqual(r.grid(2)["shape"], [3, 3, 2])
        self.assertEqual(r.grid(2)["spacing"], [1.0, 0.5, 0.25])

    def test_refuses_lossy_surprises(self):
        w = writer(self.root)
        x = np.ones([1] + G["shape"], np.float32)
        x[0, 0, 0, 0] = np.nan
        with self.assertRaises(ValueError):
            w.field("q", x, t=0, step=0, grid=G, units="1", enc="q16")
        with self.assertRaises(ValueError):
            w.field("h", x * 1e6, t=0, step=0, grid=G, units="1", enc="f16")
        w.field("ok", x, t=0, step=0, grid=G, units="1", enc="f32")   # NaN is kept exactly by f32
        r = self.reopen(w).records()[0]
        self.assertTrue(np.array_equal(r.array(), x, equal_nan=True))


class CrashAndCorruption(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.w = writer(self.root)
        for step in range(3):
            self.w.field("v", RNG.normal(0, 1, [3] + G["shape"]).astype(np.float32), t=step, step=step, grid=G, units="c")
            self.w.field("p", RNG.normal(0, 1, G["shape"]).astype(np.float32), t=step, step=step, grid=G, units="c",
                         enc="q16", compress=True)

    def tearDown(self):
        self.tmp.cleanup()

    def test_read_while_writing(self):
        run = ams.open_run(self.w.dir)
        self.assertEqual(len(run.records()), 6)
        self.assertIsNone(run.end)
        self.w.scalars({"E": 1}, t=3, step=3)
        self.assertEqual(len(run.refresh().records()), 7)
        self.assertEqual(run.verify(), [])

    def test_torn_last_line_loses_only_that_record(self):
        with open(self.w.dir / "records.jsonl", "ab") as f:
            f.write(b'{"seq":6,"kind":"field","na')      # a crash mid-append
        run = ams.open_run(self.w.dir)
        self.assertEqual(len(run.records()), 6)
        self.assertEqual(run.problems, [])
        self.assertTrue(np.isfinite(run.records()[-1].array()).all())

    def test_orphan_chunk_is_reported(self):
        (self.w.dir / "chunks" / "00000006-v.data.npy").write_bytes(b"partial")
        probs = ams.open_run(self.w.dir).verify()
        self.assertTrue(any("orphan" in p for p in probs), probs)

    def test_verify_catches_flipped_byte(self):
        f = self.w.dir / ams.open_run(self.w.dir).records()[2].meta["parts"]["data"]["file"]
        b = bytearray(f.read_bytes())
        b[-5] ^= 0x10                                   # same size: only the hash can tell
        f.write_bytes(bytes(b))
        probs = ams.open_run(self.w.dir).verify()
        self.assertEqual(len(probs), 1)
        self.assertIn("sha256 mismatch", probs[0])
        self.assertEqual(ams.main(["verify", str(self.w.dir)]), 1)

    def test_verify_catches_truncated_and_missing(self):
        recs = ams.open_run(self.w.dir).records()
        f1 = self.w.dir / recs[1].meta["parts"]["data"]["file"]
        f1.write_bytes(f1.read_bytes()[:-3])
        (self.w.dir / recs[4].meta["parts"]["data"]["file"]).unlink()
        probs = ams.open_run(self.w.dir).verify(deep=False)
        self.assertEqual(len(probs), 2, probs)
        self.assertTrue(any("bytes, not" in p for p in probs) and any("missing" in p for p in probs))

    def test_resume_supersedes_the_crashed_tail(self):
        for step in range(3, 6):                                   # t = 3, 4, 5 written, then a "crash"
            self.w.scalars({"E": step}, t=step, step=step)
        with open(self.w.dir / "records.jsonl", "ab") as f:
            f.write(b'{"seq":99,"ki')                              # torn line
        self.w._log.close()
        w2 = ams.Writer.reopen(self.w.dir, resume_from_t=3.5)      # checkpoint at t = 3.5
        for step in (4, 5, 6):
            w2.scalars({"E": 10 * step}, t=step, step=step)
        w2.close()
        run = ams.open_run(self.w.dir)
        s = run.scalars()
        self.assertEqual(s["t"].tolist(), [3, 4, 5, 6])
        self.assertEqual(s["E"].tolist(), [3, 40, 50, 60])
        self.assertEqual(len(run.superseded), 2)
        self.assertEqual(run.verify(), [])
        self.assertEqual([e["name"] for e in run.events()], ["resume"])
        with self.assertRaises(ValueError):
            ams.Writer.reopen(self.w.dir)                          # closed runs stay closed

    def test_commit_from_environment_without_git(self):
        import os
        os.environ["AMTFLOW_COMMIT"] = "abc1234"
        try:
            p = ams.provenance(repo=Path(self.tmp.name))           # no .git here
        finally:
            del os.environ["AMTFLOW_COMMIT"]
        self.assertEqual((p["git_commit"], p["commit_source"]), ("abc1234", "env"))

    def test_gz_chunk_is_plain_gzip(self):
        p = ams.open_run(self.w.dir).records()[1].meta["parts"]["data"]
        raw = gzip.decompress((self.w.dir / p["file"]).read_bytes())
        self.assertTrue(raw.startswith(b"\x93NUMPY"))

    def test_catalog_and_provenance(self):
        self.w.close()
        rows = list(ams.catalog_rows(self.root, host="tosh"))
        self.assertEqual(sum(r["file"] != "run.json" for r in rows), 6)
        self.assertTrue(all(r["host"] == "tosh" and Path(r["path"]).is_absolute() for r in rows))
        m = ams.open_run(self.w.dir).meta
        self.assertEqual(m["params_sha256"], ams.params_hash({"a": 1, "b": [1, 2]}))
        for k in ("git_commit", "upstream"):
            self.assertIn(k, m["provenance"])
        idx = json.loads((self.root / "runs.json").read_text())
        self.assertEqual([r["run"] for r in idx["runs"]], [self.w.id])


class CodecLaws(unittest.TestCase):
    """The laws the c99 cells are checked against (spec.ilk), on their edges."""

    def test_q16enc_ties_and_clip(self):
        self.assertEqual(ams.q16enc([0.5, 1.5, 2.5, -0.5, 1e9, -1e9], 0, 1).tolist(), [0, 2, 2, 0, 32767, -32767])

    def test_q16rt_bound(self):
        for _ in range(20):
            x = RNG.uniform(-1, 1, 1000).astype(np.float32).astype(np.float64)
            self.assertLessEqual(float(np.abs(ams.q16rt(x) - x).max()), 1.6e-5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
