# Independent audit of the hidden clock assignment

## Freeze · AT213

The [AT213 draft](AMT-NULL-PHASE-LABEL.md) was visible at freeze.
Reconstruct its claims from [AT193](AMT-NULL-PHASE.md). Reject if
the swap is global, a visible jet or conserved integral distinguishes
the launches, or causal isolation fails. Check the same-channel
control, mixed source and support independently. Require a fixed
non-null event, not just nonzero forcing or field; verify the load
constant with a finite-time remainder. Analytic comparison only,
under the [source distinctions](RELATIVITY.md); no physical admission.

## Verdict · pass for the specified observations at `6f3b136`

### What the third bump buys

Let D be the integral of the change in one raw charge density
`2sP′(s²)` for one bump (P here denotes the clock action). Initially
the spatial gradients and field vanish, so both current improvements
vanish and the excess raw charges in `(φ,χ,σ)` order are `(0,2D,D)`
in either case. Thus the common and second shift charges are `3D`
and `2D`. Without the third bump the second charges would instead
be D and `3D/2`. The excess energy density is identical pointwise:
each occupied point has the same unordered rates. Momentum density
vanishes, so angular momentum vanishes and even the initial energy
moments match. Compact disturbances and the [exact balances](AMT-NULL-PHASE.md#1-periodic-action-and-exact-balances)
preserve the integral equalities. The second shift **density** generally
distinguishes the launches immediately.

Equality of the first two labels is invariant under any common
permutation. Locally, however, with one excited clock the other two
have identical differentials: the gauge three-form vanishes even
when the slope varies. Zero F kills the reciprocal sources, and the
metric-independent interaction adds no Hilbert stress. The remaining
scalar stress is the same for either extra clock; φ stays at t.
Uniqueness patches these solutions wherever unit cones see at most
one bump. The radii `1+|t|` are below L on the claimed slab, giving
equality on an open set and hence of every visible jet. The third
center is more than `2(1+T)` from each partner. In A the pair still
has two identical bath clocks throughout overlap, so the zero-field
control extends through T.

### Collision and an independent detector selection

In B the leading gauge three-form is proportional to
`δ² dt∧du₁∧du₂`; the slope correction is quadratic in X at zero.
At the proposed point take transverse direction y. The two outward
unit vectors have cross product of magnitude `2L/r₀²`. Writing
`M=∫₀¹ ρ P(ρ)dρ` for the rate profile moment, the radial integral
has zero endpoint derivative there, leaving `u_r=−M/(2c r₀²)`.
Hence the electric forcing magnitude is `|κ| L M²/(2c² r₀⁶)>0`.
This alone does not exclude a null field.

The forcing is divergence-free and azimuthal. The electric wave
equation has its time derivative as source and zero data; the vector
Laplacian preserves the azimuthal sector. With cylindrical radius r
and `e_θ=x̂×e_r`, put `Ψ=r∫₀ᵗ E₂θ ds`. Induction gives
`r b₂=x̂ Ψ_r−e_r Ψ_x`. Identically zero Ψ would force both fields
zero, contradicting the forcing.

Choose a sign S and point with `SΨ=m>0`. Maximize
`SΨ−mt/(2T)` over space and `0≤t≤T`. Compact support makes the
positive maximum attainable off axis at positive time. There both
spatial derivatives vanish and `SΨ_t≥m/(2T)`, using the left derivative
if time is T. Thus `b₂=0` and `B=|E₂|>0` at one amplitude-independent
event, without differentiating any maximizing path.

### Error and scope

For fixed geometry, a and κ, the [finite-window estimates](AMT-NULL-RADIATION.md)
apply with X evolved by its rate: this adds a smooth lower-order
equation. Take enough initial regularity to retain more than `3/2`
spatial Sobolev orders after three parameter derivatives. For small
`|δ|` with `C_T |δ|≤B/4`, the electric and magnetic magnitudes are
respectively at least `3Bδ²/4` and at most `Bδ²/4`. Thus
`|I|≥B²δ⁴/4`, while `J=O_T(|δ|⁵)`. The [load identity](AMT-NULL-PHASE-LOAD.md)
gives the claimed lower bound `B⁴δ⁸/32` and leading term `B⁴δ⁸/8`
with ninth-order error. The invariant comparison survives joint boosts
of the slab and event. It proves failure of prediction from this
restricted history, not from full Cauchy data, and implies neither
far-field radiation nor a result for the original PP dictionary.
