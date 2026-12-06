"""Attack: decide depends on what earlier calls left in the arena.

embed writes xT[:, :L] and rope_gather writes cs/sn[:, :L] only; the padding columns L..Lp-1 keep whatever the
previous decision (with a different Lp, hence a different arena layout) left at those addresses. Layer 0 has no
LayerNorm, so stale padding columns go straight into the q/k/v gemm. If a stale value is -inf (the bg/bl masks of
an earlier, smaller call), k for the padding key becomes non-finite, the masked score -inf + NaN is NaN, and the
column softmax (NEON fmax propagates NaN) poisons every real query.

Run: ../.venv-ref/bin/python -I attack_arena.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import counsel_common as cc

items = {it["id"]: it for it in cc.items()}


def fresh(ident):
    m = cc.model()
    z = m.logits(items[ident])
    m.close()
    return z


def after(prev, ident):
    m = cc.model()
    for p in prev:
        m.logits(items[p])
    z = m.logits(items[ident])
    m.close()
    return z


print("item ids: n tokens / Lp")
for k in ("synthetic/004", "synthetic/020", "synthetic/018", "synthetic/009"):
    it = items[k]
    print(f"  {k}: n={it['n']} Lp={cc.ceil32(it['n'])} K={it['k']}")

ref = np.asarray(items["synthetic/020"]["logits"])
z0 = fresh("synthetic/020")
z1 = after(["synthetic/004"], "synthetic/020")
print("\nsynthetic/020 on a fresh handle      :", z0, " max|dlogit| vs onnx", float(np.abs(z0 - ref).max()))
print("synthetic/020 after synthetic/004    :", z1)
print("finite:", bool(np.isfinite(z1).all()))

# a sweep: every (earlier, later) golden pair, each on its own fresh handle
fresh_z = {k: fresh(k) for k in items}
bad, nan_pairs = [], []
for a in items:
    for b in items:
        if a == b:
            continue
        z = after([a], b)
        if not np.array_equal(z, fresh_z[b]):
            fin = bool(np.isfinite(z).all())
            bad.append((a, b, fin, float(np.abs(z - fresh_z[b]).max()) if fin else float("nan")))
            if not fin:
                nan_pairs.append((a, b))
n_pairs = len(items) * (len(items) - 1)
print(f"\npairs (a then b, fresh handle each) whose b logits differ from b on a fresh handle: {len(bad)} of {n_pairs}")
print(f"  of which non-finite (NaN): {len(nan_pairs)}; finite-but-different: {len(bad) - len(nan_pairs)}")
for a, b, fin, d in bad[:12]:
    print(f"  {items[a]['n']:4d} tok (Lp {cc.ceil32(items[a]['n']):4d}) {a} -> {items[b]['n']:4d} tok (Lp {cc.ceil32(items[b]['n']):4d}) {b}: finite={fin} max|diff|={d}")

# stickiness: once poisoned, does the handle recover?
m = cc.model()
m.logits(items["synthetic/004"])
m.logits(items["synthetic/020"])
seq = [k for k in items]
after_poison = [(k, bool(np.isfinite(m.logits(items[k])).all())) for k in seq]
m.close()
print(f"\nafter 004 -> 020 on one handle, then the 22 golden items in file order: "
      f"{sum(not f for _, f in after_poison)} of 22 non-finite")
print("  ", [k.split('/')[1] for k, f in after_poison if not f])

# the text-level API a caller uses: a tiny decision, then a long one, on the same Model
from attack_decide import prose  # noqa: E402

m = cc.model()
small = m.decide("choice", "ok", "Which?", [("a", None), ("b", None)])
big_args = ("choice", prose(3000, 1), "Which team should own the follow-up?",
            [("ops", "the operations team"), ("finance", "the finance team"), ("legal", None)])
big = m.decide(*big_args)
m.close()
m = cc.model()
big_fresh = m.decide(*big_args)
m.close()
print(f"\nModel.decide on one handle: small -> {small['choice']} {small['probabilities']}")
print(f"  then long state      -> choice {big['choice']!r}, probabilities {big['probabilities']}, confidence {big['confidence']}")
print(f"  long state, fresh    -> choice {big_fresh['choice']!r}, probabilities {big_fresh['probabilities']}")

# the checker's own order (file order, one handle) stays clean: that is why the ledger never saw it
m = cc.model()
ok = [bool(np.isfinite(m.logits(items[k])).all()) for k in seq]
m.close()
print(f"golden file order on one handle (what golden_check does): {sum(ok)} of 22 finite")
