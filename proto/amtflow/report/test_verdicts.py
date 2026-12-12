#!/usr/bin/env python3
"""Tests of the PREREG decision rules (verdicts.py) on planted synthetic inputs, both ways. Light: runs on gold.

  python3 proto/amtflow/report/test_verdicts.py

The four planted strata of the task: no difference (H0 supported), a real difference (H0 rejected, H1a supported),
a chaos-only difference (p-n divergence no larger than same-kind: undecided, inside_floor), and an under-resolved
difference that shrinks with resolution (undecided, not_converged).
"""
from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import schema as S  # noqa: E402
import verdicts as V  # noqa: E402

from planted import CONTROLS, GRIDS, T, plant  # noqa: E402


class Planted(unittest.TestCase):
    def test_undefined_controls_cannot_decide(self):
        ev = plant(effect=0.0, d_pn=0.4)
        for r in ev.res:
            for key in ("pp", "nn", "num"):
                r.D["D_sh"][key][:] = 0
            self.assertTrue(np.isnan(V.scr(r, "D_sh")).all())
            r.mirror_lr["w999"][:] = np.nan
            self.assertTrue(np.isnan(V.lr_floor(r, "w999")).all())
        self.assertEqual(V.h0_verdict(ev)["verdict"], "undecided")
        self.assertEqual(V.h1a_verdict(ev)["verdict"], "undecided")

    def test_no_difference_supports_H0(self):
        ev = plant(effect=0.0)
        r = V.h0_verdict(ev)
        self.assertEqual(r["verdict"], "supported", r)
        self.assertEqual(r["grade"], "B")                   # three grids, 8 seeds, converged
        self.assertEqual(V.h1a_verdict(ev)["verdict"], "rejected")

    def test_real_difference_rejects_H0_supports_H1a(self):
        ev = plant(effect=math.log(3.0))
        r = V.h0_verdict(ev)
        self.assertEqual(r["verdict"], "rejected", r)
        self.assertGreaterEqual(abs(r["value"]), math.log(1.1))
        a = V.h1a_verdict(ev)
        self.assertEqual(a["verdict"], "supported", a)
        self.assertGreater(a["value"], 2)

    def test_modest_difference_rejects_H0_and_fails_H1a(self):
        ev = plant(effect=math.log(1.2))
        self.assertEqual(V.h0_verdict(ev)["verdict"], "rejected")
        self.assertEqual(V.h1a_verdict(ev)["verdict"], "rejected")   # "rejecting H0 does not support H1"

    def test_chaos_only_is_undecided(self):
        ev = plant(effect=0.0, chaos=0.6, d_pn=0.3, d_same=0.3)
        r = V.h0_verdict(ev)
        self.assertEqual(r["verdict"], "undecided", r)
        self.assertEqual(r["reason"], "inside_floor", r)
        # the median curves of p and n do differ by more than 10 %: only the floor stops a rejection
        fin = ev.finest()[-1]
        self.assertTrue(np.nanmax(np.abs(V.lr_median(fin, "w999"))) > math.log(1.1))
        self.assertNotEqual(V.h1a_verdict(ev)["verdict"], "supported")

    def test_under_resolved_difference_is_undecided(self):
        ev = plant(effect=0.0, shrink=0.6)
        fin = ev.finest()
        for r in fin:                                       # visibly different at both finest grids
            self.assertGreater(np.nanmin(V.lr_median(r, "w999")[V.window(r, 20)]), math.log(1.1))
        r = V.h0_verdict(ev)
        self.assertEqual(r["verdict"], "undecided", r)
        self.assertEqual(r["reason"], "not_converged", r)
        self.assertFalse(ev.converged["w999"])
        a = V.h1a_verdict(ev)
        self.assertEqual((a["verdict"], a["reason"]), ("undecided", "not_converged"))

    def test_negative_control_failure_invalidates(self):
        ev = plant(effect=math.log(3.0), neg_pass=False)
        for f in (V.h0_verdict, V.h1a_verdict, V.h1c_verdict):
            r = f(ev)
            self.assertEqual((r["verdict"], r["reason"]), ("undecided", "negative_control_failed"))

    def test_controls_incomplete_gives_no_verdict(self):
        c = dict(CONTROLS, swaps=False)
        r = V.h0_verdict(plant(effect=math.log(3.0), controls=c))
        self.assertEqual((r["verdict"], r["reason"]), ("undecided", "controls_incomplete"))
        self.assertEqual(r["grade"], "D")

    def test_few_seeds_cannot_support_H0(self):
        r = V.h0_verdict(plant(effect=0.0, seeds=3))
        self.assertEqual(r["verdict"], "undecided")
        self.assertIn("8 seeds", r["detail"])

    def test_synthetic_input_never_a_verdict(self):
        r = V.h0_verdict(plant(effect=math.log(3.0), synthetic=True))
        self.assertEqual(r["verdict"], S.SYNTHETIC_VERDICT)
        self.assertEqual(r["rule_output_on_synthetic"]["verdict"], "rejected")
        self.assertIsNone(r["grade"])

    def test_effect_on_D_sh_only(self):
        ev = plant(effect=0.0, d_pn=0.4)
        r = V.h0_verdict(ev)
        self.assertEqual((r["verdict"], r["deciding_metric"]), ("rejected", "D_sh"), r)

    def test_signed_metric_with_opposite_signs_cannot_decide(self):
        ev = plant(effect=0.0)
        for r in ev.res:
            r.p["H"] = -r.p["H"]                             # opposite handedness: LR undefined (A7)
        V.finish_evidence(ev)
        r = V.h0_verdict(ev)
        self.assertEqual(r["verdict"], "undecided", r)


