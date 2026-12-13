# What can the tensor alone say about a moving spatial wedge?

## Freeze AT104

Remove the [AT103](AMT-ROTATION-TWIST.md) field equations
and the assumption of an ambient closed two-form. Given smooth
u and a nonzero rest magnetic vector b, test local existence
of a smooth projected pair `Dλ×Dβ=b`. Seek necessary and
sufficient conditions, finite-jet recovery on a nondegenerate
patch, explicit passing and failing controls, and the scope
of any generic statement. Separate the two-form from the
velocity lift, and spacetime jets from initial data. Analytic only.

## Result · three measured rows can fix the missing temporal area

On a full-rank patch the spacetime two-form of any **single**
projected pair is fixed by the material axis, magnetic vector
and their derivatives through order two. A third-order closure
test on that patch is necessary and sufficient for a local pair.
The unrestricted tensor jets generically fail it. This is a
kinematic test, not an assertion about probabilities in a
particular evolution or a new way to advance data in time.

### 1. Which extension is being tested?

Use the flat baseline spacetime, oriented volume ε with
`ε=dt∧dx∧dy∧dz` in a positive inertial chart, unit future u
and spacelike b orthogonal to u, nonzero on the patch. Set
`θ=−u♭`. The inputs are available from the [tensor split](AMT-CHANNELS.md#L91)
where the time axis is resolved, after removing the printed
fixed magnetic normalization. At a degenerate symmetric block
an unspecified u is **not** inferred. D denotes projection
to the local rest planes, not a choice of simultaneity slice.
This tests that moving extension of the printed Euclidean wedge.

For a candidate `F=dλ∧dβ`, both potentials are constant
along b because their rest gradients cross to b. Thus
`i_b F=0`. Every two-form with that kernel inclusion has
a unique representation

    F=i_b i_V ε,          V modulo multiples of b.

In the rest tetrad its spatial dual is `θ(V)b`, so impose
`θ(V)=1`. Conversely any such F that is closed works locally:
in a flow box of b it has only transverse components and by
Cartan's formula `ℒ_b F=0`. It descends to a closed nonzero
two-form in three dimensions. Straighten its kernel line
there; in the two remaining coordinates x,y it is
`f(x,y) dx∧dy` by closure. Take λ=x and integrate f in y
for β. This proves sufficiency without a global chart,
orthogonal-gradient condition or a prescribed rotation norm.

### 2. Exact transport and a finite test

Choose flow coordinates `y¹,y²,y³,s` with `b=∂s` and
`ε=J dy¹∧dy²∧dy³∧ds`, J positive. These coordinates are
only for the proof; s here is not a density. The condition
is exactly the existence of three smooth functions `vᵃ(y)`
such that

    θ_a(y,s) vᵃ(y)=J(y,s)   for every s,       ∂a vᵃ=0.

Indeed `vᵃ=J Vᵃ` are the transverse flux components of F;
closure says both that they are s independent and that their
three-dimensional divergence vanishes. This characterizes the
lower-rank case too, without promising unique reconstruction.

For a test in the input variables form covectors

    θ₀=θ,       θ_{j+1}=ℒ_b θ_j−(div_ε b) θ_j.

All annihilate b. In the flow chart `div_ε b=∂s log J`,
so `θ_j=J ∂sʲ(θ/J)`. Any lift must satisfy

    θ₀(V)=1,        θ_j(V)=0   for j≥1.

If `θ₀,θ₁,θ₂` are independent on a neighbourhood, the first
three rows determine V modulo b at each event. Solve the
three linear equations and test `d_ext(i_b i_V ε)=0`
on the neighbourhood. This uses at most third derivatives
of the measured inputs and is sufficient by §1. In particular
`θ₃(V)≠0` at a single point already rejects a local lift;
passing that row alone is not sufficient. No inversion near
singularity is licensed: when rank drops use the original
transport problem. The argument is covariant under joint
boosts of u,b and the measurement domain.

### 3. Controls separating transport, divergence and freedom

Use inertial coordinates t,x,y,z, with `b=B ∂z`, B positive,
and `θ=Γ(dt−z dx−z² dy)` in a small patch about zero,
`Γ=(1−z²−z⁴)^(−1/2)`. Then `J=B` for transverse
coordinates t,x,y. The transport requirement becomes

    vᵗ−z vˣ−z² vʸ=B/Γ.

The first three rows are independent. For `B=Γ` the
unique result is `v=(1,0,0)`, giving `F=dx∧dy`. Replacing
the right side by `1+z³` fails the third derivative row
at zero. Replacing it instead by `1+t` passes the entire
transport hierarchy but forces `v=(1+t,0,0)` with divergence
one, impossible. All profiles are smooth and timelike where
required. With constant `θ=dt`, `B=1`, only `vᵗ=1` is
fixed: both `dx∧dy` and `d(x+t)∧dy` give that spatial
wedge. More generally for this constant θ the chart test
requires `∂z B=0`, the usual divergence condition for
this vertical b.

### 4. How restrictive is the test?

At a fixed event in the space of freely specified smooth
third jets obeying only unit timelike u, nonzero spatial b
and `θ(b)=0`, failure is open dense in the following sense.
First, independence of the first three rows is open dense.
Hold b and its flow chart fixed. The normalized timelike
covectors annihilating b form a two-dimensional surface in
the transverse cotangent space. Their variations tangent to
that surface span the quotient by θ. Varying the first and
second s jets of θ within this surface can therefore make
`θ₁,θ₂` independent modulo θ by arbitrarily small perturbations,
in that order. Chart metric derivatives give fixed lower terms
at each step. Next replace b by `f b`, f positive, equal to
one through order two at the point. In the same transverse
coordinates the transport right side becomes `f J`, with
θ unchanged. Arbitrarily changing `∂s³ f` changes the third
equation while leaving v at the point fixed. Thus full rank
with failed third row is itself open dense. Local smooth
jet perturbations can be realized with cutoffs preserving
normalization and orthogonality.

This is **not** a density claim on solutions with differential
constraints. [AT103](AMT-ROTATION-TWIST.md) gives a separate
mechanically reached obstruction. The recovered F, when it
exists, does not determine `λ Dβ`: even `λ↦λ+constant`
keeps F fixed while changing that velocity. The test uses
spacetime jets, not necessarily available from one stored
slice, and reconstructs a derived quantity rather than adding
a history channel. Analytic deduction after `86245f1`.

Correction to `fbcf865`: `∂s=b=B∂z` gives `dz/ds=B`,
so the volume density multiplies by B, not its reciprocal.
This corrects the example amplitudes and rescaling in §4;
the row test and the rank conclusions use the same J as §2.
