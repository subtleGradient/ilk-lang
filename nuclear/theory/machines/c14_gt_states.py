#!/usr/bin/env python3
"""Export exactly the two A=14 ground states from pinned M04 main()."""
import json
from pathlib import Path
import socket
from textwrap import dedent
import time

import numpy as np

from gt_matrix_locv import F_M04, PIN, ROOT, SHA_M04, ff, peak_rss_mib
from trinucleon_ff_locv import complex_data, export_config, export_hw


def main():
    start = time.monotonic()
    path = Path(ROOT) / "repos/asymmetric-tensor/Nuclear Geometry" / F_M04
    m04 = ff.load(path, "m04", SHA_M04)
    lines = path.read_text().splitlines(keepends=True)
    scope = vars(m04).copy()
    # The source hash pins these line references. Skip the unrelated spectra.
    for first, last in ((1713, 1725), (1764, 1766), (1913, 1913),
                        (2019, 2031), (2149, 2159), (2211, 2211),
                        (2226, 2232), (2250, 2288), (2291, 2338)):
        code = "\n" * (first - 1) + dedent("".join(lines[first - 1:last]))
        exec(compile(code, str(path), "exec"), scope)
    states = {}
    for name, mats, configs, z, expected in (
        ("14C", "m14c", "cfgs14c", 6, -99.006),
        ("14N", "m14_c3", "cfgs14_c3", 7, -100.891),
    ):
        energy, _, _, _, hw = export_hw(m04.solve_hw_spectrum, scope[mats], z, 14-z)
        norm_matrix = scope[mats][0]
        coef = hw["c_st"]
        norm = coef.conj() @ ((norm_matrix + norm_matrix.conj().T) / 2) @ coef
        np.testing.assert_allclose(norm, 1, atol=1e-7, rtol=0)
        np.testing.assert_allclose(energy, expected, atol=0.00051, rtol=0)
        states[name] = {"energy_MeV": energy, "c": complex_data(coef),
                        "N": complex_data(norm_matrix), "source_norm": float(norm.real),
                        "active": hw["act"].tolist(), "natural_norm": hw["ev"].tolist(),
                        "kept": hw["kp"].tolist(),
                        "configs": [export_config(cfg) for cfg in scope[configs]]}
    result = {"pin": PIN, "source_sha256": SHA_M04, "states": states,
              "host": socket.gethostname(), "wall_s": time.monotonic()-start,
              "peak_rss_MiB": peak_rss_mib()}
    dest = Path(ROOT) / "nuclear/theory/results/c14-gt-states.json"
    dest.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
