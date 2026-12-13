# Are there stable localized cycles below the binding edge?

## Freeze CS4

Use the [reviewed threshold barrier](AST-CUBIC-SPECIES-REVIEW.md)
in the same bounded C3 law on the isolated scalar branch. Minimize
at charges just **below** b on the high-gradient side. Predict a
compact set modulo translations of genuine localized local minima
above the free energy, with orbital stability in full energy space.
Test residual radiation, nonradial escape, critical concentration,
rates off the charge surface and whether the result changes the
meaning of a mass threshold. No global minimality or discovery claim.

## Result · yes on an open interval below b

The threshold for beating the free energy is **not** the lowest
charge admitting an orbitally stable localized set. In this proposed
law there is a nonempty interval immediately below b where free
spreading is energetically cheaper but a local minimizing set is
still stable. No spectral nondegeneracy or radial perturbation
restriction is needed.

### 1. Separate the two infima

Keep the notation `N,A,E,Q,J_q,μ` of [CS1](AST-CUBIC-SPECIES.md)
and fix `B>Mb`. Use exactly the [review's barrier](AST-CUBIC-SPECIES-REVIEW.md#1-a-barrier-and-the-complete-threshold-alternative)
`a=μ²/(2B g² S⁶)` and threshold set G. For `0<q<b` put

    K(q)=inf {J_q(u): u∈H¹(R³;C), A(u)≥a}.

The gradient restriction is only for finding a basin; it is not
imposed on evolution. Since the unconstrained infimum is Mq and
every member of G has `A>4a`, projecting one threshold member's
rate to q yields

    Mq ≤ K(q) ≤ Mb+(q²−b²)/(2N(F)),       K(q)→Mb as q↑b.

Consequently for any small fixed ρ, all sufficiently near minimizers
for q sufficiently close to b lie within ρ in H¹ of a threshold
profile, allowing translations. Otherwise a sequence `q_j↑b` with
`J_{q_j}−K(q_j)→0`, projected to rates `iq_j u_j/N_j`, contradicts
the threshold alternative because `A_j≥a`. In particular the same
ρ works for the tail of every minimizing sequence at each such
**fixed** q. This tube alone does not imply compactness at fixed q.

### 2. Pay for all missing mass

Take a minimizing sequence at fixed q in that interval. Translate
it together with its nearby threshold profiles so the latter converge
in H¹ to F by compactness modulo translations. Pass to a weak H¹ and
a.e. limit U and `N_j→n`. Then `‖U−F‖_{H¹}≤ρ` and for `r_j=u_j−U`,
`limsup ‖r_j‖_{H¹}≤2ρ`. Choose ρ uniformly small. This ensures

    A(U)>a,    N(U)>0,    q²/(N(U)n) ≤ (M−η)²

for some η positive: `n≥N(U)` and `max_G b/N(F)<M` by the
[proper-frequency gap](AST-CUBIC-SPECIES-REVIEW.md#3-corners-and-proper-frequency).
In particular U is admissible at the **full** q, not just the
fraction of charge carried by its weak limit.

The quadratic splittings and Brezis–Lieb for powers four and six give

    J_q(u_j)−J_q(U)
      = A(r_j)/2 + (M²−q²/(N(U)n)) N(r_j)/2
        −g‖r_j‖₄⁴/4 + λ‖r_j‖₆⁶/6 + o(1).

The negative term costs at most `Cρ² A(r_j)` by
`‖r‖₄⁴≤S³ √N A^(3/2)`. Thus both the gradient and mass remainder
cost strictly positive multiples of their squared norms, whereas
the left side has nonpositive limit. This rules out diffuse loss,
a second small lump and a critical bubble at once. Convergence is
strong, and K is attained, compactly modulo translations. This
argument uses the **uniform frequency gap**, not a false strict
splitting inequality for the unconstrained free line below b.

### 3. The local minimum is an actual wave

Every minimizer is interior to `A>a` by the tube estimate, so the
ordinary Euler equation holds with `ω=q/N`. Also `K(q)>Mq`, since
equality would attain the global infimum below onset. One may choose
a positive radial profile. Indeed taking modulus and decreasing
rearrangement lowers A and preserves N and the powers. If this
could push a minimizing profile below a for q arbitrarily near b,
the rearranged sequence would still approach energy Mb at charge b.
The threshold alternative would force gradient norm tending to zero
(`A≤a` excludes G), hence fourth power tending to zero, contradicting
preservation of the original fourth power bounded away from zero by
proximity to G. Shrink the interval once. Therefore rearrangement
also minimizes, and the modulus of every minimizer does too.
Elliptic regularity, positivity and equality in the phase gradient
bound give constant phase and the [usual decaying profile](AST-CHARGE.md#existence-without-assuming-a-numerical-profile).
The exact motion is `exp(iωt)U` in the full relaxed resting bath;
material stresses remain those of rest. Its invariant mass is K(q).

There is an interval of such masses **below** Mb: the upper trial
in §1 is strictly less than Mb for q below b. K is continuous and
strictly increasing locally by comparing the same admissible profiles
at two charges using `(q₂²−q₁²)/(2N)` and the uniform upper and lower
bounds on minimizing N. The free mass cost Mq at that charge is
still lower. No specific lower endpoint of the stable interval has
been determined.

### 4. Stability without constraining perturbations

Fix q in the interval, close enough that `K(q)<B` and
`K(q)−Mq<a/4`. Let G_q be all these minimizing pairs with projected
rates. For any sequence of scalar initial data tending to G_q in
`H¹×L²`, energies tend to K(q) and charges to q. The isolated scalar
flow preserves both. Initially `A>a`, and reaching `A=a` would
require `E−MQ≥a/4`, impossible. At any putative escape times,
`N` stays bounded above by coercivity and below by `Q²/‖u_t‖₂²`.
The [orthogonal projection identity](AST-CHARGE-REVIEW.md#L69)
therefore gives

    E=J_q(u)+‖u_t−iQ u/N‖₂²/2+o(1),       J_q(u)≥K(q).

The residual must vanish and §2 gives strong compactness up to
translation. This excludes escape. The [uniform local critical
restart](AST-CHARGE-REVIEW.md#L137) in a small tube around the
compact set modulo translations gives global scalar continuation.
Neither the charge nor the energy of a perturbation has to equal
that of the reference. This is orbital stability of a **set**,
not relaxation to one selected profile.

The proof uses exact isolation of the scalar branch. A compression
can change Q, and the barrier is an inequality on instantaneous
scalar observables, not a conserved material constraint. Thus the
strict free-radiation test is sufficient for some comparisons but
cannot be used to discard all potentially persistent preparations
above that line. Analytic result after `ff7d68b`.
