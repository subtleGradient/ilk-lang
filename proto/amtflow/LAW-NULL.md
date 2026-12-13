# Can saturating G1's response make it causal for unrestricted fields?

**OURS · conditional no-go, [independently challenged](LAW-NULL-REVIEW.md).** A
bounded nonlinear replacement for G1's electric softening cannot by
itself give a causal neighbourhood of every field on relaxed material.
The obstruction is to unrestricted fields, not to a local effective law.

## Hypotheses

Take the [G1 kinematics](LAW-GRADIENT.md) and replace its interaction by

    ℒ = −e_SC1 − g F:F/4 + D f(Z),   Z=(E,B),   g>0,
    D = (s−1)²/2 + αs² Φ.

Here f is any real C² function on the whole six-dimensional field space
in material rest axes, with no dependence on derivatives of F. No
isotropy assumption on f is needed for the pure field test. Any axes
used to define it must stay fixed under field-only variations. Assume
no other principal terms. As in G1, internal rates are algebraic, with
no additional restrictions on the physical wave polarizations. Require:

* at every finite Z, positive mechanical stiffness at relaxed rest;
* at the same Z and arbitrarily small nonzero uniform isotropic strain,
  a positive kinetic form and no superluminal characteristics on the
  physical, Gauss-reduced variational symbol.

The strain interval need not be uniform in Z. For the second test it
is enough to have a sequence of positive D approaching zero at fixed Z.
Constant fields, relaxed isotropic strain and constant velocity solve
the local balance equations. No assumption about their global energy
is needed to test a principal symbol.

## Two inequalities

**1. Mechanical test gives a ceiling.** At relaxed rest D and its first
variation vanish. The only interaction Hessian is `f(Z) δ²D`. As in
the [focusing calculation](LAW-G1-FOCUS.md), inertia is unchanged
and the spatial stiffness is multiplied by `1−f(Z)`. Hence `f(Z)<1`.
An upper bound alone suffices for what follows.

**2. Light-speed test gives convexity along every plane-wave line.**
Fix a unit spatial direction n and transverse potential amplitude p.
For phase `n·x−t` the field variation in the conventions `F_0i=E_i`
is `N=(−p,n×p)`. Freeze the material variation to zero. The free
Maxwell quadratic form vanishes on N. Write `L=(n,0)` for the electric
longitudinal correction supplied by the scalar potential. On `N+yL`
the action Hessian is

    g y² + D (N+yL)ᵀ H (N+yL),     H = f″(Z).

Gauss sets its y derivative to zero. For fixed Z and sufficiently small
D, `g+D LᵀHL>0`, so this **minimizes** the form. The resulting value is

    D NᵀHN − D² (NᵀHL)²/(g+D LᵀHL).

It must be nonnegative. Otherwise the symmetric reduced pencil has a
negative direction at unit speed and is positive definite at sufficiently
large speed by kinetic positivity. Continuity gives a real root above
one. The scalar-potential coefficient is independent of phase speed;
eliminating it introduces no pole. Mixing with material amplitudes
cannot remove a negative direction on their zero subspace. Thus
`NᵀHN ≥ 0`. The sign of the Gauss correction strengthens the test.

## Consequence

Apply the inequalities at every point of `Z+tN` for all real t. The
function along that line is convex and bounded above, hence constant:
any nonzero slope forces unbounded growth in one direction. Reversing
n gives the same electric and opposite magnetic variation. Sums and
differences of these directions span all purely electric and purely
magnetic vectors. Thus `∇f=0` everywhere. If `f(0)=0`, **the entire
interaction vanishes**.

In fact, full coverage along even one line forces constancy on that
line. On a bounded interval a positive slope gives a quantitative limit:
if `h(t)=f(Z+tN)` and `h′(0)>0`, the interval cannot include
`t=(1−h(0))/h′(0)` while satisfying both tests. Merely flattening the
response before that point would require negative curvature somewhere.

## Why distinguish field coverage from reachability?

On relaxed material the field equations are free Maxwell for every f
in this class. Arbitrary target values `E₀,B₀` at a point can be realized
on a smooth compact slice: independently take the curl of
`½ ρ(x)(v×x)` for `v=E₀,B₀` with a smooth cutoff ρ equal to one near
the origin. Each curl equals v there and has zero divergence. Backward
free evolution gives uniformly small incoming amplitudes at sufficiently
early times by the same spherical-mean estimate as the focusing example.
This construction need not have zero total momentum; a distant copy
with reversed magnetic sign cancels momentum if needed. It uses a
prepared independent field and says nothing about mechanical creation.

This is a dichotomy, not continuation through a singularity. Either
some such fields are outside the law's scope or the law must tolerate
them and nearby strain. Small initial pointwise amplitude alone cannot
justify that scope. A physically justified preparation bound, a field
sector already nonlinear at D=0, constrained polarizations or different
principal couplings would change the test. No conclusion here excludes
those alternatives or proves a characteristic exit for every small launch.
