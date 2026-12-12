#!/usr/bin/env python3
"""conform: a black-box test of a `tick` server over TCP. Stdlib only.

    python3 conform.py HOST:PORT [--nports P] [--only a,b] [--skip slow] [--cap N] [--many 2000] [--storm 4000]
                                 [--slow-limit 900] [--remote] [--json OUT]

It does not trust the server and does not import its code. It knows only the laws (../laws/*.ilk.lean): the bytes of
`head` and `notFoundResponse`, the format of one update, and the parser's verdict, which it computes with its own copy
of `Tick.classify` (xcheck.py checks that copy, and these byte strings, against Lean's). It checks only what a client
sees on the wire: the bytes that arrive, when they arrive, and how the connection ends.

It assumes it has the server to itself: no other client is connected while it runs (the count laws are about every
client the server serves). `--remote` skips the check of the time against this host's clock.

Each check names the laws it covers (README, "Laws"). Exit 0 when every check passes, 1 otherwise. Output: one line per
check, PASS or FAIL with the reason, and the measured numbers.
"""
from __future__ import annotations

import argparse
import json
import random
import re
import resource
import selectors
import socket
import struct
import sys
import time

# ---------------------------------------------------------------------------------------------- what the laws say

R, A = 16384, 5
HEAD = (b"HTTP/1.1 200 OK\r\n"
        b"Content-Type: text/html; charset=utf-8\r\n"
        b"Transfer-Encoding: chunked\r\n"
        b"Cache-Control: no-store\r\n"
        b"X-Content-Type-Options: nosniff\r\n"
        b"\r\n"
        b"129\r\n"
        b'<!doctype html><meta charset="utf-8"><title>tick</title>\n'
        b'<p>time <b id="t">-</b><br>clients <b id="n">-</b></p>\n'
        b'<script>function t(s,n){document.getElementById("t").textContent=new Date(s*1000).toLocaleString();'
        b'document.getElementById("n").textContent=+n;document.currentScript.remove()}</script>\n'
        b"\r\n")
NOT_FOUND = (b"HTTP/1.1 404 Not Found\r\nContent-Type: text/plain\r\nContent-Length: 10\r\nConnection: close\r\n"
             b"\r\nnot found\n")
UPDATE = re.compile(rb'<script>t\("(\d{10})","(\d{5})"\)</script>\n\Z')
UPDATE_SHAPE = b'<script>t("##########","#####")</script>\n'      # '#': one decimal digit
PENDING, SERVE, NOTFOUND, DROP = 0, 1, 2, 3
REQ_LINE = b"GET / HTTP/1.1\r\n"


def classify(bs: bytes) -> int:
    """Tick.classify (parse.ilk.lean), written again from the law: the request-line match k, the header-end scanner h,
    the count n."""
    k = h = n = 0
    for b in bs:
        if h == 4:
            if k == 16:
                return DROP
            continue
        if n >= R:
            break
        k = k + 1 if k < 16 and REQ_LINE[k] == b else (16 if k == 16 else 17)
        if b == 13:
            h = 3 if h == 2 else 1
        elif b == 10 and h in (1, 3):
            h = 2 if h == 1 else 4
        else:
            h = 0
        n += 1
    if h == 4:
        return SERVE if k == 16 else NOTFOUND
    return NOTFOUND if n >= R else PENDING


BROWSER_REQ = (b"GET / HTTP/1.1\r\nHost: localhost:8080\r\nConnection: keep-alive\r\n"
               b"User-Agent: Mozilla/5.0 (X11; Linux x86_64) conform\r\n"
               b"Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8\r\n"
               b"Accept-Encoding: gzip, deflate\r\nAccept-Language: en-US,en;q=0.9\r\n\r\n")

# ---------------------------------------------------------------------------------------------- reading a stream


def shape_prefix(data: bytes, shape: bytes) -> bool:
    if len(data) > len(shape):
        return False
    return all((s == 35 and 48 <= d <= 57) or d == s for d, s in zip(data, shape))


