"""Small CPU boundary probes, no discovery seeds. Run as a script in amtflow-env."""
import json
import math
import os
from pathlib import Path
import runpy
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / d) for d in ("elastic", "alt", "fast", "report")]
import cases, director, fused, m3e, p4classify, phase2d, run, sg_bench, solver, telegraph, terms, ve
import build
from strict import IDENTITY, STRICT, Unresolved


class Campaign(unittest.TestCase):
    def test_throttle_boundary(self):
        a = terms.Throttle(0.5, 0)
        a.wc = 1.0
        u2 = torch.tensor([0., terms.M.ALPHA], dtype=torch.float64)
        w2 = torch.zeros_like(u2)
        self.assertEqual(a.nu(u2, w2).tolist(), [0.5, 0.])
        u2[1] = math.nextafter(float(u2[1]), math.inf)
        with self.assertRaises(Unresolved) as fail:
            a.nu(u2, w2)
        self.assertEqual(fail.exception.state["cell_index"], [1])
        b = terms.Throttle(0.5, 1)
        b.wc = 0.
        with self.assertRaises(Unresolved):
            b.nu(u2, w2)  # chi = 0/0, not a branch of the law

    def test_clock_and_resource_guard(self):
        g = solver.Grid(8, device="cpu")
        f = solver.Flow(g, solver.taylor_green(g, 2) * 0, 0.)
        self.assertTrue(torch.isinf(f.cfl_dt(f.fields()[0], 0.5)).all())
        with self.assertRaises(Unresolved):
            f.step()  # infinite advective bound, no target
        f.run(1e-8)
        self.assertEqual(f.steps, 1)
        f.step(dt=[1., 0.5])
        f.step(t_end=1.)  # one finished lane can wait
        self.assertEqual(f.t.flatten().tolist(), [1., 1.])
        before = f.uh.clone()
        with self.assertRaises(Unresolved):
            f.step(dt=[1., 1e-10])  # below one float32 clock tick
        with self.assertRaises(Unresolved):
            f.run(2., max_steps=f.steps, on=lambda _: self.fail("published unvisited sample"))
        self.assertTrue(torch.equal(before, f.uh))
        self.assertEqual(f.steps, 3)

    def test_rejected_candidate_is_atomic(self):
        g = solver.Grid(8, device="cpu")
        f = solver.Flow(g, solver.taylor_green(g), 0.1)
        f.step(dt=0.01)
        before = f.uh.clone(), f.t.clone(), f.diss.clone(), f._pend
        with patch.object(f, "nonlin", return_value=torch.full_like(f.uh, math.nan)):
            with self.assertRaises(Unresolved):
                f.step(dt=0.01)
        for x, y in zip(before, (f.uh, f.t, f.diss)):
            self.assertTrue(torch.equal(x, y))
        self.assertIs(before[3], f._pend)
        self.assertEqual(f.steps, 1)

    def test_invalid_tracer_is_atomic(self):
        g = solver.Grid(8, device="cpu")
        f = solver.Flow(g, solver.taylor_green(g), 0.1, tracers=np.zeros((1, 1, 3)))
        with patch.object(solver, "sample", side_effect=[f.X, torch.full_like(f.X, math.inf)]):
            with self.assertRaises(Unresolved):
                f.step(dt=0.01)
        self.assertFalse(bool(f.X.any()))
        self.assertEqual(f.steps, 0)

    def test_resume_rejects_mixed_arithmetic_before_truncation(self):
        with tempfile.TemporaryDirectory() as root:
            d = Path(root) / "trial"
            d.mkdir()
            log = d / "records.jsonl"
            log.write_text("preserve\n")
            for old, new in [("legacy-floors", IDENTITY), (IDENTITY, "legacy-floors"), (None, IDENTITY)]:
                (d / "run.json").write_text(json.dumps(dict(run="trial", params=dict(solver_identity=old))))
                with self.assertRaises(ValueError):
                    run.resume_writer(root, "trial", 0, dict(solver_identity=new))
                self.assertEqual(log.read_text(), "preserve\n")

    def test_closed_stream_cannot_be_truncated_on_resume(self):
        with tempfile.TemporaryDirectory() as root:
            identity = dict(solver_identity=IDENTITY, solver_backend="cpu")
            w = run.ams.Writer(root, label="trial", run_id="trial", params=identity, synthetic=False, solver="test")
            w.event("unresolved")
            w.close("unresolved")
            with self.assertRaises(ValueError):
                run.resume_writer(root, "trial", 0, identity)
            self.assertEqual(run.ams.open_run(w.dir).end["data"]["status"], "unresolved")

    def test_cuda_resume_rejects_scalar_division_history(self):
        trial = SimpleNamespace(g=SimpleNamespace(dev=torch.device("cuda"), N=16), model=SimpleNamespace(prov=[]),
                                box=1., level="M2a", cfl=0.4, a=SimpleNamespace(id="trial", tier="sweep"), v={"f64": False})
        current = run.Run.identity(trial)
        old = {k: v for k, v in current.items() if k != "compliance_divisor"}
        with tempfile.TemporaryDirectory() as root:
            w = run.ams.Writer(root, label="trial", run_id="trial", params=old, synthetic=False, solver="test")
            w.event("checkpoint")
            with self.assertRaisesRegex(ValueError, "incompatible solver"):
                run.resume_writer(root, "trial", 0, current)
            w.close()

    def test_unresolved_receipt(self):
        # A deliberately over-bound initial field: fails before spawning any core workers.
        rid = "p.M2b.R1.A1.N24.s0.f64"
        with tempfile.TemporaryDirectory() as root, patch.object(sys, "argv", ["run.py", rid, "--data", root]):
            with patch.object(run.signal, "signal"), self.assertRaises(SystemExit) as stop:
                run.main()
            self.assertEqual(stop.exception.code, 6)
            receipt = json.loads((Path(root) / "receipts" / "aborts" / f"{rid}.unresolved.json").read_text())
            diag = receipt["diagnostic"]
            self.assertEqual(diag["quantity"], "alpha_s^2")
            self.assertLess(diag["value_min"], 0)
            self.assertEqual(len(diag["cell_position_fm"]), 3)
            self.assertEqual((diag["t_tau0"], diag["step"], diag["resolution_N"]), (0., 0, 24))
            self.assertEqual(diag["recipe"]["solver_identity"], IDENTITY)
            with np.load(diag["last_valid_state"]) as z:
                self.assertTrue(np.isfinite(z["uh"]).all())
            summary = build.summarize(Path(root) / "streams" / rid)
            self.assertEqual(summary["status"], "unresolved")
            self.assertFalse(build.Pool([summary]).real)

    def test_report_provenance(self):
        for level, identity, backend, tier, accepted in (
            ("M3e", IDENTITY, "cpu", "eager", True),
            ("M3e", "strict-1", "cpu", "eager", False),
            ("M3e", IDENTITY, "mps", "compiled:mps", False),
            ("M3e", IDENTITY, "mps", "eager", False),
            ("M3e", IDENTITY, "cuda", "eager", False),
            ("M3e", IDENTITY, "cuda", "compiled:cuda", False),
            ("M3e", IDENTITY, None, "eager", False),
            ("M3e", IDENTITY, "cpu", None, False),
            ("M2a", IDENTITY, "cpu", "eager", False),
            ("M3", IDENTITY, "cpu", "eager", False),
            ("M1", "unknown", "cpu", "eager", False),
        ):
            params = dict(solver_identity=identity, solver_backend=backend,
                          amt_terms=[dict(term="numerics: point formulas", prov=tier)])
            diag = dict(t=[0., 1.], ncomp=[1, 1], adet=[3, 3], wmax=[1., 1.])
            s = dict(run=f"n.{level}.R1.A2.N144.s0", meta=dict(params=params), problems=[], synthetic=False, status="done", diag=diag)
            self.assertEqual(bool(build.Pool([s]).real), accepted, s)
            if accepted:
                diag["adet"][-1] = math.nan
                self.assertFalse(build.Pool([s]).real)

    def test_partial_parity_and_zero_reference(self):
        script = HERE / "diagnose" / "parity.py"
        with tempfile.TemporaryDirectory() as root, patch.dict(os.environ, PARITY_COMPARE="1"):
            argv = [str(script), root, str(HERE.parents[1]), "strict", "legacy"]
            rid = "n.M3e.R1.A2.N144.s0"
            for name, n in (("strict", 21), ("legacy", 18)):
                w = run.ams.Writer(Path(root) / name / "streams", label=rid, run_id=rid, params={}, synthetic=True, solver="test")
                for i in range(n):
                    w.scalars(dict(E=float(name == "legacy")), t=i, step=i)
                w.close("ok")
            with patch.object(sys, "argv", argv), patch("builtins.print"), self.assertRaises(SystemExit):
                runpy.run_path(str(script))
            d = json.loads((Path(root) / "parity.json").read_text())["cases"]["legacy"]
            self.assertFalse(d["aligned"])
            self.assertEqual(d["max_abs"]["E"], 1.)
            self.assertIsNone(d["scalars_differing_from_strict"]["E"])
            self.assertIsNone(d["worst_rel"])


