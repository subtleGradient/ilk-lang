# Independent check of late skew observations

## Freeze ATR42 · 2026-12-13

Audit [AT42](AMT-ENTROPY-AVERAGE.md) (freeze `18acd0d`, draft blob
`9de6400`). Analytic only, exact flat bath slices in three space
dimensions. Apply the [source distinctions](RELATIVITY.md) and
[admission gate](../../.tasks/task-shatter-relativity.md): conditional
rest identities, no inference of a moving law or physical cone.

Require compactness as well as closure under translation. Check each
momentum endpoint separately, the curvature endpoint and escape of
energy to infinity. Test the moving observation on unconstrained
cutoff data, including longitudinal modes, and recover the constant
for physical energy. Allow adversarial window starts and tracks.
Reject an interchange of long-time and translate limits, a hidden
constraint projection, or pointwise decay inferred from a mean.

## Verdict · audit freeze `ae80bf4`

**Conditional pass.** Require the freeze's uniform regularity in
§1, for instance a global bound on first spacetime derivatives of
all state fields, **in addition to** closure of the equations under
the resulting limits. In the audited draft this bound appears in an
example. Smoothness, compact state range and closure alone do not
give subsequences: even bounded smooth bumps can narrow indefinitely
with bounded spatial L² norm. The proof also uses production and
the measured energy as continuous functions of the converging state;
weak-star convergence of derivatives cannot pass their squares.

### Two distinct limits

With that bound, any late sequence admits a diagonal locally uniform
limit with weak-star first derivatives, on all of spacetime. Smooth
state coefficients multiplying one derivative pass; all constraints
and both rest balances must survive. Fatou on each slice preserves
the L² budgets. Every fixed translated box costs at most the entire
production tail, hence the limiting shape stays I. At I the proper
shape rate kills projected shear. In the [AT40 cutoff](AMT-ENTROPY-DECAY.md#3-eliminate-rotation-and-expansion-without-a-period)
the squared velocity deviation costs only O(radius) in a spacetime
box, versus two inverse powers from the cutoff. Thus expansion and
rotation vanish. The perpendicular-line argument uses the inherited
Lipschitz bound to rule out a nonbath line by spatial L². Only now
does entropy imply static n.

Next average **that entire solution**. For either momentum density m
and compact spatial test ψ the endpoint costs at most
`2 ‖m‖∞ ‖ψ‖₁/L`. A distributional balance with merely bounded m
uses almost-everywhere endpoints or smoothed end caps. Keep ψ fixed
until after this limit. Bounded derivatives give local compactness
of the three spatial averages. Fatou gives `∫J≤E_*`, not equality;
the common budget follows from bounded a,c and the vector L² bounds.
The [AT41 force sign](AMT-ENTROPY-SKEW-REVIEW.md#work-and-force-signs)
gives `grad(n²/2+nG)−G grad n=n grad(n+G)=0`. The mean of
`n−1+G` on expanding balls tends to zero by L² and L¹ respectively.
Hence `G=1−n`. The corrected stress `S−G² I/2` is integrable and
divergence free; the radial virial error costs only its shell tail.

Consequently `∫J=3∫G²/2≤(3/2) K₀ ‖G‖∞ ∫J`, decisive under the
weak bound. Alternatively `pJ=n(1−n)` and the uniform Schur margin
gives `p(p+1)J≤(1−δ)n²` for some δ positive. Thus
`1≥n≥(p+1)/(p+2−δ)>3p/(2+3p)` for `0<p≤2`, including the
coincident thresholds at two before the margin. The trace
`(1−n)[(2+3p)n−3p]/(2p)` forces n one. Both routes fix the
mechanical state at every translated origin. A nonzero compact
solenoidal free pulse has zero local forward mean by sphere support:
`J=0` alone cannot fix instantaneous skew data.

### Check the observation operator before imposing constraints

For the normalized pair let A be the proposed eight-component
generator. Curl is self-adjoint, grad and minus div are adjoints.
The Fourier matrix is skew-Hermitian and its square on each vector
is `c₀²(grad div−curl curl)=c₀² Δ`; the mixed blocks vanish and
the scalar blocks give the same Laplacian. Thus

    U(t) = cos(c₀t|∇|) I + A sin(c₀t|∇|)/(c₀|∇|).

The sine quotient is the three-dimensional spherical wave kernel;
time and space differentiation preserve its support. Without the
scalars, a pure gradient would stand still, invalidating this step
on unrestricted data. With solenoidal vectors and zero scalars the
physical subspace is invariant. Uniqueness also holds for the
limiting bounded-in-time L² distributional solution: localize in
Fourier space to bounded frequencies and solve the bounded linear
ODE, then exhaust frequency space. Local continuity fixes its trace.

On a finite interval set `Tf(t)=P(t)U(t)f`. The **kernel blocks**
of `TT*` are contractions, not necessarily the whole operator.
At lag τ the greatest distance between the two balls is at most
`2R₀+v_*|τ|`. Strict separation from the wave sphere makes the
block zero, first on smooth interior data and tests, then by L²
density. With `h=2R₀/(c₀−v_*)`, each row and column integrates
block norms to at most `2h`. Hence `‖T‖²≤2h`; dividing both
squared field norms by two gives exactly `2h E_*`. No acceleration
bound enters. This argument loses its uniform constant as the speed
gap closes; that is not evidence of binding at equality.

### Order of quantifiers

Fix R₀, a common speed gap and L first. If arbitrarily late windows
beat `C+ε`, `C=2h E_*`, pick actual offending tracks. Recenter at
each start event. Tracks now lie within `v_* L` and have a common
modulus, so extract them together with the fields. Integrate over
the fixed product `[0,L] × B(0,R₀)` evaluating at the shifted
positions. Uniform convergence there contradicts the free bound.
This gives one start threshold `s₀(L,ε)` for all tracks.

For duration T starting beyond that threshold, the absolute mean
is at most

    (C+ε)/L + M L/T,

where M bounds the spatial integral of absolute energy. For signed
observables apply the fixed-window contradiction to both signs;
a bound on the signed whole-space integral alone would not bound a
ball, but compact state range already supplies a local M for fixed
radius. Send start and duration to infinity, then L to infinity.
No uniform threshold in L, global nonlinear spacetime bound or
pointwise skew decay follows. The cold state saturates zero; bounded
pulses separated by growing gaps illustrate what a zero mean allows,
without asserting such a nonlinear solution exists.
