# Does the filled comparison emit independent outgoing energy?

## Freeze AT288

For [AT287](AMT-FILLED-OVERLAP.md) with compact
flat relative-rate launches and zero gauge field,
test global small-data scattering and a nonzero
cubic transverse scattering state. Both scalar
and Maxwell waves travel at the same cold speed:
do not separate them by detector speed alone.
Require a quantitative error for the asymptotic
work and test the fraction remaining in bounded
moving balls. Include a radial negative control.
Analytic comparison only.

## Result · transverse work escapes even at identical cold speeds

In the OURS comparison, for a fixed smooth compact
relative-rate profile f and sufficiently small amplitude δ,
the late free Maxwell work is

    δ⁶ ‖M₃,+‖₂²/2 + O_f(|δ|⁷).

The coefficient is positive on an open dense set of
profiles in any fixed support ball. Radial profiles give
zero transverse work exactly. No bounded moving ball
retains a positive fraction of the total perturbation work.
This concerns fixed-scale small data, not arbitrary finite
work or a PP identification.

### 1. Global control without a speed gap

In the bath write the canonical perturbation
`U=(j_φ⁰−1,∇φ,j_χ⁰,∇χ,D,b)` of
[AT287](AMT-FILLED-OVERLAP.md). The Hamiltonian after
tangent subtraction is `|U|²/2+O(|U|⁴)`: the added
action starts at fourth order and time inversion changes
the free relation first at third order. Thus the free
evolution S is two unit-speed gradient waves and Maxwell,
with nonlinear forcing a constant spatial differential
operator on a smooth cubic-or-higher flux. The exact
symmetrizer is the Hamiltonian Hessian `Id+O(|U|²)`.
Both gradient curls and both field divergences vanish.

