# Does the rotation bound survive every lift?

## Independent freeze · AT49

Review [AT49](AMT-ROTATION-INERTIA.md) at the free, signed tangent in
the inertial bath. Use exact identities only. Try to defeat the dilation
by pairing an arbitrary lift against a compact test, without inverting
curl. Check the one-packet limit separately. Test gap necessity with
spectral bands, including zero frequency, and look for a gapless control
outside the hypotheses. Recompute signed work, support and dimensional
coefficients against pinned TeX and Lean. A wrong sign, a bounded-cost
counterexample satisfying the assumptions, or an extra source premise
presented as a deduction fails the corresponding claim. No campaign or
[physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict · passes with a uniform initial budget

The obstruction already holds **inside the initial support**. Even
arbitrarily complicated lift changes outside it cannot help. A gap is
necessary for the stated diagonal oscillator gain, not for all causal
systems with a positive rotational store.

### A compact witness against every lift

Choose `f=curl(a ψ)` of unit L² norm, with a constant unit axis a and
ψ a smooth compact radial bump. This is an [AT10](AMT-ORTHOGONAL-RADIATION.md)
datum. Write `f_L=L^(−3/2) f(x/L)=curl A_L` where
`A_L=L^(−1/2) a ψ(x/L)`. Put `s=±1` for the induction sign.
For any distributional lift with `curl r=b`, testing against A_L gives

    ⟨r(t),f_L⟩ = ⟨b(t),A_L⟩ = s ∫₀ᵗ ⟨e(u),f_L⟩ du.

Here `b(0)=0`, `b_t=s curl e`. No regularity of a gradient rate is
needed. The paired momentum equation gives `e_t(0)=0` and the ordinary
wave for e. Its conserved derivative energy bounds `‖e_t‖₂` by
`D/L`, `D=‖∇f‖₂>0`. Thus `⟨e(u),f_L⟩≥1−uD/L`. At `t=L/D`,

    ‖r(t)‖₂(supp f_L) ≥ |⟨r(t),f_L⟩| ≥ L/(2D).

An energy dominating `k‖r‖₂²` must therefore start at least at
`kL²/(4D²)` if nonincreasing. This only needs the tangent through that
finite time for each L. It neither requires nor proves nonlinear
control uniform in L. Support propagation applies to the canonical
wave lift, not to an arbitrary added gradient.

For comparison, the zero-gradient-rate lift has Fourier multiplier
`s sin(t|ξ|)/|ξ|` on the initial slip. Its norm is bounded for each
packet by `‖f̂_L/|ξ|‖₂=L‖f̂/|ξ|‖₂` (unitary transform; integrable
square at zero in 3D). This is the same order as the lower bound.
A conserved energy paying that initial cost is
`‖|∇|⁻¹ e‖₂²+‖r‖₂²` on this branch, by the mode rotation identity.
It violates exactly the uniform budget; it is not a local PP ledger.

### Which systems require a gap?

For a real measurable diagonal frequency and `r_t=e`, suppose
`|ω|≤δ` on a band of positive measure. Use unit transverse L² slip
supported there in frequency (truncate to finite measure and choose
a perpendicular polarization; use conjugate pairs for real fields
with even dispersion). At `t=π/(2δ)` the gain is at least `1/δ`
by the chord bound for sine, including the zero-frequency limit t.
Hence a common gain C for all slips and times requires
`ess inf |ω|≥1/C`; the sine formula also gives sufficiency. An isolated
zero of measure zero matters only through nearby small frequencies.
This argument needs the larger input class, unlike the compact test.

Control: `r_t=curl e`, `e_t=−curl r` on transverse data conserves
`(‖e‖₂²+‖r‖₂²)/2` with unit cone and gapless dispersion. The factor
of frequency in the rate cancels the small denominator. But now
`b_t=curl curl e` for `b=curl r`, violating the tested induction.

### Work, cone and source check

For AT49's comparison, `e·(−λ²r)` cancels the rotational storage
rate divided by N. The remainder is `N div(e×b)`, so outward flux is
`F=−N e×b`. On a ball shrinking at unit speed the energy derivative
is `−∮(H+F·n)≤0` by `2|e×b|≤|e|²+|b|²`. This proves support from
local lifted data for positive λ. At λ zero recover r by integrating
e from its initial value. This is a bath-frame η cone, transported
with the bath and initial slice, not a loaded metric test.

At [upstream 02617fb](AMT-CHANNELS.md#source-and-assumption-ledger),
[PP shear](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
enters [the deviation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L250)
divided by α. Substituting speeds `c(e,r)/α` gives `P_c/α³`
per square. Use the velocity form: [Lean 9b](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L805)
requires orthogonality and nonzero gradient for the radius rewrite.
Matching gives `N/2=Nλ²/2=P_c/α³`, whereas assigning face work to
linear skew traction on slip gives magnitude coefficient `P_c c/α`
on `e×b` versus `Nc` in physical units, a ratio `2/α²` for comparison
over traction ([work assumptions](AMT-WAVE-CURRENT.md)).

The gap `1/t_p` follows only with that velocity match and the chosen
unit rate. Already at release `e_tt−Δe=−f_L` instead of zero under
the [printed weak wave](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1851).
This sign test works even though b initially vanishes.
[Lean 86](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4708)
assumes the massless relation. Neither source supplies the reaction,
the extra wedge square, or a proof that arbitrary packets obey the
postulated integrated energy inequality.
