# AMT channels: what can drive the medium?

2026-12-12 · [Work order](../../.tasks/task-shatter-channels.md) ·
[Kinematic audit](OPENING-KINEMATIC.md) · [Traction audit](OPENING-TRACTION.md)

**Obstructed.** The prescribed fields give a tensor, a candidate force
density and four fluxes. They do not give an evolution law for a material
mesh. In particular, in a fixed metric-rest frame the flat linear current
with solenoidal slip **freezes q pointwise**. A smooth transverse packet
violates both energy and normal momentum balance even after correcting a
first-order sign conflict. The boundary current also lacks a free-face
limit. These are separate failures.

The [exact checks](shatter/amt_channels_check.py) include a nontrivial
passing control and **PROPOSED AC-W1**, a minimal free-wave comparison
that restores the tested balances but has a spacelike **perturbation**
current. [The background-inclusive audit](AMT-WAVE-CURRENT.md) corrects
the interpretation: the total passes causality, but AC-W1 fails the
face-work and load-budget tests. That causal verdict uses the standalone
background only; see the [joint material and wave audit](AMT-JOINT-CURRENT.md)
before combining currents.
Neither is a candidate for the [resting-medium gate](../../.tasks/task-shatter-baseline.md).
The statements below concern specified reductions, not all possible
connections, constitutive laws or reference motions.

## Source and assumption ledger

