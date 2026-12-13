"""Verify whole-run equivalence on one host; no physics admission.

Use a fresh directory. Retain the three native and three reference archives
for independent inspection. Timings include recorder compression and file
close, not fsync, CLI printing, comparison or rendering.
"""
import argparse
from dataclasses import replace
import json
from pathlib import Path
import resource
from statistics import median
import subprocess
import sys
from time import perf_counter

import numpy as np

import front3
import front3_compare
import front3_view


FIXTURE = front3.Setup(offset=8., stride=2)
SIDES = ("both", "left", "right")


def path(root, backend, side):
    return root / f"{backend}-{side}.npz"


def run(root, backend):
    start = perf_counter()
    _, identity = front3.spatial(backend)
    print(backend, "prepare_s", perf_counter()-start, identity, flush=True)
    times = []
    for side in SIDES:
        s = replace(FIXTURE, sides=side)
        start = perf_counter()
        for _ in front3.frames(s, backend):
            pass
        evolved = perf_counter()
        front3.record(s, path(root, backend, side), backend)
        end = perf_counter()
        times.append((evolved-start, end-evolved))
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(backend, "evolve_s,record_s", times, "medians", list(map(median, zip(*times))),
          "peak_MiB", rss/(2**20 if sys.platform == "darwin" else 1024), flush=True)


def verify(root, side):
    s = replace(FIXTURE, sides=side, stride=1)
    archives = []
    displays = []
    for backend in front3.BACKENDS:
        file = path(root, backend, side)
        with np.load(file, allow_pickle=False) as data:
            np.testing.assert_array_equal(data["steps"], np.arange(0, 81, 2))
            archives.append(data["velocity"])
        displays.append(front3_view.render(file).split("<script>")[-1])
    if displays[0] != displays[1]:
        raise AssertionError("viewer payload differs")
    streams = [front3.frames(s, backend) for backend in front3.BACKENDS]
    for step, a, b in zip(range(81), *streams, strict=True):
        if step != a[0] or step != b[0]:
            raise AssertionError("unexpected step")
        for i in (1, 2):
            if not np.isfinite(a[i]).all() or not np.array_equal(a[i], b[i]):
                raise AssertionError((side, step, i))
        if step % 2 == 0:
            for velocities in archives:
                np.testing.assert_array_equal(a[2], velocities[step//2])
    print(side, "81 states and 41 replay frames exact")


def failure(root, backend):
    # The imposed rate overflows after the first valid driven step.
    s = front3.Setup(n=9, drive_steps=16, steps=20, dt=.125, amplitude=1.5e308)
    file = root / f"overflow-{backend}.npz"
    try:
        front3.record(s, file, backend)
    except front3.InvalidStep as error:
        print(backend, error)
    else:
        raise AssertionError("overflow accepted")
    with np.load(str(file)+".failed.npz", allow_pickle=False) as data:
        meta = json.loads(data["metadata"].item())
        if (file.exists() or meta["failed_step"] != 3 or meta["last_step"] != 2
                or "velocity at [0, 4, 4]" not in meta["error"]):
            raise AssertionError(meta)
        _, u, v = next(row for row in front3.frames(replace(s, stride=1)) if row[0] == 2)
        np.testing.assert_array_equal(data["displacement"], u)
        np.testing.assert_array_equal(data["velocity"], v)


def check_archives(root):
    for side in SIDES:
        verify(root, side)
    for backend in front3.BACKENDS:
        failure(root, backend)
        files = [path(root, backend, side) for side in SIDES]
        rows = list(front3_compare.compare(*files))
        print(backend, "max velocity residual", max(r["velocity"]["max_abs"] for r in rows))
    with np.load(files[0], allow_pickle=False) as data:
        values = dict(data)
    meta = json.loads(values["metadata"].item())
    digest = meta["build"]["library_sha256"]
    meta["build"]["library_sha256"] = ("0" if digest[0] != "0" else "1")+digest[1:]
    altered = root / "altered.npz"
    np.savez(altered, **{**values, "metadata": json.dumps(meta)})
    for wrong in (path(root, "numpy", "both"), altered):
        try:
            next(front3_compare.compare(wrong, *files[1:]))
        except ValueError as error:
            print("rejected", wrong, error)
        else:
            raise AssertionError("mixed provenance accepted")
    altered.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--worker", choices=front3.BACKENDS)
    args = parser.parse_args()
    if args.worker:
        run(args.directory, args.worker)
    else:
        args.directory.mkdir()
        for backend in front3.BACKENDS:
            subprocess.run([sys.executable, __file__, args.directory, "--worker", backend], check=True)
        check_archives(args.directory)
        print("PASS: complete replay parity")
