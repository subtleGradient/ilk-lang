"""Synthetic-only checks, intentionally independent of atlas and replay values."""
from decimal import Decimal as N
from statistics import median

from compare import GROUPS, descriptive, errors, group, p90, variant


def run():
    edges = [1,4,5,15,16,39,40,99,100,199,200,444]
    assert [group(a) for a in edges] == [g for g in GROUPS for _ in range(2)]
    assert median([1,4]) == 2.5 and p90(range(1,11)) == 9 and p90([7]) == 7
    e = errors(N("0.9"),"1.0","0.2",N("0.01"))
    assert e == dict(signed=N("-0.1"), absolute=N(".1"), abs_lo=0, abs_hi=N(".31"))
    v = dict(stdout_path="synthetic.out",stdout_line=9,state="gs", final_state="",
             observable="rms_charge_radius",unit="fm", comparison_admissibility="descriptive",
             upstream_reference="7.777",value="8.000", variant="left")
    c = dict(rms_fm="8.500",rms_unc_fm="0.100")
    pair = [variant(v,c),variant(dict(v,value="9.000",variant="right"),c)]
    assert [r["signed"] for r in pair] == [N("-.500"),N(".500")]
    assert pair[1]["abs_hi"] == N(".6005") and pair[0]["print_increment"] == N(".001")
    fit = variant(dict(v,comparison_admissibility="fit_target"),c)
    assert fit["signed"] != "" and descriptive([*pair,fit]) == pair
    for change in (dict(unit="fm^2"), dict(state="resonance"), dict(final_state="other"),
                   dict(comparison_admissibility="proxy_reference")):
        assert variant(dict(v,**change),c)["signed"] == ""
    assert variant(v,dict(c,rms_fm=""))["signed"] == ""
    return ["sign and crossing zero","bins","quantiles","same-line distinct model fields",
            "nearest print bound","visible fit exclusion","missing, unit, state, proxy exclusion"]
