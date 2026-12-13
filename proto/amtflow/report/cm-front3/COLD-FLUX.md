# Which signs survive the cold flux correction?

Binyamin uses a [unit timelike frame and its spatial projector](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177)
to separate symmetric packing from skew slip and rotation. On the
[linear branch](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L235)
subtract the flat baseline before taking the [first-slot covariant
divergence of the **total** raised stress](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425).
Because the medium is the grid, the [covariant gradient of skew distortion
gives torsion](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798);
only with zero symmetric contortion is contortion half the torsion.
Replacing that gradient by the cyclic sum would lose terms. The
[weak, defect-free transverse argument](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1859)
uses raised spatial divergence and lower cyclic closure separately.
See the [tensor guide](../../sources/wiki/tensor.md).

## Frozen comparison

**Correction:** the last formula and its `−5` example below failed.
The [revised prediction](#opposite-generator-correction) supersedes them.

Given only exact lower skew values and first derivatives in one chart,
derive the following contractions. Use `x⁰=ct` and the [action's raising
convention](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669-L673),
`η=diag(−1,1,1,1)`. Our test of the [corrected flux](../../sources/TENSOR-COLD-TORSION.md#a-corrected-flux-at-finite-amplitude)
extends its algebra to θ=2. Compare only with synthetic controls.

```text
I = A_al A^al                          Q^ab = A^al η^br A_rl
j^l = ∂_a A^al                         V_l^b = η_lh A^hb
Z_arl = ∂_a A_rl + ∂_r A_la + ∂_l A_ar
J^b = j^l V_l^b     G^b = ∂^b I/4     W^b = η^br A^al Z_arl/2
∂_a Q^ab = −J^b + G^b + W^b
Cθ = θ Q + (1−θ) η I/4
−k J − G + div Cθ + (k+θ) J = θ W        k=1/2,1; θ=0,1,2
```

Require exact equality in all four outputs on all `6 × 24` value and
derivative basis pairs, with 72 nonclosed pairs. Flipping the sign of J,
reversing the time lift of G, or dropping W must each fail. For unit
`A₁₂` and unit `∂₀ A₁₂` alone expect `(J⁰,G⁰,W⁰,div Q⁰)=(0,−1,1,0)`;
for unit `A₀₁` and unit `∂₀ A₀₁` expect `(−1,1,0,2)`.

Write `e_i=A_0i`, `b=(A₂₃,A₃₁,A₁₂)` in tensor units, `C=C₂`, `t=(1,0,0,0)`
and `n±=(1,±u)` **covectors** with `|u|=1`. Predict

```text
C⁰⁰ = 2Q⁰⁰ − η⁰⁰ I/4 = (3|e|² + |b|²)/2
n± C n± = 2 |e − u(u·e) ± u×b|²
n± C t  = C⁰⁰ ∓ 2 u·(e×b)
n+ C n− = 2[(u·e)² + (u·b)²] − |e|² − |b|².
```

Test the six values and all 15 pair sums against axial and oblique null
directions. Freeze these additional signs with `u=z`, unit coordinate
vectors `x,y,z`, `e=x, b=±y`: the two null squares are `(0,8)` then
`(8,0)`. For `e=x, b=2y` expect squares `(2,18)`, time pairings
`(−1/2,15/2)` and opposite pairing `−5`. Pure `b=z, e=0` gives `C⁰⁰=1/2`,
both axial squares zero and both transverse squares 2; the opposite
pairing changes from `+1` to `−1`. Stop on any mismatch and retain it.

## Opposite-generator correction

The first run (original freeze blob `999bb7b1e18feef2e5af60a88b33f3e0ad539427`,
checker `b1c280d975e2ea848d16832cee19ab103b900e4a`) passed the derivative
checks, then stopped at `e=x, b=0, u=x`. The opposite pairing was `3`,
not the predicted `1`. Both null squares were zero and both time pairings
were `3/2`. Since `n+ + n− = 2t`, symmetry gives the independent check
`n+ C n− = 2 n+ C t − n+ C n+`.

Re-derive directly: `n±_a A^al = (±u·e, −e ∓ u×b)`. The Minkowski
product of these two vectors is `(u·e)² + |e|² − |u×b|²`. I omitted
the common `|e|²` in this product. Also `n+ η⁻¹ n− = −2`, unlike the
same-ray contraction. The revised prediction before retest is

```text
n+ C n− = 2[(u·e)² + (u·b)²] + |e|² − |b|².
```

Thus `e=x, b=2y, u=z` gives `−3`. Retain the first failure as a
regression. Also require `C⁰³=∓2` on `e=x, b=±y` respectively and
`diag C=(1,3,3,−1)/2` on pure `b=z`.

## What passed

**The divergence signs and the θ=2 time and null squares passed.** The
[checker](../../shatter/amt_cold_flux_check.py) expands both orders of
every skew pair, including both orders in `I`. It differentiates a
quadratic `f` along each derivative slot `H` by the exact odd part
`[f(A+H)−f(A−H)]/2`. Independently it contracts the trace and both
lower slots of `∂^b A_al` against raised skew to check `J` and `G`.
All 576 output components matched, including 72 jets with `Z≠0`.
Reversing the sign on `J` failed 36 components, using `∂₀` in place
of `∂⁰` failed 6, and dropping `W` failed 36. Bilinearity in value
and derivative makes this exhaustive for arbitrary skew first jets.

To see why, differentiating the first factor of `Q` gives `−J` by
skew symmetry. In `A^al Z_arl`, the first and last terms are equal
by swapping `a,l`; the middle term is `−∂_r I/2`. Thus differentiating
the second factor gives `G+W`. The cancellation for both `k` and all
three `θ` checks coefficients only: the substituted `+(k+θ)J` uses the
[conditional product estimate](../../sources/TENSOR-COLD-TORSION.md#a-corrected-flux-at-finite-amplitude).
No connection solution, remainder bound or full evolution law is tested.

For each of three axes and three `(3,4,0)/5` directions in distinct
coordinate planes, all 21 polarized values passed the revised checks.
The six squares and 15 cross coefficients determine the quadratic in
skew entries. For arbitrary unit `u`, the same-ray Minkowski square
subtracts `(u·e)²` from `|e ± u×b|²`, and the invariant term drops
because `n±` is null. The two signs of `A=(dt±dz)∧dx`, `dt=dx⁰`,
exchange the vanishing direction and reverse `C⁰³`. The `b=2y` control
has a negative time pairing despite positive null squares.

Pure rotation gives positive `C⁰⁰` but zero axial null squares and
negative `C³³`. Thus neither strict null positivity nor Euclidean
positivity follows. At the [Clebsch centerline](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1267-L1271)
the rotational speed can vanish while the curl survives: the
[rotational load carries a length ratio](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218).
The correction measures skew in this chart, not that load.

## Receipt

Revised freeze through the diagonal prediction: Git blob
`34a3900ef20a1410156b678de64be2bb933e5b4d`. Checker
`413b61ad7bc360c1f3265754f3daa21076a49afc`; preprint
`03763aebdefad695680bbf4619936bdbfe4d0572`; [torsion note](../../sources/TENSOR-COLD-TORSION.md)
at freeze `5131a9aea3a0747d782ab722124cf83185f41c6e`. Both runs on
cake, nice +15 total, 30 CPU seconds soft limit, isolated lane removed
after each. From the repository root:

```sh
tools/ilk-remote --lane cm-cold-flux --no-merge --rm cake -- \
  nice -n 10 bash -ec 'ulimit -S -t 30
exec python3 -B proto/amtflow/shatter/amt_cold_flux_check.py'
```
