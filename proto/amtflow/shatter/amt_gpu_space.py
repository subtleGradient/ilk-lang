"""Full-box manufactured indexed transverse control; see GPU-SPACE.md."""
import math
import resource
import subprocess
from time import perf_counter

import numpy as np

import amt_gpu
from amt_transverse import step


def modes(n, ct):
    """Continuum traveling modes: lower spatial triple = -k_hat cross mixed."""
    x, y, z = np.ogrid[:n, :n, :n]
    a = np.cos(2*math.pi*((x+y+z)/n - math.sqrt(3)*ct))
    b = .5*np.sin(2*math.pi*((2*x-y+z)/n - math.sqrt(6)*ct))
    # (1,1,1) dot (1,-1,0) = (2,-1,1) dot (0,1,1) = 0.
    u, v = a/math.sqrt(3), 2*b/math.sqrt(6)
    return np.stack((a, b-a, b, v-u, v-u, 2*u-v))


def measured(initial, n):
    # Device-wide samples, independent of numerical acceptance.
    monitor = subprocess.Popen(
        ["nvidia-smi", "-i", "0", "--query-gpu=utilization.gpu,memory.used",
         "--format=csv,noheader,nounits", "-lms", "100"], stdout=subprocess.PIPE,
        text=True)
    try:
        start = perf_counter()
        snapshots = list(amt_gpu.samples(initial, .5/n, 1/n, n//2, stride=n//4))
        elapsed = perf_counter()-start
    finally:
        monitor.terminate()
        output, _ = monitor.communicate()
    print(n, "GPU s", elapsed, "Mcell-steps/s", n**3*(n//2)/elapsed/1e6,
          "state MiB", initial.nbytes/2**20, "util%,usedMiB", output.splitlines())
    return snapshots


def main():
    amt_gpu.evolve(modes(8, 0), 1/16, 1/8, 1)  # warm compilation
    previous = {}
    passed = True
    for n in (32, 64, 128, 256):
        initial = modes(n, 0)
        snapshots = measured(initial, n)
        if n == 64:
            start = perf_counter()
            cpu = initial
            reference = []
            for i in range(1, n//2+1):
                cpu = step(cpu, .5/n, 1/n)
                if i % (n//4) == 0:
                    reference.append(cpu)
            elapsed = perf_counter()-start
            parity = [np.max(abs(a-b)) for a, b in zip(reference, snapshots, strict=True)]
            print(n, "CPU s", elapsed, "Mcell-steps/s", n**3*(n//2)/elapsed/1e6,
                  "parity", list(map(float, parity)))
            passed &= max(parity) <= 1e-12
        for ct, sample in zip((.125, .25), snapshots, strict=True):
            delta = modes(n, ct)
            np.subtract(sample, delta, out=delta)
            lo, hi = float(delta.min()), float(delta.max())
            error = max(-lo, hi)
            order = math.log2(previous[ct]/error) if ct in previous else None
            print(n, ct, lo, hi, "order", order, "origin", delta[:, 0, 0, 0])
            passed &= order is None or 1.85 <= order <= 2.15
            previous[ct] = error
            del delta
        del snapshots, sample, initial
    print("peak RSS KiB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    if not passed:
        raise AssertionError("matched-grid or parity criterion failed")


if __name__ == "__main__":
    main()
