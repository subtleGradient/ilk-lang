# Can exact slip orthogonality coexist with comoving current onset?

## Freeze AT100

Drop the Taylor launch profile of [AT98](AMT-ROTATION-DEPOSIT.md).
For smooth timelike material motion and a purely comoving
source, impose `d·r=0` as an exact pointwise identity. Test
the two-form subsystem alone by a moving energy estimate
including acceleration, varying g and the normal constraint.
If the field vanishes, determine whether the remaining temporal
potential can hide a compact entropy deposit. Separate this
reading of transverse slip from vorticity orthogonality.
Analytic only.

## Result · comoving charge has no power to start the two-form

If the measured slip d is everywhere perpendicular to r in
the material tetrad, an initially zero K remains zero for any
smooth compact drive in [AT98](AMT-ROTATION-DEPOSIT.md).
This holds without a power series in launch time or small
relative velocities. A globally regular uniformly sublight
response from compact forcing cannot even keep a nonzero
temporal deposit under this constraint.

### 1. Isolate just the two-form energy

Along a smooth putative solution regard u and positive g as
given functions, **including** their actual dependence on the
other entries. Use the original two-form excitation in the
[AT65 conventions](AMT-ROTATION-RECOIL.md#1-covariant-completion-and-conjugate-variables):
the rest electric displacement is `d=E/g` and the magnetic
effort is `g b`. In a smooth orthonormal tetrad with time
leg u, denote directional derivatives by `D₀,D_i` and the
spatial curl formed with these legs by curlₑ. The spatial
projections of `div D+j+k h u=0` and `d_ext K=0` are

    D₀ d=−curlₑ(g b)−g r+O(C|K|),
    D₀ b= curlₑ(g d)      +O(C|K|).

Here C bounds the frame derivatives and the constitutive
coefficients on a compact time slab with regular fields.
The error denotes actual linear connection terms bounded
in norm as stated: differentiating tetrad components of a
two-form contributes a connection on each index, multiplying
components of that same two-form. The temporal component of
j contributes nothing to the spatial projection. No omission
of a nonzero lab spatial current is justified without this
projection. The normal equations remain the original Gauss
constraints; this estimate is necessary on their solutions.

Define the auxiliary positive density and rest spatial flux

    e=g(|d|²+|b|²)/2,     F=−g² d×b,      J=e u+Fⁱ e_i

where `e_i` are the spatial tetrad vectors. Dot with `g d`
and `g b`, respectively. The product rule for the curls
gives the divergence of `g² d×b`, including the spatial
derivatives of g. The time derivative of g and divergence
of the frame give bounded multiples of e. Thus

    |div J + g² d·r| ≤ C′ e.

This is not a new conserved energy for the coupled system.
It shows exactly which work can initiate K. With `d·r=0`,
`|F|≤g e≤e` implies `J⁰≥Γ(1−|v|) e` on the initial lab
foliation, Γ the material Lorentz factor. Over any finite
regular interval of a compact launch the rapidity and C′ are
bounded. The [AT98 support bound](AMT-ROTATION-DEPOSIT.md#2-why-the-new-current-does-not-widen-the-front)
permits integration without an exterior boundary term. Hence
`∂t ∫J⁰≤C″∫J⁰`, and the initial zero integral stays zero.
Exactly the same argument applies to any scalar multiple
of u in place of the deposit current with these field rows.

### 2. The remaining scalar and the role of time extent

With K zero its excitation vanishes. Both the spatial and
normal equations now matter: `r=0`, `w/g=−k h`. The potential
is `R=−w u♭`, and `d_ext R=0` by compatibility. For any
spatial rest vector X, evaluation on `(u,X)` gives

    X w=−w η(D_u u,X).

Thus zero propagates along every curve tangent to the rest
planes, even if those planes do not form a global foliation.
This is a constraint on a proposed zero-K history, not a
physical propagation law or a spatial projection step.

For a smooth future-global solution with `|v|≤v_*<1`
and support inside `|x|≤R₀+t`, start at any event and
take a straight spatial ray `x(s)=x₀+s n`, with n outward,
lifting it by `t′=v(t,x)·n`. The tangent is rest spatial.
Either it meets the initial slice or, since `t≤t₀+v_* s`,
it leaves the support at finite s. Linear uniqueness along
the traversed finite segment forces w zero at the start.
Hence h vanishes everywhere for k nonzero and so does Q.
Uniform sublight motion follows, for example, if the entire
history stays in the weak AT98 neighbourhood.

On a finite initial slab this ray might reach its future
boundary first. From homogeneous rest one still obtains a
nonempty initial interval with w zero: if `|v|≤C t` up to
time T, use length `L>R₀+T` and start at `t₀<T exp(−CL)`.
Gronwall keeps the ray in the slab until it leaves the support
or hits the initial slice. The all-time two-form conclusion
of §1 does not require a future buffer. Without spatial
localization the scalar need not be eliminated by this argument.

The [static record](AMT-ROTATION-SCREEN.md) has r zero and
nonzero K; it cannot be connected to zero K by these smooth
orthogonal histories. The result uses perpendicularity to
**rotational velocity**, not to the magnetic vector or to a
Clebsch gradient. It leaves open a source with a genuine
rest spatial current, a different induction effort or a
different identification of slip. The test uses tetrad
equations and a causal current, not a small-speed truncation.
Analytic deduction after `f70871d`.
