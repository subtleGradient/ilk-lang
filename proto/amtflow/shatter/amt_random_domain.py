"""Synthetic rest-chart stress test, not a field or evolution test.

PP 130–157: the remaining static fraction q and all normalized loads
sum to one. PP 158–209: in a supplied comoving frame the diagonal is
(-q, 1/q, 1/q, 1/q), with skew off-diagonals and U0i = -alpha v_perp,i/c.
Thus slip alone consumes sum(U0i²)/alpha³. A nonnegative remainder
does not identify the other loads or establish their realizability.
"""
from collections import Counter
from fractions import Fraction

import numpy as np

from amt_packed import pack, pack_matrix


SEED = 20261213
COUNT = 4096
ALPHA = Fraction(1, 137)  # Synthetic modulus, as in amt_packed_check.


def reserve(sample):
    """Exact sign even at exhaustion; use the binary values as supplied."""
    mixed = (Fraction(float(sample.component(0, i))) for i in range(1, 4))
    return 1 - Fraction(float(sample.q)) - sum(x*x for x in mixed) / ALPHA**3


def classify(matrix):
    """Reject noncanonical rest matrices before interpreting any mixed entry."""
    if matrix.shape != (4, 4):
        raise ValueError("expected one 4 by 4 candidate")
    try:
        sample = pack_matrix(matrix)
    except ValueError:
        return "matrix_rejected"
    room = reserve(sample)
    return "negative" if room < 0 else "positive" if room > 0 else "zero"


def batches():
    rng = np.random.Generator(np.random.PCG64(SEED))
    yield "full", rng.uniform(-2, 2, (COUNT, 4, 4))
    q = 1 - rng.random(COUNT)
    skew = rng.uniform(-1, 1, (6, COUNT))
    for scale in (1, 2**-11):
        samples = pack(q, *(scale * skew))
        matrices = np.empty((COUNT, 4, 4))
        for i, j in np.ndindex(4, 4):
            matrices[:, i, j] = samples.component(i, j)
        yield f"rest scale={scale}", matrices


if __name__ == "__main__":
    print(f"PCG64 seed={SEED} n={COUNT} alpha={ALPHA}")
    for name, matrices in batches():
        counts = Counter(map(classify, matrices))
        print(name, "matrix_pass", COUNT - counts["matrix_rejected"],
              "negative", counts["negative"], "zero", counts["zero"],
              "positive", counts["positive"], "both_pass", counts["positive"] + counts["zero"])
