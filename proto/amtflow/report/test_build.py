#!/usr/bin/env python3
"""build.py and gaps.py end to end, on small planted runs in a temp folder (light: a few seconds on gold).

The planted "REAL" runs here are test fixtures with synthetic=False on purpose, to exercise the real path of
build.py; they never leave the temp folder. Checks: synthetic-only input gives an all-synthetic report with
"SYNTHETIC, no verdict"; a planted real stratum replaces exactly its rows and gets rule verdicts; a run with one
synthetic record, or with a schema problem, is not used; gaps.json and the next-run queue are produced.

  python3 proto/amtflow/report/test_build.py
"""
from __future__ import annotations

import json
import math
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent / "amtstream"))
import amtstream as ams  # noqa: E402
import build as B  # noqa: E402
import fallback as FB  # noqa: E402
import gaps as GP  # noqa: E402
import products as P  # noqa: E402
import schema as S  # noqa: E402

ST = ("M0r2000", "R1", "A1")
H = 3.0                               # tau0
GRIDS = [144, 192, 256]


def write_run(root, rid, *, effect=0.0, noise_seed=0, chaos=0.0, disc=0.0, decay_at=None, synthetic=False,
              synthetic_record=False, drop_key=None, control="none", pair_with=None, mirror=False):
    rng = np.random.default_rng(noise_seed)
    info = S.parse_run_id(rid)
    params = FB.run_params(info["ic"], ST, int(info["grid"]), int(info["seed"]), "sweep", "S1", control, pair_with)
    params.pop("SYNTHETIC")
    w = ams.Writer(root, label=rid, params=params, synthetic=synthetic, solver="test fixture", device="none", run_id=rid, t_units="fm/c")
    t = np.round(np.arange(0, H + 1e-9, 0.05), 6)
    chaos_curve = chaos * np.sin(t * (1 + noise_seed % 7) / 2 + noise_seed) * t / H
    for i, tau in enumerate(t):
        vals = {}
        for j, k in enumerate(S.DIAG):
            v = (1 + j) * (1 + 0.1 * math.sin(tau / 3)) * math.exp(disc + chaos_curve[i])
            if k in ("w999", "s999", "wmax", "smax", "Z", "eps"):
                v *= math.exp(effect)
            vals[k] = v
        vals.update(ncomp=1, adet=3, Wr=(1 if mirror else -1) * 3.9 * math.exp(disc), H=(-1 if mirror else 1) * vals["H"], sigma_core=0.1)
        if decay_at is not None and tau >= decay_at:
            vals["wmax"] *= 0.01
        if drop_key:
            vals.pop(drop_key)
        w.scalars(vals, t=tau * S.TAU0, step=i, name="diag", synthetic=synthetic_record and i == 3 or None)
    for tau in np.arange(0, H + 1e-9, 0.5):
        e = np.logspace(-6, 0, 129)
        base = np.exp(-np.linspace(-3, 3, 128) ** 2)
        w.hist("hist_w", (1000 * base * (1 + effect * np.linspace(0, 1, 128)) + 1).astype(np.int64), e, t=tau * S.TAU0, step=None, units="c/fm")
        w.hist("hist_s", (1000 * base + 1).astype(np.int64), e, t=tau * S.TAU0, step=None, units="c/fm")
        w.hist("hist_qr", np.ones((64, 64), np.int64), np.stack([np.linspace(-1, 1, 65)] * 2), t=tau * S.TAU0, step=None, units="1")
        w.scalars({f"k{k:03d}": k ** -2.0 * math.exp(effect + chaos_curve[int(tau / 0.05)]) for k in range(1, 9)}, t=tau * S.TAU0, step=None, name="spec_E")
        sh = np.outer(np.linspace(1, 2, 24), np.linspace(1, 0.5, 13)) * (1 + effect * np.outer(np.ones(24), np.linspace(0, 1, 13)))
        sh = sh * (1 + chaos_curve[int(round(tau / 0.05))] * 0.1)
        w.field("sh_w2", sh.astype(np.float32), t=tau * S.TAU0, step=None, grid={"shape": [24, 13], "spacing": [0.1, 1], "origin": [0, 0],
                                                                               "periodic": [False, False], "units": "fm", "axes": ["r", "l"]},
                units="c^4/fm^4", comp_shape=[])
    for tau in np.arange(0, H + 1e-9, 0.25):
        v = rng.normal(0, 1, (8, 3)).astype(np.float32)
        w.polylines("core", v, [0, 8], t=tau * S.TAU0, step=None, units="fm",
                    attrs_v=np.zeros((8, len(S.CORE_ATTRS)), np.float32), attr_names=S.CORE_ATTRS)
    g = ams.grid([4] * 3, spacing=1.0, origin=-2, periodic=True, units="fm")
    for tau in np.arange(0, H + 1e-9, 1.0):
        w.field("u_lo", np.zeros((3, 4, 4, 4), np.float32), t=tau * S.TAU0, step=None, grid=g, units="c", enc="f16", comp_shape=[3])
    w.field("u_final", np.zeros((3, 4, 4, 4), np.float32), t=H * S.TAU0, step=None, grid=g, units="c", comp_shape=[3])
    w.close("ok")


