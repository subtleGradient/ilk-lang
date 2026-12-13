# Can late gauge peaks survive the mechanical decay estimate?

## Freeze AT80

Use the hypotheses of [AT79](AMT-DIRECTION-DECAY.md). Seek
spacetime bounds on the original solution by separating low
frequencies from the production-controlled shape. Test integrable
gauge effort corrections, scattering in a specified norm and
uniform decay along all moving centers. Treat zero frequencies,
initial and final cutoffs, nonlinear boost terms, and the
difference between a free wave limit and a scattering solution.
State any additional regularity or smallness needed. Analytic only.

## Result · the field also decays uniformly, including along moving centers

For the same directional comparison, fixed bounds and sufficiently
small amplitudes as in [AT79](AMT-DIRECTION-DECAY.md), the lab
flux pair scatters to a free Maxwell solution in spatial H⁻¹.
In particular

    sup_x (|h|+|w|+|C|+|K|)(t,x) → 0.

The smallness threshold may shrink. There is no integrability
assumption on total entropy excess or on derivatives at infinity.
This excludes a persistent weak signal in these entries under
the global regularity hypotheses. It does not imply decay of
integrated wave energy, strong energy scattering or disappearance
of the advected reference.

### 1. A norm paid for by first derivatives at low frequency only

Use the same notation `U=(h,w)`, `C=log B`, field K, first
derivative bound D₀ and small uniform amplitude δ as AT79.
In particular `U,C,K` are uniformly in spatial L² with bound
M fixed by initial relative energy, and `√Q∈L²(dt dx)`.
All constants below may depend on fixed bounds, not on the
length of the observation. Use a smooth time cutoff χ supported
in positive times, one on `[1,T]` with unit-width transitions
and uniformly bounded derivative. Extend the products by zero
to all spacetime. Define

    Y=‖χ U‖_{L²_t L²_x,high} + ‖∇_x(χ U)_low‖_{L²_{t,x}},

