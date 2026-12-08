"""Check fixed M05 geometries against replay, then query fresh held-out configurations."""
import json
import platform
import socket
from time import perf_counter

import amt_radius as solver
import numpy as np

HELD_OUT = ("20Ne", "40Ca")
REPLAY = solver.ROOT / "nuclear/theory/results/m05-final-audit-work/replay-cake"


def timed(fn, *args):
    start = perf_counter()
    result = fn(*args)
    return result, perf_counter() - start


def main():
    replay = json.loads((REPLAY / "m05final-replay.json").read_text())
    start = perf_counter()
    first = solver.preview(solver.configuration("16O", 1.03))
    first_query = perf_counter() - start
    def reference_query(core, factor):
        cfg = solver.m05core.config(core, factor)
        return solver.reference(cfg, solver.grid(core))

    first_ref, ref_first_s = timed(reference_query, "16O", 1.03)
    m05 = solver.module()
    rows = []
    ordered = [k for k in solver.m05core.CORES if k not in HELD_OUT] + list(HELD_OUT)
    for core in ordered:
        na, idx, scale = solver.m05core.CORES[core]
        label = m05.candidate_architectures(na)[idx][0]
        quad = solver.grid(core)
        for factor in ((1., .97, 1.03) if core in HELD_OUT else (1.,)):
            cfg, prep = timed(solver.configuration, core, factor)
            quick, p = timed(solver.preview, cfg)
            projected, q = timed(solver.radius_only, cfg, *quad)
            full_cfg = solver.m05core.config(core, factor)
            actual, r = timed(solver.reference, full_cfg, quad)
            assert abs(projected - actual) < 1e-8, (core, factor, projected, actual)
            if factor == 1:
                np.testing.assert_allclose(cfg[0], replay["winners"][str(na)], atol=1e-12)
                match, = (row for row in replay["board"] if row["na"] == na
                          and row["arch"] == label and row["sc"] == scale
                          and row["diag"] and row["n_rot"] == len(quad[0]))
                assert abs(actual - solver.charge_radius(cfg, match["r2"])) < 1e-8
                line, = (line for line in (REPLAY / "m05final-run.txt").read_text().splitlines()
                         if line.strip().startswith(core + " ") and label in line)
                printed_model = float(line.split("|")[-1].split("/")[0])
                assert round(actual, 3) == printed_model
            rows.append(dict(core=core, factor=factor, scale_fm=scale * factor, arch=label,
                             rotations=len(quad[0]), preview_fm=quick, projected_fm=projected,
                             reference_fm=actual, prep_s=prep, preview_s=p, projected_s=q,
                             reference_s=r))
    # An unfitted batch of fresh scales. Rebuild every config in each method.
    queries = [(core, k) for core in HELD_OUT for k in (.96, .98, 1.02, 1.04)]
    def batch(method):
        out = []
        for core, factor in queries:
            if method == "reference":
                out.append(reference_query(core, factor))
            else:
                cfg = solver.configuration(core, factor)
                value = (solver.preview(cfg) if method == "preview" else
                         solver.radius_only(cfg, *solver.grid(core)))
                out.append(value)
        return out

    batches = {method: timed(batch, method) for method in ("preview", "projected", "reference")}
    np.testing.assert_allclose(batches["projected"][0], batches["reference"][0], atol=1e-8, rtol=0)
    print(json.dumps(dict(host=socket.gethostname(), platform=platform.platform(),
                          numpy=np.__version__, python=platform.python_version(), pin=replay["env"]["pin"],
                          first_preview_fm=first, first_query_s=first_query,
                          first_ref_fm=first_ref, first_reference_s=ref_first_s,
                          batch_queries=queries, batch_values_fm_and_seconds=batches, held_out=HELD_OUT,
                          rows=rows), indent=2))


if __name__ == "__main__":
    main()
