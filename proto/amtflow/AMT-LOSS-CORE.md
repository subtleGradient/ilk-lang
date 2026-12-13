# AMT-LOSS-CORE · can a recurrent smooth profile reach a lossless core, whatever the yield function?

2026-12-12 · follows [AMT-LOSS](AMT-LOSS.md) and [SC1-RECURRENCE](SC1-RECURRENCE.md) · analytic, **OURS**, on the R1 family
below, not a claim about AMT or nature · **Status: statements, proofs and check plan frozen in `d486498`; checks run, all pass (Results).**

**Question.** Suppose near rest the medium is a finite Maxwell relaxer (every `0<n<y_b` loses energy), but at larger
elastic strain it has a zero-loss branch (a "core") of arbitrary shape and yield function. Can a recurrent, smooth, fully
occupied profile that starts and ends in the relaxed cold medium contain core states?

**Answer in one line.** Not on the memory-smooth component that reaches infinity: there the strain `n` is identically 0,
because a connected profile must cross the lossy barrier `(0,y_b)` to reach the core and recurrence forbids any loss. This
holds for **every** yield function above `y_b`. A core therefore needs one of three things outside the theorem: a bridge
through other state variables (heat, density, an auxiliary variable) that removes the barrier, a surface where memory jumps
(a material interface), or a void. The first is a hypothesis of the theorem, the other two are real, open escapes; for the
interface one exact planar example is computed below, and a smooth spherical core is excluded. A bounded non-spherical static core (finite cylinder, smooth torus) is then constructed at the level of stress, SC1 inversion and budgets in [AMT-CORE-STATIC](AMT-CORE-STATIC.md): it exists there with a forced label deficit, its label compatibility is conditional on cited theorems, and its formation is not shown.

## 1. Setting

Signature `−+++`, `c=1`, flat space, fields as in SC1-RECURRENCE §1: unit `u`, label gradients `Ψ`, proper density `s>0`,
memory `γ` (positive, determinant one), `C = s^{2/3}h⁻¹`, `Y = γ⁻¹C`, thermal scalar `χ≥0`, and now any finite set of
**auxiliary internal variables** `a`. The full state is `w=(Ψ,γ,χ,a,s)`. Define

    n(Y)² = tr[(dev Y)²]  =  Σᵢ (λᵢ − mean λ)² ,     λᵢ = eigenvalues of Y > 0, Πλᵢ = 1.

`Y` is similar to a positive symmetric matrix, so it is diagonalizable with real positive eigenvalues; hence **`n=0` iff
`Y=I`**, and `n` is a continuous function of the fields (a scalar measure of elastic strain relative to memory).

**Closure family 𝔉 (R1 is a member).** The memory flow and loss are

    D γ = λ γ dev Y ,   s Dχ = Q ,   Q = Q(w,t) ≥ 0 ,    ∂_μ(sχ u^μ) = Q   (no heat flux),

with `λ=λ(w,t)≥0` continuous, `Q` continuous, `Q = ½ μ λ n² + Q_aux` for some `Q_aux≥0`, and `Dγ=0` at `Y=I`. R1 is
`λ=1/τ`, `Q_aux=0`, `μ=αs²`. The family allows any yield function, any dependence of `λ` on `Y,s,χ,a,t`, and any auxiliary
variable with its own nonnegative loss. The loss-free set is `Z={w: Q(w,t)=0}`.

**Hypotheses** (for a classical, lab-recurrent profile exactly as in SC1-RECURRENCE §1: `f(t+T,x+vT)=f(t,x)` for `u,H`, with
the tail conditions `∫_{A_R}H=o(R)`, `∫_{A_R}|z|²=o(R²)`):