def plant_stratum(root, effect, seeds=3, swaps=True):
    k = 0
    for N in GRIDS:
        disc = 0.002 * (144 / N) ** 2
        for ic, eff in (("p", effect), ("n", 0.0), ("p_med", 0.0)):
            for s in range(seeds):
                k += 1
                rid = S.run_id(ic, ST, N, s)
                write_run(root, rid, effect=eff, noise_seed=s, chaos=0.002, disc=disc)
                if ic != "p_med":
                    write_run(root, S.run_id(ic, ST, N, s, "chaos"), effect=eff, noise_seed=s + 50, chaos=0.002, disc=disc,
                              control="chaos", pair_with=rid)
            if ic != "p_med":
                write_run(root, S.run_id(S.MIRRORS_OF_IC[ic], ST, N, 0), effect=eff, noise_seed=0, chaos=0.002, disc=disc,
                          control="mirror", pair_with=S.run_id(ic, ST, N, 0), mirror=True)
    if swaps:
        for x in S.SWAPS:
            if x == "X_sgn":
                continue
            for ic, eff in (("n", effect * 0.6), ("p", effect * 0.4)):
                write_run(root, S.run_id(ic, ST, 192, 0, x), effect=eff, noise_seed=0, chaos=0.002, control=f"swap:{x}",
                          pair_with=S.run_id(ic, ST, 192, 0))
    for ic in S.IC_LOBES:
        for N in GRIDS[1:]:
            write_run(root, S.run_id(ic, ST, N, 0), decay_at=1.5, disc=0.002 * (144 / N) ** 2)


