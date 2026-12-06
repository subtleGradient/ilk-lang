"""AOP interview pilot: person-grouped split and speaker windows for the Di/De Mayaz item (pre-registered in
.tasks/task-mayaz-aop-interview-finetune.md). Reads the three parquet files of the HF dataset at revision
425686a02827b3de1f30c72a510baebf3f4f7453 and writes windows.jsonl (research-only data: keep it out of git) and
split_manifest.json (people per split, counts, hashes, leakage audit: safe to commit).

    python -I data.py DATASET_DIR OUT_DIR
"""
from __future__ import annotations

import collections
import glob
import hashlib
import json
import random
import re
import sys
from pathlib import Path

import pandas as pd

SEED = 20261206
REVISION = "425686a02827b3de1f30c72a510baebf3f4f7453"
TARGET = "Di/De"
QUESTION = ("Judging only from how this person talks, do they mainly decide from their own inner values and "
            "reasoning, or by attending to other people and shared standards?")
# option key -> (label value, description). Rendered as "<humanized key>: <description>".
OPTIONS = {"inner": ("Di", "decides from their own personal values or private reasoning"),
           "outer": ("De", "decides by attending to other people, the group, or what is accepted and works")}
LABEL_TO_KEY = {v[0]: k for k, v in OPTIONS.items()}
MIN_CHARS, MAX_CHARS = 400, 1400
HOST_VIDEOS = 10
CAP = {"train": 40, "valid": 16, "test": 16}
FRAC = {"test": 0.25, "valid": 0.15}
DISCLOSURE = re.compile(r"\b(introvert\w*|extrovert\w*|extravert\w*|myers|briggs|mbti|enneagram|"
                        r"objective personality|personality type|[ie][ns][tf][jp]s?)\b", re.I)


def load(ds: Path) -> pd.DataFrame:
    parts = [pd.read_parquet(glob.glob(str(ds / "data" / f"{s}-*.parquet"))[0]).assign(orig=s)
             for s in ("train", "valid", "test")]
    return pd.concat(parts, ignore_index=True)


# name parts that are also common English words: masked only as part of the full name
COMMON = set("will clear day brand rose west speaks amen van unknown ware hart hawk dye crews burr cain brown dr. jr. "
             "les mark bill gene dale ken tai lok sena honda hof sears holmes smith jones james thomas lee ali "
             "patrick".split())


def name_masker(names):
    toks = set()
    for n in names:
        toks.add(n.lower())
        for t in n.lower().split():
            if len(t) >= 3 and t not in COMMON:
                toks.add(t)
    pat = re.compile(r"\b(" + "|".join(sorted((re.escape(t) for t in toks), key=len, reverse=True)) + r")\b")
    return lambda s: pat.sub("someone", s)


def split_people(d: pd.DataFrame) -> dict[str, str]:
    per = d.groupby("name").agg(label=(TARGET, "first"), videos=("id", "nunique"))
    rng = random.Random(SEED)
    out = {n: "train" for n in per.index[per.videos >= HOST_VIDEOS]}
    for lab in sorted(per.label.unique()):
        pool = sorted(per.index[(per.label == lab) & (per.videos < HOST_VIDEOS)])
        rng.shuffle(pool)
        total = int((per.label == lab).sum())
        nt, nv = round(total * FRAC["test"]), round(total * FRAC["valid"])
        for i, n in enumerate(pool):
            out[n] = "test" if i < nt else "valid" if i < nt + nv else "train"
    return out


def windows(d: pd.DataFrame, mask) -> list[dict]:
    rows = []
    for (vid, spk), g in d.sort_values("start").groupby(["id", "speaker_id"], sort=True):
        buf, first = [], None
        for t in g.itertuples():
            text = (t.text or "").strip()
            if not text or DISCLOSURE.search(text):
                continue
            text = mask(text.lower())
            if buf and len(" ".join(buf)) + 1 + len(text) > MAX_CHARS:
                rows.append((vid, spk, g.name.iloc[0], g[TARGET].iloc[0], first, " ".join(buf)))
                buf = []
            if not buf:
                first = t.start
            buf.append(text[:MAX_CHARS])
        if buf:
            rows.append((vid, spk, g.name.iloc[0], g[TARGET].iloc[0], first, " ".join(buf)))
    return [{"video": v, "speaker": s, "person": n, "label": lab, "start": int(st), "state": txt}
            for v, s, n, lab, st, txt in rows if len(txt) >= MIN_CHARS]


