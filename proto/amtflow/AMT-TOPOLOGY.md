# AMT topology: can full occupancy hold protected winding or linking?

2026-12-12 · Sibling of [AMT-SPIN-FLUX](AMT-SPIN-FLUX.md); energy scaling is
a separate lane · [Module](shatter/amt_topology.py) ·
[Exact checks](shatter/amt_topology_check.py)

**No static protection.** Pinned AMT has no homotopy charge in full
occupancy, and none on domains with holes either: the pointwise tensor
target is contractible. A single global Clebsch pair forbids
vorticity helicity and makes every Ω-line's linking cancel. Every
localized state contracts to uniform rest through admissible states.
What looks like a charge (zeros of the slip, knots of Ω-lines, phase
vortices of the pair) is a label that admissible families create, destroy
or untie freely. Dynamical protection would need a transport law the
sources do not supply. The one law they do supply for Ω, Faraday in the
A sector, immediately leaves the Clebsch-liftable set.

Particles are **not** assumed to be cavities. Without a material vacuum,
q = 0 still matters. Smooth loads make every isolated zero of q an
infinitely distant throat of the S geometry. For an isotropic zero it is
AdS₂ × S² with equal radii. The throat can carry a conserved, real-valued
slip flux, but only under an S-covariant Gauss law. The sources select
neither that law nor the flat one. A throat touched from full occupancy is
born neutral.

## Setting