class EndToEnd(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.base = Path(cls.tmp.name)
        cls.fb = cls.base / "fallback"
        FB.products(cls.fb)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def assemble(self, name, plant=None):
        root, sums, out = self.base / name / "streams", self.base / name / "sums", self.base / name / "report"
        root.mkdir(parents=True)
        FB.streams(root, horizon=0.5)
        if plant:
            plant(root)
        B.summarize_root(root, sums)
        build = B.assemble([sums], self.fb, out)
        g = GP.track(out)
        return out, build, g

    def test_synthetic_only(self):
        out, build, g = self.assemble("syn")
        self.assertEqual(build["usable_real"], 0)
        v = json.loads((out / "verdicts.json").read_text())
        self.assertTrue(all(r["verdict"] == S.SYNTHETIC_VERDICT for r in v["rows"]))
        self.assertTrue(all(o["verdict"] == S.SYNTHETIC_VERDICT for o in v["overall"].values()))
        for f in (out / "tables").glob("*.json"):
            self.assertEqual(json.loads(f.read_text())["header"]["synthetic_fraction"], 1.0, f.name)
        idx = json.loads((out / "index.json").read_text())["runs"]
        self.assertEqual(len(idx), 3)
        self.assertTrue(all(r["synthetic"] and not r["usable"] for r in idx))
        self.assertTrue(all(p["status"] == "synthetic" for p in g["products"]))
        self.assertTrue(g["next_runs"])
        self.assertEqual(g["next_runs"][0]["run"].split(".")[1:4], list(("M3e", "R1", "A2")))    # his elastic medium first
        self.assertIn("SYNTHETIC placeholder", (out / "verdicts.md").read_text())

    def test_planted_real_difference(self):
        def plant(root):
            plant_stratum(root, effect=math.log(3.0))
            write_run(root, S.run_id("n", ST, 144, 7), synthetic_record=True)          # one synthetic record: unusable
            write_run(root, S.run_id("n", ST, 144, 8), drop_key="dmin")               # schema problem: unusable
        out, build, g = self.assemble("real", plant)
        sid = S.stratum_id(ST)
        self.assertEqual(build["strata_with_evidence"], [sid])
        self.assertTrue(all(build["controls"][sid].values()), build["controls"][sid])
        self.assertTrue(build["negative_control_pass"][sid])
        rej = build["rejected_runs"]
        self.assertIn("synthetic", rej[S.run_id("n", ST, 144, 7)])
        self.assertTrue(any("dmin" in p for p in rej[S.run_id("n", ST, 144, 8)]))
        v = {(r["hypothesis"], r["stratum"]): r for r in json.loads((out / "verdicts.json").read_text())["rows"]}
        h0, h1a = v[("H0", sid)], v[("H1a", sid)]
        self.assertFalse(h0["synthetic"])
        self.assertEqual(h0["verdict"], "rejected", h0)
        self.assertEqual(h1a["verdict"], "supported", h1a)
        self.assertEqual(v[("H1c", sid)]["reason"], "censored")                       # nothing lost identity in 3 tau0
        self.assertEqual(v[("H1b", sid)]["synthetic"], False)
        other = S.stratum_id(S.PRIMARY[1])
        self.assertEqual(v[("H0", other)]["verdict"], S.SYNTHETIC_VERDICT)           # the rest stays placeholder
        pn = json.loads((out / "tables" / "pn.json").read_text())
        real = [r for r in pn["rows"] if not r["synthetic"]]
        self.assertTrue(real and all(r["stratum"] == sid for r in real))
        self.assertTrue(all(r["runs"] for r in real))
        self.assertTrue(0 < pn["header"]["synthetic_fraction"] < 1)
        lt = [r for r in json.loads((out / "tables" / "lifetimes.json").read_text())["rows"] if not r["synthetic"] and r["ic"] == "uuu"]
        self.assertTrue(lt and all(r["class"] == "short" for r in lt))
        f1 = P.read_figdata(out / "figdata" / "F1.json")
        self.assertEqual(f1["arrays"]["synthetic_by_stratum"][0], False)
        self.assertTrue(f1["synthetic"])
        gp = {p["product"]: p for p in g["products"]}
        self.assertEqual(gp["tables/pn"]["status"], "partial")
        self.assertEqual(gp["verdicts"]["status"], "partial")
        # the queue no longer asks for runs that exist
        queued = {r["run"] for r in g["next_runs"]}
        self.assertNotIn(S.run_id("p", ST, 144, 0), queued)
        import plan
        planted = {x["run"] for x in json.loads((out / "index.json").read_text())["runs"] if x.get("usable")}
        expect = next(x["run"] for x in plan.queue() if x["category"] != "gate" and not x.get("hold") and x["run"] not in planted)
        self.assertEqual(next(r for r in g["next_runs"] if r["block"] != "Q0")["run"], expect)   # the plan's order
        self.assertTrue((out / "gaps.md").is_file())


class NoFudgeGate(unittest.TestCase):
    """Legacy-floor results never enter a verdict; clipped diagnostics read NaN; an unresolved run is not a result."""

    def test_legacy_and_unresolved_are_gated(self):
        import gzip
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "streams"
            root.mkdir()
            ids = {"legacy_m2": "n.M2b.R1.A2.N144.s0", "legacy_m0": "n.M0r2000.R1.A1.N144.s0"}
            for rid in ids.values():
                write_run(root, rid)                                    # no solver_identity: a legacy run
            B.summarize_root(root, Path(tmp) / "sums")
            sums = B.load_summaries([Path(tmp) / "sums"])
            by = {x["run"]: x for x in sums}
            m2, m0 = by[ids["legacy_m2"]], by[ids["legacy_m0"]]
            pool = B.Pool(sums)
            self.assertTrue(any("legacy-floors" in p for p in pool.rejected[ids["legacy_m2"]]), pool.rejected)
            self.assertIn(ids["legacy_m0"], pool.ids)                    # M0 dynamics were never touched by a floor
            for k in ("as_min", "Vcav"):
                self.assertTrue(all(x != x for x in m0["diag"][k]), k)   # but its clipped diagnostics are NaN
            m2["status"] = "unresolved"
            self.assertTrue(any("unresolved" in p for p in B.Pool([m2]).rejected[ids["legacy_m2"]]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
