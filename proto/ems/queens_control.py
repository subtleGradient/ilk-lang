#!/usr/bin/env python3
"""The control the EMS paper leaves out for N-Queens: the same search with a written-down energy, and no network.

  python proto/ems/queens_control.py [N] [TRIALS]        (NumPy only; seconds)

Same protocol as the paper's 8-Queens test (arXiv:2612.07853, B.2): P random boards, 20 gradient steps, keep the board
with the lowest energy, decode it greedily from its N highest cells. Only the energy differs. Three written ones:

  sums     each row and column sums to 1, and no two cells of a diagonal are both on. A blurred board satisfies this.
  nearest  half the squared distance from each line to its nearest valid setting: one queen for a row or column, none
           or one for a diagonal. It commits to a queen at once.
  ideal    what a perfectly trained EMS network would compute, in closed form. The paper's target is
           lam (1-g)(eps - x), and y = g x + (1-g) eps makes that lam (y - x). The least-squares answer is therefore
           lam (y - E[x | y]): a denoiser that is not told the noise level g. For a training set of N one-queen rows,
           E[x | y] is a softmax averaged over g. `ideal0` also lets a diagonal be empty; the paper's does not, and
           says so (B.2). The field has no closed-form energy, so boards are ranked by `nearest`.

`any` also counts a trial as solved if any of the P boards decodes to a valid one, which costs no extra gradient
because the rules can check a board exactly.
"""
import sys
import time

import numpy as np

N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
TRIALS = int(sys.argv[2]) if len(sys.argv) > 2 else 100
LAM = 12.0                                                              # the released 8-Queens setting
R, C = np.indices((N, N))
LINES = ([R == k for k in range(N)], [C == k for k in range(N)],
         [R - C == k for k in range(1 - N, N)], [R + C == k for k in range(2 * N - 1)])
EXACT = np.array([m.ravel() for m in LINES[0] + LINES[1]], float)       # these sum to 1
ATMOST = np.array([m.ravel() for m in LINES[2] + LINES[3]], float)      # these hold at most one queen


INDEX = [np.flatnonzero(m) for group in LINES for m in group]           # the cells of every line
NEAREST = [(np.array([k for k in INDEX if len(k) == size]), np.array([i < 2 * N for i, k in enumerate(INDEX)
            if len(k) == size])) for size in sorted({len(k) for k in INDEX})]


def nearest(x):
    """|v - e_k|^2 = |v|^2 - 2 v_k + 1 is least at the largest cell; a diagonal may also choose the empty line."""
    energy, gradient = 0.0, np.zeros_like(x)
    for cells, must in NEAREST:
        v = x[:, cells]                                                  # [P, lines, size]
        k = v.argmax(-1)[..., None]
        top = np.take_along_axis(v, k, -1)[..., 0]
        on = must | (top > 0.5)
        energy = energy + 0.5 * ((v ** 2).sum(-1) + on * (1 - 2 * top)).sum(-1)
        goal = np.zeros_like(v)
        np.put_along_axis(goal, k, on[..., None].astype(float), -1)
        np.add.at(gradient, (np.arange(len(x))[:, None, None], cells), v - goal)
    return energy, gradient


GAMMA = (np.arange(24) + 0.5) / 24


def ideal(x, empty=False):
    gradient = np.zeros_like(x)
    for cells, must in NEAREST:
        v = x[:, cells]
        # log p(y | g, k) for y ~ N(g e_k, (1-g)^2), with a short diagonal padded to N by zeros as in the paper
        s2 = (1 - GAMMA) ** 2
        fit = GAMMA * v[..., None] - 0.5 * GAMMA ** 2                    # [P, lines, size, g]
        base = -N * np.log(1 - GAMMA) - 0.5 * (v ** 2).sum(-1)[..., None] / s2
        logp = base[:, :, None] + fit / s2
        pad = N - v.shape[-1]
        rest = base + (np.log(pad) - 0.5 * GAMMA ** 2 / s2 if pad else -np.inf)   # a queen in the padding
        if empty:
            rest = np.where(must[:, None], rest, np.logaddexp(rest, base + np.log(N)))
        peak = np.maximum(logp.max((2, 3)), rest.max(-1))[..., None]
        p = np.exp(logp - peak[..., None]).sum(-1)
        p /= p.sum(-1, keepdims=True) + np.exp(rest - peak).sum(-1, keepdims=True)
        np.add.at(gradient, (np.arange(len(x))[:, None, None], cells), v - p)
    return nearest(x)[0], gradient * LAM / 4                             # the paper's evaluation divides by 4


def ideal0(x):
    return ideal(x, empty=True)


def sums(x):
    over = x @ EXACT.T - 1
    line = x @ ATMOST.T
    energy = (over ** 2).sum(-1) + 0.5 * ((line ** 2).sum(-1) - (x ** 2) @ ATMOST.sum(0))
    return energy, 2 * over @ EXACT + line @ ATMOST - x * ATMOST.sum(0)


def decode(x):
    """The paper's greedy decoding: the N highest cells in order, dropping any that attacks one already kept."""
    board = []
    for k in np.argsort(-x, kind="stable")[:N]:
        r, c = divmod(int(k), N)
        if all(r != a and c != b and abs(r - a) != abs(c - b) for a, b in board):
            board.append((r, c))
    return len(board)


def descend(field, rng, particles, steps, eta):
    x = rng.normal(size=(particles, N * N))
    for _ in range(steps):
        x = x - eta * field(x)[1]
        if field is sums:                                                # unbounded below without this
            x = np.clip(x, 0, 1)
    return x, field(x)[0]


def min_conflicts(rng):
    """Textbook local search: move a random attacked queen to its row's least attacked column."""
    moves = 0
    while True:
        q = rng.permutation(N)
        for _ in range(50 * N):
            hits = np.array([[sum(q[a] == c or abs(q[a] - c) == abs(a - r) for a in range(N) if a != r)
                              for c in range(N)] for r in range(N)])
            bad = np.flatnonzero(hits[np.arange(N), q])
            if not len(bad):
                return moves
            r = rng.choice(bad)
            q[r] = rng.choice(np.flatnonzero(hits[r] == hits[r].min()))
            moves += 1


def main():
    print(f"{N}-Queens, {TRIALS} trials; solved = a valid board")
    budgets = ((128, 0, 0), (1, 20, 0.1), (8, 20, 0.1), (128, 20, 0.1), (256, 20, 0.1), (128, 100, 0.1))
    for field, (particles, steps, eta) in ((f, b) for f in (sums, nearest, ideal, ideal0) for b in budgets):
        rng, began, lowest, anywhere = np.random.default_rng(0), time.perf_counter(), 0, 0
        for _ in range(TRIALS):
            x, energy = descend(field, rng, particles, steps, eta)
            lowest += decode(x[energy.argmin()]) == N
            anywhere += any(decode(p) == N for p in x)
        print(f"  {field.__name__:8} P={particles:<4} steps={steps:<4} lowest-energy board: {lowest:3d}/{TRIALS}   any: {anywhere:3d}/{TRIALS}"
              f"   {1e3 * (time.perf_counter() - began) / TRIALS:.1f} ms/trial")
    rng, began = np.random.default_rng(0), time.perf_counter()
    moves = [min_conflicts(rng) for _ in range(TRIALS)]
    print(f"min-conflicts, no energy model: {TRIALS}/{TRIALS}, median {int(np.median(moves))} moves, "
          f"{1e3 * (time.perf_counter() - began) / TRIALS:.1f} ms/trial (plain Python)")


if __name__ == "__main__":
    main()
