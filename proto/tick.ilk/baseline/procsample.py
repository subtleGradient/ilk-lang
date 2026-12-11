#!/usr/bin/env python3
"""Sample a process and its child processes every 0.5 s, on the SERVER host: prints 't_us utime_ticks stime_ticks rss_kb hwm_kb'
(t = CLOCK_REALTIME us; each figure summed over the process and its descendants, so a server with one loop per process is counted
whole). Usage: procsample.py PID. Ends when the process is gone or on SIGTERM. Summarised by sumjson.py against the generator's window."""
import sys, time
root = sys.argv[1]


def tree(p):
    out, todo = [p], [p]
    while todo:
        q = todo.pop()
        try:
            kids = open(f"/proc/{q}/task/{q}/children").read().split()
        except OSError:
            kids = []
        out += kids
        todo += kids
    return out


while True:
    try:
        open(f"/proc/{root}/stat").read()
    except (FileNotFoundError, ProcessLookupError):
        break
    u = s = rss = hwm = 0
    for pid in tree(root):
        try:
            st = open(f"/proc/{pid}/stat").read(); f = st[st.rindex(")") + 2:].split()
            u, s = u + int(f[11]), s + int(f[12])
            for l in open(f"/proc/{pid}/status"):
                if l.startswith("VmRSS:"): rss += int(l.split()[1])
                elif l.startswith("VmHWM:"): hwm += int(l.split()[1])
        except (FileNotFoundError, ProcessLookupError):
            pass
    print(time.time_ns() // 1000, u, s, rss, hwm, flush=True)
    time.sleep(0.5)
