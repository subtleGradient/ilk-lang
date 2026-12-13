# Can q soften just the incremental energy?

2026-12-12 · [Freeze `90df768`](../../.tasks/task-shatter-response.md) ·
[Exact checks](shatter/sc1_response_check.py) · **OURS, local exclusion**

**Subtracting the reference tangent buys stability at one state, not
in a neighbourhood.** At arbitrarily small uniform compression the
[exchange proof](SC1-EXCHANGE.md) already rejects either sign of a
linear coupling to the cold increment. Even turning off the first
response to load does not suffice: for an independent plane mode, causal
fronts require concavity in slip rate, whereas a local static energy
minimum requires the same function to lie above its unloaded value.
Together these force zero response locally. The latter test adds a
stability assumption; it is not a linear instability theorem.

## Three readings and their costs

Use [E4's source pins and frame conventions](SC1-E4.md), signature
`−+++`, `c=ρ_τ=n₀=1`, `P_c=1/2`, `α=1/137` for checks. All three
readings need a material law and normalization `w₀=m+1=3/2 or 2`.
Where used, [R1](SC1-RELAX.md) needs a natural metric, specific heat
content χ and proper relaxation time τ. None of these readings follows
uniquely from AMT.

* **Common state:** [cold E4](SC1-E4.md#2-necessary-cold-law-and-its-limits)
  derives `q_*` from deformation and memory, with a changed cold energy.
  Varying q independently at fixed deformation and memory is undefined.
  No extra reservoir; no identification with PP slip or with retained heat.
* **Observable only:** [E1 C0](SC1-E1.md) reads PP q given the frame and
  channel split. Zero derivative of material stress and stiffness with
  respect to this reading; no energy assigned to q. This gives neither
  the split from material data nor CM loaded feedback.
* **Reciprocal:** add independent plane field λ and its initial rate,
  fixed polarization and physical frame, [AC-W2](AMT-WAVE-CURRENT.md)
  normalization and PP time unit `t_p`. Choose the following interaction,
  not a fitted scale. The nonlinear challenge below allows an entire
  unknown function instead. A prescribed frame is a physical input;
  the test does not derive a dynamical frame or spin current.

## Signed response before testing propagation

Measure time in `t_p`, length in `c t_p`. In the physical frame with
unit time axis b and longitudinal space axis n, set `V=b·∂λ`, `B=n·∂λ`,
`L=(V²+λ²)/α=1−q`, `g=P_c α`. Other PP loads absent, `0≤L<1`.
λ is the amplitude along a fixed transverse polarization. Transform
both axes and the derivative under joint boosts; V and B are contractions,
not new coordinate components. Proper s, shape Φ and χ are scalars.
Changing b alone is a different experiment.

    D = (s−1)²/2 + α s² Φ,         a = 1−σ L,    σ=+1,−1 (0 control)
    e = w₀ s − P_c + sχ + aD,     ℒ = g(V²−B²)/2 − e.

The subtraction cancels value and first **physical strain** variation
at rest (`Φ` starts quadratically, `D_Φ` is not zero). This is the
original SC-1 at zero load. Count the background once. At material
rest in b axes, Legendre transformation gives

    H = e|L=0 + g(V²+B²)/2 + σD(V²−λ²)/α.

Indeed `π_λ=(g+2σD/α)V`; simply adding free-wave energy to e misses
`2σDV²/α`. There is no extra `P_c L` account. For fixed shape, heat
per label and channel jet, the mean momentum flux and coefficients are

    P = (s∂s−1)D = (s²−1)/2 + α s² Φ,      p = P_c + aP,
    K = s² e_ss = a s²(1+2αΦ),              μ = e_Φ = a α s².

Here μ multiplies `−dev B_el` in spatial momentum flux; these coefficients
are not the full anisotropic symbol. The reciprocal identities are

    e_L = −σD,       p_L = (s∂s−1)e_L = −σP,      K_L = s²∂ss e_L,
    ∂s π_λ = 2σV D_s/α = −∂V e_s,               ∂Φ π_λ = −∂V μ.

Thus zero reaction at reference does not imply zero stiffness derivative.
With R1's metric rate, `s D_uχ = μ tr[(dev Y)²]/(2τ)` cancels the memory
power (`D_u` is the material derivative). At fixed L the stored shear
release is `a α s²(Φ_i−Φ)` at held s and deformation. At varying L
the material balance still needs `−e_L ∂ν L` in mixed-index divergence.
Indeed the λ equation is
`∂t[(g+2σD/α)V]−g∂x B=2σDλ/α`. The channel current in the same
convention is `J^μ_ν=−ℒ_{λ,μ} ∂νλ + δ^μ_ν g(V²−B²)/2`, where
`ℒ_{λ,μ}` means differentiation with respect to `∂μλ`. Its divergence
on that equation is `e_L ∂ν L` by commuting derivatives. The material
part uses R1 projected momentum with that opposite source. Translation
balance alone does not prove a symmetric total stress or causality.

**Matched probe.** Take `h=α/2`, `V=λ=B=0`, hence PP `q=1`. Subtract
`w₀s−P_c` for comparing energy. Simple shear by transverse vector
`h(11,4)` has `2Φ=137h²`. All rows cost `h²/2` per proper volume.

| State | D | p−P_c | K | μ |
|---|---:|---:|---:|---:|
| `s=1+h`, cold isotropic | h²/2 | h+h²/2 | (1+h)² | α(1+h)² |
| `s=1`, cold shear | h²/2 | h²/2 | 1+h² | α |
| `s=1`, relaxed, `χ=h²/2` | 0 | 0 | 1 | α |

The last row is also the held-shear relaxation endpoint. Heat increases
inertia by `sχ`, not K. The first two give identical channel inertia
increments but distinct pressure responses; heat gives none. At equal
nonzero imposed L the pressure offsets and both coefficients scale by a.
These are instantaneous comparisons, not claims that a shear stays
stationary under R1. Matching `q_*` instead is a different constraint:
in cold E4, `q_*=1` excludes either cold deformation near rest.

## Why the previous proof applies

Uniform relaxed compression at rest with null channel is itself a
solution (constant stress, zero R1 rates). No imposed time-dependent
coefficient is needed. Here `δL=0` to first order and the mixed
material–channel Hessian vanishes even though `D_s≠0`. The pure λ
perturbation is an independent block. With `A=g+2σD/α` it obeys

    A ω² = g k² − 2σD/α.

For `σ=+1`, D positive gives growing long waves despite a hyperbolic
principal part. For `σ=−1`, `0<D<P_c α²/2` gives a superluminal front,
equality loses the time coefficient, and larger D gives negative
inertia and imaginary high-frequency speeds. A joint boost cannot
turn a spacelike front tangent into a causal one. At `s=1±h`, the
inertia ratios `A/g` are `1±1/2` for `h=α/2` and `1±2` for `h=α`
(sign set by σ). Both masses admit small isotropic strains with
`0<αs²<(1+4α/3)s²<s(m+s)`; the fault need not be in the material
cone. R1 leaves this channel block untouched. Shear gives the same
instantaneous coefficients at matched D; a growth rate over arbitrarily
long times cannot be inferred by freezing relaxing shear.

Thus the old sign argument excludes any nonzero first load slope on
such stationary backgrounds, whatever its strain dependence. It did
not test a zero slope there or prove growth on nonstationary backgrounds.

## Can an arbitrarily flat interaction escape?

Replace `−σLD` in **e** by `F(y,L)` with `F(y,0)=0`, y the material
variables, twice continuously differentiable. Fix y. Assume independent
small plane jets, the same free kinetic and gradient terms, no additional
derivative couplings, and a variational frozen principal pencil on
compatible independent modes with positive kinetic matrix. R1 algebraic
transport may be frozen for nonzero rest speeds. Require these tests
in a neighbourhood, not just on one trajectory:

1. At `λ=B=0`, `V=v`, put `f(v)=F(y,v²/α)`. The pure channel entry
   of the action principal matrix at unit phase speed is
   `(g−f″)−g=−f″`. It must be nonnegative. Otherwise the symmetric
   matrix has a negative direction there and is positive definite at
   sufficiently large speed by kinetic positivity. Continuity forces
   a characteristic above light speed **even with mixed blocks**.
   This uses the real symmetric second-order symbol, not a sign test
   on a nonsymmetric first-order evolution matrix.
2. Consequently `f″≤0` throughout a small rate interval. Evenness gives
   `f′(0)=0`, hence `f(v)≤0`. But at `V=B=0`, `λ=v`, the static energy
   change at fixed y is **the same f(v)**. A local minimum requires
   `f(v)≥0` for all sufficiently small v. Hence F vanishes there,
   without assuming a first nonzero Taylor coefficient.

This is a pointwise-in-y exclusion, uniform on a common test interval
if imposed there. Static comparison allows homogeneous offsets (or
arbitrarily large plateaux); it assumes those are physical, not gauge
or constrained by a global charge. If a strained state is allowed to
lower its energy by ordering, negative F need not be forbidden by that
criterion. A higher-order decrease need not show linear growth.
Constrained common states, changed free cones, independent gradient
terms, or non-action exchange require new tests. In particular this
does not rule out all ways of coupling incremental energy.

## Controls and replay

For the unloaded frozen plane pulse let `k=α/w₀`, `d` the transverse
profile derivative. In [E4's travelling flux](SC1-E4.md#4-the-four-domain-tests)
the change from `μ_s=0` adds `μ_s Φ=μ_s d²/2` to mean pressure at
second order. Thus `B_U=(−k/2−α/6−2αk/3+μ_s/2)/(1+α/3)` and the
proper bound density coefficient is `−B_U−k/2`. It is negative for
[SC-1](SC1-DOMAIN.md) (`μ_s=2α`), positive for cold E4. These check
the constitutive distinction, not a measurement of PP feedback.

```sh
tools/ilk-remote --lane amt-response --no-merge cake -- nice -n 15 python3 -B -O proto/amtflow/shatter/sc1_response_check.py -v
```

2026-12-12 · cake · **5/5 OK** first run. Exact rational action
differences, matched states and mixed derivatives, heat endpoint,
Legendre versus wrong ledger, joint frame contractions, interpolation
of both signs of `L¹…L⁴`, and pulse signs for both masses. The general
cone argument is analytic. No time integration or physical observation.

**Draft for Binyamin (unsent):** We tested whether the load-dependent
moduli could apply only to energy above the tangent at rest. On our
independent plane-wave reading, even tiny compression gives either
growing long waves or an acausal response. We may be treating λ as
independent when it is constrained. Can the slip rate and a static
rotation amplitude be prepared separately at the same compression,
and should both enter the same local modulus?
