#!/usr/bin/env python3
"""tickprof: where a tick server's time goes, from /proc and /sys only (no root, no perf). Runs on the server's host.

    python3 tickprof.py PID SECONDS [INTERVAL]      prints one JSON line at the end

PID is the server; its child processes (a design with one loop per core) are included. Every INTERVAL s (default 0.05):
  - the processes' utime and stime (clock ticks): user = the server's own code, sys = system calls and the kernel work
    they do inline (for sendto: the TCP send path down to the driver's queue);
  - each cpu's user, system, irq and softirq time and idle (/proc/stat): softirq is TCP/NIC work not billed to anyone;
  - each cpu's current frequency (scaling_cur_freq; the governor is visible to anyone);
  - /proc/net/sockstat: TCP sockets in use and the kernel's TCP memory, in pages.
Output: per-second user and sys of the server, softirq and irq per cpu, the frequency each cpu ran at weighted by time
busy (and how much of the run each spent below its top), and sockstat at the end. Test code."""
import json
import os
import socket
import struct
import sys
import time

HZ = os.sysconf("SC_CLK_TCK")
PAGE = os.sysconf("SC_PAGE_SIZE")


def pids(root):
    out, todo = [root], [root]
    while todo:
        p = todo.pop()
        try:
            kids = open(f"/proc/{p}/task/{p}/children").read().split()
        except OSError:
            kids = []
        out += [int(k) for k in kids]
        todo += [int(k) for k in kids]
    return out


def proc_times(ps):
    u = s = 0
    for p in ps:
        try:
            f = open(f"/proc/{p}/stat").read().rsplit(")", 1)[1].split()
            u, s = u + int(f[11]), s + int(f[12])
        except OSError:
            pass
    return u, s


def cpu_stat():
    out = {}
    for line in open("/proc/stat"):
        if line.startswith("cpu") and line[3].isdigit():
            f = line.split()
            out[f[0]] = [int(x) for x in f[1:8]]      # user nice system idle iowait irq softirq
    return out


def freqs():
    out = {}
    for c in sorted(os.listdir("/sys/devices/system/cpu")):
        p = f"/sys/devices/system/cpu/{c}/cpufreq/scaling_cur_freq"
        if c.startswith("cpu") and c[3:].isdigit() and os.path.exists(p):
            out[c] = int(open(p).read())
    return out


def slab_kb():
    return {l.split(":")[0]: int(l.split()[1]) for l in open("/proc/meminfo") if l.split(":")[0] in ("Slab", "SUnreclaim", "MemAvailable")}


def sockstat():
    d = {}
    for line in open("/proc/net/sockstat"):
        k, _, rest = line.partition(":")
        f = rest.split()
        d[k] = dict(zip(f[::2], map(int, f[1::2])))
    return d


def qdiscs():
    """{ifindex:kind: (packets, drops, overlimits, 0)} for every qdisc, by an rtnetlink dump (RTM_GETQDISC is
    allowed without privilege; `tc` is not installed). Kernel-only counters: a qdisc drop is not in the device's stats."""
    out = {}
    try:
        s = socket.socket(socket.AF_NETLINK, socket.SOCK_RAW, socket.NETLINK_ROUTE)
        s.sendall(struct.pack("=IHHII", 36, 38, 0x301, 1, 0) + struct.pack("=BxxxiIII", 0, 0, 0, 0, 0))   # RTM_GETQDISC, DUMP
        done = False
        while not done:
            data = s.recv(1 << 16)
            off = 0
            while off < len(data):
                ln, typ = struct.unpack_from("=IH", data, off)
                if typ == 3:                                              # NLMSG_DONE
                    done = True
                    break
                ifi = struct.unpack_from("=i", data, off + 16 + 4)[0]
                a, kind, st = off + 16 + 20, "", None
                while a < off + ln:
                    al, at = struct.unpack_from("=HH", data, a)
                    if at == 1:
                        kind = data[a + 4:a + al].rstrip(b"\0").decode()
                    elif at == 3:                                         # TCA_STATS: struct tc_stats
                        _, pk, dr, ov = struct.unpack_from("=QIII", data, a + 4)
                        st = [pk, dr, ov, 0]
                    a += (al + 3) & ~3
                if st:
                    out[f"{ifi}:{kind}"] = st
                off += (ln + 3) & ~3
        s.close()
    except OSError as e:
        out["error"] = str(e)
    return out


