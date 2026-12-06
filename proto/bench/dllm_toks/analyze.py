#!/usr/bin/env python3
"""What-if numbers from trace.py's full per-step traces (task-dllm-max-tokens-per-second). No model, no machine load.

    python3 analyze.py TRACES.npz

Per golden generation:
- runner-up hit: how often step t commits exactly the (position, token) that ranked second at step t-1 in the same
  block (an exact speculative "next commit" guess: the batch-of-2 / two-engine pipeline idea);
- settle lead: for each committed position, how many steps before its commit its top-1 already equalled the
  committed token and never changed again (how early the answer is known; the room an exact early-commit or a
  cached step has);
- confident positions: masked positions per step with conf >= 0.9 (what a confidence-threshold sampler could commit
  at once; a CONTRACT change, and the canvas would differ after the first multi-commit);
- tail: tokens after the first <|im_end|> / <|endoftext|> (151645 / 151643).
"""
from __future__ import annotations

import sys

import numpy as np

EOS = {151645, 151643}


def main(path):
    z = np.load(path)
    gids = sorted({k.split("/")[0] for k in z.files})
    tot = {"hit": 0, "n": 0, "lead": [], "conf9": [], "steps": 0}
    print(f"{'id':12s} {'steps':>5s} {'runner-up hit':>13s} {'settle lead median/mean':>24s} "
          f"{'conf>=.9 per step':>18s} {'tail after EOS':>14s}")
    for g in gids:
        top, conf, commit, x, P = z[g + "/top"], z[g + "/conf"], z[g + "/commit"], z[g + "/x"], int(z[g + "/P"])
        S, bs = top.shape
        hit = n = 0
        for t in range(1, S):
            if (commit[t] - P) // bs != (commit[t - 1] - P) // bs:
                continue                                    # new block: no guess from the previous step
            c = np.where(top[t - 1] >= 0, conf[t - 1], -np.inf)
            order = np.argsort(-c, kind="stable")
            ru = order[1] if c[order[1]] > -np.inf else -1
            lo = P + ((commit[t - 1] - P) // bs) * bs
            n += 1
            hit += int(ru >= 0 and lo + ru == commit[t] and top[t - 1][ru] == x[commit[t]])
        leads = []
        for t in range(S):
            p = commit[t]
            col = p - (P + ((p - P) // bs) * bs)
            b0 = t - t % 64 if bs == 64 else t                # first step of this block (steps == tokens here)
            s = t
            while s - 1 >= b0 and top[s - 1][col] == x[p]:
                s -= 1
            leads.append(t - s)
        c9 = [(conf[t][top[t] >= 0] >= 0.9).sum() for t in range(S)]
        ans = x[P:]
        e = next((i for i, v in enumerate(ans) if int(v) in EOS), len(ans))
        print(f"{g:12s} {S:5d} {hit:6d}/{n:<6d} {np.median(leads):10.0f} / {np.mean(leads):6.1f} "
              f"{np.mean(c9):18.1f} {len(ans) - e:8d} of {len(ans)}")
        tot["hit"] += hit; tot["n"] += n; tot["lead"] += leads; tot["conf9"] += c9; tot["steps"] += S
    print(f"{'all':12s} {tot['steps']:5d} {tot['hit']:6d}/{tot['n']:<6d} {np.median(tot['lead']):10.0f} / "
          f"{np.mean(tot['lead']):6.1f} {np.mean(tot['conf9']):18.1f}")


if __name__ == "__main__":
    main(sys.argv[1])
