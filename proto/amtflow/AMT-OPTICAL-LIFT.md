# Can the restricted optical probes be lifted?

## Freeze AT26

On the perpendicular cylindrical backgrounds of [AT25](AMT-OPTICAL-TRIAD.md)
test spatial access to its two critical probes with fixed
shifted scale. Separate velocity-only Clebsch lifts, maintained
orthogonal gradients and slip perpendicular to rotational velocity.
Require smooth spatial perturbations or a controlled high-frequency
symbol argument accounting for the one-derivative offset between
rotation and its curl. Include a hidden longitudinal rate or
velocity perturbation, not just a chosen inverse curl. Do not
identify spatial access with actual time propagation.

## Result · both probes fit the velocity ledger; gradient orthogonality removes them

For the two directions at the [AT25 cylindrical state](AMT-OPTICAL-TRIAD.md#3-kinematic-access-is-not-dynamical-admission),
there are local families of actual spatial lifts giving arbitrary
leading probe ratios even if slip stays perpendicular to rotational
velocity. A hidden longitudinal perturbation is essential to the
radial example. If the Clebsch **gradients** must also stay
perpendicular, a differential identity instead forbids the two
ordinary real-phase magnetic probes at fixed shifted scale.

### 1. Exact spatial family

Work in the inertial bath with dimensionless cylindrical coordinates
`ρ,θ,z` off axis. Take `m,C>0`, `r=m θ̂`, `d=(C/ρ)ρ̂`,
`B=(m/ρ)ẑ`, `Q=1−m²/α³` and `q=Q−|d|²/α³>0`. Here `P=0`
on the slice so the [canonical shift](AMT-OPTICAL-TRANSFORM.md)
does not change B, and the comparison identifies slip with d.
No other load is active. In AT25 notation `i=ρ̂,j=ẑ,k=−θ̂`.
For any small planar angle field λ let

    r=m(cos λ θ̂ + sin λ ρ̂),
    d=U(cos λ ρ̂ − sin λ θ̂),     B=curl r.

Take all functions independent of z. Then both perpendicularities
`r·B=d·B=0`, and `d·r=0`, hold exactly. The first-order spatial
equation `div d=0` determines U from data on a cylinder by
characteristics since `cos λ≠0` nearby. Q stays fixed; q follows
the slip. Nonvanishing planar r has a local spatial Clebsch
representation: choose β constant along its transverse direction
with nonzero gradient, and absorb the remaining factor into l.
This construction makes no initial claim about `grad l·grad β`.

Vary λ at zero with `w=m δλ`, `v=δU`. Differentiation gives

    δr=w ρ̂,       δd=v ρ̂−Cw/(mρ) θ̂,
    Z=δB_z=−∂θ w/ρ,     ∂ρ(ρv)=−(C/m) Z.

The last identity includes the derivative of the longitudinal
part of δd. The probes below are linearizations of exact local
data at fixed frequency, **then** high-frequency limits. Use
real and imaginary parts separately. The spatial patch is fixed;
the allowed nonlinear perturbation size may shrink with frequency.

### 2. Two independent tests at one event

Fix `ρ=ρ₀, θ=0` in the patch. For the angular normal k take
`Z=Z₀ exp(−iNθ)`, `w=ρZ/(iN)` and

    ρv=[ρ₀ v₀−(C/m)(ρ−ρ₀)Z₀] exp(−iNθ).

The leading pair at the event is `δd=v₀ i`, `δB=Z₀ j`.
The angular d correction is `O(1/N)`. The signed propagation
test can choose either amplitude ratio since `v₀,Z₀` are
independent. The unit phase normal is k; local wavenumber
is `N/ρ₀`.

For the radial normal i take

    w=(w₀−ρ Z₀ θ) exp(iN(ρ−ρ₀)),     Z=Z₀ exp(iN(ρ−ρ₀)),
    ρv=−(C/m) Z/(iN).

The leading pair is `δd=C w₀ k/(mρ₀)`, `δB=Z₀ j`.
Here w is **order one** and longitudinal relative to the
phase normal. Its fast radial derivative drops out of curl;
the slow angular derivative supplies the magnetic perturbation.
Discarding longitudinal δr in a symbol-only inversion would
incorrectly rule this out. All remainders are explicit and
bounded on a smaller patch away from the axis. These are
initial spatial amplitudes, not time-dependent eigenmodes of
a lift. Boost the data and bath together. No signal speed is
inferred solely from an initial phase.

### 3. A different answer for maintained gradient orthogonality

On a regular patch with `r=l grad β` and `grad l·grad β=0`,

    r×B/|r|²=grad log|l|.

Allow **arbitrary** smooth 3D perturbations with fixed Q, no
other loads and `δP=0` throughout the slice. Thus `r·δr=0`,
`δr=w ρ̂+h ẑ` and still `Z=−∂θ w/ρ`. The radial and angular
entries of `δ(r×B/|r|²)` are `Z/m,−w/(mρ)` respectively,
regardless of h. Vanishing axial curl requires

    ∂ρ w=−∂θ Z=∂θθ w/ρ,     ∂ρ(ρZ)=∂θθ Z.

The last identity is necessary for the **observed magnetic
entry**, with no inverse curl or bound on hidden velocity.
An angular oscillation of frequency N with smooth nonzero
leading amplitude would contribute order `N²` on the right
and only bounded terms on the left. A radial oscillation with
phase `Nρ` contributes order N on the left and bounded terms
on the right. This excludes both probes with regular amplitude
expansions (bounded slow derivatives through order two after
factoring the phase). A boundary layer with amplitude changing
on the `N⁻²` radial scale is not such a probe. For example
`w=ρ^(−N²) cos(Nθ)` solves the first identity, illustrating
the distinction. It is a spatial compatibility equation, not
a proposed heat equation in time.

Consequently the two velocity-ledger probes are available as
local spatial data under the stated identification. This does
not prove that a constrained dynamics preserves them. Enforcing
gradient orthogonality instead costs those optical capabilities
at this background and fixed Q. Other load channels changing
`|r|`, nonzero scalar perturbations, or a new physical induction
pair can evade this restriction. [The source audit](AMT-ORTHOGONAL-SOURCE.md)
explains why the two readings must stay distinct. Analytic
deduction after `eaf8a2e`.
