# Can compact mechanical data excite the traveling resonance?

## Freeze AT197

Use [AT196](AMT-NULL-PHASE-TRAVEL.md) with no initial
field and a smooth compact scalar rate bump, not a
prepared Fourier mode. Seek a lower bound on actual
field gain, not merely a nonzero projection of the
combined state. Control possible cancellations, all
sidebands, finite compact exterior and nonlinear error.
Distinguish arbitrarily large finite gain from a fixed
output as the seed shrinks. Analytic only.

## Result · a compact rate bump gives unbounded finite gain in b

For each sufficiently small fixed positive a in
[AT196](AMT-NULL-PHASE-TRAVEL.md), a smooth nonnegative
compact rate bump can excite the resonance. No field
is present at release. For any prescribed finite gain
there is a finite time window and compact background
preparation giving at least this gain in **magnetic
amplitude** for all sufficiently small nonzero seeds.
The required smallness can depend on the window.

### 1. A linear functional that cannot cancel

Use dimensionless time and all three spatial coordinates
scaled by p as in AT196. Initially change only the σ
rate by `δ F₀` with F₀ smooth compact in those coordinates.
Work first with the first variation on the infinite
affine background. The perturbation is supported in a
ball of radius `R+τ` by the unit signal bound. Evaluate
its spatial Fourier transform at the discrete points
`(j,0,l)` for integer j and `l=1/5`. This is legitimate
for smooth compact fields; no inference of positive
Fourier volume from a single point will be needed.

At each sampled frequency take the coupled polarization
of [AT196 §1](AMT-NULL-PHASE-TRAVEL.md#1-exact-background-and-reciprocal-subsystem).
Use A from `b_x=i lp A` and Z as there. Multiply each
sample by `exp(i j v τ)` and call the resulting pair
u_j. Define `D_j=∂τ−i jv`. The sampled equations close
exactly since the only coefficient shifts are ±1:

    D_j² u_j + (K u)_j=0,

where K is the Hermitian spatial stiffness in AT196
(diagonal `j²+l²,(j²+l²)/3` and the two conjugate
nearest-neighbor couplings). At launch u vanishes and
only the Z velocity is nonzero, equal to
`√(3/2) F̂₀(j,0,l)/p`. The free common scalar variation
does not enter this system.

Let w be the growing root, `s=Im w>0`. The operator
`K−diag((w+jv)²)` has a left null row r obtained by
taking the adjoint of the right kernel at conjugate w.
Normalize `r_(Z,−1)=1`. This is possible for small a
since both coordinates of the reduced null vector
are nonzero at the limiting scaled root. The other
resonant coordinate is bounded, and the complement
is `O(a)` in the two-derivative sequence norm by the
same complementary inverse as AT196. Direct differentiation
then gives

    L(τ)=Σ_j r_j [D_j u_j−i(w+jv)u_j],
    L′=−i w L,      |L(τ)|=exp(s τ)|L(0)|.

Indeed applying `∂τ+i w` factors the diagonal as
`D_j²+(w+jv)²`. All sums converge by smoothness and
the sequence bounds. In particular

    L(0)=√(3/2)/p [ F̂₀(−1,0,l) + O(a) ‖F₀‖₁ ],

by summability of the complementary row. Choose any
fixed nonnegative nonzero smooth bump in a ball about
zero sufficiently small that the cosine at this one
wavevector exceeds 1/2 throughout. Its real transform
there is at least half its integral. Thus `|L(0)|>0`
for sufficiently small a. The strict test persists
on an open set of compact profiles. This is a size
condition, not a prescribed oscillatory carrier.

### 2. Force a measured magnetic signal

Set `B(T)=sup_{0≤τ≤T,x} |b₁(τ,x)|` for the actual
linear magnetic variation. For each sampled frequency
the free Z oscillator has frequency `√((j²+l²)/3)`
bounded away from zero. Its forcing is a sum of
two neighboring A samples times coefficients of size
`a d/2`, before the unit-modulus moving phase change.
Each A sample is bounded by `C(1+T)³ B(T)` from support
and the definition using b_x. The free sine and cosine
formula therefore gives, uniformly in j through T,

    |D_j Z_j|+(1+|j|)|Z_j| ≤ C[1+(1+T)⁴ B(T)]

where Z_j here denotes the moving sample. Use this
bound in the A oscillator with zero data and frequency
`√(j²+l²)`. It gives

    |D_j A_j|+(1+|j|)|A_j| ≤ C(1+T)[1+(1+T)⁴ B(T)].

Constants may depend on the fixed profile, p and law
but not T. Summing against the ℓ¹ row at T proves

    B(T) ≥ c exp(s T)/(1+T)⁵ − (1+T)⁻⁴

for a fixed `c>0` (enlarge the common upper constant
before division). Thus even destructive interference
among all sidebands cannot keep b small everywhere.
This is a peak over a growing causal ball and time
window, not an asymptotic prediction at its center.

### 3. Exact finite experiment

For fixed T, smooth dependence through two derivatives
in the symmetric system, including the phase transport
equation, gives

    sup |b_actual−δ b₁| ≤ C_T δ²

over this window on the affine background. One can
use ordinary Sobolev estimates on the compact perturbation
with two spare derivatives: the background coefficients
are smooth periodic functions with bounded derivatives
on each finite interval. The phase difference is measured
relative to the affine solution. Gauss holds initially
because both aligned gradients vanish, and evolves by
the [AT193 source identity](AMT-NULL-PHASE.md#1-periodic-action-and-exact-balances).

In physical coordinates cut off the initial χ profile
`g x` and rate deviation `−gv` by the same smooth
radius-L cutoff as in [AT188](AMT-NULL-TILT.md#3-mechanical-access-and-finite-detector-control).
With no seed this is a single free nonlinear clock,
smooth through `L T₀` for a fixed positive T₀ by exact
scalar scaling, taking g small enough for the taper.
Its interior agrees in **value** as well as derivatives
with the affine clock. Take `L>(R+2T)/p` and
`L T₀>T/p`. The perturbed affine solution and unseeded
cutoff solution agree on the intervening annulus
throughout the experiment. Gluing gives a smooth
compact perturbation of uniform rest. The exact initial
field is zero, so no gauge energy was planted.

Given a desired gain G relative to `|δ| ‖F₀‖∞`,
first take T with the linear lower bound above
`2G ‖F₀‖∞`, then take δ sufficiently small that
`C_T |δ|<G ‖F₀‖∞` and continuation holds. This
does not control the nonlinear solution uniformly as
T grows. Magnetic amplitude alone gives no lower bound
on invariant load; the field could be locally null.
The growing preparation cost and additional clock
labels remain, with the same joint-boost convention
as AT196. Analytic deduction after `76afb63`.
