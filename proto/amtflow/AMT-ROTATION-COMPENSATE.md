# Can fixing the total material momentum and spin restore an energy minimum?

## Freeze AT91

For [AT90](AMT-ROTATION-DILATION.md) use the full [AT65](AMT-ROTATION-RECOIL.md)
metric current. Test whether a distant smooth material variation
can restore all six lab momentum and angular momentum components
exactly at lower cost than the dilation gain. Keep Gauss, label
compatibility, number and entropy accounts, and a regular range.
Distinguish a comparison of data from an accessible path, a
physical cone proof or a dynamical instability theorem.

## Result · the physical charges do not remove the lower-energy direction

For a nonzero localized field on cold stationary material the
[AT90 dilation](AMT-ROTATION-DILATION.md) can be corrected at
arbitrarily small **quadratic cost** to preserve the three lab
momenta and three spatial angular momenta exactly. It suffices
to choose one large finite annulus before taking variations.
This rules out energy minimization at those fixed charges for
the full comparison in the specified data class. It does not
prove dynamical growth or control the motion at fixed boosts.

### 1. Data and the moving constraint

Use [AT65](AMT-ROTATION-RECOIL.md) with a uniform open regular
margin, cold-rest material entries `n=1,B=I,u=U`, and smooth
field entries decaying uniformly at infinity. Assume the finite
moment `∫(1+|x|)(|d|²+|r|²+|b|²+p²) dx<∞` for absolute
charge comparisons. Require the open domain in which small
perturbations are being tested; if a coupled cone condition is
also required, one sufficient setting is the strict weak branch
of AT65 with room to spare. No claim repairs the failed sharp
cone at a saturated background.

Dilate the original canonical entries by s as in AT90.
Keep the spatial material labels, natural metric and specific
entropy fixed. Give the labels time derivatives `−v·∇label`
with v smooth compact on a distant annulus. This is compatible
initial data for the coframes, with no alteration of their
spatial closure. The lab label density, the spatial label
Jacobian, is unchanged; the proper label density changes by
`1/Γ`, not by unity. Thus the instantaneous lab entropy density
is unchanged as well, and rest shape and proper density change
only at order `|v|²`. The material tensors need not remain at
rest under subsequent evolution.

In a fixed lab tetrad hold the spatial one-form `r_s` and
`b_s=curl r_s` fixed during this correction. Write ℒ for
the full scalar action as a function of the lab E,w, material
velocity v and the fixed spatial data. Hold the two conjugates

    ℒ_E=N d_s,        ℒ_w=−N p_s,       p_s=div d_s

fixed by solving for the lab E,w. Here N is the field energy
conversion; the label action has no E,w dependence. This is
precisely the normal gauge equation `∂i D^{i0}+j⁰=0` and the
definition of electric displacement. At v zero the inversion
is AT65's partial Legendre transform and uniformly regular
in the distant weak region, hence admits a smooth local solution
for small v. In particular `p_s` there is a **lab conjugate**,
not an independently held rest divergence. The initial spatial
two-form is unchanged, the remaining time derivatives follow
from evolution. Holding rest fields fixed instead would generally
violate Gauss.

### 2. No linear energy charge for the compensation

At any such state vary the lab metric by `δg₀₀=2l` at fixed
covariant fields and label derivatives. The volume factor
changes by `−l`. The orthonormal lab time leg scales by
`1+l`, so lab E,w and the velocity obtained from the time
label derivative all scale by `1+l`; spatial data stay fixed.
The Hilbert time component is therefore

    T⁰⁰=−ℒ+E·ℒ_E+w ℒ_w+v·ℒ_v.

Along the constrained adjustment, the derivative of the
first three terms is `−ℒ_v·dv` because the conjugates are
fixed. The last term cancels it to first order, leaving
`v·dℒ_v`. Smoothness thus bounds the absolute energy change
pointwise by `C|v|²`, uniformly for large annuli and s near
one. The term `v·ℒ_v` is essential even for a stationary
initial bath: the field can have nonzero axis response there.

At cold vacuum the derivative of the vector `T⁰ⁱ` with
respect to v is `(m+1)I` from the enthalpy. By the same
smooth implicit inversion this derivative tends uniformly to
that matrix in the far annulus at v zero. These local estimates
do not depend on a choice of material coordinates: at fixed
spatial label map the rest shape change is the boost stretch
of the initially isotropic shape with its volume removed.

### 3. Exact matching, not just linear cancellation

Let `P,J` now mean the integrated total Hilbert momentum and
spatial angular momentum `∫ x×T⁰_space`, with cold exterior
subtracted. Let their changes at v zero be `ΔP_s,ΔJ_s`.
Both are `O(|s−1|)` by the AT90 rest formula after changing
variables in the integrals: `d×b−p r` scales as `s⁴`,
the volume as `s⁻³`, the moment arm as `s⁻¹`, and the
remaining `g_s²` has bounded s derivatives. The moment
hypothesis suffices without derivatives of the original field.

Choose a nonnegative nonzero radial bump χ on `1<|y|<2`.
For a fixed large radius R let `y=x/R` and use

    v=R⁻³ χ(y) [A+B×y]

with six real parameters A,B. Differentiate the change of
`(P,J/R)` caused by this v at zero parameters. As R grows
the matrix tends to the block diagonal map

    (m+1) diag( (∫χ) I, (2/3)(∫|y|²χ) I )

by oddness and angular averaging in y. Both blocks are positive.
Fix R sufficiently large for a uniformly bounded inverse.
By the implicit function theorem, for s sufficiently near
one there is a correction canceling `(ΔP_s,ΔJ_s/R)` exactly
with `|A|+|B|≤C |s−1|`. The constant can be chosen independent
of large R by the inverse bound and the uniform derivative
bound on the target at one; the allowed s interval may depend
on R. All corrections are timelike and smooth for small
enough variations.

The integrated energy cost is thus at most
`C′ R⁻³ |s−1|²`. At rest the dilation changes energy by
`N[E(s)−E(1)]`. If the slope vanishes, the strict negative
second derivative in AT90 allows R large enough to beat the
correction cost on both sides. If the slope is nonzero take
the decreasing side. With this **fixed** R the corrected
data converge to the original as s tends to one in the
energy entries and any finite Sobolev norms where the original
smooth dilation is continuous. No vanishing-width impulse or
instantaneous transport of momentum is part of this argument.

### 4. Scope

This is an initial-data comparison in a specified bath frame.
The six charges are not all ten Poincaré charges; no fixed
center-of-energy condition or hidden circulation constraints
were assumed. The variations may excite longitudinal motion.
The mechanical compensator is a real change of initial velocity,
not a claim that a remote region responds to a local dilation
before a signal arrives. The test rules out a particular
constrained energy minimum, not orbital stability under every
possible notion of isolation or a long-lived transient.
Analytic deduction after `93dc8c7`.
