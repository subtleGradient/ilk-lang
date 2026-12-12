# E4: two-sided compression works, a single energy and modulus ledger fails

2026-12-12 · [Freeze `618223c`](SC1-E4-PREREG.md) ·
[Exact controls](shatter/sc1_e4_check.py) · [Domain question](SC1-DOMAIN.md#3-is-there-a-two-sided-rest-neighbourhood)

**Reject full E4 under the frozen one-current assumptions, for both
reference energies.** The smallest counterexample needs no waves or
motion. Heat a relaxed parcel by `χ>0` per label at `s=1`. R1 increases
the disturbance energy by `χ` per volume, so an energy ledger requires
`q=1−χ/P_c`. R1 leaves `K=1` and `μ=α`, so CM 1145 requires `q=1`.
Arbitrarily small positive heat suffices. A relaxing shear can supply it.

**There is a constructive restriction.** Charging only *cold stored*
disturbance to the moduli fixes a new pressure curve. It passes the local
causal test on both sides of rest. Unlike [the original plane result](SC1-DOMAIN.md#23-plane-shear-leaves-at-second-order-rigorous-to-second-order-all-six-laws),
the shear pulse itself **compresses** and the free pulses carry net
rarefaction. Neither sign is an exit. The price is that this modulus
factor is neither the PP load fraction nor the conserved disturbance
energy fraction.

## 1. Source choices and two maps

Use `−+++`, `c=ρ_τ=n₀=1`, `P_c=½`, `q=α_s²` and the connected domain
containing rest with `0<q≤1` ([PP 2307](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2307)).
Sources pinned at [AMT `02617fb`](https://github.com/lilalittle/asymmetric-tensor/tree/02617fb634d5f106eee3da2daedf8ab296c72378):

* [PP 105–107](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L105),
  [131–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L131),
  [CM 191–201](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L191)
  and [standalone Lean 556–571](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L556)
  motivate `q_PP=1−L`, `L=v₀²+|dh|²+(|V|²+|R|²)/α`, `R=λ dβ`.
  Use that shear weight rather than interpreting the separate `P_shear`
  in [modular Lean 76–81](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L76)
  as another charge. The latter theorem rearranges an assumed partition;
  it supplies no continuity equation for its right side.
* Take a **physical reservoir** with constant future unit four-velocity
  `b`, identified here with the [metric rest frame of PP 171–176](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L171).
  Read the source channels there, with spatial norms from `η+b♭⊗b♭`.
  Distinguishing that reservoir from the transported matter `u` is
  **PROPOSED**. `Γ=−b·u`, `v²=1−Γ⁻²` measure relative motion. A joint
  boost is a coordinate change; a change of `b` alone is a new physical
  comparison. `V` is slip, not `v` or a coordinate velocity. Without the
  channel split, `L` is unknown.
* [CM 142–159](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142)
  gives the reference Hooke law. Test [CM 1143–1151](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1143)
  as **local constitutive feedback**, `K=q`, `μ=αq`, including loaded
  isotropic states. Applying this background scaling to a parcel's own
  disturbance is a hypothesis. Use relativistic inertia, not CM's fixed
  `ρ_τ` speed formula.

Use the [primary state](SC1-TANGENT-PREREG.md) and [R1 kinematics](SC1-RELAX.md#2-state-and-algebraic-rates):
`N=s u`, `∂·N=0`, `s` proper density, `C=s^(2/3) h⁻¹`, `Y=γ⁻¹ C`,
`Φ=(tr Y−3)/2≥0`, `det γ=1`. `e(s,Φ,χ)` is proper energy density.
Keep [1a and 1b](SC1-ENERGY.md) as **reference** `e₀=1,3/2`,
`p₀=P_c`, `w₀=e₀+p₀=3/2,2`. A changed volume law does not inherit
the old dilute masses.

At rest `e_s=w₀` by `p=s e_s−e`. Subtracting `e₀` alone would assign
negative cost to an infinitesimal rarefaction. Subtract the tangent
plane instead:

    D = e − e₀ − w₀(s−1) = e − w₀ s + P_c.

**PROPOSED P — preserve the PP weights.** The nearest test in the sense of
keeping every supplied kinetic term is `q_P=1−L−D/P_c`. Adding stored
work and heat is **ours**. PP alone charges neither an unloaded static
compression nor a hot relaxed state. Do not add a second material
kinetic term. This tests a budget, not yet an energy current.

**PROPOSED B — preserve physical work and conservation.** In the material sector
let `T` be the total stress-energy, including heat. Define

    J^μ = −T^μν b_ν − w₀ N^μ + P_c b^μ,
    E_b = −b·J = T(b,b) − w₀ s Γ + P_c,       q_B = 1 − E_b/P_c.

The coefficients are forced within the frozen class: cancel the first
density variation, then the value, at rest. `∂·J=0` follows from the
two conservation laws and constant `b`. The constant term subtracts a
reference; it adds no vacuum tensor to `T`. `J` is a relative current,
not a new independent stress-energy. Setting `b=u(x)` point by point
would produce `−T^μν ∂_μ u_ν + P_c ∂·u` in its divergence and erase
the kinetic load.

In matter rest axes let `S` be the spatial momentum flux and `n` the
direction of the spatial part of `b` when nonzero. Exactly,

    E_b = D + (Γ²−1) [e + nᵀ S n − w₀ s/(Γ+1)].

The bracket is `w₀/2>0` at reference, uniformly in `n`. Near rest
`E_b≥D`, strictly so for relative motion. This material current cannot
by itself certify the absence of independent field loads.

## 2. Necessary cold law and its limits

At `u=b`, `L=χ=0`, both maps reduce to `q_*=1−D/P_c`. Write `x=ln s`,
and hold elastic shape fixed under dilation. Then

    e_c = w₀ s − P_c q_*,        p = e_c,x − e_c = P_c(q_* − q_*,x),
    K = p_x = s² e_c,ss,         μ = e_c,Φ.

Here `p` is the mean mechanical momentum flux, not `P_static`.
The bulk equation on `Φ=0` and both reference conditions give

    f″ − f′ + 2f = 0,          f(0)=1, f′(0)=0,          f(x)=q_*(x,0),
    f(x) = exp(x/2)[cos(√7 x/2) − sin(√7 x/2)/√7].

For the **PROPOSED finite-strain extension**, impose the same scaling
on `s² e_c,ss` and the coefficient `e_c,Φ` away from isotropy. These
are not the whole anisotropic acoustic tensor. The second equation is
`∂_Φ q_* = −2α q_*`. The unique common solution is

    q_* = f(ln s) exp(−2αΦ),           μ = α q_*.

Indeed `s² μ_ss=∂_Φ K=−2α q_*`. Simply inserting `μ=αq_*` into
`e_vol+μΦ` would differentiate the coefficient a second time. The
invariant is still primary `Φ_N`; the energy is no longer affine in it.
Only the isotropic curve and the small-shear coefficient there need the
isotropic postulate. The heat and boost obstructions below already
hold on that line.

`f′=−(4/√7)exp(x/2)sin(√7 x/2)`. Between the first zeros of `f`
on either side of 0 (`√7 x/2` between `arctan √7−π` and `arctan √7`),
`0<f≤1`, with maximum only at 0. Thus `q_*=1` exactly at `s=1, Φ=0`.
This is a sign domain, not a claimed acoustic domain. At `Φ=0`,

    f = 1 − x² − x³/3 + O(x⁴),       p = P_c + x − x³/3 + O(x⁴).

So `P_c+ln s` is the first approximation, not the integrated feedback
law. Retaining `P_c s²` gives the wrong second derivative in `x`.
Neither compression nor rarefaction raises `q_*` above 1.

## 3. Conservation and the feedback contradiction

The following **restricted material law** uses `q_*` for elasticity,
not the full P or B. Put `e=e_c+sχ`, `χ≥0`. In the matter rest frame
write `F=Ψ_spatial⁻¹` for the inverse spatial body gradient,
`B_el=s^(2/3) F γ⁻¹ Fᵀ` (similar to `Y`). Variation at fixed memory and
specific heat content gives

    S = p I − μ dev B_el,    T = e u⊗u + S   (S extended spatially),
    w = e+p = (w₀+χ)s − P_c ∂_x q_*.

Use [R1's projected momentum equations](SC1-RELAX.md#3-a-conserved-current-not-just-a-heat-counter)
and CM's [Maxwell time](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L826) `τ=r_e/c`.
With dot denoting `u·∂`:

    τ γ̇ = C − γ tr(Y)/3,          Q = α q_* tr[(dev Y)²]/(2τ),
    s χ̇ = Q,                      ∂·(s ζ u) = Q/Θ ≥ 0.

Here `dχ=Θ dζ`, `Θ>0` on R1's caloric branch. The metric rate is
unchanged, symmetric, trace-free after raising with `γ⁻¹` and preserves
positive definiteness as in R1. Since `e_γ[γ̇]=−μ tr(Y γ⁻¹γ̇)/2=−Q`,
the energy projection `u_ν ∂_μ T^μν=Q−sχ̇` vanishes. Together with
the three spatial projections this conserves **all four** components.
For variable memory and heat, the body momentum `Π=∂e/∂Ψ` satisfies
`Ψ^A_ν ∂_μ Π_A^μ=e_γ[∂_ν γ]+s ∂_νχ`, not the homogeneous frozen
Euler–Lagrange equation. The thermal tensor `sχ u⊗u` pays both `Q u`
and `sχ u̇` in its divergence. No damping or heat sink was added.

At held deformation the exact conversion is

    s(χ−χ_i) = P_c [q_*(s,Φ) − q_*(s,Φ_i)].

The **elastic** reserve recovers while total intrinsic disturbance
`D=P_c(1−q_*)+sχ` stays constant. This separates the following failures:

1. **Heat.** At `u=b, L=0` both candidate maps now give
   `q=q_*−sχ/P_c`. But additive heat contributes zero to `s² e_ss` and
   `e_Φ`. At fixed `s,Φ`, CM feedback would require `∂χ K=−2s`,
   versus zero. Even the held-strain endpoint of an initially cold
   shear at `s=1` has this conflict. Removing heat from the current
   leaves `u·∂·T_cold=Q`; removing it only from q forfeits the total
   energy reading and allows `q=1` in a hot parcel.
2. **Motion.** For cold unstrained matter, B charges
   `E_b=w₀ Γ(Γ−1)` exactly. Two uniform states with the same `s,Φ,χ`
   and different speeds relative to the same `b` have identical proper
   moduli but different `q_B`. The analogous P conflict occurs for two
   independent channel loads at the same intrinsic state. Covariance
   of a scalar made with `b` does not make it an intrinsic modulus.
3. **Changing a prescribed load costs work.** Even if one promotes `L`
   to a parameter, at fixed L and `χ=0` the P equations with the same
   reference energy and pressure give `q_P=(1−L)q_*` and
   `e=w₀s−P_c[L+(1−L)q_*]`. These follow by substituting P into the
   two equations in §2. Now `e_L=−P_c(1−q_*)`. With the memory work
   converted to heat, the energy projection still contains `−e_L L̇`.
   This needs exchange or a dynamical law. Treating q as frozen in a
   tangent and updating it after the fact does not conserve energy.

These are scoped obstructions. A second constituent, constitutive
dependence on a physical relative current, or thermal pressure and
softening would require new stress, work and characteristic equations.

## 4. The four domain tests

**Map.** In a sufficiently small two-sided neighbourhood,
`D=½(s−1)²+αΦ+sχ+O(|s−1|³+(s−1)²Φ+Φ²)`. The exact sign follows
from §2, not a truncated expansion. B adds positive relative kinetic
cost by §1. Thus `0<q_B≤1` with equality only at material rest modulo
relabelling. P is also bounded there for small supplied loads, with
equality exactly at `D=L=0`. That condition does **not** certify rest
of the wave field (§5), or even material rest without a channel map.
`q_*` alone ignores motion and heat. Stop at any `q≤0`; none of these
statements permits clipping.

**Tangent.** For the restricted law the [frozen test](SC1-TANGENT.md#derivation)
at isotropy gives

    M = e I + S = w I,     A(n) = μ I + (K+μ/3) n⊗n,
    c_T² = α q_*/w,         c_L² = (1+4α/3) q_*/w.

At reference the smallest stiffness is `α>0`, and the smallest
eigenvalue of `M−A` is `w₀−1−4α/3>0` for either variant. The full
prestressed Hessian and inertia are smooth near reference. Compactness
of the unit sphere gives **one open neighbourhood** with `0<A(n)<M`
for every direction, including small anisotropy and both signs of `s−1`.
R1 adds `sχ I` to inertia only. The five independent memory components
and heat have algebraic rates; their transport block adds `u·ξ=0`
under H-M. On compatible gradients the elastic block is invertible at
zero rest speed. This is a local proof, not a reuse of the old scan.
There is no common P/B-feedback tangent under §3.

**Steady coefficient.** Compare the relaxed, isentropic barotropic
streamline fed from rest, not an arbitrary steady viscoelastic solution.
Energy flux divided by label flux is `Γ e_s=w₀`. Since `e_ss(1)=1`,
`s−1=−w₀ v²/2+O(v⁴)`. Exactly on this streamline `J^i=0` in reservoir
axes and `E_b=P_c−p`. The latter is a Bernoulli identity, not an
equation of state. The coefficient of `v²` in depletion is:

| Quantity | 1a | 1b |
|---|---:|---:|
| `1−q_P`, **given** pure `‖dh‖=v`, other loads absent | 1 | 1 |
| `1−q_B` or `1−p/P_c` | 3/2 | 2 |
| `1−q_*` | 0 | 0 |

Stored density costs only `O(v⁴)` on this comparison. Rescaling `E_b`
by `1/w₀` would change the charge per unit of mechanical work or heat.

**Rest starts.** In the frozen limit `δs_t=−div v` and
`δs_tt=c_L² Δδs`. A fixed-volume release with changing signs, a
compressive kick or a focusing rarefaction as in
[§2.2](SC1-DOMAIN.md#22-compressive-content-leaves-at-first-order-rigorous-linear)
now incurs *quadratic*, nonnegative cost on both sides. For example
`δs=±v_L/c_L` on a longitudinal simple wave, and the material load
starts as `(δs)²+2αΦ+w₀v²` at zero heat.

For plane shear redo the [second-order test](SC1-DOMAIN.md#23-plane-shear-leaves-at-second-order-rigorous-to-second-order-all-six-laws)
with frozen `γ=I`. Use labels `(x¹−U,x²−V_s,x³)`; `V_s` is displacement,
not PP slip. Set `a=U′`, `d=V_s′` on a profile moving at `r`, `k=r²`.
Exactly

    z = det h = (1−a)² − k(a²+d²),   s=√z,
    2Φ = 2 z^(1/3) + (1+d²) z^(−2/3) − 3.

In `−Lagrangian=e_c` the coefficients of `a²,d²,a d²` are respectively

    (1+4α/3−w₀ k)/2,    (α−w₀ k)/2,    H=(1−w₀)k/2 + 2α(1+k)/3.

The old `∂_s μ=2α` would add `−α` to H; now `∂_s μ=0`
at rest. For `k=α/w₀`, constancy of the travelling action derivative
in `a` gives, to second order,

    U′ = B_U d²,       B_U = −H/(1+α/3) < 0,
    δs = β d²,          β = −B_U − k/2 = k(w₀+3α)/(6+2α) > 0.

Independently `T^11−r T^01−P_c` has coefficient
`−(1+4α/3−w₀k) B_U − k/2 − α/6 − 2αk/3` in `d²`, zero for the
same `B_U`. The `k/2` in β is time dilation. For release or a kick
with `U=0` initially, `sΓ=1−U′` exactly in the original rest axes.
The separated bound pulses carry **positive** excess labels
`−B_U Σ∫d²`; the free longitudinal pulses must carry the opposite
amount `B_U Σ∫d²<0`. A fixed box has the same compensation constraint.
The bound pulse costs `1−q_B=2α d²` to this order, and the free
response costs fourth order. Neither is forced outside by its sign.

This proves local small-amplitude inclusion at the stated orders for
the material map. Smooth small supplied PP loads also stay below
exhaustion locally; their actual values on these pulses are unknown.
With finite R1 time the frozen pulse decomposition is not a late-time
solution: heating starts at second order and is included in D. No
invariant-domain or global smoothness claim follows.

## 5. Why PP's deficit cannot be the missing energy

Restrict a putative universal identification to the free plane sector
of [AC-W2](AMT-WAVE-CURRENT.md), with material disturbance absent.
In its metric rest frame use `λ=p(z)+g(w)`, `V=g′−p′`, `R=λ` along
the polarization and signed `B_w=p′+g′` for the scaled curl.

* **Local conservation ([N2](AMT-WAVE-CURRENT.md#n2--pps-ledger-load-is-not-a-conserved-density)).**
  On two affine patches with `λ≠0`, `B_w=0`, distinct uniform V,
  every translation-invariant flux of the channels and finitely many
  derivatives has zero spatial divergence. Yet
  `∂₀q_PP=−2λ(V/ℓ+f₀(t))/α`, `ℓ=c t_p`. One integration mode cannot
  cancel both. Adding a constant material cost changes nothing.
* **Work and rest ([N3](AMT-WAVE-CURRENT.md#n3--no-wave-energy-fits-under-the-superposed-ledger)).**
  The [PP-traction work current](AMT-WAVE-CURRENT.md#proposed-ac-w2--work-consistent-wave-current)
  costs `E_w=P_c α(V²+B_w²)/2`. At a single travelling λ-zero it is
  only `α²` times the PP load. At a shared zero with `p′=g′≠0` the PP
  load vanishes but `E_w>0`. No constant conversion fixes both.

Thus P cannot be a conserved wave energy even infinitesimally under
these premises. B has no such PP identification. Charging actual
AC-W2 wave work would change the ledger, including its rest set.
The free comparison supplies no exchange with material q. Do not add
the free sector's vacuum baseline to the material rest energy or count
the same motion as slip. A theory changing the free equations or
allowing exchange must specify that change.

## 6. Receipt

```sh
tools/ilk-remote --lane amt-sc1-e4 --no-merge cake -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
  ilk-python -B -O proto/amtflow/shatter/sc1_e4_check.py
```

2026-12-12, cake, single thread. First run **6/7**: the volume check
applied `∂_x−1` twice, testing `p_x−p` instead of `p_x`. Corrected that
assertion only. Rerun **7/7 OK**, including the rejection witnesses.
Six source blob pins, rational `α=1/137`, both reference energies,
exact derivatives of the closed form, joint boosts, steady and plane
coefficients and wave jets. The nonuniform R1 jet factors out the
positive exponential exactly; it checks pressure, acceleration,
compression work and heat with spatially varying memory and heat.
No simulation. The passing controls support the **scoped rejection**
and the cold restriction, not a coupled AMT law.
