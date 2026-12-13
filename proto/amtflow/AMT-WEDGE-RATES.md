# Can a compact signal fit inside one regular orthogonal chart?

## Freeze AT117

Retain a common spacetime pair with actual solenoidal electric
slot and orthogonal spatial gradients, but **not** slip
perpendicular to rotation. Derive the coupled potential-rate
conditions independent of [AT110](AMT-WEDGE-ACTION.md).
Test local compact disturbances, degeneracy and chart periods,
and the [AT116](AMT-WEDGE-COLD-SYMBOL.md) characteristic
controls. Distinguish fixed and evolving rest geometry.
Analytic only.

## Result · the two extra conditions remove localized rates on a regular patch

In a fixed rest frame a time-dependent response with compact
electric support strictly inside a single regular real chart
is impossible under these two exact conditions. No field
equation, smallness assumption or direct-pair action is needed.
The test does not require `E·R=0`. In particular it is not
the [AT108](AMT-WEDGE-POWER.md) gradient argument in disguise.

### 1. Two first-order equations on one spatial slice

Take a common spacetime pair, `F=dλ∧dβ`. On an integrable
rest foliation use the [AT109](AMT-WEDGE-START.md) metric
`−N²dt²+γ` with zero shift. Denote spatial gradients by
`X=grad_γ λ`, `Y=grad_γ β` and coordinate rates by
`a=∂t λ`, `b=∂t β`. Require `X·Y=0` throughout a time
interval and `div_γ E=0` where `E=(aY−bX)/N`. Reversing
the convention for E changes neither requirement. Define

    Lf=N div_γ(N⁻¹ grad_γ f),      dμ=dvol_γ/N,
    C=(∂t γ⁻¹)(dₓλ,dₓβ).

The differentiated gradient constraint and divergence give

    Y a+X b=−C,       Y a−X b=−a Lβ+b Lλ,

where `Y a` means a directional derivative. Multiplying
the sum and difference by a and b respectively gives exact
flux equations with the spatial measure μ:

    div_μ(a² Y)=ab Lλ−a C,
    div_μ(b² X)=ab Lβ−b C.

This accounts for spatial gradients of lapse. If the spatial
metric changes conformally then C vanishes by orthogonality;
generic shear need not have that property.

### 2. Compact support and a bound for shear forcing

Assume at the chosen time a compact set strictly inside
the chart supports E, and X,Y are independent throughout
the chart. Then a,b vanish off that compact set by independence.
Normalize λ,β by fixed units and set `φ=λ+β`. On the support
choose `m>0` a lower bound for both squared gradient lengths,
and M an upper bound for `|Lλ+Lβ|`. These exist by compactness;
they are not imposed floors on a degenerate chart. Integrate
the two flux equations against `exp(kφ)` and add. Since
`Yφ=|Y|²`, `Xφ=|X|²`, one obtains for `k m>M/2`

    (k m−M/2) ∫ exp(kφ)(a²+b²) dμ
        ≤ ∫ exp(kφ) |C| |a+b| dμ.

In particular C zero forces both rates zero. More generally
the weighted L² norm of `(a,b)` is at most `√2/(k m−M/2)`
times the weighted L² norm of C on the support. This is
an estimate on the required metric shear, not a sufficient
law for its evolution. The weight is a mathematical test
function; the data are never rescaled in the dynamics.

In a fixed inertial bath an initially static regular patch
therefore cannot support a nontrivial short-time electric
response confined to its interior while maintaining the two
identities. In an evolving foliation the same conclusion
holds if C is zero there. A twisting material congruence
cannot be assigned such coordinates merely by boosting
the time derivative at each point.

### 3. Check the wave controls and chart boundary

For the static `λ=f(x), β=ε y` backgrounds of
[AT116](AMT-WEDGE-COLD-SYMBOL.md), the β perturbations
independent of y have linear gradient defect `f′ ψ_x` and
electric divergence `−∂x(f′ ψ_t)`. Thus the oblique waves
used for the continuum of speeds are not modes of this
more tightly constrained system. At principal order the
two rate equations impose `n_y a=0`, `n_x b=0` for these
backgrounds and nonzero temporal frequency. For the generic
normal with both components nonzero they eliminate both
polarizations. For propagation along z both constraints
allow the ordinary light wave. Lack of compact support
matters: an exact example on the whole chart is
`λ=x, β=y+ψ(t,z)` with `E=−ψ_t e_x`. It satisfies both
identities but is constant along x and y in its electric
response. This is kinematics, not an AT110 solution claim.

The [AT10 packet](AMT-ORTHOGONAL-RADIATION.md) uses an
angular β and has gradient degeneracies; the exponential
test is not single-valued around a period. More generally a
localized packet reaching a chart boundary or a zero of a
gradient does not satisfy the regular support hypothesis.
This result tests a common temporal pair, not merely the
[printed spatial wedge](AMT-CHANNELS.md#L77), and does not
establish preservation of either constraint by any proposed
action. Analytic deduction after `a815799`.
