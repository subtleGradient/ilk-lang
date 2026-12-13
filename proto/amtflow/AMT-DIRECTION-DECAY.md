# Can the coupled directional law retain a weak nonperiodic concentration?

## Freeze AT79

Revisit [AT40](AMT-ENTROPY-DECAY.md) with the full [AT54](AMT-DIRECTION-LOCAL.md)
stress and the actual zero-production condition, not B identity.
Test a spacetime coercivity estimate using continuity, momentum
and shear together. Allow arbitrary moving centers, outgoing
tails, no period and either sign of total entropy excess. State
energy, derivative and smallness costs, handle spatial derivatives
of the reference metric and distinguish decay of the gauge field
from decay of the mechanical variables. Analytic only.

## Result · no sustained weak mechanical core under uniform regularity

For the directional comparison the mechanical variables still
decay uniformly, even with the field present and the equilibrium
shape shifted. This rules out a nonperiodic weak core with
persistent compression, motion or elastic distortion under the
bounds below. A translated limit may still contain a free wave;
this argument alone does **not** give uniform gauge decay.

### 1. Quantifiers and relative energy

Fix the coefficients, either mass, a finite relative energy
ceiling E₀, a compact range of positive reference shapes A,
and a finite first spacetime derivative bound D₀ in a fixed
inertial bath. Consider a global smooth solution after release
of [AT54](AMT-DIRECTION-LOCAL.md), with no further forcing.
Write `h=n−1`, `w=u_sp` the spatial four-velocity components,
`C=log B` in the rotation-free boost triad determined smoothly by
velocity and K the inertial two-form. As the [independent review](AMT-DIRECTION-DECAY-REVIEW.md)
notes, an arbitrary rotating basis would need its own derivative
bound.
Require the derivative bound on these entries and A, and

    sup (|h|+|w|+|C|+|K|) ≤ δ.

For sufficiently small δ depending on the fixed bounds, finite
initial relative energy at most E₀ implies

    sup_x (|h|+|w|+|C|)(t,x) → 0.

The theorem does not bound reference creep, assert global
existence, or give a rate. In particular the neighbourhood is
not uniform over arbitrarily large energy or derivatives.

