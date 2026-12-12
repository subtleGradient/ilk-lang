"""Verify archived O2b fields against the receipt and save a compact replay."""
import csv
import hashlib
import json
import math
from pathlib import Path


def summarize(row):
    n = int(row["N"])
    label = int(row["link"])
    s = math.sqrt(1 / 137.035999084)
    m = 4 * s*s / 3
    frame = Path(f"spall-{row['E']}-{row['offset']}.dat")
    assert hashlib.sha256(frame.read_bytes()).hexdigest() == row["trace_sha256"]
    frames = []
    errors = [0.] * 3
    with frame.open() as f:
        for line in f:
            t, kinetic, elastic, lost, *fields = map(float, line.split())
            assert len(fields) == 3*n
            e, u, z = fields[::3], fields[1::3], fields[2::3]
            # Reconstruct the stored energy directly from the potential.
            sim = 0.
            for x, memory in zip(e, z):
                if x < s:
                    work, w = x*x/2, x
                elif x < 2*s:
                    d = x-s
                    work = s*s/2 + s*d - d*d/2
                    w = s + d - d*d/(2*s)
                else:
                    work, w = s*s, 1.5*s
                sim += (1-m)*work + m*(w-memory)**2/2
            for j, err in enumerate([sum(e)-n*float(row["E"]), sum(x*x/2 for x in u)-kinetic, sim-elastic]):
                errors[j] = max(errors[j], abs(err))
            # Full early collision and selected later snapshots, not extrema.
            if t <= n or t/n in (2, 4, 8, 16, 32, 64, 100, 200, 500, 1000, 2000, 3000):
                frames.append([t, kinetic, elastic, lost, [round(x, 8) for x in e], [round(v, 8) for v in u]])
    assert max(errors) < 1e-8 and label >= 0
    return dict(recipe=row, spacing=1, interaction_range=1+2*s,
                columns=["time", "kinetic", "stored", "dissipated", "extension", "velocity"],
                max_abs_replay_errors=errors, frames=frames)


if __name__ == "__main__":
    with open("receipts/spall-long.csv") as f:
        rows = [r for r in csv.DictReader(f) if r["trace_sha256"] and int(r["link"])>=0]
    records = [summarize(r) for r in rows]
    chosen = next((v for v in records if v["recipe"]["status"]=="candidate"), records[0])
    Path("receipts/spall-replay.json").write_text(json.dumps(chosen, separators=(",", ":")) + "\n")
    print(chosen["recipe"], chosen["max_abs_replay_errors"])
