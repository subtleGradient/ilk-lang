"""Read the compact tosh JSONs, never count a projected hole as a ball."""
import json
from pathlib import Path


def summarize(path):
    run = json.loads(path.read_text())
    frames = run["frames"]
    assert all(frame["t"] == i/8 for i,frame in enumerate(frames))
    assert max(run["direct"]) < 1e-10
    assert run["top"] < 1 and max(f["speed"] for f in frames) <= run["top"]
    if run["extruded"]:
        assert not any(f["enclosed"] for f in frames)
    supported = [f for f in frames if f["radius"] >= .25]
    largest = max(frames,key=lambda f:f["radius"])
    print(path.stem, "speed stop", run["stop"], "last safe sample", frames[-1]["t"],
          "max radius", round(largest["radius"], 6), "at", largest["t"],
          "enclosed", largest["enclosed"], "max Kz", max(f["kinetic"][2] for f in frames),
          "ppm", max(f["de"] for f in frames)*1e6, "dp", max(f["dp"] for f in frames))
    if supported:
        print("radius >= .25, first/last/count/number enclosed:",
              supported[0]["t"],supported[-1]["t"],len(supported),sum(f["enclosed"] for f in supported))
    return frames


if __name__ == "__main__":
    paths = sorted(Path("receipts").glob("g35d-*-*-*.json"))
    for p in paths:
        summarize(p)
