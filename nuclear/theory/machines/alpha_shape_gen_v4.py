"""Frozen v4 start (rule alpha-shape-gen-search-rule-v4.md): v3's warm ladder plus a double-precision polish.

Mirrors nuclear/anytime/fastsearch_run.py run_start(mode="warm") and reuses its search, engine table and
evaluate. The only added step: when v2's acceptance holds but the exact double gradient exceeds the
certificate, continue BFGS at the same order with the CPU adjoint, then re-test acceptance.
"""

import time

import numpy as np
from scipy.linalg import helmert

import fastsearch as fs
import fastsearch_run as fr
from alpha_shape_gen import evaluate
from alpha_shape_gen_v2 import family, start_points

CERTIFICATE = 0.05


def certificate(points, orders):
    _, slope, _ = fs.value_and_gradient(points, orders)
    return float(np.max(np.abs(helmert(len(points)) @ (slope - slope.mean(axis=0)))))


def agrees(a, b):
    return abs(a["E_LOCV4"] - b["E_LOCV4"]) < 0.1 and abs(a["rE"] - b["rE"]) < 0.001


def run_start(count, restart, engine, write):
    points = start_points(count, restart)
    write(count=count, restart=restart, family=family(restart), initial_points=points.tolist())
    schedule = [(n,) * 3 for n in fr.LADDER]
    inverse = previous = None
    previous_success = False
    for index, orders in enumerate(schedule):
        meta = dict(count=count, restart=restart, grid=orders[0], orders=orders)
        started = time.monotonic()
        try:
            chosen = fr.engine_for(engine, count, orders)
            points, fit, out_inverse = fr.search(points, orders, 100, inverse, chosen)
            if chosen == "gpu" and not fit["success"]:          # v3: one restart from where FP32 noise stalled
                points, fit, out_inverse = fr.search(points, orders, 100, None, chosen)
            inverse = out_inverse
            current = evaluate(points, orders[0])
        except (ArithmeticError, np.linalg.LinAlgError) as error:
            write(**meta, failure=str(error))
            return None
        write(**meta, fit=fit, points=points.tolist(), evaluation=current, level_s=time.monotonic() - started)
        polished = False
        while previous is not None and fit["success"] and previous_success and agrees(previous, current):
            finer_order = schedule[index + 1][0]
            started = time.monotonic()
            finer = evaluate(points, finer_order)
            if not agrees(finer, current):
                break
            proof = certificate(points, orders)
            if proof <= CERTIFICATE:
                write(**meta, checked_grid=finer_order, accepted=finer, double_max_gradient=proof,
                      check_s=time.monotonic() - started, polished=polished)
                return dict(finer, grid=finer_order, points=points.tolist(), double_max_gradient=proof)
            if polished:
                write(**meta, certificate_failed=proof)
                break
            # v4 double polish: same order, CPU adjoint in double, carried inverse Hessian.
            write(**meta, certificate_failed=proof, polishing=True)
            started = time.monotonic()
            try:
                points, fit, out_inverse = fr.search(points, orders, 100, inverse, "cpu")
                inverse = out_inverse
                current = evaluate(points, orders[0])
            except (ArithmeticError, np.linalg.LinAlgError) as error:
                write(**meta, failure=str(error))
                return None
            polished = True
            write(**meta, fit=dict(fit, polish=True), points=points.tolist(), evaluation=current,
                  level_s=time.monotonic() - started)
        previous, previous_success = current, fit["success"]
    return None
