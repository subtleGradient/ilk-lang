#!/usr/bin/env python3
"""hold.py HOURS: keep the host's GPU lock without using the GPU, so that nothing claims a run while the code under the
campaign is being changed or tested (tests run with AMTFLOW_GPULOCK=held). Ends at the time limit or when killed."""
import fcntl, os, sys, time
f = open(os.path.expanduser("~/ilk-lanes/amtflow-env/gpu.lock"), "w")
fcntl.flock(f, fcntl.LOCK_EX); print(time.strftime("%T"), "holding", flush=True)
time.sleep(3600 * float(sys.argv[1]))
