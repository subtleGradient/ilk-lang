"""Frozen seed-41 random02 comparison. Run only after slip_floor controls."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

import amt_record


ALPHA = 1 / 137.036
SHAPE = (61, 6, 48, 48, 48)
SPACING = (.8, 1.)
STRIDE = 16
HASHES = {
    "iid": "76b256ea417395e72318ed0b407ad4ec9c154803086896f8243297e855ee7508",
    "smooth": "6d950387a80e9948b6c9c9e226b479d25a88621d1030d757f05469bae3bf6837",
    "transverse": "7b0c3075c2b6f98e5f4c080ef0661fd6223696c684a8367ac79c4684f256dc11",
}
# Refined rows of report/cm-front3/random.jsonl. Consult only after reduction.
PUBLISHED = {
    "iid": (672, (30, 40, 30), 7.464967512647255),
    "smooth": (64, (16, 46, 39), 8.149082221344612),
    "transverse": (672, (42, 20, 37), 7.127069817463358),
}


def verified(path, expected):
    with path.open("rb") as file:
        digest = hashlib.file_digest(file, "sha256").hexdigest()
    if digest != expected:
        raise ValueError(f"{path}: unexpected SHA-256 {digest}")
    saved, spacing = amt_record.read(path, skew_only=True)
    if saved.shape != SHAPE or spacing != SPACING:
        raise ValueError(f"{path}: unexpected {saved.shape=} {spacing=}")
    return saved


def peaks(saved, slip_floor):
    best = {}
    unattained = 0
    for i, sample in enumerate(saved):
        skew = np.asarray(sample)
        step = i * STRIDE
        if not np.isfinite(skew).all():
            raise ValueError(f"{step=}: nonfinite skew at {np.argwhere(~np.isfinite(skew))[0]}")
        floor, attained = slip_floor(skew, ALPHA)
        squares = skew * skew
        conditional = squares[:3].sum(axis=0) / ALPHA**3
        if (floor.shape != conditional.shape or attained.shape != conditional.shape
                or attained.dtype != np.bool_):
            raise ValueError(f"{step=}: invalid slip_floor output")
        invalid = (~np.isfinite(floor) | (floor < 0) | (~attained & (floor != 0))
                   | (floor > conditional * (1 + 32 * np.finfo(float).eps)))
        if invalid.any():
            site = tuple(np.argwhere(invalid)[0])
            raise ValueError(f"{step=} {site=}: {floor[site]=} {conditional[site]=} {attained[site]=}")
        unattained += int(np.count_nonzero(~attained))
        power = squares.sum(axis=0)
        if power.mean() == 0:
            raise ValueError(f"{step=}: undefined brightness")
        fields = dict(floor=floor, conditional=conditional, brightness=power/power.mean())
        for name, field in fields.items():
            site = np.unravel_index(field.argmax(), field.shape)
            if name not in best or field[site] > best[name][name]:
                best[name] = dict(step=step, ct=i*SPACING[0], site=tuple(map(int, site)),
                                  attained=bool(attained[site]),
                                  **{key: float(value[site]) for key, value in fields.items()})
    return best, unattained


def compare(case, saved, slip_floor):
    best, unattained = peaks(saved, slip_floor)
    bright = best["brightness"]
    matches = (bright["step"], bright["site"], bright["brightness"]) == PUBLISHED[case]
    locations = {key: (row["step"], row["site"]) for key, row in best.items()}
    same = {f"{a}_{b}": locations[a] == locations[b] for a, b in
            (("floor", "conditional"), ("floor", "brightness"), ("conditional", "brightness"))}
    return dict(case=case, seed=41, sha256=HASHES[case], alpha=ALPHA, peaks=best,
                unattained_count=unattained, published_match=matches, same_event=same,
                maxima_gap=best["conditional"]["conditional"] - best["floor"]["floor"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("random02", type=Path)
    args = parser.parse_args()
    from amt_reserve import slip_floor

    with np.errstate(all="raise"):
        for case, digest in HASHES.items():
            path = args.random02 / f"41-{case}.amt"
            saved = verified(path, digest)
            result = compare(case, saved, slip_floor)
            print(json.dumps(result, allow_nan=False), flush=True)
            if not result["published_match"]:
                raise ValueError(f"{path}: brightness differs from {PUBLISHED[case]}")


if __name__ == "__main__":
    main()
