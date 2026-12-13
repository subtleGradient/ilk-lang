# Independent audit of AT214: labels and phase recovery

## Freeze

Audit the [AT214 draft](AMT-NULL-PHASE-INVERSE.md) against
[AT213](AMT-NULL-PHASE-LABEL.md) and the [periodic action](AMT-NULL-PHASE.md).
Check equality of side information and distinguishability for all strings,
derive the elimination from the current representatives, bound both inverses
and phase transport, and test whether the offset can be made compact without
altering the detector comparison. Reject any inference requiring a global
smallness bound uniform in copy count, local access to exterior data or
instantaneous physical propagation. Analytic comparison only.

## Verdict · pass for the stated comparison

Reviewed draft blob `3998dcca1c72`. The count is conditional on the
known family. The inverse uses full current vectors on a compatible
slice. The local counterexample needs a plateau only in the **initial
spatial** gradients: the clock rates still carry the two bumps.

### What the detectors count

At launch each cell has two χ bumps and one σ bump in either order.
The field improvements vanish, so each integrated shift charge agrees
by translation; energy agrees pointwise and momentum density vanishes.
Translating a cell therefore adds no orbital angular momentum. Use one
ball containing the whole triple enlarged by T per cell, with these
balls disjoint. The common bath on the intervening open sets permits
gluing the smooth single-cell histories for any finite n at the same δ.
On the shared precontact slab each active site contributes the same
single-clock current increment to C regardless of its assignment.
In B the weights are 1/2 and 1; the rate density has derivative 3 at
rest, so the second site already resolves the choice for small nonzero δ.

With B withheld, any two different strings differ at a detector with
zero versus at least `B_det⁴ |δ|⁸/32` load by [AT213 §3](AMT-NULL-PHASE-LABEL.md#3-the-distinction-reaches-the-metric).
Thus the additional message must be injective: `2^m ≥ 2^n` for m fixed
bits, attained by the second-site assignments. Neither the total energy
nor the occupied volume is held fixed as n grows.

### Independent elimination and bounds

Vary `−f F∧p_φ∧p_σ` along the two unbroken shifts. Moving the varying
one-form to the front gives `−f L_F p_σ` from φ and `+f L_F p_φ`
from σ. Thus with `H=f L_F`,

    2B−C+j_φ = j_σ + H(p_σ+p_φ),
    C−B−j_φ = j_χ/2 − H p_σ.

The second line independently recovers χ and agrees with substitution
in B. The φ reaction must remain in `j_φ`. In Euclidean chart norms,
align a unit input with a coordinate axis: wedging retains only the
components of F transverse to it, proving the claimed norm bound.
The [matched law](AMT-NULL-EXCEPTIONAL.md) gives temporal derivative
`2P′+4P″=3` and spatial block `−2P′ Id=−Id` at rest.
For either left map M, `M−J` has Lipschitz constant at most 1/2.
Hence differences contract by at most a factor two from below
(`|ΔM|≥|Δp|/2`), and `p ↦ p+J⁻¹(y−M(p))` moves the center by at most
r/2 and contracts by at most 1/2. These are image and existence bounds
respectively; the second solve needs its own center test. Continuity of
the first inverse uniformly over one phase period permits both tests
near rest.

Put `h=(1+r)|κ||F|`. At fixed observations the first line gives
`|p_σ′|≤2·2h=4h`. The second gives the sharper
`|p_χ′|≤4(h+|p_σ′|/4)≤8h`. Thus `|G_X|≤10h`; the draft's route via B
also works (`4[(13/4)4+1]+2=58≤60`). Along a unit-speed path the
absolute lift difference has upper derivative bounded by
`10h₁ |ΔX| + C₀ |ΔD_obs|`. Integration yields the stated looser
exponential bound. A compatible lift supplies existence on every path;
ODE uniqueness from the same exterior value gives identical endpoints.
This gives no path-independent reconstruction guarantee for noisy data.

### Compact plateau and causal control

Take χ displacement `A ζ(x/R)` at launch, with ζ smooth, one inside
unit radius and zero beyond two, `A=πa/(2κ)`. Enclose the pair and
leave more than `2T` between its support and the transition. In the
transition φ and σ equal t, so the gauge source vanishes by repetition
and the scalar feedback vanishes with F. In unit coordinates the
independent χ datum is `(A/R)ζ` with bath rate. Smooth local existence
near rest gives a common positive time for large R; scaling back as
in [AT188](AMT-NULL-TILT.md#3-mechanical-access-and-finite-detector-control)
multiplies that time by R. This avoids assuming small global energy
of the physical taper. The spatial gradients in the shell are visible
to the whole-slice inverse.

Inside, before contact, F is zero and the two current improvements
vanish even though `f(A)=a`. At quadratic order the collision source
is proportional to `κ cos(κA/a)=0`; the first variation of the slope
can enter only at cubic order. Smooth dependence at fixed T then gives
`F=O_T(|δ|³)` and quartic load `O_T(|δ|¹²)`, separated for sufficiently
small nonzero δ from the unshifted eighth-order signal. The initial
phase difference is already in the detector past. No signal from the
shell is required.
