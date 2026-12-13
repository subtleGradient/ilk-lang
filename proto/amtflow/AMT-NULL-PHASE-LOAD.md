# Can one-shot magnetic gain be distinguished from a null wave?

## Freeze AT203

Use the [AT202 launch](AMT-NULL-PHASE-RELEASE.md).
Seek a nonzero amplified coefficient of the actual
invariant `1−q` from rate-only data. Control all electric
components and nonlinear errors. Account explicitly for
any profile selection, detector dependence, support cost
and suppression of the seed. Do not equate a divergent
gain coefficient with finite load at vanishing input.
Analytic only.

## Result · a two-bump control has arbitrarily large quartic load response

There is a rate-only witness in which the measured
magnetic response cannot be a null wave. For any
prescribed finite K one can choose a compact launch
and detector event with

    1−q ≥ K ‖σ_t(0)−1‖∞⁴

for every sufficiently small nonzero seed amplitude.
The broad χ launch is independent of this seed
amplitude. The witness selects a second rate bump
using the predicted linear event, **not** a universal
single profile or a blind discovery test.

### 1. Remove the electric ambiguity at one event

Use the planar unseeded history of [AT202](AMT-NULL-PHASE-RELEASE.md).
At first order E solves

    E_tt−ΔE=∂t [m(t,x) x̂×∇δ(σ−φ)]

where δ in this equation denotes first variation.
Indeed the linear charge is zero since the two aligned
spatial gradients vanish, D and H linearize to E and b,
and induction supplies the curl-curl term. Initial E
and E_t are zero because the initial skew and spatial
gradients vanish. Thus `E_x=0` everywhere to first
order, even while the two χ waves overlap. This is
the longitudinal component relative to the original
planar drive, not the direction of any chosen photon.

Fix the single seed profile P from AT202, normalized
to unit peak. Choose a finite T giving a linear event
`(t*,x*,z*)` with `|(b₁)_x|>B` on either pulse,
where z* denotes the transverse two-vector and B
can be arbitrarily large. This is possible by
[the in-layer estimate](AMT-NULL-PHASE-RELEASE.md#4-from-the-projection-to-a-finite-compact-experiment).
Use the following alternative initial σ rate profile
on the **same** unseeded history:

    P*(x,z)=[P(x,z)+P(x,2z*−z)]/2.

The second term is a proper half turn around the x
line through the event. It preserves the oriented
action, unlike a bare spatial reflection in one
coordinate. At first order the two responses add,
their x components agree at the event and all
transverse components cancel there. Thus for P*

    b₁=b* x̂,     |b*|>B,      E₁=0.

The profile is nonnegative, of peak between 1/2
and one, and has bounded integrals and derivative
norms independently of the separation. This argument
uses linear superposition only for the first variation.

### 2. Return to the exact metric

If the original transverse seed radius is S then
`|z*|≤S+T` by finite propagation. The new support
fits radius `3S+2T`. Enlarge the transverse χ taper
accordingly using [AT202 §4](AMT-NULL-PHASE-RELEASE.md#4-from-the-projection-to-a-finite-compact-experiment).
One may center the taper on the event axis, allowing
the half turn to remain an exact symmetry. The compact
exterior, both charges' evolution and initial Gauss
constraints use the same equations as before.

For fixed T and launch the exact smooth solution at
the event satisfies

    |b−δ b* x̂|+|E| ≤ C_T δ².

Here δ is the actual multiplier of P*. Choose it
small enough for continuation and `C_T |δ|≤B/4`.
Then `|b|²−|E|²≥B² δ²/2`. The [optical prescription](AMT-NULL-PHASE.md)
gives, with I and J the laboratory invariants,

    1−q=(I²+J²)/(1+q) ≥ B⁴ δ⁴/32.

Taking `B⁴>32 K` proves the claim. In fact
`1−q=δ⁴ |b*|⁴/8+O_T(|δ|⁵)` by the same field error.
The strict first-order magnetic margin also persists
on an open set of smooth compact profiles at fixed
event and T by continuous dependence. Neither exact
symmetry nor a retuning on the nonlinear solution is
required to retain a strict inequality with slack.

The events, seed and preparation transform together;
the lower bound uses a scalar invariant. This result
is about the changed comparison's metric feedback,
not a PP velocity reconstruction. It does not establish
the same bound for the original single bump. The χ
preparation area grows and the allowed δ can shrink
faster than `1/B`, so there is no uniform final load
or evidence of trapping. Analytic deduction after
`050c3bf`.
