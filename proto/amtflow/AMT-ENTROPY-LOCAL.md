# Can an auxiliary label coframe give a local evolution theorem?

## Freeze AT39

Extend [AT38](AMT-ENTROPY-DEPENDENCE.md) to local existence for
the entropy comparison on its open domain. Add three transported
spacetime one-forms annihilating u; test whether their exterior
derivatives supply exactly the missing symmetrizing terms. Require
an explicit off-constraint system, propagated constraints, admissible
initialization for arbitrary physical data, positive symbol on
inertial time slices and independence of label choices. No new
physical fields or numerical runs.

## Result · local smooth evolution, conditional on the proposed mechanical law

For [AT36](AMT-ENTROPY-CURRENT.md) arbitrary regular initial velocity,
entropy density and elastic shape in the [AT37 open domain](AMT-ENTROPY-SYMBOL.md)
have a unique short-time solution. This includes small smooth compact
disturbances of the resting comparison. The proof adds label gradients
to the equations, not to the physical state that must be specified.
The extension admits a symmetric energy even where the original
nine equations do not.

### 1. Off-constraint extension

Take three independent one-forms `Ψ^A` with `Ψ^A(u)=0`. Use nine
independent components, e.g. spatial pullbacks on the chosen initial
inertial foliation; `Ψ^A_0=−Ψ^A_i u^i/u^0` in those coordinates.
In the following formulas i,j,k,l are instead orthonormal material
rest indices. Let `P^A_j=Ψ^A(E_j)` and F its inverse in that
tetrad. E_j are the spatial legs. Use the spatial maps C and E
from [AT37 §§1,4](AMT-ENTROPY-SYMBOL.md), with the same factors of
n² included in both. Put `N=E−C`; its components `N_ijkl` are
antisymmetric in j,l, with contraction `N_ijkl L_kl` in row i,
column j, because the acoustic operators coincide.

Keep the entropy and shape equations unchanged. Use

    i_u dΨ^A=0,
    (H div T)_i=(H f)_i−(1/2) N_ijkl F^k_A (dΨ^A)(E_j,E_l).

The first equation has three independent components per form; `i_u`
is insertion in the first slot. The second equation is the spatial
momentum equation. The extra force is purely a constraint term:
physical solutions require `dΨ^A=0`. No derivative of F or N is
included in it. The definition is spatially tensorial and smooth
without choosing principal axes. The baseline is flat η and f
is zero or a smooth prescribed algebraic force orthogonal to u.

### 2. A positive principal system on all 18 variables

At a given state use the instantaneous inertial rest tetrad held
**fixed** in taking principal variations. Write v,X as in AT37,
and define the nine additional variation coordinates

    L_ij=−F^i_A δΨ^A(E_j).

The temporal variation of Ψ is `δΨ^A(u)=−P^A_i v_i` by the
algebraic constraint. This gives a smooth invertible tangent change:
v fixes the temporal part and L the spatial part. In particular
one must not differentiate the moving tetrad as part of δΨ.
For the symbol, write D and ∂j for differentiation along the
frozen temporal and spatial legs. The form equation gives

    D δΨ^A(E_j)=−P^A_i ∂j v_i,      D L=∇v.

The added force is `+N_ijkl ∂j L_kl` in the principal variation.
This checks both the sign and the factor one half. Hence in these
coordinates the entire principal system reads

    D X=K(∇v),    D L=∇v,
    M D v=−div R(X)+div N(L).

Set `Y=X−K(L)`, `Z=L−E⁻¹ R(Y)`. Since `−R K=C`, it becomes

    D Y=0,       D Z=∇v,       M D v=div E(Z).

This is an invertible change of **principal amplitudes**, not a
claim of integrated coordinates Z,Y. Weight the three rows by
the Euclidean tangent metric on Y, E on Z, and identity on the
momentum row. All spatial matrices are symmetric by the transpose
pair of gradient and divergence symbols, and the temporal matrix
gives the positive form

    2W=|Y|²+Z:E Z+v·M v.

In fixed state coordinates the same conclusion follows by
congruence: if the row operations and amplitude change yield
`B^μ=L₀ A^μ P₀⁻¹` symmetric, left multiply the original equations
by `P₀ᵀ L₀`. The multiplier depends smoothly on the state; no
integrability of the amplitude change is required. The basis for
shape variations may use the matrix log as in [AT38](AMT-ENTROPY-DEPENDENCE.md).

For any rest direction l the absolute normal work flux is
`|v·E(Z)l|≤c_* W`, `c_*<1` locally uniformly, by AT37's
rank-one estimate. Thus any time covector positive on future
timelike vectors and timelike in η gives a positive time matrix:
its rest components give lower bound `(t₀−c_*|t_sp|)W` for the
half quadratic form. The proof covers tilted inertial slices
and drifting states, not merely a material rest foliation. The
estimate bounds support by η; it is not a comparison to `cq`.

### 3. Existence, constraints and uniqueness

For definiteness take whole-space data differing from a constant
relaxed rest state by `H^s` functions, integer `s≥3`, with range
in a compact subset of the open domain, and no force (or smooth
compact forcing preserving the stated orthogonality). Use ordinary
inertial coordinates on the initial plane and prescribe the
pullbacks `Ψ^A_i=δ^A_i`. They are closed on that plane; their
extension annihilating u has full rank on the rest space because
u is transverse. No constraint on the initial physical shape or
entropy density has been imposed by this choice.

The classical local Cauchy theorem for quasilinear symmetric
hyperbolic systems (Sobolev order `s>3/2+1`, smooth coefficients,
uniformly positive time matrix on the initial range) now gives
a solution continuous into `H^s` relative to rest and once
continuously differentiable into `H^(s−1)` on a short interval.
Here the constant reference coframe is included in the reference
state, invertibility is open, and the positivity bound is uniform
on compact ranges. Smooth data retain smoothness. No estimate of
the maximal lifespan is needed.

Initially the pullback of `dΨ^A` vanishes and its contraction
with u vanishes by evolution, hence the whole two-form is zero.
Cartan's identity gives `Lie_u Ψ^A=0` from both contractions
`i_u dΨ^A=0`, `i_u Ψ^A=0`, and thus `Lie_u dΨ^A=0`. Equivalently
pull back by the local material flow. The exterior derivatives
remain zero and the added force vanishes identically. Conversely
any smooth original solution lifts by transporting those same
initial one-forms. This proves uniqueness by the extended system
or by AT38. Any other admissible initial closed coframe gives
the same physical solution on common existence intervals.

The forms do not represent the natural metric: no flatness of
the [possibly curved memory](AMT-MEMORY-CURVATURE-REVIEW.md) is
required. They can be regenerated from a transport history and a
coordinate convention. The theorem gives a local mechanical
initial-value problem, not recovery of its physical data from
one PP slice. It does not supply a skew coupling, a pressure
identification with q, a forward invariant domain, shock evolution
or evidence of persistent localized matter. Analytic deduction
after `b3fbef4`.
