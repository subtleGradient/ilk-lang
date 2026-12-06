"""Controller-only; independent 70-digit reference from serialized binary64 inputs."""
from decimal import Decimal as D, localcontext


FAMILIES = ("alpha", "beta", "gamma", "delta")
EPS = D(".100")
LIMIT = D(".050")


def exact(value):
    return D.from_float(float(value))


def reference(batch, regime):
    with localcontext() as ctx:
        ctx.prec = 70
        return [reading(row, regime, batch["report"]) for row in batch["readings"]]


def reading(row, regime, report):
    # Alternate form: multiply by the reduced-mass ratio, then the reciprocal
    # of the rational transition factor 4*n²/(n²-4).
    m = D("1836.152673426")
    r = D("10973731.568157")
    scale = D(10)**9 * (m + 1) / (r * m)
    s = exact(row["s"])
    B = sum(map(exact, row["bounds"].values()), D(0))
    center = exact(row["y"]) - exact(row["b"])
    candidates, events = {}, {-LIMIT: {}, LIMIT: {}}
    for n, name in enumerate(FAMILIES, 3):
        p = scale * (4 * n*n) / (n*n - 4)
        d = p - center
        rec = candidates[name] = dict(p=p, d=d, distance=abs(d))
        if report == "distances_only":
            continue
        shared = regime == "shared_generator_constants"
        ur = D(0) if shared else p / r * D(".000012")
        um = D(0) if shared else p / (m + 1) / m * D(".000000032")
        u = s + ur + um
        U = 2*u + B
        rec.update(u_R_nm=ur, u_M_nm=um, u_d=u, U=U, standardized=d/s,
                   remaining_standardized=max(0, abs(d)-B)/s,
                   decision=decision(d, U))
        for radius, at_root in ((EPS+U, "unresolved"), (EPS-U, "pass")):
            if radius >= 0:
                for t in (-radius-d, radius-d):
                    if -LIMIT <= t <= LIMIT:
                        events.setdefault(t, {})[name] = at_root
    for rec in candidates.values():
        rec["rank"] = 1 + sum(x["distance"] < rec["distance"] for x in candidates.values())
    out = dict(center=center, candidates=candidates,
               nominal_order=sorted(candidates, key=lambda n: candidates[n]["distance"]))
    if report == "distances_only":
        return out

    def disposition(t, special):
        decisions = {n: special.get(n, decision(v["d"] + t, v["U"]))
                     for n, v in candidates.items()}
        survivors = [n for n, d in decisions.items() if d != "exclude"]
        status = {0: "absent_within_roster", 1: "inconclusive_singleton"}.get(
            len(survivors), "ambiguous")
        if len(survivors) == 1 and decisions[survivors[0]] == "pass":
            status = "unique_within_tolerance"
        return dict(decisions=decisions, set=survivors, status=status)

    previous = None
    cells = []
    for t in sorted(events):
        if previous is not None:
            cells.append({"open": [previous, t], **disposition((previous+t)/2, {})})
        cells.append({"at": t, **disposition(t, events[t])})
        previous = t
    nominal = disposition(D(0), {})
    robust = all(c["status"] == "unique_within_tolerance" and c["set"] == nominal["set"]
                 for c in [nominal, *cells])
    return dict(**out, B=B, nominal=nominal, sweep=cells, robust_identification=robust)


def decision(d, U):
    if abs(d)+U <= EPS:
        return "pass"
    return "exclude" if abs(d)-U > EPS else "unresolved"


def compare(actual, expected, path="answer", tolerance=D("1e-9")):
    """Only explicitly numeric leaves have slack. Check shape and every other leaf exactly."""
    if isinstance(expected, D):
        if type(actual) not in (int, float) or not abs(exact(actual)-expected) <= tolerance:
            raise ValueError(f"{path}: {actual!r} differs from {expected}")
    elif isinstance(expected, dict):
        if not isinstance(actual, dict) or actual.keys() != expected.keys():
            raise ValueError(f"{path}: unexpected fields")
        for k, v in expected.items():
            tol = D("1e-8") if k in ("standardized", "remaining_standardized") else tolerance
            compare(actual[k], v, f"{path}.{k}", tol)
    elif isinstance(expected, list):
        if not isinstance(actual, list) or len(actual) != len(expected):
            raise ValueError(f"{path}: wrong length")
        for i, (a, e) in enumerate(zip(actual, expected)):
            compare(a, e, f"{path}[{i}]", tolerance)
    elif type(actual) != type(expected) or actual != expected:
        raise ValueError(f"{path}: {actual!r} != {expected!r}")
