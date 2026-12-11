"""golden/mask.onnx: the attention-mask part of the upstream model, on its own, so any host can ask it for a mask.

    MAYAZ_MODEL_DIR=<dir with mayaz_fp32.onnx> python ref/mask_onnx.py          write golden/mask.onnx
    MAYAZ_MODEL_DIR=<dir with mayaz_fp32.onnx> python ref/mask_onnx.py --check  extract again, compare bytes (exit 1: differ)

mayaz_fp32.onnx (67 MB, not in git) builds two additive masks from position_ids and segment_ids and adds them to the
attention scores: one `Where(allowed, 0, -inf)` per layer. This cuts out the nodes behind the first global one and the
first local one, unchanged and with their upstream names (onnx.utils.Extractor; no weights are involved). The result
has inputs position_ids, segment_ids [b, seq] int64 and two f32 outputs [b, 1, seq, seq], global then local.

It is an anchor for bias's formal law (mayaz.ilk/laws/bias.ratify): upstream's own answer for any input, padding
(position 0, segment -1, as refs/mayaz-src render.collate writes it) included, which no golden item contains.
The source file's sha256 is checked here and stored in the result's metadata."""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

import onnx
import onnx.utils

PROTO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROTO))
import mayaz_paths  # noqa: E402

OUT = PROTO / "golden" / "mask.onnx"
SOURCE_SHA = "0a0a9827606a8c095b71fe6bbe609ee95ce15f5d2da692724b8737f298c1375b"   # = refs/mayaz-src/server/app/models.json
OUTPUTS = ["/encoder/layers.0/attn/Where_output_0", "/encoder/layers.1/attn/Where_output_0"]   # global (0), local (1)


def extract() -> bytes:
    src = mayaz_paths.onnx_file()
    data = src.read_bytes()
    if hashlib.sha256(data).hexdigest() != SOURCE_SHA:
        sys.exit(f"{src} is not the pinned mayaz_fp32.onnx")
    model = onnx.load_model_from_string(data)
    producers = {o: n.op_type for n in model.graph.node for o in n.output}
    for name in OUTPUTS:
        assert producers.get(name) == "Where", name
    del model.graph.value_info[:]                      # the export carries none; the extractor wants the outputs' types
    model.graph.value_info.extend(onnx.helper.make_tensor_value_info(n, onnx.TensorProto.FLOAT, ["b", 1, "seq", "seq"])
                                  for n in OUTPUTS)
    sub = onnx.utils.Extractor(model).extract_model(["position_ids", "segment_ids"], OUTPUTS)
    onnx.helper.set_model_props(sub, {"extracted_from": "mayaz_fp32.onnx", "source_sha256": SOURCE_SHA})
    return sub.SerializeToString(deterministic=True)


if __name__ == "__main__":
    got = extract()
    if "--check" in sys.argv:
        same = OUT.is_file() and OUT.read_bytes() == got
        print(f"{OUT.name}: {'identical to' if same else 'DIFFERS from'} a fresh extraction")
        sys.exit(0 if same else 1)
    OUT.write_bytes(got)
    print(f"wrote {OUT} ({len(got)} bytes, sha256 {hashlib.sha256(got).hexdigest()})")
