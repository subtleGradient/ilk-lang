# Does the residence estimate survive arbitrary turns?

## Freeze · independent audit of AT290

Target: [AT290](AMT-FILLED-TRACK.md), working blob
`064503861f753eb25eb515406e8f2074cb53567f`.
Rebuild the bath divergence from translation and scalar conservation.
Check both moving weights, the worst directional free flux, the nonlinear
margin at the advertised threshold and a single finite-slab budget including
the moving boundary. Reject if the stated rate needs a hidden moment,
acceleration bound, stronger smallness or a track-dependent constant.
Check the order of supremum and averaging. Analytic comparison only.

## Verdict · pass at `d452a50`

For fixed `0≤V<1`, put `h=1−V`, `α=h/32`. On the smooth weak
interval of [AT289 §1](AMT-FILLED-RESIDENCE.md#1-change-the-observer-including-the-background)
with positive finite conserved bath work W and `K sup U²≤h/256`,
the claimed estimate holds:

    sup_z (TW)⁻¹ ∫₀ᵀ ∫_{|x−z(t)|≤R} e dx dt ≤ (C/h)(R/T)^α,
    0<R≤T,   z absolutely continuous,   |z′|≤V a.e.

### Local check

Use the [translation identities](AMT-NULL-TWO-VIRIAL.md#1-subtract-before-taking-the-moment)
but **unit** scalar rate coefficients: subtracting the constant and linear
parts of [AT287](AMT-FILLED-OVERLAP.md) gives
`2ℓ₂=|a|²−|g|²+|E|²−|b|²`, `N=2Q²` with Q vanishing to second
order in bath slots. Write `U²=|a|²+|g|²+|E|²+|b|²`.
For `y=x−z`, `s²=R²+|y|²`, `w=s^(−α)`, let
`M=∇(yw)=w(I−α yyᵀ/s²)`. Applying both conservation laws to
`J=(yw·m−wψ·π, T(yw)−wψ·j−|ψ|²∇w/2)` gives

    div₄ J = M:T − w(a·π+g:j) − ∇w·[ψ·(j+g)] − Δw |ψ|²/2
             − (Mz′)·m + (z′·∇w) ψ·π.

The last spatial correction is differentiated only in space. There is
no `z″` or `w_tt`. For each eigenvalue λ of M, the scalar gradient
coefficient is `λ+w−tr(M)/2`, the field coefficient `tr(M)/2−λ`;
the rate coefficient is `tr(M)/2−w`. All are at least `(1−α)w/2`.
The worst motion loss from free momentum is `VwU²/2` since
`‖M‖op=w` and `|a||g|+|E||b|≤U²/2`. With `P=|ψ|/s`,
`−s²Δw/w=α[3−(2+α)|y|²/s²]` and `s|∇w|≤αw`,
the remaining free loss is at most `αwPU`. Completing the square
via `PU≤2U²+P²/8` leaves at least

    w[(27h/64)U² + (23α/64)P²].

For an independent error budget put `D₁=‖DN‖≤KU³/6`.
The isotropic stress error contracted with M costs at most
`3w(|N|+UD₁)`. The three outer products cost at most `3wUD₁`
using the operator norm. Momentum adds at most `2wUD₁`, the scalar
trace `wUD₁`, and the two differentiated weights `2αwPD₁`.
Thus with `|N|≤KU⁴/24` and `2PU≤P²+U²` the loss is below or equal to
`2wKU²(U²+αP²)`. Even at the threshold this leaves more than
the required quarter of `w(hU²+αP²)` wherever it is nonzero.

### Global check

The [fixed scalar representatives](AMT-NULL-TWO-VIRIAL.md#2-restore-the-acoustic-trace)
allow translated Hardy on every slice: `∫P²≤4∫|g|²≤16W`.
No time-dependent recentering of the scalar values is needed.
On `|y|≤2T`, `s≤√5 T`, so `|J|≤C s^(1−α)(U²+P²)` gives
`∫_{|y|≤2T}|J|≤C T^(1−α)W`. For a cutoff χ of `|y|/T`
equal to one through one and zero past two, `χ_t=−z′·∇χ` a.e.
Hence integrating `div₄(χJ)` costs two such slice bounds plus
`C/T` times their bound integrated over T. Lipschitz continuity
suffices; the tube is bounded on this slab regardless of turn count.

Inside the detector `w≥2^(−α/2)R^(−α)` and `U²≥e`. Comparing
the positive bulk with that single budget proves the displayed estimate
with universal C. The track may depend on the whole solution. Moving
the supremum inside the time integral would discard the speed constraint.
Neither light-speed tracking nor pointwise late-time decay follows.
