# When does hyperelastic stress pass the radial test?

**Source reading.** Binyamin’s [normalized axis and spatial projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L184)
give rest diagonals `−q,1/q,1/q,1/q` for remaining reserve `q=α_s²`.
The [load relation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218)
charges slip directly but weights rotation by a squared length ratio
([orthogonal Clebsch surfaces](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L122-L125)).
Thus [a centerline can retain rotation at full reserve](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1267-L1271).
Near saturation his [stress extension](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L246)
adds a multiple of **the whole strain** `U`, not of `U−η`. Even when
that multiple tends to zero, it can compete with the entire baseline
stress deviation. Lean v6.1 [`hyperelastic_stress`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L970-L978)
takes a real coefficient; the definition supplies no sign restriction.

**Our check.** Given full spacetime tensor samples, derive the reserve,
invariant and stress from the entries. Test the unmodified stress under
exact partial or Levi-Civita balance. These are conditional continuations
of [distinct reductions of total conservation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425).
Keeping the extension down to small load is a mathematical test. No
observations, branch transition or physical history are inferred.
See the [tensor guide](wiki/tensor.md).

## Exact interval from one sample

In a common inertial chart take `S=sym U`, `A=skew U`, `η=diag(−1,1,1,1)`.
Require the projector form, `q=1/√(−det S)` in `(0,1]`, `d=1−q`.
For `d>0` the timelike eigenline of `η⁻¹S` at eigenvalue `q` gives
the rest axis. Put `e²=Σ A_0i²`, `b²=Σ_{1≤i<j≤3} A_ij²` there.
Use [Minkowski raising in both slots](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669-L673)
as in v6.1 [`raiseBoth` and `contract2`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L623-L627).
The [mixed pairs change sign](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
and both orders count. Thus, for constant `Pc>0` and `λ=2C₁/Pc`,

```text
D = I₂−4 = q² + 3/q² − 4 + 2(b²−e²)
          = d f(q) + 2(b²−e²),       f(q) = (1+q)(3−q²)/q².
Π = T/Pc = (1+λD) U↑↑ − η⁻¹,       H = sym Π,
H_rest = diag(t,s,s,s),             t = d−q λD,     s = (d+λD)/q.
```

`D` is computable in the common chart without finding a frame. A boost
acts on `H` by congruence. Hence at `d>0` **strict radial positivity is
equivalent to `−d < λD < d/q`**. The left equality kills all spatial
directions, the right one kills time. Beyond either endpoint the form
is indefinite: `t+q²s=1−q²>0` prevents both entries being negative.
This identity also shows why no fixed `κ>0` can give
`H_rest ≥ κ tr(H_rest) Id` as just one normalized entry goes to zero.

With the rest slip bound `e²≤α³d`, `0<α<1`, one has `D/d≥f(q)−2α³>0`
at positive load. It is then safe to divide the interval by `D`.
Without that hypothesis use the product test directly, including `D=0`.
For example at `q=1/2`, `b²=e²`, one gets `D=33/4` and exactly
`−2/33 < λ < 4/33`. Even at zero skew the interval shrinks to zero
as `q→0⁺`; `q=0` is outside the calculation.

## Uniformity at small load

For `q≥q₀>0` and rapidities at most `B`, require a fixed margin

```text
min(1−q λD/d, 1+λD/d) ≥ ε > 0                         (d>0).
```

Then `εd ≤ min(t,s)` and `max(t,s) ≤ 2d/q₀²` by the identity above.
Congruence puts `H` between `ε exp(−2B)d Id` and
`(2/q₀²) exp(2B)d Id` in the sampling chart. Conversely a uniform
lower bound by a positive multiple of `d Id` gives a margin by inverse
congruence. Pointwise strictness alone does not suffice.

Under the slip bound, let `L=limsup (b²−e²)/d` over the positive-load
family as `d→0⁺`. The ratio is the invariant `(D/d−f(q))/2`.
For finite `L` the sharp uniform small-load condition is

```text
|λ| (4+2L) < 1 .
```

Indeed `D/d>0`, `f(1)=4`, and the smaller normalized factor is
`1−q|λ|D/d` for `λ≥0`, `1−|λ|D/d` otherwise. Equality gives a sequence
with vanishing margin; exceeding the threshold gives a negative direction.
For `L=+∞` only `λ=0` works uniformly. In particular:

* **No skew:** `|C₁|<Pc/8`. Both equalities already fail pointwise at
  every `0<q<1`: `f(q)−4=d(3+6q+q²)/q²` and
  `q f(q)−4=d(3+2q+q²)/q` are strictly positive.
* **Mixed skew:** `e²=b²=α³d/2` gives the same interval as zero skew,
  despite nonzero entries in both sectors. The load relation permits
  this split at unit length ratio with no other costs. Pure slip
  `e²=α³d`, `b=0` instead gives `|λ|<1/(4−2α³)`.
* **Bounded rotation:** for the whole class `b²≤K d` with `K≥0` and
  zero slip allowed, the worst case `b²=K d`, `e=0` gives `L=K`.
  At `λ=−1/(4+2K)` this case has `s<0`. At `λ=1/(4+2K)` it gives
  `t/d=d[2K−(3+2q+q²)/q]/(4+2K)`. For `K≤3` this is negative;
  for `K>3` it is positive near `q=1` but tends to zero. This distinguishes
  failure of the uniform estimate from failure of the pointwise sign.
* **Unrestricted rotation:** take `e²=α³d/2`, `b²=√d`. The squared
  length ratio `α³√d/2` accounts for the other half of the deficit.
  These rest matrices approach `η` with `D→0` but `D/d→∞`. Thus no
  fixed nonzero coefficient works on all such samples, even arbitrarily
  close to flatness. The length ratios here check consistency of the
  examples with the load relation; they are not extra state.

**At `q=1` do not divide by `d`.** Here `S=η` selects no axis. In any
admissible rest representative the slip bound forces `e=0`. Then
`D=2b²`, `H=2λb² η⁻¹`. A nonzero rotation makes this indefinite for
either sign of a nonzero coefficient, even if a boost shows mixed
entries. At `U=η` the stress vanishes. For `λ=0` every full-reserve
sample has `H=0`, so the test alone cannot rule out rotation.

## Transfer to the radial balance

Take a regular unforced history with the uniform bounds above and
`H=0` wherever `d=0`. Use `ρ=1, Γ=0` for partial balance, or
`ρ=√(−det S)=1/q`, `Γ=LC(S)` for nondegenerate `C¹` strain with
[the inverse of lower S in the connection](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788).
In the [first-slot divergence](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4520-L4533)
the connection trace absorbs the **full** flux into the density;
symmetry of the other connection term gives

```text
∂ᵢ(ρ Πⁱʲ) = −ρ Γʲᵢₖ Hⁱᵏ = O(ρd).
```

In particular `(1+λD)A↑↑` stays inside the derivative. A radial
gradient test kills it against the symmetric Hessian, without imposing
separate skew conservation. The [annular estimate](TENSOR-COLD-BALL-CHECK.md#a-one-dimensional-check-with-no-surface-regularity-assumption)
therefore propagates `d=0` from an open spacetime ball wherever these
hypotheses hold locally in a connected domain. Losing a sign or a
margin only removes this argument; it does not exhibit a solution.
