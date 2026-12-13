# Can unequal minimizing tails defeat full-beat cancellation?

## Analytic freeze · 2026-12-12

Review [CS2](AST-CUBIC-BEAT.md) and [CS3](AST-CUBIC-ABSORB.md)
at `17e4d2a`. Check both current signs, the nonlinear error and the
order of limits. Test whether `h>3k` is even accessible: compare a
sharp Hausdorff–Young based lower bound on onset charge at small k
with a Gaussian upper trial, retaining the frequency dependence in
the binding inequality. Then use [CS1](AST-CUBIC-SPECIES.md) to
propagate any gap. A failed comparison leaves the large-ratio case
open; a growing error bound alone is not a counterexample.
Analytic only, fixed minimizing charges on the isolated relativistic
scalar branch. No campaign, physical admission or long-time inference.

## Result after `a14e1a1` · the large-ratio case is inaccessible

For every CS2 pair, `κ_R/κ_L < 29/10`. Thus **both** cores have
zero leading full-beat change of charge and energy in CS3's ordered
limits. This closes the question for global minimizers without
improving the local wave estimate for arbitrary profiles.

### 1. A quantitative onset gap

Write `K=√(M²−μ²)=√3 g/(4√λ)`. By [frequency ordering](AST-CUBIC-SPECIES.md#2-the-onset-itself-has-a-localized-state)
every attained exponent is at least that of some onset minimizer
and at most K. Take **any** onset minimizer F at charge b. Put
`ω=b/N`, `s=ω/M`, `k²=M²−ω²`, `P=∫F⁴`, `T=∫F⁶`, with N and A
as in the [projected energy](AST-CHARGE-REVIEW.md#stronger-result-on-the-invariant-branch).
Testing the elliptic equation against F and varying spatial scale
in the stationary action gives

    A + k²N − gP + λT = 0,
    A + 3k²N − 3gP/2 + λT = 0.

Hence `gP=4k²N`. Also `Mb=ωb+A/3` by dilation at onset, so
`A=α k²N`, `α=3s/(1+s)`. Keeping s here matters for the bound.

For clarity the Fourier inequality used below is

    P ≤ C √N A^(3/2),   C = [(4/3)^(9/2)/8] · 2/(π 3^(3/2)).

Indeed for the unitary angular-frequency transform, Beckner's sharp
Hausdorff–Young inequality applied to the inverse transform bounds
P by `(2π)^(−3) [(4/3)^(9/2)/8] ‖F̂‖_(4/3)^4`. Weighted Hölder
bounds the last norm power by

    (A+t²N)² ∫ (|ξ|²+t²)^(−2) d³ξ = (A+t²N)² π²/t.

Set `t²=A/(3N)`. Only the Hausdorff–Young factor is claimed sharp.
Substitution gives the dimensionless lower bound

    b g²/(M√λ) ≥ 4g s/(C k√λ α^(3/2)).

If `k≤K/d` with `d=29/10`, then `s≥s₀=√(1−1/d²)` since `K<M`.
The function `s/α^(3/2)` increases for `s>1/2` (log derivative
`(2s−1)/(2s(1+s))`). Consequently

    b g²/(M√λ) ≥ 16d s₀ / [√3 C (3s₀/(1+s₀))^(3/2)] > 257.

### 2. A competing charge below 256

Take a Gaussian proportional to `exp(−|y|²/(2R²))` with squared
norm N and rate `iM` times the field. Put `c=(2π)^(3/2)`,
`e=3^(3/2)π³`, `x=Nλ/(gR³)` and `ρ=Rg/√λ`. The three integrals
are `A=3N/(2R²)`, `P=N²/(cR³)`, `T=N³/(eR⁶)`. Thus at `q=MN`,

    (E−Mq) λ/(Ng²) = 3/(4ρ²) − x/(4c) + x²/(6e).

Choose `x=3e/(8c)`, `ρ²=4c/x`. The right side vanishes.
Increasing R at fixed x makes it strictly negative, so by the
definition of onset and continuity of the trial charge,

    b g²/(M√λ) ≤ x ρ³ = (4c)^(3/2)/√x < 256.

The two strict numerical comparisons follow directly by squaring
positive quantities with `3.14159<π<3.14160` and `s₀>0.93866`.
This contradiction proves `k>K/d` even at a corner. No uniqueness
or numerical profile information enters.

### 3. Independent flux checks

On the η bath slices use `j=−Im(ū∇u)`, `p=−Re(ū_t∇u)`.
The right half-space gains the **positive** first component of
each current integrated over its left face. With CS2's right-minus-left
phase θ, the comparison charge flux is `−sin θ` times
`−a(F_L F_R)′/r`; the energy flux weights the derivative of each
profile by the **other** frequency. Integration with `2πr dr` gives
`C_plane=2πa F_L(a)F_R(a)` and the stated asymptotic energy ratio.
The time primitive is `(cos θ₀−cos θ)/δω`, so alignment gives
positive initial charge curvature and opposition reverses it.
A fixed right shift z multiplies the leading product by
`exp[(κ_R−κ_L)z]`: the transverse Gaussian width to leading order
is unchanged. Thus even a fixed slab can carry leading charge.

The mixed polynomial residual and its spatial gradient on a fixed
backward cone cost `O_H(LR(L+R))` in local tail sizes L,R; every
monomial has both factors. The [retarded estimate](AST-CUBIC-PAIR.md#3-a-finite-impulse-not-just-the-initial-derivative)
then gives the same field and first derivative error. Bilinearity
adds another `L+R` to the current bound, and `∫plane LR=O(C_plane)`
by exponential decay. This checks CS2 even for unequal tails.

At a core use far-minus-home phase ϑ and incident shape
`B=exp(−h y₁)`. The normalized comparison coefficients of `sin ϑ`
are `B∇F−F∇B` and `ω_far B∇F−ω F∇B`, paired with **positive**
`∇w_R` in the sense `dQ_w/dt=∫j·∇w_R`. At fixed window and horizon,
the incident wave divided by its scale converges smoothly on the
backward cones. Local smooth dependence (differentiate the polynomial
wave equation about the isolated wave on these compact cones) gives
the first variation there; no global finite-energy incident exponential
is needed. Taking separation first makes the incident tail smaller
than F there. The normalized nonlinear current error is then
`O_H(BF³)`. Angular integration and the gap proved above bound its
window contribution for either core by

    C_H/R ∫_R^{2R} exp[−(3k−h)r] dr/r²
        ≤ C_H exp(−kR/10)/R².

Here k is now the home exponent. Full-beat comparison terms integrate
to zero before removing the window. For prefixes, the angular mean
of B is `sinh(hr)/(hr)`; its logarithmic derivative tends to h,
whereas `F′/F→−k`. Thus the charge and energy radial brackets have
strictly negative leading signs, with magnitudes proportional to
`k+h` and `ω_far k+ω h`. The window integral decays for `h<k` and
grows for `h>k` whenever the sine primitive is nonzero, confirming
CS3. This concerns changes from the actual initial overlap, not an
assignment of that overlap to one core. Neither many beats nor
nonminimizing pairs with `h>3k` are controlled by this argument.
