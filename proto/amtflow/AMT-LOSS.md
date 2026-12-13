# AMT-LOSS · does the source force shear loss, or can a solid branch keep order reversibly?

2026-12-12 · independent source reading · feeds the U-questions on [state](AMT-STATE.md) and
[recurrence](SC1-RECURRENCE.md) · **Status: reading and predictions frozen in `d042bd3`; checks run, all pass (see Results).**

**Question.** [SC1-RECURRENCE](SC1-RECURRENCE.md) excludes localized recurrence in our closure partly because
R1 dissipates strictly: `Q = μ tr[(dev Y)²]/(2τ) > 0` whenever `Y ≠ I`. Is that positivity *in Binyamin's source*, or
is it our R1 extension of one linear sentence? And if it is ours, what exactly would a solid or high-De branch have to
change, and what observation would tell them apart?

## 1. What the pinned source contains

Sources are the pinned blobs: Cavitation Mechanics `47f8eb0` (CM), Preprint `03763ae` (PP), Lean v6.1 `34f36f4` (L6), all
verified by `git hash-object` against the [channel audit's](AMT-CHANNELS.md#source-and-assumption-ledger) list.
Wave speeds are out of scope here (another lane).

The source speaks of loss in **four different registers**. They are not one constitutive law.

| # | Register | Where | What it says | What it does **not** say |
|---|---|---|---|---|
| A | **Time-domain law, linear, small strain** | CM [826–831](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L826), [949–957](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L949) | Maxwell: `(1+t_r ∂t)σ = 2μ t_r ε̇`, "every continuous medium possesses a finite relaxation time `t_r = η/μ`", `t_r = r_e/c`. | A finite-strain, objective or relativistic form; a rate that depends on the size of the deformation; any threshold. R1 supplies these (OURS). |
| B | **Frequency domain** | CM [962](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L962); L6 [3739–3758](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3739) (theorem 184, pure algebra) | `G′ = μ De²/(1+De²)`, `G″ = μ De/(1+De²)`, `De = ωt_r` (L6: `De_eff = De₀/α_s`). | An evolution law. These are the oscillatory response *of register A*; the Lean proves only the algebra of the two fractions. |
| C | **Tensor-level phase angle** | PP [1319–1343](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1319); L6 [3636–3646](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3636) | `Û_⊥ = α_s⁻² + iαt_pΩ`, `tan δ = α_s²αt_pΩ`, `De = 1/tan δ`: a ratio of two *field* components. The loss tangent is zero iff `Ω = 0` and nonzero for every `Ω ≠ 0` (`α_s ≠ 0`); its sign follows the sign of `Ω`, so it is not a dissipation. | A time derivative, a stored-deformation variable, a dissipation rate or heat. `Ω` is the Clebsch vorticity channel, not a strain relative to memory. |
| D | **Thresholds and ceilings** | PP [1347–1350](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1347), [1952–1960](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1952); CM [169–180](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169), [886–892](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L886), [1053–1061](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1053) | "Glass transition" as `De → ∞` (`α_s → 0`), "De = 1 glass-transition onset", Tresca 45° slip, "brittle viscoelastic fracture", "ultimate shear yield limit" as a fracture/VEV ceiling. | A flow rule, plastic strain, a hardening law or a sub-yield evolution. They are boundaries where the description ends. |

Two further statements cut the other way and must be kept:

* PP [537](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L537): the shear tensor,
  "operating in the relaxation limit", is the Israel–Stewart shear housing viscous friction `−2μσ^{μν}` (`σ` the shear
  **rate**). That is loss proportional to rate, zero only for shear-free flow.
* PP [1950](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1950): "the transverse wave
  is not energetically damped", its advection confined by geometry. A statement about one wave, not a constitutive law.

**The Lean stress is algebraic.** `constitutive_stress U = P_c(U − η)` and `hyperelastic_stress` (L6
[972–983](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L972)) are functions of the
instantaneous tensor: single-valued, memoryless, reversible. No Lean statement carries a rate, history or heat. So the
source has a reversible algebraic stress (L6) **and** a dissipative linear time-domain sentence (CM A), and never says
which governs a given state. That is the actual gap.

## 2. Verdict on the question as posed

1. **Not imposed as a finite-strain law.** No passage states strictly positive dissipation at every nonzero stored
   deformation. What is stated is a universal finite `t_r` in linear Maxwell form (A). Taken literally and universally,
   A gives `Q = σ:σ/(2η) > 0` at every `σ ≠ 0`, no reversible solid, and stress that relaxes on `t_r` at any `De`.
   `De ≫ 1` then means *the oscillation is faster than the relaxation*, i.e. the stored fraction `G′/μ` is high and the
   loss per cycle is `2π/De` of the peak storage. It never means zero loss.
2. **R1 is the finite-strain reading of A, and its positivity is ours.** R1 makes the rate algebraic in `Y = γ⁻¹C`, with a
   quadratic dissipation potential and constant `τ`. Source A fixes only the linear time constant. **The positivity is
   at `Y ≠ I`: elastic strain relative to the memory.** It is *not* at every nonzero deformation: after a held deformation
   has relaxed (`Y → I`), `C ≠ I` and both stress and loss vanish. "Stored deformation" must mean `Y`.
3. **A solid or yield branch is not excluded and not supplied.** D names thresholds without a sub-threshold law; L6 has a
   reversible algebraic stress; C has a loss tangent proportional to `Ω`. Any of these could be completed into a branch
   with `τ(Y) = ∞` on a set `Y ≠ I`. That would be **OURS**, needs a yield function and a flow rule the source does not
   give, and is a different law from R1, not a high-De limit of it: at fixed `τ`, `De → ∞` stays lossy.
4. **Why this matters for recurrence.** SC1-RECURRENCE §2 uses `Q = 0 ⇒ Y = I` as its first step. With a region where
   `Q = 0` but `Y ≠ I`, memory is frozen (`Dγ = 0`) and shear `Σ` is **not** forced to vanish, so the shear-free kinematics
   of §2 and the divergence argument of §3 do not start. Everything else in that note (budgets, trace virial, static heat)
   survives. What escapes is exactly the hypothesis "relaxation rate bounded below on `Y ≠ I`".
5. **Internal tension in the source, flagged not resolved.** CM [965](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L965)
   says elastic storage `G′/μ ≈ 69.5%` (muon, `De = 1.51`) "resists relaxation for 3.5×10¹⁷ cycles" and the proton
   (`De = 13.4`) is permanently locked. By B the cyclic loss is `Q_factor = G′/G″ = De`, an e-fold in `De/2π` cycles
   (0.24 and 2.1 cycles). If the lock is *topological* (crossings that cannot unknot) the stress can still relax while the
   topology stays; if it is *energetic storage*, B contradicts the cycle count. Which one is meant is a question for the
   source, not for us to decide.

## 3. What would settle it: a signed history test

Homogeneous simple shear at fixed volume (no pressure work), from rest memory. **Protocol P(γ₀, T_h):** apply shear
`γ₀` instantly, hold `T_h`, remove it instantly, then hold at zero shear. Observables: the signed residual stress
`R = σ(T_h⁺)` at zero strain, and the loop work `L = ∮ σ dγ`.

| Class | `R(γ₀,T_h)` | `L` | Signature |
|---|---|---|---|
| **Zero loss** (algebraic, L6) | 0 | 0 | single-valued `σ(γ)` |
| **Finite relaxation** (A, R1) | `−μγ₀(1−e^{−T_h/τ})` in the linear limit: **negative** for every `γ₀>0`, `T_h>0` | `μγ₀²(1−e^{−T_h/τ})>0` | `R/γ₀` independent of `γ₀`; grows like `T_h/τ` for short holds |
| **Yield surface** (elastic–perfectly plastic, shear yield `γ_y`) | 0 for `γ₀ ≤ γ_y`; nonzero only above, **independent of `T_h`** | 0 below `γ_y` | threshold in `γ₀`, no `T_h` dependence |
| **Infinite relaxation time** | indistinguishable from zero loss at fixed `T_h`; `R/(γ₀T_h) → 0` as `τ→∞` | → 0 | only the `T_h` scaling can exclude a long finite `τ` |
| **Frequency-dependent response** | not a separate class in the linear regime: `G*(ω)=iω∫G(t)e^{−iωt}dt` ties `G″` to the relaxation function | `πG″γ₀²` per cycle | `G″>0` somewhere ⇔ `G(t)` not constant; the step test and the crossover `G′=G″` at `ωτ=1` must give the same `τ` |

These separate **model classes**; no step of the protocol tests nature, and none contains a fitted knob (`τ` is read from
the data, not tuned). In R1's finite-strain form the same protocol has exact consequences, computed below.

**Exact obstruction (no simulation).** For R1, `Q = 0` iff `Y = I`. So a recurrent state needs shear-free motion
(SC1-RECURRENCE), **or** a closure with a rate-independent elastic region. The first is excluded for the reasons given
there; the second changes the law. The source supplies neither the region nor its flow rule.

## Preregistration · frozen before any executable check

Checks live in `shatter/amt_loss_check.py` (nice, one thread, tosh, lane `amt-loss`). Pass marks, fixed now:

1. **L1 linear Maxwell.** Integrate `σ̇ = −σ/τ + μγ̇` through protocol P with instantaneous jumps for
   `γ₀∈{.01,.1,1}`, `T_h/τ∈{.1,1,5}`. Require `R = −μγ₀(1−e^{−T_h/τ})` and `L = μγ₀²(1−e^{−T_h/τ})` to 1e-12 relative;
   `L` equals the time integral of `σ²/η` over hold plus post-unload relaxation to 1e-10; `R<0` and `L>0` in all nine
   cases; `R/γ₀` independent of `γ₀`.
2. **L2 other classes, same protocol.** Algebraic: `R=L=0`. Elastic–perfectly plastic with `γ_y=.05`: `R=L=0` for
   `γ₀≤γ_y`, `R≠0` and independent of `T_h` for `γ₀=.2`. Predicted and observed class separation must be exact.
3. **L3 frequency domain.** Steady oscillation of linear Maxwell at `De∈{.5,1,2,13.4}`: measured loss per cycle equals
   `πG″γ₀²` and `G′=G″` at `De=1`, to 1e-8; `G″>0` at every finite `De`; recompute `G*(ω)` from `G(t)=μe^{−t/τ}`.
4. **L4 R1 finite strain.** Simple shear `F=[[1,γ,0],[0,1,0],[0,0,1]]`, `C=FᵀF`, `α=1/137.035999084`, `τ=1`, `s=1`.
   Integrate `τγ̇=C−(trY/3)γ` through P for `γ₀∈{.01,.1,1}`, `T_h∈{.1,1,5}` (jump work by quadrature at frozen memory).
   Require: `R<0` and `heat>0`, `heat=0` for `T_h=0`; energy `∮σ_xy dγ = heat + μΦ_end` to 1e-9; `R/(μγ₀)→−(1−e^{−T_h/τ})`
   as `γ₀→0` (error `O(γ₀²)`); `L>0`. **Held deformation:** after `T_h=30τ` with `F` held, `Y=I` to 1e-12 and `Q<1e-12`
   at `F≠I`: positivity is at `Y≠I`, not at every deformation.
5. **L5 source arithmetic.** From CM's `De_μ=1.51`, `De_p=13.40`: reproduce its `G′/μ` (69.5%, 99.5%) and `G″/μ` (46%);
   report `2π/De` and the e-fold cycle count `De/2π`; compare with the stated `3.5×10¹⁷`. Arithmetic only, with the
   conditional wording of §2.5.
6. **Negative controls.** A deliberately zero-loss closure must make L1's loss test fail; a closure with `τ` doubled must
   make L1's `R` identity fail; a yield closure must make L2's class test fail.

Any change after seeing results is a new version. **No claim** follows about nature, wave speeds, a recurring lump, or the
truth of Binyamin's theory; this tests which of two readings of his text a closure implements.

## Results · 2026-12-12 · tosh, lane `amt-loss`, nice, one thread

[Checker](shatter/amt_loss_check.py), [receipt](shatter/amt_loss.jsonl) (18 rows), NumPy/SciPy DOP853 at `rtol 1e-13`.
**All 18 pass.** Two first-run failures were bugs in my check, not results, and are disclosed rather than hidden:
the held-deformation test demanded `max|C−I|>1` when its value is exactly 1 for `γ=1` (the frozen intent is `C≠I`; now
`>0.5`), and the "doubled τ" control compared equal multiples of τ instead of the same absolute hold time (now `T_h=1`
with `τ=2`). No other mark moved.

* **L1.** Linear Maxwell through P: `R = −μγ₀(1−e^{−T_h/τ})`, `L = μγ₀²(1−e^{−T_h/τ})` to 1e-12, equal to the integral of
  `σ²/η` over the hold and the later relaxation to 1e-10; `R<0<L` in all nine cases and `R/γ₀` is independent of `γ₀`.
* **L2.** Algebraic stress: `R=L=0`. Yield surface (`γ_y=.05`): zero below; at `γ₀=.2` `R=−μγ_y=−0.05μ`, `L=0.01375μ`,
  **identical for every `T_h`**. The three classes are separated by the predicted signatures.
* **L3.** Steady oscillation: loss per cycle `πG″γ₀²` and in-phase/quadrature moduli equal `iωL[G]` to 1e-8 at
  `De = .5, 1, 2, 13.4`; `G″>0` at every finite `De`. The step test and the frequency test describe one linear law.
* **L4 (R1, finite strain).** `R<0`, hold heat `>0` and loop work `>0` in all nine `(γ₀,T_h)`. Energy closes:
  loop work = hold heat + stored shear energy at unload (1e-9), and relaxing at zero strain converts **all** of that
  stored energy into heat (1e-9), memory determinant 1. `T_h=0` leaves no residual, heat or work. As `γ₀→0`,
  `R/(μγ₀)→−(1−e^{−T_h/τ})` with errors `7.3×10⁻⁶` at `γ₀=.01` and `7.3×10⁻⁴` at `.1`, so R1's linear limit is the
  source's Maxwell sentence. **Held deformation:** after `30τ` at `γ=1`, `Y−I<10⁻¹³`, `Q≈6×10⁻²⁹` while `C≠I`.
* **L5.** CM's quoted `G′/μ` (69.5%, 99.5%) and `G″/μ` (46%) follow from its own formula. The same formula gives
  `Q=De`, an e-fold in `0.24` (muon) and `2.1` (proton) cycles, against the quoted `3.5×10¹⁷`.
* **L6.** A zero-loss closure, a doubled-τ closure and a yield closure each fail the prediction they should.

## What follows, and what does not

* The strict positivity SC1-RECURRENCE uses is **R1's**: the finite-strain extension of one linear Maxwell sentence
  (CM A), at `Y≠I`. The source does not state it as a law for finite deformation, and nothing in the source forbids a
  rate-independent region; nothing supplies one either (yield and glass statements are thresholds, L6's stress is
  algebraic). "Positive at every nonzero stored deformation" is false for R1 in the literal sense (the held test) and
  true for elastic strain relative to memory.
* **What escapes recurrence, exactly:** the hypothesis that the relaxation rate is bounded below on `Y≠I`. Where it fails,
  `Dγ=0` with `Σ≠0` allowed, so §2's `Q=0 ⇒ Σ=0` and §3's divergence step do not apply. Budgets, the trace virial and
  static heat in SC1-RECURRENCE are unaffected. The branch would be OURS and needs a yield function and a flow rule.
* **Falsifier for a closure:** protocol P. Signed `R(γ₀,T_h)` and `L` decide the class: threshold in `γ₀` and no `T_h`
  dependence means yield; `R∝−γ₀(1−e^{−T_h/τ})` means finite relaxation; `R=0` at every `T_h` means zero loss, with
  `τ=∞` excluded only by the `T_h` scaling. These are model-class tests with no fitted knob; they do not touch nature.
* **Not shown:** that a solid branch yields a recurring state (the hyperelastic problem with frozen memory is untouched
  here and is the next question, with [AMT-SCALE](AMT-SCALE.md)); anything about nonlinear or relativistic Maxwell beyond
  R1; whether CM's cycle count is topological or energetic. Heat transport, boundary supply and tails remain separate
  escapes from SC1-RECURRENCE.

**Draft for Binyamin, unsent.** Your CM gives a universal Maxwell time, while the Lean stress is algebraic. For a
state at `De≫1`, does the stress relax at the rate `1/t_r` when the strain is held (as the Maxwell equation says), or
is there a rate-independent solid branch with a yield condition? A held-strain, signed-unloading measurement separates
them. If a branch exists, what is its yield function and what does it do beyond yield?
