# Transverse Lie rate · exact first-jet control

[PP’s projector](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177)
weights the unit timelike axis and its orthogonal space differently. The
rest diagonal is not a diagonal in every chart. [PP §7](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L846-L868)
tests symmetry by transporting the full lower tensor and transforming both
slots. A constant translation loses both slot terms; an axis instantaneously
at rest need not. [CM’s vortex trough argument](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L396-L408)
uses the symmetric half-sum of spatial velocity derivatives for exterior
deformation and the half-difference for core rotation in the spin calculation.
Our generator choice below neither identifies that material velocity nor
imposes a symmetry zero. See the [tensor guide](../../sources/wiki/tensor.md).

## Frozen prediction

Given neighboring lower tensors represented by an exact first jet in one
Cartesian Minkowski chart (`c=1`), derive `S=sym U`, `q=α_s²>0`, `q≠1`,
and the timelike axis ratio `W=u^space/u^0`, including all first derivatives.
Assume `X=(1,W)`. For a fixed orthonormal spatial pair perpendicular to W
at this event only, predict

`(q/2) TF₂ sym [(L_X U)|plane] = TF₂ sym [(∂_j W_i)|plane]`.

Compare with withheld fixture derivatives only after recovery. Test loaded
rest and oblique motion, each with a rotated pair too, both signs of an
affine skew jet, dense slopes and all 16 independent q,W slope directions.
Require exact recovery and equality throughout. Dropping both slots and
substituting `U−η` must each miss at least once. Synthetic algebra only.

## Derivation

Write `b=1/q`, `S=bη+(b−q)u⊗u` with lower u. In the rest frame
`det S=−b²`, unchanged under Lorentz frame changes. Differentiate the
positive root for b. Then `W_i=−S_0i/(S_00+b)` since the denominator
is `(b−q)(u^0)²`. Differentiate this quotient; at q=1 the symmetric
axis is unresolved.

For fixed plane vectors a,d, the ordered terms are
`X^k ∂_k U(a,d) + U(∂_a X,d) + U(a,∂_d X)`.
On exchanging a,d the skew transport cancels itself and the skew slot
terms cancel crosswise. Both `u(a)` and `u(d)` vanish here, so every
product-rule term from the axis dyad in transport vanishes, even for
arbitrary time derivatives. What remains is `X(b) a·d` and the two
slot terms `b d·∂_a W + b a·∂_d W`. Removing half the plane trace kills
the first; multiplying by q/2 gives the predicted half-sum. Transport
alone gives zero after trace removal. Subtracting η changes the slot
weight to `b−1`, scaling the answer by `1−q`.

## Receipt · 2026-12-13

Frozen text above (through the derivation, one trailing newline) SHA-256
`ec10a05831c181db022566a7f5dd8cc85c90441d493966fbbcfdeafb6af12da2`.
[Fraction checker](../../shatter/amt_lie_rate_check.py) local and cake SHA-256
`3b298ba2750c09a426e792afeef3d65cea6b4e5c48a35ac95e0a6c10536c6f6b`.
Cake’s Python 3.9 rejected `zip(strict=True)` before constructing the first
jet; replaced it with an explicit length check. Ran in `~/ilk-lanes/cm-lie-rate`
via `nice -n 15 timeout 15s python3 -I -B -` with `runpy.run_path` as main,
10 CPU seconds and a 256 MiB peak RSS guard sampled every 20 ms and at exit
(macOS rejected shell memory limits). Peak RSS 16,351,232 bytes.

```text
rest: 68 exact; misses: transport=40, deviation=40
oblique: 68 exact; misses: transport=40, deviation=40
```

Rest used q=3/4; oblique used q=2/3 and W=(1,2,2)/7. Each count is
17 slope probes × 2 skew signs × 2 bases. All 136 plane comparisons passed;
the 56 zero targets cannot discriminate the negative controls. This tests
an algebraic projection, not spin, a velocity evolution law or observations.
