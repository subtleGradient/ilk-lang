#!/usr/bin/env python3
"""Render and cut the film. Run through ./on (tosh, niced), never on gold.

    python make.py stills [--tall] [--shots a,b] [--per 3]     contact pictures of chosen moments, words on
    python make.py plates [--tall] [--shots a,b] [--small]     render the pictures without words (slow; kept and reused)
    python make.py cut    [--tall] [--small]                   words, cross-fades, mp4 of the whole film
    python make.py loop NAME [--tall] [--small]                one looping clip
--small is 1/3 size at 10 fps, for timing. Plates are redone only if missing; pass --again to redo."""
import argparse
import os
import subprocess
import sys
import time
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

import engine as E  # noqa: E402
import shots as S  # noqa: E402

OUT = Path(os.environ.get("FILM_OUT", E.HERE.parents[2] / "film-out"))
ALL = dict(S.FILM) | {k: v[1] for k, v in S.LOOPS.items()}
KEY = {n: n for n, _ in S.FILM} | {k: v[0] for k, v in S.LOOPS.items()}


def shape(a):
    W, H = (1080, 1920) if a.tall else (1920, 1080)
    return (W // 3, H // 3, 10) if a.small else (W, H, 30)


def folder(a, name):
    return OUT / ("tall" if a.tall else "wide") / ("small" if a.small else "full") / name


def seed(name, i):
    return sum(map(ord, name)) * 1009 + i


def plate(job):
    W, H, name, i, fps, path = job
    if path.exists():
        return 0
    sh = ALL[name]
    p = sh.plate(S.Fr(W, H), min(i / fps, sh.dur), seed(name, i))
    tmp = path.with_suffix(f".{os.getpid()}.tmp")
    Image.fromarray((p * 255 + 0.5).astype(np.uint8)).save(tmp, "PNG", compress_level=1)
    tmp.rename(path)
    return 1


def extra(name):
    """frames past a shot's end that the next cross-fade needs"""
    names = [n for n, _ in S.FILM]
    if name in names and names.index(name) + 1 < len(names):
        return S.DISSOLVE.get(names[names.index(name) + 1], 0)
    return 0


def frames(name, fps):
    return int(round(ALL[name].dur * fps)) + (int(round(extra(name) * fps)) if name in dict(S.FILM) else 0)


def plates(a, names, pool):
    W, H, fps = shape(a)
    jobs = []
    for n in names:
        d = folder(a, n)
        d.mkdir(parents=True, exist_ok=True)
        if a.again:
            for f in d.glob("*.png"):
                f.unlink()
        jobs += [(W, H, n, i, fps, d / f"{i:05d}.png") for i in range(frames(n, fps))]
    jobs = [j for j in jobs if not j[-1].exists()]
    t0 = time.time()
    for k, _ in enumerate(pool.imap_unordered(plate, jobs, chunksize=6 if not a.small else 3)):
        if k % 60 == 59:
            print(f"{k + 1}/{len(jobs)} plates, {(time.time() - t0) / (k + 1):.2f} s each", flush=True)
    print(f"plates: {len(jobs)} new in {time.time() - t0:.0f} s", flush=True)


def worded(job):
    """one finished frame as bytes: [(shot, frame number, weight)]"""
    W, H, fps, parts, root = job
    fr, out = S.Fr(W, H), 0
    for name, i, wt in parts:
        p = np.asarray(Image.open(root / name / f"{i:05d}.png"), np.float32) / 255
        p = p.copy()
        s = min(i / fps, ALL[name].dur)
        ALL[name].over(p, fr, s)
        S.words(p, fr, KEY[name], s)
        out = out + wt * p
    return (np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes()


def encode(a, jobs, path, pool, crf=20):
    W, H, fps = shape(a)
    path.parent.mkdir(parents=True, exist_ok=True)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                           "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-profile:v", "high",
                           "-level", "4.1", "-maxrate", "9M", "-bufsize", "18M", "-x264-params", "aq-mode=3:aq-strength=1.0:deblock=-1,-1",
                           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", str(path)], stdin=subprocess.PIPE)
    for b in pool.imap(worded, jobs, chunksize=4):
        ff.stdin.write(b)
    ff.stdin.close()
    assert ff.wait() == 0
    print(path, f"{len(jobs) / fps:.1f} s, {path.stat().st_size / 1e6:.1f} MB", flush=True)


def cut(a, pool):
    W, H, fps = shape(a)
    root, jobs, prev = folder(a, "x").parent, [], None
    for name, sh in S.FILM:
        n, f = int(round(sh.dur * fps)), int(round(S.DISSOLVE.get(name, 0) * fps))
        for i in range(n):
            if prev and i < f:
                w = S.ease((i + 1) / (f + 1))
                jobs.append((W, H, fps, [(prev[0], prev[1] + i, 1 - w), (name, i, w)], root))
            else:
                jobs.append((W, H, fps, [(name, i, 1.0)], root))
        prev = (name, n)
    encode(a, jobs, OUT / f"film-{'9x16' if a.tall else '16x9'}{'-small' if a.small else ''}.mp4", pool)


def loop(a, name, pool):
    plates(a, [name], pool)
    W, H, fps = shape(a)
    n, f, root = frames(name, fps), int(S.LOOP_FADE * fps), folder(a, "x").parent
    jobs = []
    for i in range(f // 2, n - f // 2 - (f % 2)):                    # the last second melts into the first
        j = i - (n - f)
        if j >= 0:
            w = S.ease((j + 1) / (f + 1))
            jobs.append((W, H, fps, [(name, i, 1 - w), (name, j, w)], root))
        elif i < f:
            w = S.ease((i + 1) / (f + 1))
            jobs.append((W, H, fps, [(name, n - f + i, 1 - w), (name, i, w)], root))
        else:
            jobs.append((W, H, fps, [(name, i, 1.0)], root))
    encode(a, jobs, OUT / f"{name}-{'9x16' if a.tall else '16x9'}{'-small' if a.small else ''}.mp4", pool)


def still(job):
    W, H, name, s, path = job
    sh = ALL[name]
    p = sh.plate(S.Fr(W, H), s, seed(name, int(s * 30)))
    fr = S.Fr(W, H)
    sh.over(p, fr, s)
    S.words(p, fr, KEY[name], s)
    Image.fromarray((np.clip(p, 0, 1) * 255).astype(np.uint8)).save(path)
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["stills", "plates", "cut", "loop"])
    ap.add_argument("name", nargs="?")
    ap.add_argument("--tall", action="store_true")
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--again", action="store_true")
    ap.add_argument("--shots")
    ap.add_argument("--per", type=int, default=3)
    ap.add_argument("--at", help="seconds into the shot, comma separated")
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    names = a.shots.split(",") if a.shots else [n for n, _ in S.FILM]
    with Pool(a.jobs) as pool:
        if a.what == "stills":
            W, H = (540, 960) if a.tall else (960, 540)
            d = OUT / "stills"
            d.mkdir(parents=True, exist_ok=True)
            jobs = []
            for n in names:
                T = [float(x) for x in a.at.split(",")] if a.at else [ALL[n].dur * (k + 0.6) / a.per for k in range(a.per)]
                jobs += [(W, H, n, t, d / f"{'t' if a.tall else 'w'}-{list(ALL).index(n):02d}-{n}-{t:05.2f}.png") for t in T]
            for j in jobs:
                if j[-1].exists():
                    j[-1].unlink()
            for p in pool.imap(still, jobs):
                print(p, flush=True)
        elif a.what == "plates":
            plates(a, names, pool)
        elif a.what == "cut":
            plates(a, [n for n, _ in S.FILM], pool)
            cut(a, pool)
        else:
            loop(a, a.name, pool)


if __name__ == "__main__":
    sys.exit(main())
