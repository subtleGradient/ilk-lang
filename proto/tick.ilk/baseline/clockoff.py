#!/usr/bin/env python3
"""Offset of the server host's clock from this host's: prints microseconds to ADD to local time to get server time (the loadgen -O value).
NTP-style: many probes, keep the lowest-RTT 5%, median of (t_server - (t0+t1)/2). Needs clockecho.py running on HOST.
Usage: clockoff.py HOST [port] [probes]; prints 'OFFSET_US <n> RTT_MIN_US <n> SPREAD_US <n>' (spread = max-min of the kept offsets)."""
import socket, sys, time, statistics
host = sys.argv[1]; port = int(sys.argv[2]) if len(sys.argv) > 2 else 18999; n = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.settimeout(0.5); s.connect((host, port))
r = []
for _ in range(n):
    t0 = time.time_ns(); s.send(b"x")
    try: d = s.recv(64)
    except socket.timeout: continue
    t1 = time.time_ns(); ts = int(d.split()[1])
    r.append((t1 - t0, ts - (t0 + t1) // 2))
r.sort(); k = r[:max(10, len(r) // 20)]
offs = [o for _, o in k]
print("OFFSET_US %d RTT_MIN_US %d SPREAD_US %d" % (statistics.median(offs) // 1000, r[0][0] // 1000, (max(offs) - min(offs)) // 1000))
