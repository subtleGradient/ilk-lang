#!/usr/bin/env python3
"""vectors: arenas and the bytes React's own encoder writes for them, for checks that can't run React themselves (the
browser check, ref/wasm/browser.mjs). Uses conform's values (its hand cases and its generator) and React through
ref/react/encode.mjs (server.edge, production), so the expected bytes are React's, not the reference's.

    python3 ref/wasm/vectors.py COUNT SEED OUT.json     -> {"react": ..., "seed": ..., "vectors": [[arena b64, react b64], ...]}
"""
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import conform as C  # noqa: E402
import flight_ref as F  # noqa: E402


def main():
    count, seed, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    vals = C.hand() + C.gen(seed, count)
    arenas = [base64.b64encode(F.arena(v)).decode() for v in vals]
    react = C.run_node(["encode.mjs", "edge"], ("\n".join(arenas) + "\n").encode(), True).decode().split()
    assert len(react) == len(arenas)
    Path(out).write_text(json.dumps({"react": "19.3.0-canary-b5cdbc46-20261210 server.edge", "seed": seed, "hand": len(C.hand()),
                                     "vectors": [[a, r] for a, r in zip(arenas, react)]}))
    print(f"{out}: {len(arenas)} vectors")


if __name__ == "__main__":
    main()
