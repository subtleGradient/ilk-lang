# Does a positive temporal Hessian protect a nonlinear pair birth?

## Freeze AT114

Combine [AT113](AMT-WEDGE-MASS-BIRTH.md) with the general
principal action test of [AT111](AMT-WEDGE-PENCIL.md). Allow
unbounded temporal-to-spatial gradient ratio, anisotropic and
mixed material entries, bounded action Hessians positive on
the independent temporal block in the launch frame. Test
whether a nonreal root must occur along every smooth localized
start, including actual constraint elimination and observability.
Specify what is and is not excluded. Analytic only.

## Result · recoil cannot save this class of cold starts

Every nonzero smooth compact birth in the following class
either encounters a singular two-scalar kinetic block or
samples nonreal frozen phase speeds with arbitrarily large
imaginary parts. This is a necessary condition on a putative
history, not an existence claim for an ill-posed initial
value problem. It does not require an isotropic material,
vanishing mixed Hessians, small temporal gradients, or a
truncation at a prescribed power of field strength.

### 1. Scope of the positive block

Take [AT113's slab and potential hypotheses](AMT-WEDGE-MASS-BIRTH.md#1-a-weighted-extremum-on-a-potential-level).
Vary λ,β directly in a C² first-derivative action of
`F=dλ∧dβ`, `R=λ dβ` and regular material label gradients.
Lower-order scalar arguments are harmless. Use a fixed
inertial launch frame and denote the independent arguments
of the action Hessian in that frame by

    temporal: E_i=F_0i, w=R_0, label time derivatives;
    spatial:  B, r, spatial label gradients.

Require the full Hessian bounded and its restriction to the
indicated temporal entries **uniformly positive definite**
along the compact history. These conditions concern the
constitutive function before substituting the two scalar
gradients, not an assertion that the resulting scalar
kinetic form is nonsingular. For the Lorentz-completed
quadratic response with positive mass this condition holds,
and it persists near a strictly positive reference block.
It is an extra hypothesis for other actions.

Use compatible displacement amplitudes for material labels.
Additional parameters with advected principal rates can be
eliminated when the frequency is not material transport:
their principal variations vanish, as in [AT111](AMT-WEDGE-PENCIL.md).
Require the remaining principal matrix to be the rank-one
action Hessian on these amplitudes and the two potentials.
No additional independent Gauss constraint, multiplier or
higher derivative is being imposed. Physical label gradients
are automatically closed in this test. The scalar wedge and
its curl compatibility are identities of the variations.

### 2. Rescale the two possible large rates together

Use AT113 with K tending to infinity. At each selected event
`λ≠0`, `dβ=(p₀,P)≠0` and `dλ=L λ dt+c dβ` with `L>K`.
If P is zero, the λ time increment contributes neither to F
nor to R at principal order, so the kinetic block is singular
even with material mixing. Otherwise put

    p=P/|P|,   ρ=p₀/|P|,   S=√(L²+ρ²),
    l=L/S,    h=ρ/S,       l²+h²=1.

Choose a unit spatial n perpendicular to p. At phase
`k=n·dx−Sν dt`, set

    δλ−c δβ=a/(S |P|),     δβ=b/(S λ),
    δlabels=ξ/S.

These are nonsingular amplitude coordinates at each finite
event. There is no limit taken in the equations before
forming the principal symbol. As in AT111, the second
variation of F on parallel gradient increments vanishes,
and R is linear in the β gradient. The exact principal
temporal increments are therefore

    δE=−ν a p+(l b−h a)n,    δw=−ν b,    δlabels_t=−ν ξ.

The spatial increments are `a n×p/S`, `b n/S` and
`ξ⊗n/S`. All these statements use the lab time component
of R, not a moving material projection held fixed.

Take a convergent subsequence of p,n,l,h and the bounded
constitutive Hessians. Uniform positive definiteness passes
to the limiting temporal block. On bounded complex ν sets
the rescaled matrices converge coefficientwise to its pullback
by the three temporal increments alone. The spatial terms
vanish even when `|ρ|/L→∞`. No constitutive coefficient
is divided by the field amplitude in this limit.

### 3. Eliminate recoil before testing the roots

For `ν≠0` the limiting material block is `ν²` times the
positive material temporal block. Eliminate it. The reduced
metric G on `(δE,δw)` is its positive definite real Schur
complement, including **all** mixed temporal entries.
Write `p,n` also for their embeddings into the electric
subspace and W for the unit vector of the w coordinate.
The two columns left to Gram-test are

    −ν p−h n,          −ν W+l n.

Their exterior product is

    ν(ν A+D),      A=p∧W,     D=h n∧W−l p∧n.

The determinant is its squared norm in the induced metric
on two-vectors, extended **bilinearly**, not sesquilinearly,
to complex ν. Thus it equals

    ν² [G₂(A,A)ν²+2G₂(A,D)ν+G₂(D,D)].

A,D are real and independent since `p,n,W` are independent
and `h²+l²=1`. Strict Cauchy–Schwarz makes the quadratic
discriminant negative. This includes both endpoints `l=0`
and `h=0`; the former is precisely where a rescaling by L
alone could lose the conclusion.

Choose a disk about one simple nonreal root missing zero,
the real axis and the other root. For large subsequence
indices the material block remains invertible throughout
the disk, as do any eliminated advection rows for real
timelike material motion. Uniform convergence on its boundary
preserves a determinant zero inside by Rouché's theorem.
Thus `ω=Sν` has imaginary part unbounded in magnitude on
the subsequence. At each finite event the null vector has
nonzero scalar amplitudes because the material block is
invertible. The magnetic increment vanishes only if a is
zero; then the electric increment is `l b n` with `l>0`.
Hence a change of F is unavoidable, even if small in the
rescaled variables. This is not a pure chart instability.

### 4. What would change the conclusion

Boost the reference slab, covectors and Hessian arguments
together. The failure is of a necessary real-characteristic
test in the launch foliation, not a superluminal massive
phase-speed observation. It survives changes of ordinary
spatial stiffness with the boundedness and temporal positivity
above. The proof leaves open independent temporal fields,
different derivative variables, a different constrained
system, and histories with no single global β level. A
singular kinetic matrix is reported separately, not treated
as proof of imaginary roots or repaired by a cutoff. Nothing
here assumes the preprint actually varies a common spacetime
pair. Analytic deduction after `f4a18f1`.
