"""Uniform-grid tensor recording v1. See report/cm-front3/TENSOR.md.

One fixed Cartesian frame. Times and coordinates start at zero, spacings
in metres (time axis is ct). Payload [time, tensor coordinate, x, y, z]
uses amt_sample's ten coordinates, or the last six alone for AMTSKEW1.
No per-sample or per-frame headers. The reader requires an explicit
opt-in for skew-only data so an incomplete tensor cannot stand in for U.
"""
import math
from pathlib import Path
import struct

import numpy as np

if __package__:
    from . import amt_sample
else:
    import amt_sample


MAGIC = b"AMTGRID1"
SKEW = b"AMTSKEW1"  # A01,A02,A03,A23,A31,A12 only, no symmetric completion
HEADER = struct.Struct("<8s4I2d")
F64 = np.dtype("<f8")


def _validate(shape, dct, dx):
    if len(shape) != 4 or any(type(n) is not int or not 0 < n < 2**32 for n in shape):
        raise ValueError("need positive uint32 sample counts nt,nx,ny,nz")
    if not all(math.isfinite(x) and x > 0 for x in (dct, dx)):
        raise ValueError("need positive finite ct and grid spacings")


def write(path, frames, *, shape, dct, dx, skew_only=False):
    """Stream one tensor grid at a time. A stopped run is not a full recording."""
    _validate(shape, dct, dx)
    nt, nx, ny, nz = shape
    channels = 6 if skew_only else 10
    with Path(path).open("xb") as file:
        file.write(HEADER.pack(b"PENDING", *shape, dct, dx))
        for step, frame in zip(range(nt), frames, strict=True):
            if frame.shape != (channels, nx, ny, nz):
                raise ValueError(f"wrong tensor grid at sample {step}")
            if skew_only:
                if frame.dtype != np.float64 or not np.isfinite(frame).all():
                    raise ValueError(f"invalid skew sample {step}")
            else:
                amt_sample.validate(frame)
            np.asarray(frame, dtype=F64, order="C").tofile(file)
        file.seek(0)
        file.write(SKEW if skew_only else MAGIC)


def read(path, *, skew_only=False):
    """Read-only file-backed samples and (dct,dx); slice before deriving fields."""
    with Path(path).open("rb") as file:
        raw = file.read(HEADER.size)
        if len(raw) != HEADER.size:
            raise ValueError("incomplete tensor header")
        magic, nt, nx, ny, nz, dct, dx = HEADER.unpack(raw)
        if magic != (SKEW if skew_only else MAGIC):
            raise ValueError("unknown tensor format")
        _validate((nt, nx, ny, nz), dct, dx)
        shape = (nt, 6 if skew_only else 10, nx, ny, nz)
        if file.seek(0, 2) != HEADER.size + math.prod(shape)*F64.itemsize:
            raise ValueError("tensor payload size mismatch")
        return np.memmap(file, dtype=F64, mode="r", offset=HEADER.size, shape=shape), (dct, dx)