def parse_stream(data: bytes, v: int):
    """-> (ok, why, updates [(t, c, end offset)]): the bytes are a prefix of what the laws owe a client with verdict v
    (Wire): nothing; the 404; or `head` and then chunks (RFC 9112 §7.1), each one update, the last maybe cut short."""
    if v in (PENDING, DROP):
        return (data == b"", f"{len(data)} bytes sent to a client owed nothing" if data else "", [])
    if v == NOTFOUND:
        return (NOT_FOUND.startswith(data), "" if NOT_FOUND.startswith(data) else "not a prefix of the 404", [])
    if len(data) <= len(HEAD):
        ok = HEAD.startswith(data)
        return ok, "" if ok else f"differs from head at byte {_diff(data, HEAD)}", []
    if not data.startswith(HEAD):
        return False, f"differs from head at byte {_diff(data, HEAD)}", []
    i, ups = len(HEAD), []
    while i < len(data):
        m = re.compile(rb"([0-9a-fA-F]{1,16})\r\n").match(data, i)
        if not m:
            rest = data[i:]
            ok = re.fullmatch(rb"[0-9a-f]{0,16}\r?", rest) is not None
            return ok, "" if ok else f"bad chunk-size line at byte {i}: {rest[:20]!r}", ups
        size = int(m.group(1), 16)
        if m.group(1) != format(size, "x").encode():
            return False, f"chunk-size {m.group(1)!r} is not lowercase without leading zeros", ups
        if size == 0:
            return False, f"a last-chunk at byte {i}: the response ended", ups
        body = data[m.end():m.end() + size]
        if len(body) < size:
            ok = shape_prefix(body, UPDATE_SHAPE)
            return ok, "" if ok else f"partial chunk at byte {i} is not an update", ups
        tail = data[m.end() + size:m.end() + size + 2]
        if not b"\r\n".startswith(tail):
            return False, f"chunk at byte {i} not followed by CRLF", ups
        u = UPDATE.match(body)
        if not u:
            return False, f"chunk at byte {i} is not an update: {body[:60]!r}", ups
        if len(tail) < 2:
            return True, "", ups
        ups.append((int(u.group(1)), int(u.group(2)), m.end() + size + 2))
        i = m.end() + size + 2
    return True, "", ups


def _diff(a: bytes, b: bytes) -> int:
    return next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))

# ---------------------------------------------------------------------------------------------- driving connections


class Conn:
    """One client: when to connect, what to send when, whether to read. Records every byte and when it arrived."""

    def __init__(self, sends=(), start=0.0, read=True, rcvbuf=None, end=None):
        self.sends = list(sends)          # [(seconds after connect, bytes | "close" | "rst")]
        self.start, self.read, self.rcvbuf, self.end_action = start, read, rcvbuf, end
        self.sock = None
        self.data = bytearray()
        self.arrivals = []                # (time, total bytes so far)
        self.t_connect = None
        self.ended = None                 # ("eof" | "rst" | "closed-by-us" | "connect-failed", time)
        self.sent = bytearray()

    def arrived_by(self, offset):
        return next((t for t, n in self.arrivals if n >= offset), None)


def run(addr, conns, duration, until=None, tick=None):
    """Drive every connection concurrently for `duration` seconds, or until `until()` is true. `tick()` runs about every
    50 ms (to start more connections, check a condition). `addr` is one address, or a list the connections take in turn
    (the server's ports)."""
    sel = selectors.DefaultSelector()
    t0 = time.monotonic()
    for c in conns:                       # connections already open from an earlier run keep reading here
        if c.sock is not None and not c.ended and c.read:
            sel.register(c.sock, selectors.EVENT_READ, c)
    todo = sorted((i for i, c in enumerate(conns) if c.sock is None and not c.ended), key=lambda i: conns[i].start)
    nxt = 0
    while True:
        now = time.monotonic() - t0
        if now > duration or (until and until()):
            break
        while nxt < len(todo) and conns[todo[nxt]].start <= now:
            c = conns[todo[nxt]]
            nxt += 1
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            if c.rcvbuf:
                s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, c.rcvbuf)
            s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            s.settimeout(5)
            try:
                s.connect(addr[todo[nxt - 1] % len(addr)] if isinstance(addr, list) else addr)
            except OSError:
                c.ended = ("connect-failed", time.monotonic())
                s.close()
                continue
            s.setblocking(False)
            c.sock, c.t_connect = s, time.monotonic()
            if c.read:
                sel.register(s, selectors.EVENT_READ, c)
        for c in conns:
            if c.sock is None or c.ended:
                continue
            while c.sends and c.t_connect + c.sends[0][0] <= time.monotonic():
                _, what = c.sends.pop(0)
                if what == "close":
                    _finish(sel, c, "closed-by-us")
                    break
                if what == "rst":
                    c.sock.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
                    _finish(sel, c, "closed-by-us")
                    break
                try:
                    c.sock.setblocking(True)
                    c.sock.settimeout(5)
                    c.sock.sendall(what)
                    c.sent += what
                except OSError:
                    pass
                finally:
                    if c.sock:
                        c.sock.setblocking(False)
        for key, _ in sel.select(timeout=0.02):
            c = key.data
            try:
                b = c.sock.recv(1 << 16)
            except BlockingIOError:
                continue
            except OSError:
                _finish(sel, c, "rst")
                continue
            if not b:
                _finish(sel, c, "eof")
                continue
            c.data += b
            c.arrivals.append((time.monotonic(), len(c.data)))
        if tick:
            tick()
    return t0


