#!/usr/bin/env python3
"""What this host can do for the loop, as JSON (the same contract as `run.py caps`: a list of capability strings the loop's `needs` can name),
plus the detail behind each. Python stdlib only; run ON the host (ssh), never on gold for the Neural Engine.

    python caps.py                 {"caps": [...], "detail": {...}}

Capability strings:
  lines                     amtline.ilk's lrun runs here, and its evidence passed here (a stale or failed cell removes it)
  lines:<tier>              the tier it runs at (c99, x86_64_v3, ...)
  cpu:<n>                   cores the 1D sweeps may use now: online cores minus the load of other work minus a reserve of 2
  fuse:mps | fuse:cuda      the M3e point formulas can run as compiled fused kernels (Metal, or Triton on a Volta-or-newer card)
A host with a GTX 1080 gets neither fuse string: Triton does not support compute capability 6.1."""
import json, os, platform, re, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROTO = HERE.parent.parent
MAC = platform.system() == "Darwin"
out, detail = [], {}


def sh(*a):
    try:
        return subprocess.run(a, capture_output=True, text=True, timeout=10).stdout
    except Exception:  # noqa: BLE001
        return ""


key = f"amtline:lrun/%s@{platform.system().lower()}-{platform.machine()}"
try:
    cells = json.loads((PROTO / "ledger.json").read_text())["cells"]
except OSError:
    cells = {}
try:
    binding = json.loads((PROTO / "build" / "amtline" / "scratch" / "binding.json").read_text()).get("lrun")
except OSError:
    binding = None
tiers = {t: cells.get(key % t, {}).get("status") for t in ("c99", "x86_64_v3", "aarch64")}
if binding and tiers.get(binding) == "pass":
    out += ["lines", f"lines:{binding}"]
detail["amtline"] = dict(bound=binding, evidence=tiers)

n = os.cpu_count() or 1
load = os.getloadavg()[0]
out.append(f"cpu:{max(1, int(n - load - 2))}")
detail["cpu"] = dict(cores=n, load1=load, reserve=2)

if MAC:
    detail["gpu"] = dict(kind="apple", fp64=False, compile="metal inductor (measured: M3e point formulas x23)")
    out.append("fuse:mps")
    detail["npu"] = dict(present=True, used=False, why="measured: fp16 DFT-matmul error 2e-3 of peak, no faster than the CPU path; see NPU.md")
else:
    cc = re.search(r"[\d.]+", sh("nvidia-smi", "--query-gpu=compute_cap", "--format=csv,noheader"))
    name = sh("nvidia-smi", "--query-gpu=name", "--format=csv,noheader").strip()
    if cc:
        major = int(float(cc.group(0)))
        detail["gpu"] = dict(kind="nvidia", name=name, compute_cap=cc.group(0), fp64_rate="1/32", triton=major >= 7)
        if major >= 7:
            out.append("fuse:cuda")
print(json.dumps(dict(host=platform.node().split(".")[0], caps=out, detail=detail)))
