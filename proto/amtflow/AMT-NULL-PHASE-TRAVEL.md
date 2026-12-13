# Can a traveling clock phase amplify without sacrificing the energy floor?

## Freeze AT196

Within [AT193's positive range](AMT-NULL-PHASE.md) take
the exact affine χ background with both rate offset and
spatial tilt, φ and σ aligned. Test a traveling periodic
coefficient for a resonance of opposite frequency signs.
Require a genuine growing constrained mode including all
spatial sidebands, an error bound on growth at small a,
an admissible background, and an explanation of energy
exchange and signal speed. Separate phase motion from
material drift and from spontaneous preparation. Analytic only.

## Result · a moving phase restores exponential growth at arbitrarily small a

There is a linear instability even in the independently
checked [positive-work range](AMT-NULL-PHASE-REVIEW.md).
The moving phase supplies a frequency as well as a
wavevector. The resonance below joins a positive light
frequency to a negative acoustic frequency. It is absent
from the [static tilt test](AMT-NULL-PHASE-BAND.md).

### 1. Exact background and reciprocal subsystem

Fix a positive inverse length p and nonzero κ. Set

    l=1/5,    h=√((1+l²)/3),    v=l+h,
    g=a p/κ,    φ=σ=t,    χ=t+g(x−vt),    E=b=0.

For `0<a≤1/4` sufficiently small that `|g|≤1/32`,
the tilted clock has `Y_χ=(1−gv)²−g²` between 0.9
and 1.1 and speed `|g/(1−gv)|<1/4`. Its material
velocity is `−g x̂/(1−gv)`, **not** the phase velocity
`v≈0.789`. The latter exceeds the aligned sound speed
but is below light. Constant gradients and repeated
aligned factors solve the exact equations at zero field.

The linearized sources in [AT188](AMT-NULL-TILT.md#1-linearize-a-genuine-background)
now have coefficient `m=ap cos(p(x−vt))`: the extra
temporal part of dχ wedges with dt and drops out.
Variation of the phase multiplier multiplies a zero
background source. No longitudinal charge is generated.
With `ξ=px, τ=pt` and transverse factor `exp(i lp z)`,
write `b_x=i lp A, b_z=−p A_ξ, E_y=−p A_τ` and
`Z=√(3/2) δ(σ−φ)`. This solves both linear Gauss
constraints and induction. The two remaining equations are

    (∂τ²−∂ξ²+l²) A = i a d cos(ξ−vτ) Z,
    (∂τ²−∂ξ²/3+l²/3) Z = −i a d cos(ξ−vτ) A,
    d=√(2/3) l.

These signs follow from the transverse Ampère source
`−i lp m δ(σ−φ)` and the differential clock source
`−2m b_x`. The common and χ variations can be set to
zero. Physical real solutions use conjugate transverse
partners.

### 2. The full periodic operator

Seek `(A,Z)=exp(−i w τ) Σ_j (A_j,Z_j) exp(i j(ξ−vτ))`
over all integers. The diagonal entries on moving the
right sides to the left are

    P_j=j²+l²−(w+jv)²,     Q_j=(j²+l²)/3−(w+jv)².

Each A row has `−i a d/2` at both neighboring Z
columns, and each Z row the conjugate at neighboring
A columns. At `w=l` the only zeros are `P₀,Q_−1`.
Indeed the other P root in j is `2lv/(1−v²)` strictly
between zero and one, and the other Q root is
`(2l²/3)/(v²−1/3)` also strictly between zero and one.
The two resonant laboratory frequencies are l and
`l−v=−h`.

On their orthogonal complement the diagonal inverse
maps ℓ² to weighted ℓ² with two derivatives uniformly
for complex w near l: the large-j leading coefficients
are `1−v²` and `1/3−v²`, both nonzero, and the finite
remaining entries have a gap. The nearest-neighbor
perturbation has ℓ² norm at most `a d`. A Neumann
inverse therefore exists analytically for small a.
Eliminating the complement changes the two-row matrix
by at most `2 a² d² M`, where M bounds the unperturbed
complement inverse in ℓ² and `a d M≤1/2`. Recovered
coefficients are smooth by iterating the two-derivative
gain. This is not a two-frequency truncation.

Set `w=l+a z`. Dividing the reduced matrix by a
gives an analytic continuation at zero with value

    [ −2l z      −i d/2 ]
    [  i d/2       2h z ].

The determinant has simple zeros `z=±i d/(4√(l h))`.
By the analytic implicit function theorem the growing
root has physical rate

    Im(p w)=p a d/(4√(l h)) + O(p a²).

Explicitly on a sufficiently small fixed closed
interval about zero the error is bounded by
`p a² sup |z′(a)|` on this analytic branch, finite
independently of p and κ. Both resonant components
are nonzero. The simple root persists under small
real detunings of l and longitudinal Bloch parameter
(replace spatial j by `j+θ` in the Laplacians).
The open neighborhood need not stay fixed as a shrinks.
At a zero the uncoupled spectrum has no growth.

### 3. Energy source and scope

For real perturbations the quadratic energy in
[AT193 §4](AMT-NULL-PHASE.md#4-what-fails-on-uniform-tilt)
remains positive but its derivative is now

    −∫ ∂t[f(g(x−vt))] b·∇δ(σ−φ) dx.

This follows by the same reciprocal cancellation at
each instant, leaving the explicit time derivative.
Use periodic cells for the mode above. Positive total
relative work of the **full** nonlinear theory does
not conserve this perturbation norm about a moving
reservoir. A second-order background response enters
the total balance. The principal cone is still that
of [AT181](AMT-NULL-PUMP.md#3-all-principal-modes);
neither frequency mixing nor growth communicates
outside it. All rates refer to the aligned bath under
joint transformation of apparatus and state.

This is a prepared affine background and a linear mode,
not a proof of mechanical access, nonlinear departure,
saturation or binding. Taking a small here changes
both the law and the prepared tilt at fixed p. The
frequency scale is not universal. Analytic deduction
after `4fa2ec2`.