def _finish(sel, c, how):
    if c.read:
        try:
            sel.unregister(c.sock)
        except (KeyError, ValueError):
            pass
    try:
        c.sock.close()
    except OSError:
        pass
    c.ended = (how, time.monotonic())


def close_all(conns):
    for c in conns:
        if c.sock and not c.ended:
            try:
                c.sock.close()
            except OSError:
                pass
            c.ended = ("closed-by-us", time.monotonic())

# ---------------------------------------------------------------------------------------------- checks


class Report:
    def __init__(self):
        self.rows = []

    def add(self, name, laws, ok, why, **numbers):
        self.rows.append({"check": name, "laws": laws, "ok": bool(ok), "why": why, **numbers})
        extra = "  " + " ".join(f"{k}={v}" for k, v in numbers.items()) if numbers else ""
        print(f"{'PASS' if ok else 'FAIL'}  {name:10s} [{', '.join(laws)}] {why}{extra}", flush=True)


def wire_ok(c, v):
    ok, why, ups = parse_stream(bytes(c.data), v)
    return ok, why, ups


def check_page(addr, rep, opts):
    """One browser-like client: head, then an update each tick with this host's time and count 1."""
    c = Conn([(0, BROWSER_REQ)])
    run(addr, [c], 5.5)
    ok, why, ups = wire_ok(c, SERVE)
    errs = [] if ok else [why]
    if len(ups) < 4:
        errs.append(f"only {len(ups)} updates in 5.5 s")
    if any(u[1] != 1 for u in ups):
        errs.append(f"counts {[u[1] for u in ups]} (one client)")
    ts = [u[0] for u in ups]
    if any(b - a not in (0, 1, 2) for a, b in zip(ts, ts[1:])) or (ts and ts[-1] - ts[0] > len(ts)):
        errs.append(f"times {ts} do not step by one second")
    arr = [c.arrived_by(u[2]) for u in ups]
    gaps = [round(b - a, 3) for a, b in zip(arr, arr[1:])]
    if any(g < 0.5 or g > opts.gap for g in gaps):
        errs.append(f"gaps between updates {gaps} s, outside [0.5, {opts.gap}]")
    skew = None
    if ups and not opts.remote:
        skew = ts[-1] - int(time.time())
        if abs(skew) > 2:
            errs.append(f"time {ts[-1]} is {skew} s from this host's clock")
    first = c.arrived_by(len(HEAD))
    close_all([c])        # else it stays served until garbage collection, and the next check's counts include it
    rep.add("page", ["ex_served", "Wire", "head", "render", "render_length", "tickCount (exact)", "period (tested)"],
            not errs, "; ".join(errs) or f"head + {len(ups)} updates", head_ms=round((first - c.t_connect) * 1000, 1)
            if first else None, gaps=gaps, clock_skew_s=skew)


def check_split(addr, rep, opts):
    """Every request cut at every byte, both halves sent 30 ms apart; and byte by byte. The answer depends only on
    the bytes (split_any_way)."""
    reqs = [(BROWSER_REQ, SERVE), (b"GET /favicon.ico HTTP/1.1\r\nHost: x\r\n\r\n", NOTFOUND)]
    conns, want = [], []
    for req, v in reqs:
        for i in range(1, len(req)):
            conns.append(Conn([(0, req[:i]), (0.03, req[i:])], start=0.002 * len(conns)))
            want.append(v)
        conns.append(Conn([(0.005 * j, req[j:j + 1]) for j in range(len(req))], start=0.002 * len(conns)))
        want.append(v)
    run(addr, conns, 4.0)
    bad = []
    for c, v in zip(conns, want):
        ok, why, _ = wire_ok(c, v)
        got_all = bytes(c.data).startswith(HEAD) if v == SERVE else bytes(c.data) == NOT_FOUND
        if not ok or not got_all:
            bad.append(f"{len(c.sent)}B sent split {why or 'answer incomplete'}")
    close_all(conns)
    rep.add("split", ["split_any_way", "SplitInvariant", "Wire"], not bad, "; ".join(bad[:3]) or
            f"{len(conns)} connections, every cut point of 2 requests and byte by byte", connections=len(conns))


