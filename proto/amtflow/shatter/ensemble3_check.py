"""Development ledger and launch-only checks. Run with ilk-python, without -O."""
from collections import Counter
from contextlib import nullcontext
from dataclasses import replace
from hashlib import sha256
import argparse
import json
import platform
import sys

import numpy as np

from ensemble3 import LEDGER, Recipe, defect, launch, modes, rest


def check_field(r, v):
    """Recover physical coefficients independently, including the half-cell shift."""
    phi = modes(r)
    m = np.array(list(phi))
    f = np.fft.fftn(v, axes=(0, 1, 2), norm="forward")
    actual = f[tuple(m.T)] * np.exp(-1j*np.pi*m.sum(axis=1)/r.n)[:, None]
    f[tuple(m.T)] = 0
    expected = 1j*m*np.array(list(phi.values()))[:, None]
    error = max(np.max(np.abs(actual - expected)), np.max(np.abs(f)))
    assert error < 1e-13*r.rms
    assert np.max(np.abs(np.cross(m, actual))) < 1e-12*r.rms
    if r.family == "collision":
        # Only the axial carrier survives transverse averaging along its axis.
        axis = np.max(np.abs(actual), axis=0).argmax()
        axial = np.all(m[:, np.arange(3) != axis] == 0, axis=1)
        assert axial.sum() == 2 and np.all(np.abs(m[axial]).sum(axis=1) == 1)
        mean = v[..., axis].mean(axis=tuple(i for i in range(3) if i != axis))
        assert mean.min() < -.5*r.rms and mean.max() > .5*r.rms
        assert np.linalg.matrix_rank(m[~axial]) == 3
    return float(error)


def check(write):
    rows, errors = [], []

    def attempt(r, *, state=None, policy=None, status="ready", reason=None):
        if state is None:
            state = rest(r.n)
        if policy is None:
            policy = r.control != "no-break"
        row, v = launch(r, state, break_enabled=policy)
        rows.append(row)
        if write:
            print(json.dumps(row, allow_nan=False, sort_keys=True), file=write, flush=True)
        assert (row["status"], row.get("reason")) == (status, reason), row
        assert (v is not None) == (status == "ready")
        if v is not None:
            assert defect(state, r.n) is None
            b = row["proposed"]
            np.testing.assert_allclose(b["work"], r.length**3 * r.rms**2 / 2, rtol=1e-12)
            for name, power in (("impulse", 3), ("angular_impulse", 4)):
                assert max(map(abs, b[name])) <= 1e-12*r.length**power*r.rms
        return row, v

    purpose, seeds = LEDGER[0]
    assert purpose == "development" and seeds == tuple(range(8))
    seen = set()
    for family in ("potential", "collision"):
        for seed in seeds:
            r = Recipe(family, .1, .05, seed, 48)
            base, v = attempt(r)
            fine = replace(r, n=64)
            other, w = attempt(fine)
            assert base["modes"] == other["modes"] and base["modes"] not in seen
            seen.add(base["modes"])
            errors.extend((check_field(r, v), check_field(fine, w)))
            if seed:
                continue
            repeat, same = attempt(r)
            assert repeat == base and same.tobytes() == v.tobytes()
            assert not attempt(replace(r, control="no-drive"))[1].any()
            np.testing.assert_allclose(attempt(replace(r, control="weak"))[1], v/10, atol=1e-15)
            mirror = attempt(replace(r, control="mirror"))[1]
            np.testing.assert_allclose(mirror, v[::-1]*[-1, 1, 1], atol=1e-15)
            tied, same = attempt(replace(r, control="no-break"))
            assert not tied["break_enabled"] and np.array_equal(same, v)
            large, same = attempt(replace(r, scale=1.))
            assert large["modes"] != base["modes"] and np.array_equal(same, v)
            fast, _ = attempt(replace(r, amplitude=1.2), status="rejected", reason="speed")
            assert fast["proposed"]["peak"] >= 1 and fast["proposed"]["rms"] > 1
            attempt(replace(r, n=18), status="unresolved", reason="Nyquist")
            attempt(replace(r, n=24), status="unresolved", reason="intersample speed")

    r = Recipe("potential", .1, .05, 0, 48)
    for change in (dict(purpose="confirmation"), dict(seed=8), dict(purpose="holdout")):
        attempt(replace(r, **change), status="rejected", reason="seed custody")
    attempt(replace(r, control="no-break"), policy=True, status="rejected", reason="break policy")
    for name in rest(r.n):
        state = rest(r.n)
        a = state[name] = state[name].copy()
        a.flat[1] = not a.flat[1]
        row, _ = attempt(r, state=state, status="rejected", reason="not intact rest")
        assert row["defect"]["channel"] == name
    state = rest(r.n)
    del state["memory"]
    attempt(r, state=state, status="rejected", reason="not intact rest")
    state = rest(r.n)
    state["velocity"] = state["velocity"].copy()
    state["velocity"].flat[1] = np.nan
    attempt(r, state=state, status="unresolved", reason="nonfinite rest")
    # Hash ordered recipes, outcomes and physical modes, excluding FFT roundoff.
    manifest = [{k: v for k, v in row.items() if k != "proposed"} for row in rows]
    digest = sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()
    print(platform.node(), platform.machine(), sys.version.split()[0], np.__version__)
    print(len(rows), "attempts", Counter(row["status"] for row in rows))
    print("maximum coefficient error", max(errors))
    print("manifest sha256", digest)
    return digest


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("checks require assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", help="new T0 JSONL file")
    parser.add_argument("--expect", help="require this other host's manifest SHA256")
    args = parser.parse_args()
    with open(args.ledger, "x") if args.ledger else nullcontext() as output:
        digest = check(output)
    if args.expect and digest != args.expect:
        raise SystemExit("physical recipe/decision parity failed")
