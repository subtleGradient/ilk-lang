"""Post-release reader: require both complete same-freeze journals before comparison."""
import json
import math
import re
import sys
import tomllib
from decimal import Decimal as D, ROUND_CEILING, localcontext
from pathlib import Path

from batch import HERE, MIB, ROOT, TRIALS, freeze, gas, released, require
from oracle import exact, pack, verify


def audit(path, host, identity, packets):
    rows = iter(json.loads(line) for line in path.read_text().splitlines())

    def take(event, **fields):
        row = next(rows)
        require(row["event"] == event and all(row[k] == v for k, v in fields.items()),
                f"{host}: unexpected {event} record")
        return row

    take("setup", host=host, freeze=identity)
    for stage in ("denials", "malformed", "watchdog"):
        r = take("launch", stage=stage)
        if stage == "watchdog":
            require(r["timeout"] and r["exit"] != 0 and r["stdout"].strip() == "armed", stage)
        elif stage == "denials":
            require(not r["timeout"] and r["exit"] == 0 and r["stdout"].strip() == "denied", stage)
        else:
            require(not r["timeout"] and r["exit"] != 0 and "ValueError: unexpected inputs" in r["stderr"], stage)
    values = {}
    for p in packets:
        name = p["case"] + "-" + p["method"]
        take("packet", name=name, gas=gas(p["method"]))
        for trial in TRIALS:
            stage = name+"/"+trial
            r = take("launch", stage=stage, exit=0, timeout=False, stderr="")
            require(0 <= r["elapsed_s"] <= 90, stage)
            receipt = json.loads(r["stdout"])
            error = verify(p, pack(p), receipt)
            take("verified", stage=stage, abs_numerical_error=error)
            require(values.setdefault(name, receipt[-1]) == receipt[-1], "trial drift")
    complete = take("complete")
    require(0 < complete["elapsed_s"] <= 300 and 0 < complete["peak_upper_bytes"] <= 512*MIB
            and next(rows, None) is None, "incomplete or extra evidence")
    return values


def reference(refs, key):
    r = refs
    for k in key.split("."):
        r = r[k]
    require(r["status"] == "verified", key)
    return r


def number(text):
    return D(text.replace(" ", "").replace("x10^", "E"))


def typed(kind, *, value=None, unit=None, uncertainty=None, direction=None, confidence=None):
    if kind == "finite":
        require(value is not None and uncertainty is not None and unit, "finite record")
    elif kind == "limit":
        require(direction in ("lower", "upper") and value is not None and unit, "limit")
    else:
        require(kind in ("stable", "unknown") and value is None, "nonscalar")
    return dict(kind=kind, value=value, unit=unit, uncertainty=uncertainty,
                direction=direction, confidence=confidence)


def schema(refs, policy):
    results = {}
    for key, unit, value, uncertainty in [
        ("ame20.li6.atomic_mass", "micro-u", "6015122.88742", "0.00155"),
        ("levels.6li.e2", "keV", "3562.88", "0.1"),
        ("nubase20.li6.halflife", "(stable)", None, None),
    ]:
        r = reference(refs, key)
        require(r["value"].replace(" ", "") in "".join(r["quote"].split()), "source quote")
        require(r["unit"] == unit and r["kind"] == "evaluated/adjusted", key)
        if value is None:
            require((r["value"], r["uncertainty"]) == ("stbl", "n/a"), key)
            record = typed("stable")
        else:
            require(number(r["value"]) == D(value) and number(r["uncertainty"]) == D(uncertainty), key)
            record = typed("finite", unit=unit, value=value, uncertainty=uncertainty)
        results[key] = dict(record=record, quote=r["quote"])
    results["synthetic.limit"] = dict(record=typed("limit", direction="lower", value="12",
                                                   unit="ms", confidence="0.95"))
    results["synthetic.unknown"] = dict(record=typed("unknown"))
    for row in results.values():
        rec = row["record"]
        facts = dict(prediction=None, reference=rec["value"] if rec["kind"] == "finite" else None,
                     applicable=False)
        row.update(scalar_inputs=facts, scalar_receipt=policy.accuracy(**facts))
    return results


def compare(p, output, refs, policy):
    neutral = p["case"] == "he4neutral"
    key = {"he3ion":"he3plus.1s2s", "he4ion":"he4plus.1s2s", "he4neutral":"he4.ie"}[p["case"]]
    r = reference(refs, key)
    require(r["unit"] == ("MHz" if neutral else "GHz"), key)
    factor = D(1 if neutral else 10**9)
    target = number(r["value"]) * factor
    y = D.from_float(float.fromhex(output))
    scale = reference(refs, "codata22." + ("Eh_Hz" if neutral else "cRinf"))
    require(D(p["scale"]) == number(scale["value"]), "scale manifest")
    # Conservative absolute sensitivity sum; take no shared-input cancellation.
    u = y * number(scale["uncertainty"]) / D(p["scale"])
    if "q" in p:
        mass = reference(refs, "codata22." + ("mh_me" if p["case"] == "he3ion" else "malpha_me"))
        q = D(p["q"])
        require(q == number(mass["value"]), "mass manifest")
        u += y * number(mass["uncertainty"]) / (q*(q+1))
    if neutral:
        u += number(r["uncertainty"])
    else:
        parts = re.fullmatch(r"([\d. ]+) \(theory\), ([\d. ]+) \(radius/mass\)", r["uncertainty"])
        require(parts and r["kind"] == "theory", key)
        u += factor * sum(number(v) for v in parts.groups())
        u += target * 3000 / D("3289841960248900")  # 2019 Eq. 66; omitted in Table VIII
    bound = D.from_float(math.ulp(float(exact(p)[1]))) * 8
    facts = dict(prediction=str(y), reference=str(target), margin=str(2*u+bound),
                 epsilon="1000" if neutral else "1000000000", replay="verified",
                 prereg="violated" if neutral else "intact")
    outcome = policy.score(facts, dict(exposure="posthoc-tolerance" if neutral else "unknown",
                                       disclosure="public"), derivation="supported",
                           caps={"gas":dict(used=gas(p["method"])["total"], cap=100)})
    return dict(group=key, cell=p["method"], outcome=outcome, signed_difference=str(y-target),
                margin=facts["margin"], unit="MHz" if neutral else "Hz", fit="fixed formula",
                empirical_accuracy="invalid" if neutral else "not-applicable",
                comparison="exposed single threshold" if neutral else "theory only")


def main(identity, tosh, cake):
    released()
    freeze(identity)
    sys.path.insert(0, str(ROOT / "nuclear/policy"))
    import score
    packets = json.loads((HERE / "schedule.json").read_bytes())
    values = audit(Path(tosh), "tosh", identity, packets)
    require(values == audit(Path(cake), "cake", identity, packets), "cross-host hex drift")
    refs = tomllib.loads((ROOT / "nuclear/data/refs.toml").read_text())["ref"]
    with localcontext() as ctx:
        ctx.prec, ctx.rounding = 60, ROUND_CEILING
        rows = [compare(p, values[p["case"]+"-"+p["method"]], refs, score) for p in packets]
    neutral = [r for r in rows if r["group"] == "he4.ie"]
    require(sum(abs(D(r["signed_difference"])) <= 1000 for r in neutral) < 2, "two neutral matches")
    return dict(atomic=rows, observations=score.observation_groups(rows), schema=schema(refs, score),
                he3_radius="conditional/open", he4_radius="conditional/open",
                he6_half_life="unsupported; no forward input or residual")


if __name__ == "__main__":
    print(json.dumps(main(*sys.argv[1:]), indent=2))
