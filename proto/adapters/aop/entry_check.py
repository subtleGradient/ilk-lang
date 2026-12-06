"""Check the adapter through the normal entry point (mayaz_ctypes.Model, pre-built libmayaz) and measure its cost.

    python -I entry_check.py RUN_DIR ADAPTER_DIR [N]

1. Model() (no adapter) still reproduces golden/items.jsonl logits.
2. Model(adapter=...) reproduces the trained LoRA (adapters/mayaz_torch.py) on N valid windows.
3. A base blob that differs by one float is rejected (AdapterMismatch), and so is a tampered lora.npz.
4. Load time, decide latency (base vs adapter, same windows) and peak RSS.
"""
import json
import resource
import shutil
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

PROTO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROTO))
sys.path.insert(0, str(PROTO / "adapters"))
import mayaz_ctypes  # noqa: E402
from lora import AdapterMismatch  # noqa: E402


def main():
    run, ad = Path(sys.argv[1]), Path(sys.argv[2])
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 64
    meta = json.loads((ad / "adapter.json").read_text())
    rows = [json.loads(l) for l in (run / "windows.jsonl").read_text().splitlines() if '"valid"' in l][:n]
    golden = PROTO / "golden"
    out = {}

    t = time.perf_counter()
    base = mayaz_ctypes.Model()
    out["load_base_s"] = time.perf_counter() - t
    items = [json.loads(l) for l in (golden / "items.jsonl").read_text().splitlines()]
    out["base_vs_golden_max_dlogit"] = float(max(np.abs(base.logits(it) - np.asarray(it["logits"])).max() for it in items))

    t = time.perf_counter()
    m = mayaz_ctypes.Model(adapter=ad)
    out["load_adapter_s"] = time.perf_counter() - t
    out["adapter_on_golden_max_dlogit_vs_base"] = float(max(np.abs(m.logits(it) - base.logits(it)).max() for it in items))

    opts = [(k, meta["task"]["options"][k]) for k in ("inner", "outer")]
    lat = {"base": [], "adapter": []}
    pa, pb = [], []
    for r in rows:
        for name, mod, acc in (("base", base, pb), ("adapter", m, pa)):
            t = time.perf_counter()
            d = mod.decide("choice", r["state"], meta["task"]["question"], opts)
            lat[name].append(time.perf_counter() - t)
            acc.append(d["probabilities"]["outer"])
    out["decide_ms_p50"] = {k: 1e3 * float(np.median(v)) for k, v in lat.items()}
    out["windows"] = len(rows)

    # parity with the trained torch model (optional: needs torch)
    try:
        import torch  # noqa: F401
        sys.path.insert(0, str(PROTO / "adapters" / "aop"))
        from mayaz_torch import LoraCfg, MayazTorch, load_f32
        from run import collate, render_all
        man = json.loads((run / "split_manifest.json").read_text())
        rend, pad = render_all(rows, PROTO / "refs" / "mayaz-src" / "src", golden, man)
        import re
        exact = "^(" + "|".join(re.escape(k) for k in meta["targets"]) + ")$"
        tm = MayazTorch(load_f32(golden / "weights.f32"), LoraCfg(meta["rank"], meta["alpha"], exact)).eval()
        tm.load_lora_state(dict(np.load(ad / "lora.npz")))
        with torch.no_grad():
            zt = tm(collate(rend, pad)).numpy()
        zc = np.stack([m.logits_raw(r.input_ids, r.position_ids, r.segment_ids, r.q_start, r.q_end, r.opt_start, r.opt_end)
                       for r in rend])
        out["adapter_ctypes_vs_torch_max_dlogit"] = float(np.abs(zc - zt).max())
        pt = 1 / (1 + np.exp(-(zt[:, 1] - zt[:, 0]) / meta["temperature"]))
        out["decide_vs_torch_max_dprob"] = float(np.abs(np.array(pa) - pt).max())
    except ImportError:
        out["adapter_ctypes_vs_torch_max_dlogit"] = "torch not installed"

    # mismatched base and tampered adapter are refused
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        w = np.fromfile(golden / "weights.f32", "<f4")
        w[12894464] += 1e-3
        w.tofile(td / "weights.f32")
        shutil.copy(golden / "weights.toml", td / "weights.toml")
        try:
            mayaz_ctypes.Model(weights=td / "weights.f32", adapter=ad)
            out["mismatched_base"] = "ACCEPTED (bad)"
        except AdapterMismatch as e:
            out["mismatched_base"] = f"rejected: {e}"
        shutil.copytree(ad, td / "ad")
        z = dict(np.load(td / "ad" / "lora.npz"))
        k0 = sorted(z)[0]
        z[k0] = z[k0] * 2
        np.savez(td / "ad" / "lora.npz", **z)
        try:
            mayaz_ctypes.Model(adapter=td / "ad")
            out["tampered_adapter"] = "ACCEPTED (bad)"
        except AdapterMismatch as e:
            out["tampered_adapter"] = f"rejected: {e}"
    out["peak_rss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    out["adapter_bytes"] = (ad / "lora.npz").stat().st_size
    out["adapter_params"] = meta["params"]
    base.close()
    m.close()
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