class A005(unittest.TestCase):
    """Amendment A-005 (written after smoke results): both readings side by side; EXPLORATORY where they differ."""

    def test_scaled_pmed_explains_the_negative_control(self):
        ev = plant(effect=math.log(3.0), neg_pass=False)
        ev.pmed_scaled_explains = True
        r = V.both_readings(V.h0_verdict, ev)
        self.assertEqual((r["readings"]["prereg"]["verdict"], r["readings"]["prereg"]["reason"]), ("undecided", "negative_control_failed"))
        self.assertEqual(r["readings"]["a005"]["verdict"], "rejected")
        self.assertEqual(r["verdict"], "EXPLORATORY")
        self.assertTrue(r["exploratory"])

    def test_unexplained_negative_control_stays_invalid(self):
        ev = plant(effect=math.log(3.0), neg_pass=False)
        ev.pmed_scaled_explains = False
        r = V.both_readings(V.h0_verdict, ev)
        self.assertEqual((r["verdict"], r["reason"], r["exploratory"]), ("undecided", "negative_control_failed", False))
        ev.pmed_scaled_explains = None                                   # the scaled-box run is missing
        self.assertEqual(V.both_readings(V.h1a_verdict, ev)["verdict"], "undecided")

    def test_fourth_floor_member_can_only_make_a_difference_harder(self):
        ev = plant(effect=math.log(1.2))
        for r in ev.res:
            r.pmed_lr = {m: np.full(len(r.t), 0.2) for m in S.PRIMARY_SCALARS}
            r.pmed_D = {"D_sh": np.full(len(r.t), 0.5)}
        out = V.both_readings(V.h0_verdict, ev)
        self.assertEqual(out["readings"]["prereg"]["verdict"], "rejected")
        self.assertEqual(out["readings"]["a005"]["verdict"], "undecided")
        self.assertEqual(out["verdict"], "EXPLORATORY")
        same = plant(effect=math.log(3.0))                               # far above the sensitivity: both reject
        for r in same.res:
            r.pmed_lr = {m: np.full(len(r.t), 0.01) for m in S.PRIMARY_SCALARS}
        self.assertEqual(V.both_readings(V.h0_verdict, same)["verdict"], "rejected")

    def test_topology_after_the_first_untying_is_not_an_effect(self):
        ev = plant(effect=0.0, d_pn=0.05, d_same=0.02)                  # not saturated, SCR 2.5: D_sh decides nothing
        for r in ev.res:
            k = r.t > 5
            r.p["dmin"] = r.p["dmin"].copy()
            r.p["dmin"][:, k] *= 2.0                                    # order one, after the untying only
            r.t_untie = 5.0
        V.finish_evidence(ev)
        out = V.both_readings(V.h0_verdict, ev)
        self.assertEqual((out["readings"]["prereg"]["verdict"], out["readings"]["prereg"]["deciding_metric"]), ("rejected", "dmin"))
        self.assertNotEqual(out["readings"]["a005"]["verdict"], "rejected")
        self.assertEqual(out["verdict"], "EXPLORATORY")

    def test_a007_alone_gives_a_verdict_and_it_is_exploratory(self):
        ev = plant(effect=math.log(3.0), neg_pass=False)
        ev.pmed_scaled_explains = False                  # A-005 as written: D_sh in fm misses 1e-3 (the 0.14 % size)
        ev.pmed_scaled_explains_a007 = True              # A-007: in the knot's own units it matches
        r = V.both_readings(V.h0_verdict, ev)
        self.assertEqual(r["readings"]["prereg"]["reason"], "negative_control_failed")
        self.assertEqual(r["readings"]["a005"]["reason"], "negative_control_failed")
        self.assertEqual(r["readings"]["a007"]["verdict"], "rejected")
        self.assertTrue(r["only_thanks_to_a007"])
        self.assertEqual(r["verdict"], "EXPLORATORY")
        self.assertIn("A-007: rejected", r["reason"])

    def test_a007_unexplained_stays_without_verdict(self):
        ev = plant(effect=math.log(3.0), neg_pass=False)
        ev.pmed_scaled_explains, ev.pmed_scaled_explains_a007 = False, False     # R2: part of it does not scale
        r = V.both_readings(V.h0_verdict, ev)
        self.assertEqual((r["verdict"], r["reason"], r["exploratory"]), ("undecided", "negative_control_failed", False))

    def test_run_id_with_a_dot_in_the_variant(self):
        d = S.parse_run_id("p_med.M0r2000.R1.A1.N144.s0.box4.005514")
        self.assertIsNotNone(d)
        self.assertEqual((d["ic"], d["grid"], d["seed"], d["variant"]), ("p_med", "144", "0", "box4.005514"))
        self.assertEqual(S.parse_run_id("n.M3e.R1.A2.N144.s0")["level"], "M3e")
        self.assertIsNone(S.parse_run_id("n.M0r2000.R1.A1.N144"))

    def test_agreeing_readings_are_not_exploratory(self):
        r = V.both_readings(V.h0_verdict, plant(effect=0.0))
        self.assertEqual((r["verdict"], r["exploratory"]), ("supported", False))


