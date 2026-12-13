#!/usr/bin/env python3
"""Synthetic dry run of the panel A-C comparison contract (SHATTER-NOISE.md). Pure stdlib, no physics.
Every world is generated here and tagged synthetic; nothing is a physical observation.

    python shatter/noisebench.py hash            print the sha256 of the frozen design (copied into SHATTER-NOISE.md)
    python shatter/noisebench.py test            known answers of the harness itself
    python shatter/noisebench.py run [REPS]      -> receipts/noisebench.json  (REPS 1 = frozen 200 replicates per cell)
"""
import hashlib
import json
import math
import random
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------- frozen design (hashed; edit = new freeze)
DESIGN = dict(
    version="N-0",
    reps=200,                 # independent replicates per (panel, scenario)
    n_dev=200, n_test=300,    # independent units (one seed each) for fitting / scoring
    min_units=100,            # fewer qualified units: inapplicable
    min_events=20, min_nonevents=20,   # a rare side cannot be scored: inapplicable
    z=1.645,                  # one-sided 95 % bound on the paired Brier gain, normal approximation over units
    abstain_delta=0.05,       # abstain when |p - dev base rate| < delta (panel C only; A and B always answer)
    alpha_max=0.05,           # acceptance: false 'useful' rate under chance
    power_min=0.80,           # acceptance: 'useful' rate where the planted signal exists
    bins=5,
    A=dict(T0=8, H=30, tau_short=4.0, tau_long=40.0, theta=0.15, p_org=0.4, sigma_drive=0.3, sigma_meas=0.3),
    B=dict(p_repl=0.3, sigma_meas=0.35, disp_scale=1.0),
    C=dict(b0=1.0, k=4.0, p_chance=0.5),
    dev_seed_base=10_000, test_seed_base=500_000, reserved_from=10**9,   # seeds >= reserved_from are fresh, never touched
)


def design_hash():
    return hashlib.sha256(json.dumps(DESIGN, sort_keys=True).encode()).hexdigest()


def rng(tag, seed):
    return random.Random(int.from_bytes(hashlib.sha256(f"{tag}:{seed}".encode()).digest()[:8], "big"))


def guard_seed(seed):
    if seed >= DESIGN["reserved_from"]:
        raise PermissionError(f"seed {seed} is in the protected fresh range")


# ---------------------------------------------------------------- synthetic worlds
# A unit = (view, hidden). view: what a forecaster may read (history up to the forecast time, conditioning).
# hidden: the label and anything later than the forecast time. Forecasters get views only.

def mk_A(seed, scenario):
    guard_seed(seed)
    P = DESIGN["A"]
    r = rng("A:driving", seed)                  # randomized driving
    D = math.exp(r.gauss(0, P["sigma_drive"]))
    org = r.random() < P["p_org"]               # latent: does an organization outlast the drive
    m = rng("A:meas", seed)                     # measurement noise, its own stream
    # chance: the history never shows the organization (history decays short either way)
    tau_hist = P["tau_long"] if (org and scenario == "useful") else P["tau_short"]
    hist = None
    if scenario != "inapplicable":              # inapplicable: the observable is undefined, no channel exists
        hist = [D * math.exp(-t / tau_hist) + m.gauss(0, P["sigma_meas"]) for t in range(P["T0"])]
    tau_true = P["tau_long"] if org else P["tau_short"]
    label = int(D * math.exp(-(P["T0"] + P["H"]) / tau_true) > P["theta"] * 0.2)   # excess above floor at horizon
    # the threshold is on the noiseless latent; measurement noise only perturbs forecaster inputs
    return dict(view=dict(id=seed, drive=D, hist=hist, qualified=hist is not None), hidden=dict(label=label, org=org))


