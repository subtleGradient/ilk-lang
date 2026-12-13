# CS7 review: how late can the work arrive?

## Analytic freeze

Audit [CS7 at `12b3953`](AST-CUBIC-APERTURE.md) for smooth solutions
on its closed cone, in the far-rest lab frame of flat η, `c=1`. Use
the proposed [bounded C3 exchange](AST-CUBIC.md) and [R1](SC1-RELAX.md)
only, with the stated small material domain, either mass, positive
relaxation time and purely mechanical forcing. Reject the estimate
if the boost leaves a linear velocity flux, shear or heat can reverse
the null boundary sign, or conversion needs a bound on absolute
local energy change. Test an extension against zero input and work
delayed until the last interval. This is a conditional inequality,
not [relativistic admission](../../.tasks/task-shatter-relativity.md)
or evidence that solutions stay in the domain.

## Verdict: passes

**Relative current.** With CS7 notation let `L=I+qqᵀ/(Γ+1)`,
`b=s²/2+p_e Φ`, `e=(m+χ)s+b+H`, `P=b+sH_s−H`.
The rest spatial stress is `P I−p_e Z`. The time row of the boost
is `(Γ,qᵀ)` and `Lq=Γq`. Thus the exact material current after
both subtractions is

    D_m = e − (m+1/2) + (e+P)|q|² − p_e qᵀZq
          − w(sΓ−1) − sχΓ,
    J_m = [Γ(e+P)−ws−sχ]q − p_e LZq.

Indeed `e+P=s(m+χ+s+H_s)+2p_e Φ`. At zero velocity the density
reduces to `δ²/2+H+p_e Φ`; the isotropic cold flux coefficient is
`s[Γ(δ+H_s)+w(Γ−1)]+2Γp_e Φ`. This verifies both minus signs on
the shear terms and cancellation of the background enthalpy flux.
Heat leaves `sχ(Γ−1)(Γ,q)`, future causal even without an upper
bound on χ. The removed heat current has divergence
`R_loss=p_e tr(Z²)/(2τ)` by label conservation and R1; there is
no extra Γ in this spacetime divergence.

**Bounds.** For `a=0.01`, the interaction costs at most
`(a/3+a²/4)δ²` and `|H_s|≤(a+a²)|δ|`. The cold kinetic coefficient
after shear is bounded below by
`0.99(0.75−a−0.000101)−0.2(1.01)²/137 > 0.72`.
The three nonshear flux coefficients are bounded respectively by
`1.01·1.00005·1.0101`, `1.01·2a/2`, `2·1.00005a`,
below CS7's rounded bounds. For the shear flux `‖L‖=Γ` and

    ‖Z‖op² ≤ |B_el−I|_F² ≤ 2(1.1)² Σ_i (λ_i−1−log λ_i) = 4.84 Φ.

The second inequality uses the curvature minimum on the spectral
interval and the equality uses unit determinant. With `p_e≤1.01²/137`
the total Young cost is below `0.556 |q|²`. In fact the margins give
`D_m−|J_m| ≥ 0.164 |q|²+0.479 p_e Φ` before counting heat's surplus.
The trace is at most 3.3, inside the bounded C3 acoustic test.

**Signs and clock.** For canonical fields `J_f=−Σ_i U̇_i ∇U_i`
and `ρ_f≥|J_f|` by the [potential bound](AST-CHARGE.md). With
`A=ρ_f+D_m`, `J=J_f+J_m`, write `B(t)=∫_{C_t} A`. Outward normal
`n` and boundary speed `−1` give

    B′ = ∫_{C_t}(v·f_sp−R_loss) − ∫_{∂C_t}(A+J·n),
    E′ = −∫_{C_t} U̇·H_U − ∫_{∂C_t}(ρ_f+J_f·n).

An inward luminal flux cancels the swept term; an outward one adds
to it. Material exchange has the opposite sign to scalar exchange
because `∂⁰U=−U̇`. Only the upper derivative estimate survives.
Putting `k(t)=d²√(1/9+d²/16)/√(2·0.496)`, the cosine sources give
`‖H_U‖₂≤√2 k √(B−E)` on the slice, hence
`E′≤2k√[E(B−E)]`. For constant `W≥B` this yields
`(arcsin √(E/W))′≤k` on interior levels. Integrate from the last
lower crossing to the first higher crossing and take endpoint limits.
This verifies the half-budget time `π/(4 k_max)` for zero initial
fields. Time is lab time, with neither parcel dilation nor an
assumption of monotone capture.

## Stronger prelaunch test: prefix work and remaining time

Keep each center's own cone. Let `F≥|f_sp|` be prescribed, and take
`B₀≥B(0)`. Two nondecreasing upper bounds for `B(t)` follow:

    W₁(t) = B₀ + a ∫₀ᵗ ‖F‖_{L¹(C_s)} ds,
    W₂(t) = [√B₀ + (1/(2√0.72)) ∫₀ᵗ ‖F‖_{L²(C_s)} ds]².

The first is CS7 on a prefix. For the second, `|v|≤|q|` and kinetic
coercivity give `B′≤‖F‖₂√(B/0.72)` by Cauchy–Schwarz. Integrate
on each positive component of B and use continuity at zero. Thus
weak forcing from rest costs at most quadratically in force amplitude
for fixed support and duration. Use `W=min(W₁,W₂)` or just `W₁`
if the second norm is unavailable.

For any partition `0=t₀<…<t_N=T` start with `Y₀=E(0)` and put
`W_i^*=W(t_i)`, `θ_i=∫_{t_{i−1}}^{t_i} k_max dt`, where `k_max`
uses `d=a` or a tighter proven envelope. For positive `W_i^*` set

    Y_i = W_i^* sin²(min{π/2, arcsin √(Y_{i−1}/W_i^*) + θ_i}).

For zero budget set `Y_i=0` by coercivity. Then `E(T)≤Y_N` by
the interior-level argument on each interval and monotonicity in
the starting energy. The π/2 branch simply returns the full budget
once the time inequality is vacuous. Refinement cannot weaken the
bound: at fixed starting energy increasing W increases the growth
rate `2√[E(W−E)]` per unit angle and the saturation level (equivalently
it decreases the angle needed between any two fixed levels). At
equal W successive angles just add up to saturation.

In particular with zero initial budget and no force until `T−h`,
a cut there gives `E(T)≤W(T) sin²(min{π/2,k_max h})` for constant
`k_max`, even if the full duration would allow complete conversion.
For uniformly bounded slice `L²` force this is `O(h⁴)` as `h→0`:
two powers from supplying work and two from conversion. With no
input the bound is exactly zero. Taking the supremum of `Y_N` over
centers tests a common terminal lab-ball request; no moving center,
binding law or continuation past a domain exit is implied.
