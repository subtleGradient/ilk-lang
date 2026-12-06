"""Write golden/items.jsonl as golden/items.bin for bench.c (int32 counts and arrays, float32 reference logits)."""
import json
import struct
from pathlib import Path

G = Path(__file__).resolve().parent.parent / "golden"
items = [json.loads(l) for l in (G / "items.jsonl").read_text().splitlines()]
with open(G / "items.bin", "wb") as f:
    f.write(struct.pack("<i", len(items)))
    for it in items:
        f.write(it["id"].encode().ljust(32, b"\0"))
        f.write(struct.pack("<4i", it["n"], it["k"], it["q_start"], it["q_end"]))
        for key in ("input_ids", "position_ids", "segment_ids"):
            f.write(struct.pack(f"<{it['n']}i", *it[key]))
        for key in ("opt_start", "opt_end"):
            f.write(struct.pack(f"<{it['k']}i", *it[key]))
        f.write(struct.pack(f"<{it['k']}f", *it["logits"]))
print(f"wrote {G / 'items.bin'}: {len(items)} items")
