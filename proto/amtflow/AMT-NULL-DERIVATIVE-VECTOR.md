# Which local effort vectors can couple to clock acceleration?

## Freeze AT219

Extend [AT218](AMT-NULL-DERIVATIVE-DUAL.md) to any
smooth Lorentz-covariant two-form coefficient contracted
linearly with K, built from effort, clock gradient,
metric and orientation. Include arbitrary mixed weak
loads. Test singular kinetic shells after eliminating
the longitudinal row, compatible data, oblique signal
support and integrability of any surviving Jacobian.
No assumed parity or dependence on one invariant only.
Analytic only.

## Result · in the affine K sector only a field redefinition survives

On a connected product neighborhood of weak constant
loads, causality and regular evolution of arbitrary
compatible plane data force the coupling to be
`h(Y)⟨P,K⟩` up to algebraic zeros. This includes
coefficients with magnetic dependence and orientation
tensors. It does not include terms quadratic in K
in the dual action or a general clock Hessian.

### 1. One vector captures the allowed coefficient

Use the [AT218 parent and dual variables](AMT-NULL-DERIVATIVE-DUAL.md#1-parent-law-and-physical-variables).
Let the added term be `⟨C(p,P),K⟩`, `p=dφ`. In
the instantaneous clock frame K is purely electric,
so only the electric slot of C matters. Denote that
slot by `V(s,D,H)` at `p=s dt`, in the pairing
convention giving `D·E−H·b`. V is a rotation-equivariant
function of the two effort vectors. No invariance under
reflections is needed. The magnetic slot in this frame
contracts to zero for every configuration, not just
in a series expansion.

Every constant p and sufficiently small constant P
is an exact background with ordinary constitutive F.
Fix such a background and unit direction n. In the
quadratic variation discard the contraction of the
constant tensor C₀ with the **full** K: this is a
boundary since `K=d(Y dφ)`. The remaining product
is `⟨δC,δK⟩`. In plane dependence t,x along n the
electric entry of δK is `2s² n U_tx`; the magnetic
entry is zero. The entire p variation of C, including
the axis change on a mixed background, contributes
constant multiples of `U_t U_tx` and `U_x U_tx`.
Both integrate to boundary terms, in x and t
respectively. Thus the new quadratic term is exactly

    U_tx (a·δD_T + b·δH),
    a=2s² Π_T V_Dᵀ n,         b=2s² V_Hᵀ n,

where subscripts on V denote Jacobians and Π_T
projects perpendicular to n. The longitudinal D
variation is zero by the constraint. No derivative
of an independently assumed frame was suppressed.

### 2. Any magnetic derivative creates a singular real shell

Use `δD_T=Q_x`, `δH_T=n×Q_t`, and write `z=δH_n`.
Set `w=(U,Q)` and `v=(U_t,Q_t,z)`. Before eliminating
z the ordinary dual quadratic form is

    ½ vᵀ M₀ v + vᵀ B₀ w_x − ½ w_xᵀ S₀ w_x.

Both M₀ and S₀ are positive for sufficiently weak
loads, by continuity from diagonal positive clock
and dual Maxwell coefficients at zero, uniformly
over directions. In particular the H_n square is
positive in the dual Lagrangian. It is an algebraic
row enforcing zero change of longitudinal magnetic
flux; it is not an extra propagating mode.

Write `v=(U_t,v_H)`, where `v_H=(Q_t,z)` is an
orthogonal parametrization of δH, and let b′ denote
b in that basis. Decompose M₀ into first entry m,
off-diagonal column q and remaining positive block R.
At real spatial frequency k, the velocity and algebraic
Hermitian form after adding `U_tx b′·v_H` has matrix

    [ m             qᵀ−i k b′ᵀ ]
    [ q+i k b′      R           ].

Indeed integration by parts moves the x derivative
with a minus sign on varying U_t. The a term involves
one displacement and one velocity, not two velocities.
The Schur complement of R is the real scalar

    m−qᵀ R⁻¹ q − k² b′ᵀ R⁻¹ b′.

If b is nonzero it has a simple positive zero k₀.
Eliminating z first divides the determinant by its
strictly positive constant diagonal entry. Thus
the **physical** three-velocity mass M(k) is singular
at the same k₀ with a one-dimensional nullspace.
This conclusion also covers b purely longitudinal.

To test compatibility take arbitrary smooth compact
initial displacement w and zero w_t. The eliminated
z is local in w_x at this instant, closure and effort
divergence constraints hold, and the reconstructed
field is compact relative to the background. In
particular δK uses only `U_tx`, which is zero here.
The reduced stiffness is `S=S₀+B_zᵀ B_z/(M₀)_zz>0`
where B_z is the z row of B₀. This sign follows by
substitution of the algebraic extremum. All terms
linear in velocity in the action contribute only
velocity terms to the constant-coefficient evolution.
Thus initial acceleration must obey

    M(k) ŵ_tt(0,k)=−k² S ŵ(0,k).

Choose one real coordinate direction whose S column
is not annihilated by the left null row at k₀; one
exists since S is invertible. Multiply it by a compact
bump of nonzero transform at k₀. The inverse has a
simple pole on this forcing. No square-integrable
acceleration exists, and a compactly supported
acceleration would have continuous Fourier transform
and fail the equation already at k₀. These are
physical rate and transverse effort accelerations,
not a potential gauge constant at k zero. This is
a failure on smooth constrained data, not just an
indefinite energy test.

Consequently `V_Hᵀ n=0` for every n, hence V is
independent of H throughout the weak product chart.

### 3. The remaining Jacobian is scalar and integrable

Now the only new term is `U_tx a·Q_x`. Elimination
of z leaves the ordinary positive M,S and bounded
mixed B. For `a≠0` this is exactly the [AT218 fast
pair](AMT-NULL-DERIVATIVE-DUAL.md#3-fast-pair-and-failure-of-a-finite-signal-cone)
with g replaced by a: its proof uses only positivity
of M,S and the indicated skew velocity coupling.
In particular the clock rate multiplier grows as
`exp(γ ρ² t+O_t(ρ))` on the complex π/4 ray for
positive γ, incompatible with any finite propagation
radius. Reconstructed initial data again use at most
spatial derivatives of prescribed velocities at this
order. This forces `Π_T V_Dᵀ n=0` for every n.

Every vector is then an eigenvector of the same
linear map at the given background. Testing basis
vectors and their pairwise sums yields `V_D=h Id`.
Off-diagonal derivatives vanish, so each component
depends only on its own D coordinate at fixed s.
The three equal diagonal derivatives must therefore
be independent of all D coordinates on a product box.
Overlapping boxes give one h on the connected chart.
Rotation invariance forbids a constant vector at
zero D,H. Hence `V=h(s²) D` and the entire scalar
coupling equals `h(Y)⟨P,K⟩` by covariance.

This is precisely the [AT215 differential shift](AMT-NULL-DERIVATIVE.md),
not an independent source of light. Any mismatch
already fails on an admissible rest-frame background;
carrying the apparatus under a joint boost cannot
repair it. The conclusion assumes smooth local
linearization at each weak mixed load, no ultraviolet
cutoff and no extra restrictions on compatible plane
data. It is not a no-go for the asymmetric tensor
itself. Analytic deduction after `e85ed60`.