class Mirror(unittest.TestCase):
    def test_signed_and_zero_metrics(self):
        self.assertEqual(V.mirror_residual("as_min", [0.0], [0.0])[0], 0.0)             # ln(0/0) was the bug
        self.assertAlmostEqual(V.mirror_residual("as_min", [-0.5], [-0.5])[0], 0.0)
        self.assertAlmostEqual(V.mirror_residual("H", [-6.6], [6.6])[0], 0.0)           # pseudo-scalar flips
        self.assertAlmostEqual(V.mirror_residual("Wr", [-3.883], [3.883])[0], 0.0)
        self.assertAlmostEqual(V.mirror_residual("H", [-6.6], [-6.6])[0], 2.0)          # not flipped: a real failure
        self.assertAlmostEqual(V.mirror_residual("E", [1.0], [1.002])[0], 0.002 / 1.002)
        ok, _ = V.mirror_check("as_min", [0, 1], V.mirror_residual("as_min", [0.0, -0.2], [0.0, -0.2]))
        self.assertIs(ok, True)
        ok, _ = V.mirror_check("E", [0, 1], [2e-3, 2e-3])
        self.assertIs(ok, False)
        ok, _ = V.mirror_check("as_min", [0, 1], [float("nan"), 0.0])
        self.assertIsNone(ok)                                                             # unknown, never failed

    def test_growth_flag(self):
        t = np.arange(0, 12, 0.05)
        sat = lambda y: y / (1 + y / 1e-2)  # noqa: E731   saturating at 1e-2
        chaos = sat(1e-6 * np.exp(1.0 * t))[None]
        same = sat(1e-7 * np.exp(1.0 * t))                  # starts lower (round-off), grows at the chaos rate
        fast = sat(1e-7 * np.exp(2.0 * t))
        g = V.growth_vs_chaos(t, same, chaos)
        self.assertIs(g["fires"], False, g)                 # the old whole-curve slope called this "faster"
        self.assertIs(V.mirror_check_old("E", t, same, chaos), True)
        self.assertAlmostEqual(g["rate_m"], 1.0, delta=0.1)
        self.assertIs(V.growth_vs_chaos(t, fast, chaos)["fires"], True)
        self.assertIsNone(V.growth_vs_chaos(t, same, None)["fires"])
        flat = np.full(len(t), 1e-7)                        # never grows: not faster (v2)
        self.assertIs(V.growth_vs_chaos(t, flat, chaos)["fires"], False)
        grow_alone = sat(1e-7 * np.exp(1.0 * t))
        self.assertIs(V.growth_vs_chaos(t, grow_alone, np.full((1, len(t)), 1e-6))["fires"], True)   # chaos flat
        late = np.where(t < 4, 1e-7, sat(1e-7 * np.exp(3 * (t - 4))))
        self.assertIs(V.mirror_check("dmin", t, late, chaos, t_untie=4.0)[1], False)   # tracker metric: flat until the untying

    def test_growth_fail_gates_every_reading(self):
        ev = plant(effect=math.log(3.0))
        ev.mirror_growth_fail = ["w999@N256"]
        r = V.both_readings(V.h0_verdict, ev)
        self.assertEqual((r["verdict"], r["reason"], r["exploratory"]), ("undecided", "instrument_check_failed", False))


