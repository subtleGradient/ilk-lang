# How much rotational load does a loop require?

**Source argument.** Binyamin splits the velocity into three channels.
On a flat spatial slice he differentiates the rotational one-form
`w = λΩ dβΩ` alone to obtain the [three oriented vorticity planes](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L121).
Because slip and rotation spend the smaller shear capacity, their **speeds
squared** reduce the [remaining static fraction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L139-L156).
In the [comoving split](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177)
the [Cartesian matrix](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L180-L203)
stores slip divided by `c` but vorticity multiplied by `t_p`, both with
the modulus factor. Mistaking the latter for rotational speed divided
by `c` would silently set a length to `c t_p`. Even the
[orthogonal-surface formula](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L122-L125)
needs `|λΩ|/|dλΩ|`; v6.1
[`clebsch_orthogonal_bivector_velocity_sq`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L433-L443)
assumes orthogonal gradients and nonzero `|dλΩ|²`.

**Our deduction.** Given simultaneous lower tensor samples and sampling
geometry, bound the **boundary mean** rotational cost from the **interior
signed flux**. Compare it with the remaining boundary budget. No velocity
or potential is evolved or fitted. Observed motion and physical outcomes
are reserved for independent comparison. See [tensor](wiki/tensor.md)
and [rotation](wiki/rotation.md).

## Admission before integration