* **H1 Full occupancy.** `s>0` on the whole spacetime `M=ℝ×ℝ³`.
* **H2 Memory-smooth.** `w` is continuous on `M` (no interfaces, cuts or jumps of any internal variable).
* **H3 Relaxed far state.** `n(x,t)→0` as `|x|→∞`, uniformly in `t`. (Automatic in R1; **not** automatic once `Q` has a zero
  set with `Y≠I`, because a uniformly prestrained far medium could sit in the core.)
* **H4 Near-rest barrier, uniform in everything else.** There is `y_b>0` with `Q(w,t)>0` for **every** admissible `w` and
  `t` with `0<n(w)<y_b`: for every `s>0`, `χ≥0`, auxiliary value and time. ("Finite Maxwell relaxation near rest.")

## 2. Statements and proofs

**Lemma 0 (what recurrence gives, any member of 𝔉).** `Q≡0` on `M`. *Proof.* `∂_μ(sχu^μ)=Q≥0`; the SC1-RECURRENCE §2 cutoff
argument uses only this identity, the recurrence of `u,H` and the shell bounds, so `∫φ_R Q → 0` for every `R`; `Q` is continuous
and nonnegative, hence zero. ∎ (`Q=0` for all `(x,t)` is a statement about the **whole history** on `M`, not only the final
state; it uses no property of `λ`.)

**Theorem 1 (dichotomy).** Under H1, H2, H4 and Lemma 0, on every connected component `K` of `M` the range `n(K)` is an
interval contained in `{0}∪[y_b,∞)`; hence either `n≡0` on `K` or `n≥y_b` on `K`. *Proof.* `n` is continuous on the connected
set `K`, so `n(K)` is an interval. By Lemma 0 each state on `K` has `Q=0`, so by H4 none has `0<n<y_b`. An interval missing
`(0,y_b)` lies in `{0}` or in `[y_b,∞)`. ∎

**Theorem 2 (no lossless core on the connected profile, regardless of the yield function).** Under H1–H4 and Lemma 0,
`n≡0` on `M`, i.e. `Y≡I`; then (with `Dγ=0` at `Y=I`) SC1-RECURRENCE §§2–3 apply unchanged and the profile is the static
relaxed medium with at most static heat. In particular no state with `n≥y_b` is ever reached, whatever `Q` is on
`n≥y_b`. *Proof.* `M` is connected, so Theorem 1 gives `n≡0` or `n≥y_b` everywhere. H3 forces values arbitrarily close to 0,
excluding the second case. ∎

**What each hypothesis contributes (necessary vs sufficient).**

* H4 is the only place the yield function enters, and it enters only below `y_b`. *Sufficient:* H4 with `y_b>0`. *Necessary
  for a core in a connected smooth profile:* the range `n(M)` is an interval containing 0, so **every** level `n*∈(0,n_max)`
  is attained at a loss-free state. A core therefore needs a zero-loss "bridge" at every strain level, and since `Q` at a given
  `n` depends on `(s,χ,a,t)` and on the orientation of `dev Y`, the bridge must run through those variables.
* **Heat parameter.** If `λ` depends on `χ` and vanishes at `χ=0` (a cold glass: `τ(χ)→∞` as `χ→0`), then H4 fails at the cold
  far state itself and `Z` contains the whole `χ=0` slice, which is connected. R1 has no thermal softening, so it satisfies H4.
* **Auxiliary variables and time.** A damage/phase variable `a` with `Q=0` at `a=a*` for all `Y`, or a rate switched off at some
  times, violates H4 by the same mechanism. A time-dependent rate is allowed provided H4 holds at every `t`.
* H3 is needed once `Q` has zeros with `Y≠I`: otherwise the far medium itself may be in the core, which is a different
  (pre-strained) problem. The discovery protocol starts unstrained, so it satisfies H3.
* Theorem 2 needs neither smallness of the core nor any property of `λ` above `y_b`. It does **not** show a recurrent state
  exists or that any closure with H4 is physically right.

