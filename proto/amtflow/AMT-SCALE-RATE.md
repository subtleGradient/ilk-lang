# Can a single tensor rate restore local prediction for the axial wave?

## Freeze AT11

For [AT10](AMT-ORTHOGONAL-RADIATION.md) in the known axial
polarization class, test a closed second-order propagation equation
for squared rotational velocity using only slip, wedge, scale and
one scale rate. Predict a regular radial wave reduction even on
axis. Require exact equivalence on compatible lifted data, actual
finite propagation, rate necessity and a control showing why
arbitrary reduced data are not admissible. No new physical stress
or discovery run.

## Result · one scalar rate suffices in this polarization

Keep the matched free curl pair, `ṙ=e`, fixed axis, zero other
velocity loads and compact smooth data of AT10. In its dimensionless
bath coordinates set

    H=α³D−|e|²,        H_t=α³D_t−2e·ė,       ė=−curl b.

Here D is the first nonzero coefficient in `1−q`, not an
independent strain added to q. On compatible data `H=g²` for
the azimuthal rotational velocity `r=g θ̂`. The following
equation propagates it without ever recovering the sign of g:

    H_tt − H_ρρ − (3/ρ)H_ρ − H_zz = 2(|e|²−|b|²).          (1)

In particular a scalar **rate** solves the local ambiguity of
[the two histories](AMT-ORTHOGONAL-RADIATION.md#2-whole-slice-recovery-versus-local-prediction)
without postulating a new field of matter. It does not yet make
scale react back on slip, and it assumes the axis is known.

### Derivation and sign

For `ρ>0`, use `g_tt=Δ₃g−g/ρ²` with the axial scalar Laplacian
`Δ₃=∂ρρ+ρ⁻¹∂ρ+∂zz`. Thus

    (∂tt−Δ₃)g² = 2(g_t²−g_ρ²−g_z²−g²/ρ²),
    |b|² = g_z²+(g_ρ+g/ρ)²
          = g_z²+g_ρ²+g²/ρ²+∂ρ(g²)/ρ.

Substitution puts the extra `2H_ρ/ρ` on the right of the
ordinary wave equation, giving (1) with **three** radial
derivatives' worth of weight on the left. At `g=C/ρ` on an
annulus, the radial operator annihilates `C²/ρ²`, as required
by the plateau where b vanishes. At `g=Aρ` stationary it gives
`−8A²` on the left, matching `b_z=2A`. No absolute value of g
is differentiated at a sign change.

### Causality and equivalence

Extend H and the source as functions of `(Y,z)` with `Y∈ℝ⁴`,
`ρ=|Y|`. Equation (1) is the ordinary forced wave equation in
five auxiliary spatial coordinates on the radially invariant
subspace. This is an analytical representation of a two-variable
operator, not extra physical dimensions. The quantities are
smooth even functions of ρ by smooth axial symmetry; for H the
lift gives `H=ρ²G²` with smooth `G(ρ²,z,t)`. At the axis the
radial sum is exactly `4H_ρρ(0,z,t)`. There is no denominator
repair or freely prescribed boundary signal.

The wave energy identity on backward cones gives uniqueness and
unit-speed dependence for (1). The minimum distance between
auxiliary orbits with coordinates `(ρ,z)` and `(ρ′,z′)` is
`√[(ρ−ρ′)²+(z−z′)²]`, exactly the minimum in physical axial
space. Data and source have the same scalar value at every
azimuth. Equivalently, away from the axis the principal operator
is the ordinary wave operator with a radial first derivative.
The curl pair already has unit-speed support, so composing its
cone with (1)'s does not enlarge the physical cone. The bath
tetrad, axis and data must transform together under Lorentz boosts;
the result uses the leading η cone only.

Given compatible initial values and rates, solve the free vector
wave for r as a proof device. Its curl and rate agree with b
and e by uniqueness of the free pair. Its squared norm solves
(1) with the same data, hence equals H forever. Conversely this
shows the reduced prediction coincides with the lifted one on
this domain. On a complete slice the signed lift is unique by
the AT10 circulation integral. There is no additional sign
choice at zero crossings. In a local solver one can advance
`(e,b,D,D_t)` using (1), computing H and H_t on demand; or
substitute H and its rate **instead** of D and its rate. The
two descriptions must not be recorded together.

### Minimality and a rejected start

The two AT10 launches have identical open-patch `(e,b,D)` at
the comparison time and opposite nonzero `D_t` there. All their
spatial derivatives in the patch agree. Thus no deterministic
causal local initial-value evolution using just this snapshot
can cover both launches. One scalar rate suffices as shown here;
this is not a global information lower bound. With a full smooth
slice the axial integral reconstructs g and hence `H_t=2g g_t`.
It need not be saved in that case. From a prescribed release
with r zero, `H=H_t=0` initially, even at nonzero slip.

Compatibility is substantive: set e and b identically zero and
give H a nonzero nonnegative compact bump off axis, with zero
rate. Equation (1) has a smooth solution but no matching regular
axial lift, since `∂ρ(ρg)=0` and regularity force g zero. An
extra arbitrary rate at H zero would likewise violate `2g g_t`.
The reduced equation does not authorize these starts, replacing
negative H by zero, or introducing an independent scalar wave
energy. The right side is a wave invariant, not a demonstrated
mechanical power transfer. Generic polarization, longitudinal
loading, constitutive stress and nonlinear causal feedback remain
open. Analytic deduction after `91c537f`.