def shingles(s, n=8):
    w = s.split()
    return {" ".join(w[i:i + n]) for i in range(max(len(w) - n + 1, 0))}


def main():
    ds, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    d = load(ds)
    who = split_people(d)
    held = {n for n, s in who.items() if s != "train"}
    held_videos = set(d.loc[d.name.isin(held), "id"])
    w = windows(d, name_masker(d.name.unique()))
    rng = random.Random(SEED)
    by = collections.defaultdict(list)
    dropped_train_windows = 0
    for r in w:
        s = who[r["person"]]
        if s == "train" and r["video"] in held_videos:
            dropped_train_windows += 1
            continue
        by[(s, r["person"])].append(r)
    keep = []
    for (s, p), rs in sorted(by.items()):
        rng.shuffle(rs)
        for r in rs[:CAP[s]]:
            keep.append({**r, "split": s, "key": LABEL_TO_KEY[r["label"]]})
    # leakage audit
    tr = [r for r in keep if r["split"] == "train"]
    te = [r for r in keep if r["split"] != "train"]
    lines_train = set(t.strip().lower() for t in d.loc[~d.id.isin(held_videos), "text"] if len(t.strip()) >= 60)
    lines_held = set(t.strip().lower() for t in d.loc[d.name.isin(held), "text"] if len(t.strip()) >= 60)
    sh_tr = set().union(*(shingles(r["state"]) for r in tr))
    overlap = [len(shingles(r["state"]) & sh_tr) / max(len(shingles(r["state"])), 1) for r in te]
    assert not ({r["person"] for r in tr} & {r["person"] for r in te}), "person leak"
    assert not ({r["video"] for r in tr} & {r["video"] for r in te}), "video leak"
    (out / "windows.jsonl").write_text("".join(json.dumps(r) + "\n" for r in keep))
    count = collections.Counter((r["split"], r["key"]) for r in keep)
    people = {s: sorted({r["person"] for r in keep if r["split"] == s}) for s in CAP}
    man = {
        "dataset": "ThingsThatDoStuff/aop-dataset-2022-11-10-interview-lines-by-youtube", "revision": REVISION,
        "parquet_sha256": {Path(f).name: hashlib.sha256(Path(f).read_bytes()).hexdigest()
                           for f in sorted(glob.glob(str(ds / "data" / "*.parquet")))},
        "seed": SEED, "target": TARGET, "question": QUESTION, "options": OPTIONS,
        "window_chars": [MIN_CHARS, MAX_CHARS], "caps": CAP, "host_videos": HOST_VIDEOS, "fractions": FRAC,
        "windows": {f"{s}/{k}": n for (s, k), n in sorted(count.items())},
        "people": {s: len(v) for s, v in people.items()},
        "people_by_label": {s: dict(collections.Counter(r["key"] for r in {x["person"]: x for x in keep
                                                                           if x["split"] == s}.values()))
                            for s in CAP},
        "people_lists": people,
        "audit": {"train_windows_dropped_for_sharing_a_heldout_video": dropped_train_windows,
                  "person_overlap": 0, "video_overlap": 0,
                  "heldout_lines_>=60c_also_in_train_lines": len(lines_train & lines_held),
                  "heldout_windows_8gram_overlap_with_train": {
                      "max": round(max(overlap), 4), "mean": round(sum(overlap) / len(overlap), 5),
                      "n_over_0.2": sum(o > 0.2 for o in overlap)}},
        "windows_sha256": hashlib.sha256((out / "windows.jsonl").read_bytes()).hexdigest(),
    }
    (out / "split_manifest.json").write_text(json.dumps(man, indent=1) + "\n")
    print(json.dumps({k: man[k] for k in ("windows", "people", "people_by_label", "audit")}, indent=1))


if __name__ == "__main__":
    main()
