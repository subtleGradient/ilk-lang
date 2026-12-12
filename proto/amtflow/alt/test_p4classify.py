"""planted tests of p4classify (task-alt-director-audit): an empty track, an interrupted one, a moving one, a vanishing one, an
unresolved lane and a trivial field. Run: python alt/test_p4classify.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p4classify as pc  # noqa: E402

TP, TEV = 10.0, 5.0


def lane(frames, admissible=True, unresolved=None, charged_at_start=()):
    return dict(id="t", N=64, zeta=0.05, A=1.0, mirror=False, admissible=admissible, unresolved=unresolved, frames=frames, T_prep=TP, T_ev=TEV,
                charged_at_start=list(charged_at_start))


def tex(Q, E, c):
    return dict(Q=Q, E=E, c=list(c), vol=1.0)


def frames(fn, t0=TP, t1=TP + TEV, skip=()):
    out = []
    t = t0
    while t <= t1 + 1e-9:
        if t not in skip:
            out.append(dict(t=t, stage="prep" if t <= TP else "evidence", Q=sum(x["Q"] for x in fn(t)), tex=fn(t)))
        t += 1.0
    return out


def check(name, got, want):
    ok = got == want
    print(f"{'ok ' if ok else 'BAD'} {name}: got {got}, want {want}")
    return ok


res = []
# an empty observation track: no evidence frames at all -> undecided, never a pass
r = pc.lane(lane(frames(lambda t: [tex(1.0, 50.0, (1, 1, 1))], t1=TP)))
res.append(check("empty evidence track: E3", r["E3"], None))
assert pc.persists(tex(1.0, 50.0, (1, 1, 1)), []) is None
# no frame at the end of prep -> undecided
r = pc.lane(lane([]))
res.append(check("no frames at all: E1", r["E1"], None))
# an interrupted track: one evidence frame missing -> undecided
r = pc.lane(lane(frames(lambda t: [tex(1.0, 50.0, (1, 1, 1))], skip=(TP + 2,))))
res.append(check("interrupted track: E3", r["E3"], None))
# a moving texture, 0.8 per frame (it is re-found near where it was last seen) -> persists
r = pc.lane(lane(frames(lambda t: [tex(1.0, 50.0, (1 + 0.8 * (t - TP), 1, 1))])))
res.append(check("moving texture: E3", r["E3"], True))
# a texture that vanishes half-way -> fails
r = pc.lane(lane(frames(lambda t: [tex(1.0, 50.0, (1, 1, 1))] if t < TP + 3 else [])))
res.append(check("vanishing texture: E3", r["E3"], False))
# a texture whose charge unwinds -> fails
r = pc.lane(lane(frames(lambda t: [tex(1.0 - 0.1 * (t - TP), 50.0, (1, 1, 1))])))
res.append(check("unwinding texture: E3", r["E3"], False))
# a lane stopped unresolved -> undecided, whatever it showed
r = pc.lane(lane(frames(lambda t: [tex(1.0, 50.0, (1, 1, 1))]), unresolved=dict(t=12.0, what="time coefficient <= 0")))
res.append(check("unresolved lane: E3", r["E3"], None))
# not admissible -> undecided
r = pc.lane(lane(frames(lambda t: []), admissible=False))
res.append(check("inadmissible lane: E1", r["E1"], None))
# a trivial field: nothing at prep end -> E1 no, E3 no (decided: there is nothing to persist)
r = pc.lane(lane(frames(lambda t: [])))
res.append(check("trivial field: E1", r["E1"], False))
res.append(check("trivial field: E3", r["E3"], False))
print("ALL PASS" if all(res) else "FAILURES")
sys.exit(0 if all(res) else 1)
