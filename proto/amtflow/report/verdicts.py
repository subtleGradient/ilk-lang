"""The decision rules of PREREG.md (frozen, sha256 94ca1d6c...) as pure functions. numpy only; no I/O.

Times are in tau0. Inputs are plain arrays and dicts (built from streams by build.py, or planted by the tests).
Every verdict function returns a row with the fields of REPORT-SHAPE §6. Choices where PREREG is ambiguous are
marked with their id in schema.AMBIGUITIES.

Inputs, per stratum (StratumEvidence) and per resolution (Res):
  Res.t                  sample times (tau0), shared by every series of the resolution
  Res.p[m], Res.n[m]     (seeds, T) series of metric m for the p and n ensembles (seed i of p pairs with seed i of n)
  Res.same_lr[m]         (pairs, T) ln(m_a / m_a') over same-kind pairs (p vs p', n vs n'), chaos control §7.1
  Res.num_rel[m]         (T,) relative numerical error bar of m (GCI / |m|), §7.2; None if unknown
  Res.mirror_lr[m]       (T,) |ln(m / m_mirror)|, §7.4; None if unknown
  Res.D[d]               dict with "pn", "pp", "nn", "num": (T,) pattern distances, §5
  Res.life_p, life_n     [(t_life, censored)] per seed
StratumEvidence:
  stratum, res (sorted by grid, finest last), horizon, converged[m] (bool, from ladder()), effect_rich[m] =
  (value, err) the Richardson-extrapolated effect (time-mean LR; D_sh for "D_sh"), controls {chaos, ladder, swaps,
  mirror, seeds, negative_control: bool}, negative_control_pass (bool or None), synthetic, runs, ours_terms,
  amendments, instrument_failed.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

try:
    from . import schema as S
except ImportError:  # run as a script from this folder
    import schema as S

LN11, LN125 = math.log(1.1), math.log(1.25)
CLASSES = ["short", "intermediate", "long", "stable"]          # ordinal, PREREG §4


# ------------------------------------------------------------------------------------------------- statistics

def bootstrap(fn, *samples, n=2000, seed=0, q=(0.05, 0.95)):
    """90 % percentile interval of fn(*resampled) (each sample resampled independently along axis 0)."""
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(n):
        rs = [s[rng.integers(0, len(s), len(s))] for s in samples]
        v = fn(*rs)
        if np.isfinite(v):
            vals.append(v)
    if not vals:
        return (math.nan, math.nan)
    lo, hi = np.quantile(vals, q)
    return float(lo), float(hi)


def hedges_g(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    na, nb = len(a), len(b)
    if na < 2 or nb < 2:
        return math.nan
    sp = math.sqrt(((na - 1) * a.var(ddof=1) + (nb - 1) * b.var(ddof=1)) / (na + nb - 2))
    if sp == 0:
        return math.nan
    return float((a.mean() - b.mean()) / sp * (1 - 3 / (4 * (na + nb) - 9)))


def js_distance(p, q):
    """Jensen-Shannon distance, base 2 (A19)."""
    p, q = np.asarray(p, float).ravel(), np.asarray(q, float).ravel()
    if any(not (0 < a.sum() < math.inf) or np.any(a < 0) for a in (p, q)):
        return math.nan
    p, q = p / p.sum(), q / q.sum()
    m = 0.5 * (p + q)
    def kl(a, b):
        k = a > 0
        return float((a[k] * np.log2(a[k] / b[k])).sum())
    js = 0.5 * kl(p, m) + 0.5 * kl(q, m)
    return math.sqrt(js) if js >= 0 else math.nan


def rel_l2(a, b):
    """D_sh's relative L2 distance (A16): |a - b| / max(|a|, |b|)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = max(np.linalg.norm(a), np.linalg.norm(b))
    return float(np.linalg.norm(a - b) / d) if 0 < d < math.inf else math.nan


