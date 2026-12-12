# AMT spin flux: can PP's own spin close the void-face torque?

2026-12-12 · Challenges the couple-free assumption of
[AMT-JOINT-CURRENT §4](AMT-JOINT-CURRENT.md#angular-momentum-and-spin-with-p_c-a) ·
Reconciled with [AMT-TOPOLOGY](AMT-TOPOLOGY.md#the-gauge-of-u-is-β-reparametrization) (`a82688e`) ·
[Module](shatter/amt_spin_flux.py) · [Checks](shatter/amt_spin_flux_check.py) ·
[Same-U witnesses](shatter/amt_spin_flux_gauge.py) · [Their checks](shatter/amt_spin_flux_gauge_check.py)

**Obstruction for PP's linear skew current. The skew structure that
survives is quadratic bookkeeping that reduces to JC-1 at void faces.**
I tested every PP and Lean ingredient that mentions spin, Noether currents
or boundary behavior. None lets the linear current `P_c A` stay in the
transported momentum and still close the oblique-TE torque/power conflict.
Closing it would need one of the following, all excluded:

* an unsourced constant;
* lift or potential data that neither U nor the stored AMT state fixes;
* a surface couple pushed into the void;
* a new spin-storing state variable.

The one sourced skew structure that works is the canonical Noether pair of
PP 6.1's Maxwell reading. Its skew part is a split of JC-1's symmetric
current, and that split is not a function of U. It is only consistent at
couple-free faces once improved back to JC-1.

**Correction after AMT-TOPOLOGY.** The first version showed this
dependence with two Ω-preserving remaps. Those remaps change q, so they
compare **different U** that share A. They are not gauge. Equal A was
never evidence of physical equivalence. The dependence claims are now
re-proved on genuinely same-U pairs and on a same-stored-state pair
([below](#same-a-same-u-same-stored-state)). The main obstruction never
used them: it rests on `b_n` and face energy, both functions of A alone.
[Survival table](#which-prior-exclusions-survive).

## Setting

* **Field.** [AC-W2's](AMT-WAVE-CURRENT.md) A sector, σ = +1. It has the
  skew torque `∂_μ L^μαβ = T^αβ − T^βα = 2P_c A^αβ`
  ([PP 1004](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1004)).
  A spin current must therefore satisfy `∂_λ S^λαβ = −2P_c A^αβ`.
* **Material.** SC-1 as a couple-free Cauchy continuum.
* **Void faces.** Where both the material and the A field end.
* **Conflict under test.** From [AMT-JOINT-CURRENT §4](AMT-JOINT-CURRENT.md#4-minimal-interface-exchange-test):
  for oblique TE incidence, every face law with `D_s ≥ 0` leaves
  `b_n ≠ 0`. Such a body then changes angular momentum at
  `−2P_c ε_ijk ∮ x_k b_n dA`.
* **Units.** `c = ρ_τ = t_p = 1`, hence `ℓ = l_p = 1` and `P_c = ½`, with
  test value `α = 1/137`.
* **Potential (ours).** `a = (a₀, −α t_p R)`, `R = λ dβ`, so `A = da`.
  Jets go to third order and reproduce the audited channel jets and
  AMT-JOINT's face states exactly.
  * a₀ solves `∂_i a₀ = ∂₀a_i + αV_i`. That fixes it only up to an
    additive `F(t)`, and AMT stores no a₀.
  * The cases are: oblique TE incidence plus reflection (cos θ = 4/5) under
    each face law, a counter-propagating pair, and a crossed-polarization
    field.

## Same A, same U, same stored state

Keep four levels apart.

* **Same A:** same `V` and `Ω` (and u). AC-W2's κM and every A-level
  statement depend only on this.
* **Same U:** additionally the same q, i.e. the same
  `v₀² + |L|² + (|V|² + |R|²)/α` pointwise. U and the stress `P_c(U − η)`
  see nothing else.
* **Same stored state:** the same lift `(v₀, L, V, λ, β)` up to
  AMT-TOPOLOGY's β-reparametrization `(λ/g′(β), g(β))`. That
  reparametrization fixes R, hence a, hence every observable below.
* **Not stored:** a₀'s additive `F(t)`.

Whether same-U lifts are physically one state is **not** inferred here.
PP's ledger names separate bulk and shear channels. What is checked is
whether a candidate observable is a function of U, or of the stored state.

### The published remaps change U

The check reproduces AMT-TOPOLOGY exactly, on a polynomial plane state
with `λ = δ(1 + x + t)` and `β = y`.

* **Shear remap `(λ + c₂β, β)`.** It shifts `|R|²` by
  `2c₂λβ + c₂²β²`. The β² coefficient is `c₂²`, so the shift vanishes on
  an open set only for `c₂ = 0`. At `c₂ = 1`, `β = ½` it gives `q < 0`.
* **β-remap `(λ, β + 2c₄λ)`.** With orthogonal gradients it shifts `|R|²`
  by `4c₄²λ²|dλ|²`, which is zero only for `c₄ = 0`.
* **No longitudinal compensation.** In the plane sector, `L = v₀ = 0`.
  Restoring q would need `|L′|² = −Δ/α`, and that is negative on one side
  of `β = 0`.

So **no constant-q member of either family exists** there. Both remaps
preserve Ω and A, so they still show that the quantities below are not
functions of A. They show nothing about U.

### Same-U and same-state witnesses (exact)

Every witness satisfies the lift's source constraints, checked as
polynomial identities:

* `Ω = dR`, with Ω equal for both lifts;
* `R ∧ dR = 0` (single-pair liftable);
* `div V = 0`, so both Gauss readings hold, since V and q are shared;
* `dL = 0`;
* a Faraday-consistent potential with `t_p ∂_t Ω = dV`;
* `0 < q < 1` at the test point.

These are Cauchy data at t = 0. Ampère then fixes `∂_t V` identically for
both lifts, since they share A. No compared observable uses `∂_t V`.

| Witness | Equal | What changes |
|---|---|---|
| **W0 · same stored state:** `a₀ → a₀ + F(t)` on every face state | lift, R, U, A | `T_B` gains `2P_c F″·diag(0,1,1,1)`: the normal traction on every face. `T_c^μ0` gains `−κA^μ0 F″`, and `T_c`'s skew part shifts by `κ e_i F″`. The rotational blocks of `S_a` and `S_c` do not change. |
| **W1 · same U, same partition, rotated lift:** `R = ε(x²+1)/2 dy` versus `R′ = ε[x dx + (x²−1)/2 dy]`, `ε = ε₀ + ε₁t`, `|R′| = |R|` | q, V, Ω, L = 0 | Face power `T_B^x0` by `2P_c α t_p ε₁ x`, and `T_B^y0`; the `S_a` couple; `S_c` density; `T_c` including its spatial skew block. |
| **W2 · same U, orthogonal pairs, load trade:** `λ = c(t)(1+αx²)/2, L = 0` versus `λ − c(t), L = c(t) x dx`, `c = c₀ + c₁t` | q, V, Ω | y-face power `T_B^y0` by `−2P_c α t_p c₁`; the `S_a` couple; `T_c`. Unchanged: x-face power, off-diagonal `T_B`, and `S_c` density (here `e ∥ δa`). |
| **W2 on the TE void-face state**, first order at the face point | q to first order, V, Ω, orthogonal pairs | Void-face `S_a` couple; canonical face power `T_c^x0`, by `−κA^xy α t_p c₁`, which is zero only for the A-traction-free law. `T_B`'s x-face power and tractions are unchanged. |

**Notes on the witnesses.**

* **W1's second lift.** Its pair is
  `(λ′, β′) = (ε(x²−1)/2, y + ln|x²−1|)`. The check confirms
  `λ′dβ′ = R′` at the test point.
  * `dλ′·dβ′ ≠ 0`, and the reparametrization test
    `(dλ′·dβ′)/(λ′|dβ′|²) = 4x²/(x²+1)²` varies along β′-levels. So
    **no** orthogonal pair exists for R′ near the point.
  * The difference between the lifts is a pure potential change, `dΛ`
    with `Λ = −α t_p ε(t)(x²/2 − y)`.
* **The face-state compensation.** The face state needs
  `|∇ψ|² = 685δ² = (3δ)² + (26δ)²` at the face point. The check gives a
  rational curl-free `L = ∇ψ`. It also verifies the eikonal's first
  spatial and time derivatives there.

### Which readings admit which witnesses

| Reading of the lift | Witnesses | Consequence |
|---|---|---|
| PP 151 ledger, orthogonality only a rewrite hypothesis (AMT-TOPOLOGY's reading) | W0, W1, W2 | `T_B` face power, `S_a` couple and `T_c` are not functions of U |
| Orthogonal pairs imposed as a state constraint (L6 `h_orth`) | W0, W2 | Same, through the load trade |
| Orthogonal pairs and a fixed bulk/shear partition | W0 | Not constructed. In the y- and z-independent class, `R′ = P dx + (λ + k) dy` with `P² = −2kλ − k²` admits an orthogonal pair only if `P·dλ/dx = κ₀λ²` for a constant κ₀. That is a special profile, so such lifts are non-generic. `T_B`'s normal traction still is not a state function. |
| a₀ fixed by a sourced law | W1, W2 only | None sourced |

### Which prior exclusions survive

| Earlier claim | Depends on | Status |
|---|---|---|
| Lean's Σ is formal; the Noether current of `U:U` is symmetric | sources only | **Survives** |
| PP 12.4's `s = χ∇A` cannot balance the torque (Planck-gap dispersion) | A | **Survives** |
| `S_a` balances the bulk torque exactly and has no rotational charge | any a with `da = A` | **Survives** |
| `b_n ≠ 0` ⇒ the `S_a` void-face couple is nonzero in **every** potential (`A_yz = −b_n`) | A | **Survives.** This is the direction the no-go needs. |
| "The couple is removable iff `b_n = 0`" | arbitrary `dχ` | **Weakened to "only if".** The "if" may need a potential change that alters U; not claimed. |
| Oblique TE: no face law with `D_s ≥ 0` keeps `b_n = 0` | A + material (AMT-JOINT) | **Survives** |
| "Belinfante face exchange depends on the Clebsch pair" | same-A remaps that change q | **Corrected:** not a function of A (remaps), of U (W1, W2), or of the stored state (W0, normal traction) |
| "Canonical split is bookkeeping; `T_c` turns skew after a remap" | same-A remaps that change q | **Corrected:** `T_c` and `S_c` differ between same-U lifts (W1, W2), and `T_c`'s skew part moves within one stored state (W0) |
| The dual superpotential deletes `P_c A` | A | **Survives** |
| A spin store needs a new state variable | A | **Survives** |
| JC-1's void-face values (κM) | A | **Survives**, identical in every witness |

## Formal identities, physical charges, moving faces

A bulk identity `∂S = −2P_c A` does not by itself define three things a
physical spin needs:

* a **charge**, the rotational spin density `S^0ij` as a function of the
  state;
* the **couple** a face must carry, `n_k S^kij`;
* the **swept term** at a moving face, `−s S^0ij`.

With linear momentum balanced at a void face, a couple-free face needs

    N_μ S^μij = −s S^0ij + n_k S^kij = 0.

**Exact example.** `S_a` and `S_a + ∂Y`, with `Y` antisymmetric in its
first pair, both satisfy the same bulk identity, since `∂_λ∂_ρY^ρλ… = 0`
identically. The first has zero rotational density, so its face flux
ignores the face speed. The second has nonzero density, so its flux
depends on the speed. Formal balance leaves charge and boundary conditions
open.

| Candidate (source) | Bulk balance `∂S = −2P_c A` | Rotational spin charge | Void-face condition | Result |
|---|---|---|---|---|
| Σ in [PP 1004–1008](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1004), [L6 2421](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2421), [modular 1149](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L1149) | Hypothesis `h_spin_balance`; Σ is a free argument | None constructed | None | **Formal** |
| Noether current of PP's action `U:U` ([PP 669](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669), [991](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L991), [L6 2398](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2398)) | No torque: `T = −η L` is symmetric | None | — | **No skew at all** |
| `s = (c⁴/8πG)∇A` ([PP 1798–1805](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1798), [L6 4614](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4614)) | `χ□A = 0`, not `−2P_c A` | `χ ∂⁰A^ij`, conserved on its own | Adds a couple `χ ∂_n A` | **Fails in the bulk** |
| `S_a` from the potential (ours) | Exact | Zero | Couple `−2P_c(n⊗a − a⊗n)`, nonzero in every potential if `b_n ≠ 0` | **Fails at oblique faces** |
| Belinfante improvement with `S_a` (ours) | Symmetric and conserved | First-order energy density; not a function of U | Traction and power not functions of U | **Needs unsourced data** |
| Dual-potential superpotential (ours) | Deletes `P_c A` | — | — | **= JC-1, no skew left** |
| Canonical pair of PP 6.1's Maxwell reading (ours) | Exact | `κ(e⊗a − a⊗e)`, not a function of U | Improved form = JC-1 | **Survives as bookkeeping** |

## The routes, one by one

### Lean's Σ and PP's Noether current are formal

[L6 Theorem 154](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2417)
takes `div_L + div_Sigma = rot_residual` as a hypothesis, and Σ is an
arbitrary argument. Its proved content is the antisymmetry of `L` and the
torque value `2P_c A`.
[Theorem 153](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2395)
proves that the canonical Noether current is `−ξ_μ L_metric`. It takes
`∂T = 0` from the assumed field `dyn_state.conservation`
([L6 1331](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1331)).

PP's action `U:U` has no derivatives, so its canonical current is
`−η^μν L`. That is symmetric: no torque and no spin. `P_c(U − η)`, whose
skew part is `2P_c A` (checked), is therefore **not** the Noether current
of PP's action. PP 997 identifies the two only by setting `∂U = 0`.

### PP's own spin density is conserved on its own

PP 12.3–12.4 set the torsion `T = ∇A` and the spin density
`s^λμν = (c⁴/8πG) ∂^λ A^μν`. [PP 275](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L275)
gives `c⁴/G = 4π l_p² P_c`, and with `t_p = l_p/c` this means
`χ = c⁴/(8πG) = P_c l_p²/2`. There is no free constant.

* **Transport on λ:** `∂_λ s = χ □A`.
* **Transport on μ:** `χ ∂^λ ∂_μ A^μν`.

Both vanish on every tested jet, while `−2P_c A ≠ 0`. Balancing the torque
would need `χ□A = −2P_c A`. For `A ∝ e^{i(k·x−ωt)}` that is

    ω²/c² = k² − 4/l_p²    (as signed in PP: tachyonic, superluminal group speed)
    ω²/c² = k² + 4/l_p²    (opposite sign: a mass gap at Compton length l_p/2)

Neither is the massless wave at speed c of
[PP 1854](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1854)
and PP 6.5. [PP 1813](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1813)
also confines torsion to defect cores (`e^{−r/r_c}`). By PP's own boundary
statement, defect-free wave regions carry no such spin. All of this
depends on A alone.

### A potential-built spin flux moves the torque onto the face

`S_a^λαβ = −2P_c(η^λα a^β − η^λβ a^α)` balances the bulk torque
**exactly** for every potential with `da = A` (checked on every jet).

* **No rotational charge.** Its rotational density `S_a^0ij` is zero, so
  it stores nothing and its face flux ignores the face speed.
* **Face couple.** At a void face it carries the couple
  `−2P_c(n^i a^j − n^j a^i)`.
* **When the couple can vanish.** A potential change `a → a + dχ` can
  remove the couple on a face patch only if the tangential part of `a` is
  a surface gradient. That requires its tangential curl to vanish:
  `∂_y a_z − ∂_z a_y = A_yz = −b_n` (checked). This direction depends on A
  alone. The converse may need a change of U and is not claimed.
* **On the oblique face.** Laws (i), (ii) and friction leave `b_n ≠ 0`,
  so the couple remains in **every** potential. PEC has `b_n = 0` but
  `D_s < 0` ([AMT-JOINT](AMT-JOINT-CURRENT.md#4-minimal-interface-exchange-test)).
* **The couple is not a function of U.** It changes between same-U lifts
  (W1, W2, and W2 on the void-face state). It is a bookkeeping quantity
  unless a lift law is sourced.

### Improvements either need unsourced data or delete the skew part

**Belinfante improvement with `S_a`:**

    P_c A^μν → P_c(∂^μ a^ν + ∂^ν a^μ − 2η^μν ∂·a)

The result is symmetric and conserved (checked), so the torque
disappears. Its face exchange, however, is **not a function of U**:

* **W0, same stored state.** It changes every normal traction by
  `2P_c F″(t)`, for an F the state does not contain.
* **W1, same U.** It changes the x- and y-face power.
* **W2, same U with orthogonal pairs.** It changes the y-face power.

The same-A remaps also change it, through q. No PP or Lean law fixes a₀,
the lift rotation, or the bulk/shear partition. Closing the conflict this
way means choosing them at the face: unsourced data.

**Dual-potential superpotential.** On shell, `P_c A^μν = ∂_ρ Ψ^ρμν` with
`Ψ^ρμν = ±P_c ε^μνρσ ã_σ`, where ã is the dual potential. The check
confirms the identity with exactly one sign, and confirms that `dã` is the
dual field `(b, −e)`. Removing the superpotential deletes the linear
current and leaves JC-1. It keeps no skew structure, and ã is not an AMT
channel.

### A spin store would need a new variable

Suppose no couple enters the void. Integrating `∂S = −2P_c A` over a body
then gives

    d/dt ∫_body S^0ij dV = −2P_c ∫_body A^ij dV = 2P_c ε_ijk ∮ x_k b_n dA.

* **No local spin current.** No functional local in A and its derivatives
  satisfies the bulk balance at all: its divergence symbol vanishes as
  `k → 0`, which `−2P_c` does not.
* **PP's density fails.** PP's density `χ∂⁰A` is conserved on its own
  (above).
* **What would work.** A store that does work is
  `S^0ij = −2P_c ∫A^ij dt`: a micro-rotation state.
* **Not supplied.** PP names "internal spin" ([PP 511](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L511))
  and a "micropolar Cosserat continuum" (PP 159), but gives no field,
  inertia or couple-stress constant for it.

## The sourced skew structure that survives

[PP 701](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
reads `−¼A:A` as the Maxwell Lagrangian. Take `L = −(κ/4)A:A` with
`A = da`. Its canonical pair is

    T_c^μν = κ(A^μα ∂^ν a_α − η^μν A:A/4),      S_c^λμν = κ(A^λμ a^ν − A^λν a^μ).

The check confirms, exactly, on every case:

* spin balance `∂_λ S_c = −(T_c − T_cᵀ)`;
* conservation `∂_μ T_c^μν = 0`;
* the Belinfante identity `T_c − κM = κA^μα ∂_α a^ν`, a superpotential on
  shell;
* spin density `S_c^0ij = κ(e^i a^j − e^j a^i)`.

Here κM is AC-W2's and JC-1's symmetric field current.

**The split is bookkeeping, now shown at fixed U:**

* **W0, one stored state.** `T_c`'s skew part moves by `κ e_i F″`. Even
  whether `T_c` is symmetric is therefore not a state property: it is
  symmetric for one linear polarization when `F″ = 0`.
* **W1, same U.** `T_c`, its spatial skew block and `S_c` all differ.
* **W2, same U.** `T_c` differs.
* **Every witness.** κM is identical.

At the TE void face the canonical face power moves under W2. The improved
κM reproduces AMT-JOINT's values exactly: zero power, zero tangential
traction, and normal traction `2κ cos²θ E²`.

**Repair, labelled.** Read PP's "internal Clebsch spin" as the canonical
spin `S_c` of its own Maxwell reading. The transported field current then
stays JC-1's `κM`, a function of A. `P_c A` remains the field equation,
not momentum. No constant is fitted.

**Predictions.** Every face exchange with couple-free matter is JC-1's,
and is the same for all lifts and all a₀:

* total reflection at PEC void faces;
* no first-order material excitation;
* purely normal radiation traction;
* static Clebsch vorticity crossing a void face exerts **no** torque. Any
  reading that keeps `P_c A` predicts `dL/dt = −2P_c b_z` per unit volume.

**Falsifiers.**

* A sourced law fixing a₀, or the lift, or the bulk/shear partition. Any
  of these would make the improved or canonical currents predictive and
  testable against JC-1.
* A sourced micro-rotation or couple-stress law.
* A measured face couple or spin-up of the kind above.

## What this does not settle

* **Physical equivalence of same-U lifts.** That is
  [SOLUTION U4](SOLUTION.md). Only "not a function of U" is shown here.
* **The full torsion connection.** That is the
  [connection audit's](AMT-CONNECTION.md) question.
* **q evolution, curved backgrounds and anisotropic SC-1.**
* **Spin of defects.** Inside defect cores, PP 12.5's torsion may carry
  spin. Nothing here tests that.
* **Global helicity.** The canonical spin may still describe global field
  helicity, which is not tested.

## Reproduction

```sh
tools/ilk-remote --lane amt-spin-gauge --no-merge cake -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  bash -c 'ilk-python -B proto/amtflow/shatter/amt_spin_flux_check.py && \
           ilk-python -B proto/amtflow/shatter/amt_spin_flux_gauge_check.py'
```

2026-12-12, cake, one thread: **7/7** and **5/5 OK** in about 2 s. Both
use exact Fractions with no tolerance. The original check has 16 quoted
source lines on the AMT-CHANNELS blob pins.

**The 7 checks** cover:

1. source pins;
2. potential jets;
3. formal identities versus charges;
4. PP's spin tensor;
5. the potential spin at the void face;
6. the Belinfante improvement, which is not a function of A, with remaps
   that are asserted to change q;
7. the canonical pair.

**The 5 checks** cover:

1. the published remaps change q;
2. W0;
3. W1;
4. W2;
5. W2 on the void-face state.

**Mutations.** Scratch runs on cake applied the mutations below; each was
caught. Rescaling the third-order jets consistently is equivalent to
changing the profile, and correctly passes. The scratch scripts are not
kept.

* For the original checks:
  * χ doubled;
  * `S_a` halved;
  * the Belinfante trace coefficient changed;
  * `T_c` transposed;
  * a non-null third-order jet corruption.
* For the witnesses:
  * W1's second lift not magnitude-preserving;
  * W1's a₀ sign flipped, which makes it Faraday-inconsistent;
  * W2's shift doubled without more L;
  * a ledger that ignores L.

**Gate unchanged.**