Use the [AT40 relative current](AMT-ENTROPY-DECAY.md#1-the-decreasing-quantity-is-not-total-energy)
with the **total** stress. Its divergence is `−(m+1)Q/Θ`.
By [the AT55 expansion](AMT-DIRECTION-RETURN.md#2-positive-quadratic-form-at-nonzero-speed)
the time component is comparable to `|h|²+|w|²+|C|²+|K|²`
and the flux bounded by a constant times this quantity, uniformly
on the stated range. Temperature is positive and bounded.
Integrating on shrinking balls at that flux bound and taking
their radii to infinity gives uniform spatial squared norms
bounded by `C₀ E₀` and finite future spacetime integral of Q.
The auxiliary shrinking-ball speed here is an energy estimate,
not the physical characteristic bound.

If the conclusion fails, translate space and time to a sequence
of late events retaining nonzero mechanical deviation. As in
[AT40 §2](AMT-ENTROPY-DECAY.md#2-translate-any-supposed-survivor-to-the-origin)
take a locally uniformly converging Lipschitz subsequence on
all spacetime. The reduced equations in h,w,C,A,K pass by
local uniform convergence of coefficients and weak-star convergence
of derivatives. The spatial L² bounds persist by Fatou. Every
compact box of the limit has Q identically zero, by finite
production and nonnegativity. No compactness of individual
labels, periodicity or total entropy sign is required.

### 2. Estimate the shifted equilibrium rather than setting C zero

In this limit the [AT45 mobility](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation)
requires stationarity of the rest energy under every traceless
log-shape variation at fixed rest d,b. The mechanical part has
positive Hessian `α n²/2` on this tangent at zero. Use
`L=(1−h²−tr C²)I+h C` and `J=κ h² ax[M(A),exp C]`.
The shape derivative from the field has terms of orders

    (|h|+|C|)|K|²  and  h² |K|,

where rest fluxes are bounded smooth linear functions of K
at fixed material entries (`d=L⁻¹ E_rest`). Substitute these
functions **after** differentiating the energy. The implicit
function theorem on the compact range gives a unique small
equilibrium C. Put `z=|h|+|K|`, `U=(h,w)`, `∂=(∂t,∇)`.
The chain rule yields

    |C| ≤ c |h| z²,
    |∂C| ≤ c δ² |∂U| + c |h| z (|∂K|+|∂A|).

Indeed the forcing at C zero is a sum with factors `h K K`
and `h² K` with smooth tensor coefficients. The averaged
shape derivative between zero and the solution has bounded
smooth inverse. Equivalently differentiate the implicit equation:
its K derivative at fixed C costs `O((|h|+|C|)|K|+h²)`,
and A enters through the h² polarization. These estimates
also apply to Lipschitz limits almost everywhere.

### 3. Combine three equations into an injective spacetime symbol

On the zero-production limit define

    ℒU = (h_t+div w, (m+1)w_t+grad h, dev sym ∇w).

The exact equations imply

    |ℒU| ≤ c δ |∂U| + c D₀ |h| z.                         (1)

For continuity use `div(nu)=0`, `u⁰=√(1+|w|²)`. For the
shape row the projected kinematic rate of C equals twice the
trace-free symmetric rest velocity gradient at C zero; the
additional mobility rate vanishes. Smooth triad and projection
terms give errors bounded by `c(|w|+|C|)|∂w|+c|∂C|`.

For momentum, the mechanical spatial divergence has leading
part `(m+1)w_t+grad h−α div C`; nonlinear errors are bounded
by `cδ(|∂U|+|∂C|)`. One must **not** estimate the divergence
of the vacuum Maxwell stress by `|K||∂K|` here. Instead use
the on-shell spatial label equation of [AT54 §1](AMT-DIRECTION-LOCAL.md#1-state-and-off-constraint-system).
The vacuum action has no material derivative, hence no contribution
in this row. For detail, the remaining action at fixed inertial
K consists of smooth contractions with factors

    (h,C)² K²,        h² C K,

where `(h,C)²` denotes quadratic vanishing. One material
variation costs at most one factor of `(h,C)`. Its spacetime
derivative consequently costs at most

    c δ² (|∂U|+|∂C|) + c |h| z (|∂K|+|∂A|)

after the equilibrium bound. To see this without differentiating
unbounded label coordinates, equivalently subtract the pure
vacuum stress from total stress: the remaining field-dependent
stress has the stated one-material-variation orders by [the
metric current](AMT-ENTROPY-COMMUTATOR.md#2-the-required-change-in-work)
and [directional reaction](AMT-REFERENCE-DIRECTION.md#2-uniform-derivatives-and-reciprocal-work).
The divergence of the subtracted vacuum stress on closed K
is a contraction of K with the vacuum gauge residual. The
full gauge equation replaces that residual by the divergence
of the correction to the gauge effort, of orders `(h,C)² K`
and `h² C`. Differentiating and multiplying by K fits the
same bound. This second derivation uses only reduced variables
and justifies (1) on the translated limit.

For every real spacetime frequency `(ω,k)≠0` the symbol of
ℒ is injective. If k is nonzero, the third row forces w zero
since its squared norm is `|k|²|w|²/2+|k·w|²/6`. The second
then forces h zero. At k zero the time derivatives suffice.
Compactness on the unit frequency sphere and Plancherel give
`‖∂Y‖₂≤c₁‖ℒY‖₂` on spacetime for compact H¹ tests. This is
an overdetermined estimate **only on zero production**, not an
elliptic rule for advancing the physical solution.

### 4. Absorb the wave and send the window to infinity

Use a smooth cutoff χ supported in a spacetime box of size
2R, one on the box of size R, `|∂χ|≤c/R`. Apply the estimate
to `Y=χU`. At each time the three-dimensional spatial Sobolev
inequality and interpolation give

    ‖z χh‖₂ ≤ ‖z‖₃ ‖χh‖₆ ≤ c (δ E₀)^(1/3) ‖∇(χh)‖₂.

Here `∫z³≤‖z‖∞∫z²`. Square and integrate in time. By (1),
if `c₂[δ+D₀(δ E₀)^(1/3)]<1/2` with c₂ depending only on
the fixed constitutive range and coefficients, all terms
containing `∂Y` on the right can be absorbed. The remaining
cutoff terms yield

    ‖∂(χU)‖₂² ≤ c R⁻² ∫_{box 2R}|U|² ≤ c′ E₀/R.

Let R tend to infinity. U is constant on spacetime and hence
zero by spatial square integrability. The equilibrium estimate
gives C zero too, contradicting the chosen event. No loss of
matter, finite-radius trapping or fixed detector path was used.
The argument is in a specified far bath; joint boosts transport
the experiment, the norm hypotheses and the observation events.

### 5. The remaining channel

The same argument shows that **every** late translated limit
has cold mechanical variables. K then satisfies the free vacuum
Maxwell equations. Complete free waves of finite energy need
not be zero at the origin; compact Cauchy data give immediate
counterexamples to that inference. To rule out repeated late
wave peaks one needs another estimate on the original solution,
not just this limiting equation. A static reference shape may
also remain when its mechanical energy vanishes. Analytic
deduction after `bf74f00`.
