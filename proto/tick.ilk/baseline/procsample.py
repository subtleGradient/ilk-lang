#!/usr/bin/env python3
"""Sample a process every 0.5 s, on the SERVER host: prints 't_us utime_ticks stime_ticks rss_kb hwm_kb' (t = CLOCK_REALTIME us).
Usage: procsample.py PID. Ends when the process is gone or on SIGTERM. Summarised by sumjson.py against the generator's window."""
import sys, time
pid = sys.argv[1]
while True:
    try:
        st = open(f"/proc/{pid}/stat").read(); f = st[st.rindex(")") + 2:].split()
        rss = hwm = 0
        for l in open(f"/proc/{pid}/status"):
            if l.startswith("VmRSS:"): rss = int(l.split()[1])
            elif l.startswith("VmHWM:"): hwm = int(l.split()[1])
        print(time.time_ns() // 1000, f[11], f[12], rss, hwm, flush=True)
    except (FileNotFoundError, ProcessLookupError): break
    time.sleep(0.5)
