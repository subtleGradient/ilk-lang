#!/usr/bin/env python3
"""p and n side by side: |w| on the mid-plane of the stored `vid` field (128^3), one log colour scale for both,
labelled with time, medium and SYNTHETIC/REAL. numpy + amtstream + ffmpeg; no matplotlib.

    python3 proto/amtflow/handoff/video.py STREAMS P_RUN N_RUN OUT.mp4 [--every 1] [--axis z]
    e.g. (on tosh)  python3 proto/amtflow/handoff/video.py ~/amtflow-data/streams \
                       p.M0r2000.R1.A1.N256.s1 n.M0r2000.R1.A1.N256.s1 /tmp/pn.mp4
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "amtstream"))
import amtstream as ams  # noqa: E402

TAU0 = 0.37758
FONT = {  # 3x5 bitmap digits and letters for labels (no font files needed)
    "0": "111101101101111", "1": "010110010010111", "2": "111001111100111", "3": "111001111001111", "4": "101101111001001",
    "5": "111100111001111", "6": "111100111101111", "7": "111001001001001", "8": "111101111101111", "9": "111101111001111",
    ".": "000000000000010", " ": "000000000000000", "=": "000111000111000", "-": "000000111000000", ":": "000010000010000",
    "t": "010111010010011", "p": "111101111100100", "n": "000110101101101", "A": "010101111101101", "E": "111100111100111",
    "L": "100100100100111", "R": "110101110101101", "S": "111100111001111", "Y": "101101010010010", "N": "101111111111101",
    "T": "111010010010010", "H": "101101111101101", "I": "111010010010111", "C": "111100100100111", "M": "101111111101101",
    "e": "000111111100111", "r": "000110100100100", "u": "000101101101111", "a": "000011101101011", "/": "001001010100100",
}


def text(img, s, x, y, k=3):
    for c in s:
        g = FONT.get(c, FONT[" "])
        for i in range(5):
            for j in range(3):
                if g[i * 3 + j] == "1":
                    img[y + i * k:y + (i + 1) * k, x + j * k:x + (j + 1) * k] = 255
        x += 4 * k


def colour(lw, lo, hi):
    """log10|w| in [lo, hi] -> RGB (black-red-yellow-white)"""
    u = np.clip((lw - lo) / (hi - lo), 0, 1)
    return (np.stack([np.clip(3 * u, 0, 1), np.clip(3 * u - 1, 0, 1), np.clip(3 * u - 2, 0, 1)], -1) * 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("streams")
    ap.add_argument("p_run")
    ap.add_argument("n_run")
    ap.add_argument("out")
    ap.add_argument("--every", type=int, default=1)
    ap.add_argument("--axis", default="z")
    a = ap.parse_args()
    runs = [ams.open_run(Path(a.streams).expanduser() / r) for r in (a.p_run, a.n_run)]
    vids = [r.records("field", "vid") for r in runs]
    if not all(vids):
        sys.exit("no `vid` records: only hero-tier runs have them (use `slice_eq` with amtstream.py frames otherwise)")
    iw = runs[0].records("field", "vid")[0].meta["components"].index("w")
    m = min(len(v) for v in vids)
    ax = "xyz".index(a.axis)

    def plane(rec):
        w = rec.array()[iw]
        return np.take(w, w.shape[ax] // 2, axis=ax).astype(np.float64)

    # one log colour scale for both runs: 1e-3 .. 1 of the largest |w| on these planes over the whole run
    peak = max(float(plane(v[i]).max()) for v in vids for i in range(0, m, max(1, m // 10)))
    lo, hi = np.log10(peak) - 3, np.log10(peak)
    med = runs[0].meta["params"].get("level"), runs[0].meta["params"].get("reading"), runs[0].meta["params"].get("amplitude")
    tag = "SYNTHETIC" if any(r.meta.get("synthetic") for r in runs) else "REAL"
    tmp = Path(tempfile.mkdtemp(prefix="amtflow-video-"))
    try:
        for j, i in enumerate(range(0, m, a.every)):
            imgs = [colour(np.log10(np.maximum(plane(v[i]), 1e-30)).T[::-1], lo, hi) for v in vids]
            body = np.concatenate([imgs[0], np.zeros((imgs[0].shape[0], 4, 3), np.uint8), imgs[1]], 1).repeat(4, 0).repeat(4, 1)
            img = np.zeros((body.shape[0] + 40, body.shape[1], 3), np.uint8)
            img[40:] = body
            t = vids[0][i].t / TAU0
            text(img, f"t = {t:5.2f} tau0", 6, 6)
            text(img, f"{med[0]} {med[1]} {med[2]}  {tag}", 6, 24, k=2)
            text(img, "p", body.shape[1] // 4, 24, k=2)
            text(img, "n", 3 * body.shape[1] // 4, 24, k=2)
            h, w = img.shape[:2]
            (tmp / f"f{j:04d}.ppm").write_bytes(f"P6 {w} {h} 255\n".encode() + img.tobytes())
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", "12", "-i", str(tmp / "f%04d.ppm"),
                        "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2", "-c:v", "libx264", "-pix_fmt", "yuv420p", a.out], check=True)
        print(f"{a.out}: {j + 1} frames, t = {vids[0][0].t / TAU0:.2f}..{vids[0][m - 1].t / TAU0:.2f} tau0, "
              f"log10|w| in [{lo:.2f}, {hi:.2f}] (c/fm), {tag}, mid-plane {a.axis}")
    finally:
        shutil.rmtree(tmp)


if __name__ == "__main__":
    main()
