#!/usr/bin/env python3
"""gpulock.py CMD...: run CMD while holding ~/ilk-lanes/amtflow-env/gpu.lock, so one process uses the GPU at a time.
run.py takes the same lock by itself, unless AMTFLOW_GPULOCK=held says a parent has it."""
import fcntl, os, subprocess, sys
f = open(os.path.expanduser("~/ilk-lanes/amtflow-env/gpu.lock"), "w")
fcntl.flock(f, fcntl.LOCK_EX)
sys.exit(subprocess.call(sys.argv[1:], env=dict(os.environ, AMTFLOW_GPULOCK="held")))