* Require one inertial comoving Cartesian frame over the entire patch,
  including its boundary, at one time in that frame. Check the
  [symmetric frame and slip test](TENSOR-CANDIDATES.md#derive-the-frame-then-charge-the-slip).
  A common boost requires transforming both indices **and events**:
  simultaneous recording times generally give different rest times
  (`ct′ = γ(ct − β·x)`). Reslice from adequate spacetime samples with
  bounded error or return unknown. Independently boosting each point
  does not produce the common spatial derivative. At `q=1` the symmetric
  block alone cannot choose the frame.
* Take an oriented piecewise smooth surface `S` of finite area with
  induced boundary `C`, total length `L>0`. Use Euclidean background
  lengths and areas in that frame, with known positive `α,c,t_p` constant
  on the patch. Require a single-valued `C¹` rotational one-form across
  `S` and its rim, with `dw=Ω`. No global choice of Clebsch coordinates
  is needed. Include **all** boundary components. Do not fill an excluded
  core: [CM’s exterior](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L558-L563)
  illustrates why zero exterior curl need not kill circulation around a
  hole. On a torus use bounding loops, e.g. small rectangles unwrapped
  across a seam. A lone winding cycle need not bound. A closed surface
  instead requires zero total flux if `w` extends over it.
* Apply the [PP speed ledger](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L156)
  to the same `w` on the rim. This uses neither the orthogonal-gradient
  reduction nor an identification with curl of slip. [Nuclear Geometry
  471–473](../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L471-L473)
  discusses a director circulation and a transverse curl; importing a
  quantized circulation or a half-gradient convention would change this test.

## One inequality per surface

With `A=(U−Uᵀ)/2`, take `q=−U₀₀=α_s²` in the regular rest matrix
(`0<q≤1`), `e=(A₀₁,A₀₂,A₀₃)`, `b=(A₂₃,A₃₁,A₁₂)`. Define

```text
ℓ = c t_p                 E = e/α^(3/2)           B = b/α^(3/2)
r = w/(√α c)              R = 1 − q − |E|²
|r|² = R − (v₀² + |dh|²)/c² ≤ R
curl r = −B/ℓ             (Euclidean vector representatives)
```

Negative `R` already fails locally. Unknown bulk and background costs
can only reduce the allowance. By Stokes and the triangle inequality,

```text
F = ∫_S B·n dS                   H = ∮_C √R ds
−F/ℓ = ∮_C r·t ds               |F| ≤ ℓ H
(F/(ℓ L))² ≤ mean_C |r|² ≤ mean_C R .
```

The last line uses Cauchy–Schwarz and arclength means; the `H` test
is sharper for varying reserve. It also gives
`mean_C(1−q) ≥ mean_C |E|² + (F/(ℓ L))²`. Never integrate `|B·n|`
instead of signed flux or charge the inferred mean at every site.
Adding any single-valued gradient to a candidate primitive leaves the
period unchanged (even `λΩ → λΩ + constant` can change speed while
preserving the wedge). The test survives that ambiguity. Passing does
not construct a primitive satisfying the ledger, prove closure, or
determine the next diagonal. Zero flux gives no positive lower bound.

## Worker contract

1. For a positive `xy` rectangle use `B_z=A₁₂/α^(3/2)` and the
   counterclockwise rim seen from `+z`; cycle to `yz,zx`. Sum signed
   face means times area and rim means of `√R` times edge length.
   With grid coordinates in cells, use `|F_cells| Δx ≤ ℓ H_cells`
   for isotropic spacing, or use physical areas and lengths directly.
   Record frame, time, orientation, patch, scale, signed flux, allowance,
   errors and verdict. Reversing orientation must negate the signed result.
2. Point samples are not face or edge means. For a certificate, enclose
   `B·n` on each flat tile and `q,E` on each rim segment, including
   reconstruction, sampling, frame and arithmetic error. For example,
   enlarge each component sample interval by a certified spatial Lipschitz
   bound times the farthest distance to its tile or segment. Sum area
   times flux intervals to get `I`. On each segment use
   `R_hi=1−q_lo−dist(0,E_box)²`; if negative, report local failure.
   Otherwise sum length times `√R_hi` to get `H_hi`. Round outwards.
   **Reject only if `dist(0,I) > ℓ H_hi`** for the loop test. Use the
   upper scale endpoint if uncertain. Equality is allowed; overlapping
   bounds are inconclusive. An unavailable enclosure permits only a
   declared interpolant diagnostic. Smoothness alone supplies no numeric
   error bound. Never repair a negative reserve or divide by zero.
3. [Random periodic histories](../report/cm-front3/RANDOM.md#what-was-given)
   advance six skew planes in recording coordinates. Given full signed
   snapshots, one can score rectangles per saved time **conditionally**
   on a common rest interpretation, a chosen `α` and reconstruction.
   Without `q`, use `R_hi=1−|E|²` for an optimistic ceiling, not a
   reconstructed diagonal. Without slip use `R_hi=1`. When `H_hi>0`
   report the necessary `ℓ/Δx ≥ dist(0,I_cells)/H_hi_cells`; zero
   allowance requires zero flux. Grid `Δx=1` does not fix `ℓ/Δx`.
   Concentration maps lose signs. Centered transverse projection does
   not certify continuous exactness or spatial error; see the
   [refinement limits](../report/cm-front3/RANDOM.md#how-much-is-numerical).
   The [weak wave premise](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1857)
   and [quadratic load question](TENSOR-WAVE-LOAD.md) remain distinct.
   These scores cannot establish physical rejection, onset or persistence.

## Exact synthetic falsifier

Use a filled unit `xy` square, `ℓ=1`, synthetic `α=1/4`, regular rest
diagonals `q=11/16`, `e=(0,0,1/32)`, `b=(0,0,3/8)`, constant everywhere.
Use antisymmetric partners and spatial diagonals `1/q`. Then `|E|²=1/16`,
`R=1/4` everywhere: the pointwise slip test passes. Yet `F=3`, `H=2`,
signed normalized circulation `−3`, required mean cost `≥9/16>1/4`.
**Reject.** Even `I=[5/2,7/2]` with exact rim rejects; `I=[2,4]` does
not certify rejection. Halving the side gives `F=3/4`, `H=1` and no
loop rejection. Opposite equal signed half-face contributions must cancel.

Variable-rim control on the unit square: set `E_z=x/4`, other components
zero, `q=1−x²/16−(1+x)²/16`. Then `√R=(1+x)/4` and
`H=1/4+1/2+2(3/8)=3/2`. Constant `B_z=3/2` is exactly on the test
boundary; `B_z=3/2+1/64` fails. These are prescribed mathematical
fixtures only; equality makes no claim of realizability.
