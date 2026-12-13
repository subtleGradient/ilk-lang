# Does reducing the entropy current lose a causal mode?

## Freeze AT37

Derive the complete frozen symbol of [AT36](AMT-ENTROPY-CURRENT.md)
in the reduced variables on anisotropic rest backgrounds. Check
the acoustic form independently against [SC-1](SC1-CONE.md).
Test zero modes, uniform diagonalizability, direction-independent
symmetrization and finite support for constant coefficients, not
merely real frequencies. Distinguish a uniform tangent from a
nonlinear solution with evolving shape. Analytic only.

## Result · all nine modes pass the frozen test

The reduced system has six sublight acoustic modes and three
stationary modes on the tested open domain. There is a positive
direction-dependent energy even at multiple speeds. No single
positive matrix symmetrizes the first-order system there at an
anisotropic shape. A different, differentiated energy gives a
direct finite-support proof.

### 1. Full rest symbol

Use the [AT36 current](AMT-ENTROPY-CURRENT.md) at any instantaneous
material rest event, with entropy density n positive, shape B positive
of determinant one, `T=tr B`, `α=1/137`, and either mass. Write
`X=(δ log n,δB)` with `tr(B⁻¹δB)=0` and velocity variation v.
Freeze coefficients in the η tetrad. The six strain variables and
three velocities have principal equations

    X_t=K(L)=(−d, L B+B Lᵀ−2d B/3),    L=∇v,  d=tr L,
    M v_t=−div R(X),     R(X)=δS,
    M/n²=(m/n+1−3α+4αT/3)I−α B.

Here M follows by differentiating momentum density at rest,
including the anisotropic stress. The spatial derivative of the
rest stress has no term linear in v at fixed n and rest shape:
an infinitesimal boost changes the mixed fluxes first. The projected
time derivative of B has the same spatial variation as its rest
components. Heating and relaxation are lower order. This is a
frozen system; a homogeneous B need not be stationary.

From `S/n²=[(1−3α)/2+5αT/6]I−αB`, set `c₀=1−3α+20αT/9`.
The differentiated stress response is

    C(L)=−R(K(L)),
    C(L)/n²=[c₀ d−(5α/3) B:L]I−(8α/3)d B+α(L B+B Lᵀ).

For unit propagation normal l the acoustic operator is
`Q_l a=C(a⊗l)l`. The last `B Lᵀ` supplies `+α d B l`,
so the two mixed dyads have equal coefficients. In particular

    a·Q_l a/n²=c₀(a·l)²−(10α/3)(a·l)(a·B l)+α|a|²(l·B l).

This recovers [the SC-1 form](SC1-CONE.md) with density n and
zero independent heat term. It did not require a compatibility
constraint on shape gradients. Use the sufficient domain

    5αT/9 < 1−3α,     m/n > 56αT/9.

There `0<Q_l<M` for every l by the linked square and trace
bounds. In particular `1/2<n<2`, `T<5` works. These are tests,
not rules for changing any state on exit.

### 2. The stationary modes are semisimple

Write `K_l a=K(a⊗l)`, `R_l X=R(X)l`. Since `R_l K_l=−Q_l`,
every X decomposes uniquely as

    X=K_l y+Z,    y=−Q_l⁻¹ R_l X,    R_l Z=0.

The kernel has dimension three. In this direction the principal
equations reduce to `y_t=∂l v`, `M v_t=Q_l ∂l y`, `Z_t=0`.
Thus `v·M v+y·Q_l y+|Z|²` is a symmetrizer in these coordinates.
The change and its inverse are smooth and uniformly bounded on
compact state subsets times the unit sphere. This proves uniform
strong hyperbolicity in the rest tetrad, without an eigenvector
choice at a polarization crossing. The nonzero speeds are the
signed square roots of the generalized eigenvalues of `(Q_l,M)`.

### 3. Why a common first-order energy fails

Suppose a positive matrix symmetrizes all directions at fixed state.
Conjugating by the sign reversal of v preserves this property since
it negates every off-diagonal principal matrix. Average the two to
obtain positive diagonal blocks G on X and A on v. Symmetry then
requires for every matrix L and every X

    ⟨K(L),G X⟩=−L:(D R(X)),      D=A M⁻¹.

Indeed this is the cross-block condition first on rank-one L and
then by linearity. R ranges over all symmetric matrices: if its
variation vanishes, writing `h=δ log n` gives
`δB+2hB=tI` for some t. Taking the trace and substituting into
the isotropic coefficient yields `(1−3α)h+3αt/2=0`, while the
tangent condition gives `t tr B⁻¹=6h`. Both vanish, so R is
invertible on its six-dimensional domain.

For any skew Ω, `L=Ω B⁻¹` has `K(L)=0`. Hence `D S B⁻¹`
is symmetric for every symmetric S. Equivalently `B D S` is
symmetric for every S, forcing BD to be scalar (take S identity,
then commute with all rank-one projectors). Consequently D is a
nonzero multiple of `B⁻¹`. Taking `X=K(L′)` requires the pairing
`L:B⁻¹ C(L′)` symmetric in L and L′. In a principal basis with
eigenvalues β_i, use the two diagonal unit projectors i and j.
For `i≠j` the corresponding coefficient divided by n² is

    (c₀−5α β_j/3)/β_i−8α/3.

Equality on exchange requires
`(β_j−β_i)[c₀−5α(β_i+β_j)/3]=0`. The bracket is strictly
positive since `β_i+β_j≤T` and `1−3α>0`. Thus B must be I.
At I the ordinary compression, shear and kinetic energy works.
This obstruction applies to the unrevised nine-variable principal
system, not to enlargements or direction-dependent energies.

### 4. Finite support without a common first-order symmetrizer

For the constant principal system differentiate momentum in time.
Then `M v_tt=div C(∇v)`. Replace C in this **second-order**
equation by the self-adjoint operator E with quadratic form

    L:E(L)/n²=c₀ d²−(10α/3)d(B:L)+α tr(L B Lᵀ).

They agree after divergence because their rank-one acoustic
matrices agree for every normal, so the constant second derivative
operators coincide. The form is positive on all matrices by
`|B:L|≤√(T tr(L B Lᵀ))` and `c₀−25αT/9>0`. It need not
equal the original stress work on arbitrary L.

Use density `W=(v_t·M v_t+∇v:E(∇v))/2`. Its outward work
flux on normal l is `v_t·E(∇v)l`; Cauchy–Schwarz in E bounds
its magnitude by

    √[(v_t·Q_l v_t)(∇v:E(∇v))] ≤ c_max W,

where `c_max<1` is the largest acoustic speed over the sphere.
Zero initial data on a ball give zero initial v_t in the interior
by momentum. Integration on the shrinking ball gives zero v_t
and gradient there, hence zero v and then zero X by its local
equation. This controls even the stationary sector. A constant
lower-order matrix also preserves this support: the principal
propagator is uniformly bounded on spatial Sobolev spaces by §2,
so the Duhamel series converges on finite intervals and each
term obeys the same cone by addition of travel distances.

A joint boost transforms this support region with the material
axis and initial data, keeping it inside the η cone. No result
here assumes that the frozen reduction alone establishes nonlinear
continuation, preservation of the domain, or equality to the PP
optical cone. Analytic deduction after `d47c34a`.