class Elastic(unittest.TestCase):
    def test_telegraph_limit(self):
        d = torch.tensor([0., 5e-13], dtype=torch.complex128)
        # Scale time so the small nonzero d is distinguishable from the exact limit.
        q = telegraph.response(5e-13, d, 2e12)
        self.assertAlmostEqual(float(q[0]), 2 / math.e)
        self.assertAlmostEqual(float(q[1]), 1.)

    def test_bench_stop_keeps_spectra(self):
        g = ve.Box(2, 8)
        f = ve.Flow(g, torch.zeros(2, 8, 8, dtype=g.dt), ve.Law())
        f.step(dt=0.01)
        with self.assertRaises(Unresolved) as fail:
            f.step(dt=0.)
        with tempfile.TemporaryDirectory() as root, patch.object(cases, "HERE", Path(root) / "elastic"):
            cases.HERE.mkdir()
            with patch.object(cases, "save") as save, self.assertRaises(SystemExit) as stop:
                cases.stop("trial", [], {}, f, fail.exception)
            self.assertEqual(stop.exception.code, 6)
            d = save.call_args.args[1][0]["unresolved"]
            self.assertEqual((d["t"], d["step"], d["N"]), (0.01, 1, 8))
            with np.load(d["state"]) as z:
                np.testing.assert_array_equal(z["Sh"], f.Sh.numpy())
                np.testing.assert_array_equal(z["uh"], f.uh.numpy())

    def test_inverse_laplacian_and_rest(self):
        g = ve.Box(2, 8, L=1e17)
        self.assertEqual(float(g.k2i[0, 0]), 0.)
        self.assertAlmostEqual(float(g.k2i[1, 0] * g.k2[1, 0]), 1.)
        f = ve.Flow(g, torch.zeros(2, 8, 8, dtype=g.dt), ve.Law(), frozen=True)
        v = f.look()
        self.assertTrue(all(math.isnan(v[k]) for k in ("budget", "tail_s", "tail_w")))
        self.assertTrue(math.isinf(f.dt_max(0.5)))
        f.run(1e-14)
        self.assertEqual((f.steps, f.t), (1, 1e-14))
        with self.assertRaises(Unresolved):
            f.step(dt=0.)

    def test_root_and_fallback(self):
        self.assertEqual(fused.install("cpu"), "eager: no GPU")
        for d in (2, 3):
            g = ve.Box(d, 8)
            law = ve.Law("alm")
            S = ve.rest(law, g, (1,) * d)
            G = [[torch.zeros_like(S[0]) for _ in range(d)] for _ in range(d)]
            self.assertFalse(bool(ve.local_rate(law, g, S, G).any()))
            S[-1] = 0
            before = S.clone()
            with self.assertRaises(Unresolved) as fail:
                ve.local_rate(law, g, S, G)
            self.assertEqual(fail.exception.state["quantity"], "det(b)")
            self.assertTrue(torch.equal(S, before))
        S = ve.rest(law, g, (1, 1, 1))
        S[0] = 1e20  # det(b) positive, but tr(b) - b00 rounds to zero
        with self.assertRaises(Unresolved) as fail:
            ve.local_rate(law, g, S, G)
        self.assertEqual(fail.exception.state["quantity"], "det(tr(b)I-b)")

    def test_m3e_singular_step(self):
        g = solver.Grid(8, device="cpu")
        f = m3e.Elastic(g, solver.taylor_green(g) * 0)
        f.uh[0, -1, 0, 0, 0] = -1  # b_zz = 0; d = b - I
        before = f.uh.clone()
        with self.assertRaises(Unresolved):
            f.step(dt=0.01)
        self.assertTrue(torch.equal(f.uh, before))
        self.assertEqual((f.steps, f.filtered), (0, 0.))


