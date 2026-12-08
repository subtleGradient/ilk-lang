"""Two checks of the GPU energy (tosh): the C reference against upstream Python on jittered configurations,
and central-difference gradients in FP32 on the GPU against double on the CPU. OURS-numerics, label-free.

    <py> nuclear/anytime/gpu_proj_check.py OUT.json
"""
import json
import sys
from pathlib import Path
from time import perf_counter

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gpu_proj_energy as ge  # noqa: E402
from gpu_proj import amt_radius, jittered  # noqa: E402

m05core = ge.m05core


def main(out):
    m05, eng, ie = m05core.setup()
    kernel = m05core.Kernel(nthreads=2)
    gpu = ge.Cuda()
    result = dict(provenance="OURS-numerics", device=gpu.name, upstream_python={}, gradient={})
    for core in ("16O", "20Ne", "24Mg", "28Si"):
        rm, w0 = amt_radius.grid(core)
        cfg = m05.prep_su4_cfg(eng, jittered(core, 1)[0])
        n, hc3, hl, _, _ = m05.su4_proj_alphasq(eng, ie, cfg, cfg, rm, w0)
        got = kernel.run(m05, eng, ie, cfg, cfg, rm, w0)[0]
        result["upstream_python"][core] = dict(c3_MeV=abs(got[1] / got[0] - hc3 / n),
                                               locv_MeV=abs(got[2] / got[0] - hl / n))
        print(core, result["upstream_python"][core], flush=True)

    for core in ("32S", "40Ca"):
        na = m05core.CORES[core][0]
        rm, w0 = amt_radius.grid(core)
        logw, con = np.log(w0), ge.constants(m05, eng, ie, na)
        x = jittered(core, 1)[0]

        def stencil(h):
            pts = []
            for q in range(3 * na):
                for sign in (1, -1):
                    p = x.copy().ravel()
                    p[q] += sign * h
                    pts.append(p.reshape(na, 3))
            return pts

        def cpu(h):
            e = []
            for p in stencil(h):
                cfg = m05.prep_su4_cfg(eng, p)
                o = kernel.run(m05, eng, ie, cfg, cfg, rm, w0)[0]
                e.append(o[2] / o[0])
            e = np.array(e)
            return (e[0::2] - e[1::2]) / (2 * h)

        def device(h):
            t = perf_counter()
            cfgs = [m05.prep_su4_cfg(eng, p) for p in stencil(h)]
            recs = np.array([ge.record(m05, na, c) for c in cfgs])
            logdet_s = np.array([-2 * np.linalg.slogdet(c[2])[1] for c in cfgs])
            tail, en, _ = gpu.run(na, recs, rm, logw, con)
            e = ge.reduce(logdet_s, logw, tail, en)[:, 2]
            return (e[0::2] - e[1::2]) / (2 * h), perf_counter() - t

        device(0.01)                                                # warm up
        t = perf_counter()
        truth = cpu(1e-3)
        cpu_s = perf_counter() - t
        rows = {}
        for h in (0.1, 0.03, 0.01, 0.003, 0.001):
            grad, sec = device(h)
            rows[str(h)] = dict(max_err_MeV_per_fm=float(np.max(abs(grad - truth))),
                                rms_err_MeV_per_fm=float(np.sqrt(np.mean((grad - truth) ** 2))), gpu_pipeline_s=sec)
        result["gradient"][core] = dict(coordinates=3 * na, rms_gradient_MeV_per_fm=float(np.sqrt(np.mean(truth ** 2))),
                                        cpu_central_2threads_s=cpu_s, gpu=rows)
        print(core, result["gradient"][core], flush=True)
    Path(out).write_text(json.dumps(result, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
