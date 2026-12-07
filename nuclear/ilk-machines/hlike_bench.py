#!/usr/bin/env python3
"""Python-reference side of the hlike port measurements (nuclear/ilk-machines/README.md).

Times the reference (nuclear/theory/machines/hydrogenic_1s.py e_bind_ev) on the same workload as the h1s_grid
\\bud (every 1 <= Z <= 118, 0 <= N < 178: 21,004 evaluations) and on the 3,557 card nuclides, the way `ilk bud`
times a cell: 3 warm-up runs, median of 15, one process. Also reports two numerics facts about the reference:
whether every published card equals the machine's value at 9 significant digits, and the reference's own rounding
error against the cancellation-free form of the same law (closed_nr). Stdlib only.

  python3 -B nuclear/ilk-machines/hlike_bench.py
"""
import importlib.util
import math
import platform
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("hlike_hooks", ROOT / "proto/hlike.ilk/hooks.py")
hooks = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(hooks)
e_bind_ev = hooks.machine().e_bind_ev


def median_us(fn, n=15, warm=3):
    for _ in range(warm):
        fn()
    ts = []
    for _ in range(n):
        t = time.perf_counter_ns()
        fn()
        ts.append(time.perf_counter_ns() - t)
    return statistics.median(ts) / 1000.0


def grid():
    for z in range(1, 119):
        for n in range(178):
            e_bind_ev(z, n)


cards = [(z, n) for z, n, _ in hooks.cards()]


def card_run():
    for z, n in cards:
        e_bind_ev(z, n)


print(f"host {platform.node()} {platform.system()}-{platform.machine()} python {platform.python_version()}")
g = median_us(grid)
c = median_us(card_run)
print(f"grid 118x178 (21004 evals): median {g:.1f} us ({g * 1000 / 21004:.1f} ns/eval)")
print(f"cards ({len(cards)} evals):     median {c:.1f} us ({c * 1000 / len(cards):.1f} ns/eval)")
gaps = sum(1 for z, n in cards if hooks.card_gap(z, n) != 0.0)
print(f"cards differing from the machine at 9 significant digits: {gaps}/{len(cards)}")
worst = max(((abs(e_bind_ev(z, n) - hooks.closed_nr(z, n)) / hooks.closed_nr(z, n), z, n) for z, n in cards))
print(f"reference vs cancellation-free form: max rel diff {worst[0]:.3g} at Z={worst[1]} N={worst[2]}")