class Alternatives(unittest.TestCase):
    def test_entrypoints(self):
        for module in (sg_bench, phase2d, director):
            for fn in (module.run, module.table):
                with self.assertRaisesRegex(SystemExit, "held"):
                    fn()
        with self.assertRaisesRegex(SystemExit, "held"):
            director.evidence_batch(64, 0.05, 1, [0], False, "cpu", None)
        with self.assertRaisesRegex(SystemExit, "held"):
            phase2d.batch("G4", 1., 1., [0], 8, "cpu", "f64", "base", "forbidden")
        with self.assertRaisesRegex(SystemExit, "held"):
            sg_bench.simulate(dict(label="evidence"))

    def test_sg_zero_mode(self):
        med = sg_bench.Medium(16, 0.01, 0., 0.5)
        med.step(np.zeros(16), np.zeros(16), 0., None)
        self.assertEqual(med._s[0], med.dt)

    def test_phase_hole(self):
        sim = phase2d.GP(8, 1., 0.01, 1, "cpu", "f64")
        psi = torch.zeros(1, 8, 8, dtype=sim.cdt)
        with self.assertRaises(phase2d.BlowUp):
            sim.windings(psi)
        self.assertFalse(bool(psi.any()))
        z = psi[0].numpy()
        self.assertIsNone(phase2d.circulation(z, z, z, 1., (1., 1.), 1., 1.))
        self.assertEqual(phase2d.circulation(z + 1, z, z, 1., (1., 1.), 1., 1.), 0.)

    def test_director_domain(self):
        d = director.Director(4, 1., 0.05, "cpu", torch.float64)
        x = torch.tensor([0., 1.], dtype=torch.float64)
        self.assertEqual(float(d.df(x[:1])), 1.)
        with self.assertRaises(director.Unresolved) as fail:
            d.df(x)
        self.assertEqual(fail.exception.diag["lane_cell"], (1,))
        with self.assertRaises(director.Unresolved):
            director.solve3(torch.zeros(1, 3, 3), torch.ones(1, 3))
        n = torch.zeros(1, 3, 4, 4, 4, dtype=torch.float64)
        with self.assertRaises(director.Unresolved):
            d.step(n, n, n, 0.1)
        self.assertFalse(bool(n.any()))

    def test_director_missing_observation(self):
        for value in (0., math.nan, None):
            tex = [dict(Q=1., E=value, c=[1, 2, 3])]
            frames = [dict(t=i, stage="prep" if i == 1 else "evidence", tex=tex, Q=1.) for i in (1, 2)]
            v = p4classify.lane(dict(id="probe", N=8, zeta=0.05, A=1, mirror=False, admissible=True,
                                     frames=frames, T_prep=1., T_ev=1.))
            self.assertTrue(all(v[k] is None for k in ("E1", "E3", "RR4_Q")))


if __name__ == "__main__":
    assert STRICT
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    unittest.main(verbosity=2)
