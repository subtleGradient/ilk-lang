"""The ane tier's graph: the MayaZ-17M encoder (seven layers, final_norm, the head layer, head_norm) as one Core ML ML
Program, one function per padded length (bucket). `ilk build` runs this under coremltools on macOS:

    python _graph.py GOLDEN OUT        (GOLDEN holds weights.f32 and weights.toml)

and embeds what it writes into libmayaz_ane: OUT/pkg/ (the .mlpackage without its weight file) and OUT/graph.txt
(the buckets, then the weight file's layout: one line per blob, `blob META DATA INDEX ELEMENTS DTYPE`). The weights
the graph is built with only name each blob: at run time mayaz_npu_open writes the weight file again from the model
handle (_runtime.m, ane_weights), so the shipped graph carries no weights and other weights need no rebuild.
OUT/weight.bin is the file coremltools wrote; the build compares ane_weights' file with it, byte for byte.

Layout: feature-major, as the CPU cells write it. x0 [1, 256, 1, Lb] (embed), cs and sn [1, 32, 1, Lb] (rope_gather),
mg and ml [Lb, Lb] (bias: [key][query], 0 or -inf). Output h [1, 256, 1, Lb], fp32, for pool and the head.
Weights are fp16 (the Neural Engine computes in fp16); the canonical tensors and their order are TENSORS below, the
same order _runtime.m writes them.
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

import numpy as np

BUCKETS = [32, 64, 96, 128, 192, 256, 384, 576]
D, EPS = 256, 1e-5
LOCAL = {1, 2, 4, 5}                     # layers with the local (|dpos| <= 64) mask; 7 is the head layer


def tensors(w: dict) -> list:
    """The canonical fp16 tensors, in order: what each blob of the weight file holds. Matrices are (out, in)."""
    def T(a):
        return np.ascontiguousarray(np.asarray(a, np.float32).T)

    def rot(Wt):                          # rows of rotate-half, per 64-row head: rot[j] = -W[j+32], rot[j+32] = W[j]
        r = Wt.reshape(4, 2, 32, -1)
        return np.concatenate([-r[:, 1], r[:, 0]], 1).reshape(Wt.shape)

    out = []
    for l in range(8):
        p = f"encoder.layers.{l}" if l < 7 else "head_layer"
        if l:
            out.append((f"ln_attn{l}", w[f"{p}.attn_norm.weight"]))
        qkv = T(w[f"{p}.attn.Wqkv.weight"])                       # [768, 256]
        q = (qkv[:256] * np.float32(0.125)).astype(np.float32)   # 1/sqrt(64), exact, as _model.c packs it
        k, v = qkv[256:512], qkv[512:]
        out.append((f"wqkv{l}", np.concatenate([q, rot(q), k, rot(k), v], 0)))   # [1280, 256]
        out.append((f"wo{l}", T(w[f"{p}.attn.Wo.weight"])))
        out.append((f"ln_mlp{l}", w[f"{p}.mlp_norm.weight"]))
        out.append((f"wi{l}", T(w[f"{p}.mlp.Wi.weight"])))        # [768, 256]
        out.append((f"wmo{l}", T(w[f"{p}.mlp.Wo.weight"])))       # [256, 384]
        if l == 6:
            out.append(("ln_final", w["encoder.final_norm.weight"]))
    out += [("ln_head", w["head_norm.weight"]), ("ln_head_b", w["head_norm.bias"])]
    return [(n, np.asarray(a, np.float32).astype(np.float16)) for n, a in out]


def load(f32: Path, toml: Path) -> dict:
    raw = np.fromfile(f32, dtype="<f4")
    w = {}
    for m in re.finditer(r'"([^"]+)" = \{ offset = (\d+), shape = \[([\d, ]+)\] \}', toml.read_text()):
        shape = [int(s) for s in m.group(3).split(",")]
        off = int(m.group(2))
        w[m.group(1)] = raw[off:off + int(np.prod(shape))].reshape(shape)
    return w


def program(L: int, ts: dict):
    import coremltools as ct
    from coremltools.converters.mil import Builder as mb

    @mb.program(input_specs=[mb.TensorSpec((1, D, 1, L)), mb.TensorSpec((1, 32, 1, L)), mb.TensorSpec((1, 32, 1, L)),
                             mb.TensorSpec((L, L)), mb.TensorSpec((L, L))], opset_version=ct.target.macOS15)
    def prog(x0, cs, sn, mg, ml):
        x = mb.cast(x=x0, dtype="fp16")
        cs = mb.reshape(x=mb.cast(x=cs, dtype="fp16"), shape=[1, 1, 32, L])
        sn = mb.reshape(x=mb.cast(x=sn, dtype="fp16"), shape=[1, 1, 32, L])
        mg, ml = mb.cast(x=mg, dtype="fp16"), mb.cast(x=ml, dtype="fp16")

        def ln(t, g, b=None):
            return mb.layer_norm(x=t, axes=[1], gamma=ts[g], beta=ts[b] if b else None, epsilon=np.float16(EPS))

        def conv(t, wname):
            W = ts[wname]
            return mb.conv(x=t, weight=W.reshape(W.shape[0], W.shape[1], 1, 1))

        def rope(t):                      # t [1, 256, 1, L]: row f turns by angle cs/sn[f % 32]
            return mb.reshape(x=t, shape=[1, 8, 32, L])

        for l in range(8):
            a = x if l == 0 else ln(x, f"ln_attn{l}")
            y = conv(a, f"wqkv{l}")                                          # [1, 1280, 1, L]
            q, qr, k, kr, v = (mb.slice_by_size(x=y, begin=[0, i * 256, 0, 0], size=[1, 256, 1, L]) for i in range(5))
            q = mb.add(x=mb.mul(x=rope(q), y=cs), y=mb.mul(x=rope(qr), y=sn))   # [1, 8, 32, L]
            k = mb.add(x=mb.mul(x=rope(k), y=cs), y=mb.mul(x=rope(kr), y=sn))
            q, k, v = (mb.reshape(x=t, shape=[4, 64, L]) for t in (q, k, v))
            s = mb.matmul(x=k, y=q, transpose_x=True)                        # [4, key, query]
            s = mb.softmax(x=mb.add(x=s, y=ml if l in LOCAL else mg), axis=1)
            o = mb.reshape(x=mb.matmul(x=v, y=s), shape=[1, D, 1, L])        # [4, 64, query]
            x = mb.add(x=x, y=conv(o, f"wo{l}"))
            gu = conv(ln(x, f"ln_mlp{l}"), f"wi{l}")                         # [1, 768, 1, L]
            g = mb.gelu(x=mb.slice_by_size(x=gu, begin=[0, 0, 0, 0], size=[1, 384, 1, L]), mode="EXACT")
            u = mb.slice_by_size(x=gu, begin=[0, 384, 0, 0], size=[1, 384, 1, L])
            x = mb.add(x=x, y=conv(mb.mul(x=g, y=u), f"wmo{l}"))
            if l == 6:
                x = ln(x, "ln_final")
        return mb.cast(x=ln(x, "ln_head", "ln_head_b"), dtype="fp32", name="h")

    return prog


def blobs(path: Path) -> list:
    """The MIL weight file (storage v2): a 64-byte header (count, version), then per blob a 64-byte metadata record
    (sentinel 0xDEADBEEF, dtype, size in bytes, data offset) and its data, 64-byte aligned. -> [(meta, data, size)]"""
    b = path.read_bytes()
    count, version = np.frombuffer(b[:8], "<u4")
    if version != 2:
        raise SystemExit(f"{path}: weight file version {version}, expected 2")
    out, at = [], 64
    for _ in range(count):
        sentinel, dtype = np.frombuffer(b[at:at + 8], "<u4")
        size, off = (int(v) for v in np.frombuffer(b[at + 8:at + 24], "<u8"))
        if sentinel != 0xDEADBEEF:
            raise SystemExit(f"{path}: no blob sentinel at {at}")
        out.append((at, off, size, int(dtype), b[off:off + size]))
        at = (off + size + 63) // 64 * 64
    if at != len(b):
        raise SystemExit(f"{path}: {len(b) - at} bytes after the last blob")
    return out


def main(argv):
    import coremltools as ct
    golden, out = Path(argv[1]), Path(argv[2])
    ts_list = tensors(load(golden / "weights.f32", golden / "weights.toml"))
    ts = dict(ts_list)
    shutil.rmtree(out, ignore_errors=True)
    (out / "fn").mkdir(parents=True)
    desc = None
    for L in BUCKETS:
        m = ct.convert(program(L, ts), convert_to="mlprogram", minimum_deployment_target=ct.target.macOS15,
                       compute_precision=ct.precision.FLOAT16, compute_units=ct.ComputeUnit.CPU_AND_NE)
        p = out / "fn" / f"L{L}.mlpackage"
        m.save(str(p))
        if desc is None:
            desc = ct.utils.MultiFunctionDescriptor()
        desc.add_function(str(p), src_function_name="main", target_function_name=f"L{L}")
    desc.default_function_name = f"L{BUCKETS[0]}"
    pkg = out / "pkg"
    ct.utils.save_multifunction(desc, str(out / "mayaz_ane.mlpackage"))
    (out / "mayaz_ane.mlpackage").rename(pkg)
    shutil.rmtree(out / "fn")
    wfile = next(pkg.rglob("weight.bin"))
    # name every blob by its canonical tensor (fp16 bytes); a blob that is none of them is an unexpected graph rewrite
    index = {}
    for i, (n, a) in enumerate(ts_list):
        index.setdefault(a.tobytes(), i)
    lines = []
    for meta, off, size, dtype, data in blobs(wfile):
        i = index.get(data)
        if i is None:
            raise SystemExit(f"blob at {meta} ({size} bytes, dtype {dtype}) is no canonical tensor: a graph pass rewrote "
                             f"a weight; mayaz_npu_open could not write it")
        lines.append(f"blob {meta} {off} {i} {size // 2} {dtype}")
    used = {int(l.split()[3]) for l in lines}
    missing = [ts_list[i][0] for i in range(len(ts_list)) if i not in used]
    if missing:
        raise SystemExit(f"tensors with no blob: {missing}")
    rel = wfile.relative_to(pkg)
    (out / "graph.txt").write_text(f"buckets {' '.join(map(str, BUCKETS))}\nweights {rel} {wfile.stat().st_size} "
                                   f"{len(lines)}\n" + "\n".join(lines) + "\n")
    (out / "weight.bin").write_bytes(wfile.read_bytes())    # the build's cross-check of ane_weights
    wfile.unlink()
    print(f"{len(BUCKETS)} functions ({', '.join(f'L{L}' for L in BUCKETS)}), {len(lines)} blobs, "
          f"{(out / 'weight.bin').stat().st_size / 1e6:.1f} MB of fp16 weights (not shipped)")


if __name__ == "__main__":
    main(sys.argv)