class Rules(unittest.TestCase):
    def test_richardson_second_order(self):
        f = lambda N: 1.0 + 3.0 / N ** 2  # noqa: E731
        r = V.richardson(GRIDS, [f(N) for N in GRIDS])
        self.assertAlmostEqual(r["p_obs"], 2.0, places=6)
        self.assertAlmostEqual(r["extrap"], 1.0, places=9)
        self.assertTrue(V.converged(r))
        nm = V.richardson(GRIDS, [1.0, 1.2, 1.1])
        self.assertFalse(nm["monotone"])
        self.assertAlmostEqual(nm["gci"], 0.2)
        self.assertFalse(V.converged(nm))
        self.assertFalse(V.converged(V.richardson(GRIDS[:2], [1, 1])))

    def test_events(self):
        t = np.arange(0, 30, 0.05)
        d = {"wmax": np.where(t < 12, 10.0, 0.5), "ncomp": np.where(t < 8, 1, 2), "adet": np.full(len(t), 3),
             "dmin": np.where(t < 7.5, 1.0, 0.05), "Vcav": np.ones(len(t))}
        e = V.events_from_series(t, d, sigma0=0.1, horizon=20)
        self.assertAlmostEqual(e["t_untie"], 8.0, places=6)
        self.assertAlmostEqual(e["t_rec"], 7.5, places=6)
        self.assertAlmostEqual(e["t_core"], 12.0, places=6)
        self.assertEqual((e["first"], e["censored"]), ("t_untie", False))
        flicker = dict(d, ncomp=np.where((t > 8) & (t < 8.1), 2, 1), dmin=np.ones(len(t)), wmax=np.ones(len(t)))
        e = V.events_from_series(t, flicker, 0.1, 20)
        self.assertIsNone(e["t_untie"])                      # 2 samples only: not 3 consecutive
        self.assertTrue(e["censored"])
        missing = dict(flicker, adet=np.where(t > 8, math.nan, 3), ncomp=np.ones(len(t)))
        self.assertIsNone(V.events_from_series(t, missing, 0.1, 20)["t_untie"])
        near = dict(flicker, dmin=np.where(t < 5, 1.0, 0.05))
        self.assertEqual(V.events_from_series(t, near, 0.1, 20)["near_miss"], float(t[t >= 5][0]))

    def test_lifetime_classes(self):
        self.assertEqual(V.lifetime_class(5, False, 20), "short")
        self.assertEqual(V.lifetime_class(30, False, 60), "intermediate")
        self.assertEqual(V.lifetime_class(60, False, 60), "long")
        self.assertEqual(V.lifetime_class(60, True, 60), "long")
        self.assertEqual(V.lifetime_class(200, True, 200, stable_drift=True), "stable")
        self.assertEqual(V.lifetime_class(20, True, 20), "intermediate")

    def test_causes(self):
        t = np.arange(0, 10, 0.05)
        ev = {"t_life": 6.0, "censored": False, "first": "t_untie"}
        rec = {"dmin": np.where(t < 4, 1.0, 0.1), "Gc": np.ones(len(t)), "eps": np.exp(-(t - 5.5) ** 2),
               "sigma_core": np.ones(len(t)) * 0.1, "wmax": np.ones(len(t))}
        self.assertEqual(V.assign_cause(t, rec, ev, 0.1, "M0r2000", "R1")[0], "reconnect")
        diff = {"dmin": np.ones(len(t)), "Gc": np.ones(len(t)), "eps": np.ones(len(t)),
                "sigma_core": np.sqrt(0.01 + 0.01 * t), "wmax": 1 / (1 + t)}
        self.assertEqual(V.assign_cause(t, diff, ev, 0.1, "M0r2000", "R1")[0], "diffuse")
        both = dict(diff, axial_flux=np.where(t < 3, 1.0, 0.1))
        c, hits = V.assign_cause(t, both, ev, 0.1, "M0r2000", "R2")
        self.assertEqual((c, hits), ("unclassified", ["diffuse", "axial_breakdown"]))   # A23: two signatures
        cav = V.assign_cause(t, {}, dict(ev, first="t_cav"), 0.1, "M2", "R1")
        self.assertEqual(cav[0], "decavitate")

    def test_h1b(self):
        st = ("M0r2000", "R1", "A1")
        mk = lambda cls, cause="reconnect": [(cls, cause), (cls, cause)]  # noqa: E731
        sup = V.h1b_verdict(st, {"uuu": mk("short"), "ddd": mk("short"), "fig8": mk("intermediate")}, ["long", "long"], controls=CONTROLS)
        self.assertEqual(sup["verdict"], "supported", sup)
        rej = V.h1b_verdict(st, {"uuu": mk("long"), "ddd": mk("short"), "fig8": mk("long"), "x": mk("long")}, ["long", "long"], controls=CONTROLS)
        self.assertEqual(rej["verdict"], "rejected")
        pshort = V.h1b_verdict(st, {"uuu": mk("short"), "ddd": mk("short"), "fig8": mk("short")}, ["short", "long"], controls=CONTROLS)
        self.assertEqual(pshort["verdict"], "rejected")
        nocause = V.h1b_verdict(st, {"uuu": mk("short", "unclassified"), "ddd": mk("short", "unclassified"), "fig8": mk("short")}, ["long", "long"], controls=CONTROLS)
        self.assertEqual(nocause["verdict"], "rejected")       # fewer than half with a single cause
        flip = V.h1b_verdict(st, {"uuu": [("short", "reconnect"), ("intermediate", "reconnect")], "ddd": mk("short"), "fig8": mk("long")},
                             ["long", "long"], controls=CONTROLS)
        self.assertEqual(flip["verdict"], "undecided")          # A18: uuu's class differs, not counted
        self.assertAlmostEqual(V.p_order_tau({"p": 50, "n": 20, "uuu": 21, "ddd": 3}), 1.0)

    def _life(self, lp, ln_, horizon=60.0):
        ev = plant(effect=0.0)
        ev.horizon = horizon
        for r in ev.res:
            r.life_p, r.life_n = list(lp), list(ln_)
        return ev

    def test_h1c(self):
        rng = np.random.default_rng(3)
        p_long = [(60.0, True)] * 8
        n_short = [(float(x), False) for x in rng.uniform(4, 8, 8)]
        r = V.h1c_verdict(self._life(p_long, n_short))
        self.assertEqual(r["verdict"], "supported", r)
        same = [(float(x), False) for x in rng.uniform(29, 31, 8)]
        same2 = [(float(x), False) for x in rng.uniform(29, 31, 8)]
        self.assertEqual(V.h1c_verdict(self._life(same, same2))["verdict"], "rejected")
        r = V.h1c_verdict(self._life(n_short, p_long))
        self.assertEqual(r["verdict"], "rejected")             # neutron outlives proton
        r = V.h1c_verdict(self._life(p_long, p_long))
        self.assertEqual((r["verdict"], r["reason"], r["detail"]), ("undecided", "censored", "neither lost identity within T"))

    def test_overall(self):
        row = lambda s, v, reason=None, syn=False: {"stratum": s, "verdict": v, "reason": reason, "synthetic": syn}  # noqa: E731
        self.assertEqual(V.overall([row("a", "supported"), row("b", "undecided", "inside_floor")])["verdict"], "supported")
        self.assertEqual(V.overall([row("a", "supported"), row("b", "rejected")])["verdict"], "depends on the reading")
        self.assertEqual(V.overall([row("a", "supported"), row("b", "rejected", syn=True)])["verdict"], "supported")
        self.assertEqual(V.overall([row("a", S.SYNTHETIC_VERDICT, syn=True)])["verdict"], S.SYNTHETIC_VERDICT)
        self.assertEqual(V.overall([row("a", "undecided", "controls_incomplete")])["verdict"], "undecided")

    def test_distances_and_stats(self):
        self.assertTrue(math.isnan(V.js_distance([0, 0], [0, 1])))
        self.assertTrue(math.isnan(V.rel_l2([0, 0], [0, 0])))
        self.assertTrue(math.isnan(V.hedges_g([1, 1], [1, 1])))
        self.assertAlmostEqual(V.js_distance([1, 0], [0, 1]), 1.0)
        self.assertEqual(V.js_distance([1, 2, 3], [2, 4, 6]), 0.0)
        self.assertAlmostEqual(V.rel_l2([3, 4], [0, 0]), 1.0)
        self.assertAlmostEqual(V.d_spec([1, 1, 1, 1], [np.e, np.e, 5, 5]), 1.0)
        g = V.hedges_g(np.arange(10.0) + 5, np.arange(10.0))
        self.assertGreater(g, 1.5)
        a = V.attribution(1.0, {"X_b": (0.7, 0.6), "X_tw": (0.3, 0.3), "X_M": (0, 0)}, floor=0.1)
        self.assertEqual(a["largest"], "X_b")
        self.assertTrue(a["additive"])

    def test_prereg_is_the_frozen_one(self):
        self.assertTrue(S.prereg_ok(), "PREREG.md does not match its frozen sha256")


if __name__ == "__main__":
    unittest.main(verbosity=2)
