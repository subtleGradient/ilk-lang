# Can a different cold optical cone restore one-clock emission?

## Freeze AT227

Remove the Maxwell normalization of [AT226](AMT-NULL-HESSIAN-RELEASE.md).
Include the full isotropic rest-frame electric, magnetic
and parity-odd Hessian with positive canonical field work.
Determine which null cone enters the jet proof, whether
variation of that cone with p affects the normalization,
and what happens at the degenerate boundary. Include
actual cold characteristic speeds and flat-launch Gauss.
Analytic only.

## Result · changing the isotropic optical speed does not restore emission

The [AT226 flat-release obstruction](AMT-NULL-HESSIAN-RELEASE.md)
extends to every strictly positive ordinary field work
at zero load in this one-clock class, including a
parity-odd pairing. The null limit in the proof is
that of the **field Hessian**, not necessarily the
background spacetime. No assumption of equality
between acoustic and optical speeds enters.

### 1. Classify the cold field Hessian

At fixed timelike p, S zero and F zero the only
distinguished direction is the clock axis. Under
proper rotations E,b are two copies of the vector
representation. Hence the entire quadratic field
density in that frame is

    (ε |E|²−ν |b|²)/2 + θ E·b,

where the three coefficients may be smooth functions
of Y. With `D=ε E+θ b` the quadratic canonical work is

    |D−θ b|²/(2ε) + ν |b|²/2.

Strict positivity and regular electric inversion mean
`ε,ν>0`. At constant p the θ pairing drops out by
closure: `D_t=−curl(ν b−θ E)` and `b_t=curl E`
give `ε E_t=−ν curl b` and the two physical
polarizations have speed `c_o=√(ν/ε)`. This is the
gauge block after the linear derivative shift below;
there is no remaining mixed linearization about the
homogeneous zero-field state. A required unit outer
cone would separately demand `ν≤ε`. No nonlinear
causal sufficiency follows from this calculation.

### 2. Normalize the source covariantly, not the physical clock

At each p the mixed F,S density has electric-frame
form `α(Y) E·E_K + β(Y) b·E_K` since K is purely
electric in this tetrad. With `h=α/ε`, substituting
`F=F̃−h K` removes the first pairing and leaves
`(β−θ h) b̃·E_K`. The latter is a multiple of
`F̃∧K` with coefficient depending only on Y, hence
exact. This is a covariant identity checked in the
clock frame at **each** p. The shift remains the
exterior derivative of a one-form as in AT226.
In particular θ need not be constant in space or
deleted from the actual nonlinear equations.

### 3. A fixed linear change of jet basis for the null argument

For the proof at one fixed p only, write `t′=c_o t`,
leave space unchanged, and transform covectors, Hessian,
two-forms and volume by this constant basis change.
Then `E=c_o E′`, `b=b′`, and the quadratic action
density in primed coordinates becomes

    √(εν) (|E′|²−|b′|²)/2 + θ E′·b′.

Dividing the whole density by the positive constant
`√(εν)` at this fixed p normalizes the Maxwell part.
The remaining axion Hessian is zero on two electric
variations in **any** cut because those two-forms
share the cut covector. The physical metric need not
be Minkowski in primed coordinates. Only the constitutive
quadratic form and the fixed-p rotation group are used
in the null and polynomial tests.

In detail, for any covector n near the clock normal
the velocity Hessian is the restriction of the
second variation at fixed p to the directions

    (δS,δF)=(r n⊗n, n∧v).

Rescaling n or changing the basis of v modulo n
acts by congruence, preserving Schur degeneracy.
The physical cuts therefore supply this identity
on an open cone also in primed coordinates. The
three-dimensional electric subspace can be evaluated
in an optical orthonormal frame there, regardless of
its physical normalization. The polynomial continuation
of [AT224](AMT-NULL-HESSIAN-QUADRATIC.md) now reaches
`−n₀²/c_o²+|n_sp|²=0` in the original covector slots.
This continuation is algebraic; it does not require
that every optical-null normal be an admissible cut.
The rest rotation decomposition and rank-one exchange
are unchanged in the primed basis. The differentiated
load identity and finite system of [AT225](AMT-NULL-HESSIAN-SMOOTH.md)
use only derivatives in S,F at fixed p, so there are
no derivatives of this change of basis. This is not
a spacetime change `t′=c_o(Y(x)) t` on a nonuniform
solution. It follows that the transformed F-linear
coefficient vanishes on the same kind of open weak
neighborhood as before.

### 4. Initial Gauss and the two boundaries

On a constant clock slice with compact rate deviation
and original F zero, `b̃=0` and `Ẽ=∇U(s)` as in
[AT226 §2](AMT-NULL-HESSIAN-RELEASE.md#2-the-original-initial-condition-is-not-interchangeable-with-zero-f).
The displacement vanishes at transformed field zero.
On a small closed chart the electric Hessian is at
least `ε_rest Id/2`; Gauss therefore forces Ẽ zero.
For the transformed propagation argument the cold
Hamiltonian Hessian has positive eigenvalue bounds
`m,M` from §1, so on a smaller chart use
`m Id/2≤R≤2M Id` in [AT226 §3](AMT-NULL-HESSIAN-RELEASE.md#3-homogeneous-propagation-along-the-actual-history).
The flux-to-work bound becomes `2M` and the local
growth bound `2 sup ‖R_t‖/m`. This gives exactly
zero transformed field on a smooth slab without
freezing any variable coefficient in the dynamics.

At ε zero the electric inverse fails already at rest.
At ν zero with ε positive there is no magnetic
stiffness: in the normalized homogeneous gauge block
`E_t=0, b_t=curl E`, so a transverse Fourier rate
of size one produces magnetic amplitude `|k|t`.
There is no bounded same-order field propagator at
fixed positive time. The null argument above is not
applied at either endpoint. Negative ν at positive
ε would give growth `|k|√(−ν/ε)` and indefinite work.
These are failures of the stated regular field gate,
not alternate admitted emitters. The result concerns
positive one-clock optics and leaves additional state
or a different derivative order separate. Analytic
deduction after `bc29f68`.
