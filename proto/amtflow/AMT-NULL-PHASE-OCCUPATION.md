# Must a recurrent core carry work through every relative phase?

## Freeze AT211

Replace the unbounded phase multiplier of
[AT210](AMT-NULL-PHASE-RESIDENCE.md) by a smooth periodic
one, keeping both gradient slots and the derivative of
the multiplier. Seek a quantitative lower bound on
occupation of arbitrary phase arcs for a slow recurrent
core, including time versus spatial derivatives and
the cost of narrowing the arc. Test whether uniform
occupation suffices for a contradiction. Analytic only.

## Result · each arc needs spatially dominated phase work

For sufficiently small coupling amplitude a, persistent
mean residence in the weak subacoustic regime requires
more than occasional large excursions. **Every** open
phase arc must carry a quantitative amount of work,
with a particular sign in the relative clock channel.
This is a necessary spacetime test, not a claim that
every particle or every spatial point traverses a circle.

### 1. Keep the derivative of the periodic test

Use the [AT210 assumptions](AMT-NULL-PHASE-RESIDENCE.md#1-a-quantitative-detector-statement),
including β, and suppose `a≤β/32`. Let

    θ=κ X/a mod 2π,    n=(−1/2,1,−1/2),    N=n·n=3/2.

For any smooth nonnegative periodic function r of mean
one in angle define a periodic real function U of X
by `U′=1−r(θ)`, `U(X₀)=0`. This gives
`|κ U|≤2π a` since the positive derivative integrates
to at most a period. Also
`|U|≤(1+‖r‖∞)|X−X₀|`. In the full-current virial
replace ψ by

    η=ψ+n[U(X)−(X−X₀)]/N.

Thus `δη` is not needed as an independent state:
the clock variation is η, the induced X variation is
U and the Y variation remains Y minus its exterior
constant. In particular

    dη_i=dψ_i−(n_i/N) r(θ) dX.

Here d on a scalar is the exterior derivative. The
change in the gradient contraction in the virial is
exactly `−r(θ) L_X` with

    L_X=−(1/N) Σ n_i J_i^μ ∂μ X

and the [full subtracted currents](AMT-NULL-PHASE-RESIDENCE.md#2-the-scalar-multiplier-must-use-the-full-currents)
including the representative f̃. The explicit source
term now uses U instead of the unwrapped excursion.
All other terms of AT210 remain. In particular the
topological cost outside `r L_X` is bounded by

    √2 [(1+d_*)(2+2π)+2d_*] a Z ≤ (β/2) Z.

This retains the effect of changing dφ in the first
gradient slot: it is part of `J_i` in `L_X`.

To interpret the sign, let
`J_n=Σ n_i J_i/N`. Its linear metric part is
`(3X_t,−∇X)/N`. The metric current error has norm
at most `K d²` by AT187 Taylor control. In the
topological contribution the dY variation cancels
because the φ and σ components of n agree. What
remains is at most `|f̃| |F| |dY|/3≤d²`.
Consequently

    |L_X−(|∇X|²−3X_t²)/N| ≤ 6 K d_* Z,     |L_X|≤3Z.

The first bound uses `|dX|≤√N d`, `d²≤2Z` and
`K≥1`. The sign tested is not the unsigned rate of
crossing a phase boundary. A purely temporal phase
oscillation contributes the opposite leading sign.

### 2. Weighted residence and arc cost

Let `ρ=√(R²+|y−c(t)|²)` and `w=(R/ρ)^δ` with

    δ=β/[4096(1+‖r‖∞)].

Use the same endpoint and large-radius cutoff as
[AT210 §3](AMT-NULL-PHASE-RESIDENCE.md#3-tail-and-endpoint-estimates).
The new multiplier has norm at most
`(3+‖r‖∞)|ψ|` by its exterior normalization. Thus
the weight derivative costs at most
`[20+96(3+‖r‖∞)]δ ∫w Z ≤ (β/8)∫w Z`.
After extending the cutoff integrals to the whole
slice, including the signed term using `|L_X|≤3Z`,
the integrated inequality gives

    (1/T) ∫₀ᵀ ∫ w r(θ) L_X
        ≥ (β/4T) ∫₀ᵀ ∫ w Z − C_r 𝓔 (R/T)^δ.

The same estimate holds with `L_X` replaced by its
leading signed expression if one subtracts the error
`(6 K d_*/T) ∫₀ᵀ ∫ w r Z` on the right. Thus the
signed requirement is exact for the current contraction;
the leading interpretation alone can lose precision
on very narrow arcs.

For any open arc of length `0<L≤2π` choose a smooth
bump r supported there with mean one and
`‖r‖∞≤4π/L` (a plateau on more than half the arc,
then normalize). If the detector has lower mean
integrated Z at least `m>0`, then

    liminf (1/T) ∫₀ᵀ ∫_{θ in arc} Z ≥ β m L/(96π).

Indeed `w≥1/2` on the detector, and the left side of
the weighted inequality is at most `3‖r‖∞` times
the unweighted mean arc work. This is a whole-space
necessary bound. In the weighted signed version the
contribution beyond any fixed distance B from the
detector path is at most `C ‖r‖∞ 𝓔 (R/B)^δ`, so
each fixed arc also requires some work within a
sufficiently large **fixed** neighborhood of that path.
The neighborhood and onset time can grow very rapidly
as L decreases; the limit is taken at fixed arc.

Uniform angular occupation is not itself contradictory:
if the signed measure and Z are both uniform in angle
with signed density comparable to Z and positive,
all normalized tests can pass. This is an algebraic
limitation of these inequalities, not a construction
of a solution. The weights and sign use the exterior
bath under joint boosts. Nothing here establishes
localization, recurrent winding, or a particle.
Analytic deduction after `0e4d3e9`.
