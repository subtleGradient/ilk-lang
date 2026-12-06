"""AOP Di/De pilot: majority, frozen MayaZ, frozen + calibration, and a LoRA adapter on the frozen base.

    python -I run.py RUN_DIR GOLDEN_DIR MAYAZ_SRC [--device cuda] [--epochs 6] [--rank 8]

RUN_DIR holds windows.jsonl + split_manifest.json from data.py. Writes RUN_DIR/adapter/ (lora.npz +
adapter.json), RUN_DIR/results.json (aggregate metrics, safe to commit) and RUN_DIR/preds.jsonl (per window;
research-only data). Every choice (epoch, adapter temperature, calibration) uses train or valid only; the test
split is scored once per arm at the end.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from mayaz_torch import DEFAULT_TARGETS, LoraCfg, MayazTorch, load_f32  # noqa: E402

KEYS = ["inner", "outer"]  # option order in every item; the model is order-invariant (shared positions)


def render_all(rows, src, golden, man):
    sys.path.insert(0, str(src))
    from mayaz.model.render import TextEncoder, render_item
    from mayaz.text import option_text
    tok = TextEncoder(golden / "tokenizer.json") if (golden / "tokenizer.json").exists() else TextEncoder()
    opts = [{"key": k, "text": option_text("choice", k, man["options"][k][1])} for k in KEYS]
    return [render_item({"type": "choice", "state": r["state"], "question": man["question"], "options": opts}, tok)
            for r in rows], tok.pad_id


def collate(rs, pad):
    b, L = len(rs), max(len(r.input_ids) for r in rs)
    out = {"input_ids": np.full((b, L), pad, np.int64), "position_ids": np.zeros((b, L), np.int64),
           "segment_ids": np.full((b, L), -1, np.int64), "q_mask": np.zeros((b, L), bool),
           "opt_start": np.zeros((b, 2), np.int64), "opt_end": np.zeros((b, 2), np.int64), "opt_mask": np.ones((b, 2), bool)}
    for i, r in enumerate(rs):
        n = len(r.input_ids)
        out["input_ids"][i, :n], out["position_ids"][i, :n], out["segment_ids"][i, :n] = r.input_ids, r.position_ids, r.segment_ids
        out["q_mask"][i, r.q_start:r.q_end] = True
        out["opt_start"][i], out["opt_end"][i] = r.opt_start, r.opt_end
    return out


def logits(model, rs, pad, bs=32):
    model.eval()
    out = []
    with torch.no_grad():
        for i in range(0, len(rs), bs):
            out.append(model(collate(rs[i:i + bs], pad)).float().cpu().numpy())
    return np.concatenate(out)


# ---- metrics
def f1s(y, yhat):
    per = {}
    for c in (0, 1):
        tp, fp, fn = np.sum((yhat == c) & (y == c)), np.sum((yhat == c) & (y != c)), np.sum((yhat != c) & (y == c))
        p = tp / (tp + fp) if tp + fp else 0.0
        r = tp / (tp + fn) if tp + fn else 0.0
        per[KEYS[c]] = {"precision": p, "recall": r, "f1": 2 * p * r / (p + r) if p + r else 0.0, "support": int(np.sum(y == c))}
    return (per["inner"]["f1"] + per["outer"]["f1"]) / 2, per


def ece(y, p1, bins=10):
    conf = np.maximum(p1, 1 - p1)
    correct = ((p1 >= 0.5).astype(int) == y)
    e = 0.0
    for lo in np.linspace(0, 1, bins + 1)[:-1]:
        m = (conf >= lo) & (conf < lo + 1 / bins) if lo < 1 - 1 / bins else (conf >= lo)
        if m.any():
            e += m.mean() * abs(correct[m].mean() - conf[m].mean())
    return float(e)


def person_level(people, y, p1):
    """mean window log-probability per person"""
    ps = sorted(set(people))
    idx = {p: [i for i, q in enumerate(people) if q == p] for p in ps}
    eps = 1e-6
    lp = np.array([np.mean(np.log(p1[idx[p]] + eps) - np.log(1 - p1[idx[p]] + eps)) for p in ps])
    return np.array([y[idx[p][0]] for p in ps]), 1 / (1 + np.exp(-lp))


def report(y, p1, people, rng_seed=0, n_boot=2000):
    yhat = (p1 >= 0.5).astype(int)
    mf1, per = f1s(y, yhat)
    py, pp = person_level(people, y, p1)
    pmf1, pper = f1s(py, (pp >= 0.5).astype(int))
    conf = np.maximum(p1, 1 - p1)
    buckets = {}
    for lo, hi in ((0.5, 0.6), (0.6, 0.7), (0.7, 0.8), (0.8, 1.01)):
        m = (conf >= lo) & (conf < hi)
        buckets[f"{lo:.1f}-{min(hi, 1):.1f}"] = {"n": int(m.sum()), "acc": float((yhat[m] == y[m]).mean()) if m.any() else None}
    # bootstrap over people
    ps = sorted(set(people))
    idx = {p: np.array([i for i, q in enumerate(people) if q == p]) for p in ps}
    rng = np.random.default_rng(rng_seed)
    boots = []
    for _ in range(n_boot):
        ii = np.concatenate([idx[ps[j]] for j in rng.integers(0, len(ps), len(ps))])
        boots.append(f1s(y[ii], yhat[ii])[0])
    return {"macro_f1": mf1, "macro_f1_ci95": [float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))],
            "accuracy": float((yhat == y).mean()), "per_class": per, "ece10": ece(y, p1),
            "brier": float(np.mean((p1 - y) ** 2)), "nll": float(-np.mean(np.log(np.where(y == 1, p1, 1 - p1) + 1e-9))),
            "pred_outer_rate": float(yhat.mean()), "confidence_buckets": buckets,
            "person_macro_f1": pmf1, "person_accuracy": float(((pp >= 0.5) == py).mean()), "person_per_class": pper,
            "n_windows": int(len(y)), "n_people": len(ps)}


def paired_diff(y, pa, pb, people, n_boot=2000, seed=1):
    ps = sorted(set(people))
    idx = {p: np.array([i for i, q in enumerate(people) if q == p]) for p in ps}
    rng = np.random.default_rng(seed)
    d = []
    for _ in range(n_boot):
        ii = np.concatenate([idx[ps[j]] for j in rng.integers(0, len(ps), len(ps))])
        d.append(f1s(y[ii], (pa[ii] >= .5).astype(int))[0] - f1s(y[ii], (pb[ii] >= .5).astype(int))[0])
    return {"delta": f1s(y, (pa >= .5).astype(int))[0] - f1s(y, (pb >= .5).astype(int))[0],
            "ci95": [float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))]}


def fit_platt(dz, y):
    """p(outer) = sigmoid(a * dz + b), fitted by Newton on log-loss; dz = z_outer - z_inner"""
    a, b = 1.0, 0.0
    for _ in range(100):
        p = 1 / (1 + np.exp(-(a * dz + b)))
        g = np.array([np.sum((p - y) * dz), np.sum(p - y)])
        w = p * (1 - p)
        Hm = np.array([[np.sum(w * dz * dz), np.sum(w * dz)], [np.sum(w * dz), np.sum(w)]]) + 1e-6 * np.eye(2)
        a, b = np.array([a, b]) - np.linalg.solve(Hm, g)
    return float(a), float(b)


def fit_temperature(dz, y):
    ts = np.exp(np.linspace(np.log(0.1), np.log(20), 400))
    nll = [-np.mean(np.log(np.where(y == 1, 1 / (1 + np.exp(-dz / t)), 1 / (1 + np.exp(dz / t))) + 1e-9)) for t in ts]
    return float(ts[int(np.argmin(nll))])


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run", type=Path)
    ap.add_argument("golden", type=Path)
    ap.add_argument("src", type=Path)
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--epochs", type=int, default=6)
    ap.add_argument("--rank", type=int, default=8)
    ap.add_argument("--alpha", type=float, default=16.0)
    ap.add_argument("--lr", type=float, default=5e-4)
    ap.add_argument("--bs", type=int, default=16)
    ap.add_argument("--targets", default=DEFAULT_TARGETS)
    ap.add_argument("--tag", default="lora")
    a = ap.parse_args()
    torch.manual_seed(0)
    man = json.loads((a.run / "split_manifest.json").read_text())
    rows = [json.loads(l) for l in (a.run / "windows.jsonl").read_text().splitlines()]
    rend, pad = render_all(rows, a.src, a.golden, man)
    sp = {s: [i for i, r in enumerate(rows) if r["split"] == s] for s in ("train", "valid", "test")}
    y = np.array([KEYS.index(r["key"]) for r in rows])
    people = [r["person"] for r in rows]
    temps = json.loads((a.golden / "temperatures.json").read_text())
    T0 = temps["by_key"]["choice|2"]
    base_w = load_f32(a.golden / "weights.f32")
    dev = a.device

    # ---- frozen base (identical to onnxruntime: adapters/parity.py)
    base = MayazTorch(base_w).to(dev)
    z0 = logits(base, rend, pad)
    dz0 = z0[:, 1] - z0[:, 0]
    tr, va, te = (np.array(sp[s]) for s in ("train", "valid", "test"))
    prior = y[tr].mean()
    pa, pb = fit_platt(dz0[tr], y[tr])
    arms_p = {"majority": np.full(len(rows), prior),
              "frozen": 1 / (1 + np.exp(-dz0 / T0)),
              "frozen_calibrated": 1 / (1 + np.exp(-(pa * dz0 + pb)))}
    valid = {k: report(y[va], v[va], [people[i] for i in va]) for k, v in arms_p.items()}

    # ---- LoRA on the frozen base
    cfg = LoraCfg(rank=a.rank, alpha=a.alpha, targets=a.targets)
    m = MayazTorch(base_w, lora=cfg).to(dev)
    params = list(m.A.values()) + list(m.B.values())
    n_params = sum(p.numel() for p in params)
    opt = torch.optim.AdamW(params, lr=a.lr, weight_decay=0.01)
    steps = a.epochs * ((len(tr) + a.bs - 1) // a.bs)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=a.lr, total_steps=steps, pct_start=0.1)
    rng = np.random.default_rng(0)
    best, hist = None, []
    t0 = time.time()
    for ep in range(a.epochs):
        m.train()
        order = rng.permutation(tr)
        tot = 0.0
        for i in range(0, len(order), a.bs):
            b = order[i:i + a.bs]
            z = m(collate([rend[j] for j in b], pad))
            loss = F.cross_entropy(z, torch.as_tensor(y[b], device=dev))
            opt.zero_grad()
            loss.backward()
            opt.step()
            sched.step()
            tot += loss.item() * len(b)
        zv = logits(m, [rend[j] for j in va], pad)
        dzv = zv[:, 1] - zv[:, 0]
        Tv = fit_temperature(dzv, y[va])
        rv = report(y[va], 1 / (1 + np.exp(-dzv / Tv)), [people[i] for i in va], n_boot=200)
        hist.append({"epoch": ep + 1, "train_loss": tot / len(tr), "valid_macro_f1": rv["macro_f1"],
                     "valid_nll": rv["nll"], "valid_T": Tv})
        print(json.dumps(hist[-1]), flush=True)
        if best is None or rv["macro_f1"] > best[0]:
            best = (rv["macro_f1"], ep + 1, Tv, m.lora_state())
    train_s = time.time() - t0
    m.load_lora_state(best[3])
    zl = logits(m, rend, pad)
    dzl = zl[:, 1] - zl[:, 0]
    arms_p[a.tag] = 1 / (1 + np.exp(-dzl / best[2]))
    valid[a.tag] = report(y[va], arms_p[a.tag][va], [people[i] for i in va])

    # ---- adapter artifact
    ad = a.run / f"adapter-{a.tag}"
    ad.mkdir(exist_ok=True)
    np.savez(ad / "lora.npz", **best[3])
    meta = {"format": "mayaz-lora-v1", "base": {"weights.f32_sha256": sha256(a.golden / "weights.f32"),
                                                "floats": 17684480},
            "rank": cfg.rank, "alpha": cfg.alpha, "targets": cfg.names, "temperature": best[2],
            "task": {"name": "aop-di-de", "type": "choice", "question": man["question"],
                     "options": {k: man["options"][k][1] for k in KEYS}},
            "trained": {"epochs": a.epochs, "best_epoch": best[1], "lr": a.lr, "bs": a.bs, "seed": 0,
                        "windows_sha256": man["windows_sha256"], "device": torch.cuda.get_device_name() if dev == "cuda" else "cpu",
                        "train_seconds": round(train_s, 1)},
            "params": n_params, "lora_npz_sha256": sha256(ad / "lora.npz")}
    (ad / "adapter.json").write_text(json.dumps(meta, indent=1) + "\n")

    # ---- test, once per arm
    pt = [people[i] for i in te]
    test = {k: report(y[te], v[te], pt) for k, v in arms_p.items()}
    best_base = max(("majority", "frozen", "frozen_calibrated"), key=lambda k: valid[k]["macro_f1"])
    out = {"tag": a.tag, "primary": "test window-level macro-F1", "frozen_T": T0, "calibration": {"a": pa, "b": pb},
           "train_prior_outer": float(prior), "lora": {k: meta[k] for k in ("rank", "alpha", "temperature", "params")},
           "best_epoch": best[1], "history": hist, "valid": valid, "test": test,
           "best_baseline_by_valid": best_base,
           "test_paired_delta_vs_best_baseline": paired_diff(y[te], arms_p[a.tag][te], arms_p[best_base][te], pt),
           "test_paired_delta_vs_frozen": paired_diff(y[te], arms_p[a.tag][te], arms_p["frozen"][te], pt),
           "adapter_bytes": (ad / "lora.npz").stat().st_size, "train_seconds": round(train_s, 1)}
    (a.run / f"results-{a.tag}.json").write_text(json.dumps(out, indent=1) + "\n")
    with open(a.run / f"preds-{a.tag}.jsonl", "w") as f:
        for i in range(len(rows)):
            f.write(json.dumps({"i": i, "split": rows[i]["split"], "y": int(y[i]),
                                **{k: float(v[i]) for k, v in arms_p.items()}}) + "\n")
    for k in arms_p:
        r = test[k]
        print(f"TEST {k:18s} macroF1 {r['macro_f1']:.3f} {np.round(r['macro_f1_ci95'], 3)} acc {r['accuracy']:.3f} "
              f"ECE {r['ece10']:.3f} brier {r['brier']:.3f} person-mF1 {r['person_macro_f1']:.3f}")
    print("delta vs", best_base, out["test_paired_delta_vs_best_baseline"])


if __name__ == "__main__":
    main()
