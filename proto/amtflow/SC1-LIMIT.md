# SC-1 + R1 · can a nonperiodic lump persist?

**Uniformly regular, nondegenerate mechanical structures cannot persist at
fixed amplitude, even if they never repeat and their centers escape.**
This extends [the recurrence exclusion](SC1-RECURRENCE.md). It is conditional
on a global smooth solution of **our proposed R1 law**, not a proof of
global regularity or a conclusion about AMT in general.

The energy hypothesis is just finite **initial** relative energy. There
is no need to assume compactness of the full orbit,
bound derivatives of the label gauge, or assume heat has a smooth limit.
Static heat remains an exact possibility. Neither the total mechanical
energy at infinity nor a decay rate is determined.

## 1. Hypotheses and conclusions

Use the [intact R1 equations](SC1-RELAX.md#2-state-and-algebraic-rates)
on `t≥0`, all of flat three-space, unforced, without boundaries, shocks,
vacuum, external exchange or heat conduction. Assume a classical solution
in their state domain, compatible gradients, `m=1/2` or `1`, the stated
positive `α<1/4` and constant finite `τ>0`. Lab units `c=1`, signature
`−+++`. Put `u=(Γ,q)` (four-velocity), `U=(1,0)`, `z=u−U`. Use the
cold resting medium at density one as the subtraction state. Define

    n = sΓ−1,       H = sχΓ,        J = T−T₀,
    R = J⁰⁰−(m+1)n,                 F = J^{i0}−(m+1)s qᵢ.

Assume `E₀=∫R(0)<∞`. No separate integrability or neutrality of `n` or
bare energy deviation is required. Without any late-time compactness,
`∫R(t)=E₀` and `∫₀^∞∫Q ≤ E₀−∫H(0)` (§2).

For **velocity and shear decay**, assume additionally on some late half-line:

* `s≥s_*>0` uniformly;
* for **every** `t_j→∞` and arbitrary `x_j`, the translates
  `u(t_j+t,x_j+x)` admit a subsequence converging in `C¹` on every
  compact spacetime set. A uniform spacetime `C^{1,β}` bound for some
  `β>0` suffices. This includes bounds on `u` and its first derivatives:
  otherwise translate a sequence of violations to the origin.

Then, uniformly over space as `t→∞`,

    u→U,    ∂u→0,    B_el→I,    Φ→0,    Q/s²→0.

Here `B_el` is the intrinsic elastic distortion in the instantaneously
resting frame, not the raw body metric. In this tier `s²` tends to one in
distributions on every translated fixed spacetime window. Do not infer
pointwise pressure convergence from this weak statement.

If also the translates of `s` are locally precompact in `C⁰` (e.g.
uniformly bounded and uniformly Hölder in spacetime), then uniformly

    s→1,   n→0,   Q→0,   S→I/2,   elastic shear stress→0.

`S` is rest-frame momentum flux. The nonthermal terms in `R` vanish
uniformly and `∫_{B_L(x)}(R−H)→0` uniformly in `x` for each fixed `L`.
Thermal inertia can be unbounded pointwise; it is controlled in integral.
Heat limits on translated windows are static, but a unique final profile
is not proved (§6).

## 2. Close the global budgets from initial data

Write `B=B_el`, `D_b=dev B`, `b=tr B=3+2Φ`, `μ=αs²`, `r=Γ−1`,
`C_q=I+qqᵀ/(Γ+1)`. The rest basis is chosen by the rotation-free boost,
so `‖C_q‖op=Γ`. The [relative energy identity](SC1-RECURRENCE.md#4-lab-budgets-without-assuming-label-compensation)
and the same boost of the spatial flux give

    A₀ = HΓ + n²/2 + msΓr,
    R = A₀ + s²|q|²/2 + μ[Φ + 2Φ|q|² − qᵀD_b q],
    F = (msr + H + sn)q + μ(2ΦΓq − C_q D_b q).

The three positive eigenvalues of `B` multiply to one. Hence
`λ_max(D_b)≤2b/3`, and `tr(B²)≤b²−6` by AM–GM on the pair products.
Consequently

    ‖D_b‖² ≤ ‖B−I‖² ≤ 4Φ(Φ+2),
    R ≥ A₀ + (1/2−2α)s²|q|² + (2/3)μΦΓ².

The norms of `D_b` and `B−I` here are Frobenius. For the flux use
`|q|≤Γ`, `s|n||q|≤(n²+s²|q|²)/2` and
`2√(2Φ) Γ|q|≤2ΦΓ²+|q|²`. Thus

    |F| ≤ A₀ + (1/2+α)s²|q|² + 6μΦΓ² ≤ c_* R,
    c_* = max(9, (1/2+α)/(1/2−2α)).

This is a coarse **flux bound**, not a characteristic speed. In particular
it does not repair any causality failure. Local conservation gives
`∂t R+div F=0`. Integrating over balls shrinking at `c_*` from radius
`L+c_*t` to `L` bounds the final integral by the initial enlarged one.
Expanding balls give the reverse inequality with enlarged final radius.
Send `L→∞` to obtain equality on every finite slab. This uses only local
smoothness and initial finiteness, not a flux assumption at infinity.

Similarly `∂t H+div(H q/Γ)=Q≥0` and `|H q/Γ|≤H≤R`. A spatial cutoff
of radius `L` costs at most `const · t E₀/L` on a fixed slab. Monotone
cutoffs therefore give

    ∫H(t) = ∫H(0) + ∫₀ᵗ∫Q ≤ E₀.

No incoming or outgoing heat term at infinity survives on finite slabs.
In an open window heat can leave; a bound on window heat alone does not
control production. The total above is over all space.

## 3. Translate to late times without compactifying the memory

Take any sequence as in §1. After extraction the velocity limit `u∞` is
defined on all of Minkowski space: every fixed backward time is available
eventually. For every fixed time window the production integral of the
translated sequence, even over **all** space, tends to zero by the time
tail of §2. Since `Q=αs²‖D_b‖²/(2τ)`, the lower density bound gives
`D_b→0` in local spacetime L². As `λ_min(B)≤1≤b/3`,
`(b/3−1)²≤‖D_b‖²`, hence `‖B−I‖²≤4‖D_b‖²`.

To pass from distortion to strain **rate** one needs an equation, not a
pointwise identification. Here is its intrinsic form, derived on read
from R1. Use `η` for the spacetime metric, `h=Ψη⁻¹Ψᵀ`, `D=u·∂`,
`A^μ_ν=∂νu^μ`, `a=Au`, `θ=tr A`. Define

    X = η⁻¹ Ψᵀ h⁻¹,    Π = I+u u♭ = XΨ,    M = Π A + u a♭,
    B₄ = s^(2/3) X γ⁻¹ Xᵀ,                  b = tr(B₄ η).

`B₄` is spatial with both indices up, with rest block `B`. Differentiate
`ΨX=I` and `u♭X=0` using `DΨ=−ΨA` to obtain `DX=MX`. Differentiating
`B₄` with `D log s=−θ` and the R1 memory rate gives

    D B₄ = M B₄ + B₄ Mᵀ − (2/3)θ B₄ + (b B₄/3 − B₄ η B₄)/τ.       (1)

No label or memory coordinates need converge. Bounded boosts transfer
the L² convergence to `B₄→η⁻¹+u∞u∞ᵀ` locally. All quadratic terms in (1)
pass in L¹; use `D B₄=∂μ(u^μ B₄)−θ B₄` on the left. In the instantaneous
rest frame of the limit, the spatial block of the derivative of
`η⁻¹+u∞u∞ᵀ` is zero. The spatial right side is twice the symmetric
trace-free velocity gradient `Σ∞`. Thus `Σ∞=0` everywhere. This avoids
assuming strong compactness of the original strains or heat.

## 4. Entire shear-free limits have no motion

In this section drop the infinity subscript. The lower bound on `s` and
§2 give `sup_t∫|z|²≤M₀=2E₀/[(1/2−2α)s_*²]` by Fatou at each time,
since `r²≤|q|²`. No uniform pointwise far-field limit is needed.

Apply the [kinematic divergence identity](SC1-RECURRENCE.md#3-a-second-divergence-excludes-both-expansion-and-rotation)
with `φ=f(t/T)g(x/L)` where smooth cutoffs are one on the unit interval
or ball, supported within twice that size. The identity holds for `C¹`
velocity by local mollification of its polynomial divergence form before
using the unit-vector decomposition. The compact time support removes
both endpoint terms. With `Ω` the rest-frame antisymmetric gradient,

    ∫ φ²(θ²/3+‖Ω‖²)
      ≤ ∫ [12(z·∂φ)² + |z^μ z^ν ∂μ∂ν(φ²)|]
      ≤ const · M₀ T (T⁻² + L⁻² + (TL)⁻¹).

First let `L→∞` at fixed `T`, then `T→∞`. Every fixed compact spacetime
set has zero expansion and rotation. With `Σ=0`, this gives
`∂νu^μ=−a^μ u_ν`. Through any point, follow **any** straight spacetime
line with direction `d` orthogonal to `u` there. Along it `u·d` solves
`(u·d)′=−(a·d)(u·d)` and stays zero, so `u` is constant on that entire
orthogonal affine hyperplane. Two different future unit velocities would
give nonparallel hyperplanes, which intersect in full spacetime. Therefore
`u` is constant and the L² bound forces `u=U`.

This holds for every extracted sequence. Failure of uniform decay of
`|u−U|+|∂u|` would produce violating centers and times with just such a
subsequence, a contradiction. No recurrence or spatial tightness was used.

## 5. Upgrade the other mechanical observables

**Elastic distortion.** Trace (1) against `η`:

    Db = 2 Σ:B − ‖D_b‖²/τ ≤ 2‖Σ‖ b − (b−3)²/(9τ).

The shear rate now tends to zero uniformly. For any `ε>0`, eventually
`Db≤−(b−3)²/(18τ)` wherever `b≥3+ε`, since `(b−3)²/b` is increasing
there. The level cannot be crossed upwards. Along a trajectory staying
above it, `1/(b−3)` increases by at least `1/(18τ)` per proper time.
Thus after more than `18τ/ε` proper time every trajectory is below the
level, **even without an initial uniform upper bound for `b`**. Smooth
flow speed below one gives backward trajectories over finite lab slabs;
bounded late `Γ` converts the estimate to uniform lab time. Now
`‖B−I‖²≤4Φ(Φ+2)` gives the asserted uniform elastic limits.

**Density.** On translated compact slabs the integrals of `s²` are
bounded by `s≤1+|n|`. Thermal stress-energy is exactly `sχ u⊗u`;
its momentum density and spatial stress go to zero locally in L¹ by
`∫H≤E₀` and uniform velocity decay. Their derivatives need not converge
pointwise. The remaining momentum density tends to zero and the remaining
spatial stress differs from `s² I/2` by a term tending to zero locally
in L¹, by the boost formula, uniform distortion decay and the local
`s²` bound. Distributional momentum balance forces any weak measure limit
of translated `s²` to be spatially constant. It must be one: the inequality
`|s−1|≤|n|+r` gives a uniform L² bound, so the mean of `|s²−1|` over a ball
of radius `L` is `O(L⁻³/²+L⁻³)` uniformly in late time. Test against a
fixed compact time function and normalized smooth spatial averages, then
let `L→∞`. This also rules out a spatially constant time defect measure.

With the additional density compactness, every translated limit has
`s=1`, proving uniform convergence by the same contradiction argument.
The remaining conclusions follow from §2: on each fixed ball the thermal
part left in `R−H` is `Hr`, with integral at most `E₀ sup r`. One must
not infer pointwise decay of `Hr` from the integral bound alone.

## 6. What heat can retain

* `∫H` increases to some `H∞≤E₀`. On any fixed late time window, heat
  becomes stationary **in the weak sense**, uniformly in window position.
  For a bounded Lipschitz spatial test `f` and `t≤t′≤t+L`, the change
  in `∫fH` is bounded by
  `‖f‖∞ ∫_{t}^∞∫Q + L Lip(f) E₀ sup_{r≥t,x}|q/Γ|`. Both terms vanish.
  Spacetime measure limits of late translates are therefore time independent.
  The bound does not make changes over an unbounded sequence of windows
  summable.
* With the density bound above and below on a late half-line, the original
  label measure `sΓ dx` is uniformly comparable to volume and transported
  exactly. Along its flow `χ` is nondecreasing; the label integral of
  added heat after time `t` is at most `H∞−∫H(t)`. Thus `χ` converges
  along almost every label and in L¹ of that fixed label measure by
  monotone convergence. This does **not** fix the labels' final positions.
  It also gives uniform spatial absolute continuity of late heat masses:
  pull a small set back to the fixed label slice and bound its heat by
  the integral of the limiting label function over the same label mass.
* A finite heat mass cannot escape **ballistically**: for each `δ>0`,
  `∫_{|x|>δt} H(t)→0`. Choose a late starting time with speed below
  `δ/2` and arbitrarily little production remaining. The already stored
  mass outside a sufficiently large fixed ball is arbitrarily small.
  Material starting inside it cannot reach `|x|>δt` for large `t`.
  Sublinear drift or rearrangement is not excluded. Arbitrary smooth
  integrable static heat spots are exact solutions at rest.
* `∫(R−H)→E₀−H∞` need not be shown zero by these estimates. An expanding
  density `k⁻³ f(x/k)` illustrates why a uniformly small local amplitude
  does not imply small global L¹ mass; it is **not** an R1 solution.
  No claim of scattering, total conversion into heat or universal lifetime.

## 7. What a counterexample would have to break

Within this smooth isolated law and finite initial budget, a sequence of
fixed-amplitude velocity or intrinsic distortion peaks at arbitrarily late
times requires failure of the late density lower bound or translated `C¹`
velocity compactness. Density peaks alone could also evade the additional
`C⁰` density compactness. These are necessary alternatives, not examples
of persistence. Concentration of derivatives, increasingly fine scales,
unbounded boosts or dilution cannot be excluded by the initial energy
alone. Infinite reservoirs, open-window losses, boundary work, contact,
weak defects and modified storage or relaxation laws must be audited anew.
This argument gives no continuation through a singularity.

## Exact controls

Freeze `061a9aa`; [checker](shatter/sc1_limit_check.py) `7726851`;
[receipt](shatter/sc1_limit.jsonl). On tosh, 2026-12-12, exit 0: 144
rational jets, six cutoff scale pairs and three spreading scales. These
check identities and inequalities, not the compactness hypotheses.

```sh
tools/ilk-remote --lane amt-recurrence --no-merge tosh -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/sc1_limit_check.py
```

**Draft for Binyamin, unsent.** In our smooth intact closure a bounded,
regular flow cannot keep a fixed-amplitude vortex even if its shape never
repeats. Heat may remain. Does the intended mechanism require a new state,
an interface, or a different way to exchange the lost shear energy?

## Preregistration · 2026-12-12

Analytic extension of [SC1-RECURRENCE](SC1-RECURRENCE.md) for the same
smooth intact unforced [R1 law](SC1-RELAX.md). Not a campaign.

* From uniformly bounded total relative energy and the heat balance, test
  finiteness of all future production. Try proving the energy bound directly
  from finite initial data by controlling the relative flux in expanding
  domains. Do not assume finite raw label excess or separate raw energy.
* Translate about arbitrary late spacetime points. For regular nondegenerate
  limits, force zero shear rate with the production tail, then use the
  squared cutoff first in space and then in time to classify entire limits.
  Test how little compactness suffices: try compactness only of velocity
  in local C¹ and density in local C⁰, with no smooth-limit assumption on
  the label gauge, memory or heat. Separate uniform decay, integrated
  mechanical energy, residual heat and drift. No decay-rate or smooth
  global-existence inference.
* Before executable tests: require exact rational agreement of the
  spatial elastic tensor transport with compatible boosted label jets,
  including relaxation and acceleration; check the trace damping, stress
  flux, determinant-one inequalities and relative-energy flux estimates
  for both masses, boosts, strong distortion, dilution and hot states.
  Check the mixed cutoff derivative scaling and a spreading counterexample
  to inferring global norm decay from local convergence. Preserve failures.
  Algebraic controls only; the spacetime argument is on paper.
