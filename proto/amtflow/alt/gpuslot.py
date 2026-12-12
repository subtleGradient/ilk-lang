"""Polite GPU turns for the alternatives (ALT-PREREG section 5).

The host's GPU flock (~/ilk-lanes/amtflow-env/gpu.lock) is shared with the loop and the solver worker. We take it SHARED and
non-blocking, as the loop's second slot does: never while the big-job flag (gpu.lock.big-waiting, fresh) says an exclusive job waits,
never under the free-memory margin (CUDA), and for a bounded turn. On cake the loop holds the lock exclusively for an M3e run, so we
get turns only between its runs. `Slot.should_yield()` lets a batch stop early when the flag appears."""
import fcntl
import os
import subprocess
import time
from pathlib import Path

LOCK = Path(os.path.expanduser("~/ilk-lanes/amtflow-env/gpu.lock"))
FLAG = Path(str(LOCK) + ".big-waiting")


def free_mib():
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=memory.free", "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=10)
        return float(out.stdout.split()[0])
    except Exception:  # noqa: BLE001  (no nvidia-smi: Metal, unified memory)
        return float("inf")


def flag_fresh():
    return FLAG.exists() and time.time() - FLAG.stat().st_mtime < 300


class Yield(Exception):
    """raised inside a batch when an exclusive GPU user is waiting: the batch is dropped and re-run later from its recipe"""


def check(slot, turn=False):
    """raise Yield when an exclusive job waits, or (turn=True, for resumable work) when the turn is over"""
    if slot is not None and getattr(slot, "f", None) is not None and (flag_fresh() or (turn and time.time() - slot.t0 > slot.turn_s)):
        raise Yield()


class Slot:
    def __init__(self, turn_s=300, margin_gb=2.5, poll_s=2, log=print):
        self.turn_s, self.margin, self.poll, self.log = turn_s, margin_gb, poll_s, log
        self.f, self.t0, self.waited = None, 0.0, 0.0

    def __enter__(self):
        t = time.time()
        while True:
            if not flag_fresh() and free_mib() >= 1024 * self.margin:
                f = open(LOCK, "a")
                try:
                    fcntl.flock(f, fcntl.LOCK_SH | fcntl.LOCK_NB)
                    self.f, self.t0 = f, time.time()
                    self.waited = self.t0 - t
                    return self
                except OSError:
                    f.close()
            time.sleep(self.poll)

    def should_yield(self):
        return time.time() - self.t0 > self.turn_s or flag_fresh()

    def __exit__(self, *a):
        if self.f:
            fcntl.flock(self.f, fcntl.LOCK_UN)
            self.f.close()
            self.f = None
