"""Build an offline comparison from three recorded histories, not a rerun."""
import argparse
import base64
import json
from pathlib import Path

import numpy as np

import amt_record
from amt_random import CASES, DCT, DX, N, STEPS, STRIDE, correlation, initial


def extract(directory, case):
    frames, spacing = amt_record.read(directory/f"41-{case}.amt", skew_only=True)
    if frames.shape != (1+STEPS//STRIDE, 6, N, N, N) or spacing != (STRIDE*DCT, DX):
        raise ValueError("expected the seed 41 pilot grid")
    np.testing.assert_allclose(frames[0], initial(41, case), atol=1e-20, rtol=0)
    values = np.stack([np.sum(a*a, axis=0) for a in frames])
    values /= values.mean(axis=(1, 2, 3), keepdims=True)
    t, x, y, z = map(int, np.unravel_index(values.argmax(), values.shape))
    info = dict(peak=[t, x, y, z], maxima=values.max(axis=(1, 2, 3)).tolist(),
                site=values[:, x, y, z].tolist(),
                overlap=[correlation(a, frames[0]) for a in frames])
    views = np.stack((values[..., z], values[..., N//2], values.max(axis=3)))
    return info, views.transpose(0, 1, 3, 2)[:, :, ::-1, :]


def render(directory, substeps):
    info, arrays = zip(*(extract(directory, case) for case in CASES))
    values = np.stack(arrays)
    scale = int(np.ceil(values.max()))
    # One fixed linear display scale for every time, view and preparation.
    pixels = np.rint(values*255/scale).astype(np.uint8)
    data = dict(info=info, scale=scale, size=N, stride=STRIDE*substeps,
                pixels=base64.b64encode(pixels.tobytes()).decode("ascii"))
    page = Path(__file__).with_suffix(".html").read_text()
    if substeps != 1:
        page = page.replace("120 steps", f"{STEPS*substeps} steps")
    return page.replace("@DATA@", json.dumps(data, allow_nan=False, separators=(",", ":")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--substeps", type=int, choices=(1, 8), default=1,
                        help="integrator substeps per pilot step, from the run recipe")
    args = parser.parse_args()
    page = render(args.directory, args.substeps)
    with args.output.open("x", encoding="utf-8") as f:
        f.write(page)
