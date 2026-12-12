# AMT joint current: AC-W2 field plus SC-1 material

2026-12-12 · [AC-W2](AMT-WAVE-CURRENT.md) · [SC-1](CAUSAL-MATERIAL.md#changing-inertia-pressure-counts-as-inertia) ·
[SC-1 energy audit](SC1-ENERGY.md) · [Module](shatter/amt_joint_current.py) ·
[Exact checks](shatter/amt_joint_current_check.py)

**Scoped answer to the compatibility question.**

* **Background.** One background stress-energy, counted once, exists only
  as SC-1's own rest tensor. Its sign is NG's and CM's: momentum flux
  `+P_c`. PP 269 enters only with that sign, as SC-1's stiff part at
  reference density. AC-W2's reading of PP 269 as a flat current `−P_c η`
  cannot be added on top. Doing so counts `P_c` twice with opposite
  pressure signs, and [SC1-ENERGY §4](SC1-ENERGY.md#4-what-would-a-new-free-face-require)
  shows such an offset must vanish.
* **Causal total.** With PP's linear skew current kept, the total is
  causal iff `κ(e − p) ≥ P_c²`, whatever the observer or material motion
  (**T1′**). Only SC-1's dilute energy `m s` pays. AC-W2 therefore holds
  for `s ≥ αP_c/m`, which means `s ≥ α` for SC-1a and `s ≥ α/2` for
  SC-1b, and never if `m = 0`.
* **Momentum.** Bulk momentum is conserved. Slip and material velocity
  are different fields.
* **Face power and angular momentum.** At a void face, no face law of
  finite material impedance keeps both face power (`D_s ≥ 0`) and the
  body's angular momentum for obliquely incident TE waves. This is a
  **scoped rejection** of PP's linear skew current as a momentum current
  of the joint medium.
* **Repair.** **PROPOSED JC-1** passes every test here. It keeps SC-1
  plus AC-W2's symmetric quadratic field current. Void faces are
  total-traction-free and PEC in the material frame, the structure of
  [NG 637–651](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L637).
  It has no fitted constant and makes no claim about q.

## Scope and conventions

**Units.** `c = ρ_τ = n₀ = 1`, so `P_c = ½`, with test value `α = 1/137`.

**Geometry and current convention.** Flat η = diag(−1,1,1,1); the first
index transports.

**Material: SC-1, isotropic states only.** The material obeys

    e = m s + P_c s²,   p = P_c s²,   μ = 2αp,   s = n/n₀.

The dilute coefficient `m` (½ for SC-1a, 1 for SC-1b) is an input from the
[energy audit](SC1-ENERGY.md#1-one-integration-constant-three-readings).
This note does not choose between them. The finite-strain tangent, energy
normalization and heat law belong to
[SC1-TANGENT](SC1-TANGENT.md), [SC1-ENERGY](SC1-ENERGY.md) and
[SC1-RELAX](SC1-RELAX.md). Their results are used, not redone.

**Field: AC-W2's A sector.** It obeys the σ = +1 free equations,
`e = αV/c`, `b = α t_p Ω`, with `κ = P_c/α`.

**Void faces and what is excluded.** A **void face** is where both the
material and the A field end: the complement of occupied material in
[MATERIAL-FACES](MATERIAL-FACES.md). There is no q evolution, and the
ledger is used only to bound admissible slip, `|e|² ≤ α³(1−q)`.

| Source | What we take | What we decline |
|---|---|---|
| [NG 637–651](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L637) | Total Cauchy stress = `−P_c√(1−ΔP/P_c) I + 2μ_s ε_dev + T_EM`, with T_EM a **symmetric** Maxwell–vorticity stress. Free surface `σ_tot·n = 0`; equipotential wall `Φ|_Γ` (line 650). | NG's Φ and `∇×v_⊥` are not AC-W2's A. NG gives no values for `ε_τ, μ_τ`. |
| [NG 1585](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1585), [CM 142](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142) | "Isotropic static tension `T_c = −P_c`" in the Cauchy sign of NG 639; "static confinement pressure `P_c`". | The word "tension" names a Cauchy value `−P_c`, which is a pressure. |
| [PP 269](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L269) | `Σ = −P_c η`, "isotropic tension". | Two readings, tested below. |
| [CM 1145](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1145) | `K = 2P_static`. | With SC-1 this forbids an offset (SC1-ENERGY §4). |
| [PP 232](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L232), [1854](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1854) | Skew current `P_c A`; `∂A = 0` read as momentum conservation. | Tested as **J1-L**; rejected at void faces. |
| [PP 1004](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1004) | An internal Clebsch spin tensor balances the skew torque. | No formula is given. The potential-based localization below is ours. |
| [PP 159](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L159) | "Micropolar Cosserat continuum". | Couple stresses would need constants no source gives. Not used. |

## 1. One background, counted once

For every 4-velocity u, the SC-1 stress-energy splits exactly into a
dilute part and a stiff part:

    (e+p) u u + p η = m s u u + P_c s² (η + 2 u u).

At `s = 1` the stiff part is `P_c(η + 2uu)`. That is `(e,p) = (P_c, +P_c)`,
which is PP 269 read with NG's Cauchy sign. AC-W2 instead read PP 269 as
the flat current `−P_c η`, with `(e,p) = (P_c, −P_c)`. The two readings
differ by a pure pressure, `2P_c(η + uu)`.

* **J1, counted once.** SC-1's rest tensor is the only background, with
  `(e,p) = (m + P_c, +P_c)`. This matches CM 142, CM 1145 and NG 639.
* **J0, AC-W2's offset added.** The rest state becomes `(m + 2P_c, 0)`.
  `P_c` is now counted twice with opposite pressure signs, and
  [SC1-ENERGY](SC1-ENERGY.md#4-what-would-a-new-free-face-require) shows
  `p(1) = P_c` and `K(1) = 2P_c` then fail. Rejected.

AC-W2's T1, which used `−P_c η` as its energy reservoir, therefore does
not survive the join. As SC1-ENERGY §4 shows, no pressure-only cut of
SC-1 is traction-free at positive density.

## 2. T1′: what pays for the linear column

**Theorem.** Take `J = (e+p)uu + pη + aA + κM(A)` with `w = e+p ≥ 0`.
For every observer ξ, every material 4-velocity u and every skew A, both
the energy current `−J^μν ξ_ν` and the density `−ξ_μ J^μν` are future
causal **iff**

    a² ≤ κ(e − p).

**Proof.** Work in ξ's frame.

* **Background.** Its energy is `wγ² − p` and its flux is `wγ² β⃗`.
* **Field.** The linear flux is `a|e|` along `∓e`, and the quadratic flux
  `κ e×b` is perpendicular to it.
* **Worst case.** Align `β⃗` with the field flux. Then
  `E − |F| = w/(1+β) − p + g`, with `g = κ(|e|²+|b|²)/2 − |e|√(a² + κ²|b|²)`.
  The minimum is `g = −a²/(2κ)`, at `|e| = √(a²+κ²|b|²)/κ`, e ⊥ b.
* **Limit.** As β → 1 the background term tends to `(e−p)/2`.
* **Recovering T1.** For `−P_c η`, `w = 0` and `e − p = 2P_c`, which gives
  AC-W2's T1.

**With SC-1.** `e − p = m s`, so for `a = P_c` and `κ = P_c/α` the
condition is

    s ≥ α P_c/m:   SC-1a  s ≥ α,   SC-1b  s ≥ α/2,   m = 0  never.

The stiff part, which is PP 269 under NG's sign, contributes nothing. A
comoving heat scalar ([SC1-RELAX](SC1-RELAX.md)) adds inertia without
pressure, so it could only widen the window; that is not computed here.

**Exact witnesses** (SC-1a, observer at rest, material moving at 4/5):

* **Algebraic minimizer**, `e′ = αŷ` and `b′ = 0`. The check confirms the
  gap `E − |F| = w/(1+β) − p − P_c²/(2κ)` exactly. It is spacelike at
  `s = 1/200` and causal at `s = 1/100`.
* **Admissible data.** A metric-frame right mover with `V = 1/1000`, seen
  with Doppler `4000/3`, gives `e′ = 4α/3`. With the material moving along
  `(4,−3,0)/5`, this is spacelike at `s = 1/200` and causal at `s = 1/100`.
* **Controls.**
  * Removing `P_c A` makes both cases causal.
  * Adding `−P_c η` also restores causality, at the price of J0's double
    count.
  * The stiff part alone fails for fast material.
* **Inside the window**, with `m s > αP_c`, everything sampled was causal:
  * fast material (`|h| = 1−2⁻²⁰`);
  * observers up to Doppler `2²¹−1`;
  * crossing, counter-propagating and boosted fields.

## 3. Momentum, and slip versus material velocity

* **Bulk momentum is conserved because the sectors are decoupled.** A
  uniformly moving SC-1 state plus field jets has zero joint divergence,
  with or without `P_c A`. The jets covered are right, left,
  counter-propagating oblique and crossing beams.
* **Slip is not the material velocity.** SC-1 has
  `c_T² = αs/(m+s) < 1`. A slip wave travels at c, so equating the two
  fields forces zero amplitude.
* **Distinct inertias.**
  * Under J1-L the slip carries `(αρ/2)V`, while the material carries
    `w v` (`w₀ = 3/2` or `2`).
  * Under JC-1 the slip carries no linear momentum: doubling A
    quadruples its current.
* **Moving rest frame.** Slip is a frame reading of A, `e′_μ = A_μν u^ν`.
  * A material crossing a static Clebsch vorticity reads slip `−u^y b_z`.
  * A no-slip law written in the metric frame turns uniform tangential
    drift `w` into a slip field. That field has energy `P_c α w²/2` and
    still reads as slip `w` in the material frame. That would be a
    drift-to-slip channel rule, which [AMT-CHANNELS](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
    says no source supplies.
  * Face laws must therefore use the material's u. A material-frame PEC
    face is satisfied by `A = 0`.

## 4. Minimal interface exchange test

**Test card.** Apply it to any candidate joint current.

**Setup.**

* A planar void face at `x = 0`, in the material's rest frame.
* Material and field fill `x < 0`; nothing occupies `x > 0`.

**Waves.**

* A first-order TE wave (`e ∥ ŷ`) arrives at angle θ. Use `cos θ = 4/5`
  and also normal incidence.
* A field wave reflects with amplitude R.
* A material shear wave with face velocity v leaves into the body. Its
  tangential impedance is any finite `Z > 0`. SC-1 at rest has
  `Z = √(μw)`.

**Conditions.**

* **Momentum:** total outgoing tangential momentum through the face is
  zero.
* **Face law:** one of those listed below.
* **Energy:** the power delivered to the face, `D_s = P_A + P_mat`, must
  be ≥ 0. It must be exactly 0 unless the face has a sink.
* **Angular momentum:** body angular momentum must be conserved.
* **Covariance:** the face must also be checked moving.

**Energy, exact for every face law with `P_c A`:**

    D_s = P_c A^{nt} (V_t − v_t).

This is traction times (slip minus material velocity). It uses AC-W2's
identity `P_A = P_c A^{nt} V_t`. The face laws:

* **No sink, two coefficient-free laws.** Either (i) A-traction-free or
  (ii) no-slip `V_t = v_t` gives `D_s = 0`.
* **Friction.** Traction `ζ(V−v)` gives `D_s = ζ(V−v)² ≥ 0`, but needs an
  unsourced constant ζ.
* **PEC, `e_t = 0`.** This gives `D_s = −4P_c² cos²θ E²/Z < 0`: energy
  created, for every finite Z.

Under (ii) the field wave converts to material shear with fraction
`4Z_A Z/(Z_A+Z)²`, where `Z_A = P_c α cos θ`. At normal incidence on SC-1
at rest this is `0.1302–0.1304` for SC-1a and `0.1137–0.1140` for SC-1b,
bracketed exactly.

### Angular momentum and spin with `P_c A`

The only skew part of the joint current is `P_c A`, so the torque density
is `2P_c A^ij`. Take a body bounded by void, with balanced momentum at its
faces. Using `div b = 0`:

    dL^ij/dt = 2P_c ∫ A^ij dV = −2P_c ε_ijk ∮ x_k b_n dA.

This statement is gauge-invariant. Local balance needs `b_n = 0` on void
faces.

* **Spin localization.** PP 1004's Clebsch spin can be localized with the
  potential `a = −α t_p λ dβ`; the check confirms `da = A` on jets. This
  gives a spin flux `S^kij = −2P_c(δ^ki a^j − δ^kj a^i)`. Its face couple
  can be gauged to zero on a face iff `b_n = 0` there. Shifting λ by a
  constant leaves A unchanged but moves the couple.
* **Static witness.** Uniform `b_z` in a unit cube, under law (ii): the
  material gains `dL^xy/dt = −2P_c b_z`, while the field's momentum
  density is zero.
* **Oblique TE.** Here `b_n = sin θ (E + R)`. It vanishes only for
  `R = −E`, the PEC face, whose `D_s < 0`. Laws (i), (ii) and friction for
  every ζ all leave `b_n ≠ 0`. At normal incidence `b_n = 0` for every
  law.

**Scoped no-go (exact).** Assume all of the following:

* PP's linear skew current is part of the joint momentum;
* the material is a couple-free Cauchy continuum such as SC-1;
* the field ends at void faces;
* the face law is linear, with finite material impedance.

Then an obliquely incident TE wave admits **no** face law that keeps both
`D_s ≥ 0` and the body's angular momentum. The escapes break one of these
assumptions:

* **Cosserat couple stress** (PP 159), which needs unsourced constants;
* **a field that continues through the face**, which means no exchange
  at all;
* **rigid confinement**, where an external body takes the couple.

### The same face under JC-1

**First-order coupling.** No first-order traction reaches the material,
so `v = 0`. PEC and PMC both give `D_s = 0`. The current is symmetric,
so angular momentum is conserved.

**PEC face.** This is NG 650's equipotential wall.

* **Normal field.** It also has `b_n = 0`.
* **Tangential radiation traction.** There is none, for TE or TM.
* **Normal traction.** It equals `2κ cos²θ E²`.

**Moving PEC mirror.**

* **Its own frame.** No energy flows through the face.
* **The lab.** For three boosts, the field power through the moving face
  equals `speed × radiation force` exactly, i.e. `N_μ J^μν u_ν = 0`.

**Holding SC-1's pressure.** At a PEC void face the field can hold the
pressure only if `p + κ(b_t² − e_n²)/2 = 0`. That needs `|e_n|² ≥ 2αs²`.
This exceeds the admissible-slip cap `α³` unless `s² ≤ α²/2`. Field
stress therefore cannot hold an unloaded void face open, which extends
SC1-ENERGY §4 to this field. NG's static balance uses its separate
electrostatic Φ and cavity charges.

## PROPOSED JC-1 — symmetric joint current

**A falsifiable joint law for intact SC-1 matter plus AC-W2's field; not
established.**

    T^μν = (e+p) u^μ u^ν + p η^μν   [+ SC-1 shear, memory, heat from their own lanes]
         + (P_c/α) [A^μα A^ν_α − η^μν (A:A)/4]

* **Bulk.** PP's skew column `P_c A` is a **field equation, not a
  momentum current**.
* **Void faces.** Total traction is zero (NG 651). The face is PEC in the
  material's rest frame (NG 650): `e′_t = 0` and `b′_n = 0`.
* **Background.** One background, SC-1's, with pressure `+P_c`.
* **Not added.** No `−P_c η` offset and no couple stress.

**Passes, exactly:**

* single-count background;
* causality for every observer on isotropic SC-1 states, as a sum of two
  dominant-energy currents, for every `m ≥ 0` and with no density window;
* bulk momentum, both directions, superposed and crossing;
* face power with `D_s = 0`;
* angular momentum;
* moving-face covariance.

**Predictions with no fitted constant.** κ cancels when they are stated in
field-energy units.

1. A void face reflects all field energy in its own frame, and tangential
   slip reflects with phase −1.
2. A field wave excites no material motion at first order at a void face:
   conversion is `0`, against `0.130/0.114` for J1-L with no-slip.
3. Radiation traction on void faces is purely normal. It is `κM^nn`
   instantaneously and `2u cos²θ` per area on average. A moving face gains
   exactly the Doppler work.
4. Static Clebsch vorticity never spins up a body.

**Costs and open items.**

* JC-1 drops PP 1854's momentum reading of `∂A = 0`. Per the
  [repo rule](../../AGENTS.md), this conflict is noted here instead of
  waiting for the sources to settle it.
* AC-W2's κ, fixed by the work of `P_c A`, loses its mechanical anchor.
  Without q closure nothing mechanical measures the slip amplitude, so κ
  is neither tested nor needed.
* The PEC face needs surface source densities for `∂A = 0`, playing the
  role of NG's cavity charges, carrying no energy or momentum of their
  own. Whether AMT supplies them is open.

**Falsifiers.**

* Measured first-order field-to-material conversion at a void face.
* A sourced couple-stress law.
* Tangential radiation traction at a void face.
* A sourced face law other than material-frame PEC.
* Loss of the dominant energy condition in anisotropic SC-1 states,
  which is the tangent lane's question.
* A closed q law that makes the slip amplitude observable. That would fix
  κ and test it.

**Not covered:**

* anisotropic SC-1 states;
* surface heat;
* q coupling;
* bonded interior faces, where no exchange happens;
* TM conversion under J1-L (a P–SV problem, not needed for the no-go).

## Reproduction

```sh
tools/ilk-remote --lane amt-joint --no-merge cake -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/amt_joint_current_check.py
```

2026-12-12, cake, one thread: **7/7 OK** in under 1 s. Everything uses
exact Fractions, with a guard that raises if a float appears. The seven
checks cover:

1. source pins and quoted lines;
2. the background split;
3. T1′ and its witnesses;
4. bulk momentum and slip versus material velocity;
5. void-face energy;
6. void-face angular momentum;
7. JC-1 faces and the moving mirror.

A scratch mutation run on cake applied five mutations. Each one failed one
to four checks; the script was not kept. The mutations were:

* the linear term forced on;
* `e + p` in the margin;
* the Λ reading in place of the Cauchy reading;
* κ set to the CM value;
* a reflected wave travelling the wrong way.

**Gate unchanged.** JC-1 is not a material solver. It supplies no
opening, birth, q transfer, or surface source law. The
[channel gate](AMT-CHANNELS.md#reproduction-and-gate) and the
[fresh freeze](../../.tasks/task-shatter-freeze.md) still apply.