NOT_SERVED = [
    b"GET /favicon.ico HTTP/1.1\r\nHost: x\r\n\r\n", b"GET / HTTP/1.0\r\n\r\n", b"get / HTTP/1.1\r\n\r\n",
    b"GET /?a=1 HTTP/1.1\r\n\r\n", b"POST / HTTP/1.1\r\nContent-Length: 4\r\n\r\nbody", b"\r\n\r\n",
    b"GET http://x/ HTTP/1.1\r\n\r\n", b"GET  / HTTP/1.1\r\n\r\n", b"GET / HTTP/1.2\r\n\r\n",
    b"PRI * HTTP/2.0\r\n\r\nSM\r\n\r\n", b"GET / HTTP/1.1 \r\n\r\n", b"GET /<script>alert(1)</script> HTTP/1.1\r\n\r\n",
    b"\x16\x03\x01\x02\x00\x01\x00\x01\xfc\x03\x03\r\n\r\n",
]


def check_not_found(addr, rep, opts):
    conns = [Conn([(0, r)], start=0.01 * i) for i, r in enumerate(NOT_SERVED)]
    run(addr, conns, 3.0, until=lambda: all(c.ended for c in conns))
    bad = []
    for c, r in zip(conns, NOT_SERVED):
        assert classify(r) == NOTFOUND, r
        if bytes(c.data) != NOT_FOUND or not c.ended:
            bad.append(f"{r[:30]!r}: got {bytes(c.data)[:40]!r}, end {c.ended and c.ended[0]}")
        elif b"alert" in c.data:
            bad.append("echo")
    close_all(conns)
    rep.add("404", ["ex_other_target", "ex_http10", "ex_lower_method", "ex_query", "ex_empty_lines", "Wire",
                    "mustClose (404 sent)"], not bad, "; ".join(bad[:3]) or f"{len(conns)} requests: the 404, then close")


def check_undecided(addr, rep, opts):
    """Requests that never finish get nothing, and are closed at their A-th tick: after A - 1 to A + 1 seconds."""
    cases = [b"", b"GET / HTTP/1.1\r\nHost: x\r\n", b"GET / HTTP/1.1\n\n", b"\x00" * 100,
             b"GET / HTTP/1.1\r\n" + b"X: " + b"a" * 5000,
             b"GET / HTTP/1.1\r\n\r\r\n"]   # a bare CR at a line start, then CR LF: no empty line (blind mutant M5)
    conns = [Conn([(0, r)] if r else []) for r in cases]
    run(addr, conns, A + 3.0, until=lambda: all(c.ended for c in conns))
    bad, waits = [], []
    for c, r in zip(conns, cases):
        assert classify(r) == PENDING
        w = c.ended and c.ended[0] in ("eof", "rst") and round(c.ended[1] - c.t_connect, 2)
        waits.append(w)
        if c.data or not w or not (A - 1 - 0.3 <= w <= A + 1 + 0.3):
            bad.append(f"{r[:20]!r}: {len(c.data)} bytes, closed after {w}")
    close_all(conns)
    rep.add("undecided", ["ex_unfinished", "ex_bare_lf", "ex_binary", "mustClose (age A)", "Wire"], not bad,
            "; ".join(bad) or "nothing sent; closed at the A-th tick", closed_after_s=waits)


def long_req(pad):
    return REQ_LINE + b"X: " + b"a" * pad + b"\r\n\r\n"


