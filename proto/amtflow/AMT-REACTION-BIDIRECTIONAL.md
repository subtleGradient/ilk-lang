# Can conversion between opposite waves repair the work sign?

## Freeze AT168

Retain [AT167](AMT-REACTION-GRADIENT-SPEED.md) gradient
feedback but permit both directions and transverse
polarizations to mix. Use a real isotropic transverse
primitive pair through the cold Maxwell limit. Test work
at release without assuming an invariant scalar family.
Check repeated eigenvalues, gyroscopic mixing, hypotheses
on the symmetrizer and quadratic work, and whether a
separate compressive mode changes the obstruction.
Analytic only.

## Result · outgoing data suffice even when the outgoing family is not invariant

For a transverse pair with the cold quadratic work of
[AT163](AMT-REACTION-DOUBLET.md), neither conversion to the
opposite direction nor rotation into the other polarization
repairs [AT167](AMT-REACTION-GRADIENT-SPEED.md). The test
uses the equations at release only. It needs no assumption
about a simple-wave solution after release.

### 1. Which two-way laws are tested

In a fixed inertial bath take planar transverse r,d,
with x along unit n, `J v=n×v`. At cold rest the pair
obeys `r_t=−J d_x`, `d_t=J r_x`. Write

    u=(r+Jd)/2,      v=(r−Jd)/2,      U=(u,v),
    U_t=F(U,U_x),    F₁=(−u_x,v_x).

Allow any smooth local nonlinear F equivariant under
rotations about n. Rotation by π reverses all arguments
and the output, hence F is odd. There are no quadratic
interactions, even if reflection symmetry is dropped.
Allow arbitrary small smooth planar data with the
[AT166 local-current scope](AMT-REACTION-STEEPENING.md#3-a-second-independent-zero-crossing-test).
Keep the exact induction `e_perp=r_t`, `b=J r_x` on
localized profiles and require

    |characteristic speed| ≤ q ≤ 1−(|r|²+|r_t|²)/a.

This is a rest-bath prescription, with `a=α³`. As before
the joint transformation carries this apparatus, rather
than treating a material boost as a second slowing factor.

Require a positive symmetrizer H for `P=−F_(U_x)` continuous
at zero with rotationally invariant cold value. In fact
one can average any such continuous symmetrizer over
rotations by conjugating its value at the rotated state
back to the original state. The cold matrix commutes
with `diag(I,−I)` and is scalar on each transverse block.
This concerns the principal system, not an identification
of H with the physical work.

Require conserved smooth local work stationary at cold
rest, whose outgoing quadratic part is

    ½ ∫ (μ|u|²+ν|u_x|²) dx,        μ,ν>0.

The primitive and derivative Maxwell energies give this
form since the squared sums for `(r,d)` and `(e_L,b_L)`
are respectively `2(|u|²+|v|²)` and
`2(|u_x|²+|v_x|²)` at linear order. Higher nonlinear
work terms can involve arbitrary finite jets. A chiral
quadratic term such as `u·J u_x` is **not** included;
proper rotations alone would not exclude it. Incoming
quadratic work need not have the same coefficients.

### 2. Test the repeated speed without choosing an eigenvector continuation

Release `u=s h`, `v=0` for any constant transverse unit
h and scalar profile s. Put `p=s_x`. Let the component
along h of the outgoing cubic correction be

    h·F₃,out = j s³ + A s²p + B s p² + C p³.

There can be arbitrary other cubic components. Scale
this initial jet by δ, so `P=P₀+δ²P₂+O(δ⁴)`.
With `w=(h,0)` one has `P₀w=w`. Symmetric conjugation
and the speed bound give `wᵀ H P w ≤ q wᵀ H w`.
Subtract the common cold-speed term **at the actual H**,
divide by δ² and take the limit. Continuity of H suffices.
At this initial jet `r=δ s h`, `r_t=−δ p h+O(δ³)`.
The scalar cold block thus yields

    A s²+2B s p+3C p² ≥ (s²+p²)/a.

There is no first-order splitting to diagonalize and
no assumption that h stays an eigenpolarization. The
two axis tests require A and C strictly positive.

### 3. Why the other modes cannot pay at this order

There is no integrated quadratic cross work between u
and v. Indeed the quadratic work is conserved by the
linear translations. After spatial integrations by parts
any cross term is `∫u·K(∂x)v` for a constant matrix
polynomial K. Its linear derivative is `2∫u·K(∂x)v_x`.
Independent compact data force K to vanish. In particular
the incoming variation of quadratic work at `v=0` is zero.

At the chosen release the entire linear rate is spatial
translation of **all** data, including the zero incoming
field. Its pairing with the variation of any integrated
translation-invariant work is zero. The first nonlinear
rate is cubic; therefore at quartic amplitude only the
variation of quadratic work paired with F₃ remains.
This variation is `(h(μs−νs_xx),0)` and sees neither
the perpendicular nor the incoming correction. Isolating
weight three by dilation exactly as in
[AT167](AMT-REACTION-GRADIENT-SPEED.md#2-isolate-one-term-in-the-work-derivative)
forces `μ C+ν A=0`, contradicting §2.

### 4. The distinction from compressive recoil

An additional scalar mode z does not reverse under the
π rotation. A quadratic source `z_t∼|u|²` is then allowed
by this symmetry, and the z variation of a cubic work
term `z |u_x|²` at z zero is already quadratic. Their
pairing contributes at quartic amplitude. For a weight
three example, `z_t∼u·u_x` and the same cubic work
give exactly `s p³`. These are symmetry examples, not
a verified law; off-diagonal principal blocks can also
enter the characteristic test at second order through
first-order mixing. One must solve the work and cone
conditions together before transferring the exclusion
to such systems. Analytic deduction after `0277e11`.
