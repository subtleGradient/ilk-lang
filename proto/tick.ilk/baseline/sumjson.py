#!/usr/bin/env python3
"""sumjson.py RESULT_JSON_FILE SAMPLES_FILE LOAD_BEFORE LOAD_AFTER RUNTIME [EXTRA_KEY=VALUE...]: merge the remote server's samples
into the generator's RESULT (srv_* fields, over the generator's window on the server's clock) and print one json line."""
import json, sys
d = json.load(open(sys.argv[1])); rows = [list(map(int, l.split())) for l in open(sys.argv[2]) if l.strip()]
if rows:
    wo, wc = d["win_open_us"], d["win_close_us"]
    a = max((r for r in rows if r[0] <= wo), key=lambda r: r[0], default=rows[0]); b = min((r for r in rows if r[0] >= wc), key=lambda r: r[0], default=rows[-1])
    dt = (b[0] - a[0]) / 1e6; hz = 100.0
    d["srv_cpu_pct"] = round(((b[1] + b[2]) - (a[1] + a[2])) / hz / dt * 100, 2)
    idle = [r for r in rows if r[0] <= wo]
    d["srv_rss_idle_kb"] = idle[-1][3] if idle else rows[0][3]
    d["srv_rss_kb"] = b[3]; d["srv_rss_peak_kb"] = max(r[3] for r in rows); d["srv_hwm_kb"] = rows[-1][4]
    d["srv_cpu_window_s"] = round(dt, 2)
d["load_before"] = float(sys.argv[3]); d["load_after"] = float(sys.argv[4]); d["runtime"] = sys.argv[5]
for kv in sys.argv[6:]:
    k, v = kv.split("=", 1); d[k] = v
print(json.dumps(d))
