# AT4 independent review: seven radii

**Review freeze · 2026-12-13.** Audit the [AT4 argument](AMT-RECOIL-PULSE.md)
as read at Git blob `fabb0f3eb35d814c967bcbee3e1e7bfb10fce836`
(original question at `2578ed5`). The proposed answer was visible.
Test by hand, in the initial bath frame, on the closed interval
`0 ≤ ct ≤ 7R`, `R > 0`. No campaign or finite-amplitude inference.

Reject the deduction if any specified completion leaves another
second-order term, the temporal sign fails a direct component check,
free compact data can retain an integrated imbalance after one radius,
or a signed moment with arbitrary slope fits all three bounds at
`α = 1/137`. Check separately what counts as nonzero and which source
readings these hypotheses exclude. No positivity assumption on the
corrected density, outgoing-only condition or extra equation for A₂.

## Verdict

**Pass for `(A₁,D) ≠ (0,0)`**, including the clarified time sign in
`e4c6897`. Six radii already suffice at the stated α. This excludes
compatibility over the interval; it predicts neither a decay event
nor a lifetime for a finite disturbance.

## Source and time slot

At upstream `02617fb`, use the [PP matrix](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L191),
[ordinary deviation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L232),
[raised divergence](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L423),
[torsion gradient](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1798)
and [ordinary closure](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1859).
Set `t` in length units, `η = diag(−1,1,1,1)`, `A₁₀ᵢ = −eᵢ`,
`A₁ᵢⱼ = −εᵢⱼₖ bₖ` (lower slots). The [load sum](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L251)
charges slip `|V/c|²/α` while the electric entry is `α V/c`.
An order-δ boost mixes order-δ skew only at second order, so the
leading inequality is `|e|² ≤ α³D`. No magnetic pointwise estimate
follows or is needed. The symmetric rest deviation has diagonal
`(1−q,1/q−1,1/q−1,1/q−1)`; boosting it costs order δ³.

The subtracted current vanishes at rest. Thus Γ₂ cannot enter,
and `∂μ A₁^{μν}=0` precedes any recoil. Since `S−η=O(δ²)`,
both raises give `T₁^r_ij=∂^r A₁ij`. For the
[two completions](AMT-CONNECTION.md#two-completions-and-the-free-case),
`Γ₁^μ_λμ=0` by metric compatibility at this order in the metric
case, so `Γ₁^μ_μλ=T₁^μ_μλ`; in the half case the latter trace
is halved. Both vanish by first-order divergence. In the other
contraction sum only over unordered pairs. For output zero:

    Σ(i<j) T₁⁰_ij A₁^{ij} = e·e_t − b·b_t = −Z_t

where the sum includes time-space pairs: raising the output gives
a minus, raising a mixed input gives a second minus. Spatial output
instead gives `+∇Z`. With `pᵢ=A₂^{0i}`, the balances read

    (D−Z)_t − div p = 0,    p_t + (∂j A₂^{ji})ᵢ + ∇(D+Z) = 0.

Thus `E=∫(D−Z)` is constant by compact support, and differentiating
the first equation gives `∂tt(D−Z)=−Δ(D+Z)`. Dropping the first
balance and using only the scalar equation would allow affine E.

## Equipartition and signed moment

The chosen slots give `e_t=−curl b`, `b_t=curl e` and both
divergences zero. Curl is self-adjoint under spatial integration;
the block generator is skew-adjoint. As a direct check, for free
evolution U and `K(e,b)=(−e,b)`, time reversal gives
`K U(t)=U(−t) K`. Hence

    2∫Z(t) = ⟨U(t)W₀,U(−t)KW₀⟩ = ⟨U(2t)W₀,KW₀⟩.

Both free wave rates are local curls of the initial data. In three
flat spatial dimensions the Kirchhoff spheres at time `2t>2R`
miss those data throughout the original ball, including a neighborhood
for the differentiated spherical mean. Continuity covers equality.
Only the auxiliary free field is extended. Longitudinal static modes
would spoil this step; the two divergence constraints exclude them.

For `t≥R`, `∫D=E` and `∫|Z|≤∫(|e|²+|b|²)/2=∫|e|²≤α³E`.
Zero E forces zero free norm and then zero D on every slice. Otherwise
put `s=t/R`, `a=α³`, `m=∫|x|²(D−Z)/(ER²)` about the release center.
Two spatial integrations by parts give `m″=−6` since `Δ|x|²=6`.
The cone bounds are `−a(1+s)² ≤ m(s) ≤ (1+a)(1+s)²`. Therefore

    m(4) = [m(1)+m(7)]/2 + 27 ≥ 27−34a,   m(4) ≤ 25+25a.

This confirms the strict test `59a<2` without constraining the slope.
An independent shorter chord gives

    m(3) = [3m(1)+2m(6)]/5 + 18 ≥ 18−22a,   m(3) ≤ 16+16a.

Thus even `6R/c` is impossible for `19α³<1`. Neither bound is
claimed sharp.

## Limits of the exclusion

* A₂ alone is not excluded. With `D=A₁=0`, take `p=0` and
  `A₂^{ij}=εᵢⱼₖ∂ₖf` for a smooth bump inside the release ball.
  This passes the retained balances. It need not pass higher-order
  closure or a full constitutive law.
* The [literal Lean torsion](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4603)
  differentiates a Clebsch wedge by coordinate index without the
  time raise. The proof uses PP, not that implementation or both
  [conflicting orientations](AMT-CONNECTION.md#orientation-time-slots-and-the-lean-hypothesis).
* Smallness alone does not remove [PP's hyperelastic extension](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L235):
  with η raising, `I₂−4=4δ²(D+Z)+o(δ²)`, already at recoil order.
  Ordinary stress only and instantaneous packet loading are explicit
  choices. Added stresses, initial tails, loss of derivative control
  or forcing need a fresh test. No physical admission follows.
