#!/usr/bin/env python3
"""UDP time echo for clockoff.py. Run on the SERVER host: python3 clockecho.py [port]. Replies with its CLOCK_REALTIME in ns."""
import socket, sys, time
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.bind(("0.0.0.0", int(sys.argv[1]) if len(sys.argv) > 1 else 18999))
while True:
    d, a = s.recvfrom(64)
    s.sendto(d + b" " + str(time.time_ns()).encode(), a)