def check_limit(addr, rep, opts):
    cases = [(long_req(R - 23), SERVE), (long_req(R - 22), NOTFOUND), (b"a" * R, NOTFOUND), (b"a" * (R - 1), PENDING)]
    conns = [Conn([(0, r)]) for r, _ in cases]
    run(addr, conns, 2.5)
    bad = []
    for c, (r, v) in zip(conns, cases):
        assert classify(r) == v and len(long_req(R - 23)) == R
        ok, why, _ = wire_ok(c, v)
        # R + 1 bytes: the server decides at byte R and closes with one byte unread, so the kernel may reset the
        # connection and lose part of the 404 (K-wire). The law owes a prefix; the other cases have nothing unread.
        full = (bytes(c.data).startswith(HEAD) if v == SERVE else
                (len(r) > R or bytes(c.data) == NOT_FOUND) if v == NOTFOUND else not c.data)
        if not ok or not full:
            bad.append(f"{len(r)} bytes: {why or 'incomplete answer'}")
    close_all(conns)
    rep.add("limit", ["Limit", "DecidedBy"], not bad, "; ".join(bad) or "R bytes served, R+1 the 404; R unended the 404")


def check_cut(addr, rep, opts):
    """R + 1 bytes (Limit's longReq (R - 22)) sent in two pieces, the first of 1000, 2049, 4095 or 4097 bytes and the
    rest 0.3 s later, so wherever the server's reads fall, some cut puts bytes R and R + 1 in one read. Each gets the
    404, never the page (blind mutant M2: a step past R)."""
    r = long_req(R - 22)
    assert len(r) == R + 1 and classify(r) == NOTFOUND
    cuts = [1000, 2049, 4095, 4097]
    conns = [Conn([(0, r[:k]), (0.3, r[k:])]) for k in cuts]
    run(addr, conns, 2.5)
    bad = []
    for c, k in zip(conns, cuts):
        ok, why, _ = wire_ok(c, NOTFOUND)
        if not ok or not c.data:          # a prefix of the 404, as in limit (one byte may be unread at the close)
            bad.append(f"cut at {k}: {why or 'nothing'}")
    close_all(conns)
    rep.add("cut", ["Limit", "SplitInvariant", "Wire"], not bad, "; ".join(bad) or f"R + 1 bytes cut at {cuts}: the 404 each time")


def check_halfopen(addr, rep, opts):
    """A served observer, beside one connection that sends nothing and one whose request is unfinished: the count is
    1 at every tick, because only clients being served count (tickCount; blind mutant S5)."""
    obs = Conn([(0, BROWSER_REQ)])
    silent = Conn([], start=0.2)
    half = Conn([(0, b"GET / HTTP/1.1\r\nHost: x\r\n")], start=0.2)
    run(addr, [obs, silent, half], 3.5)
    _, why, ups = wire_ok(obs, SERVE)
    counts = [u[1] for u in ups if obs.arrived_by(u[2]) > silent.t_connect + 0.05]
    bad = [] if counts and all(n == 1 for n in counts) else [f"counts {counts} while two connections were half-open, want 1"]
    close_all([obs, silent, half])
    rep.add("halfopen", ["tickCount (exact)", "served"], not bad, "; ".join(bad) or f"counts {counts}")


def check_wide(addr, rep, opts):
    """W clients (default 10 001, past four digits): every one is served, and once all are, each tick's count is W
    (render's five digits; blind mutant R3). Counts only: Timely is many's."""
    m = opts.wide
    conns = [Conn([(0, BROWSER_REQ)], start=0.0004 * i) for i in range(m)]
    t_end = [None]

    def all_served():
        if t_end[0] is None and all(len(c.data) >= len(HEAD) for c in conns):
            t_end[0] = time.monotonic()
        return t_end[0] is not None and time.monotonic() > t_end[0] + 3.2
    run(opts.addrs, conns, 60.0, until=all_served)
    bad = []
    counts = set()
    for c in conns:
        ok, why, ups = wire_ok(c, SERVE)
        if not ok or len(c.data) < len(HEAD):
            bad.append(why or "no head")
            continue
        counts |= {n for t, n, off in ups if t_end[0] and c.arrived_by(off) > t_end[0] + 1.2}
    if sorted(counts) != [m]:
        bad.append(f"counts after everyone was served: {sorted(counts)[:5]}, want [{m}]")
    close_all(conns)
    rep.add("wide", ["tickCount (exact)", "render", "Wire"], not bad, "; ".join(bad[:3]) or f"{m} clients, each tick counting {m}",
            served_in_s=round(t_end[0] - conns[0].t_connect, 2) if t_end[0] else None)


