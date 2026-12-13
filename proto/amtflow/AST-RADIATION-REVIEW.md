# Independent review: can unresolved radiation ride a moving tube?

**The moving-stress argument is sound.** I checked the curved record-time
version in [AST-RADIATION](AST-RADIATION.md), including its removal of
density compactness. Two extensions are useful:

1. On long cold tracks with little residence in any bounded region,
   the **mean local energy tends to zero**, even without a lower bound
   in every block. This includes arbitrary late intervals along a
   straight nonzero sublight track.
2. A further translated limit free of the static pressure has energy
   asymptotically on the **unit-speed shell**. This tests curved paths
   by their chords rather than their instantaneous velocity, without
   a second moment or field compactness.

These are analytical necessary tests in the same smooth intact
[heat model](AST-HEAT.md), not an existence or regularity result.

## 1. Audit of the limiting equations

Keep the uniform material, velocity-compactness and energy hypotheses
of [AST-RADIATION](AST-RADIATION.md#assumptions-and-choice-of-windows).
For extraction about `(t_j,x_j)` it suffices that `t_j→∞` and all
fixed translated boxes have vanishing retained heat integral. This
holds at ballistic centers by [heat escape](AST-PATTERN.md#2-heat-and-the-actual-constitutive-error).

* The [force estimate](AST-PATTERN.md#4-why-the-quadratic-stress-has-no-hidden-hot-term)
  gives `min(χ,1) W→0` in local spacetime L¹, W the rest-frame field
  energy. The lower bound on the deviatoric field force is important:
  multiplying an L¹ heat bound by an L¹ field energy bound is invalid.
  The argument for [entire mechanical limits](SC1-LIMIT.md#4-entire-shear-free-limits-have-no-motion)
  then gives `u→(1,0)` in local C¹ without first identifying the field
  stress. Neither vanishing production alone nor weak decay of field
  amplitudes would give these two conclusions.
* Lab label density ρ and its square have static weak limits by the
  two continuity identities. Thus material pressure excess p is in
  spatial L² and relative energy h is nonnegative in spatial L¹, both
  static. In particular `p=h+weak lim(ρ−1)`; it is **not** legitimate
  to set `h=(weak lim ρ−1)²/2`. Bounded density gives these global
  spaces by the uniform budget and exhaustion. The material relative
  energy flux vanishes locally, including the heat term.
* The field measures U (lab energy), j (flux) and S (spatial stress)
  have uniformly finite mass per time: `∫_{I×ℝ³} U≤C|I|`, with
  `|j|≤U`, `|S|≤C U`. Thus disintegration in lab time is available;
  spatial atoms are allowed. The η trace defect vanishes by the first
  bullet, not by declaring optical tracelessness equal to η
  tracelessness at finite χ. In fact the full η dominant energy
  condition passes: every future η-causal covector is m-causal in
  the dual cone, since the optical vector cone is contained in η's.
  The Maxwell bilinear inequalities for pairs of such covectors are
  linear in the stress and pass to measures. A countable dense family
  suffices before taking the pointwise cone closure.

The resulting equations, with spatial divergence on the second index,
are

    ∂t U + div j = 0,       ∂t j + div S = −∇p,       tr S = U.

The first follows from **total relative energy conservation** and
static h. The second is not source-free until p is removed. All hold
in distributions on the entire translated spacetime.

For a straight limiting path `z(t)=vt`, averaging in `x−vt` removes
p and h locally if `v≠0`. Testing the resulting finite spatial
momentum measure against a cutoff dilation gives `∫Ū=v·∫j̄`. There
is no need for a first moment. For curved z one must average
`S−j⊗z′` **before** taking its trace. In the parent proof z is already
fixed at this stage; bounded mass per time justifies smoothing z.
Uniform convergence of a sequence of paths alone would not justify
multiplying their weakly convergent derivatives by a stress sequence.

The record choice handles a genuine quantifier gap. `|y(t_j)|≥δt_j`
does not imply that `y(t_j+t)−y(t_j)` escapes for large negative t:
the path might pause for increasingly long times. Maximizing
`n·y(t)−at` up to a time with `n·y≥2at` does give the required
one-sided progress. The lower energy condition must cover the selected
windows. Spacetime measure convergence transfers a lower bound using
a slightly larger smooth tube cutoff, not by taking a time slice.

## 2. Stronger conclusion on nonresiding tracks

Let `I_j` be intervals of lengths `T_j→∞` tending to late times and
`y_j:I_j→ℝ³` paths of Lipschitz constant at most `v_*<1`. Suppose every
sequence of centers chosen in these intervals has the cold translated
window property above and the stated compactness of u. For example
require `|y_j(t)|≥δ t` throughout. Assume for each fixed R that

    lim_{H→∞} limsup_{j→∞}
      sup_{[a,a+H]⊂I_j, b∈ℝ³}
      |{t∈[a,a+H]: |y_j(t)−b|≤R}| / H = 0.                  (1)

This holds if `|y_j(t)−y_j(s)|≥a₀|t−s|−C₀` with fixed `a₀>0`.
It allows turns and backtracking with sufficiently small occupation.
Then for the **original** relative energy density ℛ and every fixed L,

    (1/T_j) ∫_{I_j} ∫_{B_L(y_j(t))} ℛ(t,x) dx dt → 0.         (2)

In particular positive peaks have vanishing time fraction at each
fixed threshold. Equation (2) is stronger than absence of a uniform
lower bound but does not exclude isolated peaks.

**Removing the static terms before averaging.** Partition into blocks
of fixed length H, discarding a remainder shorter than H. On a sequence
of worst blocks translate by the starting event and extract an entire
limit as in §1. Centered paths converge uniformly on the block.
For a limiting path z let

    f_R(x)=H⁻¹ ∫₀ᴴ 1_{|x−z(t)|≤R} dt,       ∫ f_R = |B_R|.

Its supremum is bounded by the inner limsup in (1) at radius `R+1`.
Hence the mean contributions of h and p to any bounded smooth moving
spatial test supported in that radius are bounded respectively by

    ‖h‖₁ ‖f_R‖∞,          ‖p‖₂ (|B_R| ‖f_R‖∞)^(1/2)

times the test sup norm. The bounds are uniform over extracted
limits. Apply this argument to the absolute value of the **block
pairing** for p, not to the weak limit of the absolute pressure.
Likewise the mechanical momentum and its relative flux vanish strongly
in local L¹, and the field trace defect vanishes in local L¹. Their
long averages vanish by the same worst-block argument. Fixed H first,
then H large, is essential. Smooth time cutoffs can approximate blocks
because mass per time on each fixed-radius tube is bounded.

**Moving momentum test on the original intervals.** Average translated
field energy and `S_j−j_j⊗y_j′` directly on `I_j`. They have subsequential
finite spatial measure limits A and B by the uniform budget. For a
fixed compactly supported spatial vector test translated with the
center, the time endpoint terms cost `O(1/T_j)` by the momentum
bound on its support. The mechanical stress excess pairs to zero by
the preceding paragraph, and the mechanical momentum times velocity
also vanishes. Thus

    div B=0,          tr B ≥ (1−v_*) A.

Here the inequality is applied **on each original interval**, using
the vanishing trace error after averaging. No compactness of `y_j′`
or product of weak limits is needed. The cutoff dilation gives A zero
as in [the moving virial](AST-RADIATION.md#moving-virial-with-a-sublight-margin).
The mechanical relative energy averages to zero on the same tests,
proving (2) by a cutoff equal to one on the desired ball.

The order of assumptions matters: a path can move a positive distance
per total elapsed time yet spend half its time in long stops. A high
mean measured only during such stops need not transfer to record
blocks. Condition (1) is one sufficient remedy, not a necessary test.

## 3. A second translation and a sharp shell test

In the parent's record limit, choose times `s_k→−∞` on the escaping
side and translate again about `(s_k,z(s_k))`. On every fixed box,
p and h now vanish strongly by their static spatial tails. Extract
again using the uniform time-mass bound. A persistent block lower
bound survives. The new field stress T is symmetric, conserved,
η-traceless and dominant, with `T⁰⁰=U` and `T⁰ⁱ=j`. There is no longer
a pressure force. This extra step does not require convergence of
microscopic fields, only their measures. The path in this second
limit need not itself escape.

For any such entire T, energy at large positive or negative times
lies in `||x|−|t||=o(|t|)` in the following measure sense: for
every `0<ε<1` the mass outside `[(1−ε)|t|,(1+ε)|t|]` tends to zero
on regular time slices, also in bounded time averages. Choose an
ordinary finite-energy initial slice for the argument, shifting the
time origin if needed. For `t>0` the exterior estimate follows by
ordinary energy conservation, `|j|≤U` and the initial tail beyond εt.
For the interior use the conformal current

    C^μ=(t²+|x|²) T^{μ0} − 2t x_i T^{μi}.

Its divergence vanishes by symmetry and tracelessness. The multiplier
is future causal, so `|C_sp|≤C⁰` by dominance, and
`C⁰≥(t−|x|)² U`. Integrate on a ball shrinking at unit speed from
initial radius `(2−ε)t` to final radius `(1−ε)t`:

    ε² t² ∫_{|x|≤(1−ε)t} U(t) ≤ ∫_{|x|≤(2−ε)t} |x|² U(0).

After division by t² the right side vanishes by dominated convergence,
**without a finite global second moment**. Reverse time and flux for
the past. Smooth causal cutoffs or convolution of T followed by interior
radius slack justify the inequality for measures. Equivalently first
derive it at Lebesgue times for compact spatial tests and exhaust by
monotone cutoffs. No assumption of a smooth defect density enters.

Thus if a second-limit track Z carries a fixed positive amount in
every block of bounded length, it must satisfy

    |Z(t)−Z(0)| / |t| → 1         as t→±∞.

Indeed bounded path speed makes an offending chord persist throughout
a neighboring fixed block up to bounded radius error. The shell test
also excludes exterior superlight chords. This extends the contradiction
to intermittent instantaneous speeds at or above one **if** a
non-null asymptotic chord subsequence survives the second translation.
For instance an upper chord bound `|y(t)−y(s)|≤v_*|t−s|+C` with
`v_*<1` survives both limits even with a larger local Lipschitz bound.
An upper bound on just the original start-to-finish ratio does not.

## 4. Adversarial controls

* A null ray `T=E (1,n)⊗(1,n) δ_{x=nt}`, `|n|=1`, satisfies all
  pressure-free measure tests and saturates the trace inequality. It
  can cross a sublight track at one event. The method cannot infer
  one-time energy decay or exclude a luminal track.
* With static pressure retained, choose smooth compact `f≥0`,
  `U=3f`, `S=fI`, `j=0`, `p=−f`. These satisfy the limiting balances
  and dominant inequalities. For small f the scalar pressure is even
  compatible with `s=√(1−2f)` at the level of these moments. This
  is not a constructed solution. It shows why a cutoff cannot silently
  discard pressure at a stationary center.
* A translated field measure may lose mass at infinity. Only a
  positive lower bound inside a fixed enlarged tube transfers. Neither
  global tightness nor a single-field representation of the defect
  follows from the weak extraction.

No simulations or new physical evidence; these conclusions are
conditional on the stated regularity, transport and localization.
