# Independent audit of the rigid contrast bound (AT209)

## Freeze

Audit [AT209](AMT-NULL-PHASE-SIZE.md), draft blob
`89022b47152a6f1629724ee13dd4fcb3f5aca2e5`, as an analytic
falsifier of the [periodic comparison](AMT-NULL-PHASE.md) only.
Require:

1. Derive both integrated exchange terms, signs, potential norms and
   cutoff limits without a phase-level bound.
2. Check the transverse factor and all Hölder constants at sound.
3. Rebuild the weighted identity, including drift mixing and both
   choices of weights, from the stationary action.
4. Check the exact pressure and overlap errors, smallness window,
   contrast threshold, scaling and elimination of the sonic kernel.

## Verdict · pass, with slack in the threshold

The stated `√D/8` follows. Even retaining the rounded exchange and
coercivity constants gives `√D/4` as a necessary lower bound. Neither
value establishes existence or applies to a changing profile.

### Exchange and tails

In the [moving chart](AMT-NULL-DRIFT.md#1-moving-chart-and-exact-identities)
write `F=dt∧e+ι_b vol₃`. Since `dφ=dt+du−dY/2`, the interaction
has `T_b=−f b·∇Y` and `T_e=−f e·(∇u×∇Y)`. The shear has unit
Jacobian. Closure and finite work give the L² fields `b=curl A`,
`e=∇Φ`: at nonzero frequency take `Â=iξ×b̂/|ξ|²` and
`Φ̂=−iξ·ê/|ξ|²`. Plancherel gives both claimed gradient norm
equalities. Homogeneous Sobolev picks L⁶ representatives, with the
same scalar constant for A by `|∇|A||≤|∇A|` almost everywhere.

With `C=∇X×∇Y`, curl integration and scalar integration give

    ∫T_b = −∫ f′ A·C,       ∫T_e = −∫ f′ Φ ∇u·C.

The second sign uses `∇X·(∇u×∇Y)=−∇u·C`. On a radius-R annulus
the discarded terms cost at most `a ‖∇η_R‖₃` times
`(‖A‖₆+h‖Φ‖₆) ‖∇Y‖₂` there, tending to zero for a rescaled
smooth cutoff. Bounded L² gradients also lie in L³ by interpolation.

Split off the parallel part of ∇X. Cauchy–Schwarz bounds `|C|` by
`√(|∂∥X|²+|∇Y|²) √(|∇⊥Y|²+|∇⊥X|²)`. The second factor is at
most `√2 W` because the two clock rows have diagonal Gram matrix
`diag(3/2,2)`. Thus Hölder with exponents 6,3,2 gives

    2|∫(T_e−T_b)| ≤ 2√2 Λ (‖b‖₂+h‖e‖₂) ‖W‖₂
                    ≤ 4 Λ ‖H‖₂ ‖W‖₂,

using `|∇u|≤G/√2` and `√(1+h²)≤√2`. No longitudinal norm was
charged to W.

### Weighted identity

The separate potential tests give `∫P=−∫T_e`, `∫B=−∫T_b` by
linearity, with L² efforts and the same cutoff argument. Spatial
pullback preserves the interaction integral including X. Cutting off
the dilation costs only L¹ quadratic tails since the subtracted metric
action vanishes to second order and `|y| |∇η_R|` stays bounded.
Hence `∫Q=−2∫(T_e−T_b)`. With `t=Σw=2b₀−2`, the coefficients of
the metric action and its contracted derivatives in Q are

    L: t,    g_ij L_gij: −w_j,    e_j L_ej: 2−w_j,
    b_j L_bj: −2−t+w_j.

Each mixed transverse `e_j b_k` has coefficient `w_k−w_j=0`.
The squared electric and magnetic entries both receive `2+t/2−w_j`
after factoring D from the transverse magnetic square. This is 1
transversely and `3+b₀` longitudinally. The clock factors are
`w_j−t/2`: 1 transversely and `−1−b₀` multiplying d longitudinally.
Thus `(b₀,t)=(−2,−6)` for `d≥0` and `(0,−2)` otherwise give S
and at least `D H²`, including rest and exact sound.

### Uniform errors and conclusion

In the [rationalized pressure](AMT-NULL-DRIFT.md#3-keep-the-sonic-degeneracy-in-the-exact-pressure)
put `p=1+2v·g_i`, `r=√(p²+2Δ_i)`. Since `|Δ_i|≤2h²`,
`p,r≥0.999`, `D_i=r+p≥1.99`, and
`|D_i−2|≤4h+4h²/1.99`. Also `|∂Δ_i|≤4h`, so
`|∂D_i|≤2+(2p+4h)/r<5`. Division gives the claimed `3h,3`
reciprocal bounds. For `Z_j=−w_j g_ij`, `|Z|≤2h` and
`|Z·∂Δ_i|≤4S_i` term by term. Trace, numerator derivative and
reciprocal derivative therefore cost `18h,12h,6h` times `S_i`.

For the [overlap](AMT-NULL-OVERLAP.md) denote optical energy by U
to distinguish it from transverse W. The bath field map has norm
at most `√3`; the invariant pair has norm at most `3H²/2` and
derivative at most `3H` by orthogonality. Thus `R≤9H⁴/4`,
`|∂field R|≤9H³`. The clock boost has speed at most `h/(1−h)`,
so its squared field amplification is at most `(1+speed)/(1−speed)<2`.
Hence `U≤3H²`, `|∂field U|≤6H` by quadratic positivity.
An axis variation costs at most twice U per unit rapidity (flux
bounded by U); the speed Jacobian is at most `(1−h)⁻²` and the
rapidity norm costs at most another Lorentz factor squared. Thus
`|∂g₁ U|≤12H²`. With `1−U≥0.99`, the quotient constants are bounded by

    (9/4)/0.99 < 4,
    9/0.99 + (9/4)·6h²/0.99² < 20,
    (9/4)·12/0.99² < 64

in units `H⁴,H³,H⁶`. The field coefficients above have magnitude
at most 4, so 6 suffices. The total `144H⁴+128h H⁶≤256H⁴`
uses `H≤h`. Now `36h≤36/4096`, `256h²≤D/64`. Writing
`M=∫(S+D H²)` gives

    M/2 ≤ ∫Q ≤ 4Λ ‖H‖₂ ‖W‖₂ ≤ (2Λ/√D) M.

If M vanishes at sound, compatibility makes each remaining parallel
gradient constant across transverse planes, hence zero in L². Thus
every nontrivial profile has `M>0`. The phase-free bound follows
from `|f′|≤|κ|`; under `ψ_i(y)↦λψ_i(y/λ)` the unweighted L³ norm
scales by λ, whereas the phase multiplier need not stay fixed.
All estimates concern drift relative to the same exterior bath.
