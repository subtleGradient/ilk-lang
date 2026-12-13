# Can an orthogonal lift carry outgoing radiation at bounded load?

## Freeze AT8

Retain the [compact free pair](AMT-COMPACT-LIFT.md), pointwise
transverse orthogonality and spatial Clebsch form. Allow the full
potential rate. Test whether a nonzero packet requires unbounded
integrated rotational load at late times by comparing the radiation
direction with the projection of curl b perpendicular to both e and b.
Handle zeros of the radiation field, nonuniform alignment and the
distinction between a coefficient obstruction and a physical energy law.

## Result · at least quadratic growth of integrated load

For any nonzero smooth free packet with compact initial e,b in
three spatial dimensions, a lift obeying the two orthogonalities
`r·e=r·b=0` and `curl r=b` must have

    ∫_{t−R≤|x|≤t+R} |r|² dx ≥ C t²

for all sufficiently late times of existence. C is strictly positive
and depends on the packet. This holds with unrestricted gradient
part of ṙ. A local test against b avoids dividing by a radiation
amplitude near its zeros and gives a rate, rather than just divergence.

### 1. The outgoing part is transverse

Use [AT7 conventions](AMT-COMPACT-LIFT.md), in particular
`ė=−curl b`, `ḃ=curl e` with both divergences zero and smooth
initial data supported in `|x|≤R`. Write `ρ=|x|`, `n=x/ρ`,
`s=ρ−t`. On the outgoing shell `|s|≤R`,

    e=E(s,n)/ρ+O(ρ⁻²),    b=B(s,n)/ρ+O(ρ⁻²).

Here E,B are smooth and the remainders obey the same estimates
after a fixed number of s and angular derivatives at fixed ρ,
with one additional inverse power for a ρ derivative at fixed s.
For completeness each field component is a 3D wave with compact
initial value f and rate g. Its solution is `∂t K_t f+K_t g`,
where `K_t g=(4πt)⁻¹∫_{|y−x|=t}g(y)dS_y`. In coordinates
`y=z+a n`, `z⊥n`, on the bounded support only the sheet

    a=ρ−√(t²−|z|²)=s+O(ρ⁻¹)

contributes at late times. The area factor divided by t is
`1/√(t²−|z|²)`. With t replaced by `ρ−s`, the formula multiplied
by ρ extends smoothly in `1/ρ` at zero on each angular chart
(rationalize the expression for a). Differentiation under the
bounded z integral gives the stated uniform remainders. At fixed
x, `∂t=−∂s`. This is a controlled far-field expansion in the
bath frame, not a low-velocity expansion.

The leading divergences give `n·E_s=n·B_s=0`. Induction gives
`−B_s=n×E_s`. Compact support in s therefore fixes

    n·E=n·B=0,     B=−n×E.

The sign reverses with the opposite curl convention. Both profiles
cannot vanish identically: the free norm is constant and the shell
volume grows only quadratically, so a uniform inverse-square field
there would have vanishing norm. The spherical means formula gives
zero outside the shell at late time.

### 2. Test the curl on a patch, not the entire wave

Fix a smooth nonnegative test weight ζ supported strictly inside
an open patch of `(s,n)` where `|B|` is bounded below by a positive
constant, with `∫ζ|B|² ds dΩ>0`. This is possible by the preceding
step. On this compact patch the leading vectors are perpendicular
and of equal nonzero length. For all sufficiently large t the
unit vector parallel to `e×b` differs from `−n` by at most `C₁/t`
by smooth normalization on that patch. Since a spatial Clebsch
lift has `r·b=0` and the strong reading requires `r·e=0`,

    |r−(r·n)n| ≤ C₁ |r|/t.

No gradient orthogonality of the potentials was used. Define a
compact spatial test vector **at that time**

    Y(x)=ζ(s,n)B(s,n)/ρ.

The field expansion gives `∫b·Y dx=∫ζ|B|² ds dΩ+O(t⁻¹)`.
On the other hand

    curl Y = n×∂s(ζ B)/ρ + O(ρ⁻²).

The order `1/ρ` term is purely tangential. All angular derivatives
and the derivative of the denominator cost another power. The
support of these derivatives stays in the chosen regular patch.
Thus `|r·curl Y|≤C₂|r|/t²` there, even if r grows. Spatial
integration by parts and Cauchy–Schwarz on volume `O(t²)` give

    0 < (1/2)∫ζ|B|² ds dΩ ≤ ∫b·Y dx
      = ∫r·curl Y dx ≤ (C₃/t) ‖r‖_{L²(shell)}.

This proves the claim. Only the local curl identity is required;
exterior tails of r cannot alter this test. There is no physical
cutoff, amplitude floor or assumed bound on a derivative of r.

### 3. Consequences and controls

In the instantaneous [PP velocity ledger](AMT-PACKET-STRESS.md)
`D≥|r|²/α³`. Hence a bounded integral of D is inconsistent with
this global leading packet. With initially compact r, [AT7's
pointwise norm estimate](AMT-COMPACT-LIFT.md#2-a-lower-bound-on-what-cannot-be-discarded)
also gives `∫₀ᵗ ‖grad χ‖₂ ds ≥ c₀ t` at late times, `c₀>0`.
This is a lower bound on a rate integral, not dissipated energy.
The coefficients and large-time estimates use the initial inertial
bath and transform with it. No interchange of the small-amplitude
and infinite-time limits is made.

The two perpendicularities matter: if the slip condition is dropped,
a compact solenoidal vector wave r with `e=ṙ`, `b=curl r` solves the
pair and has bounded spatial L² norm in 3D by the same shell formula.
For instance take azimuthal initial r and rate about a fixed axis,
smooth and supported off it. Rotational covariance and reflection
oddness across meridian planes keep r azimuthal, hence `r·b=0`
and a local angular Clebsch chart exists away from the axis. This
control is not a claim of a global nonsingular angle chart.

No stress conservation was used. In particular a Maxwell energy
that ignores D can remain constant during such hypothetical load
growth. Which budget is physical is a distinct question. The
result neither constructs a growing lift nor rules out a packet
whose leading pair ceases to be free, a different slip reading,
or a bounded nonlinear evolution lacking a uniform coefficient
description. Analytic deduction after `5e1261b`.