def mk_B(seed, scenario):
    guard_seed(seed)
    P = DESIGN["B"]
    r = rng("B:driving", seed)
    repl = (r.random() < P["p_repl"]) and scenario != "inapplicable"       # inapplicable: replacement never occurs
    d = abs(r.gauss(0, P["disp_scale"]))        # displacement; a replacement lands from the same distribution
    m = rng("B:meas", seed)
    s0 = 1.0 if r.random() < 0.5 else -1.0       # signed perturbation tag carried by the structure
    flip = repl and r.random() < 0.5            # a new birth draws its own sign
    if scenario == "chance":
        flip = r.random() < 0.5 * P["p_repl"]   # tag carries nothing about replacement; same marginal flip rate
    s1 = -s0 if flip else s0
    obs = s0 * 1.0 + m.gauss(0, P["sigma_meas"]), s1 * 1.0 + m.gauss(0, P["sigma_meas"])
    return dict(view=dict(id=seed, disp=d, tag0=obs[0], tag1=obs[1], qualified=True), hidden=dict(label=int(repl)))


def mk_C(seed, scenario):
    guard_seed(seed)
    P = DESIGN["C"]
    r = rng("C:driving", seed)
    b = r.uniform(0, 2 * P["b0"])               # impact parameter
    v = r.uniform(0.2, 1.0)
    qualified = scenario != "inapplicable"      # no qualified incoming pair
    p = P["p_chance"] if scenario == "chance" else 1 / (1 + math.exp(-P["k"] * (P["b0"] - b)))
    label = int(r.random() < p)                 # at least one survivor after the encounter
    return dict(view=dict(id=seed, b=b, v=v, qualified=qualified), hidden=dict(label=label))


MAKE = dict(A=mk_A, B=mk_B, C=mk_C)


# ---------------------------------------------------------------- forecasters: functions of a view (and a fitted state) only
def feat(panel, v):
    if panel == "A":
        h = v["hist"]
        return sum(h[-3:]) / 3 / v["drive"]
    if panel == "B":
        return v["tag0"] * v["tag1"]                      # +1 same sign, -1 flipped
    return v["b"]


def side(panel, v):
    """conditioning without the panel's own observable: the second baseline"""
    return {"A": lambda: v["drive"], "B": lambda: v["disp"], "C": lambda: v["v"]}[panel]()


