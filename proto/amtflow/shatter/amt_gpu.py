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


@lru_cache(maxsize=3)
def _ptx(order):
    try:
        rtc = C.CDLL("libnvrtc.so.12")
    except OSError:
        from nvidia.cuda_nvrtc import lib
        rtc = C.CDLL(str(next(iter(lib.__path__))) + "/libnvrtc.so.12")
    program = C.c_void_p()
    source = Path(__file__).with_suffix(".cu").read_bytes()
    _call(rtc.nvrtcCreateProgram, C.byref(program), source, b"amt_gpu.cu", 0, None, None)
    try:
        options = (C.c_char_p * 3)(b"--gpu-architecture=compute_61", b"--fmad=false",
                                   f"-DSPATIAL_ORDER={order}".encode())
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


def _advance(cu, out, dct, dx, steps, stride, order):
    module, kernel, base = C.c_void_p(), C.c_void_p(), C.c_void_p()
    _call(cu.cuModuleLoadData, C.byref(module), _ptx(order))
    _call(cu.cuModuleGetFunction, C.byref(kernel), module, b"update")
    size = C.c_size_t(out.nbytes)
    host = C.c_void_p(out.ctypes.data)
    _call(cu.cuMemAlloc_v2, C.byref(base), size)
    _call(cu.cuMemcpyHtoD_v2, base, host, size)
    spatial = C.c_void_p(base.value + out.nbytes//2)
    grid = [C.c_int(n) for n in out.shape[1:]]
    width = C.c_double({2: 2, 4: 12, 6: 60}[order]*dx)
    half, full = C.c_double(.5*dct), C.c_double(-dct)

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


def evolve(skew, dct, dx, steps, *, order=2):
    """Return a new host array; order selects the centered spatial derivative."""
    result, = samples(skew, dct, dx, steps, stride=steps or 1, order=order)
    return result


def samples(skew, dct, dx, steps, *, stride, order=2):
    """Download independent snapshots after each stride and the final step.

    Spatial order 2, 4 or 6; all use second-order symmetric time splitting.
    Zero steps returns a single copy. Consume or close on the calling thread
    so the generator's private context is destroyed on that same thread.
    """
    steps = index(steps)
    stride = index(stride)
    order = index(order)
    if order not in (2, 4, 6):
        raise ValueError("spatial order must be 2, 4 or 6")
    if stride < 1:
        raise ValueError("stride must be positive")
    if steps < 0:
        raise ValueError("negative step count; use negative dct to reverse")
    if skew.size//2 > np.iinfo(np.int32).max:
        raise ValueError("three planes exceed signed kernel indexing")
    if (skew.ndim != 4 or skew.shape[0] != 6 or min(skew.shape[1:]) <= order
            or skew.dtype != np.float64 or not np.isfinite(skew).all()):
        raise ValueError(f"expected six finite float64 planes with each axis >= {order+1}")
    if not (np.isfinite(dx) and dx > 0 and np.isfinite(dct)):
        raise ValueError("expected positive finite spacing and finite time step")
    if order == 2:
        stable = abs(dct)*np.sqrt(3) < 2*dx
    else:
        if order == 4:
            from amt_skew_order4 import CFL
        else:
            from amt_skew_order6 import CFL
        stable = abs(dct) < CFL*dx
    if not stable:
        raise ValueError("outside the periodic centered curl stability interval")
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
        yield from _advance(cu, out, dct, dx, steps, stride, order)
    finally:
        # Private context owns both the module and the single allocation.
        _call(cu.cuCtxDestroy_v2, context)
