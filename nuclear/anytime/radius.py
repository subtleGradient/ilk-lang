"""Anytime estimates of nuclear rms charge radius (fm).

    python radius.py 20 28
    python radius.py --chart --output chart.csv --dev dev.csv
    python radius.py --chart-file coordinates.csv --benchmark

The grid covers Z=1..118, N=0..184; its inclusion of a coordinate is not
evidence that the isotope exists. --chart-file takes a Z,N-only CSV instead.
--output atomically replaces a CSV snapshot at each completed stage. Stdout
streams whole stages sequentially. Only --dev may contain reference radii.
"""

import argparse
from contextlib import redirect_stdout
import csv
import os
from pathlib import Path
import statistics
import subprocess
import sys
import tempfile
import time

import numpy as np


def _coordinates(z, n):
    z, n = np.broadcast_arrays(z, n)
    for values, minimum in ((z, 1), (n, 0)):
        if (values.dtype.kind not in "fiu" or not np.all(np.isfinite(values))
                or np.any(values < minimum) or np.any(values != np.floor(values))
                or np.any(values > 2**31 - 1)):
            raise ValueError("expected integer counts: Z >= 1, N >= 0 (32-bit)")
    return z.astype(np.float64), n.astype(np.float64)


def baseline(z, n):
    """Uniform charged sphere: sqrt(3/5) * 1.2 fm * A^(1/3); broadcasts."""
    z, n = _coordinates(z, n)
    return np.sqrt(3 / 5) * 1.2 * np.cbrt(z + n)


def _read(path, dev=False):
    fields = {"Z", "N", "r_fm", "fold"} if dev else {"Z", "N"}
    rows = {}
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if set(reader.fieldnames or ()) != fields or len(reader.fieldnames) != len(fields):
            raise ValueError(f"{path}: expected columns {', '.join(sorted(fields))}")
        for row in reader:
            try:
                if dev:
                    fold = int(row["fold"])
                    if fold < 0:
                        continue  # Reserved rows never enter label parsing or fitting.
                key = int(row["Z"]), int(row["N"])
                if key in rows or None in row:
                    raise ValueError("duplicate coordinate or extra column")
                if dev:
                    radius = float(row["r_fm"])
                    if not np.isfinite(radius) or radius <= 0:
                        raise ValueError("expected positive finite radius")
                    rows[key] = radius, fold
                else:
                    rows[key] = None
            except (ValueError, TypeError, AttributeError) as exc:
                raise ValueError(f"{path}:{reader.line_num}: {exc}") from exc
    if not rows:
        raise ValueError(f"{path}: empty input")
    keys = sorted(rows) if dev else list(rows)
    z, n = np.array(keys, dtype=np.float64).T
    _coordinates(z, n)
    if dev:
        return z, n, np.array([rows[k][0] for k in keys]), np.array([rows[k][1] for k in keys])
    return z, n


