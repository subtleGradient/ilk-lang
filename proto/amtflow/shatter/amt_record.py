"""Uniform-grid tensor recording v1. See report/cm-front3/TENSOR.md.

One fixed Cartesian frame. Times and coordinates start at zero, spacings
in metres (time axis is ct). Payload [time, tensor coordinate, x, y, z]
uses amt_sample's ten coordinates. No per-sample or per-frame headers.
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
HEADER = struct.Struct("<8s4I2d")
F64 = np.dtype("<f8")


def _validate(shape, dct, dx):
    if len(shape) != 4 or any(type(n) is not int or not 0 < n < 2**32 for n in shape):
        raise ValueError("need positive uint32 sample counts nt,nx,ny,nz")
    if not all(math.isfinite(x) and x > 0 for x in (dct, dx)):
        raise ValueError("need positive finite ct and grid spacings")


def write(path, frames, *, shape, dct, dx):
    """Stream one tensor grid at a time. A stopped run is not a full recording."""
    _validate(shape, dct, dx)
    nt, nx, ny, nz = shape
    with Path(path).open("xb") as file:
        file.write(HEADER.pack(b"PENDING", *shape, dct, dx))
        for step, frame in zip(range(nt), frames, strict=True):
            if frame.shape != (10, nx, ny, nz):
                raise ValueError(f"wrong tensor grid at sample {step}")
            amt_sample.validate(frame)
            np.asarray(frame, dtype=F64, order="C").tofile(file)
        file.seek(0)
        file.write(MAGIC)


def read(path):
    """Read-only file-backed samples and (dct,dx); slice before deriving fields."""
    with Path(path).open("rb") as file:
        raw = file.read(HEADER.size)
        if len(raw) != HEADER.size:
            raise ValueError("incomplete tensor header")
        magic, nt, nx, ny, nz, dct, dx = HEADER.unpack(raw)
        if magic != MAGIC:
            raise ValueError("unknown tensor format")
        _validate((nt, nx, ny, nz), dct, dx)
        shape = (nt, 10, nx, ny, nz)
        if file.seek(0, 2) != HEADER.size + math.prod(shape)*F64.itemsize:
            raise ValueError("tensor payload size mismatch")
        return np.memmap(file, dtype=F64, mode="r", offset=HEADER.size, shape=shape), (dct, dx)