Pinned [upstream](https://github.com/lilalittle/asymmetric-tensor/tree/02617fb634d5f106eee3da2daedf8ab296c72378)
`02617fb634d5f106eee3da2daedf8ab296c72378`, local subtree pull
`5edc9cd8e91e3618b22027ab6e0905c5aeb6fe02`, tree
`7b8736a85ba4f2066972d6a08726605353ce18c8`. The check verifies the six
source files against their Git blob IDs, including line endings. **PP**
is the preprint; **L6** is the standalone v6.1 Lean text. The
[Lean entry point](../../repos/asymmetric-tensor/AsymmetricTensor.lean#L8)
imports the **modular v5.9** development, not L6. This is an audit of
definitions and hypotheses, not a new Lean build.

| Source | What we take | What we supply or decline to infer |
|---|---|---|
| [PP 101–124](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L101), [131–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L131), [L6 796–817](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L796) | Three velocity channels, spatial exterior derivative, separate bulk and shear budgets. | Use the original rotational speed in PP 151. The radius rewrite in 155 needs L6's orthogonality and nonzero gradient hypotheses. |
| [PP 164–203](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164), [1022–1031](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1022), [L6 2448–2459](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2448) | Metric rest frame, spatial slip, dressed sum invariant under opposite exact shifts. | Our projection below assumes a fixed inertial frame and supplied harmonic data. A mesh velocity is not that split. |
| [L6 638–666](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L638), [846–864](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L846), [1357–1387](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1357) | `U_covariant` **code** and `U_hat` use minus the spatial wedge, agreeing with PP's matrix. `raiseBoth` flips mixed signs. | The comment at 660 has a plus. Use the definition. Project both gradients before assembly; the comoving bridge assumes their time entries vanish. |
| [PP 228–263](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L228), [423–425](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L423), [669–701](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669), [986–1009](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L986) | Stress deviation, covariant divergence, Minkowski raising for contraction and flat translation current; skew stress exchanges angular momentum with spin. | Test that flat current exactly as a possible closure. PP §5 only reduces to partial derivatives in a weak, flat limit. No extra convective, Maxwell or spin flux silently added. |
| [L6 1175–1239](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1175), [1275–1277](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1275), [2395–2404](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2395), [modular 241–284](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L241) | `DynamicClebschFields` requires zero divergence of the supplied entries; a homogeneous witness has α = 0. Noether reuses conservation. | This does not evolve h, λ, β or enforce the load ledger. The witness is not a test of the positive-α shear law. Raw-entry divergence is distinct from raised divergence. |
| [PP 818–843](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L818), [1838–1874](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1838), [L6 4695–4712](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4695) | Source-free □U, weak defect-free transverse pair, stated divergence and Bianchi identities. | Compare both signs. L6 `h_wave` assumes a second-order equation, which cannot decide their relative orientation. |
| [Cavitation Mechanics (CM) 142–167](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142), [1028–1039](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1028), [1143–1151](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1143) | Reference material inertia ρ, shear speed √α c; photon inertia αρ and zero static depletion; local moduli q times baseline. | Applying PP's instantaneous ledger to packets is a test, in tension with CM's photon statement. Neither changing inertia nor scaling moduli specifies how energy moves between channels. |
| [Nuclear Geometry (NG) 637–654](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L637) | Total Cauchy traction on an existing equilibrium surface. | No transient gap-side current or transfer law. The curl in NG's energy functional is not a definition of PP's internal wedge. |

## From fields to a sample, and back

Use coordinates `(ct,x,y,z)`, η = diag(−1,1,1,1), right-handed xyz,
`∂₀ = ∂t/c`. Take positive constants `c, ρ=ρ_τ, α, t_p`,
`ℓ = c t_p`, `P_c = ρc²/2`. Here ρ is a reference mass density, not a
transported density. Set `[β]=length`, `[λ]=speed`, `[h]=length²/time`
by choice of Clebsch units. Then `[Ω]=1/time`. A constant reciprocal
rescaling of λ and β changes none of the observables. `t_p` is not a
material Maxwell relaxation time.

1. Supply the metric congruence `u·u = −1`, oriented rest triad,
   background load speed `v₀`, a dressed one-form `w = dh + bare`,
   and the **separate** Clebsch pair λ, β with its charts, periods and
   boundary values. Equivalently supply `w = v − λ Dβ` if that total
   **relative** one-form and the pair are known. `D` is the spatial
   derivative in the rest slice: project a covector with
   `H_μ^ν = δ_μ^ν + u_μ u^ν`. Do not wedge arbitrary spacetime derivatives
   into the mixed slip slots. Our tests use constant u; a general rotating
   congruence need not even admit global orthogonal slices.
2. **Our dressing convention:** on a periodic Euclidean rest slice, for
   every nonzero Fourier mode set `L = k(k·w)/|k|²`, `V = w − L`.
   Thus `dL=0`, `div V=0`. Project **after** removing the rotational
   field. The pair `dh+dχ, bare−dχ` has the same split; its separate raw
   squares need not agree. Supply the physical split of the mean
   separately (the example packet specifies a polarized V and L=0).
   In a changing domain one needs boundary data for the potential solve
   and the harmonic circulations. The projection is a decomposition of
   given data, not a causal evolution algorithm.
3. Compute on the slice, with the two-form norm summing `i<j` once:

       R = λ Dβ,                    Ω_ij = D_i λ D_j β − D_j λ D_i β,
       v = L + V + R,               dv = dV + Ω,
       q = 1 − (v₀² + |L|²)/c² − (|V|² + |R|²)/(αc²).

   `|Ω|² = |Dλ|² |Dβ|² − (Dλ·Dβ)²`. Only for orthogonal gradients
   with `|Dλ|>0` may one substitute `λ² |Ω|²/|Dλ|²` for `|R|²`.
   Constant λ can give Ω=0 but R≠0. For example `β=y, λ=b` versus
   `h=by, λ=0` with the same `v=b dy`, zero V, zero background and zero
   wedge give deficits `b²/(αc²)` and `b²/c²`. Conversely, replacing
   b by −b in the first case keeps the matrix but reverses v. Shifting
   λ by a constant and compensating h can preserve v and Ω while changing
   q; that is **not** the neutral U(1) transformation of PP 1024.
4. On `0 < q ≤ 1` form the lower tensor

       S = η/q + (1/q − q) u♭⊗u♭,     A = (α/c) u♭∧V − α t_p Ω,
       U = S + A,                     S_rest = diag(−q,1/q,1/q,1/q).

   With the rest frame given, the seven dimensionless entries are
   `q=−U₀₀`, `V_i/c=−U₀ᵢ/α`, `t_p Ω_ij=−Uᵢⱼ/α` in `yz,zx,xy`
   order, as in [MEET sampling](shatter/material_sample.py#L9).
   Reassemble and require the entire matrix, including reciprocal
   diagonals and skew signs, and `|V|² ≤ α c²(1−q)`. This does not
   recover the remaining load partition, integrability or boundary data.
   [The executable](shatter/amt_channels.py) returns V and Ω in physical
   units. Save independent tensor samples **or** their generating fields,
   never both; derivatives require a recipe or neighboring values.
   Missing channels stay absent, including on moving [MEET frames](MEET-RESULTS.md).

For a passive comparison let Λ carry rest vectors into lab components.
Then `U_lab=Λ⁻ᵀ U Λ⁻¹`, `J_lab=Λ J Λᵀ`; pull U back with `Λᵀ U_lab Λ`.
Neither `−U_lab,00` nor its mixed entries are rest observables. The
checks boost the gradients, project out nonzero temporal derivatives,
assemble independently in the lab, and recover all seven entries.
Boosted rest still has `U=η`. [PP 1418–1437](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1418)
separately discusses **active** motion through the medium, which can
load L. No rule here turns a passive boost or bulk mesh drift into slip.

## Force, energy and moving faces

Take `J = η [P_c(U−η)] η` with both indices upper. Use the first index
for transport, even for skew entries. In the chosen fixed frame:

    E = J⁰⁰ = P_c(1−q),                 g_i = J⁰ⁱ/c = P_c α V_i/c²,
    F^E_j = c Jʲ⁰ = −P_c α V_j,         H = P_c(1/q−1),
    F^p_ji = Jʲⁱ = H δ_ji − P_c α t_p Ω_ji.

Here E and momentum flux have pressure units; g is momentum per volume.
For a directional derivative ∂ in this constant frame, the chain rule gives

    ∂q = −2(v₀ ∂v₀ + L·∂L)/c² − 2(V·∂V + R·∂R)/(αc²),
    ∂R = (∂λ)dβ + λ ∂(dβ),     ∂Ω = ∂(dλ)∧dβ + dλ∧∂(dβ).

Thus flat conservation requires

    ∂t E = −∂j F^E_j = P_c α div V,
    ∂t g_i = f_i = −∂j F^p_ji = P_c ∂i q/q² + P_c α t_p ∂j Ω_ji.

`f` has force per volume units. [PP 1843–1845](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1843)
instead calls `+∇H` the restorative force from a symmetric Cauchy
stress. Its sign is opposite to the isotropic contribution to `∂t g`
if H is the outgoing momentum flux. One cannot apply both as forces on
the same unknown. For varying u, differentiate all of S and A, including
u and the projections; local rest values alone are not derivatives.

**Moving face.** For unit spatial normal n, speed s along n, use the
level-set conormal `N=(−s/c,n)`. Integrating the conservation law over
a moving control volume subtracts the swept density times speed:

    power/area = c N_μ J^μ0 = n·F^E − s E,
    momentum flux_i = N_μ J^μi = n_j F^p_ji − s g_i.

These are outgoing rates per coordinate area and time. With the same n
on both sides, the jump must vanish **only** without surface storage,
tangential transport or a singular source. For a +x normal and an x boost of speed `bc`,
the transformed plane speed is `(s+bc)/(1+bs/c)` and the transported
four-flux `N J` must be divided by `γ(1+bs/c)` to restore a unit spatial
normal. The check includes a comoving plane and two sweeping planes.

For a material Cauchy stress σ (tension positive), material velocity w_m,
transported density ρ_m and total material energy E_m, the comparable
rates are `ρ_m w_m(w_m·n−s) − σn` and
`E_m(w_m·n−s) − w_m·σn + heat_flux·n`. Convection drops out at a
material face, **stress work does not**. Add field flux minus swept
field density only if independently carried. No such partition of J
is derived. In particular `N·u=0` tests a metric-comoving face; identifying
it with a material wall would be extra.

## Three obstructions

### C1 — first-order orientation

Let `V=V(x,t) dy`, `β=y`, `λ=r(x,t)`, `B=ℓ Ω_xy=ℓ r_x` (speed units),
with L and background explicitly absent. These are independent channel
amplitudes, not orthogonal spatial polarizations of V and R. We test the
sum of channel squares as printed; if pointwise `V·R=0` is required as
well, this scalar packet is only an algebraic instrument. Here `dλ ⟂ dβ`
on each slice. From `A₀y=−αV/c`, `A_xy=−αB/c` one gets directly

    ∂μ A^μy = (α/c)(∂₀V − B_x),
    (dA)₀xy = (α/c)(V_x − ∂₀B).

So both identities require `∂₀V=+B_x, ∂₀B=+V_x`. The printed pair at
[PP 1854–1869](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1854)
uses `div dV = grad div V − ΔV`, i.e. `∂j Ω_ij`, and **minus**
induction. That gives two minus signs, as in the
[earlier packet test](OPENING-KINEMATIC.md#test-2--the-preprints-coupled-transverse-wave).
Raw `∂μ U_μy` indeed gives `−(α/c)(∂₀V+B_x)`, but that is not the raised
current and does not fix `dA`. Reversing only one equation makes the
second-order problem elliptic in `(ct,x)`; reversing both preserves wave
speed c but reverses the signed transverse flux for a given V profile.

### C2 — the symmetric current cannot carry the changing load

In **three dimensions**, for smooth fields, constant parameters and
fixed u, `div V=0` forces `∂t q=0`. Taking the divergence of momentum
then gives `ΔH=0`: the double divergence of Ω cancels by antisymmetry.
On a periodic box H must be constant (integrate `H ΔH`); likewise for a
regular localized disturbance on all space with H→0. In the latter
case q=1, hence all velocity loads vanish. This rules out a localized
packet with the **exact** fixed-frame flat linear closure. It does not
rule out leading-order shear waves: the missing power and normal force
first enter at quadratic order. A moving metric, other stresses or a
non-flat current would require their own equations at that order.

**Reproducible counterexample.** Put `z=(x−ct)/ℓ`, `w=(x+ct)/ℓ`.
For σ=−1 (printed) or +1 (matrix) choose

    r = σ[p(z)+g(w)],      V = −p′+g′,     B = σ[p′+g′].

This solves the corresponding first-order pair exactly. It supplies the
otherwise missing integration mode in `∂₀r=σV/ℓ+function(t)` by the
profiles themselves. Use local jets `p(z)=δ z², g(w)=δ w³` at `z=w=1`;
they can be cut off smoothly away from the test. For `k=δ²/(αc²)`:

    (V,r,B) = δ(1,2σ,5σ),     q = 1−5k,     ℓ(∂₀q,q_x) = −k(20,28).

| Exact residual at that point | Printed σ=−1 | Matrix σ=+1 |
|---|---:|---:|
| `[cℓ/(αδ)] ∂μ A^μy` | 16 | 0 |
| `[cℓ/(αδ)] (dA)₀xy` | 8 | 0 |
| `ℓ(∂t E + div F^E)/(c P_c k)` | 20 | 20 |
| `ℓ(∂t g_x − f_x)/(P_c k)` | `28/q²` | `28/q²` |

The packet tests §13.1, not a claim that the superposed diagonals
satisfy §6.5. Two independent controls isolate that distinction:

* **Passing:** `p=δ sin z, g=0, σ=+1` has constant `V²+r²=δ²`,
  varying wedge and nonzero transverse force. Both the flat current and
  `□U=0` hold locally. The test uses `(sin z,cos z)=(3/5,4/5)`.
* **Failing even with `□U=0`:** take `p=δ z, g=0` near `z=1`.
  A is constant, every entry of U depends on a single null coordinate,
  and q varies. Both skew identities hold, yet energy and normal
  momentum fail. Even using the torsion-free connection of S with the
  same η-raised J fails. From `√|det S|=1/q`,
  `Γ^μ_μλ=−∂λ q/q`. In `Γ^ν_μλ J^μλ` the skew part cancels. Substitution gives

      ∇μ J^μ0/P_c = −∂₀q [1 + (1−q)/(2q) + 3(1/q−1)/(2q³)],
      ∇μ J^μx/P_c = q_x [−1/q² − (1/q−1)/(2q) + q(1−q)/2].

  Neither bracket vanishes inside the domain. The code builds the
  Christoffels independently. This is a comparison, not a reduction
  of the full [PP connection](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1775):
  PP 1798 uses a covariant gradient of A for torsion, while
  [L6 4603–4606](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4603)
  takes partials of the spacetime wedge. [L6 4520–4564](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4520)
  gives the full divergence and conditions for dropping connection terms.

### C3 — no matched free-face trace

For `N·u=0`, `N_μ J^μν = H N^ν + P_c N_μ A^μν`. Double-normal
contraction kills the skew term. In the metric rest frame the linear
normal flux H diverges as `q↓0`. A constant reference subtraction is
finite. Even raising the same lower stress with inverse S gives unit
proper normal stress `qH→P_c`, despite `J^xx=q²H→0`. The proper measures
are `dτ=√q dt`, `dA_proper=dA/q`; a coordinate component is not a
proper traction. See the [measure derivation](OPENING-TRACTION.md#4-does-the-boundary-extension-or-measure-remove-the-pole).

The checks approach along `v₀/c=1−2⁻ⁿ`, other loads explicitly zero,
`n=1,8,32,64`. This is a constitutive limit, not an attained state.
Here `I₂=U:U=q²+3/q²`. The normal corrections are

* [PP 235–246](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L235)
  and [L6 972–978](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L972):
  `2 C₁(I₂−4)/q`, hence `q³ ΔH/C₁ → 6`.
* [Modular 53–60](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L53):
  `χ(UηU−η)_xx = χ(1/q²−1)`, hence `q² ΔH/χ → 1`.

Neither fixed nonzero coefficient removes the pole. [NG 637–651](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L637)
instead sets `σ_tot n=0` for an existing wall with

    σ_tot = −P_c √(1−D) I + 2 μ_s ε_dev + ε_τ M(∇Φ) + μ_τ⁻¹ M(Ω_NG),
    D = −div ξ_τ + |v|²/(2c²),       M(b)=b⊗b−|b|² I/2.

Even assuming `1−D=q`, the pressure-only normal flux tends to zero.
This is not H. The deviatoric and field terms need their own traces
and transport; no empty-side state follows from `q=1` (unstrained
medium) or `q=0` (outside the domain).

**Independent exclusion.** With `e=αV/c, b=αt_p(Ω_yz,Ω_zx,Ω_xy)`,
expanding the spatial minor `q⁻³+|b|²/q` and its adjugate in U gives

    q² det U = −1 + |e|² − q²[|b|² − (e·b)²]
             ≤ −(1−|e|²)(1+q² |b|²) < 0,

since the ledger requires `|e|² ≤ α³(1−q)` for `0<α<1`. Thus the
[PP 1298–1310](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1298)
determinant zero cannot be reached with the same material slip, even
in the cleared limit. Its `c/α` phase velocity cannot replace V. Stop
before reciprocation at `q≤0` per [PP 2307](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2307);
no floor, empty-state substitution or continued integration.

## PROPOSED AC-W1 — smallest free-wave test

Keep the matrix orientation (σ=+1) and the skew current; change **only
the symmetric current in the flat source-free wave test**. Keep q as a
diagnostic. Require `dA=0, ∂μ A^μν=0`, hence `□A=0`; do not additionally
impose `□S=0` or PP's symmetric stress identification. The supplied
profiles fix the Clebsch integration mode. No tuned coefficient.

Why change the current at all? At `B=0` with spatially constant nonzero
V and r on a patch, `∂₀r=V/ℓ` changes `V²+r²` even though every
autonomous algebraic spatial flux there has zero divergence. For a
reflection-even, quadratic density in V and B alone, keep the pure-slip
coefficient `K=P_c/(α c²)` from PP 255. Write `E_w=K V²+D B²`.
With `∂₀V=B_x, ∂₀B=V_x`, a flux `J_w^x0` needs partials
`∂V J_w^x0=−2D B`, `∂B J_w^x0=−2K V`. Equal mixed partials force `D=K`.
Symmetric transport in the `(0,x)` block and zero vacuum flux then give

    E_w = K(V²+B²),       J_w^x0 = J_w^0x = −2K VB,       J_w^xx = E_w.

Indeed `∂₀(−2K VB)=−∂x E_w`. The covariant quadratic completion suggested
by [PP 701](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
is **ours**:

    J_w^μν = P_c A^μν + (2P_c/α³) [A^μα A^ν_α − η^μν (A:A)/4].

For the two-profile test **AC-W1 gives zero four-divergence**, and the
wrong-sign control fails. AC-W1 predicts `E_w=26 P_c k` instead of `5 P_c k`,
and x power `−10 c P_c k` instead of zero before subtracting swept
energy. The coefficient preserves PP's pure-slip load, not CM's photon
kinetic normalization.

**The perturbation alone cannot serve as the total.** On the right-moving
constant-load control `B=−V`, x power already equals `c E_w`. The
retained skew term gives additional y power `−P_c α V`, so
`|F^E|²−c² E_w²=(P_c α V)²>0`. The check explicitly detects this.
It concerns the interpretation of the full first column as transported
energy, not a measurement of a superluminal wavefront. Reassigning skew
transport would need another version, including its torque balance.
AC-W1 supplies no trapped-rotation or material boundary law.

## Reproduction and gate

```sh
tools/ilk-remote --lane amt-channels --no-merge tosh -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/amt_channels_check.py
```

2026-12-12, tosh, one thread: **8/8 OK**. Python integer/Fraction
identities; no differentiation step or tolerance. Test units
`c=3, ρ=2, α=1/137, t_p=2, δ=1/1000`. The eight checks cover source
pins, dressing and lost information, boosts and moving faces, signed
packet residuals including AC-W1, constant-load control, null-wave
connection, full determinant and singular trace. Passing includes
reproducing the **nonzero** residuals. No trajectories or fitted data.

**Gate closed.** [PP 435–506](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L435)
uses `ρ_dyn=ρ|v|²/(2c²)` in its weak reduction: it vanishes at rest.
[L6 1593–1626](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1593)
assumes continuity, momentum balance and the stress partition. Dividing
by zero inertia or substituting CM's reference inertia does not derive
the missing feedback. [PP 518–549](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L518)
describes a distinct yielded-defect tensor, not a transfer across birth.

Before baseline or physical probes, require a versioned material law
that advances the metric frame, slip and Clebsch data from admissible
rest perturbations, closes inertia and stress work including recoil,
and specifies the total moving-face traces or a stop before losing
domain. Rerun the signed packet and face tests with its declared limits,
then [freeze anew](../../.tasks/task-shatter-freeze.md) before discovery.
No AMT feedback, opening, contact, survival or species pass follows here.
