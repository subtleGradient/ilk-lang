#!/usr/bin/env python3
"""What sits idle on this host: CPU, GPU (and a note on the Neural Engine), sampled once a second. Python stdlib only; run ON the host.

    python idle.py [SECONDS]      -> one JSON line: mean and max of CPU busy %, GPU busy %, per-second series

CPU: /proc/stat on Linux, `top -l` on macOS. GPU: nvidia-smi (NVIDIA) or ioreg's AGX "Device Utilization %" (Apple). The Neural Engine's counters need
root on macOS (powermetrics), which we don't take: it is reported as `ane: "not sampled"`; no process of ours opens it (proto/amtflow/fast/NPU.md)."""
import json, os, platform, re, subprocess, sys, time

SECONDS = int(sys.argv[1]) if len(sys.argv) > 1 else 20
MAC = platform.system() == "Darwin"


def cpu_linux():
    a = [int(x) for x in open("/proc/stat").readline().split()[1:8]]
    return sum(a), a[3] + a[4]


def gpu():
    try:
        if MAC:
            o = subprocess.run(["ioreg", "-r", "-d", "1", "-c", "IOAccelerator"], capture_output=True, text=True, timeout=5).stdout
            m = re.search(r'"Device Utilization %"=(\d+)', o)
            return float(m.group(1)) if m else None
        o = subprocess.run(["nvidia-smi", "--query-gpu=utilization.gpu", "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=5).stdout
        return float(o.split()[0])
    except Exception:  # noqa: BLE001
        return None


cpu, g = [], []
if MAC:
    o = subprocess.run(["top", "-l", str(SECONDS + 1), "-s", "1", "-n", "0"], capture_output=True, text=True, timeout=SECONDS * 3 + 30).stdout
    cpu = [100 - float(m) for m in re.findall(r"CPU usage:.*?([\d.]+)% idle", o)][1:]
    g = [gpu() for _ in range(5)]
else:
    t, i = cpu_linux()
    for _ in range(SECONDS):
        time.sleep(1)
        t2, i2 = cpu_linux()
        cpu.append(100 * (1 - (i2 - i) / max(1, t2 - t)))
        t, i = t2, i2
        g.append(gpu())
g = [x for x in g if x is not None]
print(json.dumps(dict(host=platform.node().split(".")[0], cores=os.cpu_count(), seconds=SECONDS, load=os.getloadavg(), cpu_busy_pct=dict(mean=round(sum(cpu) / max(1, len(cpu)), 1), max=round(max(cpu or [0]), 1)),
                      gpu_busy_pct=dict(mean=round(sum(g) / max(1, len(g)), 1), max=max(g or [0])) if g else None, ane="not sampled (needs root); no process of ours opens it",
                      cpu_series=[round(x) for x in cpu], gpu_series=g)))