def check_binary(addr, rep, opts):
    """Random bytes, some with an empty line, some with the served request line in front: the answer is exactly what
    the law's verdict owes, never anything made from the request."""
    rnd = random.Random(20261211)
    cases = []
    for i in range(opts.binary):
        n = rnd.choice([1, 7, 40, 300, 3000, R - 5, R + 50])
        b = bytes(rnd.getrandbits(8) for _ in range(n))
        if i % 3 == 0:
            p = rnd.randrange(len(b) + 1)
            b = b[:p] + b"\r\n\r\n" + b[p:]
        if i % 5 == 0:
            b = REQ_LINE + b
        if i % 7 == 0:
            b = b"<script>alert(1)</script>" + b
        cases.append(b)
    conns = [Conn([(0, b)], start=0.002 * i) for i, b in enumerate(cases)]
    run(addr, conns, A + 3.0, until=lambda: all(c.ended for c in conns))
    bad, kinds = [], {}
    for c, b in zip(conns, cases):
        v = classify(b)
        kinds[v] = kinds.get(v, 0) + 1
        ok, why, _ = wire_ok(c, v)
        if not ok:
            bad.append(f"verdict {v}: {why}")
        if b"alert" in c.data:
            bad.append("echo of request bytes")
    close_all(conns)
    rep.add("binary", ["classify", "Wire", "no echo"], not bad, "; ".join(bad[:3]) or
            f"{len(cases)} random requests", verdicts={["pending", "serve", "404", "drop"][k]: n for k, n in kinds.items()})


def check_drop(addr, rep, opts):
    """A byte after a request to be served: nothing (or part of head) and a close. A served client that sends a
    byte later is closed too."""
    a = Conn([(0, BROWSER_REQ + b"GET / HTTP/1.1\r\n\r\n")])
    b = Conn([(0, BROWSER_REQ), (1.5, b"x")])
    run(addr, [a, b], 3.5, until=lambda: a.ended and b.ended)
    bad = []
    ok, why, _ = wire_ok(a, SERVE)
    if not ok or not a.ended:
        bad.append(f"pipelined: {why or 'not closed'}")
    ok, why, _ = wire_ok(b, SERVE)
    if not ok or not b.ended or not bytes(b.data).startswith(HEAD):
        bad.append(f"late byte: {why or 'not closed'}")
    close_all([a, b])
    rep.add("drop", ["ex_pipelined", "mustClose (drop)", "Wire"], not bad, "; ".join(bad) or "closed, nothing more sent")


def check_many(addr, rep, opts):
    """M clients at once: every one gets head and then, tick by tick, the same chunk carrying the count M."""
    m = opts.many
    conns = [Conn([(0, BROWSER_REQ)], start=0.0005 * i) for i in range(m)]
    addr = opts.addrs
    t_end = [None]

    def all_served():
        if t_end[0] is None and all(len(c.data) >= len(HEAD) for c in conns):
            t_end[0] = time.monotonic()
        return t_end[0] is not None and time.monotonic() > t_end[0] + 4.2
    run(addr, conns, 30.0, until=all_served)
    bad = []
    seqs, arrivals = [], {}
    for c in conns:
        ok, why, ups = wire_ok(c, SERVE)
        if not ok or len(c.data) < len(HEAD):
            bad.append(why or "no head")
            continue
        seqs.append([(t, n) for t, n, off in ups if c.arrived_by(off) > t_end[0] + 1.2])
        for t, n, off in ups:
            if c.arrived_by(off) > t_end[0] + 1.2:
                arrivals.setdefault(t, []).append(c.arrived_by(off))
    # Timely (tested): the spread of one tick's arrivals, a lower bound on the lateness of its last client
    spread_us = max((max(a) - min(a)) * 1e6 for a in arrivals.values()) if arrivals else None
    bound_us = 50000 + m * 15
    if spread_us is not None and spread_us > bound_us:
        bad.append(f"one tick's chunks arrived {spread_us / 1000:.1f} ms apart, over Timely's {bound_us / 1000:.1f} ms")
    full = [s for s in seqs if s]
    counts = sorted({n for s in full for _, n in s})
    if not full or counts != [m]:
        bad.append(f"counts after everyone was served: {counts[:5]}, want [{m}]")
    by_tick = {}
    for s in full:
        for t, n in s:
            by_tick.setdefault(t, set()).add(n)
    if any(len(ns) > 1 for ns in by_tick.values()):
        bad.append("clients got different chunks at one tick")
    if any(b - a > 2 for s in full for (a, _), (b, _) in zip(s, s[1:])):
        bad.append("a client's updates skip a tick")
    close_all(conns)
    obs = Conn([(0.3, BROWSER_REQ)])
    run(addr, [obs], 4.5)
    _, _, ups = wire_ok(obs, SERVE)
    # every update, the first included: 0.3 s after the closes, a server that closes hung-up clients before its next
    # epoll_wait (mustClose) has long since freed their slots
    if not ups or any(u[1] != 1 for u in ups):
        bad.append(f"after closing them, an observer counts {[u[1] for u in ups]}, want 1 each time")
    obs_close = [obs]
    close_all(obs_close)
    rep.add("many", ["tickCount (exact)", "render once", "Wire", "served", "mustClose (hung up)", "Timely (tested)"], not bad,
            "; ".join(bad[:3]) or f"{m} clients, each tick one chunk counting {m}",
            served_in_s=round(t_end[0] - conns[0].t_connect, 2) if t_end[0] else None,
            tick_spread_ms=round(spread_us / 1000, 1) if spread_us is not None else None, timely_bound_ms=bound_us / 1000)