def _smooth(z, n, tz, tn, residual):
    """Compact kernel in (Z,N); omit exact matches, shrink sparse estimates."""
    delta = np.empty(len(z))
    support = np.empty(len(z), dtype=bool)
    size = max(1, 200_000 // len(tz))
    for start in range(0, len(z), size):
        chunk = slice(start, start + size)
        d2 = ((z[chunk, None] - tz) / 4)**2 + ((n[chunk, None] - tn) / 8)**2
        w = np.maximum(1 - d2, 0)**2
        w[d2 == 0] = 0
        total = w.sum(axis=1)
        support[chunk] = total > 0
        delta[chunk] = (w * residual).sum(axis=1) / (1 + total)
    return delta, support


def _refine(z, n, dev):
    tz, tn, labels, folds = _read(dev, dev=True)
    groups = np.unique(folds)
    if len(groups) < 2:
        raise ValueError("dev CSV must contain at least two distinct inner folds")
    residual = labels - baseline(tz, tn)
    held = np.empty_like(residual)
    for fold in groups:
        test = folds == fold
        held[test], _ = _smooth(tz[test], tn[test], tz[~test], tn[~test], residual[~test])
    # Out-of-fold least-squares scale. Zero is the baseline candidate.
    norm = np.dot(held, held)
    scale = np.clip(np.dot(held, residual) / norm, 0, 1) if norm else 0
    delta, support = _smooth(z, n, tz, tn, residual)
    return scale * delta, support


def _emit(stream, z, n, values, domains, stage, single, header):
    if single:
        print(f"Z={int(z[0])} N={int(n[0])}: rms charge radius {values[0]:.5f} fm"
              f" ({stage}; {domains[0]})", file=stream)
    else:
        writer = csv.writer(stream, lineterminator="\n")
        if header:
            writer.writerow(("Z", "N", "r_fm", "stage", "domain"))
        writer.writerows((int(i), int(j), f"{r:.8f}", stage, d)
                         for i, j, r, d in zip(z, n, values, domains))
    stream.flush()


def _publish(args, z, n, values, domains, stage):
    if args.output is None:
        _emit(sys.stdout, z, n, values, domains, stage, bool(args.pair), stage == "baseline")
        return
    tmp = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="",
                                      dir=args.output.parent, delete=False)
    try:
        with tmp:
            _emit(tmp, z, n, values, domains, stage, False, True)
            os.fsync(tmp.fileno())
        os.replace(tmp.name, args.output)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


def _solve(args):
    if args.chart_file:
        z, n = _read(args.chart_file)
    elif args.chart:
        z, n = np.repeat(np.arange(1, 119), 185), np.tile(np.arange(185), 118)
    else:
        z, n = (np.array([x]) for x in args.pair)
    values = baseline(z, n)
    # Flags describe the bulk approximation, not binding or measured accuracy.
    fragile = (z + n < 16) | (n < 0.8*z) | (n > 1.8*z)
    domains = np.where(fragile, "bulk-extrapolation", "bulk-heuristic")
    _publish(args, z, n, values, domains, "baseline")
    if args.dev:
        delta, supported = _refine(z, n, args.dev)
        domains = np.char.add(domains, np.where(supported, ";near-dev", ";outside-dev-support"))
        _publish(args, z, n, values + delta, domains, "refined")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pair", nargs="*", type=int, metavar="COUNT", help="Z N")
    parser.add_argument("--chart", action="store_true", help="entire rectangular grid")
    parser.add_argument("--chart-file", type=Path, help="coordinate-only Z,N CSV")
    parser.add_argument("--dev", type=Path, help="curated dev-only Z,N,r_fm,fold CSV; only fold >= 0 is used")
    parser.add_argument("--output", type=Path, help="atomically replaced CSV (even for one pair)")
    parser.add_argument("--benchmark", action="store_true", help="chart timings, CSV to null sink")
    args = parser.parse_args()
    if (sum(map(bool, (args.pair, args.chart, args.chart_file))) != 1
            or len(args.pair) not in (0, 2)):
        parser.error("choose one Z N pair, --chart, or --chart-file")
    try:
        if args.output and any(p and p.resolve() == args.output.resolve()
                               for p in (args.dev, args.chart_file)):
            parser.error("--output must differ from input files")
        if args.benchmark:
            if args.output or args.pair:
                parser.error("--benchmark needs a chart and no --output")
            argv = [sys.executable, __file__]
            argv += ["--chart"] if args.chart else ["--chart-file", str(args.chart_file)]
            if args.dev:
                argv += ["--dev", str(args.dev)]
            start = time.perf_counter()
            subprocess.run(argv, stdout=subprocess.DEVNULL, check=True)
            cold = time.perf_counter() - start
            with open(os.devnull, "w") as sink, redirect_stdout(sink):
                _solve(args)
                warm = []
                for _ in range(5):
                    start = time.perf_counter()
                    _solve(args)
                    warm.append(time.perf_counter() - start)
            print(f"Chart to CSV null sink: cold process {cold*1000:.2f} ms;"
                  f" warm median (5 runs) {statistics.median(warm)*1000:.2f} ms")
        else:
            _solve(args)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(1, f"radius: {exc}\n")


if __name__ == "__main__":
    main()