**Proposition 3 (the escapes outside H1, H2).** (a) *Memory/auxiliary jump (H2 fails).* Theorem 1 applies to each memory-smooth
component. A component not touching infinity may have `n≥y_b` throughout. It must be bounded by a surface where `w` jumps,
carried with the material (memory is transported, `Dγ` has no spatial derivative, so a jump persists along each worldline), or
by a transforming front that would need to be shown dissipationless. Traction `S·ν` and compatible `[F]=a⊗ν` must be
continuous, and with a relaxed outside (`S=pI`) the core's shear traction on the surface must vanish (`dev S·ν ∥ ν`). In a
static state `⟨dev S⟩_core=0` over the core by the virial identity, which allows `n≥y_b` pointwise. (b) *Void (H1 fails).* The
material domain `{s>0}` may be disconnected only through a surface where `s→0`; reaching `s=0` from full occupancy is the
vacuum problem of [SC1-DOMAIN](SC1-DOMAIN.md) and [OPENING-TRACTION](OPENING-TRACTION.md), unresolved here. (c) *Smooth
spherical core excluded.* If the core component is a smooth spherically symmetric ball with symmetric `γ`, the label map and
`γ` are isotropic at the center, so `Y(0)=I`, `n(0)=0`, and by Theorem 1 on that component `n≡0`: a spherically symmetric
smooth core cannot have `n≥y_b` throughout. A shell, or a non-symmetric core with `n` nowhere small, is not excluded.

**Proposition 4 (quantitative crossing cost).** Let H4 hold in the quantitative form `Q ≥ c n²` for `0<n<y_b` (R1:
`c=α s_min²/(2τ)`), and suppose `n` is Lipschitz with constant `G` and a smooth profile has a core set `{n≥y_b}` of finite volume
`V>0`. Then at each time the heat produced in the barrier shell satisfies

    ∫_{0<n<y_b} Q dx  ≥  c y_b³ P_min / (3G),      P_min = (36π)^{1/3} V^{2/3}.

*Proof.* Coarea with `|∇n|≤G`: `∫_{0<n<y_b} n² dx ≥ G⁻¹∫₀^{y_b} s² H²({n=s}) ds`. For a.e. `s` the set `{n>s}` contains the core, so
its perimeter is at least `P_min` by the isoperimetric inequality; integrate `s²`. ∎ So a connected core costs a sustained
power `≥ c y_b³ P_min/(3G)`, which has to be supplied and exported; over one period that is the contradiction of Lemma 0. **Scope (corrected after review).**
This is a *lower* bound inside the smooth class `G<∞`. That it decreases as `1/G` does **not** show that a sharp transition is
nearly free: a bound tending to 0 is merely uninformative at `G=∞`. In 1D the bound is attained by a linear ramp (K2), so it is
the exact power per area of a *static-looking* ramp of slope `G`; but a layer with `Q>0` is not static (its memory relaxes on the
timescale `τ`), and the bound says nothing about (i) whether thin layers are compatible with the other equations, (ii) the heat of
*forming* a layer, or (iii) a genuine discontinuity, which is a different solution class that is not the `G→∞` limit of this
family. Whether a memory-jump interface is admissible and reachable has to be decided on its own conditions (jump conditions,
transformation-front production, formation), not by this bound. See [AMT-CORE-STATIC](AMT-CORE-STATIC.md).

**Source reading kept distinct.** R1's `Q>0` for `n>0` is OURS (see [AMT-LOSS](AMT-LOSS.md)). Nothing in the pinned source
supplies H4, a yield function, an auxiliary variable or an interface law. This note says only what any such closure must satisfy.

## Preregistration · frozen before any executable check

Checker `shatter/amt_loss_core_check.py` (nice, one thread, tosh, lane `amt-loss`, seeded). Pass marks fixed now:

1. **K1 `n` is a faithful zero.** 20 000 seeded pairs of positive definite `γ,C` with determinant 1: `Y=γ⁻¹C` has real positive
   eigenvalues; `tr[(dev Y)²]` equals `Σ(λᵢ−mean)²` to 1e-9 relative; `n=0` only for `Y=I` (min `n` over draws with `Y≠I` is
   positive; `Y=I` gives `n=0` exactly).
