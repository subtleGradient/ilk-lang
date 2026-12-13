# Does the emitted field honor the loaded tensor light cone?

## Freeze AT60

At the separated events of [AT58](AMT-DIRECTION-GENERIC.md) test
the [AT53](AMT-REFERENCE-DIRECTION.md) coupled characteristic
against the PP symmetric cone with nonnegative instantaneous slip
load. Do not assume the velocity sum, orthogonality, a chosen
rotational lift or a negative contribution from another channel.
Use the material tetrad, include Gauss elimination and a genuine
constrained speed witness, and distinguish the η bound from the
tested PP optical requirement. No campaign.

## Result · the emitted wave fails the tighter cone on an accessible state

The η-causal directional law cannot also respect the PP symmetric
light bound at all its weak emitted states if the field's electric
entry supplies the instantaneous slip load. This is a gap between
two different physical readings, not a speed greater than η light.
It persists without imposing the total velocity sum.

### 1. Scales at a separated event

Use the [source distinctions](AST-CONES.md#source-ledger-pinned-blobs-checked-by-hash).
Test `u` as both material and metric axis in `S=−q u♭⊗u♭+H/q`
where H is the η spatial projector. In the material rest tetrad
the S-null speed in η units is q. Require the physical modes to
stay at or inside that cone, not equality for every polarization.
This tests [PP 2151](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2151),
not a resolution of the different optical substitutions in the
source. Use the [velocity load](AMT-CHANNELS.md) with a nonzero
fixed conversion of the electric field to the slip entry:

    1−q ≥ |e_PP|²/α³,      e_PP=κₑ E_rest+o(|ε|⁴),   κₑ≠0.

Other channels may contribute any nonnegative load. If no such
admissible q exists, the identification has already failed.

Choose a profile from [AT58](AMT-DIRECTION-GENERIC.md) with
nonzero leading field on its open separated region. In particular
choose a point where the leading electric vector is nonzero:
for the nonvanishing detector `curl e₄+c b₄` this does not follow
from the detector alone on an arbitrary patch, so use the
[AT57 witness](AMT-DIRECTION-EMISSION.md) first. Its entire compact
free wave on a time interval cannot have e₄ identically zero:
then `curl b₄=div b₄=0` everywhere and its energy would vanish.
At a fixed such point nonzero electric response is itself open
dense in the AT58 profile space by projecting its quartic onto
the witness direction. All further estimates are for a fixed
profile with that property.

By mechanical separation and the fixed-time remainder, in the
instantaneous material frame

    n−1, log B, A−I, v_lab = O(|ε|⁵),
    E_rest=ε⁴ e₄+O(|ε|⁵),      1−q ≥ c₁ |ε|⁸

for some positive c₁ at sufficiently small amplitudes. Thus
`L=(1−(n−1)²−tr(log B)²)I+(n−1)log B` differs from identity
by `O(|ε|¹⁰)`. The same leading slip holds with displacement
instead of E since `E=L d` in that frame. No density–q relation
was used.

### 2. A constrained negative direction

Freeze the [AT54 coupled symbol](AMT-DIRECTION-LOCAL.md) at this
event. Take any unit spatial normal l and phase speed λ positive.
In the constant-parameter wave pencil set the label potential
variation to zero and take a unit transverse gauge potential p.
The magnetic increment has magnitude one along `l×p` up to sign,
and the electric increment has the form `λ p+z l` up to a
choice of phase. The nondynamical scalar potential fixes z by
the varied Gauss equation

    l·L⁻¹(λ p+z l)=0.

This is the minimizing z for the electric square. The directional
polarization is linear in the field, so its pure gauge Hessian
vanishes exactly. The resulting quadratic form on this test vector
is

    λ² [p·L⁻¹ p−(l·L⁻¹p)²/(l·L⁻¹ l)] − (l×p)·L(l×p)
       ≤ λ²(1+C|ε|¹⁰) − (1−C|ε|¹⁰).

In particular at `λ=1−c₁ |ε|⁸/2` this is strictly negative
for sufficiently small nonzero ε while `λ>q`. Reversing the
normal gives the same test. This argument does not require
adjusting an unobserved rotational gradient.

The test vector need not be an eigenvector. At the reference the
kinetic matrix on material and transverse gauge potentials after
Gauss elimination is positive; it stays so by continuity here.
The full reduced pencil is real symmetric and positive definite
at sufficiently large positive speed. A negative Rayleigh value
therefore forces a zero eigenvalue **above** the tested λ.
The scalar Gauss block is invertible and speed nonzero; restoring
that potential recovers the electric constraint, the plane gradient
and magnetic curl satisfy compatibility, and advected entropy and
natural-metric amplitudes vanish in this principal wave. The
coframe correction vanishes on the gradient. Thus the root is
physical for the comparison, not a constraint-violating extension
mode. The [η estimate](AMT-REFERENCE-DIRECTION.md) bounds it above
by one, consistently with this strict lower bound. For small ε
the mechanical speeds are separated from one, so a root here
cannot belong to an uncoupled pure material eigenvector.

### 3. Decision

The two competing corrections enter at different orders: the
load narrows the required cone by at least order eight, whereas
the constitutive pure-field block slows only at order ten or
later. Mechanical mixing cannot remove a negative direction that
already exists on a permitted subspace. At exact cold rest both
cones agree; no test of that state alone could catch this. Under
a joint boost the same failing characteristic covector and the
physical S cone transform together. No second clock factor enters.

This does not exclude laws with a leading nonlinear pure-field
response, a different physical axis or a different load for
radiation. It does reject admitting this implementation by simply
renaming its generated electric and magnetic entries, even as
internal velocities independent of transport. The controlled
history is a necessary test: if a proposed PP reading fails
earlier, stop at the earlier violation. Analytic deduction after
`d49672d`.
