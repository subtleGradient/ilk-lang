# Can successive acoustic foci exhaust the integrated slope budget?

## Analytic freeze · after `899d3ee6a66300913c2db27a1f54a9eab289a2fa`

OURS. Use [CT4](AST-CUBIC-REGULARITY.md) at zero scalar background,
both masses, fixed positive finite proper relaxation time, same
[bounded sine law](AST-CUBIC.md), flat bath slices on R³, no drive.
For each fixed `0<T<∞` and fixed small ε test whether
[CT5](AST-CUBIC-SPIKES.md)'s `∫₀ᵀ(‖∇δ‖∞−ε)₊ dt` can diverge along
smooth solutions with vanishing initial energy and CT4 first gradients,
uniformly vanishing amplitudes and `‖∇Z‖₃`. Predict yes via spatially
independent, successively timed shells. Require quantitative control
of the full nonlinear evolution through T including outgoing tails;
a linear train, necessary derivative cost or assumed continuation
does not count. Separate family bounds from actual singularities.
Analytic only; no [physical admission](../../.tasks/task-shatter-relativity.md)
or campaigns.

## Result · yes, even with vanishing amplitudes

After freeze `844bb9c`. The spatial supremum can visit a different
shell every time. Each shell spends very little of its own integrated
Lipschitz budget, including **after** focus. The integral of the
spatial maximum nevertheless diverges. This is a family on the whole
space; no common bound on the diameter of the initial support is imposed.

### One shell on the entire interval

