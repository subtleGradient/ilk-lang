"""Exact temporal coefficient diagnostic, not an evolution or compatibility law.

Asymmetric Tensor Preprint.tex:158-184 gives lower U=S+A. Probe the full
ambient matrix, not the tangent space of the comoving parametrization.
At 371-380 the weak-field Inc acts before coarse-graining. Setting both
derivative indices to 0 leaves only spatial epsilon slots and positive
metric contractions. The epsilon product reduces to δij δgd - δid δgj.
Thus for B = spatial ∂₀²U, 4Y = I tr(B) - Bᵀ, tr(B) = 2 tr(Y).
This inverts all nine spatial entries, including skew, given Y. The seven
time-index entries are invisible to this coefficient only. In a compatible
region Y would have to cancel the remaining mixed and spatial terms;
the seven other output rows contain no pure time acceleration. PP 516-518
distinguishes yielded strain: do not impose Inc=0 generically.
"""
from fractions import Fraction as Q
from itertools import permutations, product
import unittest


I = range(4)
PAIRS = tuple(product(I, repeat=2))
SPACE = tuple((i, j) for i, j in PAIRS if i and j)
ETA = (-1, 1, 1, 1)


def epsilon(p):
    inversions = sum(a > b for i, a in enumerate(p) for b in p[i+1:])
    return (-1)**inversions


# Only nonzero permutations of ε^{μ 0 γ ρ}; overall orientation cancels.
TERMS = {(i, g, r): epsilon((i, 0, g, r))
         for i, g, r in permutations(range(1, 4))}


def temporal_inc(left, center, right, h):
    """Pure ∂₀² contribution from three lower U samples spaced by h in x⁰."""
    # Constant background subtraction cancels in the second difference.
    d2 = {p: Q(left[p] - 2*center[p] + right[p], h*h) for p in PAIRS}
    out = dict.fromkeys(PAIRS, Q(0))
    for (i, g, r), a in TERMS.items():
        for (j, d, s), b in TERMS.items():
            if r == s:
                out[i, j] += a*b*ETA[r]*d2[g, d]/4
    return out


class TemporalCoefficient(unittest.TestCase):
    def test_basis(self):
        h = Q(2, 7)
        for slot in PAIRS:
            with self.subTest(slot=slot):
                # Mathematical controls only: unit Hessian on one ordered pair.
                def sample(t):
                    return {(i, j): ETA[i]*(i == j) + (4*i+j+1)*t
                            + ((i, j) == slot)*t*t/2 for i, j in PAIRS}

                y = temporal_inc(sample(-h), sample(Q(0)), sample(h), h)
                g, d = slot
                for i, j in PAIRS:
                    expected = 0
                    if (i, j) in SPACE and slot in SPACE:
                        expected = Q((i == j and g == d) - ((j, i) == slot), 4)
                    self.assertEqual(y[i, j], expected)

                # Exact left inverse on the nine spatial columns proves rank;
                # the full-output comparison above checks the other seven vanish.
                trace = sum(y[k, k] for k in range(1, 4))
                for i, j in SPACE:
                    self.assertEqual(2*trace*(i == j) - 4*y[j, i], int((i, j) == slot))

    def test_first_derivative_only(self):
        slope = {p: n for n, p in enumerate(PAIRS, 1)}
        zero = dict.fromkeys(PAIRS, 0)
        left = {p: -v for p, v in slope.items()}
        self.assertEqual(temporal_inc(left, zero, slope, 1), zero)


if __name__ == "__main__":
    unittest.main(verbosity=2)
