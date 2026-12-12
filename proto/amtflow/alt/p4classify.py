"""Classify P4 lanes (ALT-PREREG 4.3 marks) so that nothing observed can never pass (task-alt-director-audit).

Verdicts are True (pass), False (fail) or None (undecided). A lane is undecided when it was not admissible, stopped unresolved, or its
frames do not cover the stage at the declared cadence. A texture persists only if it is found at every evidence frame within 1.5 of
where it was last seen (it may move), with |Q| within 0.2 of its prep-end value and energy within 5 %."""
import math

CADENCE = 1.0
NEAR, DQ, DE = 1.5, 0.2, 0.05


def coverage(frames, t0, t1, cadence=CADENCE):
    """True if frames hold one observation per cadence step on [t0, t1] (both ends included), each with a texture list"""
    want = int(round((t1 - t0) / cadence)) + 1
    ts = sorted(round(f["t"] / cadence) for f in frames if t0 - 1e-9 <= f["t"] <= t1 + 1e-9 and "tex" in f)
    return len(ts) == want and ts == list(range(int(round(t0 / cadence)), int(round(t0 / cadence)) + want))


def prep_end(frames, t_prep):
    """the frame at exactly the end of prep, or None"""
    for f in frames:
        if abs(f["t"] - t_prep) < 1e-9 and f.get("stage") == "prep":
            return f
    return None


def persists(x, ev_frames):
    """True / False for one charged texture x (dict Q, E, c) over complete evidence frames (caller checks coverage); never True on an
    empty list"""
    if not ev_frames:
        return None
    ref = x
    for f in ev_frames:
        near = [y for y in f["tex"] if all(map(math.isfinite, y["c"])) and math.dist(y["c"], ref["c"]) < NEAR]
        if not near:
            return False
        y = min(near, key=lambda y: math.dist(y["c"], ref["c"]))
        if not (math.isfinite(y["Q"]) and math.isfinite(y["E"])) or abs(y["Q"] - x["Q"]) > DQ or abs(y["E"] / x["E"] - 1) > DE:
            return False
        ref = y
    return True


def lane(r):
    """the verdicts of one lane"""
    tp, te = r["T_prep"], r["T_prep"] + r["T_ev"]
    v = dict(id=r["id"], N=r["N"], zeta=r["zeta"], A=r["A"], mirror=r["mirror"], admissible=r["admissible"], unresolved=r.get("unresolved"),
             charged_at_start=r.get("charged_at_start", []))
    if not r["admissible"]:
        return dict(v, E1=None, E3=None, RR4_Q=None, why="not admissible (start past the wall)")
    frames = r["frames"]
    pe = prep_end(frames, tp)
    if pe is None:
        return dict(v, E1=None, E3=None, RR4_Q=None, why="no frame at the end of prep")
    charged = [x for x in pe["tex"] if math.isfinite(x["Q"]) and abs(x["Q"]) >= 0.5]
    v.update(E1=bool(charged), charged_at_prep_end=[round(x["Q"], 3) for x in charged])
    ev = [f for f in frames if tp + 1e-9 < f["t"] <= te + 1e-9]
    if r.get("unresolved") is not None or not coverage([pe] + ev, tp, te):
        return dict(v, E3=None, RR4_Q=None, why="evidence stage incomplete (unresolved stop or missing frames)")
    v["E3"] = any(persists(x, ev) for x in charged) if charged else False
    Qs = [f["Q"] for f in [pe] + ev]
    v["RR4_Q"] = (max(Qs) - min(Qs)) <= 0.05
    v["Q_span"] = max(Qs) - min(Qs)
    v["tex_sum_dev"] = max(abs(sum(y["Q"] for y in f["tex"]) - f["Q"]) for f in [pe] + ev)
    return v


def summarise(rows):
    L = [lane(r) for r in rows]
    cnt = lambda k, val: sum(1 for x in L if x.get(k) is val)
    return dict(n=len(L), admissible=sum(x["admissible"] for x in L), charged_at_start=sum(bool(x["charged_at_start"]) for x in L),
                E1=dict(yes=cnt("E1", True), no=cnt("E1", False), undecided=cnt("E1", None)),
                E3=dict(yes=cnt("E3", True), no=cnt("E3", False), undecided=cnt("E3", None)),
                RR4_Q=dict(yes=cnt("RR4_Q", True), no=cnt("RR4_Q", False), undecided=cnt("RR4_Q", None)),
                unresolved=[(x["id"], x["unresolved"]) for x in L if x["unresolved"]], runs=L)
