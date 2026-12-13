# Can a nonlinear rotation constraint preserve transverse slip causally?

## Freeze AT73

In [AT72](AMT-ROTATION-TRANSVERSE.md) keep `div d=0`, replace
solenoidal rotation by `div H_r=0` and use an exact gradient
rate to maintain it. Test the radial family on compatible compact
initial data, including the physical q rate and magnetic/electric
rates if the gradient is elliptic. Require an actual exterior
dependence or a domain-of-dependence argument, not just a
nonlocal auxiliary variable. No campaign.

## Result · an initially invisible gradient changes two tensor rates

The replacement constraint fails even at zero rotation. The
magnetic rate is local there, but the electric acceleration and
the second derivative of the symmetric load respond outside the
light domain. No choice among regular finite-energy multipliers
removes the response.

### 1. A legitimate constrained start

Use the inertial bath and [AT72 variables](AMT-ROTATION-TRANSVERSE.md).
Let `2Z=|d|²+|r|²+|b|²`, `H=H(Z)`, `g=H′(Z)=1−2aZ+O(Z²)`
with fixed a positive. The proposed evolution and constraints are

    r_t=g d+grad φ,    d_t=−curl(g b)−g r,    b_t=curl(g d),
    b=curl r,          div d=0,               div(g r)=0.

It has exact work balance with energy H and flux
`−g² d×b−φ g r` by the last constraint. Thus the test does
not reject the model merely for the appearance of a multiplier.
For any smooth compact solenoidal D, release
`d=εD,r=b=0`. Both divergences hold and the initial rotation
has a trivial lift. Initially `d_t=0`, `g_t=0`, and tangency
requires

    div(g grad φ)=−div(g² εD),    g=1−a ε²|D|²+O(ε⁴).

The coefficients equal their vacuum values outside the fixed
support and are uniformly positive at small ε. The homogeneous
energy-space solution is unique up to constants by coercivity
on the completion under the gradient norm. Smoothness follows
by elliptic regularity. Equivalently any smooth solution with
square-integrable gradient differs by a constant, using the
three-dimensional homogeneous Sobolev representative. Testing
against φ and subtracting `div(εD)=0` gives

    ‖grad φ‖₂ ≤ ‖(g²−1) εD‖₂ / inf g = O(|ε|³).

This is an estimate on the initial constraint only. No later
existence assumption beyond the claimed smooth evolution is
needed to test the required jets.

### 2. Nonzero exterior field

Write `Δφ=−div F` with compact

    F=(g²−1) εD+(g−1)grad φ,
    ∫ F = −2a ε³ ∫ |D|²D + O(|ε|⁵).

The second term in F costs fifth order in L¹ by the fixed
support and the previous estimate. An explicit D with nonzero
cubic moment is `curl(f(x)h(y)k(z) e_z)`. Take f,k smooth
nonnegative nonzero compact bumps. Choose `h′=w(y)−w((y−3)/2)/2`
with w a nonnegative nonzero bump inside `(0,1)` and h the
primitive zero on the left. Then h is compact, `∫(h′)³=3∫w³/4`,
and the first component of `∫ |D|²D` is
`∫f³ ∫(h′)³ ∫k³`: the other product contains `∫h² h′=0`.
There is no spatially uniform added slip.

If grad φ vanished outside some ball, both the compact gradient
and the compact divergence-free vector `grad φ+F` would integrate
to zero, contradicting the moment. More explicitly for fixed
small nonzero ε the Newtonian potential of `−div F` has leading
exterior term `−x·∫F/(4π|x|³)` up to a constant. Its gradient
has a nonzero dipole tail of order `|x|⁻³`. The conclusion is
not a freely chosen harmonic boundary condition. In fact a
causal r rate with compact support would itself imply the
finite-energy condition.

### 3. What the detector sees

At a point outside the initial support with `grad φ≠0`, all
initial fields and spatial derivatives agree with cold rest.
The first magnetic and electric rates vanish there. But

    r_t=grad φ,       d_tt=−grad φ,       b_tt=0,
    q_tt=−2 |grad φ|²/α³

for the two-load `q=1−(|d|²+|r|²)/α³`. In the electric
equation the differentiated curl is zero in the exterior
since `b_t` vanishes on a neighbourhood. At the same point
the undisturbed solution has zero acceleration and zero load
change. Even if only the electric entry and q are recorded,
they must differ for sufficiently small positive times before
the baseline light travel from the support. The same electric
acceleration occurs if the measured slot is `g d` instead.
A joint boost transforms the entire initial slice and these
spacelike separated tests together.

Thus changing the divergence condition on r does not provide
a causal radial law. At a zero the model has no such dipole
at cubic order, and the exactly quadratic massive comparison
preserves both transverse constraints but has unit principal
speed. The calculation does not exclude an independent propagating
longitudinal sector or a nonradial energy for which the multiplier
source cancels. Analytic deduction after `da783ce`.
