"""Golden reference for the MayaZ-17M decision primitive (language-independent).

Renders the 22 upstream fixture items with the upstream renderer, runs the fp32 ONNX graph in onnxruntime
(1 thread, CPU) and writes:
  golden/items.jsonl   one line per item: rendered ids/positions/segments/spans, logits, temperature, probs, gold
  golden/taps.npz      intermediate tensors for item 0 (embedding norm, every layer, head, q, v, einsum)

Run:  .venv-ref/bin/python -I ref/golden.py   (from proto/)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROTO = HERE.parent
sys.path.insert(0, str(PROTO / "refs" / "mayaz-src" / "src"))

import numpy as np  # noqa: E402
import onnx  # noqa: E402
import onnxruntime as ort  # noqa: E402

from mayaz.model.render import TextEncoder, collate, render_item  # noqa: E402
from mayaz.runtime import softmax, temperature_for  # noqa: E402

sys.path.insert(0, str(PROTO))
import mayaz_paths  # noqa: E402

MODEL = mayaz_paths.model_dir()          # $MAYAZ_MODEL_DIR, then /var/lib/shared-models/decision/MayaZ-17M
FIXTURES = PROTO / "refs" / "mayaz-src" / "tests" / "fixtures" / "items.jsonl"
OUT = PROTO / "golden"

TAPS = ["/encoder/embeddings/norm/LayerNormalization_output_0",
        *[f"/encoder/layers.{i}/Add_1_output_0" for i in range(7)],
        "/head_layer/Add_1_output_0", "/head_norm/LayerNormalization_output_0",
        "/norm_q/LayerNormalization_output_0", "/norm_v/LayerNormalization_output_0", "/Einsum_output_0"]


def session(taps: bool) -> ort.InferenceSession:
    so = ort.SessionOptions()
    so.intra_op_num_threads = 1
    so.inter_op_num_threads = 1
    so.log_severity_level = 3
    if not taps:
        return ort.InferenceSession(str(MODEL / "mayaz_fp32.onnx"), so, providers=["CPUExecutionProvider"])
    m = onnx.load(str(MODEL / "mayaz_fp32.onnx"))
    have = {o.name for o in m.graph.output}
    for t in TAPS:
        if t not in have:
            m.graph.output.append(onnx.helper.make_empty_tensor_value_info(t))
    so.graph_optimization_level = ort.GraphOptimizationLevel.ORT_DISABLE_ALL  # keep tapped nodes intact
    return ort.InferenceSession(m.SerializeToString(), so, providers=["CPUExecutionProvider"])


def main() -> None:
    OUT.mkdir(exist_ok=True)
    tok = TextEncoder(MODEL / "tokenizer.json")
    temps = json.loads((MODEL / "temperatures.json").read_text())
    items = [json.loads(l) for l in FIXTURES.read_text().splitlines() if l.strip()]
    s = session(taps=False)
    lines, hits = [], 0
    for it in items:
        if len(it["options"]) > 64:
            continue  # tournament territory; the primitive is one pass
        r = render_item(it, tok)
        feed = collate([r], tok.pad_id)
        z = s.run(["logits"], feed)[0][0]
        t = temperature_for(temps, it["type"], len(z))
        p = softmax(z.astype(np.float64), t)
        keys = [o["key"] for o in it["options"]]
        hits += keys[int(np.argmax(p))] == it.get("gold")
        lines.append({"id": it["id"], "type": it["type"], "k": len(z), "n": len(r.input_ids),
                      "input_ids": r.input_ids, "position_ids": r.position_ids, "segment_ids": r.segment_ids,
                      "q_start": r.q_start, "q_end": r.q_end, "opt_start": r.opt_start, "opt_end": r.opt_end,
                      "logits": z.tolist(), "temperature": t, "probs": p.tolist(), "keys": keys,
                      "gold": it.get("gold"), "item": it})
    (OUT / "items.jsonl").write_text("".join(json.dumps(l, ensure_ascii=False) + "\n" for l in lines))
    # taps for item 0
    r = render_item(items[0], tok)
    feed = collate([r], tok.pad_id)
    st = session(taps=True)
    vals = st.run(TAPS + ["logits"], feed)
    np.savez(OUT / "taps.npz", **{k.strip("/").replace("/", "."): v for k, v in zip(TAPS + ["logits"], vals)},
             **{f"in.{k}": v for k, v in feed.items()})
    tapped = vals[-1][0]
    plain = np.asarray(lines[0]["logits"], np.float32)
    print(f"{len(lines)} items (of {len(items)}), argmax == gold on {hits}; tokens per item "
          f"{min(l['n'] for l in lines)}..{max(l['n'] for l in lines)}; options {min(l['k'] for l in lines)}.."
          f"{max(l['k'] for l in lines)}; tapped vs optimized logits max |d| {np.abs(tapped - plain).max():.2e}")


if __name__ == "__main__":
    main()
