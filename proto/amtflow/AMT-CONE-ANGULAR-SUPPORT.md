# Does the final angular distribution bound earlier spreading?

## Freeze AT144

Generalize the [AT143](AMT-CONE-PLANES.md) plane multiplier
to any sublight slope. Compute the nonzero boundary term
from the limiting rays, including atoms on the crossing set.
Test directional confinement from compact launches, angular
degeneracy for solenoidal momentum, and an integrated pressure
control. Distinguish the geometry of traces from a constitutive
law for motion. Analytic only.

## Result · the asymptotic rays constrain the entire history

For the [AT142 finite momentum class](AMT-CONE-NULL.md#2-the-launch-determines-a-moment-even-though-the-skew-need-not-converge)
write `C=conv(supp ν)`. If the launch measures ρ₀,j are
supported in compact K, then at every trace time

    supp ρ_t ⊂ conv(K)+t C.

In particular a missing open angular cap forces a strict
directional speed bound on the energy support in that
direction. For nonzero energy and solenoidal launch momentum,
C must contain zero in its **three-dimensional interior**,
even without compact initial support. These are necessary
conditions, not a construction of such a global history.

### 1. The angular boundary term

Use the [AT143 multiplier](AMT-CONE-PLANES.md#1-test-the-whole-future-at-once)
with `u=n·x−σt`, `ℓ=(−σ,n)` for unit n and `|σ|≤1`.
These are test planes, not generally null. The pushforward
of `S(ℓ,ℓ) dx dt` by u now has density

    H(h)=∫ (n·ω−σ)₊ dν(ω)
          + ∫_{n·x>h} (σ dρ₀−n·dj).

To check the new term put `a=n·ω−σ` on each limiting
ray. For the smoothed ramp F with `F″=f` as in AT143,
the Hessian-of-cutoff error has limit on that ray

    (∫f) a₊ ∫₀^∞ s χ_ray″(s) ds = (∫f) a₊,

where `χ_ray(s)=χ(s,sω)`. The mixed cutoff error tends to

    2 (∫f) a₊ ∫₀^∞ χ_ray′(s) ds = −2 (∫f) a₊.

Indeed away from `n·y−σs=0` the derivative `F′(L(n·y−σs))`
is eventually constant on either side outside a fixed thin
strip. Within the strip the same matrix Cauchy–Schwarz
bound as AT143 applies since `ℓ·(1,ω)=0` on every
crossing ray. Continuous cutoffs separating the strip
justify this limit even for atomic ν. The net error is
negative, so it adds the positive angular term on the
right. As checks, at σ one it vanishes, while at σ minus
one it is `E₀+n·P` by the angular first moment.

In particular every launch half-space must obey

    ∫_{n·x>h} (n·dj−σ dρ₀) ≤ ∫ (n·ω−σ)₊ dν.

The sign holds for all h by right continuity. The formula
for the flux itself is a density identity, not a choice
of trace on every exceptional plane.

### 2. Earlier support and angular dimension

Take `σ=max_{ω∈supp ν} n·ω` for nonzero mass. For
`h>max_K n·x` both terms vanish. The contraction is
strictly positive wherever ρ is positive: at rest S
has eigenvalues e,p,p,p all positive there, and the
change of frame is invertible. Thus energy vanishes on
`n·x>max_K n·x+σt`. As in AT143 use a countable dense
set of normals and weak trace continuity. The sum of
the two support functions is that of `conv(K)+t C`.
This reasoning uses the existence of a whole future
solution; it is not a prescription of a local front speed.

If the launch momentum is solenoidal, take j zero. At
σ zero the density for every h is now constant,

    H=∫(n·ω)₊ dν = (1/2)∫|n·ω| dν,

using the zero angular mean. If H vanished for some n,
the contraction `S_sp(n,n)≥p` would vanish in the whole
future, contradicting nonzero conserved energy. Hence H
is strictly positive for every n and has a positive
minimum on the sphere by continuity. The support function
of C is at least `H/E₀`, proving the interior claim.
In particular two opposite beams cannot account for
such a launch. Four noncoplanar rays are not ruled out
by this dimension test alone.

### 3. Pressure cost in any spatial slab

In the solenoidal case the stationary-plane identity gives
for any real `h₁<h₂`

    ∫_{t>0, h₁<n·x<h₂} p dx dt
        ≤ (h₂−h₁) ∫ (n·ω)₊ dν.

This is independent of where the slab is placed. A measured
nonzero pressure integral in one bounded region therefore
puts a lower bound on the angular spread in **every**
direction by enclosing that region in slabs. For example
a radius R ball with pressure integral I over any time
interval implies `C` contains the ball of radius
`I/(2 R E₀)` about zero.

The comparison uses the same frame for stresses, launch
and angular velocities; a joint boost transforms the
plane covector and the [ray measure](AMT-CONE-NULL.md#3-joint-boosts-and-slice-interpretation).
A vanishing momentum remainder on one launch slice is
not prescribed on a different slice. No universal angular
isotropy, microscopic radiation model or physical admission
is asserted. Analytic deduction after `f7bb7ce`.