For data supported in a fixed ball of radius L set
`a=‖U(0)‖_H²⁰`. Use translations, simultaneous rotations
and scaling Z, `E_m=Σ_{|I|≤m}‖Z^I U‖₂` and
`M=Σ_{|I|≤10}‖Z^I U‖∞` as in
[AT180 §3](AMT-NULL-DECAY.md#3-commutations-and-the-low-order-pointwise-bound).
Here the argument simplifies:

* Under `(1+t)M≤K a`, the top symmetric estimate
  for the square root of the summed Hessian energies
  gives `d𝓔₂₀/dt≤C M² 𝓔₂₀`. Derivatives of the
  symmetrizer and principal coefficients cost `C M²`
  using the equation for time derivatives. After keeping
  the top derivative in the principal part, each commutator
  has at least three factors with at most 21 total orders,
  none above 20 and at most one above ten. The Hessian
  energies are uniformly equivalent to the squared norms.
  Initial commuted norms cost `C_L a` by compact support
  and time substitution. Thus `E₂₀≤C_L a exp(C K²a²)`.
* For orders through 14 the free equation residual in
  L² costs `C M² E₁₅`. The linked interior scaling
  estimate applies directly: the free spatial symbol
  on constrained directions has all singular values one,
  cutoff errors in the constraints cost `C E₁₅/t`,
  and `t M²` is bounded. It gives `t‖∇Z^I U‖₂≤C E₁₅`
  on a small concentric fraction of the light ball.
  Apply also to translations and use the homogeneous
  first-plus-second derivative Sobolev estimate with a
  smaller cutoff. Outside, two sphere rotations and radial
  integration give `C E₁₅/|x|`. Hence `(1+t)M≤C E₂₀`,
  using ordinary Sobolev at bounded times. No complementary
  speed projection is needed.

Choose K large then a small to improve the bootstrap.
The [reviewed chart](AMT-FILLED-OVERLAP-REVIEW.md)
stays open by smallness, with support inside the baseline
unit cone enlarged by L. Symmetric continuation gives
global forward existence. The L² and H¹ forcing bounds
`C_L a³/(1+t)²` give scattering by free unitarity,
with H¹ tail `C_L a³/(1+t)`. In any ball of radius R
the work is at most `C_L R³ a²/(1+t)²`, uniformly
in center, by pointwise decay and local convexity.

### 2. Which work is independently radiative?

Take the [flat rate launch](AMT-FILLED-OVERLAP.md#4-a-flat-mechanical-release-produces-transverse-response).
Then `U=δ U₁+O_f(|δ|³)` uniformly in H¹ by the
integrable forcing and initial time inversion. The only
linear wave is `ψ=sin(t|∇|)f/|∇|` in χ. For `M_field=(D,b)`
the cubic coefficient has zero data and satisfies

    D₃,t=−curl b₃,       b₃,t=curl D₃−curl P,
    P=8κ (ψ_t²+|∇ψ|²) ∇ψ.

In L² the exact forcing minus δ³ times this forcing
costs `C_f |δ|⁴/(1+t)²`: put the H¹ difference in L²
and two remaining factors or their derivatives in the
decay bounds; degree four and higher supply at least
three decaying factors beside the differentiated entry.
Consequently the free outgoing state differs from
`δ³ M₃,+` by at most `C_f |δ|⁴` in L². Also
`‖E−D‖₂≤C_f |δ|³/(1+t)²` and the integrated nonquadratic
work is bounded by `C_f δ⁴/(1+t)²`. Thus the displayed
sixth-order work is a limit of the actual field norm
squared over two, with no spatial separation assumed.
It is transverse by Gauss. For radial f rotational
uniqueness forces radial D and b; smooth divergence-free
radial vectors vanish. The electric field may still be
longitudinal during the disturbance.

### 3. A noncancelling frequency quartet

Local magnetic onset alone would not prove this result.
Extend the free ψ to negative time. P is odd, so the
full-line inverse-free integral of `(0,−curl P)` has
**D component twice the forward one**, and b component
zero: the off-diagonal sine propagator is odd and the
diagonal cosine even. It suffices to find a nonzero
full-line integral. In either nonzero-frequency Maxwell
half-wave projection a transverse magnetic source injects
nontrivially (its magnetic component is halved).

Polarize in three independent profiles, initially Schwartz
with Fourier bumps supported near the spatial frequencies

    a=e₁,      d=2e₂,       h=(2/3)e₃,       k=a+d+h.

Here use `exp(i(x·a+τt))`. At the centers
`|k|=7/3=1+2−2/3`; only the temporal signs `++−`
give the positive output frequency. In the projection
onto that frequency the full time integral imposes
`|a|+|d|−|h|−|k|=0`. The constraint is regular:
with k fixed and `h=k−a−d`, the a derivative is
`â+ĥ≠0`. The polarized P symbol apart from common
nonzero scalar factors is

    (τ_a τ_d+a·d)h + (τ_a τ_h+a·h)d + (τ_d τ_h+d·h)a
      = 2h − (2/3)d − (4/3)a.

This is not parallel to k. The omitted factors include
the three signed sine denominators, the common derivative
phase and the polarization multiplicity. Curl therefore
survives. Choose nonnegative bumps positive at the centers
and a small output test bump with a constant component
and phase selecting a strictly positive real part of
the projected symbol there. On sufficiently small supports
the sign persists. The regular resonance surface cuts an
open patch of positive surface measure. This proves a
nonzero pairing: equivalently insert `exp(−λt²)` and
take λ down to zero by the coarea formula, obtaining
the time delta with positive normalization. On the
physical side the limit follows by integrable L² forcing.

The cubic map is continuous on Schwartz data: the free
commuted norms used above are bounded by finitely many
weighted Sobolev norms, giving the same integrable
trilinear estimate without compact support. Nonzero
complex polarization implies a nonzero real diagonal by
multilinearity and real polarization. Smooth spatial
cutoffs converge in Schwartz topology, hence some real
compact f works. Scaling `f(x)→f(x/λ)` scales ψ to
`λψ(t/λ,x/λ)` and the outgoing field by spatial rescaling
alone, preserving nonvanishing in arbitrarily small
balls. Translation moves the center. On a fixed support
ball continuity holds in H²⁰; along a line in a known
nonzero direction the cubic vector polynomial has at
most three zeros. This gives the stated genericity for
the coefficient, not a uniform amplitude threshold.

Analytic deduction after `6c0e146`. No physical launch.