def fit_bins(xs, ys, nb):
    """quantile bins -> event rate per bin (empirical, no smoothing); returns edges, rates"""
    pairs = sorted(zip(xs, ys))
    n = len(pairs)
    edges, rates = [], []
    for k in range(nb):
        seg = pairs[k * n // nb:(k + 1) * n // nb]
        if seg:
            rates.append(sum(y for _, y in seg) / len(seg))
            edges.append(seg[-1][0])
    return edges, rates


def bin_p(model, x):
    edges, rates = model
    for e, p in zip(edges, rates):
        if x <= e:
            return p
    return rates[-1]


def fit(panel, dev):
    ys = [u["hidden"]["label"] for u in dev]
    nb = DESIGN["bins"]
    base = sum(ys) / len(ys)
    f = lambda x: x  # noqa
    pred = fit_bins([feat(panel, u["view"]) for u in dev], ys, nb)
    side_m = fit_bins([side(panel, u["view"]) for u in dev], ys, nb)
    return dict(base=base, pred=pred, side=side_m)


def forecast_pred(panel, M, v):
    return bin_p(M["pred"], feat(panel, v))


def forecast_clim(panel, M, v):
    return M["base"]


def forecast_side(panel, M, v):
    return bin_p(M["side"], side(panel, v))


def forecast_random(seed):
    r = random.Random(seed)
    return lambda panel, M, v: r.random()                 # random forecast: the forecaster's own randomization


# ---------------------------------------------------------------- scoring
def brier(p, y):
    return (p - y) ** 2


def counts(ps, ys, mask, thr=0.5):
    c = dict(events=0, nonevents=0, hits=0, misses=0, false_alarms=0, correct_negatives=0,
             abstained_events=0, abstained_nonevents=0)
    for p, y, a in zip(ps, ys, mask):
        c["events" if y else "nonevents"] += 1
        if not a:
            c["abstained_events" if y else "abstained_nonevents"] += 1
            continue
        yes = p >= thr
        if y:
            c["hits" if yes else "misses"] += 1
        else:
            c["false_alarms" if yes else "correct_negatives"] += 1
    return c


def verdict(panel, M, test, fc, label_override=None):
    """-> dict with verdict in {useful, chance, inapplicable}; scored only if the panel's preconditions hold"""
    cost = dict(forecasts=0)
    q = [u for u in test if u["view"]["qualified"]]
    ys = [(u["hidden"]["label"] if label_override is None else label_override[i]) for i, u in enumerate(test) if u["view"]["qualified"]]
    ne = sum(ys)
    out = dict(n_total=len(test), n_qualified=len(q), events=ne, nonevents=len(ys) - ne)
    if len(q) < DESIGN["min_units"] or ne < DESIGN["min_events"] or len(ys) - ne < DESIGN["min_nonevents"]:
        out["verdict"] = "inapplicable"
        return out
    ps = [fc(panel, M, u["view"]) for u in q]
    cost["forecasts"] += len(q)
    # abstention (frozen: panel C only): inside delta of the dev base rate
    mask = [True if panel != "C" else abs(p - M["base"]) >= DESIGN["abstain_delta"] for p in ps]
    idx = [i for i, a in enumerate(mask) if a]
    out["coverage"] = len(idx) / len(q)
    out["counts"] = counts(ps, ys, mask)
    if len(idx) < DESIGN["min_units"]:
        out["verdict"] = "chance"       # abstains too often to be scored; cannot claim use
        return out
    sb = {}
    for name, f in (("clim", forecast_clim), ("side", forecast_side)):
        sb[name] = [brier(f(panel, M, q[i]["view"]), ys[i]) for i in idx]
    bp = [brier(ps[i], ys[i]) for i in idx]
    lows = {}
    for name, b in sb.items():
        d = [x - y for x, y in zip(b, bp)]       # positive: predictor better
        n = len(d)
        mu = sum(d) / n
        sd = math.sqrt(sum((x - mu) ** 2 for x in d) / (n - 1)) or 1e-12
        lows[name] = (mu, mu - DESIGN["z"] * sd / math.sqrt(n), mu / (sum(b) / n))
    out["gain"] = {k: dict(mean=v[0], lower95=v[1], bss=v[2]) for k, v in lows.items()}
    out["verdict"] = "useful" if all(v[1] > 0 for v in lows.values()) else "chance"
    out["cost"] = cost
    return out


def dataset(panel, scenario, base, n):
    return [MAKE[panel](base + i, scenario) for i in range(n)]


def run_cell(panel, scenario, rep, fcname="pred"):
    """one replicate: fresh disjoint dev and test seed blocks; replicate index moves both"""
    off = rep * 1000
    dev = dataset(panel, scenario, DESIGN["dev_seed_base"] + off, DESIGN["n_dev"])
    test = dataset(panel, scenario, DESIGN["test_seed_base"] + off, DESIGN["n_test"])
    assert not ({u["view"]["id"] for u in dev} & {u["view"]["id"] for u in test})
    qdev = [u for u in dev if u["view"]["qualified"]]
    if len(qdev) < 20:
        return dict(verdict="inapplicable", n_qualified=len(qdev), n_total=len(test))
    M = fit(panel, qdev)
    fc = {"pred": forecast_pred, "random": forecast_random(rep)}[fcname]
    return verdict(panel, M, test, fc)


# ---------------------------------------------------------------- leakage checks
def invariance_leak(panel, fc_factory, rep=0):
    """forecasts must not change when everything outside the view (labels, later data) is permuted.
    fc_factory(units_by_id) -> forecast function; a leaky one closes over the hidden store."""
    dev = dataset(panel, "useful", DESIGN["dev_seed_base"] + rep * 1000, DESIGN["n_dev"])
    test = dataset(panel, "useful", DESIGN["test_seed_base"] + rep * 1000, DESIGN["n_test"])
    M = fit(panel, dev)
    store = {u["view"]["id"]: u["hidden"] for u in test}
    fc = fc_factory(store)
    a = [fc(panel, M, u["view"]) for u in test]
    ids = list(store)
    labs = [store[i]["label"] for i in ids]
    random.Random(7).shuffle(labs)
    for i, l in zip(ids, labs):             # counterfactual future: same views, different outcomes
        store[i] = dict(store[i], label=l)
    b = [fc(panel, M, u["view"]) for u in test]
    return a != b                           # True = leak detected


def honest_factory(store):
    return forecast_pred


def leaky_factory(store):
    return lambda panel, M, v: 0.9 * store[v["id"]]["label"] + 0.05      # reads the hidden label


def late_factory(store):
    # peeks at a "later observation" that exists only in the hidden record
    return lambda panel, M, v: 0.5 + 0.4 * (store[v["id"]]["label"] - 0.5)


def seed_hygiene():
    bad = []
    for fn, args in ((mk_A, (DESIGN["reserved_from"], "useful")), (mk_B, (DESIGN["reserved_from"] + 5, "chance")),
                     (mk_C, (DESIGN["reserved_from"] + 9, "useful"))):
        try:
            fn(*args)
            bad.append(fn.__name__)
        except PermissionError:
            pass
    dev = {DESIGN["dev_seed_base"] + r * 1000 + i for r in range(DESIGN["reps"]) for i in range(DESIGN["n_dev"])}
    test = {DESIGN["test_seed_base"] + r * 1000 + i for r in range(DESIGN["reps"]) for i in range(DESIGN["n_test"])}
    return dict(reserved_refused=not bad, dev_test_disjoint=not (dev & test),
                max_seed_below_reserved=max(dev | test) < DESIGN["reserved_from"])


def physical_guard(unit_name, tagged_synthetic):
    """scoring refuses an unlabelled or physically named target"""
    if not tagged_synthetic or unit_name.upper().startswith(("H1", "H2", "H3", "H4", "H5", "H6", "H7")) or "physical" in unit_name.lower():
        raise PermissionError(f"{unit_name}: not a synthetic dry-run target")
    return True


# ---------------------------------------------------------------- tests and run
def tests():
    ok = {}
    # known answers
    ok["brier_zero"] = brier(1.0, 1) == 0 and brier(0.0, 1) == 1
    c = counts([0.9, 0.1, 0.9, 0.1, 0.9], [1, 1, 0, 0, 1], [1, 1, 1, 1, 0])
    ok["counts"] = (c["hits"], c["misses"], c["false_alarms"], c["correct_negatives"], c["abstained_events"]) == (1, 1, 1, 1, 1)
    ok["hash_stable"] = design_hash() == design_hash()
    ok["seed_hygiene"] = all(seed_hygiene().values())
    ok["leak_honest_clean"] = not invariance_leak("A", honest_factory)
    ok["leak_label_caught"] = invariance_leak("A", leaky_factory) and invariance_leak("B", leaky_factory) and invariance_leak("C", late_factory)
    try:
        physical_guard("H3-electron", True); ok["guard_physical"] = False
    except PermissionError:
        ok["guard_physical"] = True
    try:
        physical_guard("dry", False); ok["guard_untagged"] = False
    except PermissionError:
        ok["guard_untagged"] = True
    ok["guard_synthetic_ok"] = physical_guard("synthetic:A:useful", True)
    # a cheating forecaster that uses the label scores 'useful' on the chance world: the leak test, not the score, must catch it
    chance = dataset("A", "chance", DESIGN["test_seed_base"], DESIGN["n_test"])
    store = {u["view"]["id"]: u["hidden"] for u in chance}
    cheat = verdict("A", fit("A", dataset("A", "chance", DESIGN["dev_seed_base"], DESIGN["n_dev"])), chance,
                    lambda p, M, v: 0.05 + 0.9 * store[v["id"]]["label"])
    ok["cheater_looks_useful_without_leak_test"] = cheat["verdict"] == "useful"
    # scrambling labels makes a real predictor collapse to chance
    u = dataset("C", "useful", DESIGN["test_seed_base"], DESIGN["n_test"])
    M = fit("C", dataset("C", "useful", DESIGN["dev_seed_base"], DESIGN["n_dev"]))
    shuffled = [x["hidden"]["label"] for x in u]
    random.Random(3).shuffle(shuffled)
    ok["shuffled_labels_not_useful"] = verdict("C", M, u, forecast_pred, label_override=shuffled)["verdict"] != "useful"
    return ok


def run(scale):
    reps = max(1, int(DESIGN["reps"] * scale))
    t0 = time.time()
    out = dict(design=DESIGN, design_sha256=design_hash(), cells={}, leak={}, hygiene=seed_hygiene(), tests=tests())
    for panel in "ABC":
        for scen in ("chance", "useful", "inapplicable"):
            for fcname in ("pred", "random"):
                if fcname == "random" and scen != "useful":
                    continue
                tally = {"useful": 0, "chance": 0, "inapplicable": 0}
                gains, cov, fa, miss, ev, nev, ab = [], [], 0, 0, 0, 0, 0
                for rep in range(reps):
                    r = run_cell(panel, scen, rep, fcname)
                    tally[r["verdict"]] += 1
                    if "gain" in r:
                        gains.append(r["gain"]["clim"]["bss"])
                        cov.append(r["coverage"])
                        c = r["counts"]
                        fa += c["false_alarms"]; miss += c["misses"]; ev += c["events"]; nev += c["nonevents"]
                        ab += c["abstained_events"] + c["abstained_nonevents"]
                gains.sort()
                out["cells"][f"{panel}/{scen}/{fcname}"] = dict(
                    replicates=reps, verdicts=tally,
                    bss_vs_clim_median=gains[len(gains) // 2] if gains else None,
                    bss_vs_clim_q05_q95=[gains[int(.05 * len(gains))], gains[min(len(gains) - 1, int(.95 * len(gains)))]] if gains else None,
                    coverage_mean=sum(cov) / len(cov) if cov else None,
                    totals=dict(events=ev, nonevents=nev, misses=miss, false_alarms=fa, abstained=ab))
        out["leak"][panel] = dict(honest=invariance_leak(panel, honest_factory), label_peek=invariance_leak(panel, leaky_factory))
    # acceptance, frozen
    acc = {}
    for panel in "ABC":
        c = out["cells"]
        acc[panel] = dict(
            chance_false_useful=c[f"{panel}/chance/pred"]["verdicts"]["useful"] / reps,
            useful_power=c[f"{panel}/useful/pred"]["verdicts"]["useful"] / reps,
            inapplicable_rate=c[f"{panel}/inapplicable/pred"]["verdicts"]["inapplicable"] / reps,
            random_false_useful=c[f"{panel}/useful/random"]["verdicts"]["useful"] / reps,
            leak_caught=out["leak"][panel]["label_peek"] and not out["leak"][panel]["honest"])
        acc[panel]["pass"] = (acc[panel]["chance_false_useful"] <= DESIGN["alpha_max"]
                              and acc[panel]["useful_power"] >= DESIGN["power_min"]
                              and acc[panel]["inapplicable_rate"] == 1.0
                              and acc[panel]["random_false_useful"] <= DESIGN["alpha_max"]
                              and acc[panel]["leak_caught"])
    out["acceptance"] = acc
    out["all_tests_pass"] = all(out["tests"].values()) and all(out["hygiene"].values())
    out["seconds"] = round(time.time() - t0, 1)
    p = HERE / "receipts" / "noisebench.json"
    p.write_text(json.dumps(out, indent=1, sort_keys=True))
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "test"
    if cmd == "hash":
        print(design_hash())
    elif cmd == "test":
        r = tests()
        print(json.dumps(r, indent=1))
        sys.exit(0 if all(r.values()) else 1)
    elif cmd == "run":
        o = run(float(sys.argv[2]) if len(sys.argv) > 2 else 1.0)
        print(json.dumps(dict(acceptance=o["acceptance"], tests_ok=o["all_tests_pass"], seconds=o["seconds"]), indent=1))