Use the [CT4 data and notation](AST-CUBIC-REGULARITY.md#2-realize-it-in-the-exact-equations)
with these changes:

    0<h≪1,   b=h^(9/10),   t=hr,   x=hy,
    t_* ∈ [T/3,2T/3],      N=t_*/h,     0≤r≤T/h.

Use the same fixed F, prescribing the undamped wave backwards only
to choose the initial labels and rates. Constants below are uniform
in `t_*` and h, but may depend on T and the fixed law. The scaled
first-order difference W divided by b comprises

* E: label gradient perturbation and label rate;
* M: determinant-one body metric coordinates centered at I and heat;
* S: scalar and its physical first derivatives.

Initially `M=S=0`. The shell formula or wave energy gives bounded
`H^k` and `Ḣ⁻¹` norms of W for `k=10` (indeed any fixed k):
the elastic data are second derivatives of the wave potential,
and one inverse derivative still leaves a wave energy bound.
All norms until rescaling are in y. We prove

    sup ‖W‖_{H^k} ≤ C_T,       ∫ ‖W‖_{W^{1,∞}} dr ≤ C_T h^(−3/4).

In particular the lab integrated first derivatives of this single
perturbation cost at most `C_T b h^(−3/4)=o(1)`. A fixed-N Cauchy
estimate with an unspecified constant would not prove this.

#### Energy and the constant tangent

Write `p=‖W‖_{W^{1,∞}}`. Bootstrap `‖W‖_{H^k}≤K` and
`∫p dr≤h^(−17/20)` on any prefix. The quasilinear energy bound is

    ‖W(r)‖_{H^k} ≤ C ‖W(0)‖_{H^k} exp(C∫₀ʳ(h+b p) ds).

Here use the [smooth directional symmetrizer](AST-CHARGE-MECH-EXIT.md#L158)
with CT4's positive elastic Hessians, on a fixed small state ball.
For precision about the long time constant: the constant rest part
must cost **zero**. In the dyadic first-order energy estimate use
the rest Fourier symmetrizer exactly, adding the order-zero
paradifferential correction from its smooth state variation.
The correction is `O(b‖W‖∞)` in operator norm and positivity follows
by smallness. On high bands the order-one symmetric terms cancel;
composition and adjoint errors cost the spatial Lipschitz norm of
the variable symbols, `O(bp)` (one frequency derivative cancels
the order one). Time differentiation costs `O(b‖W_r‖∞)≤Cbp`.
The dyadic product remainders in square-summed `H^k` cost
`C(‖∇B‖∞‖W‖_{H^k}+‖B−B₀‖_{H^k}‖∇W‖∞)` for principal matrices B
with rest values B₀. On the bottom band keep only the exact rest
symmetrizer, treating the projected variable term by writing it as
a divergence minus the differentiated coefficient product. This
also costs `Cbp‖W‖_{H^k}`. Smooth algebraic sources vanishing at
rest cost `Ch‖W‖_{H^k}`. Thus no order-zero constant independent
of h and bp is exponentiated over `T/h`. Choose K larger than twice
the resulting bound for `∫bp≤1`, then h small.

Here is the tangent system with remainders; letters for linear
operators below denote fixed rest coefficients:

    E_r + A(D) E + C(D) M = F_E,
    M_r + v·∇M = h (J E + L M) + F_M,
    S_r + A_s(D) S = h L_s S + F_s.

`A,C,A_s` are homogeneous first order. Label compatibility keeps
each row of the gradient parallel to the Fourier direction. On
this subspace A has eigenvalues `±i c_L |ξ|, ±i c_T |ξ|`,
`c_T²=α/w`, with bounded smooth angular projections, by the
[elastic tangent](AST-CUBIC-REGULARITY.md#1-choose-the-gain-before-choosing-the-physical-scale).
C enters the rate equation only. There is no linear algebraic
elastic source: rest momentum is proportional to rate, and the
stress enters by divergence. The [R1 rates](SC1-RELAX.md) are
algebraic along material trajectories; `v=O(b|W|)`. Heat production
has no linear part. The scalar block has constant wave principal
part and no linear material source by [C3](AST-CUBIC.md).
Thus by Taylor expansion and product estimates

    ‖F_E‖_{H^{k−1}} ≤ C_K b p,
    ‖F_M‖_{H^{k−1}} + ‖F_s‖_{H^{k−1}} ≤ C_K h b.

These bounds retain the full nonlinear stress, opposite scalar
four-force and scalar sourcing, not an invariant zero field.
In particular `sup ‖S‖_{H^{k−1}}≤C_T b` by wave energy.

#### Control the nonpropagating part

First `sup ‖W‖_{Ḣ⁻¹}≤C_T(1+b/h)`. Indeed the rest principal
propagator is uniformly bounded by its symmetrizer. The linear
sources cost `Ch‖W‖_{Ḣ⁻¹}`; all nonlinearities including transport
cost `C_K b` in `Ḣ⁻¹` by `L^{6/5}↪Ḣ⁻¹`, pairing W in L³ with W or
its gradient in L². Apply Duhamel and Gronwall. This crude bound
is used only with an extra h.

Set `D_v=∂r+v·∇` and `M̃=M+h J A⁻¹ E`, with the inverse on the
compatible subspace away from frequency zero. It costs one inverse
derivative, justified by the preceding estimate. Then

    D_v M̃ = h (L−J A⁻¹ C) M + F_M
             + h J A⁻¹ F_E + h v·∇(J A⁻¹ E).

The last three terms together cost `C_K hb` in L² by the same
negative norm estimate and order-zero multiplier bounds. The
correction costs `C_T(h+b)` in L², including initially.
Transport energy costs `Cbp` in the exponent. Since `A⁻¹C` is
bounded, Gronwall yields

    sup ‖M‖₂ ≤ C_T(h+b),      sup ‖M‖_{H⁴} ≤ C_T b^(3/5)

by interpolation. Estimating the time integral of the absolute
linear strain source directly would miss this cancellation.

#### Close the long slab

Put `Y=E+A⁻¹C M`. Then `Y_r+A Y=F_E+A⁻¹C M_r`. The right side
has `L¹_r H^{k−1}` norm at most `C_K(T+b∫p)`, including advection.
The free three-dimensional wave estimate and Duhamel give

    ‖Y‖_{L⁴_r W^{1,∞}} ≤ C_T.

Indeed apply the nonendpoint `(4,4)` wave Strichartz estimate
(half a spatial derivative on half-wave data) to each projection
through two spatial derivatives, then `W^{2,4}↪W^{1,∞}`.
This uses only constant-speed waves, not a variable-coefficient
dispersive assertion. Hölder and the M and S bounds give

    ∫p dr ≤ C_T [h^(−3/4) + h⁻¹(b^(3/5)+b)] ≤ C'_T h^(−3/4).

This strictly improves the second bootstrap for small h. The
local smooth restart of CT4 therefore reaches T for every shell;
higher smoothness persists by the same tame estimate. The physical
state stays inside the strict material margins, with nonnegative
heat and light scalar fronts.

### The focus survives relaxation

The scaled solution differs from the **full constant linearization**
by `o(1)` in `L∞_r H^{k−1}`: Duhamel with its uniformly bounded
propagator (`≤C exp(Chr)`) costs `C_T(b∫p+b)`. To identify that
linearization at focus one cannot discard relaxation over T.

In the [linear density, momentum and shape balances](AST-CUBIC-LOSS.md#compensation-without-differentiating-a-scalar-coefficient)
write `u` for longitudinal velocity and `z` for the normal-normal
component of Z along the Fourier direction. For `ρ=|ξ|` the scaled
linear equations are

    δ_r=−iρu,   w u_r=iρ(−δ+αz),   z_r=(4/3)iρu−h z/τ.

The initial longitudinal wave has `z=−4δ/3`. The characteristic
polynomial is

    λ(λ²+c_L²ρ²)+(h/τ)(λ²+ρ²/w).

At every fixed `ρ>0` the two acoustic roots are
`±i c_Lρ−hκ+O_ρ(h²)`, `κ=(1−1/(w c_L²))/(2τ)>0`.
Their projections converge to the unrelaxed ones; the remaining
projection initially tends to zero since the data are in the
unrelaxed acoustic plane. Hence uniformly for `0≤r≤T/h` the linear
density equals `exp(−κhr) δ₁(r)` up to `o(1)` in H⁴. Indeed the
Fourier data are bounded by `Cρ²|F̂|` independently of the initial
phase N, and the linear energy bounds the propagator uniformly,
so dominated convergence applies even at low frequencies. Smooth
reconstruction of the nonlinear density adds `O_K(b)` in scaled
normalized H⁴. Thus for fixed `a>0` sufficiently small,

    ‖∇x δ(t)‖∞ ≥ c_T b/h    whenever |t−t_*|≤a h,

by CT4's unit gradient at y₀ and continuity of the translated
undamped profile. The constants are independent of the slot.

### Assemble the train

Place `n≍1/h` disjoint time slots of width `2ah` in the middle
third. Translate their initial centers in space by separations
greater than `6(T+1)`. Initial radii are at most `c_L T+h`.
Finite propagation with maximum speed one keeps the full disturbed
regions disjoint through T, even for scalar radiation. Glue to the
exact bath outside; this is local equality of solutions, not
superposition in an interacting region. Data are compact for each
h, compatible, with identity initial memory and zero heat.

* Initially the shell formula gives material `W^{1,∞}` size
  `O_T(b)` since `1/N=O_T(h)`. Total initial relative energy is
  `O_T(n h³ b²)` by the quadratic bath bound and the scaled L²
  estimate. It tends to zero and is conserved.
* Uniform amplitudes are `O_T(b)`. The full `‖∇x Z‖₃` is at most
  `C_T n^(1/3)b=o(1)` by scale invariance and disjoint supports.
* The slots give `∫₀ᵀ(‖∇δ‖∞−ε)₊ dt ≥ 2ahn(c_T b/h−ε) → ∞`.

High derivatives pay for this. For example the initial third
derivative L² norm of the label gradient is of order
`√n b h^(−3/2)` by the [CT4 shell bound](AST-CUBIC-REGULARITY.md#4-scope-and-controls).
More generally a sufficiently small full high Sobolev perturbation
on the initial slice would control the slope on this fixed interval
by local energy estimates. That necessary loss of smallness alone
would not supply examples; the long-slab argument above does.
There is no singular solution exhibited, no conclusion about a
single tracked core, and no contradiction of CT5 conditional on
its integrated budget.
