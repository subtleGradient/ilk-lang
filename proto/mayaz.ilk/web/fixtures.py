"""Text-level fixtures for the browser tests, from the same reference as golden/items.jsonl: the upstream renderer and
tokenizer (tokenizers 0.23) and the fp32 ONNX graph under onnxruntime (1 thread, CPU).

    proto/.venv-ref/bin/python -I proto/mayaz.ilk/web/fixtures.py      -> proto/mayaz.ilk/web/fixtures/text.json

- tokenize: strings that exercise NFC, byte-level BPE, whitespace runs, added and special tokens -> Python ids
- decide: text decisions (type, state, question, options) -> rendered row, logits, final probabilities (the
  tournament for lists over 64 options, onnxruntime as its score function)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

WEB = Path(__file__).resolve().parent
PROTO = WEB.parents[1]
sys.path.insert(0, str(PROTO / "refs" / "mayaz-src" / "src"))
sys.path.insert(0, str(PROTO / "ref"))

import numpy as np  # noqa: E402

from golden import MODEL, session  # noqa: E402
from mayaz.model.render import TextEncoder, collate, render_item  # noqa: E402
from mayaz.model.tournament import tournament  # noqa: E402
from mayaz.runtime import softmax, temperature_for  # noqa: E402
from mayaz.text import option_text  # noqa: E402

TOKENIZE = [
    "Customer says the invoice total is wrong after the plan upgrade; they were charged twice.",
    "  leading and trailing spaces  ", "tabs\tand\nnewlines\r\n and   runs     of        spaces",
    "Café naïve coöperate — “quotes” ‘single’ … ½ ﬁ ligature, é combining (NFC)",
    "emoji 🙂👍🏽 and CJK 漢字かな한국어, Arabic العربية, Hindi हिन्दी",
    "special-looking [CLS] [SEP] [PAD] [MASK] [UNK] [unused0] [unused1] [unused12] text",
    "<OPT> </OPT> <|padding|> |||IP_ADDRESS||| |||EMAIL_ADDRESS|||",
    "code: def f(x):\n    return x**2  # ok\n\tif a != b && c >= 10: print('y')",
    "numbers 3.14159 1,000,000 2026-12-06 0x1F 1e-4 -42",
    "contractions: it's they're we've I'm you'll he'd DON'T",
    "", " ", " nbsp thin　ideographic",
    "a" * 300, "x y " * 200,
]

DECIDE = [
    ("choice", "Customer says the invoice total is wrong after the plan upgrade; they were charged twice.",
     "Which team should handle this ticket?",
     [("billing", "charges, invoices, refunds"), ("technical", "bugs, outages, integrations"),
      ("sales", "upgrades, quotes, new contracts"), ("security", "account takeover, suspicious access")]),
    ("noul", "All 412 tests pass and the changelog is written.", "Is it safe to tag the release?",
     [("true", None), ("false", None)]),
    ("score", "The reply was polite but missed the customer's actual question about refunds.",
     "Rate the support reply from 0 (useless) to 4 (perfect).",
     [(str(i), None) for i in range(5)]),
    ("choice", {"ticket": "Login page shows 500 after deploy", "severity": "high", "users_affected": 1200},
     "Which runbook applies?", [("rollbackDeploy", "revert the last release"), ("scale_up", "add capacity"),
                                ("rotate-keys", None), ("noAction", "monitor only")]),
    ("choice", "The shipment from the Lyon warehouse is stuck at customs; paperwork lists the wrong HS code.",
     "Which category is this?", [(f"category_{i:02d}", f"topic number {i}") for i in range(70)]),
]


def main() -> None:
    tok = TextEncoder(MODEL / "tokenizer.json")
    temps = json.loads((MODEL / "temperatures.json").read_text())
    s = session(taps=False)
    out = {"about": __doc__.split("\n\n")[0], "tokenize": [], "decide": []}
    for text in TOKENIZE:
        out["tokenize"].append({"text": text, "ids": tok.ids(text)})
    for qtype, state, question, options in DECIDE:
        item = {"type": qtype, "state": state, "question": question,
                "options": [{"key": k, "text": option_text(qtype, k, d)} for k, d in options]}
        by = {o["key"]: o for o in item["options"]}
        rows = []

        def score(sub):
            r = render_item({**item, "options": [by[k] for k in sub]}, tok)
            z = s.run(["logits"], collate([r], tok.pad_id))[0][0]
            rows.append({"keys": list(sub), "n": len(r.input_ids), "input_ids": r.input_ids,
                         "position_ids": r.position_ids, "segment_ids": r.segment_ids, "q_start": r.q_start,
                         "q_end": r.q_end, "opt_start": r.opt_start, "opt_end": r.opt_end, "logits": z.tolist()})
            return softmax(z.astype(np.float64), temperature_for(temps, qtype, len(z)))

        keys = list(by)
        p = tournament(keys, score, direct_max=64)
        out["decide"].append({"type": qtype, "state": state, "question": question,
                              "options": [[k, d] for k, d in options], "rows": rows,
                              "probabilities": p.tolist(), "choice": keys[int(np.argmax(p))]})
    (WEB / "fixtures").mkdir(exist_ok=True)
    (WEB / "fixtures" / "text.json").write_text(json.dumps(out, ensure_ascii=False) + "\n")
    print(f"{len(out['tokenize'])} tokenizer cases, {len(out['decide'])} decisions "
          f"({sum(len(d['rows']) for d in out['decide'])} rows)")


if __name__ == "__main__":
    main()