def check_storm(addr, rep, opts):
    """Thousands of connections opening and closing every way, while an observer streams: the observer's updates
    keep coming on time, the server stays up, and afterwards no slot is left behind."""
    rnd = random.Random(7)
    obs = Conn([(0, BROWSER_REQ)])
    conns = [obs]
    for i in range(opts.storm):
        kind = i % 6
        start = 0.5 + 6.0 * i / opts.storm
        req = BROWSER_REQ
        cut = rnd.randrange(1, len(req))
        sends = {0: [(0, "close")], 1: [(0, req[:cut]), (0.01, "close")], 2: [(0, req[:cut]), (0.01, "rst")],
                 3: [(0, req), (0.05, "close")], 4: [(0, req), (0.02, "rst")],
                 5: [(0, b"GET /nope HTTP/1.1\r\n\r\n")]}[kind]
        conns.append(Conn(sends, start=start, read=kind in (3, 5)))
    run(opts.addrs, conns, 7.5)
    close_all(conns[1:])
    run(addr, [obs], A + 2.5)
    ok, why, ups = wire_ok(obs, SERVE)
    arr = [obs.arrived_by(u[2]) for u in ups]
    gaps = [b - a for a, b in zip(arr, arr[1:])]
    bad = [] if ok else [why]
    if gaps and max(gaps) > opts.gap:
        bad.append(f"the observer waited {max(gaps):.2f} s for an update")
    if not ups or ups[-1][1] != 1:
        bad.append(f"afterwards the count is {ups[-1][1] if ups else None}, want 1 (leaked slots?)")
    failed = sum(1 for c in conns[1:] if c.ended and c.ended[0] == "connect-failed")
    close_all([obs])
    rep.add("storm", ["mustClose", "attended", "never waits for a client", "tickCount (exact)", "never exits"], not bad,
            "; ".join(bad) or f"{opts.storm} connections came and went", max_gap_s=round(max(gaps), 3) if gaps else None,
            connect_failed=failed)


def check_cap(addr, rep, opts):
    """At most N clients: with `cap` clients being served, one more is closed with nothing sent; after one leaves, a
    new one is served."""
    cap = opts.cap
    conns = [Conn([(0, BROWSER_REQ)], start=0.0005 * i) for i in range(cap)]
    addr = opts.addrs
    run(addr, conns, 20, until=lambda: all(len(c.data) >= len(HEAD) for c in conns))
    extra = Conn([(0, BROWSER_REQ)])
    run(addr, conns + [extra], 2.5, until=lambda: extra.ended is not None)
    bad = []
    if extra.data or not extra.ended:
        bad.append(f"client {cap + 1}: {len(extra.data)} bytes, end {extra.ended}")
    close_all(conns[:1])
    later = Conn([(1.5, BROWSER_REQ)])
    run(addr, conns[1:] + [later], 4.0)
    ok, why, ups = wire_ok(later, SERVE)
    if not bytes(later.data).startswith(HEAD):
        bad.append(f"after one left, a new client got {bytes(later.data)[:30]!r}")
    if ups and ups[-1][1] != cap:
        bad.append(f"count {ups[-1][1]}, want {cap}")
    close_all(conns + [later])
    rep.add("cap", ["AtMostN", "overCap", "tickCount (exact)"], not bad, "; ".join(bad) or f"cap {cap} held")


