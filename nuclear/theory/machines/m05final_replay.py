"""M05-final audit, item 1: full replay of upstream M05 at 03af72a and diff against
the author's trefoil_05_Output.txt. Ours, not Binyamin's.

Runs the author's `main()` unmodified. The only addition is a recording wrapper on
the module object around `su4_proj_alphasq` and `candidate_architectures`, so the
whole tournament board (every architecture x scale x grid the code evaluates) is
saved. The wrapper calls the original function and returns its result unchanged.

Usage: ilk-python nuclear/theory/machines/m05final_replay.py OUTDIR
Writes OUTDIR/m05final-run.txt (stdout), OUTDIR/m05final-replay.json (board, timing,
diff summary).
"""

import contextlib
import difflib
import io
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m05final_common import OUT_PATH, env_info, load_m05, peak_rss_mib  # noqa: E402


class Tee(io.TextIOBase):
    def __init__(self, *s):
        self.s = s

    def write(self, x):
        for s in self.s:
            s.write(x)
        return len(x)

    def flush(self):
        for s in self.s:
            s.flush()


def wrap79(text):
    out = []
    for ln in text.splitlines():
        if not ln:
            out.append(ln)
            continue
        for i in range(0, len(ln), 79):
            out.append(ln[i:i + 79])
    return out


def main():
    outdir = sys.argv[1]
    os.makedirs(outdir, exist_ok=True)
    t_all = time.time()
    m05 = load_m05()
    grid_names = {}
    for nm, args in (("euler(3,3,3)", (3, 3, 3)), ("euler(6,5,6)", (6, 5, 6)), ("euler(6,6,6)", (6, 6, 6))):
        grid_names[len(m05.euler_grid_o3(*args)[0])] = nm
    grid_names[48] = "O_h(48)"

    board = []
    cur = {"arch": None, "sc": None}
    orig_cand = m05.candidate_architectures
    orig_su4 = m05.su4_proj_alphasq
    orig_prep = m05.prep_su4_cfg
    tags = {}

    def prep(eng, centers_raw, b_w=1.43):
        cfg = orig_prep(eng, centers_raw, b_w)
        tags[id(cfg)] = (cur["arch"], cur["sc"], cfg)   # keep cfg alive so id() stays unique
        return cfg

    def cand(na):
        lst = orig_cand(na)
        wrapped = []
        for lbl, fn in lst:
            def mk(lbl=lbl, fn=fn):
                def b(s):
                    cur["arch"], cur["sc"] = lbl, float(s)
                    return fn(s)
                return b
            wrapped.append((lbl, mk()))
        return wrapped

    def su4(eng, ie, cfg_u, cfg_v, rm_all, w0_all):
        t0 = time.time()
        r = orig_su4(eng, ie, cfg_u, cfg_v, rm_all, w0_all)
        n, hc3, hl, rr, nrep = r
        arch, sc, _ = tags.get(id(cfg_u), (None, None, None))
        board.append({"na": len(cfg_u[0]), "arch": arch, "sc": sc,
                      "diag": cfg_u is cfg_v, "grid": grid_names.get(len(rm_all), str(len(rm_all))),
                      "n_rot": len(rm_all), "E_C3": hc3 / n, "E_LOCV4": hl / n,
                      "r2": rr / n, "reps": nrep, "s": round(time.time() - t0, 3)})
        return r

    m05.candidate_architectures = cand
    m05.su4_proj_alphasq = su4
    m05.prep_su4_cfg = prep

    buf = io.StringIO()
    t0 = time.time()
    with contextlib.redirect_stdout(Tee(buf, sys.__stdout__)):
        m05.main()
    wall_main = time.time() - t0
    text = buf.getvalue()
    with open(os.path.join(outdir, "m05final-run.txt"), "w") as fh:
        fh.write(text)

    ours = wrap79(text)
    with open(OUT_PATH) as fh:
        theirs = fh.read().splitlines()
    # drop trailing exit-code lines of the author's IDE capture
    theirs = [ln for ln in theirs if "Process exited" not in ln]
    while theirs and not theirs[-1].strip():
        theirs.pop()
    while ours and not ours[-1].strip():
        ours.pop()
    diff = list(difflib.unified_diff(theirs, ours, "author trefoil_05_Output.txt", "ours (rewrapped @79)",
                                     lineterm="", n=0))
    changed = [d for d in diff if d[:1] in "+-" and not d.startswith(("+++", "---"))]
    res = {"env": env_info(), "wall_main_s": round(wall_main, 2), "wall_total_s": round(time.time() - t_all, 2),
           "peak_rss_MiB": round(peak_rss_mib(), 1), "diff_lines": changed, "board": board,
           "winners": {str(k): v.tolist() for k, v in m05._TOURNAMENT_WINNERS.items()}}
    with open(os.path.join(outdir, "m05final-replay.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    print(f"\n[audit] wall {wall_main:.1f} s, peak RSS {res['peak_rss_MiB']} MiB, "
          f"{len(changed)} differing lines vs author output", file=sys.__stdout__)
    for d in changed:
        print("   ", d, file=sys.__stdout__)


if __name__ == "__main__":
    main()
