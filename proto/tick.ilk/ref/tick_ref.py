#!/usr/bin/env python3
"""tick's executable reference: the laws in ../laws/ as a running server. Stdlib only, Linux only (epoll, timerfd).

    python3 tick_ref.py [--port 8080] [--nports 8] [--cap N] [--trace FILE]

It is one event loop of the design `LoopLaw N exact` (../laws/loop.ilk.lean): a listener on each of `nports` ports from
`port` (the law's `ports`: 8080-8087), an epoll instance and a timerfd,
and per client only the parse state (k, h, n), its age in ticks and whether it is being served. The pure parts below
(step, verdict, classify, render, HEAD, NOT_FOUND) are the definitions of ../laws/_tick.ilk.lean, line for line;
../ref/xcheck.py checks them against Lean's. The loop takes only steps `Tick.allowed` permits. `--trace FILE` writes each
step (call and result, as the law sees them) as one JSON line, for xcheck.py to replay through the Lean monitor `follows`.

Python makes some system calls the law's trace does not show (fcntl after accept to set O_NONBLOCK, since Python's
accept() calls accept4 with SOCK_CLOEXEC only; allocation by the interpreter). The trace records the law-level steps.
It is a reference for behaviour on the wire, not for memory: the machine-code server is the one with a fixed arena.
"""
from __future__ import annotations

import argparse
import errno
import json
import os
import select
import socket
import sys
import time

# ---------------------------------------------------------------------------------------------- _tick.ilk.lean: sizes
N = 65536       # clients at most (one loop)
R = 16384       # request bytes at most
A = 5           # ticks a client may take to finish its request
RB = 4096       # bytes per read
E = 64          # events per epoll_wait
B = 64          # accepts per listener event
PERIOD_S = 1    # the timer's period (README: decisions)
SNDBUF = 4096   # SO_SNDBUF on the listener, inherited by clients (README: decisions)
BACKLOG = 4096

# ---------------------------------------------------------------------------------------------- parse
CR, LF = 13, 10
REQ_LINE = b"GET / HTTP/1.1\r\n"
PENDING, SERVE, NOT_FOUND_V, DROP = 0, 1, 2, 3


def scan(h: int, b: int) -> int:
    if b == CR:
        return 3 if h == 2 else 1
    if b == LF and h == 1:
        return 2
    if b == LF and h == 3:
        return 4
    return 0


START = (0, 0, 0)


def step(st, b: int):
    k, h, n = st
    if h == 4:
        return (k, 5, n) if k == 16 else st
    if h == 5 or R <= n:
        return st
    k2 = k + 1 if k < 16 and REQ_LINE[k] == b else (16 if k == 16 else 17)
    return (k2, scan(h, b), n + 1)


def feed(st, bs: bytes):
    for b in bs:
        st = step(st, b)
    return st


def verdict(st) -> int:
    k, h, n = st
    if h == 5:
        return DROP
    if h == 4:
        return SERVE if k == 16 else NOT_FOUND_V
    if R <= n:
        return NOT_FOUND_V
    return PENDING


def classify(bs: bytes) -> int:
    return verdict(feed(START, bs))

# ---------------------------------------------------------------------------------------------- render


def hexs(n: int) -> bytes:
    return format(n, "x").encode()


def dec(w: int, n: int) -> bytes:
    return str(n % 10 ** w).zfill(w).encode()


def chunk(d: bytes) -> bytes:
    return hexs(len(d)) + b"\r\n" + d + b"\r\n"


PAGE = (b'<!doctype html><meta charset="utf-8"><title>tick</title>\n'
        b'<p>time <b id="t">-</b><br>clients <b id="n">-</b></p>\n'
        b'<script>function t(s,n){document.getElementById("t").textContent=new Date(s*1000).toLocaleString();'
        b'document.getElementById("n").textContent=+n;document.currentScript.remove()}</script>\n')
HEAD = (b"HTTP/1.1 200 OK\r\n"
        b"Content-Type: text/html; charset=utf-8\r\n"
        b"Transfer-Encoding: chunked\r\n"
        b"Cache-Control: no-store\r\n"
        b"X-Content-Type-Options: nosniff\r\n"
        b"\r\n") + chunk(PAGE)
NOT_FOUND = (b"HTTP/1.1 404 Not Found\r\n"
             b"Content-Type: text/plain\r\n"
             b"Content-Length: 10\r\n"
             b"Connection: close\r\n"
             b"\r\n"
             b"not found\n")


def update(t: int, c: int) -> bytes:
    return b'<script>t("' + dec(10, t) + b'","' + dec(5, c) + b'")</script>\n'


def render(t: int, c: int) -> bytes:
    return chunk(update(t, c))


def first_bytes(v: int) -> bytes:
    return HEAD if v == SERVE else NOT_FOUND

# ---------------------------------------------------------------------------------------------- the loop


class Trace:
    """The law-level steps, one JSON line each: {"call": [...], "ret": [...]}; bytes as lists of ints."""

    def __init__(self, path):
        self.f = open(path, "w", buffering=1) if path else None   # line-buffered: a stopped server leaves whole lines

    def __call__(self, call, ret):
        if self.f:
            self.f.write(json.dumps({"call": call, "ret": ret}, separators=(",", ":")) + "\n")


class Client:
    __slots__ = ("sock", "st", "age", "served")

    def __init__(self, sock):
        self.sock, self.st, self.age, self.served = sock, START, 0, False