Conventions follow [AMT-CHANNELS](AMT-CHANNELS.md#from-fields-to-a-sample-and-back):
pinned upstream `02617fb`, `x⁰ = ct`, `η = diag(−1,1,1,1)`, constant rest
congruence u, `ℓ = c t_p`.

* **Full occupancy:** `0 < q ≤ 1` at every point of ℝ³. No region is
  declared empty and no species is assumed.
* **Localized:** U equals a uniform state outside a compact set.

Four levels are kept apart:

* **T**, the pointwise tensor value. This is what the stress `P_c(U−η)`
  sees.
* **F**, tensor fields with differential constraints: `dΩ = 0` and a
  Gauss law for the slip, in one of two readings (§5).
* **C**, Clebsch lifts, `v = L + V + R` with `R = λ dβ`,
  `Ω = dλ∧dβ` ([PP 105](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L105),
  [112](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L112)).
  The load ledger of [PP 151–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L151)
  then gives `q = 1 − (v₀²+|L|²)/c² − (|V|²+|R|²)/(αc²)`.
* **G**, different representations of the same U.

## 1. The admissible tensor target is contractible

The target is

    𝒯 = { S(u,q) + (α/c) u♭∧V − α t_p Ω :
          u future unit timelike, 0 < q ≤ 1, V ⟂ u, |V|² ≤ αc²(1−q), Ω ∈ Λ²(u⊥) }.

Pointwise, Ω is unrestricted.

* **q < 1.** `η⁻¹S` has eigenvalue q on u and `1/q` on u⊥. So u, q, V
  and Ω are continuous functions of U, and 𝒯 has ten dimensions there.
* **q = 1.** `S = η` and `V = 0`, so u is invisible and
  `U = η − α t_p Ω`. This is a five-dimensional stratum: simple,
  magnetic-type two-forms.
* **Determinant.** `det U < 0` throughout, from the
  [independent exclusion](AMT-CHANNELS.md#c3--no-matched-free-face-trace).

**Contraction (ours).** Scale every load by `s ∈ [0,1]` with β fixed:
`v₀, L, V, λ → s·(…)`. Then

    q_s = 1 − s²(1 − q),   V_s = sV,   Ω_s = sΩ,   H_s(U) = S(u, q_s) + sA.

* **Admissible.** `|V_s|² = s²|V|² ≤ αc²(1−q_s)`. Also `q_s ≥ q`, so
  the path moves away from q = 0.
* **Well defined on 𝒯.** On the q = 1 stratum `H_s` does not depend on u.
  Near it, the u-dependent coefficient obeys `1/q_s − q_s ≤ 2s²(1−q)/q`.
* **Endpoints.** `H_1 = id` and `H_0 = η`.

So 𝒯 deformation-retracts to η and `πₙ(𝒯) = 0` for every n. Every map
from any domain into 𝒯 is null-homotopic, so U has no degree, winding,
Hopf or Skyrme number, with or without holes. Since `det U < 0` along the
whole path, the image in GL(4) is null too. Reading U as a frame adds no
`π₃(O(4))` winding.

**What is not in the target.**

* **The rest triad.** It is a reading frame; U does not depend on it. A
  `π₃(SO(3))` texture would need a Cosserat micro-rotation state, which
  [AMT-SPIN-FLUX](AMT-SPIN-FLUX.md#a-spin-store-would-need-a-new-variable)
  found unsupplied.
* **β alone, and the director.** The "unit Clebsch spinor director" of
  [CM 809](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L809)
  is a separate field; see [ALT-CHARGE-MAP](ALT-CHARGE-MAP.md).
* **Gradient directions `Dλ/|Dλ|`.** The radius rewrite assumes
  orthogonal gradients and `|Dλ| > 0`
  ([PP 122–126](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L122),
  [AMT-CHANNELS](AMT-CHANNELS.md#source-and-assumption-ledger),
  L6 806–817). These are hypotheses of a rewrite, not state constraints,
  and they cannot become constraints on localized states:
  * Under `|Dλ| > 0` alone, λ cannot decay, since a decaying λ has a
    critical point (check 6).
  * Under both hypotheses, R and Ω vanish. Every gradient line of λ runs
    to infinity, orthogonality keeps β constant along it, and β is
    constant outside the support (paper).

## 2. What the Clebsch lift adds

### The gauge of U is β-reparametrization

With `w = dh + bare` and v₀ fixed, U sees the pair only through |R| (via
q) and `Ω = dR`. A map of the (λ, β) plane preserves U for every state
iff it fixes `θ = λ dβ`. Since

    L_Xθ = (λ ∂_λ X^β) dλ + (λ ∂_β X^β + X^λ) dβ,

a vector field X does so iff

    X = f(β) ∂_β − λ f′(β) ∂_λ.

Check 3 runs three such fields and both remap generators. The finite
form is `(λ, β) → (λ/g′(β), g(β))`. The gauge of the lift is therefore
reparametrization of β, with λ transforming as a density. Add
[PP 1024's](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1024)
U(1), which only trades between dh and bare slip and leaves the dressed
split fixed.

Some state-dependent changes `R → R + dχ` with `|R + dχ| = |R|` also
keep U, for example rotating a constant R on a curl-free patch. They are
the load-partition ambiguity of AMT-CHANNELS, not a group acting on the
plane.

**The remaps are not gauge.** AMT-SPIN-FLUX's remaps `(λ, β+2c₄λ)` and
`(λ+c₂β, β)` preserve `dλ∧dβ`, but they shift R by `d(c₄λ²)` and
`d(c₂β²/2)`.

* They change q at the check jet, whether or not L is compensated to
  keep v fixed.
* At `β = 1/2` the second remap sends the jet to `q < 0`, outside the
  domain.
* They are representation changes of A only. They are valid where q is a
  diagnostic, as in that audit's wave sector.

**Polar charts.** Take `(λ, β) = (I, θ)` with θ undefined where I = 0.
This gives a smooth `R = ½ Im(ψ̄ dψ)` with `ψ = √(2I) e^{iθ}`: a
superfluid current. The windings of θ are vortex lines of ψ, its zero
sets. Every constant ψ is at rest, so the rest values fill ℂ, which is
contractible. A superfluid pins |ψ| to a circle with a potential; the
ledger has no such potential, so the vortices are unprotected.

### Two global constraints the tensor does not have

* **Zero helicity.** `R∧dR = λ dβ∧dλ∧dβ = 0` pointwise. For decaying Ω the
  helicity `∫ a∧Ω` is the same for every potential a. Hence `H(Ω) = 0` on
  every liftable state.
* **Budget.** `∫_Σ Ω = ∮_{∂Σ} R` and `|R|² ≤ αc²(1−q) − |V|²`. The
  Ω-flux through any surface is bounded by the load deficit along its
  rim. The tensor allows any Ω at q = 1, but a liftable state has
  Ω = 0 wherever q ≡ 1 on an open set.

**Exact witness (check 4).** Take

    b = ⋆Ω = δ e^{−r²/2}(zx − y, zy + x, 2 − x² − y²) = curl[δ e^{−r²/2}(−y, x, 1)],   q = 1.

It is admissible at every point but violates both constraints.

* **Budget.** Its flux through the disk `z = 0, s < ρ` is
  `2πδρ² e^{−ρ²/2}`, although at q = 1 R must vanish on the rim.
* **Helicity.** It is `2π^{3/2} δ²`. This obstruction remains for any
  q < 1 and any budget.

So the liftable fields are a proper subset of the pointwise-admissible
fields. Topology of tensor states and topology of lifts differ, and
neither carries a homotopy charge.

## 3. Linking of Ω-lines under one pair

The Ω-lines are the fibers of `Φ = (λ, β): ℝ³ → ℝ²`. Take regular values
p ≠ p′ whose fibers are compact. Paper argument (ours, Pontryagin-type):

* `(Φ−p)/|Φ−p|` maps the complement of `Φ⁻¹(p)` to S¹, with winding +1
  on each meridian. Φ is constant on a component of `Φ⁻¹(p′)`, so its
  winding there is 0. **Every Ω-line has zero total linking with every
  other whole fiber.**
* Push a component `K_i` of `Φ⁻¹(p)` to a nearby fiber. The same argument
  gives **`fr(K_i) + Σ_{j≠i} lk(K_i, K_j) = 0`** over the components of
  one fiber.

Knotted fibers and linked components exist, but each is cancelled by
twist. The total framed linking, the Hopf-type count, is zero. This is the
per-tube form of the zero helicity density.

All of it is removable. The contraction only rescales λ, so `Φ_s` keeps
the same fibers while `Ω_s → 0`. The knot is not untied; its field fades.
That is a homotopy of states, not an isotopy of lines.

Helicity needs a second pair, `R = λ₁dβ₁ + λ₂dβ₂`, or a spinor or S²
director. Neither is in the pinned single-pair ledger, and adding one
changes that ledger.

## 4. Static homotopy, dynamical conservation and pair creation

| Candidate | In full occupancy | Static protection | Conserved by | Pair creation |
|---|---|---|---|---|
| Degree, winding, Hopf or Skyrme number of U | — | none: `πₙ(𝒯) = 0` | — | — |
| Ω flux through closed surfaces | always 0 (`Ω = dR`, `H²(ℝ³) = 0`) | — | — | — |
| Ω helicity, total fiber linking | 0 on every liftable state | — | — | — |
| Knot type of an Ω-line; linked fiber components | yes, with compensating framing | none | isotopy, **if** λ and β are carried by a smooth flow: not supplied | none under transport; free otherwise |
| Slip helicity `∫V·curl⁻¹V` | yes, real-valued | none | only as part of the total optical helicity of a free A sector without the lift | — |
| Zeros of V, PP 1534's "winding number" of `U_0i` | yes | only the index sum on a sphere where V ≠ 0 | nothing supplied | free: exact fold, indices −1 and +1 |
| Zeros of b on liftable states | generically curves (rank-≤1 locus, codim 2) with no index | — | — | critical circles |
| θ winding, vortex lines of ψ | yes | none (contractible rest set) | — | free |
| Rest triad or micro-rotation, `π₃(SO(3))` | not a state | — | — | — |
| Slip flux through a q = 0 throat | needs a q = 0 point (§5) | not a homotopy charge; a real flux that blocks contraction only inside the S-Gauss set | S-covariant Gauss law only | born neutral |

### Faraday leaves the liftable set

In the source-free A sector (`dA = 0`; [AMT-CHANNELS C1](AMT-CHANNELS.md#c1--first-order-orientation),
[AC-W2](AMT-WAVE-CURRENT.md)) the spatial–temporal part reads
`t_p ∂_t Ω = dV`. Taking `R + (τ/t_p)V` as the potential at time τ gives

    dH/dτ = (2/t_p) ∫ V∧Ω     at τ = 0.

Exact data (check 5): `λ = δ e^{−r²/2}`, `β = z`,
`V = ε e^{−r²/2}(−y, x, 0)`, with `div V = 0`. Then
`dH/dτ = 2δε π^{3/2}/t_p ≠ 0`. The two integrals `∫R∧dV` and `∫V∧Ω`
agree exactly, as integration by parts requires. The first-order Taylor
field at `τ = t_p δ/ε` is exactly the helical witness of §2.

So the liftable set is not invariant under the only Ω law the sources
give. One of three things must hold:

* the Clebsch pair is not the state;
* the pair needs its own evolution law, constraining V against Ω. The
  integrated condition is `∫V·b = 0`; the pointwise condition, preserving
  `R∧dR = 0`, is stronger;
* the A sector is not the evolution.

**Frozen-in transport.** If λ and β were both carried by a smooth flow,
the fibers would move by diffeomorphism. Knot types and linking would then
be conserved by isotopy, not by topology. No Arnold energy bound follows,
since H = 0. Whether a knotted zero-helicity tube has an energy floor
(Freedman–He type) depends on the energy functional. That is the
energy-scaling lane's question.

### Pair creation without obstruction

Take `V_ε = (x² − ε, y, −z − 2xz)`, which has `div V_ε = 0` (check 7).

* For ε < 0 there are no zeros.
* At `ε = 1/9` there are zeros at `(±1/3, 0, 0)`. The Jacobian
  determinants are `−10/9` and `2/9`, so the indices are −1 and +1.

The index sum is a static fact about any sphere on which V ≠ 0.
Individual "charges" appear and disappear freely. At small amplitude, and
cut off away from the fold, the family is admissible in full occupancy.

## 5. What may fail at q = 0 without a material vacuum

Here q = 0 is not a hole. The loads saturate
([PP 518](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L518)),
and the theory stops
([PP 2307](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2307)).
The point leaves the domain, but no region is declared empty.

1. **Tensor.** The spatial entries `1/q` diverge, while `q² det U` stays
   finite. There is no continuation law, so evolution stops there.
2. **Domain.** The theory applies on `X = {q > 0}`. A zero set Z makes
   `X = ℝ³ ∖ Z` lose simple connectivity (lines) or gain H² (points).
   Homotopy charges still vanish because the target is contractible. Only
   flux-type, cohomological quantities can appear.
3. **S geometry (ours, reading S as the metric as PP does).**
   * **The zero is a throat.** The loads are smooth, so
     `q = 1 − Σ(squares)` is smooth and nonnegative. An isolated zero
     therefore vanishes at least quadratically. For `q ≈ κr²` the spatial
     S metric is

         δ/q = (1/κ)[(d ln r)² + g_S²],

     with `g_S²` the unit round metric. The point is infinitely far away,
     at the end of a cylinder of cross-section area `4π/κ` (checked).
   * **Equal-radius AdS₂ × S².** The lapse is `√q c = √κ c r`, so the
     `(t, ρ = −ln r)` block is AdS₂ of radius `1/√κ`. Near the zero the S
     geometry is AdS₂ × S² with equal radii: Bertotti–Robinson, the throat
     of extremal Reissner–Nordström, with total scalar curvature 0.
   * **Other zeros.** For `q ≈ κ(n̂) r²` with an anisotropic Hessian, the
     sphere is squashed, with area `∫_{S²} dA/κ(n̂)`. At a degenerate zero
     the cross-section grows without bound as r → 0.
4. **Flux through a throat.**
   * **Ω:** zero, because R is global on X.
   * **Slip, flat Gauss law or flat dressing** (`div V = 0`,
     [AMT-CHANNELS](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)):
     zero. `|V| ≤ c√α` is bounded and small spheres have vanishing
     coordinate area.
   * **Slip, S-covariant Gauss law**
     `∂_i(√|S| A^{i0}) = 0 ⇔ ∂_i(V_i/q) = 0`: possible. `V = κQ r̂` is
     bounded with `|V| = κQ`, and it carries `(α/c)·4πQ` through every
     sphere for any real Q (check 8). A saturating scalar load completes
     the ledger: `v₀² = c²(1 − κr² − κ²Q²/(αc²))`. Its flat divergence is
     `2κQ/r ≠ 0`, so it violates the flat dressing. Under both laws at
     once the flat law already forces zero flux.

   [AMT-CONNECTION](AMT-CONNECTION.md) found no rule that fixes the
   symmetric connection, and the dressing here is flat. **Which Gauss law
   applies is unselected.**
5. **Even the S-covariant flux is not a particle charge on its own.**
   * It is real-valued, not quantized.
   * Stokes conserves it while the law holds and the throat persists.
     Within that constrained set, `Q ≠ 0` blocks contraction to rest.
     Closing the throat would put the point back in the domain and force
     zero flux, while the flux through a fixed sphere varies continuously
     along any path. The scaling path itself leaves the S-Gauss
     constraint. **This is the only obstruction found.**
   * Without a throat it disappears. With `q > 0` everywhere the S-Gauss
     set is contractible too: scale `W = V/q` and the other loads, then
     solve the ledger for `q_s`, a quadratic with one root in `(0, 1]`
     (paper).
   * A throat formed by q touching 0 from full occupancy has Q = 0, since
     the sphere's flux was zero while the point lay in the domain.
   * ± pairs need a zero set that carries through-flux to split. That is
     the q-analogue of [ALT-CHARGE-BIRTH C5 and C7](ALT-CHARGE-BIRTH.md),
     and no law is supplied.
6. **Load direction at q = 0.** The saturated loads lie on the unit
   sphere of the ten load components. That is S⁹, or a contractible
   hemisphere if `v₀ ≥ 0` is a magnitude, and `π_{≤3}(S⁹) = 0`.
   * Identifying all q = 0 states as one vacuum gives S¹⁰ for signed v₀,
     or a contractible space for `v₀ ≥ 0`. Either is trivial in three
     dimensions.
   * If saturation were confined to one three-component channel, such as
     pure slip, the identification would give `B³/S² = S³` with
     `π₃ = ℤ`. A nonzero degree then needs the map to reach the vacuum
     point, that is, q = 0 somewhere.

   So "particles are cavities" is exactly the extra assumption that would
   manufacture a winding. Full occupancy cannot.

## Against the sources

* **[PP 101](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L101), 107.**
  They call λ dβ "topological twisting". With one global pair that
  twisting has zero helicity (§2).
* **[PP 518](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L518) and [575](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L575).**
  PP puts phase defects at q → 0 and says the incompatibility "dissolves"
  as q → 1. This agrees: full occupancy protects nothing.
* **[PP 731](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L731).**
  It asks for a multivalued displacement (a Burgers vector) around a
  Clebsch vortex core. The pinned state stores velocities and the tensor,
  not a displacement, and an isotropic continuum has no lattice to
  quantize b. **Not evaluable here.**
* **[PP 1534](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1534).**
  It names the winding of `U_0i` as charge. As zeros of V it is created
  in pairs freely (§4). As a boundary winding it needs a q = 0 surface or
  throat (§5).

## Predictions and falsifiers

**Predictions.**

* Topology alone cannot keep any localized full-occupancy state of pinned
  AMT from relaxing to rest. Persistence must come from a transport law or
  from energy.
* A persistent knotted Ω-tube in a single-pair state has zero helicity,
  with its framing cancelling its linking component by component.
* Faraday evolution of the A sector from generic liftable data produces
  helical Ω at first order. A simulation that keeps the pair must show
  where Ω departs from Faraday.

**Falsifiers.** Each of these would reopen the question:

* a sourced second Clebsch pair, spinor or micro-rotation field in the
  state (reopens helicity and `π₃`);
* a sourced S-covariant Gauss law, with laws for throat formation and
  splitting (throat flux becomes a conserved charge; quantization stays
  open);
* a sourced frozen-in evolution of (λ, β) (Ω knot type becomes
  dynamically conserved);
* a q = 0 vacuum identification, which is out of scope here.

## What this does not settle

* **Energy.** Energies, barriers and Derrick scaling belong to the energy
  lane. The contraction only lowers the ledger density `P_c(1−q)`
  pointwise by s².
* **A twisting congruence.** If u is not hypersurface-orthogonal,
  `Ω = Dλ∧Dβ` is not closed. Constant u is assumed throughout.
* **Open cavities.** Material-vacuum interiors are treated in
  [ALT-CHARGE-MAP](ALT-CHARGE-MAP.md) and
  [ALT-CHARGE-BIRTH](ALT-CHARGE-BIRTH.md).
* **Curved backgrounds and the connection completion.**
* **What the checks cover.** §3's linking statements and the S-Gauss
  contraction are paper proofs. The checks cover helicity densities and
  integrals, the gauge, the contraction, the fold and the throat.

## Reproduction

```sh
tools/ilk-remote --lane amt-topology --no-merge cake -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/amt_topology_check.py
```

2026-12-12, cake, one thread: **8/8 OK** in under 0.1 s. Everything uses
exact Fractions. Gaussian integrals are rational multiples of
`(2π/m)^{3/2}`. The six AMT-CHANNELS blob pins are checked, with 12 quoted
source lines. The eight checks cover:

1. sources;
2. the tensor-target contraction, in two boosted frames and on the q = 1
   stratum;
3. the gauge of the lift;
4. the single pair's helicity ban and the helical witness;
5. Faraday leaving the lift;
6. contraction of a localized Gaussian state;
7. the slip-zero fold;
8. the q-touch throat.

A scratch mutation run on cake applied eight mutations. Each was caught by
one to three checks:

* a linear instead of quadratic q path;
* `λ·g′` instead of `λ/g′`;
* a sign flip in the Gaussian derivative;
* a sign flip in the Liouville drift;
* a sign flip in the radial divergence;
* the helical witness without its axial component;
* a slip that is not divergence-free;
* a fold that is not divergence-free.

The scratch script is not kept.

**Gate unchanged.**
