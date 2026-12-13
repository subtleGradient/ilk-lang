# Independent audit of the hyperelastic pulse test

## Freeze · AT5 at `f38cc93`

Check [AT5](AMT-HYPER-PULSE.md) under the [AT4 hypotheses](AMT-RECOIL-PULSE.md)
in the release bath (`c=1`). Reconstruct the η-raised invariant and
time slot from PP `02617fb`, distinguish the weak-field reading from
the source's energy accounting, and check both signed moment chords
without assuming positive density. At `h=1` allow arbitrary load
history and test both zero and positive free norm. Reject any step
requiring division by a vanishing coefficient, an initial slope bound,
or pointwise equipartition. Exact coefficient algebra only.

## Verdict · pass under the stated reading

Both deadlines follow. The source supports the contraction; applying
the correction with constant strength down to rest is an assumption.

### Which stress enters?

[PP 669–701](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669)
explicitly uses η for this scalar. In the local frame the symmetric
part contributes `q²+3/q² = 4+4δ²D+o(δ²)`; the skew contributes
`2δ²(|b_field|²−|e|²)=4δ²Z` at this order. Mixed contractions vanish.
Thus [PP 235–246](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L235)
adds `h(D+Z)η` to the second coefficient in units of `P_c`.
This vanishes at linear order but competes with the first load term.
[PP 250–263](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L250)
calculates the ordinary slots only. The [Lean extension](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L57)
uses `UηU−η`, which even has a linear skew term `2δA₁`.

Double raising preserves the negative temporal correction. Adding
AT4's recoil `Zη` gives `H=D−h(D+Z)−Z`, `P=(1+h)(D+Z)`.
The connection times the correction is at least cubic. Integrating
the temporal balance kills the spatial flux, so `∫H` is constant;
double divergence kills the skew, giving `H_tt=−ΔP`. Consequently
`(∫r²H)″=−6∫P` by compact support. Negative integrated H is a sign
in this balance, not a claim about measured energy.

### Independent chord check

Let `L=∫D`, `a=α³`, `W=∫(|e|²+|b_field|²)/2`. After one radius,
[AT4 equipartition](AMT-RECOIL-PULSE.md#2-exact-equipartition-after-one-radius)
gives `∫Z=0`, `∫|Z|≤W=∫|e|²≤aL`. Hence `(1−h)L` is constant.
For `h≠1` take `N=L`; if zero, conservation of W kills the free
field back to release, then conservation of `∫H` and `D≥0` kill D.
For `h=1` take `N=W/a≤L`; if zero, `Z=0` throughout and `ΔD=0`
forces each compact slice to vanish.

With positive N, `s=t/R`, `m=∫r²H/[(1+h)NR²]` has `m″=−6L/N≤−6`.
In units of `(1+s)²`, the Z contribution lies in `[-a,a]` by support.
The D contribution lies in `[0,1]`, `{0}`, or `[-1,0]` as h is below,
at, or above one. In particular the middle bound needs no upper
estimate on L.

Concavity of `m+3s²` puts m at x above the endpoint chord on `[1,T]`
by at least `3(x−1)(T−x)`. The required inequalities are:

| h | x, T | chord lower bound | support upper bound |
|---|---|---|---|
| `[0,1)` | 3, 6 | `18−(3·4+2·49)a/5` | `16(1+a)` |
| 1 | 3, 6 | `18−22a` | `16a` |
| `>1` | 2, 7 | `15−(5·4+64)(1+a)/6` | `9a` |

Lower minus upper is respectively `2−38a`, `18−38a`, `1−23a`,
all positive at `α=1/137`. This excludes nonzero `(D,A₁)` through
the indicated endpoints, without constraining a pure second skew
by this argument or predicting a finite-amplitude decay time.