2. **K2 crossing-cost inequality.** 2 000 seeded random continuous 1D profiles `n(ξ)` crossing from 0 to `≥y_b`: measured
   `∫ c n² dξ` over `0<n<y_b` is at least `c y_b³/(3G)` with `G` the profile's maximum slope (tolerance 1e-9); a linear ramp
   attains it to 1e-9; widening a ramp by 10× raises the cost 10×, and cost → 0 as `G→∞`.
3. **K3 planar interface example.** Core `F=diag(f,1,1)`, `s=1/f`, `γ=diag(g⁻²,g,g)` against the relaxed outside (`s=1`, `Y=I`,
   `S=½I`). For `g∈{1.1,1.3,1.6,2.0}` solve `S_xx(f,g)=½` (exact R1 stress `S=bI−μ dev B`); report which `g` admit a solution
   `f≠1`. Require, for each solution found: traction continuity to 1e-12, in-plane compatibility, `n_core>0`, and R1's own loss
   `Q>0` there (so the core is stationary only under a closure with `λ=0` at that `n`). **No claim that this core is
   localized**: it is an infinite slab.
4. **K4 smooth spherical core.** For 2 000 seeded smooth radially symmetric fields (`γ=a(r²)I+b(r²)x⊗x`, unit determinant;
   isotropic `C` at the center), `n` at `|x|=10⁻⁴` is below `10⁻⁶` and decreasing to 0 as `|x|→0`; at a generic nonzero radius it
   is nonzero.
5. **K5 hypotheses are not decorative.** (i) R1: `inf Q/n²≥α s²/(2τ)>0` over seeded states with `s∈[10⁻²,10²]`, any `χ`.
   (ii) A cold-glass closure `λ=λ₀ χ/(χ+χ₀)`: exhibit `Q=0` at `χ=0` for a state with `n=0.4` and a connected zero-loss path
   from `n=0` to `n=0.4` at `χ=0`. (iii) A damage closure `λ=λ₀(1−d)`: same at `d=1`. Each must violate H4 and pass the path test;
   R1 must have no such path (every path from `n=0` to `n=y` has `∫Q dξ>0` bounded below by K2).
6. **Negative controls.** The K2 check with the bound computed using `G/2` must fail; K1 with a non-unimodular memory (`γ=C/2`, so `Y=2I`) must
   show `n=0` at `Y≠I`, i.e. fail the faithfulness test, which is why determinant one is part of the closure; K3 with a deliberately mismatched outside pressure must
   fail traction continuity.

Any change after seeing results is a new version. **No physical campaign, no claim about nature, wave speeds or the truth of
AMT.**

## Results · 2026-12-12 · tosh, lane `amt-loss`, nice, one thread, seeded