using a smooth spatial Fourier cutoff equal to one on `|k|≤1`
and zero on `|k|≥2`, high its complement. These are estimates
on the continuum, not a change to the equations. By the
[injective spacetime symbol](AMT-DIRECTION-DECAY.md#3-combine-three-equations-into-an-injective-spacetime-symbol)
of `ℒ=(h_t+div w,(m+1)w_t+grad h,dev sym ∇w)`,

    Y ≤ c ‖ℒ(χ U)‖_{H⁻¹(spacetime)}.

Indeed `min(|k|,1)` is bounded by a constant times
`|(ω,k)|/√(1+|(ω,k)|²)`. No division at zero frequency is
needed. Plancherel applies even when the unweighted derivatives
are not in L². Sobolev gives `‖(χ U)_low‖_{L²_t L⁶_x}≤cY`,
also with L∞ in place of L⁶ by the fixed Fourier support.

Write `Z=|U|+|C|+|K|`. Then

    ‖χ |U| Z‖₂ ≤ η Y,     η=c[δ+(δ M²)^(1/3)] → 0.

Use the high norm with `‖Z‖∞`, and the low L⁶ norm with
`sup_t ‖Z‖₃≤c(δ M²)^(1/3)`. All unmarked norms hereafter
are spacetime L² unless specified otherwise.

### 2. A distributional estimate for the full mechanical equations

The [shifted equilibrium calculation](AMT-DIRECTION-DECAY.md#2-estimate-the-shifted-equilibrium-rather-than-setting-c-zero)
gives the pointwise inequality on the original solution

    |C| ≤ c [√Q + |h| (|h|+|K|)²].

The deviatoric shape force defining √Q controls distance to
its zero by the uniformly invertible derivative at cold rest.
The smooth positive mobility and log-coordinate metric give
equivalent norms there. Thus `‖χ C‖₂≤c‖√Q‖₂+cδ η Y`.

We claim, in distributions, that the exact equations give

    ℒU=∂_μ F^μ + G,
    |F|+|G| ≤ c(1+D₀)[ |C| + √Q + |U| Z ].

Here F denotes row-dependent remainder fluxes, not the gauge
field. The following details avoid a hidden global derivative
assumption.

* Continuity is `div(nu)=Q/Θ`; subtract the constant and linear
  currents, leaving quadratic U terms and bounded Q controlled
  by √Q.
* For momentum subtract the pure η vacuum stress. The mechanical
  deviation beyond `(m+1)w,h I` in the spatial conservation rows
  is `O(|C|+|U|²)`. The other stress remainders are bounded by
  `c[(|h|+|C|)|K|²+(|h|+|C|)²|K|]` by the [metric
  variation](AMT-ENTROPY-COMMUTATOR.md#2-the-required-change-in-work)
  with [AT53's directional term](AMT-REFERENCE-DIRECTION.md).
  The vacuum stress divergence is K contracted with the divergence
  of the nonvacuum effort correction, up to sign, by the gauge
  equations. This correction has order
  `(|h|+|C|)²|K|+h²|C|`. Move the derivative off it by the
  product rule, keeping a divergence and a remainder bounded by
  D₀ times the correction. In particular there is no bare
  `K ∂K` forcing in the estimate.
* The shape equation in rotation-free rest legs has
  `D_proper C=2 dev sym L+O(|C||∂w|)+O(√Q)` with L the
  projected velocity gradient. This follows by differentiating
  the unimodular shape transport at identity; the triad rotation
  commutator vanishes at identity. Move the material derivative
  of C into `∂μ(u^μ C)−C div u`. For the projection, the rest
  legs in bath coordinates are `(w_i,e_i+w_i w/(1+u⁰))`.
  Hence `L_ij=∂j w_i+w_j ∂t w_i+O(|w|²|∂w|)`. The symmetric
  part of the potentially dangerous quadratic term is exactly
  `∂t(w_i w_j)/2`. Put it in F. The rest costs at most
  `c D₀ |w|²`. Estimating `w ∂t w` directly by a constant
  times |w| would not close this argument.

Apply the claim to χU. The commutators with χ and the terms
`χ′ F` have uniformly bounded L² norms by the spatial energy
bound and the two unit transition intervals. Derivatives of
L² fluxes map boundedly into spacetime H⁻¹. Therefore

    Y ≤ c₀ + c₁ η Y

with finite constants independent of T for δ in the weak
range. Take δ small enough to absorb. Sending T to infinity
and including the finite initial interval yields

    C, U_high ∈ L²_t L²_x,      U_low ∈ L²_t (L⁶_x ∩ L∞_x).

No limit of a spacetime derivative of the cutoff was assumed.

### 3. Integrable deviation from vacuum in the curl equations

Use the lab flux pair `X=(d_lab,b_lab)` and let
`P=(E_lab,H_lab)−X`. The vacuum part is independent of velocity.
The smooth Legendre map and Lorentz projections give exactly
the order estimate used above:

    |P| ≤ c[(|h|+|C|)² |K| + h² |C|].

Here K includes the actual lab E,b. This is a bound at fixed
two-form; it does not replace the field by the lab displacement
in a moving polarization. Write `h=h_low+h_high`. The low
square times K or C belongs to `L¹_t L²_x` by the uniform
spatial L² bound and `h_low∈L²_t L∞_x`. For the high square
we only control spatial L¹, which suffices by interpolation
after integrating the evolution.

Specifically split P by estimates into `L¹_t L²_x + L¹_t L¹_x`:
low squares as above, high squares and C squares by their
space-time L² bounds and the remaining bounded factor. Cross
terms are bounded by the sum of squares. In fact the second
part also belongs to `L¹_t H^{-s}_x` for every `s>3/2` by
Sobolev duality. Thus without a further estimate this step
only gives scattering in `H^{−1−s}`. The uniform energy bound
upgrades convergence as follows.

### 4. Scattering and uniform decay

In lab coordinates `X_t=𝒞 X+𝒞 P` with
`𝒞(D,B)=(−curl B,curl D)`. Its free group is unitary on
every spatial Sobolev space. By §3, `exp(−t𝒞) X(t)` is
Cauchy in H⁻³. It is uniformly bounded in L² by the energy
estimate and constitutive map. Interpolate the **differences**
using `‖f‖_{H⁻¹}≤‖f‖_{H⁻³}^{1/3} ‖f‖₂^{2/3}`. This gives
the claimed strong H⁻¹ convergence, indeed convergence in every
strictly negative Sobolev order. The scattering datum is in
L² by weak compactness and is divergence-free by Gauss.

For every smooth compact spatial test, the pairing with any
translate of the free solution from that datum tends to zero
uniformly in translation. Approximate the datum in L² by smooth
compact solenoidal pairs (cut off potentials after approximation
by smooth Fourier data away from zero). For those pairs each
entry solves the free three-dimensional wave equation with
compact smooth Cauchy data. The spherical formula gives uniform
`O(1/t)` decay: the sphere meets the fixed support in bounded
area at large t, including the differentiated initial-position
term. The approximation error is uniform by unitarity and the
test's fixed L² norm. The H⁻¹ scattering error pairs uniformly
with its translates as well.

Finally X has uniformly bounded first spatial derivatives by
the assumed bounds on all constitutive entries. If a component
retains magnitude bounded below along any moving sequence, its
signed average against a fixed sufficiently small nonnegative
bump translated to those events stays bounded away from zero,
a contradiction. Thus `sup_x |X|→0`. By AT79 the material
entries h,w,C decay uniformly, so the constitutive correction
P tends uniformly to zero too. Hence the actual K decays.
The argument uses one specified inertial far bath and includes
arbitrarily moving centers; the hypotheses and events transform
together under a joint boost.

This closes the free-limit loophole under the stated weak
global assumptions. It does not certify global regularity,
rule out stronger or singular states, or restore the failed
source identification. Analytic deduction after `3e7d107`.
