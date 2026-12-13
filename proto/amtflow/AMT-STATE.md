# AMT state: what information determines the next observation?

2026-12-12 · [Work order](../../.tasks/task-shatter-state.md) ·
[Module](shatter/amt_state.py) · [Exact checks](shatter/amt_state_check.py) ·
Builds on [AMT-SPIN-FLUX's same-U witnesses](AMT-SPIN-FLUX.md#same-a-same-u-same-stored-state),
[AMT-TOPOLOGY](AMT-TOPOLOGY.md) and [SC1-RELAX](SC1-RELAX.md)

**Orthogonal pairs and a fixed bulk/shear split do not make the lift
unique.** The table row "orthogonal pairs + fixed partition: not
constructed" in AMT-SPIN-FLUX is now filled by an exact witness, **W3**:
two lifts with the same U, the same `|L|` and `|R|` pointwise, orthogonal
Clebsch pairs with `|Dλ| > 0` on both, and different proposed face powers
and couples. Every **sourced** reading we know of agrees on the two lifts:
the stress `P_c(U−η)`, JC-1's `κM`, and PP 155's radius `λ/|dλ|`. Only
our potential-built currents differ.

Two scoped uniqueness results narrow the ambiguity. To first order, every
same-U, fixed-split, liftable variation is a β-remap. Two smooth
same-U, fixed-split lifts that agree on a surface transverse to R agree
on the whole tube of R-lines through it. So the missing information is
boundary data plus a discrete branch, not a free field. No source
supplies a law that carries it.

**History.** Under PROPOSED R1, a cold parcel and a sheared-then-relaxed
parcel have the same density and the same stress, but different energy
density and wave speeds (**H1**). A stress-only or single-q isotropic
reading is therefore not a complete state for that material. One scalar,
the heat, is enough; it is visible in energy density.

## 1. Levels of sameness

| Level | Fixed | Source of the definition |
|---|---|---|
| Same skew field | `A`: V, Ω | AC-W2, κM |
| Same U | also q | PP 151–155 ledger, `P_c(U−η)` |
| Same U and split | also `v₀² + |L|²` and `|R|²` separately | PP 151's separate `P_dyn`, `P_shear` |
| Same stored state | the lift `(v₀, L, V, λ, β)` modulo `(λ/g′(β), g(β))` | AMT-TOPOLOGY gauge |
| Physically equivalent | every sourced observable, now and later | needs an evolution law; **not decided here** |

"Orthogonal" means L6's `h_orth` with `|Dλ| > 0`, as PP 155's radius
rewrite requires. Without `|Dλ| > 0`, a constant-λ lift has Ω = 0 and
trivially rotatable R.

## 2. W3: same U, same split, both pairs orthogonal (exact)

Write the profile through a parameter s:

    dx/ds = 4s²/(κ₀(1+s²)²),   Λ(s) = m(1+s²)/2,   ε(t) = ε₀ + ε₁t.

`x(s)` contains an arctan, but every field and x-derivative is rational in
s, since `d/dx = κ₀(1+s²)²/(4s²) · d/ds`. The checks are exact
rational-function identities in `(t, s, y, z)`.

| | Lift A | Lift B± |
|---|---|---|
| R | `εΛ dy` | `ε(±m s dx + (Λ − m) dy)` |
| L, v₀ | 0 | 0 |
| V | `t_p ε₁ Λ dy` | same |
| pair | `(εΛ, y)` | `(ε(Λ−m), β′)`, `dβ′ = ±m s/(Λ−m) dx + dy`, reparametrized by `g″/g′ = ±κ₀` |
| ∂a₀ | 0 | `(−αt_pε₁(±ms), αt_pε₁m, 0)` |

**Why it works.** In the class `R′ = P(x)dx + (Λ + k)dy`, same `|R|`
means `P² = −2kΛ − k²`. Same Ω is automatic. Liftability holds in two
variables. AMT-SPIN-FLUX's reparametrization test then says an orthogonal
pair exists iff `Λ′P = κ₀Λ²` for a constant κ₀. Squaring gives
`−kΛ′²(2Λ+k) = κ₀²Λ⁴`. That fails for W1's profile and for every
nonconstant polynomial profile: for Λ of degree n the sides have degrees
3n−2 and 4n. It holds
exactly on the profile above with `k = −m`, `P = ±ms`. For that profile
`k = −m` is the only shift: the ODE fixes `m′ = m`, and the check
confirms that `k = −m/2` fails.

**Checked** (both signs):

* q, V, Ω, `|R|²` and `|L|²` are equal as functions;
* `R∧dR = 0`, `div V = 0`, `dL = 0`;
* `∂_i a₀ = ∂_t a_i + αV_i` (Faraday-consistent Cauchy data), and `∂a₀`
  is closed;
* `A = da` agrees between the lifts;
* `0 < q < 1` at the test point `s = 2`;
* both pairs are orthogonal, and the reparametrized B pair has
  `|Dλ̃| > 0`;
* PP 155's radius `λ/|dλ|` agrees between the lifts.

The difference is `R′ − R = ε dχ₀` with `dχ₀ = (±ms, −m, 0)`: a pure
potential change `Λ_g = −α t_p ε χ₀`, a spacetime gradient in every frame.

| Observable at s = 2 (m = κ₀ = 1, ε₁ = 1/2000) | Source | A vs B± |
|---|---|---|
| `P_c(U−η)`, E, g, F, H | PP | equal |
| κM (JC-1 field current) | ours, function of A | equal |
| PP 155 radius `λ/|dλ| = |R|/|Ω|` | PP | equal |
| Belinfante x-face power `T_B^{x0}` | ours | differs by `±2P_c α t_p ε₁ m s` (`= ±1/137000`) |
| y-face power `T_B^{y0}` | ours | differs by `−2P_c α t_p ε₁ m` |
| `S_a` couple on x and z faces | ours | differs |
| canonical `T_c` | ours | differs |

## 3. When the lift is unique

**First-order rigidity (proof, identity checked).** A same-U, fixed-split,
liftable variation `δR = dχ` needs three conditions:

* `R·dχ = 0`, to keep `|R|`;
* `b·dχ = 0`, to keep `R∧dR = 0`, since Ω is fixed;
* `dχ` exact.

On a regular patch with `R × b ≠ 0`, for an orthogonal pair, `R × b = λ|∇β|²∇λ`. That identity is checked,
together with a non-orthogonal control. So `dχ ∥ ∇λ`, which gives
`χ = F(λ)`: the β-remap `(λ, β + G(λ))`. That remap changes `|R|²` at
second order by `F′²|∇λ|²` ([AMT-TOPOLOGY](AMT-TOPOLOGY.md#the-gauge-of-u-is-β-reparametrization)).
A same-U deformation must cancel this at higher order. W3 does so only
through a square-root branch: `P ∝ √|k|`. This supplies distinct lifts.
First-order constraints alone do not prove isolation in the full solution
space: higher-order corrections to a remap could preserve the norm.

**Boundary uniqueness (paper, standard).** `χ` obeys the Hamilton–Jacobi
equation `2R·∇χ + |∇χ|² = 0`. The surface Σ is non-characteristic iff
`R·n ≠ 0`. On Σ, `χ = 0` and `∇χ = 0` give characteristics along the
R-lines with `p ≡ 0`. A C² solution is therefore unique: same U, same
`|R|` and the same R on Σ imply the same R on the tube of R-lines through
Σ. At Σ, `|R|` and `R_tan` fix `R_n` up to its sign. The information
missing from U and the split is therefore **R's tangential part on an
inflow surface plus a sign**. That is boundary or history data.
Orthogonality does not remove it (W3). The same argument applies to L,
with `|∇ψ|` given.

## 4. Ambiguity by assumption

For each ambiguity, compare four readings: it is **absent** (nothing
carries it); it is a **derived constraint**; it is **independent
history** that needs its own law; or formulas that depend on it are
**nonphysical**.

| Ambiguity · witness | Absent | Derived | Independent history | Nonphysical | Verdict now |
|---|---|---|---|---|---|
| `a₀ + F(t)` · W0 | not stored, no law | no source fixes it | would be a stored scalar with no measured effect | yes: `T_B` normal traction depends on it | reject a₀-dependent formulas |
| β-reparametrization | — | U-gauge (AMT-TOPOLOGY) | — | yes | gauge |
| Lift rotation at fixed U and split, orthogonal (W3) or not (W1) | no lift transport law; Faraday leaves the liftable set | by R on a transverse surface plus a sign (§3) | only with a sourced lift law | every sourced reading agrees in W3; only our currents differ | not state until a lift law is sourced |
| Load split at fixed U · W2 | — | not from U | PP names separate budgets. [CM](AMT-CHANNELS.md#source-and-assumption-ledger) gives channel inertias (ρ vs αρ). If those enter momentum, the split is observable | P_c(U−η) and κM ignore it | **open**: the only lift-level datum with a sourced candidate observable |
| Heat after relaxation · H1 (R1) | — | not from stress or isotropic q | **needed**: equal stress, unequal future | — | one scalar, or full `T^μν` |
| Pair chart failure · W3 B at s = 1 | — | — | — | yes: λ′ = 0 and `dβ′` has a pole where R′ = ε(m,0) ≠ 0 and lift A is regular | not an event |

## 5. History: H1 under PROPOSED R1

Use s = 1, isotropic memory and a simple shear of amount k held to full
relaxation. The [held-strain identity](SC1-RELAX.md#2-state-and-algebraic-rates)
`s(χ−χ₀) = μ(Φ₀−Φ)` gives `χ = αk²/2`.

* **Cold parcel:** never strained, χ = 0.
* **Comparison:** both have `b = ½` and equal Cauchy stress.
* **Energy:** they differ by `sχ`.
* **Wave speeds:** both squared speeds scale by `(m+1)/(m+1+χ)`, for
  m = ½ and m = 1.
* **At every instant, not just at full relaxation:** R1's stress uses
  only `(s, B)`. A cold parcel suddenly deformed to the current B
  therefore matches the relaxing parcel's stress while differing in heat.

**Measurement.** Measure the transverse or longitudinal time of flight at
matched density and stress, or the energy density (calorimetry). A stress
probe at held strain cannot tell the parcels apart.

**Consequence for U1.** A rest isotropic AMT reading has one number q,
and both `E = P_c(1−q)` and `H = P_c(1/q−1)` are functions of it. No
continuous injective map takes R1's two isotropic rest numbers `(s, χ)` to
one q (invariance of domain). So if R1 describes the material, the
isotropic U is not its complete state. One more scalar is needed. Near
isotropy, the full rest `T^μν`, meaning `e` together with the stress,
determines `(s, B, χ)`. That follows from the implicit function theorem.
For axisymmetric B, a paper sketch shows the trace equation is monotone
in s for `α = 1/137`: `db/ds² = ½ + α(Φ − δΦ′) ≥ ½ − 3α/2`.

## 6. At q → 0: chart, order, material

| Event | What fails | Exact or sourced example | Discriminating measurement |
|---|---|---|---|
| Chart failure | the pair `(λ, β)`, not U | W3 lift B at s = 1; polar charts at `I = 0` ([AMT-TOPOLOGY](AMT-TOPOLOGY.md#the-gauge-of-u-is-β-reparametrization)) | none: every observable is a function of U, which is regular |
| Loss of order | U itself: `1/q` diverges; S-throat | [OPENING-TRACTION](OPENING-TRACTION.md): flat momentum flux `H = P_c(1/q−1) → ∞`; [AMT-TOPOLOGY §5](AMT-TOPOLOGY.md#5-what-may-fail-at-q--0-without-a-material-vacuum) | normal traction grows without bound; occupancy is unchanged |
| Missing material | SC-1's `s → 0`, `p = s²/2 → 0` | [OPENING-SOFTENING](OPENING-SOFTENING.md) | traction → 0; label density → 0 |

Since `q = s²` is excluded near rest ([U2](SOLUTION.md)), these are three
independent readings. Measure occupancy, order (q) and stress separately.
A vanishing pair variable is not a hole. Do not store a variable just
because a formula refers to it: λ, β and a₀ enter only through our
currents.

## 7. Smallest remaining state alternatives

1. **Field sector state = U (+ split).** The lift is bookkeeping, and
   lift-dependent formulas are rejected. This predicts JC-1 face exchange,
   no static face couple, and face power independent of the lift.
2. **U + transported lift.** This needs a sourced lift law, which is
   absent; Faraday already leaves the liftable set. It would predict
   W3-type face-power differences at the same U, and the spin-up
   `−2P_c b_z` of AMT-SPIN-FLUX.
   * **Discriminator:** a measured face couple or face power at matched U.
3. **Split as state.** This applies if CM's channel inertias enter
   momentum.
   * **Discriminator:** momentum density or inertia at the same U with
     different split, as in W2.
4. **Material heat.** The options are R1's scalar, heat as unresolved slip
   or vorticity of a deeper U, or no store.
   * **Discriminator:** wave speed at matched stress and density.
     R1 predicts `(m+s)/(m+χ+s)`; with no store the speed is unchanged.
   * A deeper field adds a relaxing short-wavelength fluctuation spectrum.

## What this does not settle

* Whether same-U lifts are physically one state. That needs an evolution
  law, and none is sourced.
* Global uniqueness. §3 is local and C²; W3 is local, on `s > 1`.
* Non-planar fixed-split witnesses.
* Whether CM's channel inertias belong in the momentum current.
* Whether R1 itself is right.

## Reproduction

```sh
tools/ilk-remote --lane amt-state --no-merge tosh -- nice -n 15 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  bash -c 'cd proto/amtflow/shatter && ilk-python -B amt_state_check.py'
```

2026-12-12, tosh, one thread: **6/6 OK** in under 0.1 s. Exact Fractions,
no tolerance.

**Mutations.** A scratch run on tosh applied six mutations; each was
caught by 1–4 tests:

* Jacobian κ₀ doubled;
* the sign of P flipped without flipping κ₀;
* the sign of `∂_y a₀` flipped;
* an extra `R_y` shift;
* V removed;
* heat given a pressure.

The scratch script is not kept.

**Gate unchanged.**
