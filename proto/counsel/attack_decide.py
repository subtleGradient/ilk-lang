"""Attack 2: the whole decision (ilk_decide via the frozen mayaz_ctypes boundary) against onnxruntime 1.32 fp32 on
NEW items rendered with the upstream renderer. Every item runs on a FRESH handle (the arena finding is separate),
then the same items run back to back on ONE handle in a shuffled order, the way a server would call it.

Run: taskset -c 5 ../.venv-ref/bin/python -I attack_decide.py
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import counsel_common as cc

rnd = random.Random(7)
WORDS = ("ledger invoice pallet scanner dock overtime shipment carrier refund audit margin quota vendor contract "
         "renewal backlog escalation outage latency rollback deploy cache replica shard index quorum lease token "
         "budget forecast churn cohort funnel signup trial upgrade downgrade").split()


def prose(n_words, seed):
    r = random.Random(seed)
    out = []
    for i in range(n_words):
        w = r.choice(WORDS)
        out.append(w + ("." if r.random() < 0.08 else ","if r.random() < 0.05 else ""))
    return " ".join(out)


ITEMS = []


def add(name, qtype, state, question, options, note=""):
    ITEMS.append({"name": name, "type": qtype, "state": state, "question": question, "options": options, "note": note})


add("long_state_512", "choice", prose(3000, 1), "Which team should own the follow-up?",
    [("ops", "the operations team"), ("finance", "the finance team"), ("legal", None)], "state cut to fit 512 positions")
add("long_state_512_noul", "noul", prose(3000, 2), "Is the rollout safe to continue?", [("true", None), ("false", None)])
add("k64_described", "choice", prose(60, 3), "Which category fits best?",
    [(f"cat_{i:02d}", prose(6 + i % 9, 100 + i)) for i in range(64)], "64 options")
add("k64_short", "choice", "route this ticket", "Which queue?", [(f"q{i}", None) for i in range(64)], "64 one-token-ish options")
add("k64_long_opts", "choice", prose(400, 4), "Pick one.",
    [(f"o{i}", prose(60, 200 + i)) for i in range(64)], "64 options at the opt_min cap")
add("near_1536", "choice", prose(600, 5), "Which plan should we adopt for the next quarter?",
    [(f"plan_{i}", prose(70, 300 + i)) for i in range(30)], "aims at max_tokens 1536")
add("near_1536_b", "score", prose(900, 6), "Rate the risk.",
    [(str(i), prose(80, 400 + i)) for i in range(29)], "aims at max_tokens 1536")
add("empty_question", "choice", prose(40, 7), "", [("yes", None), ("no", None), ("maybe", None)], "q tokens 0: qs == qe")
add("question_punct", "choice", prose(40, 8), "?", [("yes", None), ("no", None)])
add("json_state", "choice", {"user": {"id": 42, "plan": "pro", "flags": ["beta", "eu"], "spend": [12.5, 0, 99.99]},
                             "events": [{"t": "2026-12-01T03:12:00Z", "kind": "login", "geo": "NZ"},
                                        {"t": "2026-12-01T03:16:00Z", "kind": "export", "rows": 10432}],
                             "note": None, "ok": False},
    "What should happen to this account?", [("lock", "lock and notify"), ("watch", "keep watching"), ("ignore", None)])
add("unicode", "choice", "Ünïcödé: 東京の倉庫で出荷が遅れています 🚚📦. مرحبا بالعالم. é́ z‍w‍j. 𝔘𝔫𝔦𝔠𝔬𝔡𝔢 ﷽",
    "どのチームが対応すべきですか？ 🤔", [("物流", "倉庫チーム 📦"), ("finance", "équipe financière"), ("العربية", "فريق الدعم")])
add("one_option", "choice", prose(50, 9), "Which one?", [("only", "the only option")], "K = 1 (called below the tournament)")
add("duplicated", "noul", prose(50, 10), "Does the claim hold?", [("true", "Yes."), ("false", "Yes.")], "two identical option texts")
add("duplicated_k5", "score", prose(30, 11), "Rate it.", [(str(i), "same text for all") for i in range(5)], "five identical option texts")
add("special_tokens_in_text", "choice", "[CLS] [SEP] [unused0] hello [unused1] [PAD] [MASK]", "[SEP]?",
    [("a", "[unused0] x [unused1]"), ("b", "[CLS]")], "added-token strings in user text")
add("empty_state", "choice", "", "Which?", [("a", None), ("b", None)], "state empty")
add("whitespace_state", "choice", "   \n\t  ", "Which?", [("a", None), ("b", None)])


def main():
    tok = cc.encoder()
    sess = cc.onnx_session()
    rows = []
    rendered = []
    for it in ITEMS:
        r = cc.render(it, tok)
        L, K = len(r.input_ids), len(r.opt_start)
        args = (r.input_ids, r.position_ids, r.segment_ids, r.q_start, r.q_end, r.opt_start, r.opt_end)
        m = cc.model()
        z = m.logits_raw(*args).astype(np.float64)
        m.close()
        o = cc.onnx_logits(sess, *args).astype(np.float64)
        s = cc.spec_logits(*args)
        rendered.append((it["name"], args, o))
        d = float(np.abs(z - o).max())
        rows.append(dict(name=it["name"], L=L, Lp=cc.ceil32(L), K=K, maxpos=max(r.position_ids), qs=r.q_start, qe=r.q_end,
                         d_onnx=d, d_spec=float(np.abs(z - s).max()), onnx_spec=float(np.abs(o - s).max()),
                         flip=int(np.argmax(z) != np.argmax(o)), finite=bool(np.isfinite(z).all()), note=it["note"],
                         z=z.tolist()[:6], onnx=o.tolist()[:6]))
        print(f"{it['name']:24s} L={L:5d} Lp={cc.ceil32(L):5d} K={K:3d} maxpos={max(r.position_ids):3d} "
              f"|z-onnx|={d:.2e} |z-spec|={rows[-1]['d_spec']:.2e} |onnx-spec|={rows[-1]['onnx_spec']:.2e} "
              f"flip={rows[-1]['flip']} finite={rows[-1]['finite']}", flush=True)
    dup = [r for r in rows if r["name"].startswith("duplicated")]
    for r in dup:
        print(f"  {r['name']}: decide logits {r['z']}  onnx {r['onnx']}")
    worst = max(rows, key=lambda r: r["d_onnx"])
    print(f"\nfresh handles: max |dlogit| vs onnxruntime {worst['d_onnx']:.3e} on {worst['name']}; "
          f"argmax flips {sum(r['flip'] for r in rows)}/{len(rows)}; over tol 1e-4: "
          f"{[r['name'] for r in rows if r['d_onnx'] > 1e-4]}")

    # the same items back to back on one handle (a server's life), three shuffled orders
    for trial in range(3):
        order = list(range(len(rendered)))
        random.Random(trial).shuffle(order)
        m = cc.model()
        bad = []
        for i in order:
            name, args, o = rendered[i]
            z = m.logits_raw(*args).astype(np.float64)
            if not np.isfinite(z).all() or np.abs(z - o).max() > 1e-4:
                bad.append((name, "NaN" if not np.isfinite(z).all() else f"{np.abs(z - o).max():.2e}"))
        m.close()
        print(f"one handle, shuffled order {trial}: {len(bad)} of {len(order)} items wrong: {bad}")
    (cc.COUNSEL / "attack_decide.out.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
