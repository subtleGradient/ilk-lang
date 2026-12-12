# AMT wave current: causal energy and momentum for transverse waves

2026-12-12 · Challenges [AC-W1](AMT-CHANNELS.md#proposed-ac-w1--smallest-free-wave-test)
in the [channel audit](AMT-CHANNELS.md) · [Module](shatter/amt_wave_current.py) ·
[Exact checks](shatter/amt_wave_current_check.py)

**Scope correction for combined models:** T1 below uses a standalone
vacuum background. Do not add it to SC-1. The [joint current audit](AMT-JOINT-CURRENT.md)
counts the material background once and derives a different causal bound.

**AC-W1's rejection holds for the current it tested, but it misidentifies
the cause.** The rejected current is a *perturbation* current that keeps
PP's linear skew column. No-go **N1** below shows that every such current
fails near rest, whatever its quadratic part. That linear column has zero
density and a solenoidal flux. It moves no energy across any closed face.
Add PP's own vacuum stress `Σ_vac = −P_c η` and the *total* current is
causal for every observer **iff** `κ ≥ P_c/2` (**T1**). AC-W1's
`κ = 2P_c/α³` passes that test. AC-W1 has three other defects:

* Its energy is not the work of any stress in the sources.
* On an admissible travelling wave it can exceed the whole capacity P_c.
* It inherits a ledger density that is not a conserved density (**N2**).

**PROPOSED AC-W2** keeps PP's linear current unchanged. It adds only the
quadratic current from that current's own work-energy theorem,
`κ = P_c/α`. It is a free-wave current in the q≈1 vacuum, not a material
law. The [resting-medium gate](AMT-CHANNELS.md#reproduction-and-gate)
stays closed.

## Scope and conventions

As in [AMT-CHANNELS](AMT-CHANNELS.md#from-fields-to-a-sample-and-back):

* Coordinates `(ct,x,y,z)`, η = diag(−1,1,1,1), a fixed metric-rest
  frame, constant `c, ρ, α, t_p`, `ℓ = c t_p`, `P_c = ρc²/2`.
* No background load: `v₀ = 0`, `L = 0`.
* Matrix orientation **σ = +1** ([C1](AMT-CHANNELS.md#c1--first-order-orientation)).
* First index transports, second index is the charge.

Write `e = αV/c` and `b = α t_p Ω` (`yz,zx,xy`), so `A₀ᵢ = −eᵢ` and
`Aᵢⱼ = −εᵢⱼₖ bₖ`. Then `∂μ A^μν = 0` and `dA = 0` read

    ∂₀e = −curl b,   ∂₀b = curl e,   div e = div b = 0.

The quadratic form used throughout is

    M^μν(A) = A^μα A^ν_α − η^μν (A:A)/4,
    M⁰⁰ = (e²+b²)/2,   M^i0 = M^0i = −(e×b)ᵢ.

A right mover along unit n has `b = −n×e`; a left mover has `b = +n×e`.
The [plane generator](shatter/amt_wave_current.py) uses
`β = ε·x`, `λ = p(z)+g(w)` and `z, w = (n·x ∓ ct)/ℓ`. It gives
`V = (g′−p′)ε` and `B = ℓ|Ω| = p′+g′`. For n = x̂ it reproduces the
audited [packet jets](shatter/amt_channels_check.py) exactly.

## Source and assumption ledger

Same pinned upstream and blob IDs as the
[channel audit](AMT-CHANNELS.md#source-and-assumption-ledger). The check
also asserts the quoted text on each cited line.

| Source | What we take | What we supply or decline |
|---|---|---|
| [PP 232](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L232) | `T = P_c(U−η)`; its skew part is the linear current `P_c A`. | Taken with weight 1. |
| [PP 1854](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1854) | `∂μ A^μi = 0` is "conservation of momentum". | Hence slip momentum `P_c A^0i/c = ρ_w V`, `ρ_w = P_c α/c² = αρ/2`, flux `Π_ji = P_c A^ji`. |
| [PP 191](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L191) | V is the rate of transverse displacement. | A traction does work at rate traction·V. |
| [PP 269](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L269) | `Σ_vac = −P_c η`, "isotropic tension of the manifold". | Supplied background. Counting it in the transported total is **our reading**. |
| [PP 131](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L131), [153–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L153) | P_c bounds static pressure plus all loads; a separate shear budget. | Used as a budget test. **N2** forbids using it as a density. |
| [PP 701](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701), [2264](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2264), [L6 5889–5904](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L5889) | Maxwell invariant `A:A`; Poynting `S^i ∝ A^0j A_j^i`; Lean proves that contraction. | No coefficient and no conservation statement. The check confirms the Lean sum is `M^x0`. |
| [CM 144](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L144), [152](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L152), [167](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L167) | `σ = K Tr ε + 2μ_s ε′`, `μ_s = 2Π_shear`; photon `ΔP_static = 0`, inertia `αρ`. | Twice PP's linear stress and inertia, same speed c. Kept only as a comparison. |
| [PP 435–506](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L435) | `ρ_dyn = ρ|v|²/(2c²)` vanishes at rest. | Not a wave inertia; never divided by. |

## Four currents, kept apart

* **Perturbation currents** vanish at rest in every frame. These are PP's
  `P_c(U−η)`, its skew part `J_lin = P_c A`, and the quadratic
  `J_w = κ M(A)`.
* **Supplied background** `Σ_vac`. It is Lorentz invariant, so boosted
  rest sees the same tensor, and it has no rest frame of its own.
* **Total, wave sector:** `J_tot = Σ_vac + P_c A + κ M(A)`. As in AC-W1,
  the symmetric current `P_c(S−η)` is replaced only in this free-wave test
  ([C2](AMT-CHANNELS.md#c2--the-symmetric-current-cannot-carry-the-changing-load)).
* **Wave versus material inertia.**
  * `ρ_w V` is linear in amplitude and oscillates. For a localized
    transverse packet it nets to zero: `∫Vᵢ = −∫xᵢ div V = 0`.
  * The wave pseudomomentum `κ M^0i/c` is quadratic and nets to a nonzero
    total. For a single mover it travels at c.
  * The other inertias in the sources are distinct and are not used:
    CM's trapped material `ρ`; PP's ledger per V², `ρ/α` (from
    `K V² = ρV²/(2α)`); CM's photon `αρ`; PP §5's `ρ_dyn`, which is zero
    at rest.

What the linear column does, exactly, on shell:

* Its energy density is `A⁰⁰ = 0`.
* Its energy flux is `F_lin = −P_c α V`, with `div F_lin = 0`.
* Its flux through every closed surface is zero at every instant. That
  includes moving faces, because there is no density to sweep. No
  control-volume energy budget can detect it.
* `F_lin = −c² g_lin` is antiparallel to its own momentum, so it has no
  convective reading. Nor is it the first-order work `−P_c V` that
  Σ_vac's tension would do on a medium moving at V.
* Where it belongs is therefore a localization question, and both
  readings below are causal.

## Exact results

### N1 — a perturbation current cannot keep a linear column

Assume a perturbation energy current (E, F) is a function of A with:

* `E(0) = F(0) = 0`;
* E differentiable at `A = 0`;
* `dF(0)A₁ ≠ 0` for some direction A₁. PP's column gives `−P_c α V`.

Then `E ≥ |F|/c` fails arbitrarily close to rest. **Proof.** Causality
makes `E ≥ 0 = E(0)`, so `dE(0) = 0` and `E(sA₁) = o(s)`. Meanwhile
`|F(sA₁)| ≥ s|dF(0)A₁| − o(s)`. The same argument applies to the
momentum-density contraction, whose linear part is `ρ_w V`.

So a causal perturbation current has **no** linear part, and `P_c A` can
enter only alongside a background.

The check measures the squared energy speed over c² at amplitude s, for
the AC-W1, AC-W2 and CM coefficients. On right-moving, left-moving and
counter-propagating jets it is **exactly** `A₀/s² + B`, with `B ≤ 1`.

* Single movers have B = 1, so they are spacelike at every amplitude.
* The superposition becomes spacelike below a finite amplitude.
* AC-W1's own constant-load control reproduces
  `|F|² − c²E² = (P_c α V)²`.

### T1 — the total is causal iff κ ≥ P_c/2

Take `J = −e₀η + aA + κM(A)` with `e₀, κ > 0`. For every unit observer ξ
and every skew A, both the energy current `−J^μν ξ_ν` and the density
`−ξ_μ J^μν` are future causal **iff** `a² ≤ 2e₀κ`.

**Proof.** In ξ's frame the linear flux is along e and the quadratic flux
along `e×b ⟂ e`. Put `X = |e|²`, `Y = |b|²`. The worst case is e ⟂ b,
where

    −j·j = e₀² − (a²−e₀κ)X + e₀κY + κ²(X−Y)²/4.

* If `X − Y = 2e₀/κ` is reachable, the minimum is `X(2e₀κ − a²)`.
* Otherwise Y = 0, and the value is at least `(e₀ − κX/2)²` when
  `a² ≤ 2e₀κ`.

With PP's `e₀ = a = P_c`, this gives **κ ≥ P_c/2**.

The check confirms the threshold two ways:

* **Algebraic minimizers** at κ/P_c = 1/4, 1/2 and 1. They give
  `−j·j = |e|² P_c(2κ − P_c)` exactly.
* **An admissible witness:** a right mover seen by an observer approaching
  it with Doppler factor D has

      −j·j = P_c² + D²|e|² P_c(2κ − P_c).

  At κ = P_c/4 and `D = 2¹⁹−1` this is spacelike.

The algebraic minimizers cannot be reached from admissible rest data,
because there `|e|² − |b|² ≤ α³`. The violation therefore arrives through
Doppler-boosted, nearly null fields. All four coefficients compared here
are at least P_c/2. Σ_vac then plays the role of rest energy for the
material momentum: `c|g_lin| = P_c α|V|/c ≤ P_c`.

### N2 — PP's ledger load is not a conserved density

**Claim.** No energy current with density `P_c(1−q)` is conserved on the
plane sector, given a flux that:

* is a local function of the channel fields `v₀, L, V, R, Ω` and finitely
  many of their derivatives;
* has no explicit coordinates or raw potentials.

**Proof.** `dA = 0` integrates to `ℓ∂₀λ = V + ℓf(t)`, where f is the
single integration mode. Choose profiles affine on two x-intervals, with
`V₁ ≠ V₂`, `λ ≠ 0` and B = 0 on both. All channel fields are uniform in
x there, so every such flux has zero divergence. Yet
`∂₀q = −2λ(V/ℓ + f)/(αc²)`, and one f(t) cannot cancel both intervals.

This removes the integration-mode escape from
[AMT-CHANNELS' one-patch remark](AMT-CHANNELS.md#proposed-ac-w1--smallest-free-wave-test).

**Reading.** `t_p λ` is the transverse displacement up to a constant, so
`|R|² = |λ dβ|²` charges displacement. No translation-invariant elastic
energy does that.

### N3 — no wave energy fits under the superposed ledger

Conservation forces equal weights on V² and B², by AMT-CHANNELS' mixed
partials, so every candidate density is proportional to `V²+B²`. The
ledger instead charges `V²+λ²`.

* **Shared λ-zero.** Take two counter-propagating packets, each admissible
  alone, meeting at a common zero of λ with `p′ = g′`. There
  `V = λ = 0` and q = 1, but B ≠ 0. No κ > 0 keeps the wave energy below
  that state's ledger load.
* **Shared peak.** At the same pair's peaks, each packet alone is
  admissible and field-free (q = 88/225 in the test). Their λ values add,
  giving `q = −323/225`. The PP domain ends exactly where the wave field
  is zero.

The plane generator **stops** with the offending q instead of clipping,
as the [no-fudge rule](AGENTS.md) requires. A linear wave law has no
license past q ≤ 0.

## What was actually wrong with AC-W1

1. **Rejection scope.** The spacelike verdict is N1, and it holds for any κ.
   * With Σ_vac counted, AC-W1's total is causal (T1).
   * Without the linear column, its quadratic part is Maxwell's: causal,
     and null for single movers.
2. **Coefficient versus stress.** AC-W1's face power is `2/α²` times the
   work done by PP's linear traction on V. No stress in the sources does
   that work.
3. **Budget.** Its coefficient comes from PP's pure-slip load, yet it
   overdraws that same budget.
   * An admissible single mover at a λ-zero has `E = 2P_c(1−q)`. At
     `q = 7/144` that is `(137/72)P_c ≈ 1.90 P_c`, above the capacity P_c.
   * Two packets that are each admissible give `(137/36)P_c ≈ 3.81 P_c`.

## PROPOSED AC-W2 — work-consistent wave current

**Not established; a falsifiable free-wave proposal.**

    J_w^μν   = (P_c/α) [A^μα A^ν_α − η^μν (A:A)/4]       (perturbation)
    J_tot^μν = −P_c η^μν + P_c A^μν + J_w^μν              (total, wave sector)

In physical units:

* `u_w = (P_c α/2c²)(V² + B²) = (αρ/4)(V² + B²)`;
* `F_w = −P_c α t_p V×Ω` (Ω as a vector);
* `g_w = F_w/c²`;
* momentum flux `(P_c/α)M^ij`.

**Derivation.** PP 232, PP 1854 and PP 191 together give the linear
momentum balance `ρ_w ∂_t V = −∂_j Π_ji`. Multiply by V:

    ∂_t(½ρ_w V² + W) + ∂_j(Π_ji V_i) = 0,      ∂_t W = −Π_ji ∂_j V_i.

`∂₀b = curl e` makes `W = (P_c/2α)|b|²`. The result is `J_w`. It is the
**unique** κ for which the face power equals `n_j Π_ji V_i`, and also the
unique κ for which the kinetic part equals `½ g_lin·V`. The check verifies
the stored-work rate dynamically, on jets, in eight states.

**Exact checks it passes.** Each is in the
[check file](shatter/amt_wave_current_check.py).

* **Conservation.** `∂μ J_w^μν = ∂μ J_tot^μν = 0` in every tested
  configuration:
  * right, left and counter-propagating along x;
  * oblique, `(3,4,0)/5` and `(2,1,2)/3`;
  * z polarization;
  * crossed polarizations;
  * crossing beams (+x with −y).

  The current is quadratic, so the counter-propagating energy equals the
  sum of the two single currents **plus** an explicit cross term. PP's
  printed signs (σ = −1) violate conservation.
* **Causality.**
  * `J_w` satisfies `E² − |F|²/c² = κ²[(e²−b²)²/4 + (e·b)²] ≥ 0`, both
    contractions, for eight observers up to Doppler `2²¹−1`.
  * `J_tot` is causal with margin `κ/(P_c/2) = 2/α`.
* **Directions and faces.**
  * Single movers carry energy at exactly c along ±n; counter-propagating
    overlaps carry it below c.
  * Standing points have zero flux and positive energy, so a local rest
    frame exists.
  * A face moving at speed s along n passes power `(±c − s)u_w`.
* **Rest limit.**
  * At zero amplitude `J_w = J_lin = 0`, and `J_tot = Σ_vac` in every
    frame.
  * The inertia `ρ_w = αρ/2` stays finite at rest.
  * The local energy-momentum density is future causal: timelike, or null
    only on single movers.
* **Budget.**
  * A single admissible mover has `u_w ≤ α² P_c(1−q)`, with equality at a
    λ-zero.
  * Two admissible counter-propagating packets give `u_w ≤ 2α² P_c`.
    The bound is derived from `p′² ≤ αc²` per packet; the check evaluates
    it at its extreme instance.
  * N3 still applies to the superposed ledger.

**Predictions that separate the candidates:**

| Quantity | AC-W2 | CM comparison | AC-W1 |
|---|---:|---:|---:|
| κ | `P_c/α` | `2P_c/α` | `2P_c/α³` |
| single-mover energy density | `(αρ/2)V²` | `αρ V²` | `(ρ/α)V²` |
| face power ÷ PP stress work `n·P_c A·V` | 1 | 2 | `2/α²` |
| linear current it is the work of | `P_c A` | `2P_c A` | `(2/α²)P_c A` |
| maximum on an admissible single mover | `α²P_c(1−q)` | `2α²P_c(1−q)` | `2P_c(1−q)` |
| causality margin of `Σ_vac + P_c A + κM`, `κ/(P_c/2)` | `2/α` | `4/α` | `4/α³` |

A normally incident packet that is fully absorbed delivers momentum
`∫u_w/c` per area; a reflected one delivers twice that.

**Falsifiers.**

* **A different absorber or wall law.** Suppose a source-backed
  material-face or absorber law makes the slip traction's work differ from
  `P_c A·V`. For example, CM's `2μ_s ε′` might be adopted for the A
  sector. Then AC-W2 is out and the CM row applies, with linear current
  `2P_c A`.
* **A total without Σ_vac.** Suppose the transported total is shown to
  exclude Σ_vac while keeping `P_c A`'s energy column. N1 then makes the
  current acausal, and the energy column must go. That split depends on
  the frame u.
* **A conserved ledger.** A Clebsch evolution law that conserves
  `P_c(1−q)` must break N2's locality assumptions; check which one.
* **A failed premise.** Any free-wave data with q > 0 and nonzero
  `∂μ J_w^μν` would falsify the σ = +1 premise.

**Not supplied:**

* a current for the symmetric sector with bulk loads (L, v₀);
* any exchange with q. `J_w` ignores q, consistent with CM's photon
  `ΔP_static = 0`, while PP's ledger still reports q < 1. No energy is
  assigned to that load.
* waves in q < 1 backgrounds, where CM's q-scaled moduli move c;
* face, absorber or birth laws;
* q for crossing beams, which need two Clebsch pairs;
* the angular momentum of the skew current. `P_c A` exerts torque density
  `2P_c A^αβ`, which PP 7.4 sends to spin. That is the torsion lane's
  question.

## Reproduction

```sh
tools/ilk-remote --lane amt-wave-current --no-merge cake -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/amt_wave_current_check.py
```

2026-12-12, cake, one thread: **8/8 OK**. The checks use Python Fractions
only, with no differentiation step or tolerance, in the AMT-CHANNELS test
units (`c=3, ρ=2, α=1/137, t_p=2, δ=1/1000`). The eight checks cover:

1. source pins and quoted lines;
2. jets matching the audited packet and solving the σ = +1 pair;
3. conservation, both directions and superpositions;
4. perturbation causality and N1;
5. the T1 threshold;
6. work-energy selection of κ;
7. budgets, stops and N2;
8. rest limit and moving faces.

A scratch mutation run on cake applied five mutations: default κ set to
the CM value, AC-W2's entry set to P_c, Σ_vac flipped, Σ_vac removed, and
the linear stress doubled. Each one failed two or three checks. That
script is not kept.

**Gate unchanged.** AC-W2 supplies no material law, face trace or
q-transfer. The requirements in the
[channel gate](AMT-CHANNELS.md#reproduction-and-gate) stand, and so does
the need for a [fresh freeze](../../.tasks/task-shatter-freeze.md) before
discovery.
