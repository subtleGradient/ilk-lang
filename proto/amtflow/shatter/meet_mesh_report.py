"""Read the small MEET mesh scorecard; no solver or NumPy needed."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def read():
    with (HERE/"receipts"/"meet-mesh.jsonl").open() as stream:
        meta, *rows = map(json.loads, stream)
    for name, digest in meta["sha256"].items():
        path = (HERE.parent if name.endswith(".md") else HERE)/name
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"source changed since run: {name}")
    audits = {r["seed"]: r for r in rows if "norm4" in r}
    cases = [r for r in rows if "allow" in r]
    def key(r):
        return r["seed"], r["u"], r["n"], r["layout"], r["dt"]

    primary = {key(r): r for r in cases if r["allow"]}
    tied = {key(r): r for r in cases if not r["allow"]}
    if len(audits) != 4 or len(primary) != 34 or len(primary)+len(tied) != len(cases):
        raise ValueError("incomplete or duplicated experiment")
    if set(tied) != {k for k, r in primary.items() if r.get("released")}:
        raise ValueError("release/tie mismatch")
    for k, r in tied.items():
        if r.get("trigger") != primary[k]["trigger"] or r.get("released"):
            raise ValueError(f"tie diverged before release: {k}")
    return audits, primary, tied


def relative(a, b):
    return f"{100*(a/b-1):+.5g}%" if b else "undefined"


def main():
    audits, primary, tied = read()
    all_runs = [*primary.values(), *tied.values()]
    print("outcomes", Counter(r["stop"] for r in all_runs))
    print("seed   rms64   peaks at 16/32/64   point64")
    for s, a in audits.items():
        print(s, a["rms"]["64"], *(v[0] for v in a["peak"].values()), a["peak"]["64"][1])
    print("seed u n layout dt: K0 bias vs quadrature; launch, peak; min p; ppm; stop at; trigger; samples V,W")
    for (s, u, n, layout, dt), r in primary.items():
        base = .5*(audits[s]["rms"]["64"]*u/.2)**2
        print(s, u, n, layout, dt, relative(r.get("K0", 0), base),
              *(f"{r[x]:.7g}" if x in r else "-" for x in ("v0", "peak", "min_p")),
              round(1e6*r["error"], 4) if "error" in r else "-", r["stop"], r.get("time"),
              r.get("trigger", "-"),
              *(f"{p['gap']:.7g},{p['work']:.7g}" for p in r["sample"].values()))
    print("all runs: max mass error, pin displacement/speed, geometric residual, energy error")
    print(*(max(r.get(field, 0) for r in all_runs) for field in ("mass_error", "pin", "closure", "error")))
    print("max tied |gap|", max(abs(p["gap"]) for r in tied.values() for p in r["sample"].values()))
    for k, r in tied.items():
        if r["stop"] != "tied" or any(p["work"] or p["jump"] != [0., 0.] for p in r["sample"].values()):
            print("incomplete or moving tie", k, r["stop"])
    for k, r in primary.items():
        if r["stop"] not in ("separated", "end") and r.get("time") != 0:
            print("stopped after launch", k, r["stop"], r.get("time"), r.get("stop_at"))
        if "unresolved" in r:
            print("unresolved measurement", k, r["unresolved"])
    print("target: weakest tension; min jump across steps; final min jump; W/KE-1; pitch errors; first samples")
    for k, r in primary.items():
        if r["stop"] != "separated" or "unresolved" in r:
            continue
        p = r["sample"][str(r["end"])]
        print(k, r["tension"], r["least_jump"], p["jump"][0],
              relative(p["work"], p["relative_ke"]),
              *(relative(v, p["gap"]) for v in p["raster"].values()), sorted(set(r["first"].values())))
    print("pairs: (n/layout/dt) test vs reference, onset delta, V and W change")
    for u in (.2, .15):
        a = (4, "base", .0005)
        b = (8, "base", .0005)
        pad = (4, "pad", .0005)
        for left, right in [
            (a, (6, "base", .0005)), ((6, "base", .0005), b),
            (a, (4, "base", .00025)), (b, (8, "base", .00025)),
            ((4, "base", .00025), (4, "base", .000125)),
            ((4, "turn", .0005), a), ((8, "turn", .0005), b),
            ((4, "cycle", .0005), a), (pad, a), ((4, "shift", .0005), pad)
        ]:
            if (12102, u, *right) not in primary:
                continue
            x, y = [primary[(12102, u) + k] for k in (left, right)]
            if all(r["stop"] == "separated" and "unresolved" not in r for r in (x, y)):
                t = str(x["end"])
                print(u, left, right, round(x["trigger"]-y["trigger"], 8),
                      *(relative(x["sample"][t][f], y["sample"][t][f]) for f in ("gap", "work")))
            else:
                print(u, left, right, x["stop"], y["stop"])


if __name__ == "__main__":
    main()
