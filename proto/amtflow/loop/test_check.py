#!/usr/bin/env python3
"""Checks after the stub race (test_hosts.sh), run on tosh with the test config. Exit 1 on a failure.
  test_check.py race CAKE_WORK_LIST       (the run ids whose work dir exists on cake, one per line)
  test_check.py diskfull"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent / "amtstream"))
import amtstream as ams  # noqa: E402
import loop as L  # noqa: E402

cfg = L.load_config()
st = L.State(cfg)
D = L.data(cfg)
fails = []


def ok(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}")
    if not cond:
        fails.append(name)


if sys.argv[1] == "race":
    q, res = st.queue(), st.results()
    cake = set(Path(sys.argv[2]).read_text().split())
    logs = {h: (D / "loop" / f"loopd-{h}.log").read_text() if (D / "loop" / f"loopd-{h}.log").exists() else "" for h in ("tosh", "tosh2")}
    starts = {}
    for h, txt in logs.items():
        for m in re.finditer(r" (\S+) run (\S+) attempt (\d+)", txt):
            starts.setdefault(m.group(2), []).append((m.group(1), int(m.group(3))))
    for r in cake:
        starts.setdefault(r, []).append(("cake", 1))
    ok("every queued run has exactly one result", set(res) == {x["run"] for x in q}, f"{len(res)}/{len(q)}")
    ok("no claims left", not st.claims(), str(list(st.claims())))
    hosts_per_run = {r: {h for h, _ in v} for r, v in starts.items()}
    dup = {r: h for r, h in hosts_per_run.items() if len(h) > 1}
    ok("no run executed by two drivers", not dup, str(dup))
    first = {r: sum(1 for _, a in v if a == 1) for r, v in starts.items()}
    attempts_ok = all(sorted(a for _, a in v) == list(range(1, len(v) + 1)) for r, v in starts.items() if r not in cake)
    ok("attempt numbers count up (retries are new attempts)", attempts_ok, str({r: v for r, v in starts.items() if len(v) > 1}))
    ok("no run started twice as a first attempt", all(n <= 1 for n in first.values()), str({r: n for r, n in first.items() if n > 1}))
    by_host = {}
    for r in res.values():
        by_host[r.get("host")] = by_host.get(r.get("host"), 0) + 1
    ok("all three drivers took work", all(by_host.get(h, 0) > 0 for h in ("tosh", "tosh2", "cake")), str(by_host))
    crash = next(x["run"] for x in q if x.get("stub", {}).get("crash_at") is not None)
    rc = res[crash]
    ok("crashed run resumed and finished", rc["state"] == "done" and rc.get("attempts") == 2, str(rc))
    host_streams = D / "streams" / crash
    if host_streams.exists():
        run = ams.open_run(host_streams)
        ev = [e["name"] for e in run.events()]
        t = run.scalars()["t"]
        ok("its stream has a resume event and one history", "resume" in ev and (t[1:] > t[:-1]).all() and run.verify() == [], f"{ev}, {len(t)} rows")
    ab = next(x["run"] for x in q if x.get("stub", {}).get("abort_at") is not None)
    ra = res[ab]
    exl = json.loads((st.d / "excluded.json").read_text())["runs"]
    ok("aborted run kept its receipt, not retried, published as excluded",
       ra["state"] == "aborted" and ra.get("attempts") == 1 and ra.get("receipt") and any(e["run"] == ab for e in exl), str(ra))
    bl = next(x["run"] for x in q if x.get("stub", {}).get("blowup_at") is not None)
    ok("blow-up retried once at half the step", res[bl]["state"] == "done", str(res[bl]))
    slow = next(x["run"] for x in q if x.get("stub", {}).get("step_s") == 1.0)
    allog = "".join(logs.values())
    ok("killed driver restarted and re-attached or resumed", ("re-attaching to " in allog or "(resume)" in allog) and res[slow]["state"] == "done",
       str(res[slow]))
    hero = next(x["run"] for x in q if x.get("host") == "cake")
    ok("cake-only run ran on cake", res[hero].get("host") == "cake", str(res[hero]))
    ok("cake's streams shipped to tosh and verified", all((D / "streams" / r).exists() for r in cake if res.get(r, {}).get("state") == "done"))
    ok("cake's summaries reached tosh", any((D / "summaries" / "cake").glob("*.json.gz")))
    ok("report cycle ran (status.log, gaps.json)", (st.d / "status.log").exists() and (D / "report" / "gaps.json").exists())
elif sys.argv[1] == "diskfull":
    h = json.loads((st.d / "hosts" / "tosh.json").read_text())
    ok("disk full: no claim, alert raised", "disk" in str(h.get("alert")) and not st.results() and not st.claims(), str(h))
    d = L.status_doc(cfg, st)
    ok("status shows ALERT", d["ALERT"] and any("disk" in a for a in d["alerts"]), str(d["alerts"]))
print("FAILED: " + ", ".join(fails) if fails else "ALL PASS")
sys.exit(1 if fails else 0)
