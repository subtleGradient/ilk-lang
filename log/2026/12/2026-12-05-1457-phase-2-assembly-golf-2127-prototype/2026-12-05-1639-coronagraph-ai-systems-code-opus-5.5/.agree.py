"""Inter-rater agreement and a two-rater aggregate for the assembly-golf-2127 ranking.
Controller-side arithmetic only: no scores are changed. Aggregate = total pairwise wins across both raters,
tie-break by summed strong-tier strokes. Run: python3 -I .agree.py <assembly-golf-2127 dir>"""
import json, sys, itertools
sys.path.insert(0, sys.argv[1] + "/scripts"); import orient
STRONG = [a[0] for a in orient.AXES if a[3] == "strong"]
def alts(x):
    d = json.load(open(f".rank-{x}.json"))
    return {k: orient.normalize(k, v) for k, v in d["alternatives"].items()}
A, B = alts("a"), alts("b")
n = len(A) - 1
import re
def ident(label):  # "stack 1-A: ..." -> "stack 1-a"; "lane: Name (...)" -> "lane: name"; control -> "control"
    l = label.lower()
    m = re.match(r"(stack \d-[a-z])", l)
    if m: return m.group(1)
    if l.startswith("control"): return "control"
    return re.sub(r"\s*\(.*", "", l).strip()
inv_b = {ident(v["label"]): k for k, v in B.items()}
b_of = {k: inv_b[ident(v["label"])] for k, v in A.items()}
assert len(set(b_of.values())) == len(A), "label mapping is not one-to-one"
def wins(T):
    w = {k: 0 for k in T}; slight = {k: 0 for k in T}
    for x, y in itertools.combinations(T, 2):
        r = orient.compare(T[x], T[y])
        if r["winner"] is not None:
            w[r["winner"]["key"]] += 1
    return w
def strong(t): return sum(v for a, v in t["scores"].items() if a in STRONG and isinstance(v, int))
def total(t): return sum(v for v in t["scores"].values() if isinstance(v, int))
wa, wb = wins(A), wins(B)
rank = lambda w, T: sorted(T, key=lambda k: (-w[k], strong(T[k])))
ra, rb = rank(wa, A), rank(wb, B)
pos_a = {k: i + 1 for i, k in enumerate(ra)}
pos_b = {k: i + 1 for i, k in enumerate(rb)}
keys = list(A)
d2 = sum((pos_a[k] - pos_b[b_of[k]]) ** 2 for k in keys); m = len(keys)
rho = 1 - 6 * d2 / (m * (m * m - 1))
diffs = [abs(A[k]["scores"][ax] - B[b_of[k]]["scores"][ax]) for k in keys for ax in orient.IDS
         if isinstance(A[k]["scores"][ax], int) and isinstance(B[b_of[k]]["scores"][ax], int)]
exact = sum(d == 0 for d in diffs) / len(diffs); within1 = sum(d <= 1 for d in diffs) / len(diffs)
print(f"Spearman rho over {m} alternatives: {rho:.2f} · axis scores identical {exact:.0%}, within 1 stroke {within1:.0%}")
peraxis = {ax: sum(abs(A[k]['scores'][ax] - B[b_of[k]]['scores'][ax]) for k in keys if isinstance(A[k]['scores'][ax], int) and isinstance(B[b_of[k]]['scores'][ax], int)) / m for ax in orient.IDS}
print("mean |A-B| per axis:", " ".join(f"{ax} {v:.1f}" for ax, v in peraxis.items()))
agg = sorted(keys, key=lambda k: (-(wa[k] + wb[b_of[k]]), strong(A[k]) + strong(B[b_of[k]])))
print("\n| Agg | Alternative | Wins A+B | Rank A | Rank B | Strong strokes A/B | Total A/B |")
print("|---|---|---|---|---|---|---|")
for i, k in enumerate(agg, 1):
    print(f"| {i} | {A[k]['label'][:62]} | {wa[k]} + {wb[b_of[k]]} | {pos_a[k]} | {pos_b[b_of[k]]} | {strong(A[k])}/{strong(B[b_of[k]])} | {total(A[k])}/{total(B[b_of[k]])} |")
top = agg[:5]
print("\nHead-to-head among the aggregate top five (rater A rule · rater B rule):")
for x, y in itertools.combinations(top, 2):
    r1 = orient.compare(A[x], A[y]); r2 = orient.compare(B[b_of[x]], B[b_of[y]])
    f = lambda r, T: (r["winner"]["label"][:22] if r["winner"] else "—") + f" ({r['rule']})"
    print(f"  {A[x]['label'][:26]:26s} vs {A[y]['label'][:26]:26s}: A→ {f(r1, A)} · B→ {f(r2, B)}")
