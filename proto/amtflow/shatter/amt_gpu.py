"""Resident float64 amt_transverse split, CUDA driver + NVRTC 12 (Pascal).

PP §13.1 indexed weak-load control only. No symmetric sector update.
"""
import ctypes as C
from functools import lru_cache
from operator import index
from pathlib import Path

import numpy as np


def _call(fn, *args):
    rc = fn(*args)
    if rc:
        raise RuntimeError(f"{fn.__name__} failed: {rc}")


@lru_cache(maxsize=1)
def _ptx():
    try:
        rtc = C.CDLL("libnvrtc.so.12")
    except OSError:
        from nvidia.cuda_nvrtc import lib
        rtc = C.CDLL(str(next(iter(lib.__path__))) + "/libnvrtc.so.12")
    program = C.c_void_p()
    source = Path(__file__).with_suffix(".cu").read_bytes()
    _call(rtc.nvrtcCreateProgram, C.byref(program), source, b"amt_gpu.cu", 0, None, None)
    try:
        options = (C.c_char_p * 2)(b"--gpu-architecture=compute_61", b"--fmad=false")
        rc = rtc.nvrtcCompileProgram(program, len(options), options)
        size = C.c_size_t()
        if rc:
            _call(rtc.nvrtcGetProgramLogSize, program, C.byref(size))
            log = C.create_string_buffer(size.value)
            _call(rtc.nvrtcGetProgramLog, program, log)
            raise RuntimeError(log.value.decode())
        _call(rtc.nvrtcGetPTXSize, program, C.byref(size))
        ptx = C.create_string_buffer(size.value)
        _call(rtc.nvrtcGetPTX, program, ptx)
        return ptx.value
    finally:
        _call(rtc.nvrtcDestroyProgram, C.byref(program))


def _advance(cu, out, dct, dx, steps, stride):
    module, kernel, base = C.c_void_p(), C.c_void_p(), C.c_void_p()
    _call(cu.cuModuleLoadData, C.byref(module), _ptx())
    _call(cu.cuModuleGetFunction, C.byref(kernel), module, b"update")
    size = C.c_size_t(out.nbytes)
    host = C.c_void_p(out.ctypes.data)
    _call(cu.cuMemAlloc_v2, C.byref(base), size)
    _call(cu.cuMemcpyHtoD_v2, base, host, size)
    spatial = C.c_void_p(base.value + out.nbytes//2)
    grid = [C.c_int(n) for n in out.shape[1:]]
    width, half, full = C.c_double(2*dx), C.c_double(.5*dct), C.c_double(-dct)

    def args(src, dst, scale):
        return (C.c_void_p * 7)(*map(C.addressof, (src, dst, *grid, width, scale)))

    closure = args(base, spatial, half)
    divergence = args(spatial, base, full)
    blocks = (out.size//6 + 127)//128
    for i in range(1, steps+1):
        for params in (closure, divergence, closure):
            _call(cu.cuLaunchKernel, kernel, blocks, 1, 1, 128, 1, 1, 0, None, params, None)
        if i % stride == 0 or i == steps:
            _call(cu.cuMemcpyDtoH_v2, host, base, size)
            if not np.isfinite(out).all():
                raise FloatingPointError(f"nonfinite skew tensor at download {i}; replay from input")
            yield out if i == steps else out.copy()


def evolve(skew, dct, dx, steps):
    """Return a new host array; only six tensor planes reside on device."""
    result, = samples(skew, dct, dx, steps, stride=steps or 1)
    return result


def samples(skew, dct, dx, steps, *, stride):
    """Download independent snapshots after each stride and the final step.

    Zero steps returns a single copy. Consume or close on the calling thread
    so the generator's private context is destroyed on that same thread.
    """
    steps = index(steps)
    stride = index(stride)
    if stride < 1:
        raise ValueError("stride must be positive")
    if steps < 0:
        raise ValueError("negative step count; use negative dct to reverse")
    if (skew.ndim != 4 or skew.shape[0] != 6 or min(skew.shape[1:]) < 3
            or skew.dtype != np.float64 or not np.isfinite(skew).all()):
        raise ValueError("expected six finite float64 skew tensor planes on a 3D grid")
    if not (np.isfinite(dx) and dx > 0 and np.isfinite(dct) and abs(dct)*np.sqrt(3) < 2*dx):
        raise ValueError("outside the periodic centered curl stability interval")
    if skew.size//2 > np.iinfo(np.int32).max:
        raise ValueError("three planes exceed signed kernel indexing")
    out = skew.copy(order="C")
    if not steps:
        yield out
        return
    cu = C.CDLL("libcuda.so.1")
    _call(cu.cuInit, 0)
    device, context = C.c_int(), C.c_void_p()
    _call(cu.cuDeviceGet, C.byref(device), 0)
    _call(cu.cuCtxCreate_v2, C.byref(context), 0, device)
    try:
        yield from _advance(cu, out, dct, dx, steps, stride)
    finally:
        # Private context owns both the module and the single allocation.
        _call(cu.cuCtxDestroy_v2, context)
