# Independent audit of the moving-core estimate

## Freeze · AT135

Target: [AT135](AMT-ROTATION-GAPLESS-CORE.md), worktree blob
`8041e659939837957fc2e7ef87dd33c41498c52e`. Reconstruct the
virial from the Hamiltonian, check both path terms, and bound
the Hardy, shell and endpoint costs with explicit constants.
Require the claimed exponent for all `T≥R>0` without global
quadratic rotation control or exterior decay rates. Flag any
extra hypothesis or loss of scope. Analytic audit only.

## Verdict · passes with `C(β)=336/β`

The exponent `δ=β/64` works. The global margin is essential
to this proof: exterior energy can be anywhere, but the virial
must have the right sign throughout the weighted interior.

### Work and motion

For the [full gradient](AMT-ROTATION-GAPLESS.md) with the
[positive quartic](AMT-ROTATION-RESTORING.md), write `A=a|r|²`,
`B=aZ`, `D=|d|²`, `G=|∇r|²`, `U=Z+V`. The margin gives
`A+B≤1/3`, so `2U/3≤H≤U`, `0<g≤1` and `β≤1`.
Hamilton's equations give `r_t=gd`, `d_t=div P−H_r`,
`H_r=−2aZr+κ|r|²r`. Differentiating `p_i=−d·∂i r` leaves
`−∂j(P_j·∂i r)+∂i(H−gD)` by the chain rule. Thus the
spatial multiplier produces `g(G+3D)−3H−c′·p`. The amplitude
multiplier produces `g(D−G)+2AZ−4V` after removing its divergence.
Subtracting yields

    4gZ−3H−2AZ+4V−c′·p = (1−3A−5B)Z+V−c′·p ≥ βU,

since `|p|≤√(DG)≤Z`. For AT135's `F,J` and `φ=wχ`,
`I=∫φF` is absolutely continuous on the finite interval
(the swept support is bounded). Its derivative adds
`∫∇φ·(J−c′F)` almost everywhere. This second motion term
comes from the cutoff, independently of the multiplier term.
The stress operator norm is at most `g(G+D)+H≤3U`, so
`|J−c′F|≤4ρU+|r|(√D+√G)`; the stated 6 is safe.

### Hardy and the two cutoffs

Put `M=∫w|r|²/ρ²`. The radial divergence gives
`(1−δ)M≤2√(M∫wG)` for compact data; the inner sphere
term is `O(ρ)` by smoothness. At infinity the squared
cutoff-gradient cost is bounded by
`C N⁻² N^(3/2) ‖r‖₄²→0`. The remaining gradient converges
in L², and Fatou suffices on the left. Here `κ>0` supplies
L⁴. Consequently `M≤16∫wG` and

    ∫w|r|(√D+√G)/ρ ≤ √(32∫wG ∫w(D+G)) ≤ 8√2 ∫wZ.

For `w=1` the sharper Hardy constant 4 gives
`∫|r|√D/ρ≤2√(∫G ∫D)≤2∫Z`.

Take `0≤χ≤1`, `s=(R/L)^δ`. Using AT135's looser 6 and 12,
the weight error is at most `18δ∫wU`. Its part after
splitting this **bound** outside L is at most `27δsℰ≤sℰ`;
no Hardy inequality on an isolated annulus is needed.
On the shell `ρ|∇χ|≤4`, `w≤s`, so unweighted Hardy charges
at most `4·18·(3/2)sℰ=108sℰ`. Thus

    I′ ≥ (β/2) ∫_{ρ≤L} wU − 109sℰ.

### Endpoints and occupation

Since `ρw≤2Ls` on the support, `|I|≤2Ls·3∫Z≤9Lsℰ`.
Paying both endpoints at `L=T` gives

    (β/2) 2^(−δ/2) ∫₀ᵀ ∫_{ρ≤R} H ≤ (18+109) T (R/T)^δ ℰ.

This implies the verdict's rounded constant, including `T=R`.
Dividing the average bound by any fixed positive threshold
bounds its occupation fraction. Vanishing fraction over long
intervals requires a uniform positive margin; it gives neither
pointwise decay nor exclusion of sparse returns. Tracking is
in the supplied bath frame, not a boost or physical admission.
