"""Minimal NVRTC + CUDA driver-API binding (ctypes). libnvrtc comes from the PyPI wheel nvidia-cuda-nvrtc-cu12."""
import ctypes as ct
import site
from pathlib import Path

import numpy as np


def _nvrtc():
    for root in site.getsitepackages():
        for p in Path(root).glob("nvidia/cuda_nvrtc/lib/libnvrtc.so.12"):
            return ct.CDLL(str(p), mode=ct.RTLD_GLOBAL)
    return ct.CDLL("libnvrtc.so")


def compile_ptx(source, headers, options):
    """source: str; headers: {name: str}; -> PTX bytes."""
    rtc = _nvrtc()
    names = list(headers)
    h_src = (ct.c_char_p * len(names))(*[headers[n].encode() for n in names])
    h_names = (ct.c_char_p * len(names))(*[n.encode() for n in names])
    prog = ct.c_void_p()
    if rtc.nvrtcCreateProgram(ct.byref(prog), source.encode(), b"k.cu", len(names), h_src, h_names):
        raise RuntimeError("nvrtcCreateProgram")
    opts = (ct.c_char_p * len(options))(*[o.encode() for o in options])
    rc = rtc.nvrtcCompileProgram(prog, len(options), opts)
    size = ct.c_size_t()
    if rc:
        rtc.nvrtcGetProgramLogSize(prog, ct.byref(size))
        log = ct.create_string_buffer(size.value)
        rtc.nvrtcGetProgramLog(prog, log)
        raise RuntimeError(log.value.decode()[-4000:])
    rtc.nvrtcGetPTXSize(prog, ct.byref(size))
    ptx = ct.create_string_buffer(size.value)
    rtc.nvrtcGetPTX(prog, ptx)
    return ptx.raw


class Device:
    def __init__(self):
        self.cuda = ct.CDLL("libcuda.so.1")
        self.call("cuInit", 0)
        dev = ct.c_int()
        self.call("cuDeviceGet", ct.byref(dev), 0)
        name = ct.create_string_buffer(128)
        self.call("cuDeviceGetName", name, 128, dev)
        self.name = name.value.decode()
        self.ctx = ct.c_void_p()
        self.call("cuCtxCreate_v2", ct.byref(self.ctx), 0, dev)

    def call(self, name, *args):
        rc = getattr(self.cuda, name)(*args)
        if rc:
            msg = ct.c_char_p()
            self.cuda.cuGetErrorString(rc, ct.byref(msg))
            raise RuntimeError(f"{name}: {msg.value} ({rc})")

    def module(self, ptx):
        mod = ct.c_void_p()
        log = ct.create_string_buffer(8192)
        opt = (ct.c_int * 2)(5, 6)                                   # error log buffer, size
        val = (ct.c_void_p * 2)(ct.cast(log, ct.c_void_p), ct.c_void_p(8192))
        rc = self.cuda.cuModuleLoadDataEx(ct.byref(mod), ptx, 2, opt, val)
        if rc:
            raise RuntimeError(f"cuModuleLoadDataEx {rc}: {log.value.decode()}")
        return mod

    def function(self, mod, name):
        fn = ct.c_void_p()
        self.call("cuModuleGetFunction", ct.byref(fn), mod, name.encode())
        return fn

    def alloc(self, nbytes):
        ptr = ct.c_uint64()
        self.call("cuMemAlloc_v2", ct.byref(ptr), ct.c_size_t(nbytes))
        return ptr

    def upload(self, a):
        a = np.ascontiguousarray(a)
        ptr = self.alloc(a.nbytes)
        self.write(ptr, a)
        return ptr

    def write(self, ptr, a):
        self.call("cuMemcpyHtoD_v2", ptr, ct.c_void_p(a.ctypes.data), ct.c_size_t(a.nbytes))

    def read(self, ptr, shape, dtype):
        out = np.empty(shape, dtype)
        self.call("cuMemcpyDtoH_v2", ct.c_void_p(out.ctypes.data), ptr, ct.c_size_t(out.nbytes))
        return out

    def free(self, *ptrs):
        for p in ptrs:
            self.call("cuMemFree_v2", p)

    def launch(self, fn, nthreads, args, block=64, chunk=None):
        """args: ctypes objects, in kernel order. Threads beyond the job count return at once."""
        argv = (ct.c_void_p * len(args))(*[ct.addressof(a) for a in args])
        self.call("cuLaunchKernel", fn, (nthreads + block - 1) // block, 1, 1, block, 1, 1, 0, None, argv, None)

    def sync(self):
        self.call("cuCtxSynchronize")
