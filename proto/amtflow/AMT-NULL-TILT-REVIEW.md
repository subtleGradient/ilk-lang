# Independent audit of the prepared clock tilt

## Freeze · AT188

Review [AT188](AMT-NULL-TILT.md) (working blob `3c9696ebf69156cad585ed006869d94ab965e4c3`)
against [AT181](AMT-NULL-PUMP.md) and [AT187](AMT-NULL-PUMP-CORE.md)
at `dbf23aa`. Target: exact analytic identities and finite-time bounds in
the aligned bath. This is an auxiliary law under the [source distinctions](RELATIVITY.md);
no physical run or [admission](../../.tasks/task-shatter-relativity.md).

Reject the linear claim for a wedge or feedback sign mismatch, uncancelled
energy exchange, inadmissible polarization, faster oblique or free branch,
or zero growing residue from the stated mechanical data. Check zero coupling,
parallel, threshold, uniform and identical-clock controls. Reject detector
transfer for a constraint defect, incoming cutoff influence or missing smooth
interval; require a pointwise remainder with explicit order of limits and
compare the preparation cost with the residence hypothesis. No numerical
tolerance or assumption of nonlinear saturation.

## Verdict · pass for finite gain in the prepared bath

The instability is a pole of the unforced reciprocal system. The seed
excites it even when the initial field and its first time derivative
vanish. The gain is relative to the seed, with the patch and duration
chosen before the seed amplitude. There is no uniform nonlinear growth
or particle conclusion.

### Signs and work

Subtract the first clock column from the other two in the current.
Its first variation comes from `dt∧g dx∧dy`, with `y=δ(σ−φ)`.
For example a z derivative gives `J²=g ∂z y` since `ε²⁰¹³=+1`;
thus `J_sp=−g n×∇y`, `J⁰=0`. The coefficient of `F₂₃` in
`F∧dt∧dx` is positive, and `F₂₃=−b_x`. The σ source is therefore
`−μ b_x` including κ, the φ source its opposite and the χ source zero.
The [matched pressure](AMT-NULL-EXCEPTIONAL.md) gives time and space
coefficients `2P′+4P″=3`, `2P′=1` at unity. With `μ=κg`, this yields

    E_t = −curl b + μ n×∇y,    b_t = curl E,
    3 y_tt = Δy − 2μ b_x.

An independent local check, using `div(E×n)=b_x,t`, is

    ∂t[(E²+b²)/2 + (3 y_t²+|∇y|²)/4 + μ y b_x]
      = div[E×b + y_t ∇y/2 + μ y E×n].

The cross term belongs to this quadratic invariant, not to Hilbert
stress of the four-form. In a real Fourier mode completing the magnetic
square shifts b by `μ y Πn`, where Π projects transverse to p. The
remaining potential coefficient of y² is `(k²−2μ²|Πn|²)/4`.
It can be negative with both kinetic terms positive.

### Poles, maximum and mechanical residue

Let `K=k²>0`, `s=|Πn|` and B be the coefficient along `Πn/s` when
defined. Curling the electric equation gives `B_tt=−K(B+μ s y)`.
For Laplace variable h the coupled determinant is

    D(h)=(h²+K)(3h²+K)−2μ² K s².

There is no extra electric freedom: `E=i p×b_t/K` by both constraints.
The other light mode and the clock sum have squared frequencies K and
K/3. The tilted clock has real acoustic frequencies: its rest speed
squared is `(1+2g²)/3`, strictly between the drift squared and one.
Its boosted cone remains causal. For `s=0` both light polarizations
are free, as also for `μ=0`.

Setting `h²=−λ` recovers `λ±=2K/3 ± √(K²/9+2μ²Ks²/3)`.
Only `0<K<2μ²s²` has a positive real pole. At equality with K positive
the double zero permits linear growth. At K zero the original curl
equations keep uniform skew constant, including zero.

For `r=h²>0` the pole condition gives the sharp bound

    2μ² ≥ 2μ²s² = K + 4r + 3r²/K ≥ (4+2√3)r.

Equality requires transverse propagation and `K=√3 r`, giving
`γ_max²=(2−√3)μ²` and `k_max²=(2√3−3)μ²` without differentiating
the dispersion branches. This selects a scale only at fixed tilt.

At `s=1` the unit σ rate seed gives `y_t(0)=1`, all other coupled
data zero. Elimination gives `B̃(h)=−3μK/D(h)`. Its large-h term
`−μK/h⁴` gives `−μKt³/6`; its residue at γ is
`−μK/[2γ(λ+−λ−)]`. Factoring D gives exactly the sine minus hyperbolic
sine response in AT188. Reversing μ reverses B. Equal φ and σ data
instead kill the wedge for the full zero-field history by uniqueness.

### Compact transfer and limits

The cutoff χ gradient has magnitude at most
`|g|(‖ζ‖∞+2‖∇ζ‖∞)`, independent of L. Take this below 1/4.
The other two spatial gradients vanish initially, so even the cut-off
rate gives exact zero charge and compatible field data. At zero seed,
χ alone evolves nontrivially; dilation preserves its first derivatives
and rescales its source-free equation by `1/L`. A strict unit-profile
existence interval thus covers T for sufficiently large L. Take `L>T`
and the rate cutoff one on the launch ball of radius L. The unit cone
then protects the detector, including the linear response, since the
background agrees with the affine solution throughout its past.

For fixed T,L use first-order state differences from the exterior bath.
On the smooth background interval, strict margins and continuous
dependence give a common interval for small seeds. For integer `m≥4`,
smooth data allow uniform Hᵐ bounds there. Differentiating the system
once costs one spatial derivative through the varying coefficients;
twice gives terms such as `U_δ ∇U_δ` (subscripts denote derivatives).
The differentiated energy estimates close successively in Hᵐ⁻¹ and
Hᵐ⁻², the latter embedding into continuous functions in three dimensions.
Thus Taylor's remainder at the event is bounded by `C δ²` as stated.
For gain G choose T with `|B(T)|>2G`, then `0<|δ|` within this
neighborhood with `C|δ|<G`. Neither C nor the neighborhood is uniform
as T increases.

Finally the [AT187](AMT-NULL-PUMP-CORE.md) cost persists beyond launch.
At zero seed the ball of radius `L−t` still has `D_v=|g|`. Hence

    mean_[0,T] Λ ≥ C_S (4π/3)^(1/3) |μ| (L−T/2).

For each fixed experiment continuity gives the same lower bound up to
`o(1)` as the seed tends to zero, by restricting to those balls.
The mean positive excess is at least the mean minus `β/512`. Even
when the other smallness conditions hold, many fastest e-folds require
large `|μ|T`, so the small-excess residence estimate cannot rule out
this experiment. Large excess itself predicts no trapping.