[Checker](shatter/amt_loss_core_check.py), [receipt](shatter/amt_loss_core.jsonl) (18 rows). **All pass.** One first-run
failure was a bug in my check (the "1000× sharper" line compared the scaled cost with 1 instead of the ramp's own `1/3`),
fixed without changing the frozen criterion, which is "cost scales as `1/G`".

* **K1.** In 20 000 draws `Y=γ⁻¹C` has real positive eigenvalues and `tr[(dev Y)²]=Σ(λᵢ−mean)²` to `2×10⁻¹⁴`; `n>0` in every draw
  with `Y≠I` (minimum `0.033`) and `n≈` the perturbation size near `I`. The negative control shows why unit determinant is part of
  the closure: `γ=C/2` gives `n=0` at `Y=2I≠I`.
* **K2.** `∫c n² ≥ c y_b³/(3G)` holds for all 2 000 random profiles (minimum ratio `1.000…`); a linear ramp attains it; widening a
  ramp 10× costs 10×, sharpening it 1000× costs 1/1000; the bound with `G/2` fails.
* **K3 (planar interface).** Core `F=diag(f,1,1)`, `γ=diag(g⁻²,g,g)` against the relaxed outside `S=½I`. Normal-traction balance
  has a root `f≠1` for all four memories: `g=1.1, 1.3, 1.6, 2.0` give `f=0.99865, 0.99638, 0.99358, 0.99033` and strain
  `n=0.243, 0.744, 1.56, 2.81`; traction continuity holds to `10⁻¹²` with no shear traction and unit determinants. **R1's own loss
  is positive there** (`Q=2.2×10⁻⁴…2.9×10⁻²`), so this core would relax in R1. It is stationary only under a closure with `λ=0` at
  that `n`, i.e. exactly the zero-loss branch of the question, and it sits behind a material surface where memory jumps from
  `γ` to `I`. This is an infinite slab, not a localized profile. A mismatched outside pressure breaks continuity, as it should.
* **K4.** In 2 000 smooth radially symmetric fields `n<10⁻⁶` at `r=10⁻⁴` and falls toward the center, while `n>0` at `r=0.5` in all
  2 000, so the vanishing is the center, as Proposition 3(c) says. A seeded sample from one smooth family, not a proof.
* **K5.** (i) R1's `Q/n²≥αs_min²/(2τ)` is definitional. (ii) A cold-glass rate (`λ→0` as `χ→0`) and (iii) a damage rate
  (`λ∝1−d`) each have `Q=0` along a whole path `n:0→0.4` and so violate H4. For R1, every one of 500 random paths from `n=0` to
  `0.4` dissipates at least `αs_min²y³/(6G)`.

## What is and is not established

* **Proved here (by hand, not machine-checked):** Lemma 0, Theorem 1 (dichotomy), Theorem 2 (no lossless core on the connected
  profile for any yield function above `y_b`), Propositions 3(c) and 4. Theorem 2 is the intermediate value theorem applied to
  `Q≡0`; the content is which hypotheses it needs (H1–H4) and what each escape must change. The checks above test the
  algebraic and geometric ingredients on seeded samples; they do not prove the theorems.
* **Necessary vs sufficient.** Sufficient to exclude a core on the infinity component: H1–H4. Necessary for a core to be
  reached on a connected smooth profile: a zero-loss state at **every** strain level `n*∈(0,n_max)`, i.e. a bridge through
  `s`, `χ`, an auxiliary variable, orientation of `dev Y`, or time, or else H2 or H1 fails.
* **Quantitative cost.** Under `Q≥cn²` and Lipschitz `n`, connecting costs power `≥ c y_b³P_min/(3G)`; the bound vanishes as `G→∞`
  (a sharp transition); **this does not show sharp interfaces are cheap** (the bound becomes vacuous at `G=∞`, see the scope note in Proposition 4). The memory-jump interface remains an open escape on its own conditions, not because of the `1/G` bound.
* **Still open, precisely:** (1) a **localized** non-spherical core (constructed at the stress level in [AMT-CORE-STATIC](AMT-CORE-STATIC.md); formation and label compatibility remain open) with `n≥y_b` throughout and zero shear traction on a
  bounding material surface (the slab has the first two properties but is not localized; the sphere is excluded; the
  intermediate shapes are not); (2) how such a core would be created from the unstrained start, since the protocol starts at
  `Y=I` and an interface with `[Y]≠0` needs a transformation front, whose dissipation is unconstrained here; (3) void-bounded
  components (SC1-DOMAIN); (4) heat/aux bridges, which depend on a closure we do not have; (5) heat transport and boundary
  supply, which SC1-RECURRENCE already lists.
* **Not shown:** that any closure has a lossless core, that the source supports one (it does not state H4 or its failure), or
  anything about nature or wave speeds. The conclusion is conditional on the family 𝔉 and on H1–H4.