def serve(port: int, cap: int = N, trace_path: str | None = None, host: str = "0.0.0.0", nports: int = 8) -> None:
    lsts = {}
    for p in range(port, port + nports):
        lst = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        lst.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        lst.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, SNDBUF)
        lst.bind((host, p))
        lst.listen(BACKLOG)
        lst.setblocking(False)
        lsts[lst.fileno()] = lst
    ep = select.epoll()
    tmr = os.timerfd_create(time.CLOCK_MONOTONIC, flags=os.TFD_NONBLOCK | os.TFD_CLOEXEC)
    # The first expiry on the next whole second of the realtime clock, plus 1 ms so that clock_gettime has passed it:
    # then a chunk's time is the tick's own second and a load generator reads lateness from it (baseline/protocol.h).
    # A setup choice; no law fixes the timer's phase.
    os.timerfd_settime(tmr, initial=(1.0 - time.time() % 1.0) + 0.001, interval=PERIOD_S)
    for fd in lsts:
        ep.register(fd, select.EPOLLIN)
    ep.register(tmr, select.EPOLLIN)
    EP, TMR = ep.fileno(), tmr
    tr = Trace(trace_path)
    if tr.f:
        tr.f.write(json.dumps({"setup": {"lsts": list(lsts), "ep": EP, "tmr": TMR, "cap": cap}}) + "\n")
    print(f"tick_ref: serving on {host}:{port}-{port + nports - 1} (cap {cap}, fds lsts {list(lsts)} ep {EP} tmr {TMR})",
          flush=True)
    clients: dict[int, Client] = {}

    def close(fd):
        c = clients.pop(fd)
        c.sock.close()                      # K-close: also leaves the epoll set
        tr(["close", fd], ["ok", 0])

    def send(fd, b: bytes) -> bool:
        """sendto(MSG_DONTWAIT | MSG_NOSIGNAL); True when taken whole."""
        try:
            n = clients[fd].sock.send(b, socket.MSG_DONTWAIT | socket.MSG_NOSIGNAL)
            tr(["sendto", fd, list(b)], ["ok", n])
            return n == len(b)
        except OSError as e:
            tr(["sendto", fd, list(b)], ["err", e.errno or errno.EIO])
            return False

    def on_listener(lfd):
        for _ in range(B):
            try:
                sock, _addr = lsts[lfd].accept()
            except OSError as e:
                tr(["accept4", lfd], ["err", e.errno or errno.EIO])
                return
            sock.setblocking(False)
            fd = sock.fileno()
            tr(["accept4", lfd], ["ok", fd])
            clients[fd] = Client(sock)
            if len(clients) > cap:
                close(fd)                   # one too many: closed at once, nothing sent
            else:
                ep.register(fd, select.EPOLLIN | select.EPOLLRDHUP)
                tr(["epollAdd", EP, fd], ["ok", 0])

    def on_client(fd):
        c = clients[fd]
        try:
            got = c.sock.recv(RB)
        except OSError as e:
            tr(["read", fd, RB], ["err", e.errno or errno.EIO])
            if e.errno not in (errno.EAGAIN, errno.EWOULDBLOCK):
                close(fd)
            return
        tr(["read", fd, RB], ["bytes", list(got)])
        if not got:
            close(fd)                       # end of stream
            return
        c.st = feed(c.st, got)
        v = verdict(c.st)
        if v == DROP:
            close(fd)                       # a byte after a request being (or to be) served
        elif c.served:
            close(fd)                       # unreachable: a served client's further bytes make the verdict DROP
        elif v == SERVE:
            if send(fd, HEAD):
                c.served = True
            else:
                close(fd)
        elif v == NOT_FOUND_V:
            send(fd, NOT_FOUND)
            close(fd)

    def on_timer():
        try:
            expirations = os.read(tmr, 8)
        except BlockingIOError:
            tr(["read", TMR, 8], ["err", errno.EAGAIN])
            return
        tr(["read", TMR, 8], ["bytes", list(expirations)])
        t = int(time.clock_gettime(time.CLOCK_REALTIME))
        tr(["clockGettime"], ["time", t])
        served = [fd for fd, c in clients.items() if c.served]
        b = render(t, len(served))          # rendered once, for everyone
        for fd in served:
            if not send(fd, b):
                close(fd)                   # can't keep up: dropped, never waited for
        for fd, c in list(clients.items()):
            if not c.served:
                c.age += 1
                if c.age >= A:
                    close(fd)               # request unfinished at its A-th tick

    while True:
        evs = ep.poll(-1, E)
        tr(["epollWait", EP, E], ["events", [fd for fd, _ in evs]])
        for fd, _mask in evs:
            if fd in lsts:
                on_listener(fd)
            elif fd == TMR:
                on_timer()
            elif fd in clients:
                on_client(fd)
            # else: closed earlier in this batch (a close of it is in the trace since the wake)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--port", type=int, default=8080, help="the first port")
    ap.add_argument("--nports", type=int, default=8, help="listen on this many ports from --port (the law: 8080-8087)")
    ap.add_argument("--host", default="0.0.0.0")
    ap.add_argument("--cap", type=int, default=N, help="clients at most (a test may lower it; the law's N is 65536)")
    ap.add_argument("--trace", help="write the law-level trace here, one JSON line per step")
    a = ap.parse_args(argv)
    import resource
    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    want = min(hard, a.cap + 64)
    if soft < want:
        resource.setrlimit(resource.RLIMIT_NOFILE, (want, hard))
    if hard < a.cap + 4:
        print(f"tick_ref: RLIMIT_NOFILE hard limit {hard} < cap + 4; refusing to start", file=sys.stderr)
        return 1
    serve(a.port, a.cap, a.trace, a.host, a.nports)


if __name__ == "__main__":
    sys.exit(main())