def d_spec(Ea, Eb):
    """rms over shells k <= K/2 of ln E_a(k) - ln E_b(k)."""
    Ea, Eb = np.asarray(Ea, float), np.asarray(Eb, float)
    k = max(1, len(Ea) // 2)
    return float(np.sqrt(np.mean((np.log(Ea[:k]) - np.log(Eb[:k])) ** 2)))


def richardson(grids, values):
    """Three (or more: the three finest) grids N, values f -> {extrap, p_obs, gci, monotone} (Roache, PREREG §7.2).
    Not monotone: the error bar is the full range of the three and the metric is not converged."""
    g = np.asarray(grids, float)
    f = np.asarray(values, float)
    o = np.argsort(g)[-3:][::-1]                     # finest first
    if len(o) < 3:
        return {"extrap": float(f[np.argmax(g)]) if len(f) else math.nan, "p_obs": math.nan, "gci": math.inf, "monotone": False, "three": False}
    (n1, n2, n3), (f1, f2, f3) = g[o], f[o]
    e21, e32 = f2 - f1, f3 - f2
    if e21 == 0 and e32 == 0:
        return {"extrap": float(f1), "p_obs": math.nan, "gci": 0.0, "monotone": True, "three": True}
    if e21 * e32 <= 0:
        return {"extrap": float(f1), "p_obs": math.nan, "gci": float(np.ptp([f1, f2, f3])), "monotone": False, "three": True}
    r21, r32 = n1 / n2, n2 / n3
    p = 2.0
    for _ in range(50):                              # Celik et al. 2008 fixed point for non-uniform ratios
        s = math.copysign(1.0, e32 / e21)
        qp = math.log((r21 ** p - s) / (r32 ** p - s))
        p_new = abs(math.log(abs(e32 / e21)) + qp) / math.log(r21)
        if abs(p_new - p) < 1e-10:
            break
        p = p_new
    ext = f1 + (f1 - f2) / (r21 ** p - 1)
    return {"extrap": float(ext), "p_obs": float(p), "gci": float(1.25 * abs(f1 - ext)), "monotone": True, "three": True}


def converged(rich, effect=None):
    """PREREG §7.2: GCI below 5 % of the value or below one third of the effect it tests; monotone; three grids."""
    if not rich.get("three") or not rich.get("monotone"):
        return False
    g, v = rich["gci"], abs(rich["extrap"])
    return bool(g <= 0.05 * v or (effect is not None and g < abs(effect) / 3))


# ------------------------------------------------------------------------------------------------- events and classes

def events_from_series(t, d, sigma0, horizon, level="M0r2000"):
    """PREREG §4 from the diag series d (dict of arrays over t, in tau0). Returns t_rec, near_miss, t_untie, t_core,
    t_cav, t_life, censored, first (the name of the first event)."""
    t = np.asarray(t, float)
    out = {"t_rec": None, "near_miss": None, "t_untie": None, "t_core": None, "t_cav": None}
    if "ncomp" in d and "adet" in d:
        bad = np.zeros(len(t), bool)
        for key in ("ncomp", "adet"):
            x = np.asarray(d[key], float)
            bad |= np.isfinite(x) & np.isfinite(x[0]) & (x != x[0])
        for i in range(len(t) - 2):
            if bad[i] and bad[i + 1] and bad[i + 2]:
                out["t_untie"] = float(t[i])
                break
    else:
        bad = np.zeros(len(t), bool)
    if "wmax" in d:
        k = np.nonzero(np.asarray(d["wmax"]) < 0.1 * d["wmax"][0])[0]
        out["t_core"] = float(t[k[0]]) if len(k) else None
    if level in ("M2", "M3") and "Vcav" in d and d["Vcav"][0] > 0:
        k = np.nonzero(np.asarray(d["Vcav"]) < 0.1 * d["Vcav"][0])[0]
        out["t_cav"] = float(t[k[0]]) if len(k) else None
    if "dmin" in d:
        close = np.nonzero(np.asarray(d["dmin"]) < 2 * sigma0)[0]
        if len(close):
            i = close[0]
            changed = bad[(t >= t[i]) & (t <= t[i] + 2.0)].any()
            out["t_rec" if changed else "near_miss"] = float(t[i])
    cands = {k: out[k] for k in ("t_untie", "t_core", "t_cav") if out[k] is not None}
    if cands:
        first = min(cands, key=cands.get)
        out.update(t_life=cands[first], censored=False, first=first)
    else:
        out.update(t_life=float(min(horizon, t[-1])), censored=True, first=None)
    return out


def lifetime_class(t_life, censored, horizon, stable_drift=False):
    """PREREG §4. A run censored before T2 is only known to be past its horizon: 'intermediate' if that horizon is
    at least 10 tau0 (a lower bound), else unknown (None)."""
    if censored:
        if horizon >= S.T3 and stable_drift:
            return "stable"
        if horizon >= S.T2:
            return "long"
        return "intermediate" if horizon >= 10 else None
    if t_life < 10:
        return "short"
    if t_life >= 60:
        return "long"
    return "intermediate"


def _r2_linear(x, y):
    if len(x) < 3 or np.ptp(x) == 0:
        return 0.0
    c = np.polyfit(x, y, 1)
    res = y - np.polyval(c, x)
    tot = ((y - y.mean()) ** 2).sum()
    return float(1 - (res ** 2).sum() / tot) if tot else 0.0


def assign_cause(t, d, ev, sigma0, level, reading, mode_growth=None):
    """PREREG §6 mechanism table. Exactly one matching signature gives the cause; none or several: unclassified (A23).
    mode_growth: the instrument's fit of the core-line displacement spectrum {m, r2, duration} or None."""
    if ev.get("censored"):
        return None, []
    t = np.asarray(t, float)
    tl = ev["t_life"]
    pre = t <= tl
    hits = []
    if "dmin" in d and "Gc" in d and "eps" in d:
        dm, gc = np.asarray(d["dmin"]), np.asarray(d["Gc"])
        k = np.nonzero(pre & (dm < 2 * sigma0) & (gc > 0.5 * gc[0]))[0]
        if len(k) and abs(t[int(np.argmax(np.asarray(d["eps"])[pre]))] - tl) <= 2.0:
            hits.append("reconnect")
    if "sigma_core" in d and "dmin" in d and "wmax" in d:
        x, y = t[pre], np.asarray(d["sigma_core"])[pre] ** 2
        dm = np.asarray(d["dmin"])[pre]
        if _r2_linear(x, y) >= 0.95 and np.ptp(y) > 0 and abs(dm.max() - dm.min()) < 0.2 * dm[0] \
                and np.asarray(d["wmax"])[pre][-1] < d["wmax"][0]:
            hits.append("diffuse")
    if mode_growth and mode_growth.get("m", 0) >= 2 and mode_growth.get("r2", 0) >= 0.9 \
            and mode_growth.get("duration", 0) >= 2 and "reconnect" not in hits:
        hits.append("core_instability")
    if reading in ("R2", "R3") and "axial_flux" in d and "Gc" in d:
        af, gc = np.asarray(d["axial_flux"]), np.asarray(d["Gc"])
        ka = np.nonzero(pre & (np.abs(af) < 0.5 * abs(af[0])))[0]
        kg = np.nonzero(pre & (gc < 0.5 * gc[0]))[0]
        if len(ka) and (not len(kg) or ka[0] < kg[0]):
            hits.append("axial_breakdown")
    if level in ("M2", "M3") and ev.get("first") == "t_cav":
        hits.append("decavitate")
    return (hits[0] if len(hits) == 1 else "unclassified"), hits


# ------------------------------------------------------------------------------------------------- evidence

@dataclass
class Res:
    grid: int
    t: np.ndarray
    p: dict
    n: dict
    same_lr: dict = field(default_factory=dict)
    num_rel: dict = field(default_factory=dict)
    mirror_lr: dict = field(default_factory=dict)
    D: dict = field(default_factory=dict)
    life_p: list = field(default_factory=list)
    life_n: list = field(default_factory=list)
    # A-005 inputs: |ln(m_pmed/m_n)| per metric, D(n, p_med) per distance, the first untying of the p and n runs
    pmed_lr: dict = field(default_factory=dict)
    pmed_D: dict = field(default_factory=dict)
    t_untie: float = math.inf
    reading: str = "prereg"


@dataclass
class StratumEvidence:
    stratum: tuple
    res: list
    horizon: float
    converged: dict = field(default_factory=dict)
    effect_rich: dict = field(default_factory=dict)
    controls: dict = field(default_factory=dict)
    negative_control_pass: bool | None = None
    synthetic: bool = False
    runs: list = field(default_factory=list)
    ours_terms: int | None = None
    amendments: list = field(default_factory=list)
    instrument_failed: bool = False
    seeds_in_strata_all: bool = False      # holds in every stratum that reached its controls (grade A)
    pmed_scaled_explains: bool | None = None   # A-005 as written: scaled-box p_med matches n, D_sh in fm, <= 1e-3 to t_untie
    pmed_scaled_explains_a007: bool | None = None   # A-007: the same in each run's own box units
    reading: str = "prereg"

    def finest(self, k=2):
        return sorted(self.res, key=lambda r: r.grid)[-k:]

    def n_seeds(self):
        return min((min(len(next(iter(r.p.values()), [])), len(next(iter(r.n.values()), []))) for r in self.res), default=0)


def lr_of(mp, mn):
    """A7: ln(|m_p| / |m_n|) where both are nonzero and of the same sign, NaN elsewhere."""
    mp, mn = np.asarray(mp, float), np.asarray(mn, float)
    ok = (mp * mn > 0)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(ok, np.log(np.abs(mp) / np.abs(mn)), np.nan)


def lr_median(r: Res, m):
    return lr_of(np.median(r.p[m], 0), np.median(r.n[m], 0))


def lr_floor(r: Res, m):
    """F_m(t) in log units (PREREG §6): max of the chaos spread (A8: largest |ln(m_a/m_a')|), the numerical error
    bar ln(1 + GCI/|m|), the mirror asymmetry. Missing controls cannot lower a floor."""
    T = len(r.t)
    if (not np.size(r.same_lr.get(m, [])) or r.num_rel.get(m) is None or r.mirror_lr.get(m) is None):
        return np.full(T, np.nan)
    parts = [np.max(np.abs(np.atleast_2d(r.same_lr[m])), 0),
             np.log1p(np.abs(np.asarray(r.num_rel[m], float))),
             np.log1p(np.abs(np.asarray(r.mirror_lr[m], float)))]
    if r.reading in ("a005", "a007") and r.pmed_lr.get(m) is not None:   # A-005: sensitivity to a 0.14 % change
        parts.append(np.abs(np.asarray(r.pmed_lr[m], float)))
    return np.max(np.stack(parts), 0)


def scr(r: Res, d):
    D = r.D[d]
    if any(D.get(k) is None for k in ("pp", "nn", "num")):
        return np.full(len(r.t), np.nan)
    parts = [np.asarray(D[k], float) for k in ("pp", "nn", "num")]
    if r.reading in ("a005", "a007") and r.pmed_D.get(d) is not None:
        parts.append(np.asarray(r.pmed_D[d], float))
    den = np.maximum.reduce(parts)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where((den > 0) & np.isfinite(den), np.asarray(D["pn"], float) / den, np.nan)


def window(r: Res, horizon):
    """W = [1 tau0, min(t_life,p, t_life,n, horizon)], with the medians over seeds of t_life."""
    tl = [horizon]
    for life in (r.life_p, r.life_n):
        if life:
            tl.append(float(np.median([x[0] for x in life])))
    return (r.t >= 1.0) & (r.t <= min(tl))


TOPO_AFTER_UNTIE = ("dmin", "Wr", "adet", "ncomp")


def effect_window(r: Res, horizon, m):
    """W, and under A-005 without the samples after the first untying for dmin, Wr, adet, ncomp."""
    W = window(r, horizon)
    if r.reading in ("a005", "a007") and m in TOPO_AFTER_UNTIE:
        W = W & (r.t <= r.t_untie)
    return W


def saturated(r: Res, d="D_sh"):
    """Same-kind distance above half of D_pn (PREREG §6). Without D, nothing is saturated."""
    if d not in r.D:
        return np.zeros(len(r.t), bool)
    D = r.D[d]
    same = np.maximum(np.asarray(D["pp"], float), np.asarray(D["nn"], float))
    return same > 0.5 * np.asarray(D["pn"], float)


def finish_evidence(ev: StratumEvidence, metrics=None):
    """Fill ev.converged and ev.effect_rich from the resolutions (PREREG §7.2), using each resolution's window.
    A metric's value per grid is the time mean over W of the seed median; converged needs p and n both converged
    (GCI < 5 % of the value or < 1/3 of the p-n effect at the finest grid). The effect is the time-mean LR (D_sh:
    the time-mean D_pn), extrapolated over the three finest grids. Non-monotone triples are not converged (A24)."""
    res = sorted(ev.res, key=lambda r: r.grid)
    grids = [r.grid for r in res]
    metrics = metrics or [m for m in S.PRIMARY_SCALARS if all(m in r.p for r in res)]
    for m in metrics:
        vals = {"p": [], "n": [], "lr": []}
        for r in res:
            W = window(r, ev.horizon)
            mp, mn = np.median(r.p[m], 0)[W], np.median(r.n[m], 0)[W]
            vals["p"].append(float(mp.mean()))
            vals["n"].append(float(mn.mean()))
            vals["lr"].append(float(np.nanmean(lr_of(mp, mn))) if W.any() else math.nan)
        eff = abs(vals["p"][-1] - vals["n"][-1])
        rp, rn = richardson(grids, vals["p"]), richardson(grids, vals["n"])
        ev.converged[m] = converged(rp, eff) and converged(rn, eff)
        rl = richardson(grids, vals["lr"])
        ev.effect_rich[m] = (rl["extrap"], rl["gci"])
        ev.ladder = getattr(ev, "ladder", {})
        ev.ladder[m] = {"grids": grids, "p": vals["p"], "n": vals["n"], "lr": vals["lr"], "rich_p": rp, "rich_n": rn, "rich_lr": rl}
    if all("D_sh" in r.D for r in res):
        v = [float(np.mean(np.asarray(r.D["D_sh"]["pn"])[window(r, ev.horizon)])) for r in res]
        rd = richardson(grids, v)
        ev.effect_rich["D_sh"] = (rd["extrap"], rd["gci"])
        ev.converged["D_sh"] = converged(rd, rd["extrap"])
    return ev


# ------------------------------------------------------------------------------------------------- mirror (§7.4)

PSEUDO = ("H", "Wr")                     # flip sign under a mirror
TRACKER = ("Gc", "dmin", "Wr", "ncomp", "adet", "sigma_core", "axial_flux")   # from core lines


def mirror_residual(m, a, c):
    """PREREG §7.4 'residual ... relative': |a - c'| / max(|a|, |c'|), c' = -c for the pseudo-scalars H and Wr (A30).
    Both zero: 0. A value that cannot be computed is NaN ("unknown"), never a failure."""
    a, c = np.asarray(a, float), np.asarray(c, float)
    c = -c if m in PSEUDO else c
    den = np.maximum(np.abs(a), np.abs(c))
    with np.errstate(invalid="ignore", divide="ignore"):
        r = np.abs(a - c) / den
    return np.where((den == 0) & np.isfinite(a) & np.isfinite(c), 0.0, r)


def growth_rate(t, y, lo, hi):
    """Exponential growth rate of y over the amplitude band [lo, hi], up to its first exceedance of hi: (rate, se, n)."""
    t, y = np.asarray(t, float), np.asarray(y, float)
    over = np.nonzero(np.isfinite(y) & (y > hi))[0]
    end = over[0] if len(over) else len(y)
    k = np.zeros(len(y), bool)
    k[:end] = True
    k &= np.isfinite(y) & (y >= lo) & (y <= hi)
    if k.sum() < 5 or np.ptp(t[k]) <= 0:
        return None, None, int(k.sum())
    A = np.vstack([t[k], np.ones(k.sum())]).T
    coef, res, *_ = np.linalg.lstsq(A, np.log(y[k]), rcond=None)
    n = int(k.sum())
    resid = np.log(y[k]) - A @ coef
    s2 = float(resid @ resid) / max(1, n - 2)
    se = math.sqrt(s2 / float(((t[k] - t[k].mean()) ** 2).sum()))
    return float(coef[0]), se, n


GROWTH_DEF = ("A31 (written 2026-12-11 before it was applied): after a transient t_tr = 0.5 tau0, take each curve's "
              "level at t_tr (median over [t_tr, t_tr + 0.25 tau0]) and its saturation level (maximum before the first "
              "untying for tracker-based metrics, over W otherwise). The common amplitude band is [10 x the larger "
              "starting level, 0.1 x the smaller saturation level]; it must span at least half a decade. In that band, "
              "and before each curve first leaves it at the top, fit ln(y) = a + r t for the mirror residual and for "
              "the chaos control (the largest same-kind |ln m/m'|), with at least 5 samples each. The residual grows "
              "faster when r_mirror - r_chaos > 2 sqrt(se_m^2 + se_c^2). No band, or too few samples: unknown. "
              "v2 (added ~02:30 after v1 gave 38/39 unknown for want of a common band): without a band, a residual that "
              "never grows a decade above its own start is not faster; one that grows >= 1 decade while the chaos "
              "control does not, is faster; else unknown.")


def growth_vs_chaos(t, resid, chaos, t_end=math.inf, t_tr=0.5):
    """The A31 test (GROWTH_DEF). Returns {fires: True/False/None, rate_m, rate_c, se_m, se_c, band}."""
    t = np.asarray(t, float)
    r = np.asarray(resid, float)
    c = np.nanmax(np.abs(np.atleast_2d(np.asarray(chaos, float))), 0) if chaos is not None and np.size(chaos) else None
    out = {"fires": None, "rate_m": None, "rate_c": None, "se_m": None, "se_c": None, "band": None}
    if c is None:
        return out
    win = (t >= t_tr) & (t <= t_end)
    st = (t >= t_tr) & (t <= t_tr + 0.25)
    if not win.any() or not st.any():
        return out
    with np.errstate(all="ignore"):
        s_m, s_c = np.nanmedian(r[st]), np.nanmedian(c[st])
        S_m, S_c = np.nanmax(r[win]), np.nanmax(c[win])
    if not all(np.isfinite([s_m, s_c, S_m, S_c])) or min(s_m, s_c) <= 0:
        return out
    lo, hi = 10 * max(s_m, s_c), 0.1 * min(S_m, S_c)
    out["band"] = [float(lo), float(hi)]
    out["growth_decades"] = {"mirror": float(math.log10(S_m / s_m)), "chaos": float(math.log10(S_c / s_c))}
    if hi < lo * math.sqrt(10):
        # v2 (2026-12-11 ~02:30, after v1 left 38 of 39 rows without a common band): a residual that never grows a
        # decade above its own start is not growing, so not faster; one that grows a decade or more while the chaos
        # control does not, is faster. Otherwise unknown.
        gm, gc = S_m / s_m, S_c / s_c
        if gm < 10:
            out["fires"], out["case"] = False, "mirror residual does not grow a decade above its start"
        elif gc < 10:
            out["fires"], out["case"] = True, "mirror residual grows >= 1 decade, the chaos control does not"
        return out
    rm, sm, _ = growth_rate(t[win], r[win], lo, hi)
    rc, sc, _ = growth_rate(t[win], c[win], lo, hi)
    out.update(rate_m=rm, rate_c=rc, se_m=sm, se_c=sc)
    if rm is None or rc is None:
        return out
    out["fires"] = bool(rm - rc > 2 * math.sqrt(sm ** 2 + sc ** 2))
    return out


def mirror_check(m, t, resid, same_lr=None, t_untie=math.inf, tol=1e-3):
    """§7.4: pass (True / False / None = unknown) from the residual at the start; and 'growing faster than the chaos
    control' (True / False / None) by GROWTH_DEF. Tracker-based metrics are judged only up to the first untying."""
    t, resid = np.asarray(t, float), np.asarray(resid, float)
    r0 = resid[0] if len(resid) else math.nan
    ok = None if not np.isfinite(r0) else bool(r0 <= tol)
    g = growth_vs_chaos(t, resid, same_lr, t_end=t_untie if m in TRACKER else math.inf)
    return ok, g["fires"]


def mirror_check_detail(m, t, resid, same_lr=None, t_untie=math.inf):
    return growth_vs_chaos(t, resid, same_lr, t_end=t_untie if m in TRACKER else math.inf)


def mirror_check_old(m, t, resid, same_lr=None, t_untie=math.inf):
    """The first version of the growth flag (2026-12-11 01:30, superseded): whole-curve log slopes, kept to report
    the old counts beside the new."""
    t, resid = np.asarray(t, float), np.asarray(resid, float)
    keep = (t <= t_untie) if m in TRACKER else np.ones(len(t), bool)
    if same_lr is None or not np.size(same_lr):
        return None
    ch = np.nanmax(np.abs(np.atleast_2d(np.asarray(same_lr, float))), 0)
    def rate(y):
        k = keep & np.isfinite(y) & (y > 0) & (t > 0)
        return float(np.polyfit(t[k], np.log(y[k]), 1)[0]) if k.sum() >= 4 and np.ptp(t[k]) > 0 else None
    gm, gc = rate(resid), rate(ch)
    return None if gm is None or gc is None else bool(gm > gc)


# ------------------------------------------------------------------------------------------------- verdict rows

def _row(h, ev: StratumEvidence, verdict, reason=None, **kw):
    fin = ev.finest()
    row = {"hypothesis": h, "stratum": S.stratum_id(ev.stratum), "verdict": verdict, "reason": reason,
           "grade": kw.pop("grade", "D"), "deciding_metric": None, "statistic": None, "value": None, "interval": None,
           "threshold": None, "floor": None, "grids": [r.grid for r in fin], "n_seeds": ev.n_seeds(),
           "controls": dict(ev.controls), "ours_terms": ev.ours_terms, "amendments": list(ev.amendments),
           "synthetic": ev.synthetic, "runs": list(ev.runs)}
    row.update(kw)
    if ev.synthetic:                    # A20: never a verdict
        row["rule_output_on_synthetic"] = {"verdict": row["verdict"], "reason": row["reason"]}
        row["verdict"], row["reason"], row["grade"] = S.SYNTHETIC_VERDICT, None, None
    return row


def controls_complete(ev: StratumEvidence):
    keys = ["chaos", "ladder", "swaps", "mirror", "seeds", "negative_control"]
    return all(ev.controls.get(k) for k in keys) and len(ev.res) >= 2


def gate(h, ev: StratumEvidence):
    """The reasons that stop any verdict before the rule is applied: None, or a finished row."""
    if ev.instrument_failed:
        return _row(h, ev, "undecided", "instrument_check_failed")
    if getattr(ev, "mirror_t0_fail", None):                      # PREREG §7.4: residual above 1e-3 at the start
        return _row(h, ev, "undecided", "instrument_check_failed", detail=f"mirror residual at t = 0: {ev.mirror_t0_fail}")
    if getattr(ev, "mirror_growth_fail", None):                  # PREREG §7.4 as frozen (A31 defines "faster")
        return _row(h, ev, "undecided", "instrument_check_failed",
                    detail=f"mirror residual grows faster than the chaos control: {ev.mirror_growth_fail}")
    if not ev.res:
        return _row(h, ev, "undecided", "not_run")
    if ev.negative_control_pass is False and not explained(ev):                                         # A17, A-005, A-007
        return _row(h, ev, "undecided", "negative_control_failed",
                    detail={"a005": f"scaled-box p_med, D_sh in fm: {ev.pmed_scaled_explains}",
                            "a007": f"scaled-box p_med, D_sh in the knot's own units: {ev.pmed_scaled_explains_a007}"}.get(ev.reading))
    if ev.negative_control_pass is None:
        return _row(h, ev, "undecided", "controls_incomplete", detail="negative control unmeasured")
    if not controls_complete(ev):
        return _row(h, ev, "undecided", "controls_incomplete",
                    detail=[k for k in ["chaos", "ladder", "swaps", "mirror", "seeds", "negative_control"] if not ev.controls.get(k)])
    return None


def grade(ev: StratumEvidence, metrics, holds_in_primary=True):
    """PREREG §10, for a verdict that has been reached."""
    if not controls_complete(ev) or not all(ev.converged.get(m) for m in metrics):
        return "D"
    three = len(ev.res) >= 3
    s = ev.n_seeds()
    if three and s >= 16 and ev.seeds_in_strata_all:
        return "A"
    if three and s >= 8 and holds_in_primary:
        return "B"
    return "C"


def h0_verdict(ev: StratumEvidence):
    g = gate("H0", ev)
    if g:
        return g
    fin = ev.finest()
    metrics = [m for m in S.PRIMARY_SCALARS if all(m in r.p and m in r.n for r in fin)]
    # --- rejection: one metric (or D_sh), at both finest resolutions
    cands, best = [], None
    for m in metrics + (["D_sh"] if all("D_sh" in r.D for r in fin) else []):
        fr = []
        for r in fin:
            W = effect_window(r, ev.horizon, m)
            usable = W & ~saturated(r)                          # A9
            if m == "D_sh":
                ratio = scr(r, m)
                above = np.isfinite(ratio) & (ratio >= 3)
            else:
                lr, F = lr_median(r, m), lr_floor(r, m)
                with np.errstate(invalid="ignore"):
                    above = np.abs(lr) >= 3 * F
                above &= np.isfinite(lr) & (lr != 0)
            if not W.any():
                break
            fr.append(float((above & usable).sum() / W.sum()))
        if len(fr) == len(fin) and min(fr) >= 0.2:
            cands.append((m, min(fr)))
    for m, frac in sorted(cands, key=lambda x: -x[1]):
        if not ev.converged.get(m if m != "D_sh" else "D_sh", False):
            continue
        val, err = ev.effect_rich.get(m, (math.nan, math.inf))
        size_ok = (abs(val) >= 0.1) if m == "D_sh" else (abs(val) >= LN11)
        neg_ok = ev.negative_control_pass or explained(ev)
        if size_ok and abs(val) > err and neg_ok:
            best = (m, frac, val, err)
            break
    if best:
        m, frac, val, err = best
        return _row("H0", ev, "rejected", None, grade=grade(ev, [m]), deciding_metric=m,
                    statistic="frac_window_above_3floors (min of the two finest) and Richardson effect", value=val,
                    interval=[val - err, val + err], threshold={"frac": 0.2, "size": 0.1 if m == "D_sh" else LN11, "x_floor": 3},
                    floor=None, frac_window=frac)
    # --- support: every metric, all of W, both finest resolutions, >= 8 seeds
    blockers = []
    if ev.n_seeds() < 8:
        blockers.append(("controls_incomplete", "fewer than 8 seeds per kind"))
    for m in metrics:
        if not ev.converged.get(m):
            blockers.append(("not_converged", m))
            continue
        for r in fin:
            W = effect_window(r, ev.horizon, m)
            lr = lr_median(r, m)[W]
            if not W.any() or not np.all(np.isfinite(lr)) or np.any(np.abs(lr) >= LN11):
                blockers.append(("inside_floor", f"{m} |LR| >= ln 1.1 or undefined at N={r.grid}"))
                break
            p, n = np.asarray(r.p[m])[:, W], np.asarray(r.n[m])[:, W]
            lo, hi = bootstrap(lambda a, b: float(np.nanmean(lr_of(np.median(a, 0), np.median(b, 0)))), p, n, seed=r.grid)
            if not (lo > -LN125 and hi < LN125):
                blockers.append(("inside_floor", f"{m} 90% interval [{lo:.3g}, {hi:.3g}] not inside ±ln 1.25 at N={r.grid}"))
                break
    for d in S.DISTANCES:
        for r in fin:
            if d not in r.D:
                continue
            W = window(r, ev.horizon)
            ratio = scr(r, d)[W]
            if not W.any() or not np.all(np.isfinite(ratio)) or np.any(ratio >= 1.5):
                blockers.append(("inside_floor", f"SCR {d} >= 1.5 or undefined at N={r.grid}"))
                break
    if not blockers:
        return _row("H0", ev, "supported", None, grade=grade(ev, metrics), deciding_metric="all primary scalars and distances",
                    statistic="max |LR| over W; SCR", threshold={"LR": LN11, "interval": LN125, "SCR": 1.5})
    # --- undecided: say why. A candidate effect stopped by convergence is not_converged; else inside_floor.
    stopped = [m for m, _ in cands if not ev.converged.get(m, False)]
    if stopped:
        reason, detail = "not_converged", f"effects above 3 floors on {stopped} at both finest grids, not converged"
    elif cands:
        reason, detail = "inside_floor", f"effects above 3 floors on {[m for m, _ in cands]} but Richardson size < 10 % or error bar includes 0"
    else:
        nc = [b[1] for b in blockers if b[0] == "not_converged"]
        reason = "not_converged" if nc and not any(b[0] == "inside_floor" for b in blockers) else blockers[0][0]
        detail = "; ".join(f"{a}: {b}" for a, b in blockers[:4])
    return _row("H0", ev, "undecided", reason, detail=detail)


def explained(ev):
    """Does the scaled-box p_med explain a failed negative control, in this reading? PREREG: never. A-005 as written:
    D_sh in fm <= 1e-3 up to t_untie. A-007 (erratum to A-005): the same in each run's own box units."""
    return {"a005": ev.pmed_scaled_explains, "a007": ev.pmed_scaled_explains_a007}.get(ev.reading) is True


READINGS = ("prereg", "a005", "a007")


def with_reading(ev: StratumEvidence, reading):
    import copy
    e = copy.copy(ev)
    e.reading = reading
    e.res = [copy.copy(r) for r in ev.res]
    for r in e.res:
        r.reading = reading
    return e


def both_readings(fn, ev: StratumEvidence, **kw):
    """A-005: the PREREG rule and the A-005 rule side by side. Where they support different outcomes, the cell is
    EXPLORATORY (A-005 was written after smoke results were seen)."""
    rows = {rd: fn(with_reading(ev, rd), **kw) for rd in READINGS}
    key = lambda r: (r.get("rule_output_on_synthetic") or r)["verdict"]  # noqa: E731
    a = rows["prereg"]
    row = dict(a)
    row["readings"] = {rd: {k: x.get(k) for k in ("verdict", "reason", "grade", "deciding_metric", "value", "detail")} for rd, x in rows.items()}
    row["exploratory"] = len({key(x) for x in rows.values()}) > 1
    # A-007 is an erratum to A-005 written after results were seen: a cell decided only thanks to it is EXPLORATORY
    row["only_thanks_to_a007"] = key(rows["a007"]) != "undecided" and key(rows["a005"]) == "undecided" and key(a) == "undecided"
    if row["exploratory"] and not ev.synthetic:
        row["verdict"] = "EXPLORATORY"
        row["reason"] = "; ".join(f"{ {'prereg': 'PREREG', 'a005': 'A-005 as written', 'a007': 'A-007'}[rd]}: {x['verdict']} ({x.get('reason')})"
                                  for rd, x in rows.items())
    return row


def _tmeans(r: Res, m, W):
    return np.mean(np.asarray(r.p[m])[:, W], 1), np.mean(np.asarray(r.n[m])[:, W], 1)


def h1a_verdict(ev: StratumEvidence):
    g = gate("H1a", ev)
    if g:
        return g
    ms = ["w999", "s999"]
    fin = ev.finest()
    if not all(ev.converged.get(m) for m in ms):
        return _row("H1a", ev, "undecided", "not_converged", detail=[m for m in ms if not ev.converged.get(m)])
    stats = {}
    for r in fin:
        W = window(r, ev.horizon)
        for m in ms:
            a, b = _tmeans(r, m, W)
            fl = float(np.mean(lr_floor(r, m)[W])) if W.any() else math.nan
            if not (np.isfinite(fl) and np.isfinite(a).all() and np.isfinite(b).all() and np.all(b > 0)):
                return _row("H1a", ev, "undecided", "inside_floor", detail=f"undefined {m} ratio or floor at N={r.grid}")
            ratio = float(a.mean() / b.mean())
            ci = bootstrap(lambda x, y: float(x.mean() / y.mean()), a, b, seed=r.grid + 7)
            stats[(r.grid, m)] = (ratio, ci, fl)
    sup = all(stats[(r.grid, m)][0] >= 2 and stats[(r.grid, m)][1][0] > 1.5 and math.log(stats[(r.grid, m)][0]) >= 3 * stats[(r.grid, m)][2]
              for r in fin for m in ms)
    f = fin[-1].grid
    rej = [m for m in ms if (stats[(f, m)][0] < 1.25 and stats[(f, m)][1][1] < 2) or (stats[(f, m)][0] < 1 and stats[(f, m)][1][1] < 1)]
    worst = min(ms, key=lambda m: stats[(f, m)][0])
    kw = dict(deciding_metric=worst, statistic="time-mean ratio p/n over W (physical units)", value=stats[(f, worst)][0],
              interval=list(stats[(f, worst)][1]), floor=stats[(f, worst)][2],
              threshold={"support": ">= 2, CI low > 1.5, ln ratio >= 3 floors", "reject": "< 1.25 with CI high < 2, or n larger"},
              ratios={f"{m}@N{g}": v[0] for (g, m), v in stats.items()})
    if sup:
        return _row("H1a", ev, "supported", None, grade=grade(ev, ms), **kw)
    if rej:
        kw["deciding_metric"] = rej[0]
        return _row("H1a", ev, "rejected", None, grade=grade(ev, ms), **kw)
    return _row("H1a", ev, "undecided", "inside_floor", **kw)


def h1b_verdict(stratum, combos, p_classes, grids=(0, 0), synthetic=False, controls=None, runs=(), n_seeds=0,
                ours_terms=None, amendments=()):
    """combos: {ic: [(class, cause) at each of the two finest resolutions]}; p_classes: [class at each]."""
    ev = StratumEvidence(stratum=stratum, res=[Res(g, np.zeros(0), {}, {}) for g in grids], horizon=0,
                         controls=controls or {}, synthetic=synthetic, runs=list(runs), ours_terms=ours_terms,
                         amendments=list(amendments))
    ev.n_seeds = lambda: n_seeds  # type: ignore[method-assign]  (no ensembles of series here)
    if not combos:
        return _row("H1b", ev, "undecided", "not_run")
    if not controls_complete(ev):
        return _row("H1b", ev, "undecided", "controls_incomplete")
    if any(c is None for c in p_classes) or any(c is None for v in combos.values() for c, _ in v):
        return _row("H1b", ev, "undecided", "censored", detail="a class is unknown (censored before 10 tau0)")
    short = [ic for ic, v in combos.items() if all(c == "short" for c, _ in v)]               # A18
    p_short = any(c == "short" for c in p_classes)
    caused = [ic for ic in short if len({k for _, k in combos[ic]}) == 1 and combos[ic][0][1] not in (None, "unclassified")]
    n = len(combos)
    kw = dict(deciding_metric="share short-lived; share with one cause", statistic="fractions",
              value={"short": len(short) / n, "single_cause": (len(caused) / len(short)) if short else None},
              threshold={"support": "short >= 2/3, p not short, single cause >= 0.8",
                         "reject": "short < 1/3, or p short, or single cause < 0.5"},
              short=short, caused=caused)
    if len(short) < n / 3 or p_short or (short and len(caused) < 0.5 * len(short)):
        return _row("H1b", ev, "rejected", None, grade="C", **kw)
    if len(short) >= 2 * n / 3 and not p_short and len(caused) >= 0.8 * len(short):
        return _row("H1b", ev, "supported", None, grade="C", **kw)
    return _row("H1b", ev, "undecided", "inside_floor", **kw)          # A22


def p_order_tau(lifetimes: dict):
    """Kendall's tau between closure-deficit rank and lifetime rank (P-order: smaller deficit lives longer), so a
    perfect P-order gives tau = -1 between deficit and lifetime; returned as +1 for agreement."""
    ks = [k for k in S.CLOSURE_DEFICIT if k in lifetimes]
    if len(ks) < 3:
        return math.nan
    conc = disc = 0
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            a = S.CLOSURE_DEFICIT[ks[i]] - S.CLOSURE_DEFICIT[ks[j]]
            b = lifetimes[ks[i]] - lifetimes[ks[j]]
            if a == 0 or b == 0:
                continue
            if a * b < 0:
                conc += 1
            else:
                disc += 1
    return (conc - disc) / max(1, conc + disc)


def h1c_verdict(ev: StratumEvidence, stable_p=False, stable_n=False, drifts_equal=None):
    """Lifetimes of p and n per seed at the two finest resolutions (Res.life_p, life_n)."""
    g = gate("H1c", ev)
    if g:
        return g
    fin = ev.finest()
    H = ev.horizon
    per = []
    for r in fin:
        lp = np.array([x[0] for x in r.life_p], float)
        ln_ = np.array([x[0] for x in r.life_n], float)
        cp = np.array([x[1] for x in r.life_p], bool)
        cn = np.array([x[1] for x in r.life_n], bool)
        if cp.all() and cn.all():
            per.append(("both_censored", r))
            continue
        cls = lambda t, c, st: lifetime_class(t, c, H, st)  # noqa: E731
        classes_p = [cls(t, c, stable_p) for t, c in zip(lp, cp)]
        classes_n = [cls(t, c, stable_n) for t, c in zip(ln_, cn)]
        ordp = sorted(CLASSES.index(c) if c else -1 for c in classes_p)
        ordn = sorted(CLASSES.index(c) if c else -1 for c in classes_n)
        p_cls = ordp[(len(ordp) - 1) // 2]          # the lower median
        n_cls = ordn[(len(ordn) - 1) // 2]
        ratio = float(np.median(lp) / np.median(ln_))
        ci = bootstrap(lambda a, b: float(np.median(a) / np.median(b)), lp, ln_, seed=r.grid + 11)
        k = min(len(lp), len(ln_))
        good = [(CLASSES.index(classes_n[i]) if classes_n[i] else -1) < (CLASSES.index(classes_p[i]) if classes_p[i] else -1)
                or (not cn[i] and lp[i] / ln_[i] >= 1.5) for i in range(k)]                   # A13
        spread = max(np.ptp(lp), np.ptp(ln_))                                                # A14
        per.append(("ok", r, dict(p_cls=p_cls, n_cls=n_cls, ratio=ratio, ci=ci, pairs=float(np.mean(good)) if k else 0.0,
                                   diff=float(abs(np.median(lp) - np.median(ln_))), spread=float(spread))))
    if all(x[0] == "both_censored" for x in per):
        if H >= S.T3 and drifts_equal:
            return _row("H1c", ev, "rejected", None, grade="C", statistic="both censored at T3, drifts equal within the floor")
        return _row("H1c", ev, "undecided", "censored", detail="neither lost identity within T")
    stats = [x[2] for x in per if x[0] == "ok"]
    kw = dict(deciding_metric="t_life", statistic="median t_life ratio p/n", value=stats[-1]["ratio"],
              interval=list(stats[-1]["ci"]), floor=stats[-1]["spread"],
              threshold={"support": "p long or stable; n lower class or ratio >= 1.5 with CI > 1; >= 90 % of seed pairs",
                         "reject": "ratio CI inside [0.8, 1.25], or n outlives p with CI < 1"},
              per_resolution=[{k: (v if not isinstance(v, tuple) else list(v)) for k, v in s.items()} for s in stats])
    longp = CLASSES.index("long")
    if len(stats) == len(fin) and all(s["p_cls"] >= longp and (s["n_cls"] < s["p_cls"] or (s["ratio"] >= 1.5 and s["ci"][0] > 1))
                                       and s["pairs"] >= 0.9 and s["diff"] > s["spread"] for s in stats):
        return _row("H1c", ev, "supported", None, grade=grade(ev, []), **kw)
    f = stats[-1]                                                       # rejection: the finest resolution (A12)
    if (f["ci"][0] >= 0.8 and f["ci"][1] <= 1.25) or f["ci"][1] < 1:
        return _row("H1c", ev, "rejected", None, grade=grade(ev, []), **kw)
    return _row("H1c", ev, "undecided", "inside_floor", **kw)


def attribution(effect_pn, swaps: dict, floor):
    """swaps: {name: (effect of n given p's factor, effect of p given n's factor)}, in the units of effect_pn.
    Share of each swap = mean of the two directions' effects / effect_pn. Additive if the shares sum to 1 within
    floor / |effect_pn|."""
    if not effect_pn:
        return {"shares": {}, "largest": None, "additive": None}
    shares = {k: (abs(a) + abs(b)) / 2 / abs(effect_pn) for k, (a, b) in swaps.items() if k != "X_M"}
    tot = sum(shares.values())
    return {"shares": shares, "largest": max(shares, key=shares.get) if shares else None,
            "additive": bool(abs(tot - 1) <= abs(floor / effect_pn)), "sum": tot}


P_MED_SENTENCE = "the difference is the vacuum proton's shape; it vanishes for the in-medium proton"


def overall(rows):
    """A15. rows: one hypothesis, one row per stratum. Synthetic rows and rows without controls do not count."""
    counted = [r for r in rows if not r.get("synthetic") and r.get("reason") not in ("controls_incomplete", "not_run")
               and r["verdict"] in ("supported", "rejected", "undecided")]
    sup = [r["stratum"] for r in counted if r["verdict"] == "supported"]
    rej = [r["stratum"] for r in counted if r["verdict"] == "rejected"]
    if any(r.get("synthetic") for r in rows) and not counted:
        v = S.SYNTHETIC_VERDICT
    elif sup and rej:
        v = "depends on the reading"
    elif sup:
        v = "supported"
    elif rej:
        v = "rejected"
    else:
        v = "undecided"
    return {"verdict": v, "supported_in": sup, "rejected_in": rej, "strata_counted": [r["stratum"] for r in counted]}