def check_slow(addr, rep, opts):
    """A client that asks for the page and never reads, beside one that reads: the reader is never kept waiting, and
    the slow one is dropped once a chunk is not taken whole (its buffers full)."""
    slow = Conn([(0, BROWSER_REQ)], read=False, rcvbuf=1024)
    obs = Conn([(0.2, BROWSER_REQ)])
    state = {"dropped": None}

    def until():
        _, _, ups = parse_stream(bytes(obs.data), SERVE)
        if ups and ups[-1][1] == 1 and len(ups) > 2 and state["dropped"] is None:
            state["dropped"] = time.monotonic()
        return state["dropped"] is not None
    run(addr, [slow, obs], opts.slow_limit, until=until)
    ok, why, ups = wire_ok(obs, SERVE)
    arr = [obs.arrived_by(u[2]) for u in ups]
    gaps = [b - a for a, b in zip(arr, arr[1:])]
    bad = [] if ok else [why]
    if gaps and max(gaps) > opts.gap:
        bad.append(f"the reader waited {max(gaps):.2f} s for an update")
    if state["dropped"] is None:
        bad.append(f"the slow client was not dropped within {opts.slow_limit} s")
    rcv = slow.sock.getsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF) if slow.sock else None
    close_all([slow, obs])
    rep.add("slow", ["mustClose (not taken whole)", "never waits for a client", "Wire"], not bad, "; ".join(bad) or
            "dropped; the reader never waited", dropped_after_s=round(state["dropped"] - slow.t_connect, 1)
            if state["dropped"] else None, updates_seen=len(ups), max_gap_s=round(max(gaps), 3) if gaps else None,
            client_rcvbuf=rcv)


CHECKS = {"page": check_page, "split": check_split, "404": check_not_found, "undecided": check_undecided,
          "limit": check_limit, "cut": check_cut, "halfopen": check_halfopen, "wide": check_wide, "binary": check_binary, "drop": check_drop, "many": check_many, "storm": check_storm,
          "cap": check_cap, "slow": check_slow}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("addr", help="HOST:PORT of the server under test")
    ap.add_argument("--nports", type=int, default=1, help="the server listens on PORT .. PORT+P-1: spread many, storm and cap over them")
    ap.add_argument("--only", help="comma-separated checks: " + ",".join(CHECKS))
    ap.add_argument("--skip", default="", help="comma-separated checks to leave out")
    ap.add_argument("--cap", type=int, help="the server's client limit, when small enough to test (cap is skipped without it)")
    ap.add_argument("--many", type=int, default=2000)
    ap.add_argument("--storm", type=int, default=4000)
    ap.add_argument("--wide", type=int, default=10001, help="clients for the wide check (a count past four digits)")
    ap.add_argument("--binary", type=int, default=200)
    ap.add_argument("--gap", type=float, default=1.5, help="the longest wait between updates a reader may see (s)")
    ap.add_argument("--slow-limit", type=float, default=900)
    ap.add_argument("--remote", action="store_true", help="the server's clock is not this host's")
    ap.add_argument("--json", help="write the report here")
    a = ap.parse_args(argv)
    host, port = a.addr.rsplit(":", 1)
    addr = (host, int(port))
    a.addrs = [(host, int(port) + i) for i in range(a.nports)]
    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    resource.setrlimit(resource.RLIMIT_NOFILE, (hard, hard))
    names = a.only.split(",") if a.only else [n for n in CHECKS if n != "cap" or a.cap]
    names = [n for n in names if n not in a.skip.split(",")]
    rep = Report()
    t0 = time.monotonic()
    for n in names:
        try:
            CHECKS[n](addr, rep, a)
        except Exception as e:  # a check that crashes is a failed check, and the rest still run
            rep.add(n, [], False, f"the check crashed: {type(e).__name__}: {e}")
    # never exits: after everything, a fresh client is still served
    c = Conn([(0, BROWSER_REQ)])
    run(addr, [c], 2.5)
    ok = bytes(c.data).startswith(HEAD)
    close_all([c])
    rep.add("alive", ["never exits"], ok, "" if ok else "a fresh client was not served after the checks")
    good = all(r["ok"] for r in rep.rows)
    print(f"conform: {sum(r['ok'] for r in rep.rows)}/{len(rep.rows)} checks pass in {time.monotonic() - t0:.0f} s")
    if a.json:
        with open(a.json, "w") as f:
            json.dump({"addr": a.addr, "date": time.strftime("%Y-%m-%d %H:%M:%S"), "checks": rep.rows}, f, indent=1)
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
