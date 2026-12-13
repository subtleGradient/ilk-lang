# Can the heat-current law start at zero retained heat?

## Freeze C1 · analytic onset

Use [the proposed current](AST-HEAT-FLUX.md), field-free flat η,
uniform relaxed rest `χ=0`, zero heat flux, positive finite temperature
and regular finite positive β. Assume smooth one-sided constitutive
derivatives, positive coupled inertia, either SC-1 mass. Test a compact
longitudinal mechanical force, both signs and delayed onset. Predict
loss of `χ≥0` immediately for generic nonzero force divergence even
with positive resistance. Check the exceptional transverse jet, direct
heating and singular caloric branches separately. No evolution run.

## C1 result · the cold boundary is not invariant

**A compact gradient drive is incompatible with a smooth start on
this branch, at any nonzero amplitude.** This is a necessary local
test of the proposed extension, not a result about the printed shear
relaxation or all forms of heat transport. Zero retained heat is a
lower bound here, not just a reference for a signed perturbation.

Use `c=1`, `u·q=0` and the exact [entropy and momentum equations](AST-HEAT-FLUX.md#2-one-covariant-completion-and-its-exact-balance).
Let s denote initial proper density, `w=m₀s+s²`, and β the initial
coefficient. Apply spatial four-force density f, with `u·f=0`.
There is no direct rest-frame heat input. At the instant of onset
all spatial state gradients vanish, `Q=0` and `χ_t=0`. Writing
`a=v_t` for the initial spatial acceleration gives

    w a + ∂t q_sp = f,        a + β ∂t q_sp = 0,
    a = f/(w−1/β),            ∂t q_sp = −a/β.

The denominator is strictly positive by hypothesis. This acceleration
coupling and the momentum of heat are both essential. The rates are
forced even if the drag coefficient is very large but finite.

Differentiate `s Dχ=Q−∂μ q^μ−a·q` at onset. The reciprocal production
is quadratic in a force initially zero, so `Q_t=0`. Orthogonality gives
`q⁰=v·q_sp`, hence `∂tt q⁰=−2|a|²/β`. The derivative of `a·q`
is `−|a|²/β`. Thus the **exact** initial curvature is

    s β χ_tt = div a + 3|a|².

Omitting the time component of the heat current would lose two of
the three acceleration squares. The coefficients are local derivatives
of any putative smooth solution, not an extrapolation of linear waves.
At a point where the right side is strictly negative, continuity makes
χ negative for all sufficiently small positive times. This contradicts
the domain before any late-time or confinement test.

For `a=∇φ` with nonconstant compact smooth φ, the sign is the sign of

    Δ exp(3φ) = 3 exp(3φ) [Δφ+3|∇φ|²].

Its integral is zero since the exponential is constant off a compact
set. If nowhere negative it would vanish identically; a harmonic
compact perturbation of one is one. Thus **both signs** of every
such drive fail somewhere, without a small-amplitude assumption.
For a general compact drive with nonzero divergence, scaling the
amplitude sufficiently small also forces a negative point: the linear
divergence has both signs and the acceleration square is quadratic.
Purely solenoidal onset gives nonnegative curvature and is undecided
by this test. Suppressing longitudinal driving would remove a required
probe, not repair the law.

## Smooth ramps and scope

Let `f(t,x)=t^k f_k(x)+O(t^(k+1))` for integer `k≥1`, with smooth
jets through the required order. Put `a_k=f_k/(w−1/β)`. Successive
time differentiation of the regular rate equations gives zero state
jets through order k: the initial state is a uniform equilibrium and
the forcing derivatives below k vanish. Consequently v and spatial
q start at order `k+1`, with leading coefficients `a_k/(k+1)` and
`−a_k/[β(k+1)]`. The two acceleration products in the heat equation
start at `2k+1`, later than the spatial divergence at `k+1`. Hence

    s β ∂t^(k+2) χ(0,x) = k! div a_k.

Again a compact nonzero divergence has both signs. This includes
delaying the time origin, not a ramp flat to every order. No finite
jet conclusion is claimed for such ramps. A direct rest-frame heat
source would change the first derivatives. A preheated initial state,
signed thermal reserve, zero-temperature singularity or vanishing
mobility at the edge changes the hypotheses and needs an independent
energy, entropy and causal analysis. Clamping χ, suppressing q at a
negative trial value or projecting the drive is not a continuation.
Analytic result after freeze `ae92cbb`.
