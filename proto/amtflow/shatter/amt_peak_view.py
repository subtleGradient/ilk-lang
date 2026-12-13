"""Build the standalone seed-41 comparison from the pinned recording."""
import base64
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

import amt_peak_space as audit
import amt_record


def snapshot(a):
    power = np.sum(a*a, axis=0)
    level = power/power.mean()
    # Canvas rows are y; preserve x to the right and y down.
    plane = level[:, :, audit.SITE[2]].T
    if not np.all((plane >= 0) & (plane <= 8)):
        raise ValueError("slice outside shared display scale")
    pixels = np.rint(plane*255/8).astype(np.uint8)
    return level[audit.SITE], base64.b64encode(pixels.tobytes()).decode()


def build(source, output):
    with source.open("rb") as file:
        if hashlib.file_digest(file, "sha256").hexdigest() != audit.SHA:
            raise ValueError("wrong recording")
    frames, (dt, dx) = amt_record.read(source, skew_only=True)
    if frames.shape != (61, 6, 48, 48, 48) or (dt, dx) != (.8, 1.):
        raise ValueError("unexpected sampling")
    advance, _ = audit.operator(audit.lift(frames[0]), 0)
    data = []
    for j, recorded in enumerate(frames):
        limit = audit.sample(advance(j*dt))
        a, b = audit.patch(recorded, 2), audit.patch(limit, 2)
        cosine = np.sum(a*b)/(np.linalg.norm(a)*np.linalg.norm(b))
        views = [snapshot(recorded), snapshot(limit)]
        data.append(dict(ct=j*dt, cosine=cosine, views=views))
    if data[0]["views"][0][1] != data[0]["views"][1][1]:
        raise AssertionError("initial images differ")
    peak = max(data, key=lambda d: d["views"][0][0])
    np.testing.assert_allclose([peak["ct"], *(v[0] for v in peak["views"]), peak["cosine"]],
                               [33.6, 7.127070, 3.152275, .82069031], rtol=0, atol=5e-7)
    template = Path(__file__).with_suffix(".html").read_text()
    with output.open("x") as file:
        file.write(template.replace("__FRAMES__", json.dumps(data, allow_nan=False)))


if __name__ == "__main__":
    build(*map(Path, sys.argv[1:]))