def tcpstats():
    d = {}
    for path in ("/proc/net/snmp", "/proc/net/netstat"):
        lines = open(path).read().splitlines()
        for h, v in zip(lines[::2], lines[1::2]):
            k = h.split(":")[0]
            for n, x in zip(h.split()[1:], v.split()[1:]):
                d[f"{k}.{n}"] = int(x)
    return {k: d.get(k, 0) for k in ("Tcp.RetransSegs", "TcpExt.TCPTimeouts", "TcpExt.TCPLossProbes", "Tcp.OutSegs",
                                     "TcpExt.TCPBacklogDrop", "TcpExt.ListenOverflows")}


def main():
    root, secs = int(sys.argv[1]), float(sys.argv[2])
    dt = float(sys.argv[3]) if len(sys.argv) > 3 else 0.05
    ps = pids(root)
    u0, s0 = proc_times(ps)
    q0, n0 = qdiscs(), tcpstats()
    c0, t0 = cpu_stat(), time.monotonic()
    fsum, ftime, slow = {}, {}, {}
    prev = c0
    top = {c: int(open(f"/sys/devices/system/cpu/{c}/cpufreq/cpuinfo_max_freq").read()) for c in freqs()}
    while time.monotonic() - t0 < secs:
        time.sleep(dt)
        ps = pids(root)
        now, f = cpu_stat(), freqs()
        for c, v in now.items():
            busy = sum(v) - v[3] - v[4] - (sum(prev[c]) - prev[c][3] - prev[c][4])
            fsum[c] = fsum.get(c, 0) + busy * f.get(c, 0)
            ftime[c] = ftime.get(c, 0) + busy
            slow[c] = slow.get(c, 0) + (f.get(c, 0) < top.get(c, 0))
        prev = now
    u1, s1 = proc_times(ps)
    c1, el = cpu_stat(), time.monotonic() - t0
    n = int(el / dt)
    per = {c: [(c1[c][i] - c0[c][i]) / HZ / el for i in range(7)] for c in c1}
    ss = sockstat()
    q1, n1 = qdiscs(), tcpstats()
    qd = {k: [b - a for a, b in zip(q0.get(k, [0, 0, 0, 0]), v)] for k, v in q1.items() if k != "error"}
    print(json.dumps({
        "seconds": round(el, 2), "processes": len(ps),
        "user_s_per_s": round((u1 - u0) / HZ / el, 4), "sys_s_per_s": round((s1 - s0) / HZ / el, 4),
        "cpu_busy_freq_mhz": {c: round(fsum[c] / ftime[c] / 1000) if ftime.get(c) else None for c in fsum},
        "cpu_share_below_top": {c: round(slow[c] / n, 2) for c in slow},
        "cpu_user": {c: round(v[0], 3) for c, v in per.items()}, "cpu_sys": {c: round(v[2], 3) for c, v in per.items()},
        "cpu_irq": {c: round(v[5], 3) for c, v in per.items()}, "cpu_softirq": {c: round(v[6], 3) for c, v in per.items()},
        "qdisc_delta_packets_drops_overlimits": qd or q1.get("error"),
        "tcp_delta": {k: n1[k] - n0[k] for k in n1},
        "meminfo_kb": slab_kb(),
        "tcp_inuse": ss.get("TCP", {}).get("inuse"), "tcp_mem_kb": ss.get("TCP", {}).get("mem", 0) * PAGE // 1024,
    }))


if __name__ == "__main__":
    main()
