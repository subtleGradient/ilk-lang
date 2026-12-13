# Independent check of the round Hopf shear threshold

## Freeze · AT293

Target: [AT293](AMT-DIRECTOR-CAP.md), working blob
`086ced6c1e5a55dd63aaed60c7f304d021c00c1d`.
Reconstruct the flux from the director on a disk and test it against
the proposed lift on all of space. Reject a normalization mismatch,
a missing length factor, a string, divergent square integral, or a
peak off the claimed circle exceeding the lower bound. Check helicity
independently of sphere degree and test the strict compliance endpoint
against the direct pressure ledger. Separate phase, compensated shear
and bare Clebsch readings. Exact analysis only on one flat rest slice;
no evolution or [physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict · pass for the proposed identification

The frozen blob matches `694a272`. The sharp peak is
`3√3 |Γ|/(8π L)`. It bounds a global material one-form with the
specified curvature. It does not assign material circulation to a director.

### Disk flux without choosing a primitive

Use AT293's dimensionless coordinates and positive `dx∧dy∧dz`.
On `z=0`, let `m=n₃=8ρ²/(1+ρ²)²−1`. The azimuth of `n₁+i n₂`
is `−φ` plus a constant on either side of `ρ=1`. Outward area is
`−dm∧dΦ`, so its pullback is `m′ dρ∧dφ`. The director is smooth
at both poles; integrating the two annuli introduces no jump flux.
Stokes on a disk of radius ρ therefore fixes the circulation at
`Γ(m+1)/2`, including Γ at one and zero in the infinite-radius limit.
Dividing by `2πLρ` gives a maximum at `ρ²=1/3` (derivative sign
`1−3ρ²`). There the flux is `3Γ/4`. No symmetry of the lift enters.

### Global control and topology

Write `Zⱼ=√pⱼ exp(iθⱼ)`. Then `p₁+p₂=1` by
`4r²+(r²−1)²=D²`, `A=dθ₁+p₂ d(θ₂−θ₁)` and `m=1−2p₂`.
Thus `2dA` is pulled-back area wherever the angles exist, and
everywhere by the smooth spinor formula. All primitives differ by
exact forms on ℝ³. In the dimensionless orthonormal cylindrical basis,
direct differentiation gives

    D² A = (4ρz, 4ρ, 2(1−ρ²+z²)),
    D² grad(z/D) = (−2ρz, 0, 1+ρ²−z²).

For `B=A−d(z/D)` and `t=r²` subtraction and completion give

    16D⁴ (27/16 − |B|²) = D(3t−1)²(3t+11) + 64z².

Equality requires precisely the testing circle, where B is tangential.
The transverse components vanish linearly on axis with smooth Cartesian
coefficients. The tail is `O(r⁻²)`, so the squared integral converges
like `∫dr/r²`. Multiplication by `Γ/(2π)` and inverse length `1/L`
attains the disk bound. The same components give `|A|=2/D`.

As a separate helicity check, the cylindrical curl gives
`curl A=4A/D` and `A·curl A=16/D³`. Its integral is
`64π∫₀^∞ r² dr/(1+r²)³=4π²` by `r=tan s`. The gradient correction
contributes only a boundary flux of `(z/D) curl A`, vanishing at
infinity. Hence `∫R*∧dR*=Γ²` with this orientation; the three
inverse lengths cancel the volume scaling. This excludes a single
smooth `λ dβ` for this lift at nonzero Γ. Meanwhile every finite
sphere has zero area flux by extension through its ball. The unit
Hopf invariant uses compactified **three**-space, not a sphere degree
on that boundary.

### What the ceiling tests

Use the [PP background projector and pressure definitions](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
on the fixed unit axis's orthogonal plane. The circumference and norm
use this same plane under a joint boost. Replacing the direct rotational
speed by the entire compensated norm gives

    α_s² = 1 − (v₀²+|dh|²)/c² − (v_perp²+|R|²)/(α c²).

This is a proposed substitution, not the bare Clebsch charge or a
derivation from the wedge formula. A gradient charged separately
as `dh` would not cancel shear. With other loads zero, positivity
requires `L>3√3 |Γ|/(8π v_s)` and the control suffices. At equality
strict positivity would imply a strictly smaller maximum on the compact
testing circle, contradicting its flux. More generally `|∮R|≤∮b ds`
is necessary for a pointwise allowance b; extra loads only reduce b.

The [source exterior example](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2759)
distinguishes phase c from material `v_s=√α c` at `r_c`. Importing
the phase circulation as material gives `L/r_c>3√411/4≈15.2`
at `α=1/137`; importing the material circulation gives `>3√3/4`.
Neither exterior profile fixes the Hopf scale or the coupling. The
test supplies no dynamics, saturation law or evidence of formation.
